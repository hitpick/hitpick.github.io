# 만들기: python3 build.py   결과: dist/(인터넷에 올릴 사이트), preview/index.html(미리보기)
# 바꿀 수 있는 값: SITE(사이트 주소), BASE(하위 주소), OPEN=1(검색에 공개)
import json,os,re,shutil,base64,html,pathlib
from collections import Counter
R=pathlib.Path(__file__).parent; S=R/'src'; SITE=os.environ.get('SITE','https://example.com').rstrip('/'); BASE=os.environ.get('BASE','/'); OPEN=os.environ.get('OPEN')=='1'; API=os.environ.get('API','').rstrip('/'); VAPID=os.environ.get('VAPID','')   # API가 비면 구독 기능이 꺼진다
ui=json.loads((S/'ui.json').read_text()); L=['en','hi','id','ko']
PT={'jewel-in-the-palace':'JzAOM5EvsX4','she-was-pretty':'b0q_EeM_Grk','lovers-in-paris':'T6PUSl-odyo','all-in':'4t9vrI_H4ns','empress-ki':'NhZKb3FXdgo','dong-yi':'xCcMeBIkBeM','hur-jun':'wBmiSPpuUnw','horse-doctor':'R4sAkWh4Q04','merchant-of-joseon':'vDCIpH0NAT0','the-moon-of-seoul':'5eh8aL2Vr30','sons-and-daughters':'q20MG5VTKgM','twinkle-twinkle':'4rIBnqOsmRM','the-greatest-love':'Vi4-HkeUO0M','pasta':'H0r6o_GjqDc','yi-san':'RrQ3slERNfA'}
CH={'YTKISS':'boys-over-flowers','디글 (tvN)':'hotel-del-luna','SBS Catch':'suspicious-partner i-can-hear-your-voice','뮤드':'ordinary-but-special once-again is-there-a-formula-for-love the-witchs-eye',
'KBS Drama Classic':'autumn-in-my-heart','JTBC 또 봐야지':'reborn-rich','KBS Drama':'winter-sonata descendants-of-the-sun good-manager the-producers fight-for-my-way moonlight-drawn-by-clouds bridal-mask im-sorry-i-love-you king-of-baking nice-guy youre-the-best neighborhood-lawyer korea-khitan-war go-back-couple good-doctor doctor-prisoner sell-your-haunted-house big young-lady-and-gentleman iris discovery-of-love youth-of-may legend-of-the-patriots bad-prosecutor the-slave-hunters my-only-one'}
ch={i:c for c,l in CH.items() for i in l.split()}
D=[]
for line in (R/'data.txt').read_text().splitlines():
    i,v,ko,t,cast,y,z,en,ln,e,hi,idn,k=line.split('|'); pl=v.split('@')[0] if v.startswith('PL') else None; st=v.split('@')[1] if '@' in v else None; z=z.split(); vs=[st] if st else [] if pl else v.split(',')
    c=ch.get(i) or ('SBS World' if pl.startswith('PLSh') else "Diggin' K-Contents" if pl.startswith(('PLOsWS9','PLZZz3','PLSozPs','PLD5bbu','PLXzdW')) else 'KBS WORLD TV') if st else ch.get(i) or ('SBS 빽드' if pl and pl.startswith('PLxf') else '옛드 (MBC)' if pl else 'KBS WORLD TV' if 'hidden' in z else 'SBS 빽드')
    D.append(dict(id=i,v=vs,list=pl,t=st or (PT[i] if pl else {'autumn-in-my-heart':'cvbs9m85Si8'}.get(i,vs[0])),ko=ko,title=t,cast=cast,y=int(y) or None,z=z,en=int(en),len=ln,kind='whole' if st else 'eps' if pl else 'full' if 'hidden' in z else 'recap',ch=c,h=dict(en=e,hi=hi,id=idn,ko=k)))
assert len({d['id'] for d in D})==len(D)
FULL={}
for line in (R/'full.txt').read_text().splitlines():
    i,v,ln,en,c=line.split('|'); pl,st=v.split('@'); FULL[i]=dict(v=[st],list=pl,t=st,len=ln,en=int(en),ch=c,kind='whole')
CL=[]   # clips.txt: 유튜브 번호|v(동영상) 또는 s(쇼츠)|제목|채널|초
for line in (R/'clips.txt').read_text().splitlines():
    if not line.strip(): continue
    i,k,t,c,n=line.split('|'); n=int(n); CL.append(dict(id='v-'+i,v=[i],list=None,t=i,ko=t,title=t,cast='',y=None,z=[],en=None,len=f'{n//60}:{n%60:02d}',kind='video' if k=='v' else 'short',ch=c,h=dict.fromkeys(L,'')))
assert len({c['id'] for c in CL})==len(CL)
BLOCK=set((R/'blocked.txt').read_text().split()); ids={d['id'] for d in D}; KR=set((R/'blocked_kr.txt').read_text().split()); assert BLOCK|KR|set(FULL)<=ids
DL={l:[d for d in D if d['id'] not in KR] if l=='ko' else [{**d,**FULL.get(d['id'],{})} for d in D if d['id'] not in BLOCK] for l in L}; SH={x.split()[0]:x.split()[1] for x in (R/'shots.txt').read_text().splitlines() if x.strip()}   # shots.txt: 첫 화면에 쓸 글씨 없는 장면 사진(1~3), z는 위아래 검은 띠가 있는 것
RG={i:r for x in (R/'regions.txt').read_text().splitlines() if x.strip() for r,l in[x.split('|')] for i in l.split()}   # regions.txt: 유튜브가 알려 준 막힌 나라
CL=[{**c,**({'p':SH.get(c['t'],'2')} if c['kind']=='video' else {})} for c in CL]
DL={l:[{**d,'p':SH.get(d['t'],'2'),'b':','.join(sorted({c for i in {d['t'],*d['v']} for c in RG.get(i,'').split(',') if c}))} for d in x]+CL for l,x in DL.items()}
for l,x in DL.items(): print(l,{c:sum(c not in d.get('b','') for d in x if d['cast']) for c in('IN','ID','PH','US','KR')})   # 한국어 화면은 한국에서, 외국어 화면은 해외에서 열리는 것만
TG={x.split('|')[0]:x.split('|')[1] for x in (R/'tags.txt').read_text().splitlines() if '|' in x and x[0]!='#'}; miss=[d['id'] for x in DL.values() for d in x if (d['t'] if d['id'].startswith('v-') else d['id']) not in TG]; assert not miss,('꼬리표 없음',miss)
DL={l:[{**d,'g':TG[d['t'] if d['id'].startswith('v-') else d['id']]} for d in x] for l,x in DL.items()}
FI=[]   # films.txt: 유튜브 번호|나라|제목|출연|채널|초|조회수(백만)|한국어 제목. 제작사나 배급사가 올린 것만
for line in (R/'films.txt').read_text().splitlines():
    i,c,t,by,h,n,w,*k=line.split('|'); n=int(n); k=k or ['','']; FI.append(dict(id='f-'+i,v=[i],list=None,t=i,ko=k[0] or t,title=t,cast='',by=by,y=None,z=[],en=None,len=f'{n//3600}h {n%3600//60}m',kind='film',cc=c,ch=h,h=dict.fromkeys(L,''),p='2',b=k[1] if len(k)>1 else '',g='film',w=float(w),n=n))
FI.sort(key=lambda x:-x['w']); assert len({x['id'] for x in FI})==len(FI); DL={l:x+[{k:v for k,v in f.items() if k not in('w','n')} for f in FI] for l,x in DL.items()}
days=[x.split() for x in (R/'days.txt').read_text().splitlines() if x.strip()]; NEW=days[-1] if days else ['']; assert set(NEW[1:])<=ids   # days.txt 한 줄: 2026-12-21 slug slug
js='\n'.join(re.sub(r'^import .*$','',re.sub(r'^export ','',(S/f).read_text(),flags=re.M),flags=re.M) for f in ('h.js','reel.js','app.js'))
css=(S/'app.css').read_text(); shell=(S/'shell.html').read_text(); uri=lambda p:'data:image/webp;base64,'+base64.b64encode(p.read_bytes()).decode()
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'); E=html.escape
def fill(s,**k):
    for a,b in k.items(): s=s.replace(f'@@{a}@@',b)
    return s
# 미리보기
(R/'preview').mkdir(exist_ok=True); arts={p.stem:uri(p) for p in sorted((S/'art').glob('*.webp'))}
(R/'preview/index.html').write_text(f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>HitPick</title>
<meta name="claude:search" content="HitPick: working preview of a free drama picking site. A neon letter H fills the screen with {len(D)} real dramas that spin like a slot machine. Tap one for its page, with cast, story line, save and share. English, Hindi, Indonesian and Korean. Background pictures are samples.">
<style>{css}</style></head><body>{fill(shell,home='#home',word=uri(S/'word.webp'),bh='',vh=' hidden',view='')}
<script>window.HP={J(dict(preview=True,base='',lang='ko',ui=ui,data=DL['ko'],art=arts))};try{{const l=JSON.parse(localStorage.getItem('hp_lang'));if(HP.ui[l])HP.lang=l}}catch{{}}</script>
<script type="module">
{js}
</script></body></html>''')
# 진짜 사이트
O=R/'dist'; shutil.rmtree(O,ignore_errors=True); O.mkdir(); (O/'app.js').write_text(js); (O/'app.css').write_text(css); [shutil.copy(S/f,O) for f in('word.webp','sw.js','icon-192.png','icon-512.png')]; shutil.copytree(S/'intro',O/'intro')
import hashlib; VER=hashlib.md5((js+css+J(DL)+J(ui)+J(NEW)+API).encode()).hexdigest()[:8]   # 새로 올리면 손님 폰이 옛 파일을 쓰지 않게 한다
slug=lambda s:re.sub(r'[^a-z0-9]+','-',s.lower()).strip('-')
AL={}
for l in L:
    AL[l]={}
    for d in DL[l]:
        for a in d['cast'].split(', '):
            if a and a not in('Web drama','KBS Drama Special'): AL[l].setdefault(a,[]).append(d)
pre=lambda l:BASE+('' if l=='en' else l+'/')
nm=lambda d,l:d['ko'] if l=='ko' else d['title']
urls=[]
ONE=dict(en='Watch {0} free. Full short drama, {1}, from {2} on YouTube. No sign-up.',hi='{0} मुफ़्त में देखें। पूरा शॉर्ट ड्रामा, {1}, YouTube पर {2} से। साइन-अप नहीं।',id='Tonton {0} gratis. Drama pendek lengkap, {1}, dari {2} di YouTube. Tanpa daftar.',ko='{0} 무료로 보기. 숏폼드라마 전편 {1}, 유튜브 {2} 채널 영상. 가입 없이 바로 보세요.')
HUB=dict(en='{0}: full short dramas in one video, sorted by views and likes. Free, no sign-up.',hi='{0}: पूरे शॉर्ट ड्रामा एक ही वीडियो में, सबसे ज़्यादा देखे गए पहले। मुफ़्त, साइन-अप नहीं।',id='{0}: drama pendek lengkap dalam satu video, yang paling disukai di atas. Gratis, tanpa daftar.',ko='{0}: 숏폼드라마 완결편을 조회수와 좋아요 순으로 모았습니다. 무료, 가입 없음.')
FDESC=dict(en='Watch {0} free. Full movie, {2}, {1}. From {3} on YouTube. No sign-up.',hi='{0} मुफ़्त में देखें। पूरी फ़िल्म, {2}, {1}। YouTube पर {3} से। साइन-अप नहीं।',id='Tonton {0} gratis. Film lengkap, {2}, {1}. Dari {3} di YouTube. Tanpa daftar.',ko='{0} 무료로 보기. 영화 전편 {2}, {1}. 유튜브 {3} 채널 영상. 가입 없이 바로 보세요.')
dur=lambda n:(f'{n//3600}h ' if n>=3600 else '')+f'{n%3600//60}m'
import subprocess
raw=json.loads((R/'mini.json').read_text()); src=(S/'app.js').read_text(); fn='\n'.join(re.findall(r'^const (?:han|tidy|tidy2) = .*$',src,re.M))
name=json.loads(subprocess.run(['node','-e',fn+"\nlet i='';process.stdin.on('data',d=>i+=d).on('end',()=>console.log(JSON.stringify(JSON.parse(i).map(t=>tidy(t)||t))))"],input=json.dumps([x[1] for x in raw]),capture_output=True,text=True,check=True).stdout)
MINI=[]; seen=set(); cn=Counter()
for x,n in zip(raw,name):
    k=re.sub(r'[\W_]+','',n.lower())
    if k in seen or (cn[x[3]]>=120 and not ((x[8] or 0)>=1000000 or (x[7]=='ja' and (x[8] or 0)>=200000))): continue
    seen.add(k); cn[x[3]]+=1; MINI.append(x[:9]+[['en']+(['ko'] if x[3]=='kr' else ['hi'] if x[7]=='hi' else ['id'] if x[7]=='id' else []),n,(x+[0])[9]])
MV={x[0]:x for x in MINI}
# 주인 화면이 쓰는 이름표: 번호 -> [제목, 종류]
songs=re.search(r'^const SONGS = (.*?);$',src,re.M)[1]; games=re.search(r'^const GAMES = (.*?);',src,re.M)[1]
(O/'mini.json').write_text(J([x[:6]+[x[9]] for x in raw if 'music'])); MUS=json.loads((R/'music.json').read_text()); (O/'music.json').write_text(J(MUS)); mus={'y-'+r[0]:[r[1],'music'] for k in MUS.values() for l in k.values() for r in l}
(O/'t.json').write_text(J({'n':len(raw),'t':{**{d['id']:[d['ko'],d['kind'] if d['kind'] in('video','short','film') else 'drama'] for d in DL['ko']},**{'song~'+str(i):[n,'music'] for n,i in re.findall(r"\['([^']+)', (\d+)\]",songs)},**{'game~'+i:[n,'game'] for i,n in re.findall(r"\['([^']+)', '([^']+)'\]",games)},**mus}}))
MDESC=dict(en='Listen free: {0} by {1}. Plays right away, no sign-up.',hi='मुफ़्त सुनें: {0}, {1}। साइन-अप नहीं।',id='Dengar gratis: {0} oleh {1}. Tanpa daftar.',ko='{1}의 {0}, 무료로 바로 듣기. 가입 없음.')
SONGP={}; SG={}   # 노래마다 자기 주소: 소향, 형님 노래, 나라별 인기곡 앞쪽
for c,k,j,m in(('so','v','so',40),('en','v','en',40),('ko','v','ko',40),('in','v','in',40),('cn','v','cn',30)):
    SG[c]=[]
    for x in MUS[k][j][:m]: SONGP[x[0]]=(x[1],'Sohyang (소향)' if c=='so' else x[2],x[5]); SG[c].append(x[0])
SG['us']=['sc'+i for n,i in re.findall(r"\['([^']+)', (\d+)\]",songs)]
for n,i in re.findall(r"\['([^']+)', (\d+)\]",songs): SONGP['sc'+i]=(n,'Choi Seven','')
# 검색에 여는 말: 소향·형님 노래는 네 말 모두, 나머지는 영어와 그 나라 말만
SL={i:(list(L) if c in('so','us') else ['en','ko'] if c=='ko' else ['en','hi'] if c=='in' else ['en']) for c in('cn','in','ko','en','us','so') for i in SG[c]}; SC={i:c for c in SG for i in reversed(SG[c])}
def sli(i,l): g=SG[SC[i]]; n=g.index(i); return '<ul class="grid">'+''.join(f'<li><a href="{pre(l)}music/{x}/"><b>{E(SONGP[x][0])}</b> {E(SONGP[x][1])}</a></li>' for x in [g[(n+j)%len(g)] for j in range(1,min(13,len(g)))])+'</ul>'
for l in L:
    T=ui[l]; D=DL[l]; A=AL[l]; (O/f'data-{l}.js').write_text('window.HP='+J(dict(preview=False,base=BASE,api=API,vapid=VAPID,news=NEW[1:],lang=l,ui={l:T},data=[{**d,'h':{l:d['h'][l]}} for d in D])))
    li=lambda ds:'<ul class="grid">'+''.join(f'<li><a href="{pre(l)}d/{d["id"]}/"><b>{E(nm(d,l))}</b></a></li>' for d in ds)+'</ul>'
    mli=lambda m:'<ul class="grid">'+''.join(f'<li><a href="{pre(l)}d/m-{x[0]}/"><b>{E(x[10])}</b></a></li>' for x in m)+'</ul>'
    P=[('', 'HitPick | '+dict(en='Free full short dramas, K-dramas and shorts',hi='मुफ़्त पूरे शॉर्ट ड्रामा, K-ड्रामा और शॉर्ट्स',id='Drama pendek lengkap, drama Korea, dan shorts gratis',ko='무료 숏폼드라마 전편, 한국 드라마, 쇼츠')[l], T['desc'], '', None)]
    for d in D:
        n=nm(d,l); fd=FDESC[l].format(n,d['by'],d['len'],d['ch']) if d['kind']=='film' else d['h'][l]; P.append((f'd/{d["id"]}/',f'{n} | HitPick',fd,f'<div class="pad"><h1>{E(n)}</h1><p class="hook">{E(fd)}</p><p class="meta">{E(d["ko"])} · {E(d["cast"])}</p>{li([x for x in D if x is not d and d['cast'] and set(x["cast"].split(", "))&set(d["cast"].split(", "))][:8])}</div>',d['t']))
    P+=[('dramas/',f'{T["drama"]} | HitPick',T['desc'],f'<div class="pad"><h1>{T["drama"]}</h1><ul class="who">'+''.join(f'<li><a href="{pre(l)}dramas/{q}/">{T["cc"][k]} · {T["mini"]}</a></li>' for k,(q,c) in enumerate((('western','us'),('korea','kr'),('china','cn'),('india','in'),('world','etc'))) if any(x[3]==c and l in x[9] for x in MINI))+f'</ul>{li([d for d in D if d["cast"]])}</div>',None),
        *[(p,f'{T[k]} | HitPick',T['desc'],f'<div class="pad"><h1>{T[k]}</h1>{li([d for d in D if d["kind"]==k])}</div>',None) for p,k in(('videos/','video'),('shorts/','short'))],
        ('movies/',f'{T["film"]} | HitPick',T['desc'],f'<div class="pad"><h1>{T["film"]}</h1>{li([d for d in D if d["kind"]=="film"])}</div>',FI[0]['t']),('stars/',f'{T["stars"]} | HitPick',T['desc'],f'<div class="pad"><h1>{T["stars"]}</h1><ul class="who">'+''.join(f'<li><a href="{pre(l)}stars/{slug(a)}/">{E(a)}</a></li>' for a in sorted(A))+'</ul></div>',None)]
    P+=[(f'stars/{slug(a)}/',f'{a} | HitPick',f'{a}: '+', '.join(nm(d,l) for d in ds),f'<div class="pad"><h1>{E(a)}</h1>{li(ds)}</div>',ds[0]['t']) for a,ds in A.items()]
    P+=[(p,'HitPick',T['desc'],'',None) for p in('search/','my/','music/','games/','new/','privacy/')]
    # 숏폼드라마: 나라마다 점수 높은 것부터 자기 주소를 준다(검색용). mini.json은 feed 가지에서 받아 온다
    for c,nm2,k in(('us','western',0),('kr','korea',1),('cn','china',2),('in','india',3),('etc','world',4)):
        m=[x for x in MINI if x[3]==c and l in x[9]]; h1=f'{T["cc"][k]} · {T["mini"]}'
        if m: P.append((f'dramas/{nm2}/',f'{h1} | HitPick',HUB[l].format(T['cc'][k]),f'<div class="pad"><h1>{E(h1)}</h1><p class="hook">{E(HUB[l].format(T["cc"][k]))}</p>'+mli(m)+'</div>',m[0][0]))
        for n,x in enumerate(m): P.append((f'd/m-{x[0]}/',f'{x[10]} | HitPick',ONE[l].format(x[10],dur(x[4]),x[2].strip()),f'<div class="pad"><h1>{E(x[10])}</h1><p class="hook">{E(ONE[l].format(x[10],dur(x[4]),x[2].strip()))}</p><p class="meta">{dur(x[4])} · {E(h1)} · YouTube · {E(x[2].strip())}</p>'+mli([m[(n+j)%len(m)] for j in range(1,min(13,len(m)))])+'</div>',x[0]))
    for i,(t,who,_) in SONGP.items(): P.append((f'music/{i}/',f'{t} - {who} | HitPick',MDESC[l].format(t,who),f'<div class="pad"><h1>{E(t)}</h1><p class="hook">{E(MDESC[l].format(t,who))}</p><p class="meta">{E(who)}{" · AI" if i.startswith("sc") else ""}</p>{sli(i,l)}</div>','' if i.startswith('sc') else i))
    for p,t,desc,view,pic in P:
        u=lambda x:SITE+pre(x)+p; one=MV.get(p[4:-1]) if p.startswith('d/m-') else None; so=SL[p[6:-1]] if re.match(r'music/.',p) else None; LL=so if so else one[9] if one else [x for x in L if any(x in m[9] and m[3]==dict(western='us',korea='kr',china='cn',india='in',world='etc')[p[7:-1]] for m in MINI)] if re.match(r'dramas/.',p) else [x for x in L if not p.startswith('d/') or any(d['id']==p[2:-1] for d in DL[x])] if not p.startswith('stars/') or p=='stars/' else [x for x in L if any(slug(a)==p[6:-1] for a in AL[x])]; private=p.startswith('d/v-') or (so is not None and l not in so) or p in('search/','my/','games/','new/')
        head=f'<link rel="canonical" href="{u(l)}">'+''.join(f'<link rel="alternate" hreflang="{x}" href="{u(x)}">' for x in LL)+(f'<link rel="alternate" hreflang="x-default" href="{u("en")}">' if 'en' in LL else '')
        head+=f'<meta name="description" content="{E(desc)}"><meta property="og:title" content="{E(t)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{u(l)}"><meta property="og:type" content="website"><meta name="twitter:card" content="summary_large_image">'
        if pic=='': head+=f'<meta property="og:image" content="{SITE}{BASE}icon-512.png">'
        if pic: head+=f'<meta property="og:image" content="https://i.ytimg.com/vi/{pic}/maxresdefault.jpg">'
        head+=f'<link rel="alternate" type="application/rss+xml" title="HitPick" href="{BASE}rss-{l}.xml">'
        head+='<meta name="robots" content="'+('max-image-preview:large' if OPEN and not private else 'noindex')+'">'
        if one: head+='<script type="application/ld+json">'+J({'@context':'https://schema.org','@type':'VideoObject','name':one[10],'description':desc,'thumbnailUrl':[f'https://i.ytimg.com/vi/{one[0]}/hqdefault.jpg'],'uploadDate':one[6],'duration':f'PT{one[4]}S','embedUrl':f'https://www.youtube.com/embed/{one[0]}'})+'</script>'
        tail=f'<script>HP.one={J([one[:6]+[one[11]]])}</script>' if one else ''
        home=p==''
        f=O/(('' if l=='en' else l+'/')+p)/'index.html'; f.parent.mkdir(parents=True,exist_ok=True)
        f.write_text(f'<!DOCTYPE html>\n<html lang="{l}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(t)}</title>{head}<meta name="referrer" content="strict-origin-when-cross-origin"><meta name="theme-color" content="#040509"><link rel="manifest" href="{BASE}app.webmanifest"><link rel="apple-touch-icon" href="{BASE}icon-192.png"><link rel="icon" href="{BASE}icon.svg"><link rel="preconnect" href="https://i.ytimg.com"><link rel="stylesheet" href="{BASE}app.css?v={VER}"></head><body>'+fill(shell,home=pre(l),word=BASE+'word.webp',bh='' if home else ' hidden',vh=' hidden' if home else '',view=view)+f'<script src="{BASE}data-{l}.js?v={VER}"></script>{tail}<script type="module" src="{BASE}app.js?v={VER}"></script></body></html>')
        if not private: urls.append(u(l))
# 뿌리기 화면(/send/, 검색 제외): 나라마다 그 나라에서 열리는 것만, 조회수 순으로
SAY=dict(hi=['{0} 🎬 पूरा ड्रामा, मुफ़्त। साइन-अप नहीं।','{0}\nपूरी कहानी एक ही वीडियो में। मुफ़्त देखें 👇','आज क्या देखें? {0}\nमुफ़्त, सीधे चलता है 👇'],id=['{0} 🎬 Nonton lengkap, gratis. Tanpa daftar.','{0}\nCeritanya lengkap dalam satu video. Gratis 👇','Malam ini nonton apa? {0}\nGratis, langsung putar 👇'],en=['{0} 🎬 Watch free. No sign-up.','{0}\nFree to watch, plays right away 👇','What to watch tonight? {0}\nFree 👇'],ko=['{0} 🎬 무료로 바로 보기. 가입 없음.','{0}\n무료, 누르면 바로 나옵니다 👇','오늘 뭐 볼까? {0}\n무료 👇'],ja=['{0} 🎬 無料ですぐ見られます。登録不要。','{0}\n最後まで1本で。無料 👇','今夜なに見る？ {0}\n無料 👇'])
SAY2={**SAY,'hi':['{0} 🎬 मुफ़्त देखें। साइन-अप नहीं।','{0}\nमुफ़्त, टैप करते ही चलता है 👇',SAY['hi'][2]],'id':['{0} 🎬 Nonton gratis. Tanpa daftar.','{0}\nGratis, langsung putar 👇',SAY['id'][2]]}; MSAY=dict(hi=['🎵 {0}\nमुफ़्त सुनें 👇','{0} 🎧 मुफ़्त, साइन-अप नहीं।','आज का गाना: {0} 👇'],id=['🎵 {0}\nDengar gratis 👇','{0} 🎧 Gratis, tanpa daftar.','Lagu hari ini: {0} 👇'],en=['🎵 {0}\nListen free 👇','{0} 🎧 Free, no sign-up.','Song of the day: {0} 👇'],ko=['🎵 {0}\n무료로 듣기 👇','{0} 🎧 무료, 가입 없음.','오늘의 노래: {0} 👇'],ja=['🎵 {0}\n無料で聴けます 👇','{0} 🎧 無料、登録不要。','今日の一曲: {0} 👇']); SH2=[c for c in CL if c['kind']=='short'][:40]; SEND=[]
for key,nat,l,cc,lang in(('인도','hi','hi',['IN'],['hi']),('인도네시아','id','id',['ID'],['id']),('필리핀·영어권','en','en',['PH','US'],['en']),('일본','ja','en',['JP'],['ja']),('한국','ko','ko',['KR'],['ko'])):
    ok=lambda b:not set(cc)&set((b or '').split(',')); g=[]
    ms=sorted((x for x in MINI if x[7][:2] in lang and l in x[9] and (x[8] or 0)>=200000 and ok(x[5])),key=lambda x:-x[8])[:60]
    g.append(('숏폼드라마',[[x[10],x[0],f'{pre(l)}d/m-{x[0]}/',x[8]] for x in ms]))
    g.append(('유명 드라마',[[nm(d,l)+(f" ({d['cast'].split(', ')[0]})" if l!='ko' else ''),d['t'],f'{pre(l)}d/{d["id"]}/',0] for d in DL[l] if d['cast'] and d['cast']!='Web drama' and ok(d.get('b'))]))
    if nat!='ja': g.append(('쇼츠',[[d['title'],d['t'],f'{pre(l)}d/{d["id"]}/',0] for d in SH2]))
    fl=[[(d['ko'] if l=='ko' else d['title'])+f" ({d['by']})",d['t'],f'{pre(l)}d/{d["id"]}/',int(d['w']*1e6)] for d in FI if d['cc'] in dict(hi=['in'],id=['in'],en=['ph','us','in'],ja=['kr'],ko=['kr'])[nat] and ok(d['b'])]; g.insert(1,('영화',fl)); 
    ml=[]
    for i in SG['so'][:15]+SG['us']+sum((SG[x] for x in dict(hi=['in'],id=['en'],en=['en'],ja=['ko'],ko=['ko'])[nat]),[])+SG['so'][15:]:
        t,w,b=SONGP[i]
        if ok(b): ml.append([f'{t} - {w}'+(' (AI)' if i.startswith('sc') else ''),i,f'{pre(l)}music/{i}/',0])
    g.append(('음악',ml,MSAY[nat]))
    SEND.append([key,SAY[nat],g,SAY2[nat]]); print('send',key,[(a,len(b)) for a,b,*_ in g])
(O/'send').mkdir(); (O/'send/index.html').write_text((S/'send.html').read_text().replace('@@DATA@@',J(SEND)).replace('@@SITE@@',SITE))
icon=re.search(r'<button id="h"[^>]*>(<svg.*?</svg>)',shell,re.S).group(1); grad=re.search(r'<defs>.*?</defs>',shell,re.S).group(0)
(O/'icon.svg').write_text(icon.replace('<svg viewBox="0 0 40 40" aria-hidden="true">','<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 40 40">'+grad+'<rect width="40" height="40" fill="#040509"/>'))
(O/'app.webmanifest').write_text(J(dict(name='HitPick',short_name='HitPick',start_url=BASE,display='standalone',background_color='#040509',theme_color='#040509',icons=[dict(src=BASE+'icon.svg',sizes='any',type='image/svg+xml'),*[dict(src=f'{BASE}icon-{n}.png',sizes=f'{n}x{n}',type='image/png') for n in(192,512)]])))
cnt={l:sum(d['id'] in NEW[1:] for d in DL[l]) for l in L}
(O/'new.json').write_text(J(dict(day=NEW[0],langs=[l for l in L if cnt[l]],text={l:ui[l]['push1'] if cnt[l]==1 else ui[l]['push'].replace('{n}',str(cnt[l])) for l in L})))
(O/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{E(u)}</loc></url>' for u in urls)+f'<!--v:{hashlib.md5(chr(10).join(urls).encode()).hexdigest()[:10]}--></urlset>')
if OPEN: (O/'5f0c9a7e31d84b62a9e4c7d108b35f26.txt').write_text('5f0c9a7e31d84b62a9e4c7d108b35f26')   # 검색 사이트에 새 주소를 알릴 때 쓰는 확인 파일(비밀 아님)
import itertools
# 오늘의 대박 영상 목록(picks-말.xml): 조회수 높은 것에서 날마다 다르게 섞어 24개. RSS 모음 사이트에 한 번 올리면 저절로 바뀐다
import random,email.utils,time
PK=dict(en=('HitPick: free short dramas, movies and songs','Free full short dramas, full movies, viral shorts and songs, mixed fresh. No sign-up.'),hi=('HitPick: मुफ़्त शॉर्ट ड्रामा, फ़िल्में और गाने','हिंदी में पूरे शॉर्ट ड्रामा, पूरी फ़िल्में, वायरल शॉर्ट्स और गाने। मुफ़्त, साइन-अप नहीं।'),id=('HitPick: drama pendek, film dan lagu gratis','Drama pendek lengkap, film, shorts viral dan lagu. Gratis, tanpa daftar.'),ko=('HitPick: 무료 숏폼드라마, 영화, 노래','숏폼드라마 전편, 영화, 인기 쇼츠와 노래를 섞어서. 무료, 가입 없음.'))
DARK=re.compile(r'suicid|bunuh diri|आत्महत्या|자살|casino|kasino|कैसीनो|도박|rape|perkosa|बलात्कार|강간|pregnan|hamil|गर्भ|임신|porn|sex|one.?night',re.I)
day=time.strftime('%Y-%m-%d',time.gmtime(time.time()+9*3600))
PJ={}
for l in L:
    ms=sorted((x for x in MINI if l in x[9] and x[7][:2]==l and (x[8] or 0)>=200000 and not DARK.search(x[1]+x[10])),key=lambda x:-x[8])[:90]
    fs=[d for d in DL[l] if d['kind']=='film' and (l!='ko' or d['cc']=='kr') and (l!='hi' or d['cc']=='in')]; ds=[d for d in DL[l] if d['cast'] and d['cast']!='Web drama' and d['kind']!='film']; so=[i for i in SONGP if l in SL[i] and not i.startswith('sc')]
    PJ[l]=dict(t=PK[l][0],d=PK[l][1],rows=[[10,[(x[10],f'd/m-{x[0]}/',ONE[l].format(x[10],dur(x[4]),x[2].strip()),x[0]) for x in ms]],[5,[(nm(d,l),f'd/{d["id"]}/',FDESC[l].format(nm(d,l),d['by'],d['len'],d['ch']),d['t']) for d in fs]],[4,[(nm(d,l),f'd/{d["id"]}/',d['h'][l],d['t']) for d in ds]],[4,[(f'{SONGP[i][0]} - {SONGP[i][1]}',f'music/{i}/',MDESC[l].format(SONGP[i][0],SONGP[i][1]),i) for i in so]],[1,[(f'{SONGP[i][0]} - Choi Seven (AI)',f'music/{i}/',MDESC[l].format(SONGP[i][0],'Choi Seven (AI)'),'') for i in SG['us']]]])
(O/'picks.json').write_text(J(PJ)); import shutil; shutil.copytree(R/'gh/.github',O/'.github'); print(subprocess.run(['python3','.github/picks.py'],cwd=O,capture_output=True,text=True,check=True).stdout)
(O/'robots.txt').write_text(f'User-agent: *\nAllow: /\nSitemap: {SITE}{BASE}sitemap.xml\n')
for l in L:
    (O/f'rss-{l}.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel><title>HitPick</title><link>'+SITE+pre(l)+'</link>'+f'<atom:link rel="self" type="application/rss+xml" href="{SITE}{BASE}rss-{l}.xml"/><atom:link rel="hub" href="https://pubsubhubbub.appspot.com/"/>'+'<description>'+E(ui[l]['desc'])+'</description>'+''.join(f'<item><title>{E(nm(d,l))}</title><link>{SITE}{pre(l)}d/{d["id"]}/</link><guid>{SITE}{pre(l)}d/{d["id"]}/</guid><description>{E(d["h"][l])}</description><enclosure url="https://i.ytimg.com/vi/{d["t"]}/maxresdefault.jpg" type="image/jpeg" length="0"/></item>' for d in DL[l] if not d['id'].startswith('v-'))+''.join(f'<item><title>{E(x[10])}</title><link>{SITE}{pre(l)}d/m-{x[0]}/</link><guid>{SITE}{pre(l)}d/m-{x[0]}/</guid><description>{E(ONE[l].format(x[10],dur(x[4]),x[2].strip()))}</description><enclosure url="https://i.ytimg.com/vi/{x[0]}/hqdefault.jpg" type="image/jpeg" length="0"/></item>' for x in MINI if l in x[9])+'</channel></rss>')
(O/'404.html').write_text(f'<!DOCTYPE html><html lang="en"><meta charset="utf-8"><title>HitPick</title><script>const m=/^\\/(hi\\/|id\\/|ko\\/)?d\\/(m-[\\w-]{{11}})/.exec(location.pathname);location.replace(m?"{BASE}"+(m[1]||"")+"dramas/?d="+m[2]:"{BASE}")</script><a href="{BASE}">HitPick</a></html>')
print({l:len(x) for l,x in DL.items()},'works',len(urls),'urls')
from collections import Counter; print(Counter(z for d in D for z in d['z']),Counter(d['ch'] for d in D))
