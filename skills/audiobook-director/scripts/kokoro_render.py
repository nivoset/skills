#!/usr/bin/env python3
"""Optional offline Kokoro-ONNX adapter for a validated narration sidecar.
No model download, source rewrite, network fallback, or automatic approval.
Requires a separately installed kokoro_onnx, onnxruntime, numpy, soundfile,
and optional PyAV for chapter-marked M4A. Run prepare/validate first.
"""
from __future__ import annotations
import argparse, hashlib, json, math, os, sys, time, wave, shutil
from pathlib import Path
from fractions import Fraction

os.environ.update(CUDA_VISIBLE_DEVICES='-1',OMP_NUM_THREADS='1',MKL_NUM_THREADS='1',OPENBLAS_NUM_THREADS='1',HF_HUB_OFFLINE='1')
VERSION='1.0.1';RATE=24000

def canonical(v):return json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False)
def fp(v):return hashlib.sha256(canonical(v).encode('utf-8')).hexdigest()
def sha_text(s):return hashlib.sha256(s.encode('utf-8')).hexdigest()
def hfile(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
 return h.hexdigest()
def load(p):return json.loads(p.read_bytes().decode('utf-8-sig'))
def write(p,o):
 t=p.with_name(p.name+'.tmp');t.write_text(json.dumps(o,ensure_ascii=False,indent=2,allow_nan=False),encoding='utf-8');os.replace(t,p)
def fail(s):raise ValueError(s)
def require(ok,s):
 if not ok:fail(s)
def numeric(v,low,high,where):
 require(type(v) in (int,float) and math.isfinite(v) and low<=v<=high,f'Invalid {where}: {v!r}')
 return float(v)

def acoustic_cache_key(phonemes,controls):
    # Approval/source provenance stays in the reviewed queue; waveform reuse depends only
    # on exact audible model inputs. Assembly-only pauses do not invalidate dry takes.
    fields=('voice','speed','language','sentence_pause','clause_pause','adapter_version','model_sha256','voices_sha256')
    return fp({'phonemes':phonemes,'controls':{k:controls[k] for k in fields},'continuous':False,'sample_rate':RATE})

def verified_queue(sidecar:Path,source:Path,model:Path,voices:Path):
 d=load(sidecar);require(d.get('validation',{}).get('render_ready') is True,'Sidecar is not reviewed/validated render-ready; do not bypass the preflight.')
 require(d.get('source',{}).get('sha256')==hfile(source),'Exact source hash mismatch.')
 q=d.get('queue',[]);require(q and d.get('queue_sha256')==fp(q),'Missing or changed queue.')
 hashes={'model_sha256':hfile(model),'voices_sha256':hfile(voices)}
 controls=[];last_provider=None
 for i,r in enumerate(q,1):
  require(r.get('sequence')==i and r.get('render_ready') is True,f'Unready or out-of-order unit {i}')
  p=r.get('cache_provenance');require(isinstance(p,dict) and r['cache_key']==fp(p),f'Cache provenance mismatch {i}')
  require(p['render_text_sha256']==sha_text(r['render_text']) and p.get('source_sha256')==d['source']['sha256'],f'Text/source mismatch {i}')
  rd=p['renderer'];settings=rd['settings'];require(rd.get('engine') in ('kokoro-onnx','kokoro_onnx'),f'Wrong engine {rd.get("engine")}')
  require(all(settings.get(k)==v for k,v in hashes.items()),'Actual model or voice-pack SHA mismatch; update and review the plan.')
  require(last_provider is None or rd==last_provider,'Inconsistent approved renderer across queue.');last_provider=rd
  bd=p['beat']['direction'];pace=bd.get('pace');speed=bd.get('speed')
  if speed is None:
   speed=settings.get('pace_speed_map',{}).get(pace) if isinstance(pace,str) else None
  require(speed is not None,f'Unit {r["unit_id"]} has no explicit approved speed or mapped pace {pace!r}')
  speed=numeric(speed,.65,1.25,'speed');sent=numeric(bd.get('sentence_pause',settings.get('sentence_pause')),0,3,'sentence_pause');clause=numeric(bd.get('clause_pause',settings.get('clause_pause')),0,3,'clause_pause')
  before=numeric(bd.get('pause_before_ms',0),0,60000,'pause_before_ms');after=numeric(bd.get('pause_after_ms',0),0,60000,'pause_after_ms')
  voice=r.get('voice_id');require(isinstance(voice,str) and voice.strip(),'Unresolved voice identity')
  lang=settings.get('language');require(isinstance(lang,str) and lang,'Missing configured language')
  c={'voice':voice,'speed':speed,'language':lang,'sentence_pause':sent,'clause_pause':clause,'pause_before_ms':before,'pause_after_ms':after,'adapter_version':VERSION,**hashes}
  controls.append(c)
 return d,q,controls,last_provider['settings']

def main(argv=None):
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--sidecar',required=True,type=Path);ap.add_argument('--source',required=True,type=Path);ap.add_argument('--model',required=True,type=Path);ap.add_argument('--voices',required=True,type=Path);ap.add_argument('--out',required=True,type=Path);ap.add_argument('--audition',help='Comma-separated unit IDs; separate audition only, never a full render marker');ap.add_argument('--encode-m4a',action='store_true',help='Encode a completed full job with PyAV chapter metadata');ap.add_argument('--resume-stale-lock',action='store_true',help='Remove a lock only after its exact prior process is proven absent');ap.add_argument('--idle',action='store_true',help='Use Windows idle priority for audio work when psutil is available');ap.add_argument('--reuse-cache',action='append',type=Path,default=[],help='Read-only earlier revision segments directory; exact acoustic keys only');args=ap.parse_args(argv)
 d,q,ctrl,settings=verified_queue(args.sidecar,args.source,args.model,args.voices)
 require(d.get("review_scope")!="audition" or args.audition,"Audition-only review cannot authorize full production.")
 if args.audition:
  requested=set(args.audition.split(','));require(requested and requested<={r['unit_id'] for r in q},'Unknown audition unit ID');mask=[i for i,r in enumerate(q) if r['unit_id'] in requested];q=[q[i] for i in mask];ctrl=[ctrl[i] for i in mask]
  require(not args.encode_m4a,'Audition output is WAV only; not a complete audiobook.')
 out=args.out.resolve();out.mkdir(parents=True,exist_ok=True);lock=out/'render-lock.json'
 require(args.source.resolve()!=out and args.sidecar.resolve()!=out,'Invalid output directory.')
 try:import psutil
 except ImportError:psutil=None
 if args.idle and os.name=='nt' and psutil:psutil.Process().nice(psutil.IDLE_PRIORITY_CLASS)
 if lock.exists():
  require(args.resume_stale_lock and psutil is not None,'Existing render lock; verify original process is stopped, then explicitly resume.')
  old=load(lock)
  try:
   proc=psutil.Process(old['pid']);active=abs(proc.create_time()-old['created'])<1
  except psutil.NoSuchProcess:active=False
  require(not active,'Renderer already active; duplicate blocked.');lock.unlink()
 lock_payload={'pid':os.getpid(),'created':psutil.Process().create_time() if psutil else time.time(),'queue_sha256':d['queue_sha256'],'mode':'audition' if args.audition else 'full'}
 with lock.open('x',encoding='utf-8') as f:json.dump(lock_payload,f)
 try:
  import numpy as np
  import soundfile as sf
  import onnxruntime as ort
  from kokoro_onnx import Kokoro
  if psutil:require(psutil.virtual_memory().available>3*1024**3,'Insufficient free RAM; retry after other jobs free memory.')
  opts=ort.SessionOptions();opts.intra_op_num_threads=1;opts.inter_op_num_threads=1;ses=ort.InferenceSession(str(args.model),sess_options=opts,providers=['CPUExecutionProvider']);require(ses.get_providers()==['CPUExecutionProvider'],'CPU-only invariant failed')
  kokoro=Kokoro.from_session(ses,str(args.voices));cache=out/'segments';cache.mkdir(exist_ok=True)
  job={'adapter_version':VERSION,'source_sha256':d['source']['sha256'],'sidecar_sha256':hfile(args.sidecar),'queue_sha256':d['queue_sha256'],'mode':lock_payload['mode'],'unit_ids':[r['unit_id'] for r in q],'renderer_sha256':fp(settings),'expected_rows':len(q)}
  pjob=out/'render-job.json';require(not pjob.exists() or load(pjob)==job,'Output directory belongs to a different source/plan; use a new revision.')
  write(pjob,job);rendered=[];reused=0;generated=0
  external_caches=[p.resolve() for p in args.reuse_cache]
  require(all(p.is_dir() for p in external_caches),'Earlier cache directory not found')
  for i,(r,c) in enumerate(zip(q,ctrl),1):
   text=r['render_text'];phonemes=kokoro.tokenizer.phonemize(text,c['language']);require(phonemes.strip(),f'No phonemes from approved unit {r["unit_id"]}')
   key=acoustic_cache_key(phonemes,c);wav=cache/f'{key}.wav';manifest=cache/f'{key}.json';audio=None
   for folder in [cache]+external_caches:
    candidate=folder/f'{key}.wav';cm=folder/f'{key}.json'
    if candidate.is_file() and cm.is_file():
     m=load(cm)
     if m.get('audio_cache_key')==key and m.get('sha256')==hfile(candidate) and m.get('engine_phonemes')==phonemes:
      a,sr=sf.read(candidate,dtype='float32');require(sr==RATE and a.ndim==1 and len(a)==m['samples'] and np.isfinite(a).all(),'Cached audio invalid');audio=a;reused+=1
      if candidate.resolve()!=wav.resolve():
       tmp=wav.with_suffix('.wav.tmp');shutil.copyfile(candidate,tmp);os.replace(tmp,wav);write(manifest,{'audio_cache_key':key,'sha256':hfile(wav),'samples':len(audio),'engine_phonemes':phonemes,'controls':c,'reused_verified_audio':True})
      break
   if audio is None:
    if psutil:
     while psutil.virtual_memory().available<3*1024**3:time.sleep(20)
    a,sr=kokoro.create(phonemes,voice=c['voice'],speed=c['speed'],lang=c['language'],is_phonemes=True,sentence_pause=c['sentence_pause'],clause_pause=c['clause_pause']);audio=np.asarray(a,dtype=np.float32)
    require(sr==RATE and audio.ndim==1 and len(audio)>0 and np.isfinite(audio).all() and float(np.max(np.abs(audio)))>.001,'Invalid generated audio')
    audio*=min(1,.85/float(np.max(np.abs(audio))));tmp=wav.with_suffix('.wav.tmp');sf.write(str(tmp),audio,RATE,subtype='PCM_16',format='WAV');os.replace(tmp,wav);write(manifest,{'audio_cache_key':key,'sha256':hfile(wav),'samples':len(audio),'engine_phonemes':phonemes,'controls':c});generated+=1
   rendered.append({'row':r,'controls':c,'path':wav,'key':key,'samples':len(audio)})
   if i%5==0 or i==len(q):write(out/'progress.json',{'status':'rendering','completed_rows':i,'total_rows':len(q),'reused_rows':reused,'generated_rows':generated,'unit_id':r['unit_id'],'chapter_id':r['chapter_id'],'pid':os.getpid()});print(f'{i}/{len(q)} {r["unit_id"]}',flush=True)
  # Assemble chapters without adding the same beat pause on each speaker fragment.
  groups=[]
  for x in rendered:
   chapter=x['row']['chapter_id']
   if not groups or groups[-1][0]!=chapter:groups.append((chapter,[x]))
   else:groups[-1][1].append(x)
  titles={c['id']:c.get('title',c['id']) for c in d.get('chapters',[])}
  chapters=[];start=0;scene_break_ms=numeric(settings.get('scene_break_pause_ms',1000),0,60000,'scene_break_pause_ms')
  for j,(chapter,items) in enumerate(groups,1):
   p=out/f'chapter-{j:03d}.wav';t=p.with_suffix('.wav.tmp');samples=0
   with wave.open(str(t),'wb') as w:
    w.setnchannels(1);w.setsampwidth(2);w.setframerate(RATE)
    def pause(ms):
     n=round(RATE*ms/1000);w.writeframesraw(b'\0\0'*n);return n
    for i,x in enumerate(items):
     r=x['row'];c=x['controls'];prev=items[i-1]['row'] if i else None;nxt=items[i+1]['row'] if i+1<len(items) else None
     before=(c['pause_before_ms'] if not prev or prev['beat_id']!=r['beat_id'] else 0)
     if prev and prev['scene_id']!=r['scene_id']:before=max(before,scene_break_ms)
     samples+=pause(before)
     with wave.open(str(x['path']),'rb') as a:require(a.getnchannels()==1 and a.getsampwidth()==2 and a.getframerate()==RATE and a.getnframes()==x['samples'],'Invalid segment WAV');w.writeframesraw(a.readframes(a.getnframes()));samples+=a.getnframes()
     if not nxt or nxt['beat_id']!=r['beat_id']:samples+=pause(c['pause_after_ms'])
   os.replace(t,p);chapters.append({'chapter_id':chapter,'title':titles.get(chapter,chapter),'path':p.name,'sha256':hfile(p),'start_sample':start,'samples':samples,'seconds':samples/RATE});start+=samples
  report={'mode':job['mode'],'source_sha256':d['source']['sha256'],'queue_sha256':d['queue_sha256'],'rendered_rows':len(rendered),'reused_rows':reused,'generated_rows':generated,'expected_rows':len(q),'sample_rate':RATE,'total_samples':start,'duration_seconds':start/RATE,'chapters':chapters,'unsupported_direct_emotion':True,'book_title':settings.get('book_title'),'author':settings.get('author'),'status':'audition_rendered' if args.audition else 'full_wav_rendered_awaiting_listening_qa'}
  write(out/('audition-complete.json' if args.audition else 'render-complete.json'),report);write(out/'progress.json',{'status':report['status'],'completed_rows':len(q),'total_rows':len(q)})
  if args.encode_m4a:encode(out,report)
  print(json.dumps({'mode':report['mode'],'rows':len(rendered),'chapters':len(chapters),'seconds':start/RATE,'output':str(out)}),flush=True)
 finally:
  if lock.exists() and load(lock).get('pid')==os.getpid():lock.unlink()

def encode(out,report):
 import av
 import numpy as np
 ch=report['chapters'];dest=out/'Audiobook-directed.m4a';tmp=out/'Audiobook-directed.partial.m4a';rows=[{'id':i+1,'start':c['start_sample'],'end':c['start_sample']+c['samples'],'time_base':Fraction(1,RATE),'metadata':{'title':c['title']}} for i,c in enumerate(ch)];pts=0
 with av.open(str(tmp),'w',format='ipod',options={'movflags':'+faststart'}) as f:
  if report.get('book_title'):f.metadata.update({'title':report['book_title'],'album':report['book_title'],'genre':'Audiobook'})
  if report.get('author'):f.metadata.update({'artist':report['author'],'album_artist':report['author']})
  f.set_chapters(rows);s=f.add_stream('aac',rate=RATE);s.codec_context.layout='mono';s.codec_context.bit_rate=64000;s.codec_context.thread_count=1
  for c in ch:
   p=out/c['path'];require(hfile(p)==c['sha256'],'Changed chapter after assembly')
   with wave.open(str(p),'rb') as w:
    while data:=w.readframes(8192):
     a=np.frombuffer(data,dtype='<i2').astype(np.float32)/32768;frame=av.AudioFrame.from_ndarray(a.reshape(1,-1),format='fltp',layout='mono');frame.sample_rate=RATE;frame.pts=pts;frame.time_base=Fraction(1,RATE);pts+=len(a)
     for pkt in s.encode(frame):f.mux(pkt)
  for pkt in s.encode(None):f.mux(pkt)
 require(pts==report['total_samples'],'Assembly mismatch');decoded=0;peak=0;clip=0
 with av.open(str(tmp)) as f:
  require(len(f.streams.audio)==1 and len(f.chapters())==len(ch),'Missing stream or chapter markers');actual=f.chapters()
  for a,e in zip(actual,rows):require(a['metadata']['title']==e['metadata']['title'] and abs(a['start']*float(a['time_base'])-e['start']/RATE)<.05 and abs(a['end']*float(a['time_base'])-e['end']/RATE)<.05,'Chapter marker mismatch')
  for fr in f.decode(audio=0):
   x=fr.to_ndarray();require(np.isfinite(x).all(),'Nonfinite audio');decoded+=fr.samples;peak=max(peak,float(np.abs(x).max()));clip+=int(np.count_nonzero(np.abs(x)>=1))
 require(abs(decoded-pts)<=2048,'Decoded duration mismatch');os.replace(tmp,dest);write(out/'verified-m4a.json',{'file':dest.name,'sha256':hfile(dest),'bytes':dest.stat().st_size,'source_sha256':report['source_sha256'],'queue_sha256':report['queue_sha256'],'expected_samples':pts,'decoded_samples':decoded,'chapters':len(ch),'peak':peak,'clipped_samples':clip,'status':'technical verification; listening QA still required'})
if __name__=='__main__':main()
