# 한국어 화면의 작품을 사이트와 똑같은 방식으로 열어 보는 점검 페이지. 막히면 한 번 더 해 본다
import json,os
D=json.loads(open('dist/data-ko.js').read()[len('window.HP='):])['data']; L=[]
for d in D:
    if d['list']: L.append([d['ko'],d['v'][0] if d['v'] else '',d['list']])
    else: L+=[[d['ko']+(f' {i+1}부' if len(d['v'])>1 else ''),v,''] for i,v in enumerate(d['v'])]
open(os.environ.get('OUT','/home/claude/hitpick.github.io/check.html'),'w').write('''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width"><title>HitPick 점검</title>
<style>body{font:17px/1.5 system-ui,sans-serif;margin:16px}#s{font-size:24px;font-weight:700;margin:0 0 8px}p{overflow-wrap:anywhere}iframe{width:210px;height:200px;border:0;margin:2px}</style></head><body>
<p id="s">준비 중</p><p id="a"></p><p id="b"></p><p id="c"></p><div id="w"></div><script>
const L='''+json.dumps(L,ensure_ascii=False)+''',$=i=>document.getElementById(i),ok=[],bad=[],un=[];let k=0,n=0;
const open1=([,v,l])=>new Promise(end=>{const d=document.createElement('div');$('w').append(d);let e=0,t=0;
 const p=new YT.Player(d,{width:210,height:200,...(v?{videoId:v}:{}),playerVars:{autoplay:1,mute:1,playsinline:1,origin:location.origin,...(l?{listType:'playlist',list:l}:{})},events:{onError:x=>{e=x.data}}});
 const h=setInterval(()=>{t++;const on=p.getPlayerState?.()===1,dur=p.getDuration?.()>0,up=!!p.getPlayerState;if(e||on||(t>=24&&dur)||(t>=44&&up)||t>=80){clearInterval(h);const r=e?e:on||dur||up?'ok':'none';p.destroy();end(r)}},250)});
function show(){$('s').textContent=(n===L.length?'끝났습니다 ':'점검 중 ')+n+'/'+L.length;$('a').textContent='안 막힘 '+ok.length+'편';$('b').textContent='막힘 '+bad.length+'편'+(bad.length?': '+bad.join(', '):'');$('c').textContent='모름 '+un.length+'편'+(un.length?': '+un.join(', '):'')}
async function work(){while(k<L.length){const x=L[k++];let r=await open1(x);if(r!=='ok'&&r!=='none')r=await open1(x);(r==='ok'?ok:r==='none'?un:bad).push(x[0]+(r>0&&r!==150&&r!==101?' ('+r+'번 오류)':''));n++;show()}}
function onYouTubeIframeAPIReady(){show();for(let i=0;i<3;i++)work()}</script><script src="https://www.youtube.com/iframe_api"></script></body></html>''')
print(len(L))
