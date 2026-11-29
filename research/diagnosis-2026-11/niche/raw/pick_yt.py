import json,random,re
sel=json.load(open('yt_sel.json',encoding='utf-8'))
drop={7,15,28,30,35,40,41,44,46,47,48,49,50,51,52,54,57,62,64,65,66,68,70,73,77,79,80,81,84,85,86,87,88,89,91,95,97,98,102,104,106,107}
keep=[p for i,p in enumerate(sel) if i not in drop]
have={p['id'] for p in keep}
NICHE=re.compile(r"scam|ponzi|fraud|con|madoff|heist|stole|steal|million|billion|trillion|money|\$|rich|lottery|casino|gambl|penny|interest|invest|crypto|bitcoin|debt|cash|gold|wealth|grift|fake|bank|broke|ceo|fugitive|fail|cost|pay|price",re.I)
random.seed(3)
quota={'MagnatesMedia':6,'BigDataFactor':4,'scamschool':5,'IllustratedFinance':4,'VanishingBillions':3,'themoneyfilestv-b7r':3,'fynbytee':3,'Oddsdecoded-j7c':1,'KristoferYee':3,'MrBallen':2,'CalebHammer':2,'zackdfilms':2}
for h,q in quota.items():
  d=json.load(open(f'yt_ch/{h}.json',encoding='utf-8'))
  E=[e for e in d['entries'] if e['id'] not in have and NICHE.search(e.get('title') or '')]
  random.shuffle(E)
  for e in E[:q]:
    keep.append(dict(id=e['id'],channel='@'+h,views=e.get('view_count'),title=e.get('title'),src='tab',subs=d.get('channel_follower_count'))); have.add(e['id'])
print(len(keep))
json.dump(keep,open('yt_sel2.json','w',encoding='utf-8'),indent=0,ensure_ascii=False)
open('yt_ids.txt','w').write('\n'.join(p['id'] for p in keep))
