import asyncio,subprocess,time
from playwright.async_api import async_playwright
s=subprocess.Popen(['python3','-m','http.server','8123','-d','dist'],stdout=-3,stderr=-3); time.sleep(1)
YT='''window.YT={Player:function(el,o){window.__p=o;const f=document.createElement('iframe');f.srcdoc='x';el.replaceWith(f);Object.assign(this,{destroy(){f.remove()},getCurrentTime:()=>30,getDuration:()=>4000,getPlaylistIndex:()=>0,getPlaylist:()=>[1,2],mute(){},playVideo(){}})}};onYouTubeIframeAPIReady()'''
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome')
    er=[]
    pg=await b.new_page(viewport=dict(width=375,height=720),device_scale_factor=2); pg.on('pageerror',lambda e:er.append(str(e)))
    await pg.goto('file:///home/claude/spec/site/preview/index.html'); await pg.wait_for_timeout(700); await pg.screenshot(path='/tmp/1.png')
    a=await pg.evaluate("[...document.querySelectorAll('.cell[tabindex=\"0\"]')].map(e=>e.getAttribute('aria-label'))")
    await pg.click('#h'); await pg.wait_for_timeout(2200); c=await pg.evaluate("[...document.querySelectorAll('.cell[tabindex=\"0\"]')].map(e=>e.getAttribute('aria-label'))")
    print('cells',len(a),'dup',len(a)-len(set(a)),'after spin same',len(set(a)&set(c)))
    bx=await pg.locator('.reel[data-zone=hit] .cell[tabindex="0"]').first.bounding_box(); await pg.mouse.click(bx['x']+40,bx['y']+40); await pg.wait_for_timeout(400); print(pg.url[-40:]); await pg.screenshot(path='/tmp/2.png')
    await pg.select_option('#lang','hi'); await pg.wait_for_timeout(300); await pg.screenshot(path='/tmp/3.png')
    for h in('dramas','stars','search','my','music'): 
      await pg.goto('file:///home/claude/spec/site/preview/index.html#'+h); await pg.wait_for_timeout(150); print(h, (await pg.inner_text('#view'))[:40].replace('\n',' '), await pg.evaluate("document.documentElement.scrollWidth"))
    await pg.goto('file:///home/claude/spec/site/preview/index.html#search'); await pg.fill('#q','shin'); print('found',await pg.locator('#found li').count())
    w=await b.new_page(viewport=dict(width=1280,height=760)); w.on('pageerror',lambda e:er.append(str(e)))
    await w.route('**/*',lambda r: r.continue_() if 'localhost' in r.request.url or r.request.url.startswith('file') or r.request.url.startswith('data') else r.abort() if 0 else r.continue_() if 'localhost' in r.request.url else (r.fulfill(content_type='text/javascript',body=YT) if 'iframe_api' in r.request.url else r.abort()))
    await w.goto('http://localhost:8123/'); await w.wait_for_timeout(500); await w.locator('.reel[data-zone=pick] .cell[tabindex="0"]').first.click(); await w.wait_for_timeout(500)
    print(w.url, await w.evaluate("JSON.stringify([__p.videoId,__p.playerVars])"))
    await w.evaluate("__p.events.onError({data:150})"); print('fail box',await w.locator('.fail').count()); await w.click('[data-next]'); await w.wait_for_timeout(300); print(w.url)
    await w.goto('http://localhost:8123/ko/d/king-of-baking/'); await w.wait_for_timeout(300); await w.click('[data-play]'); await w.wait_for_timeout(300); await w.evaluate("__p.events.onStateChange({data:0})"); await w.wait_for_timeout(200); print('part2',await w.evaluate("__p.videoId")); await w.select_option('#lang','id'); await w.wait_for_timeout(500); print(w.url, await w.inner_text('h1'))
    await w.goto('http://localhost:8123/stars/iu/'); await w.wait_for_timeout(300); print('IU',await w.locator('.grid li').count())
    await w.goto('file:///home/claude/spec/site/preview/index.html'); await w.wait_for_timeout(500); await w.screenshot(path='/tmp/4.png')
    print('errors',er); await b.close()
asyncio.run(main()); s.terminate()
