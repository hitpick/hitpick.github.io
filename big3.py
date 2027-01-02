src=open('big2.py').read(); i=src.index("    g=pg(387,751)")
exec(compile(src[:i]+"""    g=pg(387,751); g.wait_for_timeout(3000)
    W="(()=>{const w=document.querySelector('.win.up'),c=w&&[...document.querySelectorAll('.reel .cell')].find(c=>c.item===w.item&&c.tabIndex===0);return w?[w.item.title,Math.round(w.getBoundingClientRect().top),Math.round(w.getBoundingClientRect().bottom),c?Math.round(c.getBoundingClientRect().top):'no cell']:null})()"
    print('start',g.evaluate(W)); k=0
    for x,y,d in((190,600,-110),(190,120,150),(60,600,-110),(60,600,120),(330,120,150),(330,560,130),(190,500,110),(190,610,-100)):
        g.mouse.move(x,y); g.mouse.down(); g.mouse.move(x,y+d,steps=6); g.mouse.up(); g.wait_for_timeout(1900); print(x,'up' if d<0 else 'down',g.evaluate(W)); g.screenshot(path=f'/tmp/d{k}.png'); k+=1
    g.click('#h'); g.wait_for_timeout(2800); print('H',g.evaluate(W))
    g.goto('http://localhost:8123/ko/stars/'); g.wait_for_timeout(300); print([x.split(chr(10))[0] for x in g.locator('.who li').all_inner_texts()][:16]); print(er); b.close()
s.terminate()
""",'x','exec'))
