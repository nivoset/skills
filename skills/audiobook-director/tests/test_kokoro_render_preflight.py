"""Adapter contract tests run without TTS dependencies or real model weights."""
import copy,sys,tempfile,unittest
from pathlib import Path
SKILL=Path(__file__).resolve().parents[1];sys.path.insert(0,str(SKILL/'scripts'))
from audiobook_prepare import Source,build,save_json
from kokoro_render import verified_queue,hfile,fp,acoustic_cache_key
from test_audiobook_prepare import approved_plan,FIXTURE
class AdapterGate(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.d=Path(self.tmp.name);self.source=Source.read(FIXTURE)
  self.model=self.d/'fake.onnx';self.voices=self.d/'fake.bin';self.model.write_bytes(b'synthetic model');self.voices.write_bytes(b'synthetic voice')
  self.plan=approved_plan(self.source);self.plan['renderer'].update(engine='kokoro-onnx',model='fixture',model_revision=hfile(self.model),settings={'model_sha256':hfile(self.model),'voices_sha256':hfile(self.voices),'language':'en-us','pace_speed_map':{'medium':.98},'sentence_pause':.27,'clause_pause':.10,'scene_break_pause_ms':1000})
  for r in self.plan['speaker_spans']:r['voice_id']='fixture-voice'
  self.sidecar=self.d/'sidecar.json'
 def write(self):
  d,_,q,r=build(self.source,self.plan);self.assertTrue(r['render_ready'],r);save_json(self.sidecar,d);return d
 def test_exact_ready_queue_and_controls(self):
  self.write();d,q,c,s=verified_queue(self.sidecar,FIXTURE,self.model,self.voices);self.assertEqual(len(q),len(c));self.assertTrue(all(x['speed']==.98 and x['voice']=='fixture-voice' for x in c))
 def test_acoustic_cache_reuses_exact_dry_voice_across_review_revisions(self):
  self.write();d,q,c,s=verified_queue(self.sidecar,FIXTURE,self.model,self.voices);a=c[0];b=copy.deepcopy(a);b['pause_before_ms']=900;b['pause_after_ms']=1500
  self.assertEqual(acoustic_cache_key('phonemes',a),acoustic_cache_key('phonemes',b))
  b['speed']=.93;self.assertNotEqual(acoustic_cache_key('phonemes',a),acoustic_cache_key('phonemes',b));self.assertNotEqual(acoustic_cache_key('phonemes',a),acoustic_cache_key('changed',a))
 def test_reject_changed_model(self):
  self.write();self.model.write_bytes(b'changed model');self.assertRaisesRegex(ValueError,'SHA mismatch',verified_queue,self.sidecar,FIXTURE,self.model,self.voices)
 def test_reject_unapproved_pace(self):
  self.plan['renderer']['settings']['pace_speed_map']={};self.write();self.assertRaisesRegex(ValueError,'no explicit approved speed',verified_queue,self.sidecar,FIXTURE,self.model,self.voices)
 def test_reject_changed_queue(self):
  d=self.write();d['queue'][0]['render_text']+=' changed';save_json(self.sidecar,d);self.assertRaisesRegex(ValueError,'changed queue',verified_queue,self.sidecar,FIXTURE,self.model,self.voices)
 def test_reject_draft(self):
  d=self.write();d['validation']['render_ready']=False;save_json(self.sidecar,d);self.assertRaisesRegex(ValueError,'not reviewed',verified_queue,self.sidecar,FIXTURE,self.model,self.voices)
if __name__=='__main__':unittest.main()
