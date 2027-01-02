import subprocess,time,re
from playwright.sync_api import sync_playwright
s=subprocess.Popen(['python3','-m','http.server','8123','-d','dist'],stdout=-3,stderr=-3); a=subprocess.Popen(['node','serve.mjs'],cwd='api',stdout=subprocess.PIPE); a.stdout.readline()
YT=re.search(r"YT='''(.*?)'''",open('shot.py').read(),re.S).group(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome'); er=[]
    g=b.new_page(viewport=dict(width=375,height=720),device_scale_factor=2); g.on('pageerror',lambda e:er.append(str(e)))
    g.route('**/*',lambda r: r.continue_() if 'localhost' in r.request.url else r.fulfill(content_type='text/javascript',body=YT) if 'iframe_api' in r.request.url else r.abort())
    for l in('','hi/','id/','ko/'):
      g.goto(f'http://localhost:8123/{l}d/descendants-of-the-sun/' if l=='ko/' else f'http://localhost:8123/{l}d/king-of-baking/'); g.wait_for_timeout(250); n=l[:-1] or 'en'
      g.screenshot(path=f'/tmp/a-{n}.png'); g.click('[data-sub]'); g.wait_for_selector('#sub[open]'); g.screenshot(path=f'/tmp/b-{n}.png')
      g.click('[data-mail]'); g.fill('#sub input','me@example.com'); g.screenshot(path=f'/tmp/c-{n}.png'); g.click('#sub form button'); g.wait_for_selector('[data-unsub]'); print(n,g.inner_text('#sub').replace('\n',' | ')); 
      g.click('[data-unsub]'); g.wait_for_timeout(400); print(g.inner_text('#toast'), '/', g.inner_text('[data-sub]'))
      g.goto(f'http://localhost:8123/{l}privacy/'); g.wait_for_timeout(150); print(g.inner_text('h1'), g.evaluate('document.documentElement.scrollWidth')); g.screenshot(path=f'/tmp/p-{n}.png')
      g.goto(f'http://localhost:8123/{l}my/'); g.wait_for_timeout(150); g.screenshot(path=f'/tmp/m-{n}.png')
    g.goto('http://localhost:8123/ko/d/descendants-of-the-sun/'); g.click('[data-play]'); g.wait_for_timeout(300); g.evaluate("__p.events.onStateChange({data:1})"); g.wait_for_timeout(5300)
    g.goto('http://localhost:8123/ko/d/good-manager/'); g.click('[data-play]'); g.wait_for_timeout(300); g.evaluate("__p.events.onError({data:150})"); g.wait_for_timeout(300)
    g.goto('http://localhost:8787/admin#owner'); g.wait_for_timeout(600); g.screenshot(path='/tmp/admin.png',full_page=True); print(g.inner_text('#m')[:900])
    g.goto('http://localhost:8787/admin#no'); g.reload(); g.wait_for_timeout(400); print(g.inner_text('#m')); print('errors',er)
finally: s.terminate(); a.terminate()
