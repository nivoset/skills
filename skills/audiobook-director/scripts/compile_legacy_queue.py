#!/usr/bin/env python3
"""Compile legacy, exactly aligned spoken projection plus reviewed director score.
The compiler never treats a draft performance score as approved. A separate
review binds the complete immutable source/plan/score/occurrence hashes, renderer
and scope (full or specified audition units). All source words remain recoverable.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
import copy
import hashlib
import json
import math
from pathlib import Path
import sys

from audiobook_prepare import SCHEMA,VERSION,Source,canonical,fingerprint,sha_text,load_json,save_json,write_queue_csv,ensure_no_input_overwrite,approved,nonempty
from legacy_plan_adapter import align,adapt_lexicon

SCORE_SCHEMA="project-director-score/1"
REVIEW_SCHEMA="legacy-narration-review/1"
REQUIRED_SECTIONS={"legacy_projection","book_direction","chapter_directions","scene_directions","beat_directions",
                   "speaker_coverage","pronunciation_occurrences","renderer"}
def require(ok,message):
    if not ok:raise ValueError(message)

def finite(value,low,high,where):
    require(type(value) in (int,float) and math.isfinite(value) and low<=value<=high,f"{where} invalid")
    return float(value)

def review_template(source,alignment,score,occurrences):
    return {"schema":REVIEW_SCHEMA,"source_sha256":source.sha256,"legacy_plan_sha256":alignment["legacy_plan_sha256"],
            "source_manifest_sha256":alignment["source_manifest_sha256"],"director_score_sha256":fingerprint(score),
            "pronunciation_sha256":fingerprint(occurrences),"scope":"full","audition_unit_ids":[],
            "reviewed_sections":[],"approval":{"status":"pending","reviewer":None,"notes":None},
            "pronunciation_reviewer":None,"allow_unresolved_speaker_narration":False,
            "renderer":{"engine":None,"model":None,"model_revision":None,"settings":{},"text_policy":"validated_legacy_spoken_projection"}}

def compile_queue(source,legacy,manifest,score,occurrences,review=None,plan_file_sha256=None):
    alignment=align(source,legacy,manifest)
    seq=alignment["segments"];byid={s["id"]:s for s in seq};idx={s["id"]:i for i,s in enumerate(seq)}
    require(isinstance(score,dict) and score.get("schema")==SCORE_SCHEMA,"Director score schema mismatch")
    book=score.get("book_direction")
    require(isinstance(book,dict) and book.get("source_sha256")==source.sha256,"Director source hash mismatch")
    if plan_file_sha256 is not None:
        require(book.get("source_plan_sha256")==plan_file_sha256,"Director score does not match exact legacy plan file")
    for k in ("source_commit","source_blob_sha"):
        mk={"source_commit":"commit","source_blob_sha":"blob_sha"}[k]
        if book.get(k) is not None:require(book[k]==manifest.get(mk),f"Director {k} mismatch")
    def ranges(name,id_key):
        rows=score.get(name);require(isinstance(rows,list) and rows,f"Missing {name} ranges")
        covered={};entities={}
        for r in rows:
            require(isinstance(r,dict) and id_key in r,f"Missing {name} range identity")
            ident=r[id_key];require(ident not in entities,f"Duplicate {name} {ident}")
            a,b=idx[r["start_id"]],idx[r["end_id"]]
            require(a<=b,f"Reversed {name} range {ident}")
            for item in seq[a:b+1]:
                sid=item["id"];require(sid not in covered,f"Overlapping {name} range at {sid}")
                covered[sid]=r
            entities[ident]=r
        require(set(covered)==set(byid),f"Incomplete {name} range coverage")
        return covered,entities
    chaptermap,chapters=ranges("chapters","chapter")
    scenemap,scenes=ranges("scenes","id")
    beatmap,beats=ranges("beats","beat_id")
    allrows=score.get("rows");require(isinstance(allrows,list) and len(allrows)==len(seq),"Incomplete director row count")
    rows={};unresolved_speaker_spans=0
    for seg,row in zip(seq,allrows):
        sid=seg["id"]
        require(isinstance(row,dict) and row.get("id")==sid and row.get("source_type")==seg["type"],f"Director row identity/order mismatch {sid}")
        require(row.get("chapter")==seg["chapter_number"]==chaptermap[sid]["chapter"],f"Director chapter mismatch {sid}")
        require(chaptermap[sid].get("title")==seg["chapter_title"],f"Director chapter title mismatch {sid}")
        require(row.get("scene_id")==scenemap[sid]["id"] and row.get("beat_id")==beatmap[sid]["beat_id"],f"Director scene/beat mapping mismatch {sid}")
        if "chapter" in scenemap[sid]:require(scenemap[sid]["chapter"]==row["chapter"],f"Scene crosses chapter {sid}")
        if "chapter" in beatmap[sid]:require(beatmap[sid]["chapter"]==row["chapter"],f"Beat crosses chapter {sid}")
        if seg["type"]=="pause":
            require(row.get("seconds")==seg["seconds"],f"Structural pause changed {sid}")
        else:
            require(row.get("source_text_sha256")==seg["spoken_sha256"] and row.get("source_codepoint_length")==len(seg["spoken_text"]),f"Director normalized speech hash/length mismatch {sid}")
            d=row.get("direction");require(isinstance(d,dict),f"Missing performance direction {sid}")
            for k in ("delivery","emotion","intent","voice_id"):require(nonempty(d.get(k)),f"Missing {k} {sid}")
            require(nonempty(d.get("pace")) or (type(d.get("pace")) in (int,float) and math.isfinite(d["pace"]) and d["pace"]>0),f"Missing pace {sid}")
            for k in ("pause_before_ms","pause_after_ms"):finite(d.get(k),0,60000,f"{sid}.{k}")
            spans=row.get("speaker_spans");require(isinstance(spans,list) and spans,f"No speaker spans {sid}")
            cursor=0
            for s in spans:
                require(type(s.get("start")) is int and type(s.get("end")) is int and s["start"]==cursor<s["end"]<=len(seg["spoken_text"]),f"Missing/overlapping speaker span {sid}")
                require(s.get("voice_id")==d["voice_id"],f"Mixed voices {sid}; use generic split-span pipeline for genuinely different voices")
                if not nonempty(s.get("speaker")):
                    require(s.get("speaker") is None and isinstance(s.get("confidence"),str) and s["confidence"].startswith("unresolved"),f"Missing speaker without explicit uncertainty provenance {sid}")
                    unresolved_speaker_spans+=1
                cursor=s["end"]
            require(cursor==len(seg["spoken_text"]),f"Speaker spans do not cover full normalized text {sid}")
        rows[sid]=row
    require(isinstance(occurrences,dict) and isinstance(occurrences.get("overrides"),list),"Pronunciation occurrences must be an object and list")
    if "source_plan_sha256" in occurrences:
        require(plan_file_sha256 is not None and occurrences["source_plan_sha256"]==plan_file_sha256 and occurrences.get("source_unchanged") is True,"Pronunciation report legacy source SHA mismatch")
    else:require(occurrences.get("source_sha256")==source.sha256,"Pronunciation source hash mismatch")
    expected=review_template(source,alignment,score,occurrences);review=expected if review is None else review
    require(isinstance(review,dict) and review.get("schema")==REVIEW_SCHEMA,"Review schema mismatch")
    for k in ("source_sha256","legacy_plan_sha256","source_manifest_sha256","director_score_sha256","pronunciation_sha256"):
        require(review.get(k)==expected[k],f"Review immutable input hash mismatch: {k}")
    blockers=[]
    if not approved(review.get("approval")):blockers.append("Performance/lexicon/projection review is pending; a draft director score is not approved.")
    if not isinstance(review.get("reviewed_sections"),list) or not REQUIRED_SECTIONS<=set(review["reviewed_sections"]):blockers.append("Review must explicitly cover all sections.")
    if unresolved_speaker_spans and review.get("allow_unresolved_speaker_narration") is not True:
        blockers.append(f"Review must explicitly accept single narrator voice for {unresolved_speaker_spans} unresolved speaker spans; identity remains unresolved.")
    scope=review.get("scope");require(scope in ("full","audition"),"Invalid review scope")
    active_ids={s["id"] for s in seq if s["type"]=="speech"}
    if scope=="audition":
        chosen=review.get("audition_unit_ids")
        require(isinstance(chosen,list) and chosen and len(chosen)==len(set(chosen)) and set(chosen)<=active_ids,"Invalid audition unit IDs")
        active_ids=set(chosen)
    else:require(not review.get("audition_unit_ids"),"Full review must not have audition subset")
    rr=review.get("renderer")
    if not isinstance(rr,dict) or any(not nonempty(rr.get(k)) for k in ("engine","model","model_revision")) or not isinstance(rr.get("settings"),dict) or rr.get("text_policy")!="validated_legacy_spoken_projection":
        blockers.append("Complete explicit reviewed renderer provenance and legacy projection policy required.")
    if occurrences["overrides"] and not nonempty(review.get("pronunciation_reviewer")):
        blockers.append("Pronunciation editor identity required to attribute exact occurrence reviews.")
    candidate_occurrences=[]
    for i,v in enumerate(occurrences["overrides"],1):
        if "segment_id" in v:
            sid=v["segment_id"];source_text=v["source_text"];repl=v["replacement"];status=v.get("approval",{}).get("status")
            require(status in ("approved","pending","draft","rejected","as_written"),f"Invalid occurrence disposition {sid}")
            a,b=v["start"],v["end"];reason=v["reason"]
            if status in ("rejected","as_written"):continue
        else:
            sid=v["id"];source_text=v["source"];repl=v["spoken_hint"];status=v.get("status");a,b=v["start"],v["end"];reason=v["reason"]
            require(status in ("approved","pending","draft","rejected","as_written"),f"Invalid legacy occurrence disposition {sid}")
            require(v.get("source_text_sha256")==byid[sid]["spoken_sha256"],f"Pronunciation segment hash mismatch: {sid}")
            if status in ("rejected","as_written"):continue
        seg=byid[sid];require(seg["type"]=="speech" and type(a) is int and type(b) is int and 0<=a<b<=len(seg["spoken_text"]),f"Invalid occurrence range {sid}")
        require(seg["spoken_text"][a:b]==source_text and nonempty(repl) and nonempty(reason),f"Occurrence exact source/replacement mismatch {sid}")
        if status!="approved":blockers.append(f"Unreviewed occurrence will not be applied: {sid} [{a},{b})")
        candidate_occurrences.append({"id":f"legacy-pron-{i:06d}","segment_id":sid,"start":a,"end":b,"source_text":source_text,
                                      "replacement":repl,"reason":reason,"approval":{"status":status,"reviewer":review.get("pronunciation_reviewer")}})
    exact_lex,unmapped=adapt_lexicon(source,alignment,{"source_sha256":source.sha256,"overrides":candidate_occurrences})
    require(not unmapped,"Pronunciation occurrence cannot map to immutable literal source span: "+str(unmapped))
    bysegment=defaultdict(list)
    for v in exact_lex["overrides"]:bysegment[v["legacy_occurrence"]["segment_id"]].append(v)
    for sid,values in bysegment.items():
        values.sort(key=lambda v:v["legacy_occurrence"]["start"])
        last=-1
        for v in values:
            o=v["legacy_occurrence"];require(o["start"]>=last,f"Overlapping pronunciation occurrences {sid}");last=o["end"]
    ready=not blockers
    # Carry manuscript-authored pauses into the next speech unit. Avoid synthetic
    # extra pause at director scene boundaries; renderer inserts only approved controls.
    extra_before=defaultdict(float);pending=0.;previous=None
    for seg in seq:
        if seg["type"]=="pause":
            pending+=finite(seg["seconds"],0,60,f"{seg['id']}.seconds")*1000
        else:
            extra_before[seg["id"]]=pending;pending=0.;previous=seg["id"]
    trailing_pause=pending
    if isinstance(rr,dict) and rr.get("engine") in ("kokoro-onnx","kokoro_onnx"):
        settings=rr.get("settings") or {}
        require(settings.get("scene_break_pause_ms",0)==0,"Legacy projection carries explicit pauses; set scene_break_pause_ms=0 to avoid duplicate synthetic silence.")
        for sid,row in rows.items():
            if row["source_type"]!="speech":continue
            d=row["direction"]
            finite(d.get("speed"),.65,1.25,f"{sid}.speed")
            finite(d.get("sentence_pause"),0,3,f"{sid}.sentence_pause")
            finite(d.get("clause_pause"),0,3,f"{sid}.clause_pause")
    queue=[]
    for seg in seq:
        sid=seg["id"]
        if sid not in active_ids:continue
        row=rows[sid];d=copy.deepcopy(row["direction"]);d["pause_before_ms"]+=extra_before[sid]
        if sid==previous:d["pause_after_ms"]+=trailing_pause
        base=seg["spoken_text"];cursor=0;text=[];applied=[]
        if ready:
            for v in bysegment[sid]:
                if v["approval"]["status"]!="approved":continue
                o=v["legacy_occurrence"];text.extend([base[cursor:o["start"]],v["replacement"]]);cursor=o["end"];applied.append(v)
        text.append(base[cursor:]);render_text="".join(text)
        projection={"adapter":alignment["adapter"],"source_manifest_sha256":alignment["source_manifest_sha256"],
                    "legacy_plan_sha256":alignment["legacy_plan_sha256"],"spoken_sha256":seg["spoken_sha256"],
                    "offset_map_sha256":fingerprint(seg["offset_map"]),"raw_source_span":seg["source_span"]}
        prov={"preprocessor_version":VERSION,"schema":SCHEMA,"source_sha256":source.sha256,"span":seg["source_span"],
              "legacy_projection":projection,"unit_id":sid,"chapter_id":seg["chapter_id"],"scene_id":row["scene_id"],
              "renderer":rr,"book_direction":book,"chapter_direction":chaptermap[sid],"scene_direction":scenemap[sid],
              "director_beat":beatmap[sid],"beat":{"id":sid,"direction":d},"speaker":{"voice_id":d["voice_id"],"spans":row["speaker_spans"]},
              "approved_overrides":applied,"review_sha256":fingerprint(review),"render_text_sha256":sha_text(render_text)}
        queue.append({"sequence":len(queue)+1,"unit_id":sid,"source_unit_id":seg["unit_id"],"chapter_id":seg["chapter_id"],
                      "scene_id":row["scene_id"],"kind":seg.get("kind"),"span":seg["source_span"],
                      "text_exact":seg["source_text"],"spoken_projection":base,"render_text":render_text,"beat_id":sid,
                      "director_beat_id":row["beat_id"],"speaker_id":sid,"voice_id":d["voice_id"],
                      "approved_override_ids":[v["id"] for v in applied],"cache_key":fingerprint(prov) if ready else None,
                      "cache_provenance":prov if ready else None,"render_ready":ready})
    chapter_titles={}
    for seg in seq:chapter_titles[seg["chapter_id"]]=seg["chapter_title"]
    doc={"schema":SCHEMA,"preprocessor_version":VERSION,"source":{"name":source.name,"sha256":source.sha256,"bytes":source.byte_offsets[-1]},
         "source_ref":alignment["legacy_source_ref"],"projection_mode":"validated_legacy_spoken_projection","review_scope":scope,
         "review_sha256":fingerprint(review),"chapters":[{"id":id,"title":title} for id,title in chapter_titles.items()],
         "structural_pause_count":sum(s["type"]=="pause" for s in seq),
         "validation":{"structurally_valid":True,"render_ready":ready,"blockers":blockers,"errors":[],
                       "speakable_units":len(active_ids),"approved_overrides":sum(len(r["approved_override_ids"]) for r in queue),
                       "verified_exact_legacy_occurrences":len(exact_lex["overrides"]),"unresolved_speaker_spans":unresolved_speaker_spans},
         "queue":queue,"queue_sha256":fingerprint(queue)}
    return doc,expected,exact_lex

def main(argv=None):
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("source",type=Path);ap.add_argument("--render-plan",type=Path,required=True);ap.add_argument("--manifest",type=Path,required=True)
    ap.add_argument("--director-score",type=Path,required=True);ap.add_argument("--occurrences",type=Path,required=True)
    ap.add_argument("--review",type=Path);ap.add_argument("--out",type=Path,required=True);ap.add_argument("--verify-sidecar",type=Path)
    args=ap.parse_args(argv)
    try:
        source=Source.read(args.source);raw_plan=args.render_plan.read_bytes();legacy=json.loads(raw_plan.decode("utf-8-sig"))
        doc,review,lex=compile_queue(source,legacy,load_json(args.manifest),load_json(args.director_score),load_json(args.occurrences),
                                     load_json(args.review) if args.review else None,hashlib.sha256(raw_plan).hexdigest())
        paths=[args.out/"legacy-narration-sidecar.json",args.out/"legacy-narration-queue.csv",args.out/"legacy-review.template.json",args.out/"legacy-exact-lexicon.json"]
        ensure_no_input_overwrite([args.source,args.render_plan,args.manifest,args.director_score,args.occurrences,args.review,args.verify_sidecar],paths)
        if args.verify_sidecar:require(load_json(args.verify_sidecar)==doc,"Legacy sidecar or cache provenance differs from exact rebuild")
        args.out.mkdir(parents=True,exist_ok=True);save_json(paths[0],doc);write_queue_csv(paths[1],doc["queue"])
        if not paths[2].exists():save_json(paths[2],review)
        save_json(paths[3],lex)
        print(json.dumps({"source_sha256":source.sha256,"chapters":len(doc["chapters"]),"speech_rows":len(doc["queue"]),
                          "structural_pauses":doc["structural_pause_count"],"review_scope":doc["review_scope"],"validation":doc["validation"]},ensure_ascii=False))
        return 0
    except (OSError,ValueError,TypeError,KeyError) as exc:
        print(f"ERROR: {exc}",file=sys.stderr);return 2
if __name__=="__main__":raise SystemExit(main())
