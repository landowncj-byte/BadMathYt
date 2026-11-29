import csv,json,glob,os,statistics as st
def chmed(path):
  try: d=json.load(open(path,encoding='utf-8')); v=[e.get('view_count') for e in (d.get('entries') or []) if e.get('view_count') is not None]
  except Exception: return None
  return st.median(v) if len(v)>=5 else None
for plat in ('youtube','tiktok'):
  R=list(csv.DictReader(open(f'../{plat}.csv',encoding='utf-8')))
  for r in R:
    h=r['channel'].lstrip('@')
    m=chmed(f'yt_ch/{h}.json') or chmed(f'yt_ch2/{h}.json') if plat=='youtube' else chmed(f'tt_ch/{h}.json')
    r['channel_median_views']=round(m) if m else ''
    v=float(r['views'] or 0); r['outlier_x']=round(v/m,2) if m else ''
  with open(f'../{plat}.csv','w',newline='',encoding='utf-8') as fh:
    w=csv.DictWriter(fh,fieldnames=list(R[0])); w.writeheader(); w.writerows(R)
  print(plat, sum(1 for r in R if r['outlier_x']!=''), 'with channel median')
