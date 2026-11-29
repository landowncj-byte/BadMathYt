import json,re,random,collections
NICHE=re.compile(r"scam|ponzi|fraud|\bcon\b|con ?man|con ?artist|madoff|theranos|fyre|heist|stole|steal|million|billion|trillion|money|\$|rich|lottery|casino|gambl|penny|compound|interest|invest|crypto|bitcoin|ftx|mlm|pyramid|would you rather|what if|debt|cash|gold|wealth|grift|fake|bank|broke|millionaire|billionaire|tax|salary|paid|price|cost",re.I)
fol={l.split()[0]:int(l.split()[2]) for l in open('tt_followers.txt') if len(l.split())>3 and l.split()[2].isdigit()}
ACC=['theinfographicsshow','whatifshow','economicsexplained','bigdatafactor','scammerpayback','baileysarian','grahamstephan','yourrichbff','herfirst100k','thefinancialdiet','nicolelapin','nolangouveia','mrballen','humphreytalks','erikakullberg','austinhankwitz','financefacts','richfacts','blackpenredpen','veritasium','cnbcmakeit','businessinsider','morningbrew','yahoofinance','investopedia']
random.seed(5); pool=[]
for h in ACC:
  E=json.load(open(f'tt_ch/{h}.json',encoding='utf-8'))['entries']
  E=[e for e in E if NICHE.search((e.get('title') or '')+' '+(e.get('description') or '')) and (e.get('duration') or 0)<=180]
  random.shuffle(E)
  for e in E[:5 if h not in ('bigdatafactor','richfacts','financefacts','whatifshow','theinfographicsshow','scammerpayback','economicsexplained') else 7]:
    pool.append(dict(id=e['id'],channel='@'+h,followers=fol.get(h),views=e.get('view_count'),likes=e.get('like_count'),comments=e.get('comment_count'),shares=e.get('repost_count'),saves=e.get('save_count'),duration=e.get('duration'),timestamp=e.get('timestamp'),title=(e.get('title') or e.get('description') or '')[:200],url=e.get('url')))
print(len(pool), collections.Counter(p['channel'] for p in pool))
pool.sort(key=lambda p:p['views'] or 0); n=len(pool)
if n>100: pool=[pool[int(i*(n-1)/99)] for i in range(100)]
print(len(pool))
json.dump(pool,open('tt_sel.json','w',encoding='utf-8'),indent=0,ensure_ascii=False)
