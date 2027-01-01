#!/usr/bin/env python3
"""Align a legacy JSON render plan to its verified raw manuscript, and adapt ranges.

Legacy plans are lists of chapters with number/title/segments. Segments are
speech(text, optional kind) or pause(seconds); optional explicit IDs are
preserved, otherwise cXX-sXXXX IDs are generated from chapter and 1-based index.
The manifest must bind source_sha256 to the exact UTF-8 manuscript bytes.
Legacy normalization is narrowly specified and verified; never fuzzy-matches.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import re
import sys
from typing import Any
from audiobook_prepare import SCHEMA, Source, parse_source, sha_text, fingerprint, load_json, save_json, template_plan, ensure_no_input_overwrite

def normalize_pairs(pairs: list[tuple[str, tuple[int,int] | None]]) -> tuple[str, list]:
    """Reproduce legacy markup stripping, whitespace collapse and blank expansion.
    Synthetic characters receive null mappings, and never support exact overrides.
    """
    out=[];i=0
    while i<len(pairs):
        ch,sp=pairs[i]
        if ch=="_" and i+1<len(pairs) and pairs[i+1][0]=="_":
            j=i+2
            while j<len(pairs) and pairs[j][0]=="_":j+=1
            out.extend((c,None) for c in " blank ");i=j;continue
        if ch!="*":out.append((ch,sp))
        i+=1
    collapsed=[];i=0
    while i<len(out):
        ch,sp=out[i]
        if ch.isspace():
            j=i+1
            while j<len(out) and out[j][0].isspace():j+=1
            spans=[p for _,p in out[i:j]]
            merged=(spans[0][0],spans[-1][1]) if all(p is not None for p in spans) else None
            collapsed.append((" ",merged));i=j
        else:collapsed.append((ch,sp));i+=1
    while collapsed and collapsed[0][0]==" ":collapsed.pop(0)
    while collapsed and collapsed[-1][0]==" ":collapsed.pop()
    return "".join(c for c,_ in collapsed),[list(p) if p is not None else None for _,p in collapsed]

def exact_pairs(raw:str,base:int)->list:
    return [(c,(base+i,base+i+1)) for i,c in enumerate(raw)]

def speech_mapping(unit: dict, chapter: dict) -> tuple[str,list]:
    raw=unit["source_text"];base=unit["span"]["start"];kind=unit["kind"]
    # Legacy normalization preserved human words while removing Markdown heading prefixes.
    pairs=exact_pairs(raw,base)
    if kind=="chapter_heading":
        m=re.match(r"^\ufeff?\s*#+\s*(\d+)\.\s+(.+?)\s*$",raw,re.S)
        if m:
            number=m.group(1);title=m.group(2)
            if int(number)!=chapter["number"] or title!=chapter["title"]:
                raise ValueError("Chapter heading does not match exact legacy chapter metadata")
            pairs=[(c,None) for c in "Chapter "]+exact_pairs(number,base+m.start(1))+[(c,None) for c in ". "]+exact_pairs(title,base+m.start(2))+[(".",None)]
        else:
            # Another legacy producer may have left a chapter heading unchanged.
            head=re.match(r"^\ufeff?\s*#+\s*",raw)
            if head:pairs=pairs[head.end():]
    elif kind in ("title","part_heading","section_heading","scene_heading"):
        m=re.match(r"^\ufeff?\s*#+\s*",raw)
        if m:pairs=pairs[m.end():]
    elif raw.startswith("\ufeff"):
        pairs=pairs[1:]
    return normalize_pairs(pairs)

def align(source:Source, legacy:Any, manifest:Any)->dict:
    if not isinstance(manifest,dict) or manifest.get("source_sha256")!=source.sha256:
        raise ValueError("Legacy manifest must match the exact manuscript source_sha256")
    if isinstance(legacy,dict):
        if legacy.get("source_sha256") not in (None,source.sha256):raise ValueError("Legacy plan source mismatch")
        legacy=legacy.get("chapters")
    if not isinstance(legacy,list):raise ValueError("Legacy plan must be a chapter list or {chapters:[...]}")
    doc=parse_source(source)
    units=[u for u in doc["units"] if u["speakable"] or u["kind"]=="scene_break"]
    segments=[];i=0;ids=set()
    for pos,ch in enumerate(legacy,1):
        if not isinstance(ch,dict) or type(ch.get("number")) is not int or ch["number"]!=pos or not isinstance(ch.get("title"),str) or not isinstance(ch.get("segments"),list):
            raise ValueError("Legacy chapters need sequential number/title/segments")
        for j,s in enumerate(ch["segments"],1):
            if not isinstance(s,dict) or s.get("type") not in ("speech","pause"):raise ValueError(f"Invalid legacy segment chapter {pos}, position {j}")
            ident=s.get("id",f"c{pos:02d}-s{j:04d}")
            if not isinstance(ident,str) or not ident or ident in ids:raise ValueError(f"Duplicated or invalid legacy ID {ident!r}")
            ids.add(ident)
            if i>=len(units):raise ValueError(f"Legacy extra segment: {ident}")
            u=units[i];i+=1
            data={"id":ident,"chapter_number":ch["number"],"chapter_title":ch["title"],"type":s["type"],"unit_id":u["id"],
                  "chapter_id":u["chapter_id"],"scene_id":u["scene_id"],"source_span":dict(u["span"]),"source_text":u["source_text"]}
            if s["type"]=="pause":
                if u["kind"]!="scene_break":raise ValueError(f"Legacy pause {ident} does not match a source scene break")
                data["seconds"]=s.get("seconds");data["spoken_text"]="";data["spoken_sha256"]=sha_text("");data["offset_map"]=[]
            else:
                if not u["speakable"]:raise ValueError(f"Legacy speech {ident} does not match speakable source")
                norm,mapping=speech_mapping(u,ch)
                if norm!=s.get("text"):
                    # Do not include unpublished text in terminal errors.
                    raise ValueError(f"Legacy normalization alignment failed at {ident}, raw unit {u['id']}: text does not match exactly")
                data.update(spoken_text=norm,spoken_sha256=sha_text(norm),offset_map=mapping,kind=s.get("kind"),pause_after=s.get("pause_after"))
            segments.append(data)
    if i!=len(units):raise ValueError(f"Legacy plan does not cover all source units: mapped {i}/{len(units)}")
    if manifest.get("chapter_count") not in (None,len(legacy)) or manifest.get("segments") not in (None,len(segments)):
        raise ValueError("Legacy manifest segment/chapter count mismatch")
    return {"schema":SCHEMA,"adapter":"legacy-render-plan/v1","source_sha256":source.sha256,
            "source_manifest_sha256":fingerprint(manifest),"legacy_plan_sha256":fingerprint(legacy),
            "legacy_source_ref":{k:manifest.get(k) for k in ("commit","blob_sha","source_sha256")},
            "chapter_count":len(legacy),"segment_count":len(segments),"segments":segments}

def adapt_lexicon(source:Source, alignment:dict, proposals:Any)->tuple[dict,list[dict]]:
    """Adapt exact normalized offsets, never a fuzzy or global string replacement.
    Pending proposals remain pending; explicit review evidence passes unchanged.
    """
    if not isinstance(proposals,dict) or proposals.get("source_sha256")!=source.sha256 or not isinstance(proposals.get("overrides"),list):
        raise ValueError("Occurrences need source_sha256 and overrides list")
    byid={s["id"]:s for s in alignment["segments"]}
    values=[];unmapped=[]
    for v in proposals["overrides"]:
        try:
            if not isinstance(v,dict):raise ValueError("Expected occurrence object")
            segment=byid[v["segment_id"]]
            a,b=v["start"],v["end"]
            if type(a) is not int or type(b) is not int or not 0<=a<b<=len(segment["spoken_text"]):raise ValueError("Invalid normalized span")
            if segment["spoken_text"][a:b]!=v["source_text"]:raise ValueError("Legacy source_text mismatch")
            m=segment["offset_map"][a:b]
            if not m or any(p is None for p in m) or any(x[1]!=y[0] for x,y in zip(m,m[1:])):
                raise ValueError("Occurrence includes synthetic or noncontiguous raw source characters")
            start,end=m[0][0],m[-1][1]
            if source.text[start:end]!=v["source_text"]:raise ValueError("Literal raw occurrence differs; exact override is unsafe")
            values.append({"id":v["id"],"unit_id":segment["unit_id"],"span":source.span(start,end),"source_text":v["source_text"],
                           "replacement":v["replacement"],"reason":v["reason"],
                           "approval":v.get("approval",{"status":"pending","reviewer":None}),
                           "legacy_occurrence":{"segment_id":segment["id"],"start":a,"end":b,"spoken_sha256":segment["spoken_sha256"]}})
        except (KeyError,ValueError,TypeError) as exc:
            unmapped.append({"id":v.get("id") if isinstance(v,dict) else None,"reason":str(exc)})
    return {"schema":SCHEMA,"source_sha256":source.sha256,"overrides":values,"unmapped":unmapped,"alignment_sha256":fingerprint(alignment)},unmapped

def adapt_direction(source:Source,alignment:dict,score:Any)->dict:
    """Adapt explicitly named inclusive ID ranges; no implied approval or intent.
    chapter_ranges and scene_ranges must each cover exactly one structural entity.
    beats and speaker_ranges can cover multiple units; overlap is rejected.
    """
    if not isinstance(score,dict) or score.get("source_sha256")!=source.sha256:
        raise ValueError("Director score source hash mismatch")
    doc=parse_source(source);plan=template_plan(doc)
    for key in ("status","book_direction","renderer","pronunciation_policy"):
        if key in score:plan[key]=score[key]
    seq=alignment["segments"];index={s["id"]:i for i,s in enumerate(seq)}
    byunit={u["id"]:u for u in doc["units"]}
    def interval(row:dict)->list:
        if not isinstance(row,dict):raise ValueError("Range must be an object")
        a,b=index[row["start_id"]],index[row["end_id"]]
        if b<a:raise ValueError("Range is reversed")
        rows=[s for s in seq[a:b+1] if s["type"]=="speech"]
        if not rows:raise ValueError("Range has no spoken units")
        return rows
    for key,entity in (("chapter_ranges","chapter"),("scene_ranges","scene")):
        seen=set()
        for row in score.get(key,[]):
            rows=interval(row);ids={r[f"{entity}_id"] for r in rows}
            if len(ids)!=1:raise ValueError(f"{key} crosses structural {entity} boundaries")
            ident=next(iter(ids));actual={r["id"] for r in seq if r[f"{entity}_id"]==ident and r["type"]=="speech"}
            if {r["id"] for r in rows}!=actual:raise ValueError(f"{key} must cover the whole structural {entity}: {ident}")
            if ident in seen:raise ValueError(f"Duplicate range for {ident}")
            seen.add(ident);plan[entity+"s"][ident]=row["direction"]
    # Replace unit placeholders only for units explicitly in supplied ranges. Missing
    # units retain pending direction; generic validation reports them as blockers.
    for requested,target in (("beat_ranges","beats"),("speaker_ranges","speaker_spans")):
        if requested not in score:continue
        replacements={}
        for rno,row in enumerate(score[requested],1):
            for item in interval(row):
                uid=item["unit_id"]
                if uid in replacements:raise ValueError(f"Overlapping {requested} at {item['id']}")
                val={"id":f"{requested}-{rno:04d}-{item['id']}","unit_id":uid,"span":dict(byunit[uid]["span"]),
                     "legacy_segment_id":item["id"]}
                if target=="beats":val["direction"]=row["direction"]
                else:
                    val.update(speaker=row.get("speaker"),voice_id=row.get("voice_id"),
                               approval=row.get("approval",{"status":"pending","reviewer":None}))
                replacements[uid]=val
        plan[target]=[replacements.get(p["unit_id"],p) for p in plan[target]]
    plan["legacy_director_provenance"]={"alignment_sha256":fingerprint(alignment),"score_sha256":fingerprint(score)}
    return plan

def main(argv:list[str]|None=None)->int:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source",type=Path);ap.add_argument("--render-plan",type=Path,required=True);ap.add_argument("--manifest",type=Path,required=True)
    ap.add_argument("--out",type=Path,required=True,help="Output directory for alignment and optional adapted plan/lexicon")
    ap.add_argument("--director-score",type=Path);ap.add_argument("--occurrences",type=Path)
    args=ap.parse_args(argv)
    try:
        source=Source.read(args.source);legacy=load_json(args.render_plan);manifest=load_json(args.manifest)
        result=align(source,legacy,manifest)
        paths=[args.out/"legacy-alignment.json",args.out/"adapted-direction-plan.json",args.out/"adapted-pronunciation-lexicon.json"]
        ensure_no_input_overwrite([args.source,args.render_plan,args.manifest,args.director_score,args.occurrences],paths)
        args.out.mkdir(parents=True,exist_ok=True);save_json(paths[0],result)
        if args.director_score:save_json(paths[1],adapt_direction(source,result,load_json(args.director_score)))
        unknown=[]
        if args.occurrences:
            lex,unknown=adapt_lexicon(source,result,load_json(args.occurrences));save_json(paths[2],lex)
        print(json.dumps({"aligned_segments":result["segment_count"],"chapters":result["chapter_count"],"unmapped_occurrences":unknown,"source_sha256":source.sha256},ensure_ascii=False))
        return 1 if unknown else 0
    except (OSError,ValueError,KeyError,TypeError) as exc:
        print(f"ERROR: {exc}",file=sys.stderr);return 2
if __name__=="__main__":raise SystemExit(main())
