import sys,re
from curl_cffi import requests
for h in sys.argv[1:]:
    try:
        r=requests.get(f'https://www.tiktok.com/@{h}',impersonate='chrome',timeout=30)
        s=re.search(r'"secUid":"([^"]+)"',r.text); f=re.search(r'"followerCount":(\d+)',r.text); v=re.search(r'"videoCount":(\d+)',r.text); hc=re.search(r'"heartCount":(\d+)',r.text)
        print(h, s.group(1) if s else None, f.group(1) if f else None, v.group(1) if v else None, hc.group(1) if hc else None)
    except Exception as e: print(h,'ERR',e)
