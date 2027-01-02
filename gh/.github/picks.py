# 날마다 조회수 높은 영상 가운데 24개를 섞어 picks-말.xml을 새로 쓴다
import json,random,time,itertools,email.utils,sys
from html import escape as E
S='https://hitpick.github.io/'; P=json.load(open('picks.json')); now=time.time(); day=time.strftime('%Y-%m-%d',time.gmtime(now+9*3600))
for l,p in P.items():
    rd=random.Random(day+l); it=[x for g in itertools.zip_longest(*[rd.sample(r,min(n,len(r))) for n,r in p['rows']]) for x in g if x]; pre=S+('' if l=='en' else l+'/')
    x=f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>{E(p["t"])}</title><link>{pre}</link><atom:link rel="self" type="application/rss+xml" href="{S}picks-{l}.xml"/><atom:link rel="hub" href="https://pubsubhubbub.appspot.com/"/><description>{E(p["d"])}</description><language>{l}</language>'
    for n,(t,u,h,g) in enumerate(it):
        x+=f'<item><title>{E(t)}</title><link>{pre}{u}?r=rss</link><guid>{pre}{u}</guid><pubDate>{email.utils.formatdate(now-n*60)}</pubDate><description>{E(h)}</description>'+(f'<enclosure url="https://i.ytimg.com/vi/{g}/hqdefault.jpg" type="image/jpeg" length="0"/>' if g else '')+'</item>'
    open(f'picks-{l}.xml','w').write(x+'</channel></rss>'); print('picks',l,len(it))
