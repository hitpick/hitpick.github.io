# 세로로 찍은 공식 노래 영상 고르기: 나라마다 목록 맨 앞에 놓는다
import re,collections,html
def verticals(P,BAN,block_so):
    up=[p for p in P if p['w'] and p['w']<p['h'] and p['ok'] and 85<=p['secs']<=520 and p['id'] not in BAN and not p['kid']]
    out={g:[] for g in('so','en','ko','in','cn')}
    BAD=re.compile(r"수어|sign language|1테이크|귀에 맴도는|반응|리액션|react|TOP ?\d|레전드 무대|모음|인터뷰|interview|비하인드|behind|making|teaser|티저|relay|릴레이|dance tips|asmr|뷰티|예능|토크|cute video|m/v copy|random dance|part switch|selfie|reaction|challenge|챌린지|메들리|medley|mashup|미리듣기|선공개|highlight|하이라이트|practice|안무|교차편집|stage mix|shorts|퇴근|출근|몰카|게임|먹방|quiz|소식|안내|teaching|vlog|q&a|케미|심사|커버댄스|singalong|eating|unbox",re.I)
    FAN=re.compile(r'직캠|fan ?cam|1열|페이스캠',re.I)
    SRC=re.compile(r'딩고|dingo|KBS|MBCkpop|^M2$|SBSKPOP|JTBC Music|나라는 가수|Beginagain|비긴어게인|1theK|STONE MUSIC|Mnet|스브스|it.s Live|THE K-POP|원더케이|odg|네이버|문화콘서트|EBS',re.I)
    seen=set(); n=collections.Counter()
    nm=lambda s:re.sub(r'[\W_]+','',s.lower())
    for p in sorted(up,key=lambda p:-p['views']):
        t=html.unescape(p['title']); ch=p['ch']
        if BAD.search(t): continue
        if re.search('직캠|fan ?cam',t,re.I) and re.search('뉴진스|NewJeans|아일릿|ILLIT|아이브|\\bIVE\\b|에이프릴|아이즈원|IZ\\*ONE|베이비몬스터|A2O|노제|ARIN|미야오|하츠투하츠|키키|이즈나|캣츠아이|위시|라이즈|NCT WISH|TWS|투어스|클라씨|엠마|엑신|니키|쯔위 직캠.*SIGNAL|제로베이스원',t,re.I): continue   # 어린 나이로 나온 가수의 한 사람 직캠은 넣지 않는다
        off=bool(SRC.search(ch)); art=(p['subs'] or 0)>=100000 and re.search(r'vertical|세로|official|performance|live|라이브|直式|live video',t,re.I) and (re.search('VEVO|Music|Records|Official|音樂|唱片|딩고',ch) or nm(ch)[:5] in nm(t) or nm(ch)[:4] in nm(t))
        if not(off or art): continue
        fan=bool(FAN.search(t)); so=bool(re.search('소향|so ?hyang',t,re.I))
        a=s=''
        q=re.search(r"(?<![A-Za-z])['‘“\"「《]((?:[^'’”\"」》]|(?<=[A-Za-z])['’](?=[A-Za-z])){2,60})['’”\"」》]",t)
        c=re.sub(r'\[[^\]]*\]|【[^】]*】|\((?:[^)]*(?:vertical|video|official|live|4k|ver|fancam|cam)[^)]*)\)|#\S+','',t,flags=re.I); c=re.split(r'\s*[|ㅣ｜│]\s*|\s*@',c)[0]; c=re.sub(r'세로 ?라이브|세로 ?직캠|\bLIVE\b|\b4K\b|직캠|fan ?cam|vertical (video|cam|ver\S*)|official|performance video|music video','',c,flags=re.I).strip(' -–,')
        m=re.split(r'\s+[-–—]\s*|\s*[-–—]\s+',c,maxsplit=1)
        if q and (fan or len(m)<2): s=q[1]; a=re.sub(r"['‘“\"「《].*",'',c).strip(' -,')
        elif len(m)==2: a,s=m
        else: continue
        s=re.sub(r'역주행|실력 들통나는|윤종신 좋니 답가|\\s*[([][^)\\]]*$| - video$|\\s악뮤$','',s); a=re.sub(r'\s*\([^)]*$|\s{2,}',' ',a).strip(" -'\""); s=re.sub(r'\(\s*\)|\s{2,}',' ',s).strip(" -'\"")
        if s.startswith('(') and ')' not in s: continue
        if not a or not s or len(a)>44 or len(s)>60: continue
        g='so' if so else 'cn' if re.search('[\u4e00-\u9fff]',t) and not re.search('[가-힣\u3040-\u30ff]',t) else 'in' if ({'vin','in','ina'}&set(p['tag'].split()) and p['cc'] in('IN','')) or re.search('[\u0900-\u097f]',t) else 'ko' if re.search('[가-힣]',a) or p['cc']=='KR' and not re.search(r'세로 ?라이브',t) else 'en'
        if g=='ko' and re.search(r'[A-Za-z]{3}',a) and re.search('앤 마리|찰리 푸스|두아 리파|dua lipa|anne.?marie|charlie puth|honne|lauv|jeremy zucker|sam smith|샘 스미스|톰 워커|aurora|LANY|크리스토퍼|Christopher|New Hope|John Legend|Pink Sweat|Henry Moodie|Conan|Bruno Major|Tones|Zara|Maroon|Ava Max|Alec|Joji|Niki|Troye|Jason Mraz',a+t,re.I): g='en'
        k=nm(a)[:8]; key=nm(a)[:6]+nm(re.sub(r'\(.*','',s))
        if key in seen or n[g,k]>=(99 if g=='so' else 3 if fan else 4): continue
        seen.add(key); n[g,k]+=1
        out[g].append((fan,[p['id'],s,a,0,1,p['block'],1,p['views']]))
    res={}
    for g,l in out.items():
        A=[r for f,r in l if not f]; B=[r for f,r in l if f]; z=[]
        while A or B:                                  # 노래하는 무대 셋에 직캠 하나
            z+=A[:3]; A=A[3:]; z+=B[:1]; B=B[1:]
        res[g]=z
    FIX={'QekTw6XbpAM':('꽃 (FLOWER)','지수 JISOO'),'x7a1g_D9dls':('시작 (Start)','가호 Gaho'),'3VokD_vh2QA':('다이너소어 DINOSAUR','악동뮤지션'),'w_0Leem8UeQ':('Part of Your World','불후의 명곡 · 세로'),'7RdbH5X6W8U':('I Will Always Love You','유희열의 스케치북 · 세로')}
    for l in res.values():
        for x in l:
            if x[0] in FIX: x[1:3]=FIX[x[0]]
    return res
if __name__=='__main__':
    exec(open('/tmp/adm/look.py').read()); r=verticals(P,set(),0)
    for g,l in r.items():
        print('==',g,len(l))
        for x in l[:150]: print(x[0],x[1],'/',x[2],x[7]//10000)
