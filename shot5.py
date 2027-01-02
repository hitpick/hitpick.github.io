src=open('shot4.py').read(); i=src.index("    c,g=page(375,700); g.goto")
code=src[:i]+"""    for n,w,h,path in(('a',387,750,'ko/d/king-of-baking/'),('b',387,750,'ko/videos/'),('c',844,390,'ko/d/hotel-del-luna/'),('d',387,750,'ko/shorts/')):
        c,g=page(w,h,'Asia/Seoul'); g.goto('http://localhost:8123/'+path); g.wait_for_timeout(300)
        if n in'bd': g.click('#found li:nth-child(2) a')
        else: g.click('[data-play]')
        g.wait_for_timeout(800); print(n,g.evaluate("[!!document.querySelector('.big'),JSON.stringify(document.querySelector('iframe').getBoundingClientRect())]")); g.screenshot(path=f'/tmp/g{n}.png')
        if n=='zz': g.click('[data-after]'); g.wait_for_timeout(1200); print('next',g.url,g.evaluate("__l.length"))
        if n!='d':
            g.locator('[data-size]:visible').first.click(); g.wait_for_timeout(200); print(' toggled',g.evaluate("!!document.querySelector('.big')")); g.screenshot(path=f'/tmp/g{n}2.png')
            g.locator('[data-size]:visible').first.click(); g.wait_for_timeout(200); print(' big again',g.evaluate("!!document.querySelector('.big')"))
    c,g=page(1280,760,'America/New_York',False); g.goto('http://localhost:8123/d/king-of-baking/'); g.wait_for_timeout(200); print('pc',g.locator('.box').count())
    print('errors',er); b.close()
s.terminate(); s2.terminate()
"""
exec(compile(code,'s5','exec'))
