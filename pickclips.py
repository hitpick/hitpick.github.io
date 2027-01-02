# 쇼츠·동영상 고르기: 20만 이상(구독 5만 미만) 또는 큰 채널에서 한 달 안에 크게 터진 것
import json,gzip,re,sys,collections,datetime
exec(open('/tmp/adm/look.py').read())
D=datetime.date(2026,12,20)
for p in P: p['a']=(D-datetime.date.fromisoformat(p['pub'])).days; p['up']=(p['w'] or 9)<(p['h'] or 0)
NO=re.compile(r"\bmovie|film (clip|scene)|\bedit\b|#edit|ranking|\brank\b|compilation|react|\bsnl\b|news|modi\b|trump|obama|putin|politic|election|minister|president|celeb|actor|hollywood|bollywood|tv show|serial|taarak|episode \d|\bep\.? ?\d|anime|naruto|marvel|avengers|batman|spider-?man|disney|pixar|pokemon|pikachu|sonic\b|minecraft|roblox|gta ?\d?|free ?fire|bgmi|pubg|fortnite|maizen|huggy|skibidi|labubu|elsa|joker|superman|hulk|spongebob|simpson|mr\.? ?bean|charlie chaplin|tom and jerry|doraemon|shinchan|motu|football|soccer|messi|ronaldo|cristiano|neymar|yamal|mbapp|cricket|kohli|dhoni|ipl|nba|wwe|ufc|lebron|goal\b|fifa|world cup|stand ?-?up comedy|got talent|audition|recap|explained|podcast|interview|drama|series|web ?series|trailer|teaser|status|whatsapp|song|lyrics|official video|remix|kiss|hot\b|sexy|bikini|girlfriend|boyfriend|gf\b|bf\b|bhabhi|fart|poop|gun\b|weapon|kill|dead|death|murder|blood|accident|crash|suicide|war\b|army|soldier|religio|allah|islam|muslim|jesus|bible|hindu|shiv|krishna|ram\b|mandir|quran|prayer|gambl|casino|bet\b|crypto|giveaway|subscribe|whos? is|quiz|riddle|top \d|best of|moments|caught on camera|cctv|police|prison|jail|drunk|beer|alcohol|vape|smok|pregnan|doctor|surgery|disease|viral clip|short film hindi dubbed|#movie|#film|cinema|netflix|영화|드라마|예능|방송|재혼황후|モノ|映画|アニメ|탄핵|대통령|shorts? ai|#ai\b|\bai\b.*(video|generated)|sora|veo",re.I)
NOCH=re.compile(r'movie|film|cinema|recap|edit|news|tv$|\btv\b|sports|football|rank|clip|celeb|meme|quote|fact|studio canal|entertainment|prime video|netflix|sab$|snl|fox|cnn|bbc|official fan|anime|toon',re.I)
def base(p):
    if not set(p['tag'].split())&{'clips','clipv','clipc','found'} or p['a']>31 or p['id'] in BAN or p['kid']: return 0
    s=p['subs'] or 0
    if p['tag']=='found' or 0<=s<50000: return p['views']>=200000
    return p['views']>=1000000 and (p['a']<=8 or p['views']>=3000000) and (not p['likes'] or p['likes']>=p['views']*.015)
try: BAN=set(open('/home/claude/spec/site/clips_no.txt').read().split())
except: BAN=set()
G=[p for p in P if base(p)]
def flt(l,cap):
    n=collections.Counter(); out=[]
    for p in sorted(l,key=lambda p:-p['views']):
        if p['block'] or NO.search(p['title']) or NOCH.search(p['ch']) and p['tag']!='clipc' or n[p['chid']]>=cap: continue
        n[p['chid']]+=1; out.append(p)
    return out
S=flt([p for p in G if p['up'] and p['secs']<=181],3); V=flt([p for p in G if not p['up'] and 100<=p['secs']<=1260],3)
BADCH=re.compile(r"Clashed PR|Nonstop Comedy|Taarak|종이인형|Smirk|^GOLD$|\+45_|Pasion|LaughFusion|TF2|777amar|팅숏|ItsJuno|GGLoop|Top5 Mom|HOT BODY|Ai studio|Locopre|Matthew Beaver|Kk Thakur|MH-13|Husband Wife|Beavis|YUKIS|griffin|Jeenie|AR GK|ads;|esdf|hospital hot|The PS Mic|Baccha AI|AI videos|Born Hunted|펀치라인|Mkfray|GUN VS|QUIZ|Universal|Ranking|Reborn|CNBC|DRM|Deshbhakt|Sony SAB|Saturday Night|Tonight Show|CBC|Zee |MAITHINK",re.I)
def title(p):
    t=re.sub(r'#\S+|@\S+|[\U0001F000-\U0001FAFF\u2190-\u21FF\u2600-\u27BF\u2B00-\u2BFF\uFE0F\u200d\u20e3]',' ',p['title']); t=re.sub(r'\((shorts?|viral)[^)]*\)|\bshorts?\b\s*(video)?|\b(yt|youtube|viral|trending|fyp|foryou)\b',' ',t,flags=re.I)
    t=re.split(r'\s*[|｜]{1,2}\s*',t.strip(' |'))[0]; t=re.sub(r'\s{2,}',' ',t).strip(' -–—|:,._~*•\u200e\u200b'); t=re.sub(r'([!?.])\1+',r'\1',t)
    return t[:70].strip()
KEY=[('cat dog',r'\bcat|kitt|\bdog|pupp|doggy|husky|dachshund|貓|고양이|강아지|parrot|animal|fox|rabbit|kangaroo|tota|शेर|sheru|bird|zoo|snake|\bpet'),('magic',r'magic|illusion|telekin|trick|mentalis'),('food',r'food|recipe|cook|biryani|pulao|pizza|cookie|candy|chaat|roti|milkshake|eat|chicken|egg|dosa|curry|cake|खाना'),('dance',r'danc|choreo|डांस'),('baby',r'baby|bach|toddler|kid'),('art',r'\bart\b|paint|draw|color|colour|asmr|satisf|craft|clay|만들기|spirograph'),('diy',r'invent|diy|hack|build|built|made|experiment|robot|water|solar|restor|اختراعات'),('challenge',r'challenge|guess|win|\bvs\b|flip|competition'),('horror',r'horror|ghost|aswang|bhoot|haunt|witch|zombie'),('animation',r'animat|cartoon|stickman|short film'),('prank',r'prank|fool')]
VOC=set()
for x in open('/home/claude/spec/site/tags.txt'): 
    if '|' in x and x[0]!='#': VOC|=set(x.strip().split('|')[1].split())
def tags(p):
    g=[]; s=p['title']+' '+p['ch']
    for k,r in KEY:
        if re.search(r,s,re.I): g+=[w for w in k.split() if w in VOC] or [k.split()[0]]
    return ' '.join(dict.fromkeys(g)) or 'comedy'
def final():
    old=[x.split('|') for x in open('/home/claude/spec/site/clips_base.txt').read().splitlines() if x]; ids={x[0] for x in old}; out=list(old); names={x[2].lower() for x in old}; tg={}
    for l,k,m in((S,'s',420),(V,'v',300)):
        n=sum(x[1]==k for x in old)
        for p in l:
            if n>=m: break
            t=title(p)
            if p['id'] in ids or BADCH.search(p['ch']) or len(t)<3 or t.lower() in names or re.fullmatch(r'(funny|comedy|cute|dog|cat|animals?|video|\s|\d)+',t,re.I): continue
            ids.add(p['id']); names.add(t.lower()); n+=1; out.append([p['id'],k,t.replace('|',' '),p['ch'].replace('|',' ').strip(),str(p['secs'])]); tg[p['id']]=tags(p)
    return out,tg

def save():
    o,t=final(); open('/home/claude/spec/site/clips.txt','w').write('\n'.join('|'.join(x) for x in o)+'\n')
    open('/home/claude/spec/site/tags.txt','w').write(open('/home/claude/spec/site/tags_base.txt').read().rstrip()+'\n'+'\n'.join(k+'|'+v for k,v in t.items())+'\n')
    v={p['id']:p['views'] for p in P}; print(collections.Counter(x[1] for x in o),'최저',min(v[x[0]] for x in o if x[0] in v))
SK=re.compile(r"\b(song|music video|trailer|teaser|modi|trump|obama|politic|election|suicide|gun|kill|death|prison|sex|hot|girlfriend for|drunk|casino|crypto|official video|#?shorts|podcast|live ?stream)\b|minecraft|gta|roblox|iphone|samsung|diss track|roast",re.I)
def big(have,cap=9):
    """이미 이름난 만든이의 크게 터진 것: 한 달 안 100만 이상 먼저, 그다음 최근 2년 1천만 이상"""
    c=[p for p in P if p['tag']=='clipc' and not p['up'] and 90<=(p['secs'] or 0)<=4500 and not p['kid'] and not p['block'] and p['id'] not in BAN|have and not SK.search(p['title']) and len(title(p))>3]
    new=sorted([p for p in c if p['a']<=31 and p['views']>=1e6],key=lambda p:-p['views']); old=sorted([p for p in c if 31<p['a']<=1100 and p['views']>=5e6],key=lambda p:-p['views']/(p['a']+200))
    n=collections.Counter(); out=[]
    for l,m in((new,5),(old,cap)):
        for p in l:
            if n[p['ch']]<m and p['id'] not in {x['id'] for x in out}: n[p['ch']]+=1; out.append(p)
    return out
_final=final
def final():
    o,t=_final(); B=big({x[0] for x in o}); nm={x[2].lower() for x in o}
    for p in B:
        if title(p).lower() in nm: continue
        nm.add(title(p).lower()); o.append([p['id'],'v',title(p).replace('|',' '),p['ch'].replace('|',' ').strip(),str(p['secs'])]); t[p['id']]=tags(p)
    import random
    h,r=o[:63],o[63:]; random.Random(7).shuffle(r)
    return h+r,t
if __name__=='__main__': save()
