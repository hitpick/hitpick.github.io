# 쇼츠·동영상 다시 고르기(2026-12-21 형님 기준): 지금 나라마다 인기 급상승에 오른 만든이 = 요즘 뜨는 사람.
# 1순위: 그 사람들의 조회수 크게 터진 것, 2순위: 그 사람들의 어느 정도 나온 것. 예전 목록은 쓰지 않는다.
# 실행: cd /tmp/wf/r && git pull -q; cd /home/claude/spec/site && python3 pickhot.py && python3 build.py && ./deploy.sh "..."
import re,collections,sys
sys.argv=[sys.argv[0]]
exec(open('/home/claude/spec/site/pickclips.py').read().split("if __name__=='__main__'")[0])
HOT={p['chid'] for p in P if 'hot' in p['tag'].split()}
OK=lambda p: not p['kid'] and p['ok'] and not re.search('IN|ID|PH',p['block'] or '') and p['id'] not in BAN and not NO.search(p['title']) and not NOCH.search(p['ch']) and not BADCH.search(p['ch']) and len(title(p))>3
# 한 번 뜬 사람은 관심 목록에만 두고, 여러 번 터진 사람(100만 넘은 것이 3개 이상)만 올린다
HIT=collections.Counter(p['chid'] for p in P if p['chid'] in HOT and p['views']>=1e6)
MU=re.compile(r"(?i)official (music )?video|video oficial|audio oficial|official mv|\bm/?v\b|lyric|lyrical|\(audio\)|full video|music video|\bft\.|feat\.|\bremix|\(video\)|en vivo|\bsong\b|\bdj\b|karaoke|cover\)|ost\b|\bvisualizer|\(letra\)|clipe|\bdvd\b|\bcd\b|performance|opening|\bmv\b|álbum|album|official|oficial|歌ってみた|【初音ミク】|【可不】|acoustic|tr[aá]iler|teaser|\bpv\b|covered by|\bcover\b|オリジナル曲|カバー|ملا |لطمية|قصيدة|كليب|توزيع|شيلة|أداء|اداء|^[^|]{2,40}\s-\s[^|]{2,60}$")
MUCH=re.compile(r"(?i)vevo|- topic|t-series|records|music|hybe|lyrics|sony music|saregama|zee music|desi melodies|afinarte|entertainment|jyp|sm town|labels|películas|pictures|trailers?|cinemas?|movies|kinocheck|films|sports|esports|radio|beats|songs|bhakti|worship|stray kids|seventeen|kenshi|yonezu|anuel|ozuna|romeo santos|fuerza regida|latinhype|lowdrow|avião|tarcisio|don xhoni|karbalaei|khaqani|saasa|fiduma|warner|crunchyroll|cutie street|marvel|disney|netflix|prime video|\bign\b|playstation|xbox|nct|wae?li|البريكي|الوائلي|المرشدي|syudou|優里|華納|piano|葛葉|kuzuha|الملا|الكاظمي|ملا |skai|公式|song|garena|cult|news|tv\b|channel 4|bbc|eastenders|tr[aá]iler|boxoffice|movie central|viva films|one media|mappa|one piece|korean classic|sbs|kbs|mbc|jtbc|tvn|ytkiss|warhammer|fortnite|pubg mobile|honkai|명조|wuthering|nodwin|esports|cnn")
MC=collections.Counter(); TC=collections.Counter()
for p in P:
  if p['chid'] in HOT: TC[p['chid']]+=1; MC[p['chid']]+=bool(MU.search(p['title']))
MUSIC={c for c in TC if MC[c]>=0.2*TC[c]}
C=[p for p in P if HIT[p['chid']]>=3 and OK(p) and p['chid'] not in MUSIC and not MUCH.search(p['ch']) and not MU.search(p['title'])]
def rank(l,big,mid,cap,most):
    n=collections.Counter(); out=[]
    for t,lo in ((0,big),(1,mid)):
        for p in sorted([p for p in l if (p['views']>=big if t==0 else mid<=p['views']<big)],key=lambda p:-p['views']):
            if n[p['chid']]>=cap or len(out)>=most: continue
            n[p['chid']]+=1; out.append(p)
    return out
S=rank([p for p in C if p['up'] and (p['secs'] or 0)<=181],5e6,1e6,8,3000)
V=rank([p for p in C if not p['up'] and 100<=(p['secs'] or 0)<=1800],2e6,5e5,8,2000)
out=[];tg={};seen=set()
for l,k in ((S,'s'),(V,'v')):
    for p in l:
        t=title(p)
        if t.lower() in seen: continue
        seen.add(t.lower()); out.append([p['id'],k,t.replace('|',' '),p['ch'].replace('|',' ').strip(),str(p['secs'])]); tg[p['id']]=tags(p)
if len(out)<200: sys.exit(f'너무 적음 {len(out)}: 아직 모으는 중이라 바꾸지 않음')
open('/home/claude/spec/site/clips.txt','w').write('\n'.join('|'.join(x) for x in out)+'\n')
open('/home/claude/spec/site/tags.txt','w').write(open('/home/claude/spec/site/tags_base.txt').read().rstrip()+'\n'+'\n'.join(k+'|'+v for k,v in tg.items())+'\n')
print('채널',len(HOT),'쇼츠',sum(x[1]=='s' for x in out),'동영상',sum(x[1]=='v' for x in out))
