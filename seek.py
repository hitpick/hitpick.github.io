src=open('shot4.py').read(); i=src.index("    c,g=page(375,700); g.goto")
src=src.replace("getCurrentTime:()=>30,getDuration:()=>4000","getCurrentTime:()=>window.__t??30,getDuration:()=>4000,seekTo(s){window.__t=s;(window.__k??=[]).push(Math.round(s))}")
i=src.index("    c,g=page(375,700); g.goto")
code=src[:i]+"""    for n,w,h,path in(('short',387,700,'ko/shorts/'),('video',387,700,'ko/videos/'),('drama',387,700,'ko/d/king-of-baking/'),('land',844,390,'ko/d/king-of-baking/')):
        c,g=page(w,h,'Asia/Seoul'); g.goto('http://localhost:8123/'+path); g.wait_for_timeout(300)
        if n in('short','video'): g.click('#found li:nth-child(2) a')
        else: g.click('[data-play]')
        g.wait_for_timeout(900)
        def tap(sel,fx,fy):
            r=g.evaluate("s=>{const e=[...document.querySelectorAll(s)].find(x=>x.getBoundingClientRect().width&&x.getBoundingClientRect().top<innerHeight);const r=e.getBoundingClientRect();return[r.x,r.y,r.width,r.height]}",sel); g.touchscreen.tap(r[0]+r[2]*fx,r[1]+r[3]*fy); g.wait_for_timeout(150); return [round(x) for x in r],g.evaluate("window.__k"),g.evaluate("location.pathname")
        print(n,'tap 75%',tap('.seek .ln',.75,.5)); g.wait_for_timeout(300); g.screenshot(path=f'/tmp/k_{n}.png')
        if n in('video','drama'):
            g.evaluate("document.querySelector('[data-size]')"); g.locator('[data-size]:visible').first.click(); g.wait_for_timeout(700)
            print('  big',g.evaluate("!!document.querySelector('.big')"),tap('.bar .seek .ln',*((.25,.5) if w<h else (.5,.75)))); g.screenshot(path=f'/tmp/k_{n}2.png')
            print('  iframe',g.evaluate("JSON.stringify(document.querySelector('.big iframe').getBoundingClientRect())"))
    c,g=page(1280,760,'America/New_York',False); g.goto('http://localhost:8123/shorts/'); g.click('#found li:nth-child(2) a'); g.wait_for_timeout(700); g.screenshot(path='/tmp/k_pc.png')
    print('errors',er); b.close()
s.terminate(); s2.terminate()
"""
exec(compile(code,'k','exec'))
