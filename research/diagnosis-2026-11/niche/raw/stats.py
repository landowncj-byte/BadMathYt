import csv,re,statistics as st,math
def med(x): x=[v for v in x if v is not None]; return round(st.median(x),1) if x else None
for plat,fol in (('youtube','subs'),('tiktok','followers')):
  R=list(csv.DictReader(open(f'../{plat}.csv',encoding='utf-8')))
  for r in R:
    for k in ('views','likes','comments',fol,'duration'):
      r[k]=float(r[k]) if r.get(k) not in (None,'','None') else None
  print('\n=====',plat,len(R),'median views',med([r['views'] for r in R]),'median dur',med([r['duration'] for r in R]))
  print('views quartiles', [round(q) for q in st.quantiles([r['views'] or 0 for r in R],n=4)])
  print('-- length buckets: n, median views, median views/follower, median like%')
  for lo,hi in ((0,20),(20,35),(35,60),(60,90),(90,181)):
    B=[r for r in R if r['duration'] is not None and lo<=r['duration']<hi]
    print(f'{lo}-{hi}s n={len(B)} views={med([r["views"] for r in B])} v/f={med([r["views"]/r[fol] for r in B if r[fol]])} like%={med([100*r["likes"]/r["views"] for r in B if r["views"] and r["likes"] is not None])}')
  xs=[(math.log10(r['duration']),math.log10((r['views'] or 0)+1)) for r in R if r['duration']]
  mx=st.mean(a for a,b in xs); my=st.mean(b for a,b in xs)
  cor=sum((a-mx)*(b-my) for a,b in xs)/math.sqrt(sum((a-mx)**2 for a,b in xs)*sum((b-my)**2 for a,b in xs))
  print('corr log(duration) vs log(views):',round(cor,2))
  fs=[(math.log10(r[fol]),math.log10((r['views'] or 0)+1)) for r in R if r[fol]]
  mx=st.mean(a for a,b in fs); my=st.mean(b for a,b in fs)
  print('corr log(followers) vs log(views):',round(sum((a-mx)*(b-my) for a,b in fs)/math.sqrt(sum((a-mx)**2 for a,b in fs)*sum((b-my)**2 for a,b in fs)),2))
  print('-- format')
  for f in sorted(set(r['fmt'] for r in R)):
    B=[r for r in R if r['fmt']==f]; print(f, len(B), med([r['views'] for r in B]), 'v/f',med([r['views']/r[fol] for r in B if r[fol]]))
  print('-- title features (with vs without): n, median views, median v/f')
  feats={'number/$ in title':r'\d|\$','question ?':r'\?','emoji':r'[\U0001F300-\U0001FAFF☀-➿]','you/your':r'\byou(r)?\b','ALLCAPS word':r'\b[A-Z]{4,}\b','superlative (biggest/most/greatest/worst)':r'biggest|most|greatest|worst|largest|richest','hashtag':r'#','named person/brand':r'madoff|holmes|theranos|fyre|ftx|bankman|ponzi|delvey|abagnale|lustig|buffett|musk|bezos|mrbeast|costco|amazon|walmart|mcdonald|apple|tesla|nvidia|trump'}
  for n,p in feats.items():
    A=[r for r in R if re.search(p,r['title'],re.I if n!='ALLCAPS word' else 0)]; B=[r for r in R if r not in A]
    print(f'{n}: with n={len(A)} {med([r["views"] for r in A])} vf={med([r["views"]/r[fol] for r in A if r[fol]])} | without n={len(B)} {med([r["views"] for r in B])} vf={med([r["views"]/r[fol] for r in B if r[fol]])}')
  print('-- title length words: top quartile vs bottom quartile by views')
  S=sorted(R,key=lambda r:r['views'] or 0); q=len(S)//4
  for nm,G in (('bottom',S[:q]),('top',S[-q:])):
    print(nm,'words',med([len(r['title'].split()) for r in G]),'dur',med([r['duration'] for r in G]),'subs',med([r[fol] for r in G]),'like%',med([100*r['likes']/r['views'] for r in G if r['views'] and r['likes'] is not None]),'comment/1k',med([1000*r['comments']/r['views'] for r in G if r['views'] and r['comments'] is not None]))
