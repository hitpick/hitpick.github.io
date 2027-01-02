import subprocess,time,glob
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8123','-d','dist'],stdout=-3,stderr=-3); s2=subprocess.Popen(['python3','-m','http.server','8124','-d','/tmp/emb'],stdout=-3,stderr=-3); time.sleep(1)
A=sorted(glob.glob('src/art/*.webp'))
YT='''window.YT={Player:function(el,o){window.__p=o;window.__l=[o.videoId];const f=document.createElement('iframe');f.src='http://127.0.0.1:8124/';el.replaceWith(f);setTimeout(()=>o.events.onReady(),50);Object.assign(this,{destroy(){f.remove()},loadVideoById(x){__l.push(x.videoId)},getCurrentTime:()=>30,getDuration:()=>4000,mute(){},playVideo(){}})}};onYouTubeIframeAPIReady()'''
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); er=[]
    def page(w,h,tz='Asia/Manila',touch=True):
        c=b.new_context(viewport=dict(width=w,height=h),device_scale_factor=2,timezone_id=tz,has_touch=touch,is_mobile=touch); g=c.new_page(); g.on('pageerror',lambda e:er.append(str(e)))
        def rt(r):
            u=r.request.url
            if 'localhost' in u or '127.0.0.1' in u: return r.continue_()
            if 'iframe_api' in u: return r.fulfill(content_type='text/javascript',body=YT)
            if '/embed/' in u: return r.fulfill(content_type='text/html',body='<body style="margin:0;background:#234;color:#fff;height:100vh;overflow:hidden">player')
            if 'ytimg' in u: return r.fulfill(content_type='image/webp',path=A[hash(u)%len(A)])
            r.abort()
        g.route('**/*',rt); return c,g
    st="JSON.stringify([location.pathname,document.querySelector('#feed')?.scrollTop/document.querySelector('#feed')?.clientHeight,window.__l,document.querySelector('.fp').offsetTop])"
    def swipe(c,g,x,y,d=-420):
        k=c.new_cdp_session(g); T=lambda t,yy: k.send('Input.dispatchTouchEvent',dict(type=t,touchPoints=[] if t=='touchEnd' else [dict(x=x,y=yy)]))
        y0=y+200 if d<0 else y-200; T('touchStart',y0)
        for i in range(1,21): T('touchMove',y0+d*i/20); g.wait_for_timeout(12)
        T('touchEnd',0); g.wait_for_timeout(1100)
    c,g=page(375,700); g.goto('http://localhost:8123/shorts/'); g.wait_for_timeout(300); g.click('#found li:nth-child(3) a'); g.wait_for_timeout(700); print('open',g.evaluate(st),'top element:',g.evaluate("document.elementFromPoint(150,300).tagName")); g.screenshot(path='/tmp/f1.png')
    swipe(c,g,150,300); print('swipe on player',g.evaluate(st)); swipe(c,g,350,300); print('swipe beside',g.evaluate(st)); g.screenshot(path='/tmp/f2.png')
    swipe(c,g,150,300,420); print('back down',g.evaluate(st))
    g.evaluate("__p.events.onStateChange({data:0})"); g.wait_for_timeout(1200); print('ended',g.evaluate(st)); g.evaluate("__p.events.onError({data:150})"); g.wait_for_timeout(1200); print('error',g.evaluate(st))
    g.click('.sl:nth-child(2) [data-save]',force=True) if 0 else None
    g.go_back(); g.wait_for_timeout(400); print('back',g.url,g.locator('#found li').count(), g.evaluate("document.querySelector('header').offsetHeight"))
    g.goto('http://localhost:8123/d/v-uoFSOmlfVq4/'); g.wait_for_timeout(400); print('direct, player?',g.evaluate("!!window.__p")); g.click('[data-play]'); g.wait_for_timeout(500); print(g.evaluate(st))
    g.evaluate("[...document.querySelectorAll('.side [data-save]')][0].click()"); print('save',g.evaluate("localStorage.hp_save"),g.locator('.side [data-save]').first.inner_text())
    import json; D=json.loads(open('dist/data-en.js').read().split('window.HP=',1)[1])['data']; br=[d for d in D if 'short' in d['z'] and not d['list'] and len(d['v'])==1]; print('brief en',len(br),[(d['id'],d['len'],d['b']) for d in br])
    K=json.loads(open('dist/data-ko.js').read().split('window.HP=',1)[1])['data']; print('brief ko',[(d['id'],d['len']) for d in K if 'short' in d['z'] and not d['list'] and len(d['v'])==1])
    g.goto('http://localhost:8123/dramas/'); g.goto(f"http://localhost:8123/d/{[d for d in br if 'PH' not in d['b']][0]['id']}/"); g.wait_for_timeout(500); g.screenshot(path='/tmp/f3.png')
    g.goto('http://localhost:8123/d/king-of-baking/'); g.wait_for_timeout(300); print('long has feed?',g.locator('#feed').count())
    c,g=page(1280,760,'America/New_York',False); g.goto('http://localhost:8123/shorts/'); g.click('#found li:nth-child(2) a'); g.wait_for_timeout(600); g.keyboard.press('ArrowDown'); g.wait_for_timeout(900); print('pc key',g.evaluate(st)); g.screenshot(path='/tmp/f4.png')
    print('errors',er); b.close()
s.terminate(); s2.terminate()
