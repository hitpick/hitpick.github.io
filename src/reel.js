// 첫 화면을 움직이는 코드. 밀기, 슬롯머신, H 버튼, 되돌리기
// board = makeBoard(칸을 넣을 곳, { feeds, pos, onOpen(영상, 칸), onRoom(), onRest(멈춘 뒤 보이는 영상들) })
// feeds = { long, series, video, short, star, hit1, hit2, pick1, pick2 }   영상 = { id, title, image, hook, star }
// board.spin()  board.signal(true)  board.pos()  board.stop()
import { layout, drawH } from './h.js';

const GROUPS = ['left', 'mid', 'right'];
const STOP = { left: 900, mid: 1300, right: 1700 };        // 전체 돌리기에서 줄이 멈추는 때 (밀리초). 왼쪽부터 선다
const EXTRA = { left: 12, mid: 16, right: 20 };            // 전체 돌리기에서 스쳐 지나가는 칸 수
const MAX = 12, TAP = 10, SWIPE = 24;                      // 한 번에 최대 칸, 누르기로 보는 거리, 밀기로 보는 거리(px)
const mod = (a, n) => ((a % n) + n) % n;
const still = () => matchMedia('(prefers-reduced-motion:reduce)').matches;

export function makeBoard(root, { feeds, names, pos = {}, onOpen, onRoom, onRest = () => {}, big = false, prefer = null }) {
  let all = false, o, on = false, drag = null, wheelAt = 0, rest = 0;
  const G = Object.fromEntries(GROUPS.map(g => [g, { p: 0, blocks: [], raf: 0, spin: null }]));
  // 줄마다 나올 차례. skip: 다른 자리에 이미 보여서 잠깐 미룬 것
  const src = Object.fromEntries(Object.keys(feeds).map(z => [z, { n: pos[z] || 0, skip: [] }]));
  root.style.position = 'relative'; root.style.touchAction = 'none';

  const onScreen = (me, mk) => {                           // 지금 보이거나 곧 보일 영상 번호. me의 mk번 칸은 뺀다
    const s = new Set();
    for (const g of GROUPS) for (const b of G[g].blocks) {
      const f = G[g].spin?.base ?? Math.floor(G[g].p), to = f + b.rows * (G[g].spin ? 2 : 1);   // 도는 중이면 멈출 영상까지
      for (let k = f; k <= to; k++) if (b.got.has(k) && !(b === me && k === mk)) s.add(b.got.get(k)?.id);
    }
    return s;
  };
  const next = zone => {                                   // 차례대로 꺼내되, 화면에 이미 있는 것은 다음으로 미룬다
    const list = feeds[zone], c = src[zone], used = onScreen();
    if (!list?.length) return null;
    for (let i = 0; i < c.skip.length; i++) if (!used.has(c.skip[i].id)) return c.skip.splice(i, 1)[0];
    for (let i = 0; i < list.length; i++) {
      const v = list[c.n++ % list.length];
      if (!used.has(v.id)) return v;
      if (!c.skip.includes(v)) c.skip.push(v);
    }
    return list[mod(c.n++, list.length)];
  };
  const itemAt = (g, b, k) => {
    const s = G[g].spin;
    if (s && k >= s.base + b.rows && k < s.base + b.rows + s.extra) return feeds[b.zone][mod(k + b.col * 5, feeds[b.zone].length)]; // 스쳐 가는 그림
    const r = s && k >= s.base + b.rows + s.extra ? k - s.extra : k;
    if (r > b.hi && b.got.has(r) && onScreen(b, r).has(b.got.get(r)?.id)) {                  // 되돌렸다 다시 올 때 그사이 다른 자리에 나온 것이면 바꾼다
      src[b.zone].skip.push(b.got.get(r)); b.got.delete(r);
    }
    if (!b.got.has(r)) b.got.set(r, next(b.zone));
    return b.got.get(r);
  };

  function fill(el, v, b) {
    if (el.item === v) return;
    el.item = v; el.replaceChildren(); el.setAttribute('aria-label', v?.label || v?.title || v?.hook || '영상');
    if (!v) return;
    if (v.paint) v.paint(el, b.slots ? { zone: 'hit', w: 160, step: 110, gap: 0 } : b);
    else if (v.image) { const i = new Image(); i.src = v.image; i.alt = ''; i.draggable = false; el.append(i); }
    else { const h = document.createElement('span'); h.className = 'card'; h.textContent = v.hook; el.append(h); }  // 그림이 없는 영상은 HitPick 카드
    if (!v.paint && /^(hit|pick)/.test(b.zone) && v.title) { const t = document.createElement('p'); t.textContent = v.label || v.title; el.append(t); }
  }
  const slot = (b, s) => { const S = b.slots, n = S.length, at = i => i < 0 ? [S[0][0], S[0][1] - S[0][3] - 12, S[0][2], S[0][3]] : i >= n ? [S[n - 1][0], S[n - 1][1] + S[n - 1][3] + 12, S[n - 1][2], S[n - 1][3]] : S[i], i = Math.floor(s + 1e-6), f = Math.max(0, s - i), A = at(i), B = at(i + 1); return A.map((v, j) => v + (B[j] - v) * f); };
  function draw(g) {
    const { p, blocks } = G[g], f = Math.floor(p);
    for (const b of blocks) for (let k = f; k <= f + b.rows; k++) {
      const el = b.els[mod(k, b.rows + 1)], seen = k - p < b.rows - 0.01;
      fill(el, itemAt(g, b, k), b);
      if (b.slots) { const [x, y, w, h] = slot(b, k - p); el.style.width = w + 'px'; el.style.height = h + 'px'; el.style.transform = `translate3d(${x}px,${y}px,0)`; }
      else el.style.transform = `translate3d(0,${(k - p) * b.step}px,0)`;
      el.tabIndex = seen ? 0 : -1; el.setAttribute('aria-hidden', !seen);
    }
    if (!G[g].spin) for (const b of blocks) b.hi = f + b.rows;
  }
  // 크게 튀어나오기: 멈추면 맨 위 영상 하나가 커지고, 돌리면 제자리로 작아진다
  let win = null, popAt = 0, begun = false, low = false;   // low: 아래로 내렸다. 아래 묶음의 첫 영상(PICK)이 가운데 아래에서 커진다
  const any = () => GROUPS[Math.random() * 3 | 0];
  function pop(g, quick) {
    if (!big || win || drag || GROUPS.some(x => G[x].raf || G[x].spin) || !o) return;
    const b = G[g].blocks.reduce((a, c) => c.t < a.t ? c : a), at = !low ? 0 : b.slots ? b.slots.length + 1 >> 1 : b.rows >> 1, v = b.got.get(G[g].p + at); if (!v) return;
    const up = v.kind === 'short', q = b.slots?.[at] || [0, at * b.step, b.w, b.step - b.gap], bw = q[2], cx = b.l + q[0] + bw / 2, cy = b.t + q[1] + q[3] / 2;
    const w = (o.wide ? Math.min(620, o.aw * 0.5) : o.aw * 0.82) * (up ? o.wide ? 0.42 : 0.74 : 1), h = w * (up ? 5 / 4 : 9 / 16) + 66;
    const l = Math.max(o.X[0] + 2, Math.min(o.X[3] - w - 2, cx - w / 2)), t = low ? Math.min(o.Y[2] - 20, o.Y[3] - h - 12) : o.Y[0] + 12, el = document.createElement('button');
    el.className = 'cell win' + (up ? ' tallwin' : ''); el.item = v; el.setAttribute('aria-label', v.label || v.title);
    el.style.cssText = `left:${l}px;top:${t}px;width:${w}px;height:${h}px;transform-origin:${cx - l}px ${cy - t}px;--s:${bw / w}`;
    v.paint?.(el, { zone: 'hit', w, step: h - (up ? 66 : 0), gap: 0 });
    if (up) { el.classList.add('as'); const t = document.createElement('p'), c = document.createElement('span'), m = document.createElement('div'); c.textContent = v.label || v.title; t.append(c); m.append(el.querySelector('img')); el.append(m, t); }
    win = { el, g }; root.append(el);
    if (quick || still()) el.classList.add('up', 'now'); else { el.offsetWidth; el.classList.add('up'); }
  }
  const popSoon = g => { clearTimeout(popAt); if (big) popAt = setTimeout(() => pop(g), 140); };
  function drop() { clearTimeout(popAt); if (!win) return false; const { el } = win; win = null; el.classList.remove('up', 'now'); el.item = null; setTimeout(() => el.remove(), still() ? 0 : 230); return true; }
  function settled() {
    clearTimeout(rest);
    rest = setTimeout(() => onRest(GROUPS.flatMap(g => G[g].blocks.flatMap(b => Array.from({ length: b.rows }, (_, j) => b.got.get(G[g].p + j)))).filter(Boolean)), 1000);
  }
  function go(g, to, ms, done) {
    const s = G[g], from = s.p, t0 = performance.now(); cancelAnimationFrame(s.raf); clearTimeout(rest);
    const end = () => { s.p = to; s.raf = 0; done?.(); draw(g); if (GROUPS.every(x => !G[x].raf)) { settled(); popSoon(all ? any() : g); all = false; } };
    if (still() || !ms) return end();
    const step = now => {
      const t = Math.min(1, Math.max(0, (now - t0) / ms));
      if (t === 1) return end();
      s.p = from + (to - from) * (1 - (1 - t) ** 3); draw(g); s.raf = requestAnimationFrame(step);
    };
    s.raf = requestAnimationFrame(step);
  }
  const move = (g, n) => !G[g].spin && (drop(), low = n < 0, 1) && go(g, Math.round(G[g].p) + n, Math.min(1400, 400 + 85 * Math.abs(n)));

  // H 버튼: 전부 새 영상으로. 멈춘 뒤 아래로 내리면 돌리기 전 영상이 나온다
  function spin() {
    if (drag || GROUPS.some(g => G[g].spin)) return;
    if (drop()) return void setTimeout(spin, 200);
    all = true; low = false;
    for (const g of GROUPS) { const s = G[g]; cancelAnimationFrame(s.raf); s.raf = 0; s.p = Math.round(s.p); draw(g); }
    for (const g of GROUPS) {
      const s = G[g], rows = Math.max(...s.blocks.map(b => b.rows)), extra = EXTRA[g] * (rows > 1 ? 1 : 0.5) | 0;
      s.spin = { base: s.p, extra };
      for (const b of s.blocks) for (let j = 0; j < b.rows; j++) itemAt(g, b, s.p + rows + extra + j);   // 멈출 영상을 미리 정한다
      go(g, s.p + rows + extra, STOP[g], () => { s.p -= extra; s.spin = null; });
    }
  }

  function build() {
    if (!root.clientWidth || !root.clientHeight) return;
    o = layout(root.clientWidth, root.clientHeight, names, big);
    const keep = {}; for (const g of GROUPS) { const s = G[g]; cancelAnimationFrame(s.raf); s.raf = 0;
      if (s.spin) { s.p = s.spin.base; s.spin = null; } s.p = Math.round(s.p); s.blocks.forEach(b => { keep[b.zone + b.col] = b.got; }); s.blocks = []; }
    root.innerHTML = drawH(o, on);
    for (const b0 of o.blocks) {
      const b = { ...b0, got: keep[b0.zone + b0.col] || new Map(), els: [], hi: 0 }, box = document.createElement('div');
      box.className = 'reel'; box.dataset.g = b.group; box.dataset.zone = b.zone;
      box.style.cssText = `position:absolute;overflow:hidden;left:${b.l}px;top:${b.t}px;width:${b.w}px;height:${b.h}px;border-radius:${b.radius}`;
      if (b.slots) { box.classList.add('strip'); box.style.clipPath = `path('${b.holes.map(([x, y, w, h, r]) => `M${x + r} ${y}h${w - 2 * r}a${r} ${r} 0 0 1 ${r} ${r}v${h - 2 * r}a${r} ${r} 0 0 1 ${-r} ${r}h${2 * r - w}a${r} ${r} 0 0 1 ${-r} ${-r}v${2 * r - h}a${r} ${r} 0 0 1 ${r} ${-r}z`).join('')}')`; }
      for (let j = 0; j <= b.rows; j++) { const el = document.createElement('button'); el.className = 'cell';
        el.style.cssText = `position:absolute;left:0;top:0;width:${b.w}px;height:${b.step - b.gap}px;border-radius:${b.cell}`; b.els.push(el); box.append(el); }
      root.append(box); G[b.group].blocks.push(b);
    }
    const a = document.createElement('button'); a.className = 'antenna'; a.setAttribute('aria-label', '우리 방'); a.onclick = () => onRoom?.();
    a.style.cssText = `position:absolute;left:${o.antenna.l}px;top:${o.antenna.t}px;width:${o.antenna.w}px;height:${o.antenna.h}px;background:none;border:0`;
    root.append(a); GROUPS.forEach(draw); settled();
    if (big) {
      if (win) { const g = win.g; win = null; pop(g, true); }
      else if (!begun) { begun = true; setTimeout(spin, 450); }
      else popSoon(any());
    }
  }

  // 손가락이 어느 줄에 있나. 칸 밖이나 틈이어도 그 줄로 본다
  const groupAt = x => { const r = x - root.getBoundingClientRect().left; return r < o.X[1] ? 'left' : r > o.X[2] ? 'right' : 'mid'; };
  root.addEventListener('pointerdown', e => {
    if (drag || e.button || e.target.closest('.antenna')) return;
    const g = win && win.el.contains(e.target) ? win.g : groupAt(e.clientX), s = G[g]; if (s.spin) return; clearTimeout(popAt);
    const moving = !!s.raf; cancelAnimationFrame(s.raf); s.raf = 0; clearTimeout(rest);
    drag = { id: e.pointerId, g, y0: e.clientY, p0: s.p, step: s.blocks[0].step, cell: moving ? null : e.target.closest('.cell'), far: 0, log: [[e.timeStamp, e.clientY]] };
    try { root.setPointerCapture(e.pointerId); } catch {}
  });
  root.addEventListener('pointermove', e => {
    if (!drag || e.pointerId !== drag.id) return;
    const dy = drag.y0 - e.clientY; drag.far = Math.max(drag.far, Math.abs(dy));
    drag.log.push([e.timeStamp, e.clientY]); while (drag.log.length > 2 && e.timeStamp - drag.log[0][0] > 90) drag.log.shift();
    if (drag.far > TAP) { drop(); G[drag.g].p = drag.p0 + Math.max(-MAX, Math.min(MAX, dy / drag.step)); draw(drag.g); }
  });
  const up = e => {
    if (!drag || e.pointerId !== drag.id) return;
    const d = drag, s = G[d.g]; drag = null;
    if (e.type === 'pointerup' && d.far <= TAP) { s.p = Math.round(s.p); draw(d.g); settled(); if (d.cell?.item) onOpen?.(d.cell.item, d.cell); else popSoon(d.g); return; }
    const dy = d.y0 - e.clientY, [t1, y1] = d.log[0], v = e.type === 'pointerup' ? (y1 - e.clientY) / Math.max(16, e.timeStamp - t1) : 0;  // px/ms
    let n = Math.round(dy / d.step + v * 1000 * 0.35 / d.step);
    if (e.type === 'pointerup' && Math.abs(dy) >= SWIPE && Math.sign(n) !== Math.sign(dy)) n = Math.sign(dy);
    n = Math.max(-MAX, Math.min(MAX, n)); if (n) low = n < 0;
    let to = Math.round(d.p0) + n;
    if (big && prefer && n < 0) {                          // 아래로: 취향에 맞는 영상을 화면 위에서 새로 내려보내 PICK 자리에 세운다
      const b = s.blocks[0], at = b.slots ? b.slots.length + 1 >> 1 : b.rows >> 1, v = prefer(feeds[b.zone], onScreen());
      if (v) { to = Math.min(to, Math.floor(s.p) - at - 1); b.got.set(to + at, v); n = to - Math.round(d.p0); }
    }
    go(d.g, to, Math.min(1400, 400 + 85 * Math.abs(n)));
  };
  root.addEventListener('pointerup', up); root.addEventListener('pointercancel', up);
  root.addEventListener('click', e => { const c = e.target.closest('.cell'); if (e.detail === 0 && c?.item) onOpen?.(c.item, c); });   // 키보드로 누를 때
  root.addEventListener('keydown', e => { const r = e.target.closest?.('.reel'), n = { ArrowUp: -1, ArrowDown: 1 }[e.key]; if (r && n) { e.preventDefault(); move(r.dataset.g, n); } });
  root.addEventListener('wheel', e => { e.preventDefault(); if (e.timeStamp - wheelAt < 140 || !e.deltaY) return; wheelAt = e.timeStamp; move(groupAt(e.clientX), Math.sign(e.deltaY)); }, { passive: false });
  const ro = new ResizeObserver(build); ro.observe(root);
  return {
    spin, move,
    signal(v) { on = v; root.querySelector('svg')?.replaceWith(document.createRange().createContextualFragment(drawH(o, on)).firstElementChild); },
    pos: () => Object.fromEntries(Object.entries(src).map(([z, c]) => [z, c.n % (feeds[z].length || 1)])),
    shown: () => GROUPS.flatMap(g => G[g].blocks.flatMap(b => Array.from({ length: b.rows }, (_, j) => ({ zone: b.zone, id: b.got.get(Math.round(G[g].p) + j)?.id })))),
    busy: () => GROUPS.some(g => G[g].raf),
    stop() { ro.disconnect(); GROUPS.forEach(g => cancelAnimationFrame(G[g].raf)); clearTimeout(rest); clearTimeout(popAt); }
  };
}
