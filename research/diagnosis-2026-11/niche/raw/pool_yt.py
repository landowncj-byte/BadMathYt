import json,glob,os,re,random,collections
NICHE=re.compile(r"scam|ponzi|fraud|\bcon\b|con ?man|con ?artist|madoff|theranos|holmes|fyre|prince|heist|stole|steal|million|billion|trillion|money|\$|rich|lottery|lotto|casino|gambl|penny|interest|invest|crypto|bitcoin|ftx|bankman|mlm|pyramid|would you rather|what if|debt|cash|gold|wealth|grift|fake|heiress|delvey|abagnale|swindl|bank|broke",re.I)
EXC=re.compile(r"news|netflix|hbo|hulu|a24|movieclips|trailer|^@cbs|^@abc|^@nbc|^@cnn|^@fox|^@wsj|^@ign|^@enews|entertainment|tonight|^@today|^@gma|^@60minutes|^@wesh|^@wptv|^@kctv|^@wsbtv|^@wcnc|^@11alive|^@krqe|^@6abc|^@kprc|^@wthr|^@wreg|^@wbns|^@wmar|^@wkrg|^@business$|^@bloomberg|^@forbes|^@trutv|^@oxygen|^@history|^@natgeo|^@associatedpress|^@usatoday|^@cnbc|amandaseyfried|teamcoco|hollywoodlife|moviefone|^@abc7|^@cbc|^@theoffice|^@insideedition|^@newsmax|^@thedoctors|^@coinbase|^@brut|^@foxla|^@12news|^@fox59|^@ncpc|^@janatabank|^@oregondcbs|^@gamblershelp|^@thenationallottery|^@cineverse|^@wired|^@businessinsider|^@investopedia|^@wikihow|^@epipheo",re.I)
pool={}
for f in glob.glob('yt_search/*.json'):
  try: E=json.load(open(f,encoding='utf-8'))['entries']
  except Exception: continue
  for e in E:
    k=e.get('uploader_id') or e.get('channel_id') or ''
    if (e.get('duration') or 0)<=180 and e.get('duration') and k and not EXC.search(k) and NICHE.search(e.get('title') or ''):
      pool[e['id']]=dict(id=e['id'],channel=k,views=e.get('view_count'),title=e.get('title'),src='search')
CH=['MagnatesMedia','BigDataFactor','IllustratedFinance','VanishingBillions','themoneyfilestv-b7r','Oddsdecoded-j7c','fynbytee','Moneygraphed','scamschool','CalebHammer','KristoferYee','TheInfographicsShow','MrBallen','zackdfilms','NolanGouveia','dse25','MoneyMindAcademyTV','SilentWealthusa0','TheImpossibleChoiceWYR']
for h in CH:
  d=json.load(open(f'yt_ch/{h}.json',encoding='utf-8'))
  for e in d['entries'] or []:
    if NICHE.search(e.get('title') or '') or h in ('VanishingBillions','themoneyfilestv-b7r','Oddsdecoded-j7c','fynbytee','Moneygraphed','IllustratedFinance','BigDataFactor','MagnatesMedia'):
      pool[e['id']]=dict(id=e['id'],channel='@'+h,views=e.get('view_count'),title=e.get('title'),src='tab',subs=d.get('channel_follower_count'))
P=list(pool.values()); print('pool',len(P))
random.seed(7)
# stratify: cap per channel 7, then pick across view quantiles
byc=collections.defaultdict(list)
for p in P: byc[p['channel']].append(p)
cand=[]
for c,L in byc.items():
  random.shuffle(L); cand+=L[:7]
cand.sort(key=lambda p:p['views'] or 0)
n=len(cand); idx=sorted(set(int(i*(n-1)/109) for i in range(110)))
sel=[cand[i] for i in idx]
print('cand',n,'sel',len(sel), collections.Counter(p['channel'] for p in sel).most_common(25))
json.dump(sel,open('yt_sel.json','w',encoding='utf-8'),indent=0,ensure_ascii=False)
