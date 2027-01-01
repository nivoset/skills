#!/usr/bin/env python3
"""Source-preserving audiobook preparation, not a TTS or automatic approval engine.

All offsets are zero-based, half-open Unicode code-point offsets and UTF-8 byte
offsets. Reads UTF-8 bytes (including BOM and CRLF) without text-mode conversion.
No input is changed. Candidate pronunciations and template directions are drafts.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
import csv
from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import re
import sys
from typing import Any

VERSION = "1.0.0"
SCHEMA = "audiobook-director/1"
SPEAKABLE = {"title", "part_heading", "chapter_heading", "scene_heading", "section_heading", "paragraph"}
DIRECTION_FIELDS = ("delivery", "pace", "emotion", "intent", "pause_before_ms", "pause_after_ms")
ROMAN = re.compile(r"(?=[IVXLCDM]+$)M{0,4}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})")
HEADING_WORD = r"(?:chapter|part|scene)"
HOMOGRAPHS = {
    "read": ["reed (present/imperative)", "red (past)"],
    "lead": ["leed (guide)", "led (metal)"],
    "wind": ["wind (air)", "wynd (turn/wrap)"],
    "live": ["liv (reside)", "lyve (live broadcast/alive)"],
    "bass": ["base (low pitch)", "bass (fish)"],
    "tear": ["teer (from eye)", "tair (rip)"],
    "bow": ["boh (weapon/ribbon)", "bau (bend)"],
    "row": ["roh (line/boat)", "rau (argument)"],
    "close": ["klohs (near)", "klohz (shut)"],
    "minute": ["min-it (time)", "my-noot (tiny)"],
    "wound": ["woond (injury)", "wownd (wrapped)"],
    "does": ["duhz (verb)", "dohz (female deer)"],
    "record": ["REH-kord (noun)", "rih-KORD (verb)"],
    "present": ["PREH-zent (noun/adjective)", "prih-ZENT (verb)"],
    "content": ["KON-tent (noun)", "kun-TENT (adjective)"],
    "object": ["OB-jekt (noun)", "ub-JEKT (verb)"],
    "conduct": ["KON-dukt (noun)", "kun-DUKT (verb)"],
    "project": ["PROJ-ekt (noun)", "pruh-JEKT (verb)"],
    "produce": ["PROH-doos (noun)", "pruh-DOOS (verb)"],
    "refuse": ["REH-fyoos (noun)", "rih-FYOOZ (verb)"],
    "resume": ["rih-ZOOM (continue)", "REH-zuh-may (CV)"],
    "use": ["yoos (noun)", "yooz (verb)"],
    "desert": ["DEH-zert (arid place)", "dih-ZERT (abandon)"],
}
WORD = re.compile(r"[^\W\d_]+(?:[’'\-][^\W\d_]+)*", flags=re.UNICODE)
NUMBERS = re.compile(r"(?<![\w])(?:\d{1,4}(?:[,:./–-]\d{1,4})+(?:\s?(?:am|pm|AM|PM))?|\d+(?:st|nd|rd|th)?)(?![\w])")
INITIALISM = re.compile(r"(?<!\w)(?:[A-Z](?:\.[A-Z])+\.(?!\w)|[A-Z]{2,}(?!\w))")
CHAPTER_NUMBER = re.compile(r"^(?:\d+|[IVXLCDM]+)[.)]\s+\S")
CHAPTER_WORD = re.compile(r"^(chapter)(?:\s+|[:.—-]\s*)\S", re.I)
PART_WORD = re.compile(r"^part(?:\s+|[:.—-]\s*)\S", re.I)
SCENE_WORD = re.compile(r"^scene(?:\s+|[:.—-]\s*)\S", re.I)
PLAIN_LABELED_HEADING = re.compile(r"^(chapter|part|scene)\s+(?:\d{1,4}(?:st|nd|rd|th)?|[IVXLCDM]+|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)(?:\s*(?:[:.\u2014\u2013-])\s*\S.*)?$", re.I)
HEADING = re.compile(r"^\s{0,3}(#{1,6})[ \t]+(.+?)(?:[ \t]+#+[ \t]*)?$")
RULE = re.compile(r"^\s*(?:\*(?:\s*\*){2,}|-(?:\s*-){2,}|_(?:\s*_){2,})\s*$")

def canonical(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)

def sha_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()

def sha_text(value: str) -> str:
    return sha_bytes(value.encode("utf-8"))

def fingerprint(obj: Any) -> str:
    return sha_text(canonical(obj))

def load_json(path: Path) -> Any:
    return json.loads(path.read_bytes().decode("utf-8-sig"))

def save_json(path: Path, value: Any) -> None:
    path.write_bytes((json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode("utf-8"))

@dataclass
class Source:
    name: str
    text: str
    sha256: str
    byte_offsets: list[int]

    @classmethod
    def read(cls, path: Path) -> Source:
        data = path.read_bytes()
        text = data.decode("utf-8")  # BOM is preserved as an actual source character.
        offsets = [0]
        for ch in text:
            offsets.append(offsets[-1] + len(ch.encode("utf-8")))
        return cls(path.name, text, sha_bytes(data), offsets)

    def span(self, start: int, end: int) -> dict:
        if not (type(start) is int and type(end) is int and 0 <= start <= end <= len(self.text)):
            raise ValueError(f"Invalid source span: {start!r}, {end!r}")
        return {
            "start": start,
            "end": end,
            "byte_start": self.byte_offsets[start],
            "byte_end": self.byte_offsets[end],
            "sha256": sha_text(self.text[start:end]),
        }

    def check_span(self, span: Any) -> bool:
        if not isinstance(span, dict) or "start" not in span or "end" not in span:
            return False
        try:
            return span == self.span(span["start"], span["end"])
        except (ValueError, TypeError):
            return False

def label_line(line: str, *, md: bool, explicit_chapters: bool, first_heading: bool) -> tuple[str, str]:
    stripped = line.strip("\r\n").strip().lstrip("\ufeff")
    if not stripped:
        return "whitespace", ""
    if RULE.fullmatch(stripped):
        return "scene_break", ""
    match = HEADING.fullmatch(stripped) if md else None
    level = len(match.group(1)) if match else None
    name = match.group(2).strip() if match else stripped
    labeled = match is not None or (not md and PLAIN_LABELED_HEADING.fullmatch(name) is not None)
    if labeled and PART_WORD.match(name):
        return "part_heading", name
    if labeled and SCENE_WORD.match(name):
        return "scene_heading", name
    if (labeled and CHAPTER_WORD.match(name)) or (match and CHAPTER_NUMBER.match(name)):
        return "chapter_heading", name
    if match:
        if level == 1 and first_heading:
            return "title", name
        if level in (1, 2) and not explicit_chapters:
            return "chapter_heading", name
        return "section_heading", name
    return "paragraph", name

def parse_source(source: Source) -> dict:
    md = source.name.lower().endswith((".md", ".markdown", ".mdown"))
    lines = source.text.splitlines(keepends=True)
    def explicit_chapter(line: str) -> bool:
        bare=line.strip().lstrip("\ufeff")
        match=HEADING.fullmatch(bare) if md else PLAIN_LABELED_HEADING.fullmatch(bare)
        if not match:return False
        if md:return bool(CHAPTER_WORD.match(match.group(2)) or CHAPTER_NUMBER.match(match.group(2)))
        return match.group(1).lower()=="chapter"
    explicit = any(explicit_chapter(line) for line in lines)
    units = []
    pos = 0
    first_heading = True
    fence = None
    for line in lines:
        raw = line
        bare = raw.strip().lstrip("\ufeff")
        if md and re.match(r"^(?:\x60{3,}|~{3,})", bare):
            mark = bare[0]
            if fence == mark:
                fence = None
            elif fence is None:
                fence = mark
            kind, name = "paragraph", ""
        elif fence:
            kind, name = "paragraph", ""
        else:
            kind, name = label_line(raw, md=md, explicit_chapters=explicit, first_heading=first_heading)
        if md and HEADING.fullmatch(bare) and kind != "paragraph":
            first_heading = False
        begin, end = pos, pos + len(raw)
        pos = end
        if units and units[-1]["kind"] == kind and kind in ("paragraph", "whitespace"):
            units[-1]["end"] = end
        else:
            units.append({"kind": kind, "title": name if kind not in ("paragraph", "whitespace") else "", "start": begin, "end": end})
    assert pos == len(source.text)
    chapters, scenes = [], []
    chapter = scene = None
    scene_break_pending = False
    pending = []
    def new_chapter(title: str) -> dict:
        value = {"id": f"chapter-{len(chapters)+1:03d}", "title": title, "scene_ids": []}
        chapters.append(value)
        return value
    def new_scene(ch: dict, title: str) -> dict:
        value = {"id": f"{ch['id']}-scene-{len(ch['scene_ids'])+1:03d}", "chapter_id": ch["id"], "title": title, "unit_ids": []}
        scenes.append(value)
        ch["scene_ids"].append(value["id"])
        return value
    def assign(u: dict) -> None:
        assert chapter is not None and scene is not None
        u["chapter_id"], u["scene_id"] = chapter["id"], scene["id"]
        scene["unit_ids"].append(u["id"])
    for i, u in enumerate(units, 1):
        u["id"] = f"u{i:06d}"
        u["span"] = source.span(u.pop("start"), u.pop("end"))
        u["source_text"] = source.text[u["span"]["start"]:u["span"]["end"]]
        u["speakable"] = u["kind"] in SPEAKABLE
        kind = u["kind"]
        if kind in ("title", "part_heading"):
            pending.append(u)
            continue
        if kind == "whitespace" and (pending or chapter is None):
            pending.append(u)
            continue
        if kind == "chapter_heading":
            chapter = new_chapter(u["title"])
            scene = new_scene(chapter, "Opening scene")
            scene_break_pending = False
            for p in pending:
                assign(p)
            pending.clear()
            assign(u)
            continue
        if chapter is None:
            chapter = new_chapter("Front matter" if explicit else "Unchaptered work")
            scene = new_scene(chapter, "Opening scene")
        for p in pending:
            assign(p)
        pending.clear()
        if kind == "scene_heading":
            scene = new_scene(chapter, u["title"])
            scene_break_pending = False
        elif scene_break_pending and kind in SPEAKABLE:
            scene = new_scene(chapter, f"Scene {len(chapter['scene_ids'])+1}")
            scene_break_pending = False
        assign(u)
        if kind == "scene_break":
            scene_break_pending = True
    if pending:
        if chapter is None:
            chapter = new_chapter("Unchaptered work")
            scene = new_scene(chapter, "Opening scene")
        for p in pending:
            assign(p)
    # A trailing break may create an empty scene; it carries no narration.
    live_scenes = {s["id"] for s in scenes if s["unit_ids"]}
    scenes = [s for s in scenes if s["id"] in live_scenes]
    for ch in chapters:
        ch["scene_ids"] = [x for x in ch["scene_ids"] if x in live_scenes]
    assert "".join(u["source_text"] for u in units) == source.text
    return {"schema": SCHEMA, "preprocessor_version": VERSION,
            "source": {"name": source.name, "sha256": source.sha256, "characters": len(source.text),
                       "bytes": source.byte_offsets[-1], "encoding": "utf-8", "format": "markdown" if md else "text",
                       "offset_convention": "zero-based half-open Unicode code-point and UTF-8 byte offsets"},
            "chapters": chapters, "scenes": scenes, "units": units}

def candidates(source: Source, doc: dict) -> list[dict]:
    rows = []
    for u in doc["units"]:
        if not u["speakable"]:
            continue
        text, base = u["source_text"], u["span"]["start"]
        seen = set()
        def add(kind: str, left: int, right: int, options: list[str], reason: str) -> None:
            start, end = base + left, base + right
            sig = (kind, start, end)
            if sig in seen:
                return
            seen.add(sig)
            token = source.text[start:end]
            ident = f"p-{fingerprint([source.sha256, kind, start, end])[:20]}"
            rows.append({"id": ident, "unit_id": u["id"], "kind": kind, "token": token,
                         "span": source.span(start, end), "context": source.text[max(0, start-60):min(len(source.text), end+60)],
                         "options_for_review": options, "reason": reason, "review_status": "unreviewed"})
        roman_spans = set()
        if u["kind"] in ("chapter_heading", "part_heading", "scene_heading"):
            for m in re.finditer(r"\b(?:Chapter|Part|Scene)\s+([IVXLCDM]+)\b", text, re.I):
                val = m.group(1)
                if ROMAN.fullmatch(val.upper()):
                    l, r = m.span(1)
                    add("roman_heading", l, r, ["spoken ordinal/cardinal as appropriate", "as written"], "Roman numeral in structural heading; confirm intended reading.")
                    roman_spans.add((l, r))
            m = re.match(r"^\s*(?:#+\s*)?([IVXLCDM]+)[.)]\s+\S", text)
            if m and ROMAN.fullmatch(m.group(1)):
                l, r = m.span(1)
                add("roman_heading", l, r, ["spoken ordinal/cardinal as appropriate", "as written"], "Roman numeral chapter label.")
                roman_spans.add((l, r))
        for m in NUMBERS.finditer(text):
            add("number", *m.span(), ["cardinal/ordinal", "year, time or date if context warrants", "digits individually", "as written"],
                "Written numeric form is potentially context-sensitive.")
        initial_spans = set()
        for m in INITIALISM.finditer(text):
            if m.span() in roman_spans:
                continue
            add("initialism_or_acronym", *m.span(), ["letter by letter", "spoken acronym/word", "as written"],
                "Capitalized token may be an initialism, acronym, or emphasized word.")
            initial_spans.add(m.span())
        for m in WORD.finditer(text):
            token = m.group()
            if token.lower() in HOMOGRAPHS:
                add("contextual_homograph", *m.span(), HOMOGRAPHS[token.lower()], "Meaning/tense in this exact occurrence determines pronunciation.")
            if len(token)>1 and token[0].isupper() and not token.isupper() and token.lower() not in {"chapter","part","scene","the","a","an","i","and","but","it","he","she","they","we","you","this","that"}:
                add("possible_proper_name", *m.span(), ["review name/place pronunciation", "leave as written"], "Capitalization is only a heuristic; may be ordinary prose or title case.")
    return sorted(rows, key=lambda r:(r["span"]["start"], r["span"]["end"], r["kind"]))

def markup_operations(source: Source, u: dict) -> list[dict]:
    """Explicit nonspoken structural markup delimiters, never a lexical rewrite.

    Recognized: Markdown heading markers, paired emphasis/inline-code marks,
    and BOM. Literal/unpaired markers are retained, not guessed away. Scene
    separators are already non-speech units. All operations refer to raw source.
    """
    if not u["speakable"]:return []
    raw=u["source_text"];base=u["span"]["start"]
    marks={}
    def mark(a:int,b:int,reason:str)->None:
        if a<b:
            marks[(a,b)]=reason
    if raw.startswith("\ufeff"):mark(0,1,"UTF-8 BOM (not speech)")
    if u["kind"].endswith("heading") or u["kind"]=="title":
        m=re.match(r"^\ufeff?[ \t]{0,3}(#{1,6}[ \t]+)",raw)
        if m:mark(*m.span(1),"Markdown heading prefix")
        m=re.search(r"[ \t]+#+[ \t]*(?:\r?\n)?$",raw)
        if m:
            end=m.end()-len(raw[m.start():m.end()])+len(raw[m.start():m.end()].rstrip("\r\n"))
            mark(m.start(),end,"Markdown closing heading marks")
    paired=(r"(?<!\\)(\*\*|__)(?=\S)(.+?)(?<=\S)\1",r"(?<![\\*])([*_])(?=\S)([^\r\n]+?)(?<=\S)\1(?![*_])",r"(?<!\\)(`+)([^`\r\n]+)\1")
    for pattern in paired:
        for m in re.finditer(pattern,raw):
            delim=m.group(1);a,b=m.start(),m.end()-len(delim)
            # Ignore nested duplicate/overlapping mark ranges rather than remove twice.
            for left,right in ((a,a+len(delim)),(b,b+len(delim))):
                if not any(left<y and x<right for x,y in marks):mark(left,right,"Paired Markdown formatting delimiter")
    return [{"span":source.span(base+a,base+b),"reason":why,"action":"omit_nonspoken_markup"} for (a,b),why in sorted(marks.items())]

def pending_approval() -> dict:
    return {"status":"pending", "reviewer":None}

def blank_direction() -> dict:
    return {**{k: None for k in DIRECTION_FIELDS}, "approval": pending_approval()}

def template_plan(doc: dict) -> dict:
    narr = [u for u in doc["units"] if u["speakable"]]
    return {"schema":SCHEMA, "source_sha256":doc["source"]["sha256"], "status":"draft",
            "book_direction": blank_direction(),
            "renderer":{"engine":None,"model":None,"model_revision":None,"settings":{},"text_policy":"markdown_structural" if doc["source"]["format"]=="markdown" else "raw_exact_source"},
            "pronunciation_policy":{"as_written_for_unlisted_candidates":False,"approval":pending_approval()},
            "chapters":{c["id"]:blank_direction() for c in doc["chapters"]},
            "scenes":{s["id"]:blank_direction() for s in doc["scenes"]},
            "beats":[{"id":f"beat-{u['id']}","unit_id":u["id"],"span":dict(u["span"]),"direction":blank_direction()} for u in narr],
            "speaker_spans":[{"id":f"speaker-{u['id']}","unit_id":u["id"],"span":dict(u["span"]),"speaker":"narrator","voice_id":None,"approval":pending_approval()} for u in narr]}

def approved(value: Any) -> bool:
    return isinstance(value, dict) and value.get("status")=="approved" and isinstance(value.get("reviewer"), str) and bool(value["reviewer"].strip())

def nonempty(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())

def check_direction(value: Any, where: str, errors: list[str], blockers: list[str]) -> None:
    if not isinstance(value, dict):
        blockers.append(f"Missing direction: {where}")
        return
    if not approved(value.get("approval")):
        blockers.append(f"Direction needs explicit reviewer approval: {where}")
    for k in DIRECTION_FIELDS:
        val=value.get(k)
        if k.endswith("_ms"):
            if val is None:
                blockers.append(f"Missing direction field {where}.{k}")
            elif type(val) not in (int,float) or not 0<=val<=60000:
                errors.append(f"Invalid nonnegative pause in milliseconds: {where}.{k}")
        elif not nonempty(val):
            blockers.append(f"Missing direction field {where}.{k}")

def validate_plan(source: Source, doc: dict, plan: Any, lexicon: Any = None) -> tuple[dict, dict, dict, list[dict]]:
    errors, blockers = [], []
    if not isinstance(plan, dict):
        return {"errors":["Plan must be a JSON object"],"blockers":[],"render_ready":False,"structurally_valid":False}, {}, {}, []
    if plan.get("schema")!=SCHEMA:
        errors.append("Plan schema mismatch.")
    if plan.get("source_sha256")!=source.sha256:
        errors.append("Plan source hash mismatch.")
    if plan.get("status")!="approved":
        blockers.append("Book plan status is not explicitly approved.")
    check_direction(plan.get("book_direction"), "book", errors, blockers)
    ren = plan.get("renderer")
    if not isinstance(ren,dict):
        blockers.append("Missing renderer provenance.")
    else:
        for key in ("engine","model","model_revision"):
            if not nonempty(ren.get(key)):
                blockers.append(f"Missing renderer.{key}")
        if not isinstance(ren.get("settings"),dict):
            errors.append("renderer.settings must be a JSON object.")
        if ren.get("text_policy") not in ("raw_exact_source","markdown_structural"):
            errors.append("Unsupported text policy; use raw_exact_source or markdown_structural plus approved exact-span overrides.")
        elif ren.get("text_policy")=="raw_exact_source" and doc["source"]["format"]=="markdown" and any(u.get("formatting_operations") for u in doc["units"]):
            blockers.append("Markdown includes recognized nonspoken markup; review markdown_structural text policy.")
        elif ren.get("text_policy")=="markdown_structural" and doc["source"]["format"]!="markdown":
            errors.append("markdown_structural policy is only valid for a Markdown source.")
    pron = plan.get("pronunciation_policy")
    if not isinstance(pron,dict) or pron.get("as_written_for_unlisted_candidates") is not True or not approved(pron.get("approval")):
        blockers.append("Explicitly review baseline pronunciation policy (unlisted candidates remain as written).")
    byunit={u["id"]:u for u in doc["units"] if u["speakable"]}
    for collection, expected in (("chapters",doc["chapters"]),("scenes",doc["scenes"])):
        d=plan.get(collection)
        if not isinstance(d,dict):
            blockers.append(f"Missing {collection} directions"); d={}
        valid={x["id"] for x in expected}
        for k in sorted(set(d)-valid):
            errors.append(f"Unknown {collection} ID {k}")
        for entity in expected:
            check_direction(d.get(entity["id"]),entity["id"],errors,blockers)

    def cover(key: str, kind: str) -> dict:
        grouped=defaultdict(list)
        values=plan.get(key)
        if not isinstance(values,list):
            errors.append(f"{key} must be a list."); values=[]
        ids=set()
        for s in values:
            if not isinstance(s,dict):
                errors.append(f"Invalid {kind} entry");continue
            ident=s.get("id")
            if not nonempty(ident) or ident in ids:
                errors.append(f"Missing or duplicated {kind} ID: {ident}")
            else:ids.add(ident)
            uid=s.get("unit_id")
            u=byunit.get(uid) if isinstance(uid,str) else None
            sp=s.get("span")
            if u is None or not source.check_span(sp):
                errors.append(f"{kind} {ident} has invalid unit or immutable span");continue
            if not u["span"]["start"]<=sp["start"]<sp["end"]<=u["span"]["end"]:
                errors.append(f"{kind} {ident} outside unit or empty");continue
            if kind=="beat":
                check_direction(s.get("direction"),str(ident),errors,blockers)
            else:
                if not nonempty(s.get("speaker")) or not nonempty(s.get("voice_id")):
                    blockers.append(f"Speaker or voice not selected: {ident}")
                if not approved(s.get("approval")):
                    blockers.append(f"Speaker span needs explicit reviewer approval: {ident}")
            grouped[uid].append(s)
        for uid,u in byunit.items():
            group=sorted(grouped.get(uid,[]),key=lambda x:x["span"]["start"])
            cursor=u["span"]["start"]
            for s in group:
                sp=s["span"]
                if sp["start"]<cursor:
                    errors.append(f"Overlapping {kind} spans in {uid}")
                elif sp["start"]>cursor:
                    blockers.append(f"Missing {kind} coverage in {uid} [{cursor},{sp['start']})")
                cursor=max(cursor,sp["end"])
            if cursor!=u["span"]["end"]:
                blockers.append(f"Missing {kind} coverage in {uid} [{cursor},{u['span']['end']})")
            grouped[uid]=group
        return grouped

    beats=cover("beats","beat")
    speakers=cover("speaker_spans","speaker")
    cs={c["id"]:c for c in candidates(source,doc)}
    overrides=[]
    if lexicon is not None:
        if not isinstance(lexicon,dict) or lexicon.get("schema")!=SCHEMA or lexicon.get("source_sha256")!=source.sha256:
            errors.append("Lexicon schema or source hash mismatch.")
        else:
            values=lexicon.get("overrides")
            if not isinstance(values,list):
                errors.append("lexicon.overrides must be a list.");values=[]
            ids=set()
            for v in values:
                if not isinstance(v,dict):
                    errors.append("Invalid lexicon override");continue
                ident=v.get("id");sp=v.get("span")
                if not nonempty(ident) or ident in ids:
                    errors.append(f"Missing or duplicated override ID: {ident}");continue
                ids.add(ident)
                uid=v.get("unit_id")
                u=byunit.get(uid) if isinstance(uid,str) else None
                if u is None or not source.check_span(sp) or not u["span"]["start"]<=sp["start"]<sp["end"]<=u["span"]["end"]:
                    errors.append(f"Override {ident} has invalid immutable span/unit");continue
                if v.get("candidate_id") is not None:
                    candidate=cs.get(v["candidate_id"])
                    if candidate is None or candidate["span"]!=sp or candidate["unit_id"]!=uid:
                        errors.append(f"Override {ident} does not match candidate exact span");continue
                approval=v.get("approval")
                status=approval.get("status") if isinstance(approval,dict) else None
                if status in ("rejected","as_written") and nonempty(approval.get("reviewer")):
                    continue
                if not approved(approval):
                    blockers.append(f"Pronunciation proposal not reviewed and will not be applied: {ident}");continue
                if not nonempty(v.get("replacement")):
                    errors.append(f"Approved override {ident} requires nonempty replacement (deletion is not supported).");continue
                if v.get("source_text")!=source.text[sp["start"]:sp["end"]]:
                    errors.append(f"Approved override {ident} exact source_text mismatch.");continue
                if not nonempty(v.get("reason")):
                    errors.append(f"Approved override {ident} requires a pronunciation reason.");continue
                overrides.append(v)
    overrides.sort(key=lambda r:r["span"]["start"])
    last=-1
    for v in overrides:
        sp=v["span"];uid=v["unit_id"]
        if sp["start"]<last:
            errors.append(f"Overlapping approved override: {v['id']}")
        last=max(last,sp["end"])
        if not any(b["span"]["start"]<=sp["start"] and sp["end"]<=b["span"]["end"] for b in beats.get(uid,[])) or not any(s["span"]["start"]<=sp["start"] and sp["end"]<=s["span"]["end"] for s in speakers.get(uid,[])):
            errors.append(f"Override {v['id']} crosses an uncovered beat or speaker boundary.")
        if isinstance(ren,dict) and ren.get("text_policy")=="markdown_structural" and any(sp["start"]<op["span"]["end"] and op["span"]["start"]<sp["end"] for op in byunit[uid].get("formatting_operations",[])):
            errors.append(f"Override {v['id']} overlaps nonspoken Markdown markup.")
    report={"schema":SCHEMA,"errors":errors,"blockers":blockers,"structurally_valid":not errors,
            "render_ready":not errors and not blockers,"speakable_units":len(byunit),"approved_overrides":len(overrides)}
    return report, beats, speakers, overrides

def fragment_queue(source: Source, doc: dict, plan: dict, report: dict, beats: dict, speakers: dict, overrides: list[dict]) -> list[dict]:
    """Draft queues remain source-exact even when a proposed plan has coverage gaps.

    Cache keys are issued only when every declared requirement and approval passes.
    Invalid plans must never produce render-ready work or substitutions.
    """
    queue=[]
    ready=report["render_ready"]
    for u in doc["units"]:
        if not u["speakable"]:
            continue
        uid=u["id"];sp=u["span"]
        if not ready:
            queue.append({"unit_id":uid,"chapter_id":u["chapter_id"],"scene_id":u["scene_id"],"kind":u["kind"],
                          "span":sp,"text_exact":u["source_text"],"render_text":u["source_text"],
                          "beat_id":None,"speaker_id":None,"voice_id":None,"approved_override_ids":[],"cache_key":None,
                          "render_ready":False})
            continue
        boundaries=sorted({sp["start"],sp["end"]} | {z["span"][p] for z in beats[uid]+speakers[uid] for p in ("start","end")})
        for a,b in zip(boundaries,boundaries[1:]):
            beat=next(z for z in beats[uid] if z["span"]["start"]<=a and b<=z["span"]["end"])
            speaker=next(z for z in speakers[uid] if z["span"]["start"]<=a and b<=z["span"]["end"])
            vs=[v for v in overrides if v["unit_id"]==uid and a<=v["span"]["start"] and v["span"]["end"]<=b]
            exact=source.text[a:b];edited=[];cursor=a
            formats=[]
            if plan["renderer"]["text_policy"]=="markdown_structural":
                for op in u.get("formatting_operations",[]):
                    left=max(a,op["span"]["start"]);right=min(b,op["span"]["end"])
                    if left<right:formats.append({**op,"span":source.span(left,right)})
            actions=sorted([(v["span"],v["replacement"]) for v in vs]+[(op["span"],"") for op in formats],key=lambda x:x[0]["start"])
            for action, replacement in actions:
                edited.extend([source.text[cursor:action["start"]],replacement])
                cursor=action["end"]
            edited.append(source.text[cursor:b])
            rendered="".join(edited)
            provenance={"preprocessor_version":VERSION,"schema":SCHEMA,"source_sha256":source.sha256,"span":source.span(a,b),
                        "unit_id":uid,"chapter_id":u["chapter_id"],"scene_id":u["scene_id"],
                        "renderer":plan["renderer"],"book_direction":plan["book_direction"],"chapter_direction":plan["chapters"][u["chapter_id"]],
                        "scene_direction":plan["scenes"][u["scene_id"]],"beat":beat,"speaker":speaker,
                        "pronunciation_policy":plan["pronunciation_policy"],"approved_overrides":vs,"formatting_operations":formats,"render_text_sha256":sha_text(rendered)}
            queue.append({"unit_id":uid,"chapter_id":u["chapter_id"],"scene_id":u["scene_id"],"kind":u["kind"],
                          "span":source.span(a,b),"text_exact":exact,"render_text":rendered,"beat_id":beat["id"],"speaker_id":speaker["id"],
                          "voice_id":speaker["voice_id"],"approved_override_ids":[v["id"] for v in vs],"formatting_operations":formats,
                          "cache_key":fingerprint(provenance),"cache_provenance":provenance,"render_ready":True})
    for i,r in enumerate(queue,1):
        r["sequence"]=i
    return queue

def build(source: Source, plan: Any = None, lexicon: Any = None) -> tuple[dict, dict, list[dict], dict]:
    doc=parse_source(source)
    if doc["source"]["format"]=="markdown":
        for u in doc["units"]:u["formatting_operations"]=markup_operations(source,u)
    doc["pronunciation_candidates"]=candidates(source,doc)
    plan=template_plan(doc) if plan is None else plan
    report,beats,speakers,overrides=validate_plan(source,doc,plan,lexicon)
    queue=fragment_queue(source,doc,plan,report,beats,speakers,overrides)
    doc["validation"]=report
    doc["plan_sha256"]=fingerprint(plan)
    doc["lexicon_sha256"]=fingerprint(lexicon) if lexicon is not None else None
    doc["queue_sha256"]=fingerprint(queue)
    doc["queue"]=queue
    return doc,plan,queue,report

CSV_FIELDS=("sequence","chapter_id","scene_id","unit_id","kind","start","end","byte_start","byte_end","source_span_sha256",
            "beat_id","speaker_id","voice_id","text_exact","render_text","approved_override_ids","cache_key","render_ready")
def write_queue_csv(path: Path, queue: list[dict]) -> None:
    with path.open("w",encoding="utf-8",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=CSV_FIELDS)
        writer.writeheader()
        for r in queue:
            values={k:r.get(k) for k in CSV_FIELDS}
            values.update({k:r["span"][k] for k in ("start","end","byte_start","byte_end")})
            values["source_span_sha256"]=r["span"]["sha256"]
            values["approved_override_ids"]=canonical(r["approved_override_ids"])
            writer.writerow(values)

def summary(doc: dict) -> str:
    report=doc["validation"]
    counts=defaultdict(int)
    for c in doc["pronunciation_candidates"]:counts[c["kind"]]+=1
    lines=["# Audiobook preparation summary","",
           f"Source: {doc['source']['name']} ({doc['source']['bytes']} bytes; SHA-256 {doc['source']['sha256']})",
           f"Chapters: {len(doc['chapters'])}; scenes: {len(doc['scenes'])}; speech units: {report.get('speakable_units',0)}.",
           f"Queue rows: {len(doc['queue'])}. Render ready: {'YES (explicit supplied reviews)' if report['render_ready'] else 'NO — draft or invalid plan'}.",
           "Pronunciation candidates are suggestions only; no inferred change or inferred emotional direction is approved.",
           f"Approved exact-span overrides in declared lexicon: {report.get('approved_overrides',0)}. Draft queue remains as-written.",
           "", "## Pronunciation review inventory"]
    lines += [f"- {name}: {count}" for name,count in sorted(counts.items())] or ["- None detected; heuristics are not exhaustive."]
    lines += ["","## Validation","",f"Structural errors: {len(report['errors'])}; review/coverage blockers: {len(report['blockers'])}."]
    lines += [f"- ERROR: {e}" for e in report["errors"]] + [f"- REVIEW: {e}" for e in report["blockers"]]
    return "\n".join(lines)+"\n"

def ensure_no_input_overwrite(paths: list[Path], outputs: list[Path]) -> None:
    src={p.resolve() for p in paths if p is not None}
    for p in outputs:
        if p.resolve() in src:
            raise ValueError(f"Output would overwrite an input: {p}")

def main(argv: list[str] | None = None) -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="command",required=True)
    prep=sub.add_parser("prepare",help="Create source-preserving sidecar, draft or approved queue, review summary, and plan template.")
    prep.add_argument("source",type=Path)
    prep.add_argument("--out",type=Path,required=True)
    prep.add_argument("--plan",type=Path)
    prep.add_argument("--lexicon",type=Path)
    validation=sub.add_parser("validate",help="Rebuild and validate supplied directions, approvals, source spans and cache provenance.")
    validation.add_argument("source",type=Path)
    validation.add_argument("--plan",type=Path,required=True)
    validation.add_argument("--lexicon",type=Path)
    validation.add_argument("--sidecar",type=Path,help="Compare previously produced sidecar against a deterministic rebuild.")
    validation.add_argument("--allow-draft",action="store_true",help="Permit review blockers; still fail structural errors.")
    args=parser.parse_args(argv)
    try:
        source=Source.read(args.source)
        plan=load_json(args.plan) if args.plan else None
        lex=load_json(args.lexicon) if args.lexicon else None
        doc,plan,queue,report=build(source,plan,lex)
        if args.command=="prepare":
            out=args.out
            outputs=[out/"narration-sidecar.json",out/"narration-queue.csv",out/"review-summary.md",out/"direction-plan.template.json",out/"pronunciation-lexicon.template.json"]
            ensure_no_input_overwrite([args.source,args.plan,args.lexicon],outputs)
            out.mkdir(parents=True,exist_ok=True)
            save_json(outputs[0],doc);write_queue_csv(outputs[1],queue);outputs[2].write_text(summary(doc),encoding="utf-8")
            # Never overwrite a template someone may already be editing.
            if not outputs[3].exists():save_json(outputs[3],template_plan(doc))
            if not outputs[4].exists():save_json(outputs[4],{"schema":SCHEMA,"source_sha256":source.sha256,"overrides":[]})
            print(json.dumps({"render_ready":report["render_ready"],"structurally_valid":report["structurally_valid"],
                              "chapters":len(doc["chapters"]),"scenes":len(doc["scenes"]),"queue_rows":len(queue),"candidate_count":len(doc["pronunciation_candidates"]),"output":str(out)},ensure_ascii=False))
            return 0 if report["structurally_valid"] else 1
        if args.sidecar:
            saved=load_json(args.sidecar)
            if saved!=doc:
                report["errors"].append("Sidecar mismatch: source, queue cache keys/provenance, or supplied plan/lexicon changed.")
                report["structurally_valid"]=False;report["render_ready"]=False
        print(json.dumps(report,ensure_ascii=False,indent=2))
        return 0 if report["structurally_valid"] and (report["render_ready"] or args.allow_draft) else 1
    except (OSError,ValueError,TypeError,KeyError) as exc:
        print(f"ERROR: {exc}",file=sys.stderr)
        return 2

if __name__=="__main__":
    raise SystemExit(main())
