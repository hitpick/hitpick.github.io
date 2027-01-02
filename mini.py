import json,random
src=open('shot4.py').read(); i=src.index("    c,g=page(375,700); g.goto")
S={'us':["[FULL] 👓🔥Boss, She Said No Again!","[FULL] ❤️🔥Fake Dating My Nemesis Hockey Captain","[FULL] 💥Divorced… with a Secret Baby","⭐[FULL] My Stepmother Stole My Mother's Kidney, So I Turned to a Dangerous Mafia Boss for Revenge! | ReelShort","FULL💗CEO's Contractual Wife:From A Bargain To His Redemption #reels #drama"],'cn':["💗Rural girl was forced to marry a poor boy,didn't expect he was CEO and fell in love with her!KDrama","【Multi Sub】They Thought He Was Weak—The Great Han Emperor Went Full Tyrant","The CEO interviewed his fiancée but fell in love with Cinderella at first sight!💗Korean Drama.💗kiss."],'in':["Adulting Season 1 & Season 2 | Binge Watch Special | Dice Media"],'kr':["[SUB Eng/Esp] 몰아보기_ 웹드라마 여행에서 로맨스를 만날 확률 Season 3"]}
R=[]
for c,l in S.items():
    for k in range(1 if len(l)==1 else 12): R.append([f'{c}{k:09d}'[:11].ljust(11,'x'),(l[k%len(l)]+(f' {k}' if k>=len(l) else '')),'FlipThatDram',c,5400+k*700,''])
src=src.replace("            if '/embed/' in u:","            if u.endswith('/mini'): return r.fulfill(content_type='application/json',headers={'access-control-allow-origin':'*'},body=MJ)\n            if '/embed/' in u:")
i=src.index("    c,g=page(375,700); g.goto")
MJ=json.dumps(R)
exec(compile(src[:i]+"""    c,g=page(387,751,'Asia/Seoul'); U='http://localhost:8123/ko/'; g.goto(U+'dramas/'); g.wait_for_timeout(900)
    P="[document.querySelector('.two [aria-pressed=true]').innerText,document.querySelector('.five [aria-pressed=true]')?.innerText,document.querySelectorAll('#found li').length,document.querySelector('#found b')?.innerText]"
    print(g.evaluate(P)); g.screenshot(path='/tmp/m1.png')
    k=c.new_cdp_session(g)
    def side(d):
        x=200; k.send('Input.dispatchTouchEvent',dict(type='touchStart',touchPoints=[dict(x=x,y=500)]))
        for i in range(1,9): k.send('Input.dispatchTouchEvent',dict(type='touchMove',touchPoints=[dict(x=x+d*i/8,y=500+i)]))
        k.send('Input.dispatchTouchEvent',dict(type='touchEnd',touchPoints=[])); g.wait_for_timeout(250)
    side(-120); print('swipe',g.evaluate(P)); side(-120); print('swipe',g.evaluate(P)); g.screenshot(path='/tmp/m2.png'); side(120); print('back',g.evaluate(P))
    g.click('[data-cc=tv]'); g.wait_for_timeout(200); print('tv',g.evaluate(P)); g.screenshot(path='/tmp/m3.png')
    g.click('.two button'); g.wait_for_timeout(200); print('mini',g.evaluate(P)); g.click('[data-cc=us]'); g.fill('#q','hockey'); g.wait_for_timeout(200); print('search',g.locator('#found li').count()); g.fill('#q',''); g.wait_for_timeout(200); print('cleared',g.locator('#found li').count())
    g.click('#found li:nth-child(4) a'); g.wait_for_timeout(700); print(g.url,g.evaluate('__p.videoId'),g.evaluate("document.querySelectorAll('.watch .grid li').length")); g.screenshot(path='/tmp/m4.png')
    g.goto('http://localhost:8123/ko/dramas/?d=m-us000000001'); g.wait_for_timeout(600); print('link',g.url,g.evaluate("document.querySelector('h1')?.innerText"))
    g.goto(U); g.wait_for_timeout(600); print('home left has mini?',g.evaluate("[...document.querySelectorAll('.reel .cell')].filter(c=>c.item?.kind==='mini').length"))
    c,g=page(387,751,'Asia/Kolkata'); g.goto('http://localhost:8123/hi/dramas/'); g.wait_for_timeout(700); g.screenshot(path='/tmp/m5.png'); g.goto('http://localhost:8123/d/m-us000000002/'); g.wait_for_timeout(300)
    print('errors',er); b.close()
s.terminate(); s2.terminate()
""",'m','exec'))
