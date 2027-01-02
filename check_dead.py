# 사라진 영상 빼기: 삭제·비공개·퍼가기 막힘이 된 유튜브 영상을 clips.txt와 음악 목록에서 뺀다 (매일 자동)
import json,pathlib,urllib.request,urllib.error,concurrent.futures as cf
R=pathlib.Path(__file__).parent
def alive(i):
    u='https://www.youtube.com/oembed?format=json&url=https%3A%2F%2Fwww.youtube.com%2Fwatch%3Fv%3D'+i
    for _ in range(2):
        try: urllib.request.urlopen(urllib.request.Request(u,headers={'user-agent':'Mozilla/5.0'}),timeout=15); return True
        except urllib.error.HTTPError as e:
            if e.code in (401,403,404): return False
        except Exception: pass
    return True   # 모르면 그대로 둔다
L=[x for x in (R/'clips.txt').read_text().splitlines() if x.strip()]
MJ=R/'music.json'; M=json.loads(MJ.read_text()); AUTO=set((R/'music_auto.txt').read_text().split()) if (R/'music_auto.txt').exists() else set()
ids=[x.split('|')[0] for x in L]+sorted(AUTO)
with cf.ThreadPoolExecutor(16) as ex: dead={i for i,ok in zip(ids,ex.map(alive,ids)) if not ok}
(R/'clips.txt').write_text('\n'.join(x for x in L if x.split('|')[0] not in dead)+'\n')
for g in M['v']: M['v'][g]=[x for x in M['v'][g] if x[0] not in dead]
MJ.write_text(json.dumps(M,ensure_ascii=False,separators=(',',':')))
if dead: (R/'clips_no.txt').write_text(((R/'clips_no.txt').read_text() if (R/'clips_no.txt').exists() else '').rstrip()+'\n'+'\n'.join(sorted(dead))+'\n')
print('사라진 영상',len(dead),'/',len(ids))
