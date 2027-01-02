import re,pathlib
O=pathlib.Path('dist'); bad=set()
for f in O.rglob('*.html'):
    for h in re.findall(r'href="(/[^"#]*)"',f.read_text()):
        p=O/h.strip('/'); 
        if not (p.is_file() or (p/'index.html').is_file()): bad.add(h)
print('broken',len(bad),list(bad)[:5])
