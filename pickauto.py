# 쇼츠·동영상 자동 고르기 (2027-01-02 형님 기준). 매주 GitHub이 저절로 돌린다.
# 대부분(약 90%): 요즘 계속 뜨는 사람 = 구독자가 늘고 한 달 안에 잘 된 영상이 여러 개인 채널
# 가끔(약 9%): MrBeast 같은 누구나 아는 대표 유튜버의 최근 것
# 아주 가끔(약 1%): 예전에 크게 핫했던 영상
# 모두 조회수 20만 이상. 게임 해설·음악·예고편·뉴스·정치·종교는 뺀다.
# 입력: hotdata.json (https://hitpick-api.hitpick.workers.dev/hotdata.json)
# 출력: clips.txt, tags.txt, music.json(뜨는 가수의 새 음악 영상을 나라별 목록 앞쪽에 끼움)
import json,re,collections,datetime,sys,pathlib
R=pathlib.Path(__file__).parent
H=json.load(open(sys.argv[1] if len(sys.argv)>1 else R/'hotdata.json'))
TODAY=datetime.date.fromisoformat(H['day'])
age=lambda p:(TODAY-datetime.date.fromisoformat(p['pub'])).days
MIN=200000
MU=re.compile(r"(?i)official (music )?video|video oficial|audio oficial|official mv|\bm/?v\b|lyric|lyrical|\(audio\)|full video|music video|\bft\.|feat\.|\bremix|en vivo|\bsong\b|\bdj\b|karaoke|\bost\b|visualizer|\(letra\)|clipe|performance|\bmv\b|álbum|album|歌ってみた|acoustic|tr[aá]iler|teaser|\bpv\b|\bcover\b|カバー|كليب|توزيع|شيلة|title track|mashup|^[^|]{2,40}\s[—–]\s|\| ?m2\b|countdown|^[^|]{2,40}\s-\s[^|]{2,60}$|^[^|]{2,40}\s-\s[^|]{2,40}\|")
MUCH=re.compile(r"(?i)vevo|- topic|t-series|records|music|hybe|lyrics|sony|saregama|zee |desi melodies|entertainment|jyp|smtown|sm town|labels|pictures|trailers?|cinemas?|movies|films|sports|esports|radio|beats|songs|bhakti|worship|warner|crunchyroll|marvel|disney|netflix|prime video|\bign\b|playstation|xbox|nintendo|公式|news|\btv\b|bbc|cnn|sbs|kbs|mbc|jtbc|tvn|ytkiss|official$|movie|film|cinema|review|recap|rockstars|bnftv|\bdmf\b|\bm2\b|mnet|1thek|stone music|genie|melon")
GAME=re.compile(r"(?i)minecraft|roblox|blox\b|\bgta\b|fortnite|free ?fire|pubg|bgmi|valorant|genshin|honkai|mobile legends|\bmlbb\b|clash (of|royale)|brawl stars|among us|\bfnaf\b|five nights|call of duty|\bcod\b|warzone|apex|overwatch|league of legends|\blol\b|dota|cs ?2|counter.?strike|\bgaming\b|gamer|gameplay|let'?s play|\bplays\b|\bgame\b|steal an? egg|grow a garden|99 nights|obby|speedrun|\bmods?\b|skibidi|poppy playtime|huggy|rainbow friends|pou\b|hollow knight|silksong|zelda|pokemon|pokémon|mario|sonic|elden|\brpg\b|bedwars|hypixel|\bsmp\b|게임|겜|마크|마인크래프트|배그|롤 |ゲーム|マイクラ|실況|実況|游戏|遊戲|game ?play|jogo|juego|chess|gotham|theft auto|simulator|gilla|\bvr\b|이스터에그|공략|스피드런|리니지|로스트아크|lost ark|길드|서버|fc ?mobile|fifa mobile|ea ?fc|efootball|메이플|던파|배틀그라운드|오버워치|발로란트|롤토체스|스타크래프트|starcraft|\bclash\b|brawl")
NO=re.compile(r"(?i)\bmovie|film (clip|scene)|#edit\b|\bedit\b|compilation|react|\bsnl\b|news|modi\b|trump|obama|putin|politic|election|minister|president|bollywood|tv show|serial|episode \d|\bep\.? ?\d|anime|naruto|marvel|avengers|disney|pixar|football|soccer|messi|ronaldo|neymar|cricket|kohli|\bipl\b|\bnba\b|wwe|ufc|fifa|world cup|podcast|interview|trailer|teaser|whatsapp status|lyrics|official video|remix|sexy|bikini|bhabhi|\bgun\b|weapon|\bkill|murder|blood|accident|crash|suicide|\bwar\b|religio|allah|islam|jesus|bible|hindu|krishna|mandir|quran|prayer|stotram|bhajan|mantra|aarti|chalisa|gambl|casino|\bbet\b|crypto|giveaway|police|prison|jail|drunk|alcohol|vape|smok|pregnan|surgery|disease|horror|ghost|haunt|live ?stream|\blive\b|영화|드라마|예능|방송|뉴스|어벤져스|리뷰|예고편|review|recap|box office|season \d|탄핵|대통령|\bai\b.*(video|generated)|sora")
# 보는 사람이 알아들을 수 있는 말: 영어·힌디어·인도네시아어·필리핀어·한국어(말이 없는 짧은 영상은 제목 글자로 본다)
TARGET={'','US','GB','CA','AU','NZ','IE','IN','ID','PH','KR','SG','MY'}
LANG=re.compile(r'^(en|hi|id|fil|tl|ko|zxx)\b',re.I)
def readable(p): 
    t=re.sub(r'#\S+|@\S+','',p['title'])
    if re.search(r'[\u0600-\u06ff\u0e00-\u0e7f\u0400-\u04ff\u0590-\u05ff\u3040-\u30ff\u4e00-\u9fff\u0980-\u0dff]',t): return False
    l=(p['lang'] or '')
    return bool(LANG.match(l)) or (not l and (p.get('cc') or '') in TARGET and bool(re.search(r'[A-Za-z가-힣]{3}',t)))
def title(p):
    t=re.sub(r'#\S+|@\S+|[\U0001F000-\U0001FAFF\u2190-\u21FF\u2600-\u27BF\u2B00-\u2BFF\uFE0F\u200d\u20e3]',' ',p['title']); t=re.sub(r'\((shorts?|viral)[^)]*\)|\bshorts?\b\s*(video)?|\b(yt|youtube|viral|trending|fyp|foryou)\b',' ',t,flags=re.I)
    t=re.split(r'\s*[|｜]{1,2}\s*',t.strip(' |'))[0]; t=re.sub(r'\s{2,}',' ',t).strip(' -–—|:,._~*•\u200e\u200b'); t=re.sub(r'([!?.])\1+',r'\1',t)
    return t[:70].strip()
KEY=[('cat dog',r'\bcat|kitt|\bdog|pupp|doggy|husky|貓|고양이|강아지|parrot|animal|fox|rabbit|bird|zoo|snake|\bpet'),('magic',r'magic|illusion|trick|mentalis'),('food',r'food|recipe|cook|pizza|cookie|candy|eat|chicken|egg|curry|cake|mukbang|먹방'),('dance',r'danc|choreo'),('baby',r'baby|toddler|\bkid'),('art',r'\bart\b|paint|draw|colou?r|asmr|satisf|craft|clay'),('diy',r'invent|diy|hack|build|built|made|experiment|science|robot|water|solar|restor'),('challenge',r'challenge|guess|\bwin\b|\bvs\b|flip|competition|\$\d'),('prank',r'prank|fool')]
def tags(p,VOC):
    g=[]; s=p['title']+' '+p['ch']
    for k,r in KEY:
        if re.search(r,s,re.I): g+=[w for w in k.split() if w in VOC] or [k.split()[0]]
    return ' '.join(dict.fromkeys(g)) or 'comedy'
try: BAN=set((R/'clips_no.txt').read_text().split())
except Exception: BAN=set()
try: BANCH=set(x.strip() for x in (R/'clips_no_ch.txt').read_text().splitlines() if x.strip())   # 형님이나 Claude가 뺀 채널 이름
except Exception: BANCH=set()

# 채널마다: 지금 구독자, 늘어난 비율, 한 달 안에 잘 된 영상 수, 음악·게임 채널인지
ALL=H['watch']+H['big']+H['old']; BY=collections.defaultdict(list)
for p in ALL: BY[p['chid']].append(p)
def kind(chid,name):
    l=BY.get(chid,[]); n=len(l) or 1
    if MUCH.search(name or '') or sum(bool(MU.search(p['title'])) for p in l)>=.2*n: return 'music'
    if GAME.search(name or '') or sum(bool(GAME.search(p['title'])) for p in l)>=.2*n: return 'game'
    return ''
CH={}
for c in H['chans']:
    l=BY.get(c['chid'],[])
    ref=c['m30'] or c['first'] or 0; now=c['now'] or 0; grow=(now-ref)/ref if ref else 0
    rec=[p for p in l if age(p)<=30]
    name=l[0]['ch'] if l else ''
    CH[c['chid']]=dict(state=c['state'],score=c['score'] or 0,now=now,grow=grow,hits=sum(p['views']>=5e5 for p in rec),good=sum(p['views']>=MIN for p in rec),kind=kind(c['chid'],name),name=name)
# 요즘 계속 뜨는 사람: 추적 장치가 올린 사람(on), 또는 구독자가 늘면서 한 달 안에 잘 된 영상이 여러 개(한 번 우연히 뜬 것은 안 됨)
BIG=15e6
RISE={k for k,c in CH.items() if c['kind']=='' and c['now']<BIG and (c['state']=='on' or (c['grow']>=.02 and c['hits']>=1 and c['good']>=2) or (c['grow']>=.01 and c['hits']>=2))}
ok=lambda p: p['id'] not in BAN and p['ch'].strip() not in BANCH and not p['kid'] and p['views']>=MIN and not re.search('IN|ID|PH',p['block'] or '') and readable(p) and not NO.search(p['title']) and not MU.search(p['title']) and not GAME.search(p['title']) and not GAME.search(p['ch']) and not MUCH.search(p['ch']) and len(title(p))>3
up=lambda p:(p['w'] or 9)<(p['h'] or 0)
short=lambda p: up(p) and (p['secs'] or 0)<=181
video=lambda p: not up(p) and 100<=(p['secs'] or 0)<=1260   # 20분은 넘지 않게

def pick(l,cap):
    n=collections.Counter(); out=[]; seen=set()
    for p in l:
        t=title(p).lower()
        if n[p['chid']]>=cap or t in seen or p['id'] in seen: continue
        n[p['chid']]+=1; seen|={t,p['id']}; out.append(p)
    return out
sc=lambda p:(CH.get(p['chid'],{}).get('score',0)+CH.get(p['chid'],{}).get('grow',0)*300, p['views'])
core=[p for p in H['watch'] if p['chid'] in RISE and age(p)<=45 and ok(p)]
core.sort(key=lambda p:(-(p['views']/(age(p)+3)), -sc(p)[0]))   # 최근에 빨리 크는 것부터
# 그다음: 두 달 안에 잘 된 영상이 있고, 넉 달 안에 20만 넘은 영상이 여러 개인 채널(계속 잘 되는 사람)
cool=lambda c:c and (c['state']=='off' or (c['grow']<=0.002 and c['hits']==0 and c['good']==0))
_good=[p for p in H['watch'] if ok(p) and kind(p['chid'],p['ch'])=='' and not cool(CH.get(p['chid'])) and (CH.get(p['chid'],{}).get('now') or p['subs'] or 0)<BIG]
_n=collections.Counter(p['chid'] for p in _good); _c={p['id'] for p in core}
steady=sorted([p for p in _good if _n[p['chid']]>=2 and age(p)<=90 and p['id'] not in _c],key=lambda p:-(p['views']/(age(p)+3)))
core=core+steady
big=[p for p in H['big'] if CH.get(p['chid'],{}).get('kind','')=='' and kind(p['chid'],p['ch'])=='' and age(p)<=120 and p['views']>=1e6 and ok(p)]
big.sort(key=lambda p:-p['views']/(age(p)+7))
old=[p for p in H['old'] if kind(p['chid'],p['ch'])=='' and ok(p)]
old.sort(key=lambda p:-p['views'])

def mix(core,big,old,most):
    c,b,o=pick(core,6),pick(big,2),pick(old,1); out=[]; seen=set(); i=j=k=0
    while len(out)<most and (i<len(c) or j<len(b) or k<len(o)):
        n=len(out)+1
        if n%100==50 and k<len(o): x=o[k]; k+=1          # 100개 중 1개쯤: 예전 대박
        elif n%11==6 and j<len(b): x=b[j]; j+=1            # 11개 중 1개쯤(약 9%): 대표 유튜버
        elif i<len(c): x=c[i]; i+=1
        elif j<len(b) and len([y for y in out if y in b])<max(3,len(out)//10): x=b[j]; j+=1
        else: break
        if x['id'] not in seen: seen.add(x['id']); out.append(x)
    return out
# 지금 목록에 있던 것 중 아직 기준에 맞는 것(20만 이상, 4달 안, 식지 않은 채널)은 뒤에 이어 둔다. 4달이 지나면 저절로 빠진다
V_ALL={p['id']:p for p in H['watch']}
try: prev=[x.split('|')[0] for x in (R/'clips.txt').read_text().splitlines() if x.strip()]
except Exception: prev=[]
keep=[V_ALL[i] for i in prev if i in V_ALL and ok(V_ALL[i]) and kind(V_ALL[i]['chid'],V_ALL[i]['ch'])=='' and not cool(CH.get(V_ALL[i]['chid']))]
def fill(l,extra,most):
    have={p['id'] for p in l}; n=collections.Counter(p['chid'] for p in l)
    for p in extra:
        if len(l)>=most: break
        if p['id'] in have or n[p['chid']]>=6: continue
        have.add(p['id']); n[p['chid']]+=1; l.append(p)
    return l
S=fill(mix([p for p in core if short(p)],[p for p in big if short(p)],[p for p in old if short(p)],600),[p for p in keep if short(p)],600)
V=fill(mix([p for p in core if video(p)],[p for p in big if video(p)],[p for p in old if video(p)],400),[p for p in keep if video(p)],400)
print('뜨는 채널',len(RISE),'쇼츠',len(S),'동영상',len(V))
if len(S)<30 or len(V)<30: sys.exit(f'너무 적음(쇼츠 {len(S)}, 동영상 {len(V)}): 이번 주는 바꾸지 않음')
VOC=set()
for x in (R/'tags_base.txt').read_text().splitlines()+(R/'tags.txt').read_text().splitlines():
    if '|' in x and x[0]!='#': VOC|=set(x.strip().split('|')[1].split())
def spread(l,gap=8):
    out=[]; rest=list(l)
    while rest:
        for k,p in enumerate(rest):
            if p['chid'] not in {q['chid'] for q in out[-gap:]}: out.append(rest.pop(k)); break
        else: out.append(rest.pop(0))
    return out
S,V=spread(S),spread(V)
out=[];tg={}
for l,k in ((S,'s'),(V,'v')):
    for p in l: out.append([p['id'],k,title(p).replace('|',' '),p['ch'].replace('|',' ').strip(),str(p['secs'])]); tg[p['id']]=tags(p,VOC)
(R/'clips.txt').write_text('\n'.join('|'.join(x) for x in out)+'\n')
(R/'tags.txt').write_text((R/'tags_base.txt').read_text().rstrip()+'\n'+'\n'.join(k+'|'+v for k,v in tg.items())+'\n')
(R/'picked.json').write_text(json.dumps({'day':H['day'],'rise':sorted(RISE),'n':{'s':len(S),'v':len(V)},'core':sum(p in core for p in S+V),'big':sum(p in big for p in S+V),'old':sum(p in old for p in S+V),'keep':sum(p in keep for p in S+V)}))

# 음악 영상: 뜨는 가수(음악 채널 중 추적 장치가 올린 사람)의 한 달 안 새 영상을 나라별 목록 앞쪽에 끼운다
MJ=R/'music.json'; M=json.loads(MJ.read_text()); AUTO=R/'music_auto.txt'
old_auto=set(AUTO.read_text().split()) if AUTO.exists() else set()
for g in M['v']: M['v'][g]=[x for x in M['v'][g] if x[0] not in old_auto]   # 지난주에 끼운 것은 빼고 새로 고른다
have={x[0] for g in M.values() for l in g.values() for x in l}
CC={'KR':'ko','IN':'in','CN':'cn','TW':'cn','HK':'cn','US':'en','GB':'en','CA':'en','AU':'en','IE':'en','NZ':'en','PH':'en'}
hot=collections.defaultdict(list)
for p in H['watch']:
    c=CH.get(p['chid'],{})
    if c.get('kind')!='music' or not (c.get('state')=='on' or (c.get('grow',0)>=.04 and c.get('hits',0)>=2)): continue
    g=CC.get(p['cc'] or '') or ('en' if (p['lang'] or '').startswith('en') else '')
    if not re.search(r'(?i)official (music )?video|\bm/?v\b|official audio|music video',p['title']) or re.search(r'(?i)trailer|teaser|special film|christmas|carol|lofi|lo-fi|\bmix\b|playlist|hour|animation|reaction|behind|making|dance practice|shorts?\b|vocaloid|miku|테토|미쿠|우나',p['title']) or (p['subs'] or 0)<5e5: continue
    if not g or p['id'] in have or p['kid'] or age(p)>45 or p['views']<1e6 or not 120<=(p['secs'] or 0)<=420 or up(p) or re.search('IN|ID|PH',p['block'] or ''): continue
    hot[g].append(p)
added=0; new_auto=[]
for g,l in hot.items():
    l=pick(sorted(l,key=lambda p:-p['views']),2)[:8]
    for n,p in enumerate(l):
        t=re.sub(r'\s*[\(\[【].*?(official|video|mv|m/v|lyric|audio).*?[\)\]】]','',p['title'],flags=re.I).strip()
        M['v'][g].insert(2+n*3,[p['id'],t[:60],p['ch'][:40],0,1,p['block'] or '',0]); added+=1; new_auto.append(p['id'])
MJ.write_text(json.dumps(M,ensure_ascii=False,separators=(',',':')))
AUTO.write_text('\n'.join(new_auto)+'\n')
print('음악 새로 넣음',added)
