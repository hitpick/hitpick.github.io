# 바뀐 쪽만 검색 사이트(IndexNow: 빙, 네이버 등)에 알릴 목록을 만든다. 표준 입력: 바뀐 파일 이름들
import json, re, sys
from html import unescape
S = 'https://hitpick.github.io/'; ok = {unescape(u) for u in re.findall(r'<loc>([^<]*)</loc>', open('sitemap.xml').read())}
l = [u for u in (S + f.strip()[:-10] for f in sys.stdin if f.strip().endswith('index.html')) if u in ok][:10000]
if l: print(json.dumps({'host': 'hitpick.github.io', 'key': '5f0c9a7e31d84b62a9e4c7d108b35f26', 'urlList': l}))
