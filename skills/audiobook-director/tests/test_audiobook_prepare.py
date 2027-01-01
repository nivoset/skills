"""Synthetic unit and acceptance tests for the portable preprocessing tools."""
from __future__ import annotations
import copy
import csv
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SKILL=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(SKILL/"scripts"))
from audiobook_prepare import (SCHEMA,Source,build,canonical,candidates,fingerprint,parse_source,sha_text,template_plan,
                               markup_operations)
from legacy_plan_adapter import align,adapt_direction,adapt_lexicon
from compile_legacy_queue import compile_queue,review_template,REQUIRED_SECTIONS

FIXTURE=Path(__file__).parent/"fixtures"/"brass_clock.md"
APP={"status":"approved","reviewer":"Synthetic QA Reviewer"}
DIR={"delivery":"clear and measured","pace":"medium","emotion":"curious","intent":"tell the story","pause_before_ms":120,
     "pause_after_ms":250,"approval":APP}

def approved_plan(source):
    doc,p,_,_=build(source)
    p["status"]="approved"
    p["book_direction"]=copy.deepcopy(DIR)
    p["renderer"].update(engine="synthetic-engine",model="model-a",model_revision="1.0",settings={"speed":1,"language":"en"})
    p["pronunciation_policy"]={"as_written_for_unlisted_candidates":True,"approval":copy.deepcopy(APP)}
    for key in ("chapters","scenes"):
        p[key]={x:copy.deepcopy(DIR) for x in p[key]}
    for x in p["beats"]:x["direction"]=copy.deepcopy(DIR)
    for x in p["speaker_spans"]:x.update(speaker="narrator",voice_id="voice-a",approval=copy.deepcopy(APP))
    return p

def lexicon_for(source,candidate,replacement,approval=APP):
    return {"schema":SCHEMA,"source_sha256":source.sha256,"overrides":[{"id":"pron-1","candidate_id":candidate["id"],"unit_id":candidate["unit_id"],
            "span":copy.deepcopy(candidate["span"]),"source_text":candidate["token"],"replacement":replacement,
            "reason":"Exact occurrence has been reviewed in its sentence context.","approval":copy.deepcopy(approval)}]}

class PreparationTests(unittest.TestCase):
    def setUp(self):
        self.source=Source.read(FIXTURE)

    def test_exact_unicode_crlf_bom_round_trip_and_byte_boundaries(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"crlf.md"
            raw="\ufeff# Book\r\n\r\n## Chapter 1: First\r\n\r\nÉmile smiled 🐈.\r\n\r\n* * *\r\n".encode("utf8")
            p.write_bytes(raw)
            source=Source.read(p);doc=parse_source(source)
            self.assertEqual(source.sha256,hashlib.sha256(raw).hexdigest())
            self.assertEqual("".join(x["source_text"] for x in doc["units"]).encode("utf8"),raw)
            self.assertEqual([x["span"]["start"] for x in doc["units"]],[0]+[x["span"]["end"] for x in doc["units"][:-1]])
            for u in doc["units"]:
                sp=u["span"]
                self.assertEqual(raw[sp["byte_start"]:sp["byte_end"]].decode("utf8"),u["source_text"])
                self.assertTrue(source.check_span(sp))
            self.assertEqual(p.read_bytes(),raw)

    def test_chapters_scenes_and_nonspoken_separators(self):
        doc,plan,q,report=build(self.source)
        self.assertEqual(len(doc["chapters"]),2)
        self.assertEqual(len(doc["scenes"]),3)
        breaks=[u for u in doc["units"] if u["kind"]=="scene_break"]
        self.assertEqual(len(breaks),1)
        self.assertFalse(breaks[0]["speakable"])
        self.assertNotIn(breaks[0]["id"],[r["unit_id"] for r in q])
        self.assertEqual(doc["units"][0]["chapter_id"],doc["chapters"][0]["id"])

    def test_plain_text_chapter_detection_ignores_prose_mentions(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"book.txt"
            p.write_bytes(b"Chapter 1 - In the Hall\n\nChapter one is her favorite chapter, she said.\n\nScene III\n\nHe read the note.\n")
            doc=parse_source(Source.read(p))
            self.assertEqual(len(doc["chapters"]),1)
            self.assertEqual(len(doc["scenes"]),2)
            self.assertTrue(any(u["kind"]=="paragraph" and u["source_text"].startswith("Chapter one is") for u in doc["units"]))

    def test_pronunciation_context_inventory_and_no_automatic_substitutions(self):
        doc,p,q,r=build(self.source)
        c=doc["pronunciation_candidates"]
        self.assertEqual([x["token"] for x in c if x["kind"]=="roman_heading"],["II","IV"])
        self.assertTrue(any(x["token"]=="Émile" and x["kind"]=="possible_proper_name" for x in c))
        reads=[x for x in c if x["kind"]=="contextual_homograph" and x["token"].lower()=="read"]
        self.assertEqual(len(reads),2)
        self.assertEqual(len({x["id"] for x in reads}),2)
        self.assertTrue(all(self.source.check_span(x["span"]) for x in reads))
        self.assertIn("yesterday",reads[0]["context"])
        self.assertIn("now",reads[1]["context"])
        self.assertTrue(any(x["kind"]=="number" and x["token"]=="3:15 PM" for x in c))
        self.assertTrue(any(x["kind"]=="initialism_or_acronym" and x["token"]=="U.S.A." for x in c))
        self.assertFalse(r["render_ready"])
        self.assertTrue(r["structurally_valid"])
        self.assertTrue(all(x["render_text"]==x["text_exact"] and x["cache_key"] is None for x in q))

    def test_approved_exact_occurrence_only_and_markdown_formatting(self):
        doc,_,_,_=build(self.source)
        c=next(x for x in doc["pronunciation_candidates"] if x["token"]=="read")
        p=approved_plan(self.source)
        lex=lexicon_for(self.source,c,"red")
        d,_,q,r=build(self.source,p,lex)
        self.assertTrue(r["render_ready"],r)
        self.assertTrue(all(x["render_ready"] and x["cache_key"] for x in q))
        actual="".join(x["render_text"] for x in q)
        self.assertIn("Iona red the note yesterday",actual)
        self.assertIn("“Read it now,”",actual)
        self.assertNotIn("###",actual)
        self.assertIn("#", "".join(x["text_exact"] for x in q))
        self.assertEqual("".join(u["source_text"] for u in d["units"]),self.source.text)
        self.assertEqual(sum(len(x["approved_override_ids"]) for x in q),1)
        self.assertTrue(all(x["cache_key"]==fingerprint(x["cache_provenance"]) for x in q))

    def test_paired_inline_markup_explicit_while_literal_asterisk_preserved(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"book.md"
            p.write_bytes(b"# Book\n\n## First\n\n**wise** *friend* and literal 3 * 4.\n")
            source=Source.read(p)
            doc,_,q,r=build(source,approved_plan(source))
            self.assertTrue(r["render_ready"],r)
            quoted=next(x for x in q if "wise" in x["render_text"])
            self.assertIn("wise friend",quoted["render_text"])
            self.assertIn("3 * 4",quoted["render_text"])
            self.assertIn("**wise**",quoted["text_exact"])
            self.assertEqual(len(quoted["formatting_operations"]),4)

    def test_pending_override_cannot_change_render_text(self):
        doc,_,_,_=build(self.source)
        c=next(x for x in doc["pronunciation_candidates"] if x["token"]=="read")
        lex=lexicon_for(self.source,c,"red",{"status":"pending","reviewer":None})
        _,_,q,r=build(self.source,approved_plan(self.source),lex)
        self.assertFalse(r["render_ready"])
        self.assertEqual(r["approved_overrides"],0)
        self.assertTrue(any("not reviewed" in x for x in r["blockers"]))
        self.assertTrue(all(x["render_text"]==x["text_exact"] for x in q))

    def test_missing_direction_and_speaker_coverage_blocks_render(self):
        p=approved_plan(self.source)
        p["beats"].pop()
        p["speaker_spans"].pop(0)
        p["book_direction"]["emotion"]=None
        _,_,q,r=build(self.source,p)
        self.assertFalse(r["render_ready"])
        self.assertTrue(any("Missing beat coverage" in x for x in r["blockers"]))
        self.assertTrue(any("Missing speaker coverage" in x for x in r["blockers"]))
        self.assertTrue(any("book.emotion" in x for x in r["blockers"]))
        self.assertTrue(all(x["cache_key"] is None for x in q))

    def test_hash_span_approval_and_candidate_mismatch(self):
        doc,_,_,_=build(self.source)
        c=next(x for x in doc["pronunciation_candidates"] if x["token"]=="read")
        p=approved_plan(self.source)
        p["source_sha256"]="0"*64
        lex=lexicon_for(self.source,c,"red")
        lex["overrides"][0]["candidate_id"]="missing"
        _,_,_,r=build(self.source,p,lex)
        self.assertFalse(r["structurally_valid"])
        self.assertTrue(any("source hash" in x for x in r["errors"]))
        self.assertTrue(any("candidate exact span" in x for x in r["errors"]))

    def test_overlapping_reviewed_overrides_rejected(self):
        doc,_,_,_=build(self.source)
        c=next(x for x in doc["pronunciation_candidates"] if x["token"]=="read")
        lex=lexicon_for(self.source,c,"red")
        dupe=copy.deepcopy(lex["overrides"][0]);dupe["id"]="pron-2";dupe["replacement"]="reed"
        lex["overrides"].append(dupe)
        _,_,q,r=build(self.source,approved_plan(self.source),lex)
        self.assertFalse(r["structurally_valid"])
        self.assertTrue(any("Overlapping approved override" in x for x in r["errors"]))
        self.assertTrue(all(row["render_text"]==row["text_exact"] for row in q))

    def test_cache_determinism_and_provenance_changes(self):
        p=approved_plan(self.source)
        a=build(self.source,p)[2];b=build(self.source,p)[2]
        self.assertEqual(a,b)
        change=copy.deepcopy(p);change["renderer"]["model_revision"]="2"
        c=build(self.source,change)[2]
        self.assertTrue(all(x["cache_key"]!=y["cache_key"] for x,y in zip(a,c)))
        change=copy.deepcopy(p);change["speaker_spans"][0]["voice_id"]="voice-b"
        d=build(self.source,change)[2]
        self.assertNotEqual(a[0]["cache_key"],d[0]["cache_key"])
        self.assertEqual(a[1]["cache_key"],d[1]["cache_key"])
        change=copy.deepcopy(p);change["beats"][0]["direction"]["pace"]="slow"
        e=build(self.source,change)[2]
        self.assertNotEqual(a[0]["cache_key"],e[0]["cache_key"])

    def test_validate_cli_detects_tampered_sidecar(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);p=root/"approved.json";p.write_text(json.dumps(approved_plan(self.source)),encoding="utf8")
            script=SKILL/"scripts"/"audiobook_prepare.py"
            def run(*args):return subprocess.run([sys.executable,str(script),*map(str,args)], capture_output=True,text=True)
            a=run("prepare",FIXTURE,"--out",root,"--plan",p)
            self.assertEqual(a.returncode,0,a.stderr)
            sc=root/"narration-sidecar.json"
            with (root/"narration-queue.csv").open(encoding="utf8",newline="") as f:
                rows=list(csv.DictReader(f))
            self.assertTrue(all(x["cache_key"] for x in rows))
            self.assertEqual(run("validate",FIXTURE,"--plan",p,"--sidecar",sc).returncode,0)
            data=json.loads(sc.read_text(encoding="utf8"));data["queue"][0]["cache_key"]="fake";sc.write_text(json.dumps(data),encoding="utf8")
            self.assertEqual(run("validate",FIXTURE,"--plan",p,"--sidecar",sc).returncode,1)

class LegacyTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        f=Path(self.temp.name)/"legacy.md"
        f.write_bytes("# The Key\n\n## Part I — Morning\n\n### 1. The Lock\n\nÉmile **read** the card. ______\n\n* * *\n\nRead it now.\n".encode("utf8"))
        self.source=Source.read(f)
        self.legacy=[{"number":1,"title":"The Lock","segments":[
            {"type":"speech","text":"The Key"},{"type":"speech","text":"Part I — Morning"},
            {"type":"speech","text":"Chapter 1. The Lock."},{"type":"speech","id":"explicit-4","text":"Émile read the card. blank"},
            {"type":"pause","seconds":1.2},{"type":"speech","text":"Read it now."}]}]
        self.manifest={"source_sha256":self.source.sha256,"chapter_count":1,"segments":6,"commit":"synthetic"}
    def tearDown(self):self.temp.cleanup()
    def test_alignment_and_exact_override_never_maps_generated_words(self):
        a=align(self.source,self.legacy,self.manifest)
        ids=[x["id"] for x in a["segments"]]
        self.assertEqual(ids,["c01-s0001","c01-s0002","c01-s0003","explicit-4","c01-s0005","c01-s0006"])
        leg=a["segments"][3]["spoken_text"];start=leg.index("read")
        v={"id":"read-1","segment_id":"explicit-4","start":start,"end":start+4,"source_text":"read",
           "replacement":"red","reason":"Past tense, exact occurrence.","approval":APP}
        # The legacy renderer's inserted word Chapter is not an exact raw occurrence.
        bad={"id":"generated","segment_id":"c01-s0003","start":0,"end":7,"source_text":"Chapter",
             "replacement":"Other","reason":"Synthetic test","approval":APP}
        lex,unknown=adapt_lexicon(self.source,a,{"source_sha256":self.source.sha256,"overrides":[v,bad]})
        self.assertEqual(len(lex["overrides"]),1)
        self.assertEqual(len(unknown),1)
        mapped=lex["overrides"][0];self.assertEqual(self.source.text[mapped["span"]["start"]:mapped["span"]["end"]],"read")
        self.assertEqual(mapped["legacy_occurrence"]["segment_id"],"explicit-4")
        self.assertEqual(unknown[0]["id"],"generated")

    def test_legacy_mismatch_fails_closed(self):
        m=copy.deepcopy(self.manifest);m["source_sha256"]="bad"
        with self.assertRaisesRegex(ValueError,"exact manuscript"):align(self.source,self.legacy,m)
        legacy=copy.deepcopy(self.legacy);legacy[0]["segments"][3]["text"]="wrong text"
        with self.assertRaisesRegex(ValueError,"does not match exactly"):align(self.source,legacy,self.manifest)

    def test_ranges_preserve_pending_and_reject_overlap(self):
        a=align(self.source,self.legacy,self.manifest)
        score={"source_sha256":self.source.sha256,"beat_ranges":[{"start_id":"c01-s0001","end_id":"explicit-4","direction":DIR}]}
        plan=adapt_direction(self.source,a,score)
        self.assertEqual(plan["status"],"draft")
        self.assertEqual(plan["beats"][0]["legacy_segment_id"],"c01-s0001")
        self.assertEqual(plan["beats"][-1]["direction"]["approval"]["status"],"pending")
        score["beat_ranges"].append({"start_id":"c01-s0002","end_id":"explicit-4","direction":DIR})
        with self.assertRaisesRegex(ValueError,"Overlapping"):adapt_direction(self.source,a,score)

    def make_score(self):
        alignment=align(self.source,self.legacy,self.manifest)
        direction={"delivery":"clear","pace":.98,"emotion":"curious","intent":"discover","voice_id":"voice-a",
                   "speed":.98,"sentence_pause":.27,"clause_pause":.12,"pause_before_ms":90,"pause_after_ms":280,
                   "approval":{"status":"draft"}}
        rows=[]
        for i,s in enumerate(alignment["segments"]):
            row={"id":s["id"],"chapter":1,"scene_id":"late" if i==5 else "early","beat_id":"late-beat" if i==5 else "early-beat","source_type":s["type"]}
            if s["type"]=="pause":row["seconds"]=s["seconds"]
            else:
                row.update(source_text_sha256=s["spoken_sha256"],source_codepoint_length=len(s["spoken_text"]),direction=copy.deepcopy(direction),
                           speaker_spans=[{"start":0,"end":len(s["spoken_text"]),"speaker":None if i==3 else "narrator",
                                           "confidence":"unresolved_context" if i==3 else "narration","voice_id":"voice-a"}])
            rows.append(row)
        a,b,c=alignment["segments"][0]["id"],alignment["segments"][-2]["id"],alignment["segments"][-1]["id"]
        score={"schema":"project-director-score/1","book_direction":{"source_sha256":self.source.sha256,"approval":{"status":"draft"}},
               "chapters":[{"chapter":1,"title":"The Lock","start_id":a,"end_id":c}],
               "scenes":[{"id":"early","start_id":a,"end_id":b},{"id":"late","start_id":c,"end_id":c}],
               "beats":[{"beat_id":"early-beat","start_id":a,"end_id":b},{"beat_id":"late-beat","start_id":c,"end_id":c}],"rows":rows}
        text=alignment["segments"][3]["spoken_text"];i=text.index("read")
        occurrences={"source_sha256":self.source.sha256,"overrides":[{"id":"synthetic-pron","segment_id":"explicit-4","start":i,"end":i+4,
                        "source_text":"read","replacement":"red","reason":"Reviewed past tense","approval":APP}]}
        return alignment,score,occurrences

    def test_legacy_compiler_draft_and_approved_projection_with_source_pauses(self):
        a,s,o=self.make_score()
        draft,review,_=compile_queue(self.source,self.legacy,self.manifest,s,o)
        self.assertFalse(draft["validation"]["render_ready"])
        self.assertEqual(draft["validation"]["unresolved_speaker_spans"],1)
        self.assertEqual([x["render_text"] for x in draft["queue"]],[x["spoken_text"] for x in a["segments"] if x["type"]=="speech"])
        self.assertEqual(len(draft["queue"]),5)
        self.assertEqual(draft["structural_pause_count"],1)
        review.update(approval=APP,reviewed_sections=sorted(REQUIRED_SECTIONS),pronunciation_reviewer="Synthetic pronunciation specialist",allow_unresolved_speaker_narration=True)
        review["renderer"].update(engine="kokoro-onnx",model="synthetic",model_revision="1",settings={"scene_break_pause_ms":0})
        approved,_,_=compile_queue(self.source,self.legacy,self.manifest,s,o,review)
        self.assertTrue(approved["validation"]["render_ready"])
        q=approved["queue"]
        self.assertEqual(q[2]["render_text"],"Chapter 1. The Lock.")
        self.assertEqual(q[3]["render_text"],"Émile red the card. blank")
        self.assertIn("**read**",q[3]["text_exact"])
        self.assertEqual(q[4]["cache_provenance"]["beat"]["direction"]["pause_before_ms"],1290)
        self.assertEqual(len(set(x["beat_id"] for x in q)),5)
        self.assertTrue(all(x["cache_key"]==fingerprint(x["cache_provenance"]) for x in q))
        self.assertEqual(approved["validation"]["approved_overrides"],1)

    def test_legacy_compiler_audition_scope_and_hash_tamper(self):
        a,s,o=self.make_score()
        review=review_template(self.source,a,s,o)
        review.update(scope="audition",audition_unit_ids=["explicit-4"],approval=APP,reviewed_sections=sorted(REQUIRED_SECTIONS),
                      pronunciation_reviewer="Synthetic reviewer",allow_unresolved_speaker_narration=True)
        review["renderer"].update(engine="kokoro-onnx",model="synthetic",model_revision="1",settings={"scene_break_pause_ms":0})
        d,_,_=compile_queue(self.source,self.legacy,self.manifest,s,o,review)
        self.assertTrue(d["validation"]["render_ready"])
        self.assertEqual(d["review_scope"],"audition")
        self.assertEqual([r["unit_id"] for r in d["queue"]],["explicit-4"])
        wrong=copy.deepcopy(s);wrong["rows"][0]["direction"]["speed"]=1.04
        with self.assertRaisesRegex(ValueError,"Director|Review immutable"):compile_queue(self.source,self.legacy,self.manifest,wrong,o,review)
        incomplete=copy.deepcopy(s);incomplete["rows"].pop()
        with self.assertRaisesRegex(ValueError,"Incomplete director"):compile_queue(self.source,self.legacy,self.manifest,incomplete,o)

if __name__=="__main__":
    unittest.main()
