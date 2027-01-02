import json
L=[l.strip().split('=',1) for l in open('lists.txt') if l.strip()]
open('/home/claude/hitpick.github.io/lists.html','w').write('''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="robots" content="noindex"><title>HitPick lists</title></head><body><p id="s">start</p><pre id="r"></pre><div id="w"></div><script>
const L='''+json.dumps(L)+''',out=[],z=ms=>new Promise(r=>setTimeout(r,ms)),S=document.getElementById('s'),W=document.getElementById('w');let k=0,done=0;
function open1(o){return new Promise(ok=>{const d=document.createElement('div');W.append(d);let e=0,n=0;const p=new YT.Player(d,{width:240,height:200,...o,playerVars:{playsinline:1,mute:1,autoplay:1,origin:location.origin,...o.playerVars},events:{onError:x=>{e=x.data}}});
const t=setInterval(()=>{n++;const v=p.getVideoData?.()||{},q=p.getPlaylist?.()||[],s=p.getPlayerState?.();if(e||(v.title&&n>14)||n>50){clearInterval(t);ok({e:e||(v.title?'ok':'none'),v,q,s});p.destroy()}},300)})}
async function work(){while(k<L.length){const[n,l]=L[k++],a=await open1({playerVars:{list:l,listType:'playlist'}});let b={e:'-',v:{}};if(a.q.length>1)b=await open1({videoId:a.q[a.q.length-1]});out.push([n,a.e,b.e,a.q.length,a.v.author,(a.v.title||'').slice(0,40),a.q[0],(b.v.title||'').slice(0,34)].join('|'));S.textContent='RUN '+(++done);if(done===L.length){W.remove();document.getElementById('r').textContent=out.join('\\n');S.textContent='DONE '+done}}}
function onYouTubeIframeAPIReady(){for(let i=0;i<4;i++)work()}</script><script src="https://www.youtube.com/iframe_api"></script></body></html>''')
