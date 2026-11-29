"""usage: python transcribe.py <platform_dir> <id> ... ; writes <id>/audio.wav, transcript.txt, words.json"""
import sys,os,json,subprocess
import soundfile as sf
from faster_whisper import WhisperModel
base=sys.argv[1]; m=WhisperModel('small.en',device='cpu',compute_type='int8')
for i in sys.argv[2:]:
    d=os.path.join(base,i); v=[f for f in os.listdir(d) if f.startswith('video.')][0]
    wav=os.path.join(d,'audio.wav')
    subprocess.run(['ffmpeg','-v','error','-y','-i',os.path.join(d,v),'-ac','1','-ar','16000',wav],check=True)
    y,_=sf.read(wav,dtype='float32'); dur=len(y)/16000
    segs,_=m.transcribe(y,language='en',word_timestamps=True,vad_filter=True)
    W=[];L=[]
    for s in segs:
        L.append(f'[{s.start:5.1f}] {s.text.strip()}')
        W+= [dict(w=x.word,s=round(x.start,2),e=round(x.end,2)) for x in (s.words or [])]
    open(os.path.join(d,'transcript.txt'),'w',encoding='utf-8').write('\n'.join(L))
    first=[x for x in W if x['s']<15]; f15=''.join(x['w'] for x in first).strip()
    speech=(W[-1]['e']-W[0]['s']) if W else 0
    r=dict(id=i,dur=round(dur,1),words=len(W),wpm_overall=round(len(W)/dur*60) if dur else 0,wpm_speaking=round(len(W)/speech*60) if speech>5 else 0,first_word_at=W[0]['s'] if W else None,words_first15=len(first),first15=f15)
    json.dump(r,open(os.path.join(d,'speech.json'),'w',encoding='utf-8'),indent=1,ensure_ascii=False)
    print(json.dumps(r,ensure_ascii=False)[:400],flush=True)
