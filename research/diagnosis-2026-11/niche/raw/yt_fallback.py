"""YouTube fallback when video download is blocked: storyboard (mhtml) -> sheet.png + crude change stats; auto-captions -> first 15 s, wpm."""
import sys,os,re,json,base64,io,email,csv
import numpy as np
from PIL import Image
base=sys.argv[1]; meta={r['id']:r for r in csv.DictReader(open(os.path.join(base,'..','youtube.csv'),encoding='utf-8'))}
def vtt_words(path):
    txt=open(path,encoding='utf-8').read(); cues=[]
    for m in re.finditer(r'(\d+):(\d+):([\d.]+) --> [^\n]*\n(.*?)(?:\n\n|\Z)',txt,re.S):
        t=int(m.group(1))*3600+int(m.group(2))*60+float(m.group(3)); body=re.sub(r'<[^>]+>','',m.group(4)).strip()
        cues.append((t,body))
    # auto-caps repeat previous line; de-dup by lines
    seen=[];out=[]
    for t,b in cues:
        for line in b.split('\n'):
            line=line.strip()
            if line and (not seen or line!=seen[-1]) and line not in seen[-3:]: seen.append(line); out.append((t,line))
    return out
for i in sys.argv[2:]:
    d=os.path.join(base,i); r=dict(id=i); dur=float(meta[i]['duration']); r['dur']=dur
    vt=[f for f in ('sb.en-orig.vtt','sb.en.vtt') if os.path.exists(os.path.join(d,f))]
    if vt:
        L=vtt_words(os.path.join(d,vt[0])); words=[w for t,l in L for w in l.split() if not w.startswith('[')]
        r['words']=len(words); r['wpm_overall']=round(len(words)/dur*60)
        r['first15']=' '.join(l for t,l in L if t<15)
        r['captions_text']=' '.join(l for t,l in L)[:1500]
    else: r['words']=0; r['first15']='(no captions)'
    mh=os.path.join(d,'sb.mhtml')
    if os.path.exists(mh):
        msg=email.message_from_bytes(open(mh,'rb').read()); imgs=[]
        for part in msg.walk():
            if part.get_content_type().startswith('image/'):
                imgs.append(Image.open(io.BytesIO(part.get_payload(decode=True))).convert('RGB'))
        # each image is a tile grid of 50x90 (or similar) thumbs; detect thumb size from sb0 typical: try common grids
        frames=[]
        for im in imgs:
            W,H=im.size
            tw,th=(101,180) if W<=400 else (160,90)
            for y in range(0,H-th+1,th):
                for x in range(0,W-tw+1,tw):
                    t=im.crop((x,y,x+tw,y+th)).resize((100,180) if th==180 else (160,90)); a=np.asarray(t.resize((40,72)),dtype=np.float32)/255
                    if a.mean()>0.003 or a.std()>0.003: frames.append((t,a))
        n=len(frames); r['sb_frames']=n; r['sb_interval_s']=round(dur/n,2) if n else None
        if n>1:
            diffs=[np.abs(frames[k+1][1]-frames[k][1]).mean() for k in range(n-1)]
            r['sb_big_changes_per_10s']=round(sum(1 for x in diffs if x>0.12)/dur*10,2)
            r['sb_pct_changing']=round(100*sum(1 for x in diffs if x>0.02)/len(diffs),1)
        cols=min(n,20); rows=(n+cols-1)//cols
        sheet=Image.new('RGB',(cols*100,rows*180),'black')
        for k,(t,a) in enumerate(frames): sheet.paste(t.resize((100,180)),((k%cols)*100,(k//cols)*180))
        sheet.save(os.path.join(d,'sb_sheet.png'))
        op=Image.new('RGB',(6*100,180*1),'black')
        for k,(t,a) in enumerate(frames[:6]): op.paste(t.resize((100,180)),(k*100,0))
        op.save(os.path.join(d,'sb_open.png'))
    json.dump(r,open(os.path.join(d,'speech.json'),'w',encoding='utf-8'),indent=1,ensure_ascii=False)
    print(json.dumps({k:v for k,v in r.items() if k!='captions_text'},ensure_ascii=False)[:330])
