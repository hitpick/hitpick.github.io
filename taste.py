src=open('shot4.py').read().replace("getCurrentTime:()=>30,getDuration:()=>4000","getCurrentTime:()=>30,getPlayerState:()=>1,getDuration:()=>window.__d??4")
i=src.index("    c,g=page(375,700); g.goto")
exec(compile(src[:i]+"""    T="localStorage.hp_taste"
    c,g=page(387,751,'Asia/Seoul'); U='http://localhost:8123/ko/'
    g.goto(U+'shorts/'); g.wait_for_timeout(300); g.click('#found li:nth-child(1) a'); g.wait_for_timeout(1500)
    swipe(c,g,150,300); print('quick skip?',g.evaluate(T)); g.wait_for_timeout(3200); swipe(c,g,150,300); print('watched',g.evaluate(T))
    # 춤 좋아하는 사람: 넘겨 보기 절반
    def mix(t,path,n=12):
        g.goto(U); g.evaluate("t=>{localStorage.clear();localStorage.hp_taste=JSON.stringify(t)}",t); g.goto(U+path); g.wait_for_timeout(500); R=[]
        for k in range(n):
            R.append(g.evaluate("k=>{const s=document.querySelectorAll('.sl')[k];const b=s.querySelector('a[href*=watch]').href.split('v=')[1];return HP.data.find(v=>v.t===b).g}",k))
            g.evaluate("k=>document.querySelectorAll('.sl')[k+1]?.scrollIntoView()",k); g.wait_for_timeout(260)
        return R
    print('none ',mix({},'d/v-NSlBlREYPlQ/')); print('dance',mix({'dance':4,'stage':2},'d/v-NSlBlREYPlQ/')); print('anim ',mix({'animation':5,'horror':3},'d/v-zvP8-XrkqUE/')); print('skit ',mix({'skit':6},'d/v-NSlBlREYPlQ/'))
    # 첫 화면 PICK
    def pick(t,x,d,n=10):
        g.goto(U); g.evaluate("t=>{localStorage.clear();localStorage.hp_taste=JSON.stringify(t)}",t); g.goto(U+'?big'); g.wait_for_timeout(3000); R=[]; bad=0
        for k in range(n):
            y=560 if d<0 else 480; g.mouse.move(x,y); g.mouse.down(); g.mouse.move(x,y+d,steps=5); g.mouse.up(); g.wait_for_timeout(1900)
            R.append(g.evaluate("(()=>{const w=document.querySelector('.win.up');return w?w.item.g:null})()")); l=g.evaluate("[...document.querySelectorAll('.reel .cell[tabindex=\\\"0\\\"]')].map(c=>c.item?.id)"); bad+=len(l)!=len(set(l))
        return bad,R
    L={'sageuk':5,'Lee Young-ae':2}
    print('PICK sageuk left',pick(L,60,110)); print('HIT  sageuk left',pick(L,60,-110)); print('PICK none left',pick({},60,110,4)); print('PICK skit right',pick({'skit':5},330,110,6)); print('PICK romance mid',pick({'romance':5},190,110,6))
    print('errors',er); b.close()
s.terminate(); s2.terminate()
""",'t','exec'))
