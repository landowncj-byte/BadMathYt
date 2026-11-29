import json,csv,os,re,datetime
def fmt(t): 
  return t
def classify(title):
  t=title.lower()
  if re.search(r'would you rather|\bor\b.*\?|what if|what would|how much|how big|scale|visuali|look like|penny|doubl',t): return 'what-if/scale'
  if re.search(r'scam|ponzi|fraud|con ?man|con artist|madoff|theranos|fyre|heist|stole|steal|pyramid|fake|grift|swindl|ftx|delvey|abagnale|lustig|eiffel|wirecard|satyam|fugitive|vault',t): return 'con/scam story'
  return 'money explainer/advice'
rows=[]
for p in json.load(open('yt_sel2.json',encoding='utf-8')):
  f=f"yt_meta/{p['id']}.json"
  try: m=json.load(open(f,encoding='utf-8'))
  except Exception: continue
  if (m.get('duration') or 999)>180: continue
  rows.append(dict(id=p['id'],channel=m.get('uploader_id') or p['channel'],subs=m.get('channel_follower_count'),views=m.get('view_count'),likes=m.get('like_count'),comments=m.get('comment_count'),duration=m.get('duration'),upload_date=m.get('upload_date'),title=m.get('title'),fmt=classify(m.get('title') or ''),src=p['src']))
os.makedirs('..',exist_ok=True)
with open('../youtube.csv','w',newline='',encoding='utf-8') as fh:
  w=csv.DictWriter(fh,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print('yt',len(rows))
rows=[]
for p in json.load(open('tt_sel.json',encoding='utf-8')):
  d=datetime.datetime.utcfromtimestamp(p['timestamp']).strftime('%Y%m%d') if p.get('timestamp') else ''
  rows.append(dict(id=p['id'],channel=p['channel'],followers=p['followers'],views=p['views'],likes=p['likes'],comments=p['comments'],shares=p['shares'],saves=p['saves'],duration=p['duration'],upload_date=d,title=p['title'].replace('\n',' '),fmt=classify(p['title']),url=p['url']))
with open('../tiktok.csv','w',newline='',encoding='utf-8') as fh:
  w=csv.DictWriter(fh,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print('tt',len(rows))
