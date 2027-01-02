import subprocess,time
from playwright.sync_api import sync_playwright
from PIL import Image
s=subprocess.Popen(['python3','-m','http.server','8123','-d','dist'],stdout=-3,stderr=-3); time.sleep(1)
W=Image.new('RGB',(774,700),'white'); y=0
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    for w,l in((387,'ko/'),(360,''),(360,'hi/'),(360,'id/')):
        g=b.new_context(viewport=dict(width=w,height=170),device_scale_factor=2).new_page(); g.route('**/*',lambda r:r.continue_() if 'localhost' in r.request.url else r.abort())
        g.goto('http://localhost:8123/'+l); g.wait_for_timeout(400); g.screenshot(path='/tmp/h.png'); i=Image.open('/tmp/h.png').crop((0,0,w*2,170)); W.paste(i,(0,y)); y+=175
W.save('/tmp/hd.png'); s.terminate()
