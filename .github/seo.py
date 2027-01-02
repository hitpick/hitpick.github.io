# 검색에 잘 나오게: 제목·설명·구조화 데이터·메뉴 링크·사이트맵을 채운다. 여러 번 돌려도 결과가 같다.
import json, os, re, time
from html import escape, unescape
S = 'https://hitpick.github.io/'; LANGS = ['en', 'hi', 'id', 'ko']; TODAY = time.strftime('%Y-%m-%d', time.gmtime(time.time() + 9 * 3600))
E = lambda s: escape(str(s), quote=True)
pre = lambda l: '' if l == 'en' else l + '/'
DATA = {l: json.loads(re.match(r'window\.HP=(.*?);?\s*$', open(f'data-{l}.js').read(), re.S).group(1)) for l in LANGS}
NAV = {l: DATA[l]['ui'][l] for l in LANGS}

# {t} 제목 {y} (연도) {k} 종류 {n} 길이 {w} 배우
DRAMA = {'en': ('{t}{y} Watch Free, {k}', 'Watch free: {k}, {n}{w}. No sign-up.', ', with {}'),
         'hi': ('{t}{y} मुफ़्त देखें, {k}', 'मुफ़्त देखें: {k}, {n}{w}। साइन-अप नहीं।', ', कलाकार {}'),
         'id': ('Nonton {t}{y} Gratis, {k}', 'Nonton gratis: {k}, {n}{w}. Tanpa daftar.', ', dibintangi {}'),
         'ko': ('{t}{y} 몰아보기 무료, {k}', '무료로 보기: {k}, {n}{w}. 가입 없음.', ', 출연 {}')}
MINI = {'en': '{} | Full Short Drama Free', 'hi': '{} | पूरा शॉर्ट ड्रामा मुफ़्त', 'id': '{} | Drama Pendek Lengkap Gratis', 'ko': '{} | 숏폼드라마 전편 무료'}
FILM = {'en': '{} Full Movie Free, {}', 'hi': '{} पूरी फ़िल्म मुफ़्त, {}', 'id': 'Nonton {} Film Lengkap Gratis, {}', 'ko': '{} 영화 전편 무료, {}'}
STAR = {'en': ('{} Dramas: Watch Free', 'Free official K-dramas with {}: {}.'), 'hi': ('{} के ड्रामा मुफ़्त देखें', '{} के मुफ़्त आधिकारिक कोरियाई ड्रामा: {}।'),
        'id': ('Drama {}: Nonton Gratis', 'Drama Korea resmi gratis bersama {}: {}.'), 'ko': ('{} 출연 드라마 무료 보기', '{} 출연 드라마를 공식 영상으로 무료로 보기: {}.')}
LIST = {'dramas/': {'en': ('K-dramas and Full Short Dramas, Free', 'Watch free official K-dramas and full short dramas. Recaps, full series and hidden gems. No sign-up.'),
                    'hi': ('कोरियाई ड्रामा और पूरे शॉर्ट ड्रामा मुफ़्त', 'मुफ़्त आधिकारिक कोरियाई ड्रामा और पूरे शॉर्ट ड्रामा देखें। साइन-अप नहीं।'),
                    'id': ('Nonton Drama Korea dan Drama Pendek Gratis', 'Nonton drama Korea resmi dan drama pendek lengkap, gratis. Tanpa daftar.'),
                    'ko': ('한국 드라마 몰아보기, 숏폼드라마 전편 무료', '한국 드라마 공식 영상과 숏폼드라마 전편을 무료로 보세요. 가입 없음.')},
        'movies/': {'en': ('Full Movies Free, Official on YouTube', 'Watch {n} full movies free from official YouTube channels. No sign-up.'),
                    'hi': ('पूरी फ़िल्में मुफ़्त देखें', 'आधिकारिक YouTube चैनलों से {n} पूरी फ़िल्में मुफ़्त देखें। साइन-अप नहीं।'),
                    'id': ('Nonton Film Lengkap Gratis', 'Nonton {n} film lengkap gratis dari kanal resmi YouTube. Tanpa daftar.'),
                    'ko': ('영화 전편 무료 보기', '유튜브 공식 채널의 영화 전편 {n}편을 무료로 보세요. 가입 없음.')},
        'videos/': {'en': ('Fun Videos Worth Watching', '{n} fun videos picked from YouTube. Swipe and watch, no sign-up.'),
                    'hi': ('देखने लायक मज़ेदार वीडियो', 'YouTube से चुने {n} मज़ेदार वीडियो। साइन-अप नहीं।'),
                    'id': ('Video Seru Pilihan', '{n} video seru pilihan dari YouTube. Tanpa daftar.'), 'ko': ('재미있는 동영상 모음', '유튜브에서 고른 재미있는 동영상 {n}개. 가입 없이 바로 보세요.')},
        'shorts/': {'en': ('Best Shorts to Swipe', '{n} shorts picked from YouTube. Just swipe and watch.'), 'hi': ('बेहतरीन शॉर्ट्स', 'YouTube से चुने {n} शॉर्ट्स। बस स्वाइप करें और देखें।'),
                    'id': ('Shorts Pilihan', '{n} shorts pilihan dari YouTube. Tinggal geser dan tonton.'), 'ko': ('재미있는 쇼츠 모음', '유튜브에서 고른 쇼츠 {n}개. 넘기면서 바로 보세요.')},
        'stars/': {'en': ('Korean Drama Stars', 'Find free official K-dramas by actor: {n} stars.'), 'hi': ('कोरियाई ड्रामा के सितारे', 'कलाकार से मुफ़्त कोरियाई ड्रामा खोजें: {n} सितारे।'),
                   'id': ('Bintang Drama Korea', 'Cari drama Korea gratis menurut aktor: {n} bintang.'), 'ko': ('한국 드라마 배우별 보기', '배우 {n}명의 드라마를 공식 영상으로 무료로 보세요.')},
        'music/': {'en': ('Listen to Music Free: K-pop and Hits', 'Listen free to K-pop and hit songs, official videos. No sign-up.'), 'hi': ('मुफ़्त संगीत: K-pop और हिट गाने', 'K-pop और हिट गाने मुफ़्त सुनें। साइन-अप नहीं।'),
                   'id': ('Dengar Musik Gratis: K-pop dan Lagu Hits', 'Dengar K-pop dan lagu hits gratis. Tanpa daftar.'), 'ko': ('노래 무료 듣기: 케이팝과 인기곡', '케이팝과 인기곡을 공식 영상으로 무료로 들으세요. 가입 없음.')}}

def secs(n):
    m = re.fullmatch(r'(?:(\d+)h ?)?(?:(\d+)m)?', n or '')
    return int(m[1] or 0) * 3600 + int(m[2] or 0) * 60 if m and n else 0
def read(u): return open(u + 'index.html').read()
def view(h): return re.search(r'(<section id="view"[^>]*>)(.*?)(</section>)', h, re.S)
def h1(h): m = re.search(r'<h1>(.*?)</h1>', h, re.S); return unescape(re.sub('<[^>]+>', '', m[1])) if m else ''
def sub1(rx, new, h):
    h, n = re.subn(rx, lambda m: new, h, count=1, flags=re.S)
    if n != 1: raise SystemExit('못 찾음: ' + rx)
    return h
def head(h, title, desc, ld, og='website'):
    t = E(title + ' | HitPick'); h = sub1(r'<title>.*?</title>', f'<title>{t}</title>', h); h = sub1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{t}">', h)
    if desc:
        d = E(desc); h = sub1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{d}">', h); h = sub1(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{d}">', h)
    return ldjson(h, ld)
def ldjson(h, ld):
    h = re.sub(r'<script type="application/ld\+json">.*?</script>', '', h, flags=re.S)
    if not ld: return h
    j = json.dumps({'@context': 'https://schema.org', '@graph': ld}, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
    return h.replace('</head>', f'<script type="application/ld+json">{j}</script></head>', 1)
def crumbs(l, *way):
    return {'@type': 'BreadcrumbList', 'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': S + pre(l) + p} for i, (n, p) in enumerate([('HitPick', ''), *way])]}
def facts(h, text):                                            # 첫 화면 글에 사실 한 줄
    h = re.sub(r'<p class="meta" data-seo>.*?</p>', '', h, flags=re.S)
    return h.replace('<ul class="grid">', f'<p class="meta" data-seo>{E(text)}</p><ul class="grid">', 1)
def nav(h, l):                                                 # 스크립트 없이도 따라갈 수 있는 메뉴
    return re.sub(r'data-go="([a-z/]*)" href="[^"]*"', lambda m: f'data-go="{m[1]}" href="/{pre(l)}{m[1]}"', h)

old = {u: m for u, m in re.findall(r'<url><loc>([^<]*)</loc>(?:<lastmod>([^<]*)</lastmod>)?', open('sitemap.xml').read())}
VENUE = {x[0]: x[2] for g in json.load(open('music.json'))['v'].values() for x in g if len(x) > 2 and x[2]}   # 노래 영상의 무대 이름
def share(h, l):                                               # 대표 그림이 없는 쪽에는 HitPick 그림
    if re.search(r'property="og:image" content="(?!https://hitpick\.github\.io/share-)', h): return h
    h = re.sub(r'<meta property="og:image(?::\w+)?" content="[^"]*">', '', h)
    return h.replace('<meta name="twitter:card"', f'<meta property="og:image" content="{S}share-{l}.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card"', 1)
byid = {l: {v['id']: v for v in DATA[l]['data']} for l in LANGS}
out, changed = [], []
for loc in old:
    u = unescape(loc)[len(S):]; l = u.split('/')[0] if u.split('/')[0] in LANGS[1:] else 'en'; p = u[len(pre(l)):]; T = NAV[l]
    was = h = read(u); video = None; seg = p.split('/')
    if 'noindex' in h: raise SystemExit('사이트맵에 숨긴 쪽이 있음: ' + u)
    if seg[0] == 'd':
        i = seg[1]; v = byid[l].get(i); name = h1(h); desc = None
        if i.startswith('m-'):
            title = MINI[l].format(name); yt = i[2:]; m = re.search(r'<p class="meta">([^<·]*?) ·', h); n = m[1] if m else ''; h = head(h, title, None, [crumbs(l, (T['drama'], 'dramas/'), (name, p))])
        elif i.startswith('f-'):
            yt = i[2:]; n = v['len']; who = [x.strip() for x in v.get('by', '').split(',') if x.strip()]
            mv = {'@type': 'Movie', 'name': name, 'url': S + u, 'image': f'https://i.ytimg.com/vi/{yt}/hqdefault.jpg'}
            if secs(n): mv['duration'] = f'PT{secs(n) // 60}M'
            if who: mv['actor'] = [{'@type': 'Person', 'name': x} for x in who]
            h = head(h, FILM[l].format(name, n), None, [mv, crumbs(l, (T['film'], 'movies/'), (name, p))])
        elif v:
            yt = v['t']; n = v['len'] if secs(v['len']) else ''; cast = [x for x in v['cast'].split(', ') if x and x not in ('Web drama', 'KBS Drama Special')]; tt, dd, ww = DRAMA[l]
            size = n or re.sub(r'(\d+) parts', lambda m: m[1] + ('편' if l == 'ko' else ' ' + T['parts']), re.sub(r'(\d+) episodes', lambda m: m[1] + ('부작' if l == 'ko' else ' ' + T['episodes']), v['len']))
            fact = dd.format(k=T[v['kind']], n=size, w=ww.format(', '.join(cast)) if cast else ''); title = tt.format(t=name, y=f" ({v['y']})" if v['y'] else '', k=T[v['kind']])
            tv = {'@type': 'TVSeries', 'name': name, 'alternateName': v['title'] if l == 'ko' else v['ko'], 'url': S + u, 'image': f'https://i.ytimg.com/vi/{yt}/hqdefault.jpg', 'description': v['h'].get(l) or fact}
            if v['y']: tv['datePublished'] = str(v['y'])
            if cast: tv['actor'] = [{'@type': 'Person', 'name': x} for x in cast]
            h = facts(head(h, title, ((v['h'].get(l) or '') + ' ' + fact).strip(), [tv, crumbs(l, (T['drama'], 'dramas/'), (name, p))]), fact)
        else: raise SystemExit('자료 없음: ' + u)
        d = unescape(re.search(r'name="description" content="([^"]*)"', h)[1])
        video = (yt, name, d, secs(n))
    elif seg[0] == 'music' and seg[1]:
        name = h1(h); by = unescape(re.search(r'<p class="meta">(.*?)</p>', h)[1]) if '<p class="meta">' in h else ''
        spot = VENUE.get(seg[1], ''); full = f'{name} - {by}' if by else name
        if spot and spot not in full: full += f' ({spot})'
        h = head(h, full, None, None)
        ld = {'@type': 'MusicRecording', 'name': name, 'url': S + u}
        if by: ld['byArtist'] = {'@type': 'MusicGroup', 'name': by}
        h = ldjson(h, [ld, crumbs(l, (T['music'], 'music/'), (name, p))]); video = (seg[1], full, unescape(re.search(r'name="description" content="([^"]*)"', h)[1]), 0)
    elif seg[0] == 'stars' and seg[1]:
        name = h1(h); ds = [unescape(x) for x in re.findall(r'<b>(.*?)</b>', view(h)[2])]; t, d = STAR[l]
        h = head(h, t.format(name), d.format(name, ', '.join(ds)), [{'@type': 'Person', 'name': name, 'url': S + u}, crumbs(l, (T['stars'], 'stars/'), (name, p))])
    elif p in LIST:
        if p == 'music/':
            songs = []
            for s in sorted(os.listdir(u)):
                if os.path.isfile(f'{u}{s}/index.html'):
                    x = read(f'{u}{s}/')
                    if 'noindex' not in x:
                        b = re.search(r'<p class="meta">(.*?)</p>', x); songs.append((b[1] if b else '', f'<li><a href="/{u}{s}/"><b>{E(h1(x))}</b> {b[1] if b else ""}</a></li>'))
            m = view(h); h = h[:m.start()] + m[1] + f'<div class="pad"><h1>{E(T["music"])}</h1><ul class="grid">{"".join(x[1] for x in sorted(songs))}</ul></div>' + m[3] + h[m.end():]
        t, d = LIST[p][l]; n = view(h)[2].count('<li>')
        h = head(h, t, d.format(n=n), [crumbs(l, (T[{'dramas/': 'drama', 'movies/': 'film', 'videos/': 'video', 'shorts/': 'short'}.get(p, p[:-1])], p))])
    elif p == '': h = ldjson(h, [{'@type': 'WebSite', 'name': 'HitPick', 'url': S + u, 'inLanguage': l}])
    if p == 'dramas/':
        h = re.sub(r'<li data-seo>.*?</li>', '', h); h = h.replace('<ul class="who">', '<ul class="who">' + ''.join(f'<li data-seo><a href="/{pre(l)}{a}">{E(T[k])}</a></li>' for a, k in [('movies/', 'film'), ('stars/', 'stars')]), 1)
    h = share(nav(h, l), l)
    if h != was: open(u + 'index.html', 'w').write(h); changed.append(loc)
    mod = TODAY if h != was else old[loc]; x = f'<url><loc>{loc}</loc>' + (f'<lastmod>{mod}</lastmod>' if mod else '')
    if video:
        y, t, d, n = video
        x += f'<video:video><video:thumbnail_loc>https://i.ytimg.com/vi/{y}/hqdefault.jpg</video:thumbnail_loc><video:title>{E(t[:100])}</video:title><video:description>{E(d[:2000])}</video:description><video:player_loc>https://www.youtube.com/embed/{y}</video:player_loc>' + (f'<video:duration>{n}</video:duration>' if 0 < n <= 28800 else '') + '</video:video>'
    out.append(x + '</url>')
new = '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">' + '\n'.join(out) + '</urlset>'
if new != open('sitemap.xml').read(): open('sitemap.xml', 'w').write(new)
print('쪽', len(out), '바뀜', len(changed))
