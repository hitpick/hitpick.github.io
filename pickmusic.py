# 음악 고르기: pool(유튜브 공식 API로 모은 후보) → music.json. 실행: python3 pickmusic.py [보기]
import json,gzip,re,sys,collections,html
R=[json.loads(l) for l in gzip.open('/tmp/wf/r/pool.jsonl.gz','rt')]
K='id title ch chid views likes com pub secs lang ok block age kid w h tag src subs cc'.split()
P=[dict(zip(K,r)) for r in R]
NO=re.compile(r"가사 번역|스트릿 월드|react|teaser|trailer|behind|making of|making film|\bmaking\b|interview|jukebox|juke box|mash-?up|karaoke|instrumental|practice|choreograph|안무|연습|리액션|해외반응|반응|분석|예고|티저|behind|shorts|#short|tutorial|album sampler|medley|megamix|full album|playlist|nonstop|non-stop|best of|top \d+|compilation|vlog|cover by|dance cover|fancam|직캠|facecam|unboxing|episode|\bep\.? ?\d|sneak peek|preview|highlight|하이라이트|mix\b.*(hour|min)|1 ?hour|花絮|預告|精選|串燒|合集|reply|sing ?along|multi.?angle|relay dance|스페셜★|모아보기|모음|\.zip|for kids|nursery|commentary|announcement|documentary|short film$|live stream|dialogue|full movie|movie scene|\bscene\b|promo\b|photoshoot|commercial|\bcf\b|fanmade|countdown|remind|track ?list|message|thank you|greeting|lyrics? (meaning|explained)|dance video|performance video|performance ver|stage mix|무대 모음|challenge|vertical video|pseudo|clean version|outtake|8d audio|slowed|sped up|suno studio",re.I)
AUD=re.compile(r'audio|lyric|visuali[sz]er|가사|音檔|音频|歌詞|歌词|オーディオ',re.I)
OKCH={'杰威爾音樂 JVR Music Official'}
JUNK=re.compile(r"[\(\[【（「〈《][^\)\]】）」〉》]*(official|video|m/?v|audio|lyric|visuali|hd|4k|remaster|가사|音檔|歌詞|完整版|uhd|explicit|from |version|ver\.|full song|ost|feat|ft\.|with |prod|music|官方|高畫質|高音質|新歌|主題曲|片尾|片頭|插曲|電影|劇)[^\)\]】）」〉》]*[\)\]】）」〉》]",re.I)
TAIL=re.compile(r"\s*(official (music |hd |lyric |lyrics |4k )*(video|audio|mv|m/v)|official|\bm/?v\b|music video|lyrics? video|lyrical( video)?|full (video )?(song|audio)|video song|full audio|audio|with lyrics|lyrics?|visuali[sz]er|\bhd\b|\b4k\b|\buhd\b|remastered( \d+)?|官方\S*|歌詞版|動態歌詞\S*|完整版\S*|full version|latest .*songs?( \d+)?|new .*songs? \d+)\s*",re.I)
def clean(p):
    t=html.unescape(p['title']); ch=re.sub(r' - Topic$|VEVO$| ?\(?Official\)?$|Official Channel$','',p['ch'],flags=re.I).strip(); art=ch
    t=re.sub(r'[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F♪♫♬]','',t); t=re.sub(r'#\S+','',t)
    t0=t; t=JUNK.sub(' ',t); t=re.sub(r'^\s*[\[【](?:m/?v|hit|official|4k|hd)[^\]】]*[\]】]','',t,flags=re.I)
    g=p['g']
    if g=='in':
        a=[x.strip() for x in re.split(r'\s*[|｜]+\s*|\s+[-–—:]\s+',t) if x.strip()]; a=[TAIL.sub(' ',x).strip(' -–|:') for x in a]; a=[x for x in a if len(x)>1]
        s=a[0] if a else t0; rest=[x for x in a[1:] if not re.search(r'song|video|film|movie|latest|\d{4}|audio|hindi|punjabi|t-series|bollywood',x,re.I)]
        return s[:70],(', '.join(rest[:2]) or ch)[:70]
    m=re.split(r'\s+[-–—_]\s+|\s*_\s+| [-–—](?=\S)|(?<=\S)[-–—] ',t,maxsplit=1)
    if len(m)==2 and m[0].strip() and TAIL.sub(' ',m[1]).strip(' -–|'): art,t=m[0].strip(),m[1]
    q=re.search(r"(?<![A-Za-z])['‘“\"「『《〈]([^'’”\"」』》〉]{2,50})['’”\"」』》〉]",t)
    if q and g in('ko','cn') : 
        if art==ch: art=re.sub(r"['‘“\"「『《〈].*",'',t).strip(' -|') or ch
        t=q[1]
    t=TAIL.sub(' ',t); t=re.sub(r'\s*[|｜].*$','',t) if len(re.sub(r'\s*[|｜].*$','',t).strip())>1 else t
    t=re.sub(r'(\s*/\s*(가사|Kpop|\s)*)+$|華納( HQ)?$|[】\])]$|\s*[:：]?\s*電視劇.*$|\s*片尾曲.*$','',t) or t
    t=re.sub(r'\s{2,}',' ',t).strip(' -–—|_"“”\'.,:@~'); art=re.sub(r'\s{2,}',' ',TAIL.sub(' ',JUNK.sub('',art))).strip(' -–|_"\'')
    if not art or len(art)>60: art=ch
    return (t or t0)[:90],art[:60]
norm=lambda s:re.sub(r'[\W_]+','',re.sub(r'[\(\[（【].*?[\)\]）】]|\b(feat|ft)\.?.*','',s.lower()))
def who(p,g,art): return p['chid'] if g=='in' else norm(re.split(r',|&| x | ft| feat|;|（|\(',art)[0]) or p['chid']
def pick(g,kind,total,cap,vmin,smax=480,extra=()):
    out=[]; n=collections.Counter(); seen=set()
    for p in sorted(P,key=lambda p:-p['views']):
        T=p['tag'].split()
        if not(g in T or g+'a' in T or (g=='ko' and kind=='a' and 'sohyang' in T and p['ch'].startswith('Sohyang - '))) or p['id'] in BAN or p['title'].lower().count('http'): continue
        topic=p['ch'].endswith(' - Topic')
        if not(topic or (p['subs'] or 0)>=100000 or p['ch'] in OKCH): continue
        if not topic and g not in T and g+'a' not in T and not(re.search('VEVO|Music|뮤직|Records|唱片|音樂|Entertainment|Sony|Warner|Universal|원더케이|BLENDING|KBS|MBC|Official|官方|Movies|Films|Melodies|T-Series|Bugs',p['ch']) or norm(p['ch'])[:6] in norm(p['title'])): continue
        if re.search('Jaeguchi|Angelic Music|親親2o|WCY|4K Music|POP MusicCh|SDP Music|讚美之泉|LYRICAL BAM|Superhit|Lemoring|Mellow|BangersOnly|CalmVibe|Lyrics|7clouds|Vibes|Planet|Audio Library|NoCopyright|ncs',p['ch'],re.I): continue
        if not 100<=p['secs']<=smax or NO.search(p['title']) or p['views']<vmin: continue
        if g=='in' and not HIN(p) or g=='cn' and not CN(p) or g=='ko' and not KO(p) or g=='en' and not EN(p): continue
        a=topic or bool(AUD.search(p['title']))
        if (kind=='a')!=a: continue
        p['g']=g; t,art=clean(p); k=norm(t)
        if not k or k in seen and len(k)>3 or n[who(p,g,art)]>=(14 if 'ohyang' in p['ch'] else cap): continue
        if any(k==x or (len(k)>7 and (k in x or x in k)) for x in seen): continue
        seen.add(k); n[who(p,g,art)]+=1
        out.append([p['id'],t,art,0,int(kind=='v'),p['block'],p['views'],p['ch']])
        if len(out)>=total: break
    return out
CJK=re.compile('[\u4e00-\u9fff]'); HAN=re.compile('[가-힣]')
def HIN(p): return not re.search(r'tamil|telugu|malayalam|kannada|bhojpuri|marathi|bengali|haryanvi|gujarati|odia|nepali|pakistani|coke studio|[\u0b80-\u0bff\u0c00-\u0c7f\u0c80-\u0cff\u0d00-\u0d7f\u0980-\u09ff]',p['title'],re.I) and p['lang'][:2] not in('ta','te','ml','kn','bn','mr') and not CJK.search(p['title'])
def CN(p): return not re.search('tuki|中島美嘉|西野加奈|乃木坂|Angela Aki|The Weeknd|魔力紅|小賈斯汀|婚禮|日本|Traditional Chinese|廣告曲|SPYAIR|LiSA|Aimer|米津|YOASOBI',p['title']+p['ch']) and (CJK.search(p['title']) or p['lang'][:2] in('zh','yu') or p['chid'] in CNCH) and not HAN.search(p['title']) and not re.search('[\u3040-\u30ff]',p['title'])
CNCH={p['chid'] for p in P if 'cn' in p['tag'].split() and p['ch'] not in('universalmusichk',)}
def KO(p): return not re.search('FILM|막내온탑|TAYO|cover|커버',p['title'],re.I) and not re.search('[\u3040-\u30ff]',p['title']) and ('ko' in p['tag'].split() or HAN.search(p['title']+p['ch']) or p['cc']=='KR')
def EN(p): return not re.search('[가-힣\u0900-\u097f\u0e00-\u0e7f\u3040-\u30ff\u4e00-\u9fff]',p['title']) and (p['tag'].split()[0]=='en' or p['cc'] in('US','GB','CA','AU','IE','SE','')) and not re.search(r'español|spanish|en vivo|letra',p['title'],re.I)
BAN=set(open('/home/claude/spec/site/music_no.txt').read().split())
SOCH=re.compile(r'KBS|MBC|Beginagain|나라는 가수|1theK|Danal|Sohyang|SUPER SOUND|CGN|로스트아크|엠뚜루|JTBC|SBS|tvN|MBN|YTN|CBS|GOODTV|STONE|VLENDING|모스트콘텐츠|지니|예능맛집',re.I)
def sohyang():
    out=[]; seen=set()
    for p in sorted(P,key=lambda p:-p['views']):
        if 'sohyang' not in p['tag'].split() or not SOCH.search(p['ch']) or re.search('fan ?channel|reaction|뮤직브루',p['ch'],re.I) or p['id'] in BAN: continue
        if not (re.search('소향|so ?hyang|흥부자댁',p['title'],re.I) or re.match('so ?hyang|소향',p['ch'],re.I)) or not 90<=p['secs']<=4000 or re.search('반응|리액션|reaction|teaser|티저|예고|분석|interview|인터뷰|shorts|MR ?제거',p['title'],re.I): continue
        out.append(p)
    return out
AI={'en':['omy0Q1dlIUc','g_K0tOwUJ1k','JhFebrpwFck','sE4oFCRLaqY','opuDZYJuAz0','KLbqruSGFkg','tss6svqElAk','nIOXAIvVQfs','-szglx7sMEc','uXE3Qk4GImM','30GXn6HdaXQ'],'ko':['GxChUrrY4bc']}   # 기사로 AI 가수임을 확인한 곡만
def build():
    by={p['id']:p for p in P}
    M={'v':{'en':pick('en','v',260,6,1e8),'ko':pick('ko','v',170,8,1e7),'in':pick('in','v',120,16,3e7),'cn':pick('cn','v',130,12,1e6)},
       'a':{'en':pick('en','a',110,4,1e7),'ko':pick('ko','a',110,6,1e5),'in':pick('in','a',110,25,5e6),'cn':pick('cn','a',110,12,5e4)}}
    for g,l in AI.items():
        rows=[]; seen=set()
        for i in l:
            p=by.get(i)
            if not p: continue
            p['g']=g; t,a=clean(p); a={'꿈꾸던':'머무르'}.get(a,a); k=norm(t)
            if k in seen: continue
            seen.add(k); rows.append([i,t,a,1,0,p['block'],p['views'],p['ch']])
        n=0 if g=='ko' else 10; L=M['a'][g]=[x for x in M['a'][g] if x[0] not in l]; L[n:n]=rows
    so=[x.split('|') for x in open('/home/claude/spec/site/sohyang.txt').read().splitlines() if x]
    M['v']={'so':[[i,t,w,0,1,by[i]['block'] if i in by else '',by[i]['views'] if i in by else 0,'' ] for i,t,w in so],**M['v']}
    # 형님 순서(2026-12-21): 1 지금·최고 스타 히트곡 → 2 강남스타일급 초대박 → 3 옛 명곡 → 4 나머지 300만 이상. 있던 곡은 그대로 두고 순서만 다시
    old=json.load(open('/tmp/adm/music_pretier.json'))['v']
    STAR={'en':'taylorswift edsheeran justinbieber arianagrande billieeilish theweeknd dualipa brunomars rihanna beyonce eminem drake adele ladygaga katyperry shakira maroon5 coldplay imaginedragons harrystyles oliviarodrigo sabrinacarpenter postmalone charlieputh shawnmendes sia selenagomez dojacat mileycyrus alanwalker marshmello luisfonsi daddyyankee badbunny onerepublic samsmith lewiscapaldi bensonboone theChainsmokers'.lower().split(),
      'ko':'bts bangtantv blackpink 방탄 블랙핑크 iu 아이유 이지금 newjeans 뉴진스 twice 트와이스 straykids 스트레이키즈 seventeen 세븐틴 exo 엑소 aespa 에스파 ive 아이브 lesserafim 르세라핌 rose 로제 jennie 제니 lisa 리사 jisoo 지수 bigbang 빅뱅 redvelvet 레드벨벳 girlsgeneration 소녀시대 itzy 있지 idle 아이들 illit 아일릿 babymonster 베이비몬스터 txt enhypen ateez jungkook 정국 jimin 지민 v 뷔 psy 싸이 akmu 악뮤'.lower().split(),
      'in':'arijitsingh nehakakkar badshah honeysingh gururandhawa jubinnautiyal atifaslam shreyaghoshal diljit anuvjain'.split(),
      'cn':'jaychou 周杰倫 周杰伦 jjlin 林俊傑 林俊杰 gem 鄧紫棋 邓紫棋 mayday 五月天 jolin 蔡依林 eason 陳奕迅 陈奕迅'.split()}
    OLDS={'en':'michaeljackson whitneyhouston queen celinedion mariahcarey abba eltonjohn madonna thebeatles beatles bonjovi gunsnroses nirvana philcollins georgemichael wham aha toto lionelrichie steviewonder tinaturner cyndilauper bryanadams roxette backstreetboys westlife britneyspears avrillavigne linkinpark enriqueiglesias johnlennon davidbowie bobmarley eagles journey acdc metallica aerosmith u2 rickastley thecranberries billyjoel johndenver evanescence greenday oasis'.split(),
      'ko':'2ne1 소녀시대 원더걸스 wondergirls 동방신기 superjunior 슈퍼주니어 shinee 샤이니 kara 카라 bigbang'.split(),
      'in':'kishorekumar latamangeshkar sonunigam kumarsanu udit alkayagnik'.split(),'cn':'鄧麗君 邓丽君 teresateng 張學友 张学友 王菲'.split()}
    MEGA={'en':3e8,'ko':1e8,'in':3e8,'cn':3e7}
    by_all={p['id']:p for p in P}
    def tier(g,x):
        h=norm(x[2])+' '+norm(x[7] or '')+' '+norm(x[1])
        if any(k and (k in norm(x[2]) or k in norm(x[7] or '')) for k in STAR[g]) and x[6]>=(5e7 if g in('en','in') else 1e7 if g=='ko' else 3e6): return 0
        if x[6]>=MEGA[g]: return 1
        if any(k in h for k in OLDS[g]): return 2
        return 3
    for g in ('en','ko','in','cn'):
        cand=pick(g,'v',900,25 if g=='ko' else 15,3e6); have={x[0] for x in cand}
        for x in M['v'][g]+[[*r[:6],(by_all.get(r[0]) or {}).get('views',0),(by_all.get(r[0]) or {}).get('ch','')] for r in old.get(g,[])]:
            if x[0] not in have: cand.append(x); have.add(x[0])
        M['v'][g]=sorted(cand,key=lambda x:(tier(g,x),-x[6]))
        print('tier',g,collections.Counter(tier(g,x) for x in cand))
    from pickup import verticals
    for g,l in verticals(P,BAN,0).items():            # 세로로 찍은 것이 먼저
        h={x[0] for x in M['v'][g]}
        if g=='so': h={x[0] for x in l}; M['v'][g]=[[*x[:6],x[7],x[1]] for x in l]+[x for x in M['v'][g] if x[0] not in h]
        else: M['v'][g]+= [[*x[:6],x[7],x[1]] for x in l if x[0] not in h]
    k=next(i for i,x in enumerate(M['v']['so']) if x[0]=='CFtRUSPxcas'); M['v']['so'].insert(0,M['v']['so'].pop(k))   # 형님이 고른 I Have Nothing이 맨 앞
    up={p['id'] for p in P if p['w'] and p['w']<p['h']}
    for d in M.values():
        for l in d.values():
            for x in l: x.append(int(x[0] in up and x[4]))
    return M
if __name__=='__main__':
    M=build(); json.dump(M,open('/tmp/adm/M.json','w'),ensure_ascii=False)
    ids=collections.Counter(x[0] for k in M.values() for l in k.values() for x in l); print('겹침',[i for i,n in ids.items() if n>1][:5])
    json.dump({k:{g:[[*x[:6],x[-1]] for x in l] for g,l in d.items()} for k,d in M.items()},open('/home/claude/spec/site/music.json','w'),ensure_ascii=False,separators=(',',':'))
    for k in M:
        for g in M[k]: print('##',k,g,len(M[k][g]),'최저',min([x[6] for x in M[k][g] if not x[3]] or [0]))
    if len(sys.argv)>2:
        for x in M[sys.argv[1]][sys.argv[2]]: print(x[0],x[1],'/',x[2],'/',x[6]//10000,'' if x[7] in x[2] else '<'+x[7])
