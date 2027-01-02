// 주인이 고른 첫 화면 '빛의 선'을 그리는 코드. 색과 비율을 바꾸지 않는다
// layout(폭, 높이) -> 묶음(block)의 자리. 묶음 하나가 같은 종류의 영상 1~3칸이다.
// 밀 때는 group(left, mid, right)이 같은 묶음이 전부 같이 돈다
//  drawH(자리, 신호) -> SVG 글자
function layout(aw, ah, names = [], three = false) {
  const wide = aw > ah * 0.8;                              // 큰 화면
  const W = wide ? Math.min(aw - 80, ah * 1.35) : aw - 24, H = ah - 26, x = (aw - W) / 2, y = 14;
  const s = W * (wide ? 0.3 : 0.275), mw = W - 2 * s;      // 세로줄 폭, 가운데 폭
  const bar = H * (wide ? 0.2 : 0.17), half = (H - bar) / 2;
  const X = [x, x + s, x + s + mw, x + W], Y = [y, y + half, y + half + bar, y + H];
  const r = wide ? 28 : 20, p = wide ? 11 : 7, g = 7, mid2 = wide ? 22 : 18, blocks = [];   // mid2: 세로줄의 위아래 사이
  const put = (group, zone, col, rows, l, t, w, h, gap, radius, cell) => blocks.push({ group, zone, col, rows, l, t, w, h, gap, step: (h + gap) / rows, radius, cell });
  const C = wide ? 2 : 1, vw = (s - 2 * p - (C - 1) * g) / C, hh = (H - 2 * p - mid2) / 2;    // hh: 위 묶음과 아래 묶음의 높이
  const n = Math.max(1, Math.round((hh + g) / (vw * 1.7 + g))), cr = `${Math.max(8, r - p)}px`;
  for (const [group, left, a, b] of [['left', X[0], 'long', 'series'], ['right', X[2], 'video', 'short']]) for (let c = 0; c < C; c++) {
    put(group, a, c, n, left + p + c * (vw + g), y + p, vw, hh, g, cr, cr);
    put(group, b, c, n, left + p + c * (vw + g), y + p + hh + mid2, vw, hh, g, cr, cr);
  }
  const k = wide ? 3 : 2, cw = (mw - (k - 1) * g) / k;
  for (let j = 0; j < k; j++) put('mid', 'star', j, 1, X[1] + j * (cw + g), Y[1] + p, cw, bar - 2 * p, g, '10px', '10px');
  const gap = wide ? 20 : 10, an = wide ? 46 : 32, sb = wide ? 20 : 15, left = X[1] + gap, w = mw - 2 * gap;
  const tv = { l: left, t: y + an, w, h: Y[1] - gap - y - an };
  const top = Y[2] + gap + sb + (wide ? 18 : 12), slate = { l: left, t: top, w, h: Y[3] - top };
  for (const [zone, b] of [['hit', tv], ['pick', slate]]) {
    const G = 6, hv = (b.h - 10 - G) / 2;   // 폰은 위아래 2개, 큰 화면은 옆으로 2개. 1은 드라마, 2는 동영상과 쇼츠
    const hw = (b.w - 10 - G) / 2; for (let j = 0; j < 2; j++) if (wide) put('mid', zone + (j + 1), j, 1, b.l + 5 + j * (hw + G), b.t + 5, hw, b.h - 10, G, j ? '4px 12px 12px 4px' : '12px 4px 4px 12px', '4px'); else put('mid', zone + (j + 1), j, 1, b.l + 5, b.t + 5 + j * (hv + G), b.w - 10, hv, G, j ? '4px 4px 12px 12px' : '12px 12px 4px 4px', '4px');
  }
  if (three) {                                             // 세 줄: 왼쪽, 가운데, 오른쪽이 각각 한 줄로 이어진다
    blocks.length = 0; const L = H - 2 * p, R = Math.max(2, Math.round((L + g) / (vw * 1.7 + g)));
    for (const [group, x0] of [['left', X[0]], ['right', X[2]]]) for (let c = 0; c < C; c++) put(group, group, c, R, x0 + p + c * (vw + g), y + p, vw, L, g, cr, cr);
    // 가운데 줄은 창 세 개(HIT, 정가운데, PICK) 뒤로 이어서 지나간다. slots는 멈췄을 때 칸의 자리
    const x0 = X[1], y0 = tv.t, slots = [], holes = [], G = 6;
    const win = (l, t, w, h, n, r) => { holes.push([l - x0, t - y0, w, h, r]); const hv = (h - (n - 1) * G) / n; for (let j = 0; j < n; j++) slots.push([l - x0, t - y0 + j * (hv + G), w, hv]); };
    const ch = bar - 2 * p, cw1 = Math.min(mw, wide ? ch * 1.9 : mw), n2 = wide ? 1 : 2;
    win(tv.l + 5, tv.t + 5, tv.w - 10, tv.h - 10, n2, 12); win(x0 + (mw - cw1) / 2, Y[1] + p, cw1, ch, 1, 10); win(slate.l + 5, slate.t + 5, slate.w - 10, slate.h - 10, n2, 12);
    put('mid', 'mid', 0, slots.length, x0, y0, mw, Y[3] - y0, 0, '0', '9px'); Object.assign(blocks.at(-1), { slots, holes });
  }
  const mid = left + w / 2;                                // 안테나를 누르는 자리. TV 화면과 겹치지 않는다
  return { aw, ah, names, wide, X, Y, r, an, sb, tv, slate, blocks, antenna: { l: mid - 48, t: tv.t - 44, w: 96, h: 44 } };
}

function drawH(o, signal = false) {
  const { X, Y, r, tv, slate, an, sb } = o, q = (a, b, c, d) => `Q${a} ${b} ${c} ${d}`;
  const d = `M${X[0] + r} ${Y[0]}H${X[1] - r}${q(X[1], Y[0], X[1], Y[0] + r)}V${Y[1] - r}${q(X[1], Y[1], X[1] + r, Y[1])}H${X[2] - r}${q(X[2], Y[1], X[2], Y[1] - r)}V${Y[0] + r}${q(X[2], Y[0], X[2] + r, Y[0])}H${X[3] - r}${q(X[3], Y[0], X[3], Y[0] + r)}V${Y[3] - r}${q(X[3], Y[3], X[3] - r, Y[3])}H${X[2] + r}${q(X[2], Y[3], X[2], Y[3] - r)}V${Y[2] + r}${q(X[2], Y[2], X[2] - r, Y[2])}H${X[1] + r}${q(X[1], Y[2], X[1], Y[2] + r)}V${Y[3] - r}${q(X[1], Y[3], X[1] - r, Y[3])}H${X[0] + r}${q(X[0], Y[3], X[0], Y[3] - r)}V${Y[0] + r}${q(X[0], Y[0], X[0] + r, Y[0])}z`;
  const mid = tv.l + tv.w / 2, ay = tv.t - an + 10, st = slate.w / 9;
  const box = b => `<rect x="${b.l}" y="${b.t}" width="${b.w}" height="${b.h}" rx="17" fill="#05060b" stroke="url(#l)" stroke-width="1.4"/>`;
  const tip = (cx, c) => signal ? `<g class="signal"><circle cx="${cx}" cy="${ay}" r="9" fill="${c}" opacity=".7" filter="url(#b2)"/><circle cx="${cx}" cy="${ay}" r="3.2" fill="#fff"/></g>` : '';
  const word = (t, cx, cy) => `<text x="${cx}" y="${cy}" text-anchor="middle" font-family="system-ui,sans-serif" font-size="${sb * 0.82}" font-weight="800" letter-spacing="1" fill="#eef2ff">${t}</text>`;
  // 기둥 이름: 네온 선 맨 위 가운데에 한 번만
  const head = (t, a, b) => { if (!t) return ''; const n = [...t.replace(/\p{M}/gu, "")].reduce((s, c) => s + (/[가-힣]/.test(c) ? 0.92 : /[ ·iltrf]/.test(c) ? 0.33 : 0.6), 0), fs = Math.min(o.wide ? 17 : 12.5, (b - a - 2 * r + 22) / (n + 0.8)), w = (n + 0.8) * fs, c = (a + b) / 2;
    return `<rect x="${c - w / 2}" y="${Y[0] - fs * 0.7}" width="${w}" height="${fs * 1.4}" rx="4" fill="#05060b"/><text x="${c}" y="${Y[0] + fs * 0.35}" text-anchor="middle" font-family="Pretendard,'Apple SD Gothic Neo','Noto Sans KR','Noto Sans Devanagari',system-ui,sans-serif" font-size="${fs}" font-weight="800" fill="#eef2ff">${t}</text>`; };
  let z = ''; for (let j = 0; j < 5; j++) z += `M${j * 2 * st} 0h${st}l${-sb * 0.5} ${sb}h${-st}z`;
  return `<svg aria-hidden="true" width="${o.aw}" height="${o.ah}" style="position:absolute;inset:0;overflow:visible">
  <style>.signal{animation:sig 1.8s ease-in-out infinite}@keyframes sig{50%{opacity:.25}}@media(prefers-reduced-motion:reduce){.signal{animation:none}}</style>
  <defs><linearGradient id="l" x2="1" y2=".35"><stop stop-color="#20c4ff"/><stop offset=".5" stop-color="#9a8bff"/><stop offset="1" stop-color="#ff4fc3"/></linearGradient>
  <filter id="b" x="-60%" y="-30%" width="220%" height="160%"><feGaussianBlur stdDeviation="30"/></filter><filter id="b2" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="5"/></filter></defs>
  <path d="${d}" fill="url(#l)" opacity=".42" filter="url(#b)"/><path d="${d}" fill="none" stroke="url(#l)" stroke-width="5" opacity=".7" filter="url(#b2)"/><path d="${d}" fill="#05060b" stroke="url(#l)" stroke-width="1.8"/>
  ${head(o.names[0], X[0], X[1])}${head(o.names[1], X[2], X[3])}${box(tv)}${box(slate)}<path d="M${mid - an * 0.75} ${ay}L${mid} ${tv.t}L${mid + an * 0.75} ${ay}" fill="none" stroke="#b9b4ff" stroke-width="1.5" stroke-linecap="round"/>${tip(mid - an * 0.75, '#39c8ff')}${tip(mid + an * 0.75, '#ff6fd6')}${word('HIT', mid, ay + sb * 0.3)}
  <g transform="translate(${slate.l} ${slate.t - sb - 4}) rotate(-5 0 ${sb})"><rect width="${slate.w}" height="${sb}" rx="3" fill="#05060b" stroke="#9a8bff"/><path d="${z}" fill="#b9b4ff" clip-path="inset(0 round 3px)"/><rect x="${slate.w / 2 - sb * 1.75}" y="0.5" width="${sb * 3.5}" height="${sb - 1}" fill="#05060b"/>${word('PICK', slate.w / 2, sb * 0.79)}</g></svg>`;
}

// 첫 화면을 움직이는 코드. 밀기, 슬롯머신, H 버튼, 되돌리기
// board = makeBoard(칸을 넣을 곳, { feeds, pos, onOpen(영상, 칸), onRoom(), onRest(멈춘 뒤 보이는 영상들) })
// feeds = { long, series, video, short, star, hit1, hit2, pick1, pick2 }   영상 = { id, title, image, hook, star }
// board.spin()  board.signal(true)  board.pos()  board.stop()


const GROUPS = ['left', 'mid', 'right'];
const STOP = { left: 900, mid: 1300, right: 1700 };        // 전체 돌리기에서 줄이 멈추는 때 (밀리초). 왼쪽부터 선다
const EXTRA = { left: 12, mid: 16, right: 20 };            // 전체 돌리기에서 스쳐 지나가는 칸 수
const MAX = 12, TAP = 10, SWIPE = 24;                      // 한 번에 최대 칸, 누르기로 보는 거리, 밀기로 보는 거리(px)
const mod = (a, n) => ((a % n) + n) % n;
const still = () => matchMedia('(prefers-reduced-motion:reduce)').matches;

function makeBoard(root, { feeds, names, pos = {}, onOpen, onRoom, onRest = () => {}, big = false, prefer = null }) {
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

// HitPick 화면 코드. 첫 화면은 h.js와 reel.js가 그리고 움직인다
// HP = { preview, base(사이트 뿌리 주소), lang, ui, data, art(미리보기 그림) }
const HP = window.HP, $ = s => document.querySelector(s), LANGS = { en: 'English', hi: 'हिन्दी', id: 'Indonesia', ko: '한국어' };
let lang = HP.lang, T = HP.ui[lang], D = [], byId = {}, board, player, timer, route;
const esc = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
const mem = { get(k, d) { try { return JSON.parse(localStorage.getItem('hp_' + k)) ?? d; } catch { return d; } }, set(k, v) { try { localStorage.setItem('hp_' + k, JSON.stringify(v)); } catch {} } };
const slug = s => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const name = v => lang === 'ko' ? v.ko : v.title;
const clip = v => v.kind === 'video' || v.kind === 'short', mini = v => v.kind === 'mini', film = v => v.kind === 'film', list = k => D.filter(v => k === 'drama' ? !clip(v) && !mini(v) && !film(v) : v.kind === k);
const len = v => v.len.replace(/parts/, T.parts).replace(/ ?episodes/, (lang === 'ko' ? '' : ' ') + T.episodes);
const kind = v => T[v.kind];
const actors = v => v.cast.split(', ').filter(n => n && !/^(Web drama|KBS Drama Special)$/.test(n));
const hash = s => [...s].reduce((a, c) => (a * 31 + c.charCodeAt(0)) >>> 0, 7);
const bad = new Set(mem.get('bad', []));                       // 이 기기에서 재생이 막힌 영상. 첫 화면에 다시 내지 않는다

// ---- 서버 (주소가 없으면 구독과 기록은 꺼진다) ----
const post = async (p, b) => { let dev = mem.get('dev', null); if (!dev) mem.set('dev', dev = crypto.randomUUID()); const r = await fetch(HP.api + p, { method: 'POST', body: JSON.stringify({ dev, lang, ...b }), keepalive: true }); if (!r.ok) throw r.status; };
const key = v => v.id + '~' + v.t, told = new Set();
const tell = (v, code) => { const k = key(v) + code; if (!HP.api || told.has(k)) return; told.add(k); post('/seen', { v: key(v), code, me: mine }).catch(() => {}); };
// 손님 수: 누가 왔는지는 남기지 않고 하루, 나라, 들어온 곳의 합계만 센다. 주인 폰(#me)과 자동 프로그램은 뺀다
if (!HP.preview && /^#(me|you)$/.test(location.hash)) { mem.set('me', location.hash === '#me'); addEventListener('load', () => toast(mem.get('me', false) ? '이제 이 폰은 세지 않습니다' : '이제 이 폰도 셉니다')); history.replaceState({}, '', location.pathname); }
const mine = mem.get('me', false) || !!navigator.webdriver;
const hit = b => { if (HP.api && !HP.preview && !mine) fetch(HP.api + '/hit', { method: 'POST', body: JSON.stringify({ lang, ...b }), keepalive: true }).catch(() => {}); };
// 방문 기록: 한 번 들어온 것마다 어떤 화면을 열고 무엇을 누르고 몇 초 봤는지. 이름·인터넷 주소는 없다
const TR = (() => {
  const off = { e() {}, page() {}, w() {}, song() {} }; if (!HP.api || HP.preview || mem.get('me', false)) return off;
  let sid = '', vis = mem.get('vis', null); if (!vis) mem.set('vis', vis = crypto.randomUUID());
  try { sid = sessionStorage.getItem('hp_sid'); if (!sid) sessionStorage.setItem('hp_sid', sid = crypto.randomUUID()); } catch { sid = crypto.randomUUID(); }
  const q = new URLSearchParams(location.search), r = q.get('r') || q.get('utm_source'), ua = navigator.userAgent; let ref = ''; try { ref = new URL(document.referrer).host; } catch {}
  if (ref === location.host) ref = '';
  const app = /Instagram/.test(ua) ? 'instagram.com' : /FBA[NV]/.test(ua) ? 'facebook.com' : /KAKAOTALK/.test(ua) ? 'kakao' : /\bLine\//.test(ua) ? 'line.me' : /TikTok|musical_ly|Bytedance/i.test(ua) ? 'tiktok.com' : /Telegram/.test(ua) ? 't.me' : /WhatsApp/.test(ua) ? 'whatsapp.com' : '';
  const src = (r ? 'r:' + r : ref || app || (matchMedia('(display-mode:standalone)').matches ? 'app' : 'direct')).toLowerCase().slice(0, 60);
  let act = 0, since = document.hidden ? 0 : Date.now(), human = 0, t0 = Date.now(); try { t0 = +sessionStorage.getItem('hp_t0') || t0; sessionStorage.setItem('hp_t0', t0); act = +sessionStorage.getItem('hp_act') || 0; } catch {} const Q = [], W = { id: '', k: '', ti: '', s: 0, t: 0 };
  const secs = () => Math.round((act + (since ? Date.now() - since : 0)) / 1000);
  const flush = end => { if (!Q.length && !end) return; const b = JSON.stringify({ sid, vis, lang, src, h: human, wd: +!!navigator.webdriver, s: secs(), end: +!!end, ev: Q.splice(0, 40) }); try { if (navigator.sendBeacon(HP.api + '/ev', b)) return; } catch {} fetch(HP.api + '/ev', { method: 'POST', body: b, keepalive: true }).catch(() => {}); };
  const e = (k, a = '', n = 0, ti = '') => { Q.push([Math.round((Date.now() - t0) / 1000), k, String(a).slice(0, 90), Math.round(n), String(ti).slice(0, 80)]); if (Q.length >= 15) flush(); };
  const endW = () => { if (!W.id) return; if (W.t) { W.s += (Date.now() - W.t) / 1000; W.t = 0; } if (W.s >= 1) e('watch', W.k + ':' + W.id, W.s, W.ti); W.id = ''; W.s = 0; };
  const w = (st, v) => { if (!v) return; const id = v.id || ''; if (W.id && W.id !== id) endW(); if (W.t) { W.s += (Date.now() - W.t) / 1000; W.t = 0; }
    if (st === 1) { if (!W.id) { W.id = id; W.k = v.kind || 'song'; W.ti = (typeof name === 'function' ? name(v) : '') || v.t || ''; e('play', W.k + ':' + id, 0, W.ti); } W.t = Date.now(); }
    if (st === 0) endW(); };
  for (const x of ['pointerdown', 'scroll', 'keydown', 'touchstart', 'wheel']) addEventListener(x, () => { if (!human) { human = 1; e('human'); } }, { once: true, passive: true, capture: true });
  document.addEventListener('click', ev => { const a = ev.target.closest('a,button'); if (!a) return; const d = a.dataset; const g = d.go || ''; e('tap', g || (Object.keys(d)[0] ? '[' + Object.keys(d)[0] + ']' : '') || a.getAttribute('aria-label') || a.textContent.trim().slice(0, 40), 0, /^(d|music)\//.test(g) ? a.textContent.trim().replace(/\s+/g, ' ').slice(0, 70) : ''); }, true);
  document.addEventListener('visibilitychange', () => { if (document.hidden) { if (since) act += Date.now() - since; since = 0; if (W.t) { W.s += (Date.now() - W.t) / 1000; W.t = 0; } flush(); } else since = Date.now(); });
  addEventListener('pagehide', () => { endW(); e('leave', '', secs()); try { sessionStorage.setItem('hp_act', secs() * 1000); } catch {} flush(1); });
  setInterval(() => flush(), 20000);
  e('open', location.pathname.replace(/^\/(hi|id|ko)\//, '/'));
  return { e, w, page: () => { endW(); const p = location.pathname.replace(/^\/(hi|id|ko)\//, '/'), l = Q[Q.length - 1]; if (l && l[1] === 'open' && l[2] === p) return; e('page', p); }, song: (id, ti) => { endW(); W.id = id; W.k = 'song'; W.ti = ti || ''; e('play', 'song:' + id, 0, ti); W.t = Date.now(); } };
})();
const played = v => { if (!told.has(v)) { told.add(v); hit({ v }); } };
function visit() {
  const day = new Date(Date.now() + 324e5).toISOString().slice(0, 10), last = mem.get('day', ''); let tab = ''; try { tab = sessionStorage.getItem('hp_day'); sessionStorage.setItem('hp_day', day); } catch {}
  if (tab === day) return;
  const q = new URLSearchParams(location.search), r = q.get('r') || q.get('utm_source'), ua = navigator.userAgent; let ref = ''; try { ref = new URL(document.referrer).host; } catch {}
  if (ref === location.host) { if (last === day) return; ref = ''; }
  const app = /Instagram/.test(ua) ? 'instagram.com' : /FBA[NV]/.test(ua) ? 'facebook.com' : /KAKAOTALK/.test(ua) ? 'kakao' : /\bLine\//.test(ua) ? 'line.me' : /TikTok|musical_ly|Bytedance/i.test(ua) ? 'tiktok.com' : /Telegram/.test(ua) ? 't.me' : /WhatsApp/.test(ua) ? 'whatsapp.com' : '';
  hit({ src: (r ? 'r:' + r : ref || app || (matchMedia('(display-mode:standalone)').matches ? 'app' : 'direct')).toLowerCase().slice(0, 60), u: +(last !== day), f: +!last }); mem.set('day', day);
}
visit();
const hide = mem.get('hide', { at: 0, l: [] }), hid = new Set(hide.l);   // 이 나라에서 막힌 영상. 다음에 열 때 반영한다
if (HP.api && Date.now() - hide.at > 36e5) fetch(HP.api + '/hide').then(r => r.ok && r.json()).then(l => l && mem.set('hide', { at: Date.now(), l })).catch(() => {});

// 폰의 시간대로 나라를 짐작해, 유튜브가 그 나라에서 막은 영상은 처음부터 빼고 보여준다
const tz = Intl.DateTimeFormat().resolvedOptions().timeZone || '', HERE = /Kolkata|Calcutta/.test(tz) ? 'IN' : /Jakarta|Makassar|Jayapura|Pontianak/.test(tz) ? 'ID' : /Manila/.test(tz) ? 'PH' : /Seoul/.test(tz) ? 'KR' : /^(America\/(New_York|Chicago|Denver|Los_Angeles|Phoenix|Detroit|Anchorage)|Pacific\/Honolulu|US\/)/.test(tz) ? 'US' : '--';

// ---- 주소 ----
const prefix = l => HP.base + (l === 'en' ? '' : l + '/');
const url = (p, l = lang) => HP.preview ? '#' + (p.replace(/\/$/, '').replace(/\//g, '-') || 'home') : prefix(l) + p;
function read() {
  let p = HP.preview ? decodeURIComponent(location.hash.slice(1)).replace(/^(d|stars)-/, '$1/') : location.pathname.slice(prefix(lang).length);
  const [a, b] = p.replace(/\/$/, '').split('/');
  return { page: !a || a === 'home' ? 'home' : a, id: b };
}
function go(p, replace) { const u = url(p); HP.preview ? (location.hash = u.slice(1)) : (history[replace ? 'replaceState' : 'pushState']({}, '', u), show()); }

// ---- 숏폼드라마: 서버가 공식 채널을 훑어 모은 완결 묶음. 서버에서 목록을 받아 6시간 기억한다 ----
const CC = ['us', 'kr', 'cn', 'in', 'etc'];
const KEYS = [['revenge', /reveng|betray|regret|divorc|ex-|cheat|payback|avenge/i], ['reborn', /reborn|rebirth|transmigrat|second life|time travel|travels? (back|to)/i], ['sageuk', /emperor|empress|prince|princess|ancient|general|concubine|palace|dynasty/i], ['chaebol', /ceo|billionaire|millionaire|tycoon|heir|rich|boss/i], ['baby', /bab(y|ies)|twins?|kids?|child|son\b|daughter|mom|dad|pregnan/i], ['fantasy', /vampire|werewol|wolf|alpha|luna|dragon|magic|immortal|superpower|fairy/i], ['mafia', /mafia|gangster|don\b/i], ['sports', /hockey|football|boxing|coach/i], ['martial', /kung ?fu|martial|sword|war god/i], ['school', /school|campus|college|student/i], ['romance', /marri|marry|wife|husband|love|bride|fianc|wed|kiss|dat(e|ing)/i]];
const han = t => /[\u4e00-\u9fff]/.test(t);
const tidy = t => { const m = han(t) && [...t.matchAll(/[【《]([^】》]+)[】》]/g)].map(x => x[1].replace(/全集|完[结結]|FULL|[\d１-９]+\s*-\s*\d+\s*集/g, '').trim()).find(x => han(x) && x.length > 1 && x.length < 30); if (m) return m; const r = tidy2(t), k = /^(시즌\s*\d+\s*)?(몰아보기|전편|통합본)/.test(r) && (/[\[［(]([^\]］)]*[가-힣][^\]］)]*)[\]］)]/.exec(t) || [])[1]; return k ? k.trim() + (/^시즌\s*\d+/.exec(r) ? ' ' + /^시즌\s*\d+/.exec(r)[0] : '') : r; };
const tidy2 = t => t.replace(/#[^\s#]+/g, '').replace(/[【\[（(][^】\]）)]{0,40}[】\]）)]/g, '').replace(/\b(FULL MOVIE|FULL EPISODES?|FULL|ENG ?SUB|MULTI ?SUB|K-?Drama|Korean Drama|Chinese ?Drama|C-?Drama|Short ?Drama|ReelShort|DramaBox|NetShort|FlexTV|StardustTV)\b\.?/gi, '').replace(/[\p{Extended_Pictographic}\uFE0F\u200D]/gu, '').replace(/\s*[|｜]\s*(?=[|｜]|$)/g, '').replace(/\s+([!?.,])/g, '$1').replace(/\s{2,}/g, ' ').replace(/^[\s|｜:：\-–—.!,]+|[\s|｜:：\-–—,]+$/g, '').trim();
function addMini(l) {
  const have = new Set(D.map(v => v.id)), names = new Set();
  for (const [t, title, ch, cc, secs, b, up] of l) {
    const id = 'm-' + t, n = tidy(title) || title, k = n.toLowerCase().replace(/[^\p{L}\p{N}]+/gu, ''); if (have.has(id) || names.has(k) || b.includes(HERE)) continue; names.add(k);
    const h = secs / 3600 | 0, m = secs % 3600 / 60 | 0, v = { id, v: [t], list: null, t, ko: n, title: n, label: n, cast: '', y: null, z: [], en: null, len: h ? `${h}h ${m}m` : `${m}m`, kind: 'mini', cc, ch, up, h: {}, b, g: KEYS.filter(x => x[1].test(title)).map(x => x[0]).join(' ') || 'drama', paint(el, o) { paint(el, o); } };
    byId[id] = v; if (!hid.has(key(v))) D.push(v);
  }
}
let miniAt = null;
const loadMini = () => miniAt ??= (async () => { const c = mem.get('mini3', null); if (c && Date.now() - c.at < 216e5) return; if (!HP.api) return; const r = await fetch(HP.base + 'mini.json'); if (!r.ok) throw 0; const l = await r.json(); mem.set('mini3', { at: Date.now(), l }); addMini(l); const one = route?.page === 'd' && mini(byId[route.id] || {}) && !player; if (one) auto = false; if (route?.page === 'dramas' || one || (route?.page === 'd' && !$('.watch, #feed'))) show(); })().catch(() => { miniAt = null; });

// ---- 그림 ----
const thumb = (v, small) => `https://i.ytimg.com/vi/${v.t}/${small ? 'mqdefault' : 'maxresdefault'}.jpg`;
const art = v => { const k = Object.keys(HP.art); return HP.art[k[hash(v.id) % k.length]]; };
const tall = "if(this.naturalWidth<=120)this.onerror()";
const img = v => !HP.preview ? `<img alt="" loading="lazy" src="${thumb(v)}" onload="${tall}" onerror="this.onload=this.onerror=null;this.src='${thumb(v, 1)}'">` : HP.preview ? `<img alt="" src="${art(v)}">` : '';
function paint(el, b) {
  // 유튜브 썸네일로 칸을 꽉 채우고 제목을 그림 위에 굵게 쓴다. HIT과 PICK은 썸네일을 자르지 않고 제목을 아래에 쓴다
  const v = el.item, i = new Image(), h = b.step - b.gap, ratio = b.w / h, up = v.kind === 'short', flat = ratio > 1, whole = !up && /^(hit|pick)/.test(b.zone) && ratio > 1.05 && ratio < 1.9;
  i.alt = ''; i.draggable = false; el.append(i); el.classList.toggle('as', whole);
  if (!up || flat) { const t = document.createElement('p'), q = document.createElement('span'); q.textContent = name(v); t.append(q); el.append(t); }
  if (whole) i.style.height = Math.min(b.w * 9 / 16 * 1.06, h - 23) + 'px';
  if (HP.preview) { i.src = art(v); return; }
  const low = () => { i.onload = i.onerror = null; i.src = thumb(v, 1); }; i.onerror = low; i.onload = () => { if (i.naturalWidth <= 120) low(); };
  if (up) { i.style.transform = `scale(${flat ? 3.17 * Math.max(1, ratio * 9 / 16) : Math.max(1, ratio * 16 / 9)})`; if (flat) i.style.transformOrigin = '50% 40%'; }
  i.src = thumb(v);
}

// ---- 취향: 이 폰 안에만 둔다 ----
// 꼬리표(g)와 배우마다 점수를 쌓는다. 끝까지 보면 +1, 담으면 +2, 바로 넘기면 -0.5. 2점(두 번)부터 취향으로 본다
let taste = mem.get('taste', null) || {}, picks = 0;
const marks = v => [...(v.g || '').split(' ').filter(Boolean), ...(clip(v) ? [] : actors(v))];
const feel = (v, n) => { for (const k in taste) { taste[k] *= .98; if (Math.abs(taste[k]) < .1) delete taste[k]; } for (const k of marks(v)) taste[k] = Math.max(-3, Math.min(8, (taste[k] || 0) + n)); mem.set('taste', taste); };
let common = null;
const suits = v => { if (!common) { common = {}; for (const x of D) for (const k of marks(x)) common[k] = (common[k] || 0) + 1; } let n = 0; for (const k of marks(v)) { const t = taste[k] || 0; n += t >= 1.9 ? Math.min(t, 6) / Math.sqrt(1 + common[k] / 6) : t < 0 ? t / 2 : 0; } return n; };
const fresh = v => !mem.get('seen', []).slice(0, 30).includes(v.id);
// 취향에 맞는 것과 우리 추천을 하나씩 번갈아 놓는다(맞춤은 많아야 절반). 같은 종류는 이어서 두 개까지만
function blend(l) {
  const rest = [...l], like = l.filter(v => suits(v) > .4 && fresh(v)).map(v => [suits(v) * (.6 + Math.random() * .8), v]).sort((a, b) => b[0] - a[0]).map(a => a[1]), out = [], type = v => (v.g || '').split(' ')[0];
  const take = (from, i) => { const v = from.splice(i, 1)[0], o = from === rest ? like : rest, j = o.indexOf(v); if (j >= 0) o.splice(j, 1); out.push(v); };
  while (rest.length) {
    const a = out.at(-1), b = out.at(-2), full = a && b && type(a) === type(b) ? type(a) : 0, from = out.length % 2 && like.length ? like : rest;
    const own = from === rest ? rest.findIndex(v => type(v) !== full && !like.includes(v)) : -1, i = own >= 0 ? own : from.findIndex(v => type(v) !== full);
    if (i >= 0) take(from, i); else take(rest, Math.max(0, rest.findIndex(v => type(v) !== full)));
  }
  return out;
}
// 첫 화면의 PICK: 취향에 맞는 것 하나. 다섯 번에 한 번은 전혀 다른 것을 섞는다
const prefer = (l, used) => { const c = [...new Set(l)].filter(v => !used.has(v.id) && fresh(v) && suits(v) > .4).sort((a, b) => suits(b) - suits(a)).slice(0, 8); return !c.length || ++picks % 5 === 0 ? null : c[Math.random() * c.length | 0]; };
// 얼마나 봤나: 실제로 재생된 시간만 잰다
let eye = null;
const judge = () => { const w = eye; eye = null; if (!w) return; const part = w.d ? w.sec / w.d : 0; if (clip(w.v) ? part >= .6 || w.sec >= 60 : w.sec >= 180) feel(w.v, 1); else if (clip(w.v) && w.sec >= .5 && w.sec < 3) feel(w.v, -.5); };
const watch = v => { if (eye?.v === v) return; judge(); eye = { v, sec: 0, d: 0 }; };
setInterval(() => { if (eye && player?.getPlayerState?.() === 1) { eye.sec += .25; eye.d = player.getDuration() || 0; } }, 250);
addEventListener('pagehide', () => { const w = eye; judge(); if (w) eye = null; });

// ---- 재생 ----
const script = src => script[src] ??= new Promise((ok, no) => { const s = document.createElement('script'); s.src = src; s.onload = ok; s.onerror = no; document.head.append(s); });
async function api() { if (window.YT?.Player) return; const r = new Promise(ok => { window.onYouTubeIframeAPIReady = ok; }); await script('https://www.youtube.com/iframe_api'); if (!window.YT?.Player) await r; }
const watchUrl = (v, n = 0) => v.list ? `https://www.youtube.com/playlist?list=${v.list}` : `https://www.youtube.com/watch?v=${v.v[n]}`;
// 크게 보기: 가로 영상을 옆으로 눕혀 폰 화면을 꽉 채운다. 버튼은 영상 밖 빈 줄에 둔다(재생기를 가리지 않는다)
const phone = () => matchMedia('(pointer:coarse) and (max-width:1000px)').matches;
const upright = v => !!v && (v.kind === 'short' || !!v.up), standing = () => upright(byId[route?.id]) || (/^(music|my)$/.test(route?.page) && !!mq[mi]?.[6]);   // 지금 트는 것이 세로로 찍은 것인가
// 늘 폰을 세운 채로 시작한다(tall). 세로 영상은 꽉 차고, 가로 영상은 폭을 꽉 채운다. 버튼을 눌렀을 때만 눕힌다(side)
let fit = 'tall', opening = false, anew = true;
// 새로 열면 늘 꽉 차게 시작한다. 축소한 것은 그 화면에 있는 동안만 이어진다
const start1 = up => { opening = true; if (!anew) return size(); anew = false; fit = 'tall'; size(); };
const small = '<svg class="i" viewBox="0 0 24 24"><path d="M9 4v5H4M15 4v5h5M9 20v-5H4M15 20v-5h5"/></svg>', large = '<svg class="i" viewBox="0 0 24 24"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>';
// 시간 줄: 유튜브 것은 두 번 눌러야 해서, 영상 밖에 한 번만 누르면 바로 가는 줄을 따로 둔다
const line = '<div class="seek" role="slider" aria-label="0:00"><i>0:00</i><span class="ln"><u></u></span><i></i></div>';
const clock = t => { t = Math.max(0, t | 0); const h = t / 3600 | 0, m = (t % 3600) / 60 | 0, x = String(t % 60).padStart(2, '0'); return h ? `${h}:${String(m).padStart(2, '0')}:${x}` : `${m}:${x}`; };
let pull = null, hold = 0;
const span = () => player?.getDuration?.() || 0;
function tick(f) {
  const d = span(); if (!d || (f == null && (pull || Date.now() < hold))) return;
  f ??= player.getCurrentTime() / d;
  for (const e of [feed ? feed.el.querySelectorAll('.sl')[feed.at]?.querySelector('.seek') : $('.watch > .seek'), $('.bar .seek')]) if (e) {
    e.style.setProperty('--f', Math.min(1, f)); const [a, b] = e.querySelectorAll('i'); a.textContent = clock(f * d); b.textContent = clock(d); e.setAttribute('aria-label', clock(f * d));
  }
}
setInterval(tick, 250, null);
const spot = e => { const q = pull.getBoundingClientRect(), ax = getComputedStyle(pull).getPropertyValue('--ax').trim(), f = ax === 'y' ? (e.clientY - q.top) / q.height : (e.clientX - q.left) / q.width; return Math.max(0, Math.min(1, ax === 'rx' ? 1 - f : f)); };
const jump = f => { hold = Date.now() + 900; tick(f); player.seekTo(Math.min(f * span(), span() - 0.5), true); player.playVideo?.(); };
document.addEventListener('pointerdown', e => {
  const k = e.target.closest?.('.seek'); if (!k || e.button) return; e.preventDefault();
  if (!span()) { if (!player) feed ? feed.play() : play(byId[route.id]); return; }
  pull = k.querySelector('.ln'); try { k.setPointerCapture(e.pointerId); } catch {} pull.last = spot(e); pull.moved = false; jump(pull.last);
});
document.addEventListener('pointermove', e => { if (!pull) return; const f = spot(e); if (Math.abs(f - pull.last) > .005) { pull.last = f; pull.moved = true; tick(f); } });
for (const n of ['pointerup', 'pointercancel']) document.addEventListener(n, () => { if (!pull) return; const p = pull; pull = null; if (p.moved && span()) jump(p.last); });
const bar = more => `<div class="bar"><button data-size aria-label="${T.smaller}">${small}<span>${T.smaller}</span></button>${line}${more ? `<button data-after aria-label="${T.next}"><svg class="i" viewBox="0 0 24 24"><path d="M6 5l8 7-8 7zM18 5v14"/></svg><span>${T.after}</span></button>` : ''}</div>`;
const size = () => {
  const e = $('.fp') || $('.box') || $('.mp'), up = standing(), on = phone() && (!!player || opening), tall = on && up && fit === 'tall' && !feed;
  $('#app').classList.toggle('fit', !!feed && phone() && fit !== 'small');
  if (!e) return; e.classList.toggle('big', tall || (on && !up && fit === 'side')); e.classList.toggle('v', tall);
};
const setFit = f => { fit = f; size(); if (feed) { feed.el.scrollTop = feed.at * feed.el.clientHeight; feed.place(); } };
/* 크게: 폰 화면 전체를 쓰고 옆으로 눕힌다. 안 되는 폰(아이폰 등)은 화면 안에서 영상만 눕힌다 */
const full = async on => {
  if (!phone()) return;
  try {
    if (!on) { if (document.fullscreenElement) await document.exitFullscreen(); return; }
    await document.documentElement.requestFullscreen({ navigationUI: 'hide' }); await screen.orientation.lock(standing() ? 'portrait' : 'landscape');
  } catch {}
};
document.addEventListener('fullscreenchange', () => { if (!document.fullscreenElement && phone() && fit === 'side') setFit('tall'); });
matchMedia('(orientation:landscape)').addEventListener('change', e => { if (e.matches && player && !standing()) setFit('side'); else size(); });   // 폰을 옆으로 돌리면 저절로 크게
const grow = v => phone() ? `<button class="bt on" data-size>${upright(v) ? T.tallfit : T.sidefit}</button>` : '';
function stop() { opening = false; judge(); clearInterval(timer); feed?.ro.disconnect(); feed = null; try { player?.destroy(); } catch {} player = null; }
async function play(v, n = 0) {
  const box = $('.box'); if (!box) return; stop(); watch(v);
  saw(v);
  box.classList.remove('big'); box.innerHTML = '<div></div>' + bar(); document.querySelectorAll('[data-part]').forEach(b => b.setAttribute('aria-pressed', b.dataset.part == n)); const pl = $('.parts'), pb = pl?.children[n]; if (pb) pl.scrollLeft = pb.offsetLeft - pl.clientWidth / 3; start1(upright(v));
  const at = mem.get('at_' + v.id, null);
  const fail = e => { stop(); opening = false; box.classList.remove('big', 'v'); if (route.id !== v.id) return; if ([100, 101, 150].includes(e?.data)) { bad.add(v.id); mem.set('bad', [...bad]); if (first) tell(v, e.data); } box.innerHTML = `<div class="fail"><strong>${T.fail}</strong><button class="bt on" data-next>${T.next}</button><a class="bt" target="_blank" rel="noopener" href="${watchUrl(v, n)}">${T.yt}</a></div>`; };
  const first = !n && !at?.n;                                  // 대표 영상만 기록한다
  const vars = { autoplay: 1, playsinline: 1, fs: phone() ? 0 : 1, rel: 0, hl: lang, cc_lang_pref: lang, origin: location.origin };
  if (v.list) Object.assign(vars, { listType: 'playlist', list: v.list, ...(v.v.length && !at?.n ? {} : { index: at?.n || 0 }) });
  if (at && (v.list || at.n === n)) vars.start = Math.floor(at.s);
  try { await api(); } catch { return fail(); }
  if (route.id !== v.id || !box.isConnected) return;
  player = new YT.Player(box.firstChild, { width: '100%', height: '100%', ...(v.list && (!v.v.length || at?.n) ? {} : { videoId: v.v[n] }), playerVars: vars, events: {
    onStateChange: e => { TR.w(e.data, v);
      clearInterval(timer);
      const i = v.list ? Math.max(0, player.getPlaylistIndex?.() ?? 0) : n;
      if (e.data === 1) timer = setInterval(() => { const s = player.getCurrentTime(), d = player.getDuration(); if (first && s > 3) tell(v, 0); if (d > 600) mem.set('at_' + v.id, s / d > .95 ? null : { n: i, s }); }, 5000);
      if (e.data === 0) { if (v.list) { if (i >= (player.getPlaylist()?.length || 1) - 1) go('d/' + near(v)[0].id + '/'); } else if (n + 1 < v.v.length) play(v, n + 1); else go('d/' + near(v)[0].id + '/'); }
    },
    onReady: size,
    onError: fail,                                             // 100 지워짐, 101과 150 다른 사이트 재생 금지
    onAutoplayBlocked: () => { player.mute(); player.playVideo(); }
  } });
}
// 비슷한 영상: 같은 배우, 같은 종류, 비슷한 때
const near = v => { if (clip(v)) { const l = list(v.kind), i = l.indexOf(v), r = [...l.slice(i + 1), ...l.slice(0, i)].filter(x => !bad.has(x.id)); return r.length ? r : list('drama'); } if (film(v)) return shuffle(list('film').filter(x => x !== v && x.cc === v.cc && !bad.has(x.id))).concat(shuffle(list('film').filter(x => x.cc !== v.cc && !bad.has(x.id)))); return like(v); };
const like = v => mini(v) ? list('mini').filter(x => x !== v && !bad.has(x.id) && x.cc === v.cc).map(x => [marks(x).filter(k => marks(v).includes(k)).length + Math.random(), x]).sort((a, b) => b[0] - a[0]).map(a => a[1]) : list('drama').filter(x => x !== v && !bad.has(x.id)).map(x => [actors(x).filter(a => actors(v).includes(a)).length * 5 + x.z.filter(z => v.z.includes(z)).length * 2 + (x.kind === v.kind) * 2 - Math.abs((x.y || 2018) - (v.y || 2018)) / 5, x]).sort((a, b) => b[0] - a[0]).map(a => a[1]);

// ---- 위로 올려 넘겨 보기 (쇼츠, 동영상, 단편 드라마) ----
// 재생기는 하나만 두고 멈춘 칸으로 옮긴다. 재생기 위에는 아무것도 덮지 않는다(유튜브 규칙)
const brief = v => !clip(v) && !v.list && v.v.length === 1 && v.z.includes('short');
const flows = v => !!v && !HP.preview && (clip(v) || brief(v));
let feed = null;
const shuffle = a => { a = [...a]; for (let i = a.length; i-- > 1;) { const j = Math.random() * (i + 1) | 0; [a[i], a[j]] = [a[j], a[i]]; } return a; };
const slide = v => { const saved = mem.get('save', []).includes(v.id);
  return `<section class="sl ${v.kind === 'short' ? 'up' : 'wide'}"><div class="st"><div class="fb"><img alt="" loading="lazy" src="${thumb(v)}" onload="${tall}" onerror="this.onload=this.onerror=null;this.src='${thumb(v, 1)}'"><button class="go" data-play aria-label="${T.play}">${icon}</button></div></div>${line}
<div class="in"><div><h1>${esc(name(v))}</h1>${v.h[lang] ? `<p class="say">${esc(v.h[lang])}</p>` : ''}<p class="meta">${[clip(v) ? '' : v.y, len(v), esc(v.ch)].filter(Boolean).join(' · ')}</p></div>${subBtn()}</div>
<div class="side"><a href="${url('search/')}" data-go="search/"><svg class="i" viewBox="0 0 24 24"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L21 21"/></svg><span>${T.search}</span></a><button data-save aria-pressed="${saved}"><svg class="i" viewBox="0 0 24 24"><path d="M6 3h12v18l-6-4.500L6 21z"/></svg><span>${saved ? T.saved : T.save}</span></button><button data-share><svg class="i" viewBox="0 0 24 24"><path d="M4 12v7h16v-7M12 15V3M8 7l4-4 4 4"/></svg><span>${T.share}</span></button><a target="_blank" rel="noopener" href="${watchUrl(v)}"><svg class="i" viewBox="0 0 24 24"><rect x="2.500" y="5" width="19" height="14" rx="4"/><path d="M10 9v6l5-3z"/></svg><span>YouTube</span></a>${!phone() || v.kind !== 'short' ? '' : `<button data-after class="nx"><svg class="i" viewBox="0 0 24 24"><path d="M5 8l7 7 7-7M5 18h14"/></svg><span>${T.after}</span></button>`}${!phone() ? '' : v.kind === 'short' ? `<button data-size class="sz">${small}${large}<span class="s1">${T.smaller}</span><span class="s2">${T.bigger}</span></button>` : `<button data-size>${large}<span>${T.sidefit}</span></button>`}</div></section>`; };
function makeFeed(v, begin) {
  const el = $('#feed'), pool = () => list(clip(v) ? v.kind : 'drama').filter(x => flows(x) && !bad.has(x.id)), items = [];
  const add = l => { items.push(...l); el.insertAdjacentHTML('beforeend', l.map(slide).join('')); };
  const me = { el, at: -1 }, holder = document.createElement('div'); holder.className = 'fp'; holder.hidden = true; el.append(holder);
  // 여섯 개씩 고른다. 보는 동안 생긴 취향이 바로 다음 묶음에 들어간다
  const more = () => { const all = pool(), n = Math.max(1, all.length - 2), gone = new Set(items.slice(-n)), l = all.filter(x => !gone.has(x)); add(blend(shuffle(l.length ? l : all)).slice(0, 6)); };
  let t = 0, p = null, ready = false;
  const place = () => { const b = el.querySelectorAll('.sl')[me.at]?.querySelector('.fb'); if (!b) return; const r = b.getBoundingClientRect(), o = el.getBoundingClientRect(); holder.style.cssText = `left:${r.left - o.left}px;top:${r.top - o.top + el.scrollTop}px;width:${r.width}px;height:${r.height}px`; };
  const next = () => el.children[me.at + 2]?.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' });
  const load = async () => {
    const x = items[me.at], s = mem.get('at_' + x.id, null), o = { videoId: x.v[0], startSeconds: Math.floor(s?.s || 0) };
    clearInterval(timer); watch(x); saw(x); place(); holder.hidden = false;
    if (p) return ready && p.loadVideoById(o);
    holder.innerHTML = '<div></div>' + (v.kind === 'short' ? '' : bar(1)); p = {}; start1(upright(x));
    try { await api(); } catch { p = null; holder.hidden = true; return toast(T.neterr); }
    if (feed !== me) return;
    const y = items[me.at];
    player = p = new YT.Player(holder.firstChild, { width: '100%', height: '100%', videoId: y.v[0], playerVars: { autoplay: 1, playsinline: 1, fs: phone() ? 0 : 1, rel: 0, hl: lang, cc_lang_pref: lang, origin: location.origin, start: Math.floor(mem.get('at_' + y.id, null)?.s || 0) }, events: {
      onReady: () => { ready = true; size(); if (items[me.at] !== y) load(); },
      onStateChange: e => { clearInterval(timer); const c = items[me.at]; TR.w(e.data, c);
        if (e.data === 1) timer = setInterval(() => { const s = player.getCurrentTime(), d = player.getDuration(); if (s > 3) tell(c, 0); if (d > 600) mem.set('at_' + c.id, s / d > .95 ? null : { n: 0, s }); }, 4000);
        if (e.data === 0) next(); },
      onError: e => { const c = items[me.at]; if ([100, 101, 150].includes(e.data)) { bad.add(c.id); mem.set('bad', [...bad]); tell(c, e.data); } next(); },
      onAutoplayBlocked: () => { player.mute(); player.playVideo(); }
    } });
  };
  const settle = () => {
    const i = Math.round(el.scrollTop / el.clientHeight); if (feed !== me || i === me.at || !items[i]) return;
    me.at = i; const x = items[i]; route.id = x.id; document.title = `${name(x)} | HitPick`; history.replaceState({}, '', url('d/' + x.id + '/'));
    if (i >= items.length - 3) more();
    if (begin) load();
  };
  el.addEventListener('scroll', () => { clearTimeout(t); t = setTimeout(settle, 110); }, { passive: true });
  me.play = () => { begin = true; load(); }; me.next = next; me.place = place;
  me.ro = new ResizeObserver(() => { if (me.at < 0) return; el.scrollTop = me.at * el.clientHeight; place(); }); me.ro.observe(el);
  feed = me; size(); add([v]); more(); settle(); el.focus({ preventScroll: true });
}

// ---- 화면 ----
// 음악. 유명한 노래는 유튜브 공식 영상, 형님 노래는 사운드클라우드 공식 재생기로 튼다. 한 곡이 끝나면 다음 곡으로 넘어간다
const SONGS = [['Love Will Never Cease', 2436133992], ['Your Fragrance (2)', 2437324158], ['My First Love', 2436664770], ['Until the Dawn', 2436672033], ['Echoes of You', 2436656316], ['Toward My Inner Dream (K-pop)', 2436163599], ['The Girl Who Makes My Heart Beat (K-pop)', 2436156540], ['Scent of You (K-pop)', 2436153090], ['My Dream Will Never Be Broken', 2438671644], ['Your Fragrance', 2437323825]];
/* 열 곡을 플레이어 하나에 담는다: 곡마다 플레이어를 새로 열면 폰이 다음 곡 자동재생을 막는다 */
const SC_URL = 'https://w.soundcloud.com/player/?url=https%3A%2F%2Fsoundcloud.com%2Fihtnlbes1wvp&visual=true&color=%239a8bff&hide_related=true&show_comments=false&show_reposts=false&start_track=9';
// 곡 한 줄: [번호, 제목, 가수, AI 노래면 1, 영상이면 1]. 번호가 숫자면 형님 노래(사운드클라우드)
const OURS = SONGS.map(([n, i]) => [i, n, 'Choi Seven', 1, 0]), mine1 = r => typeof r[0] === 'number';
const SING = ['so', 'en', 'ko', 'in', 'cn'], SINGN = { so: 'Sohyang', en: 'English', ko: '한국', in: 'India', cn: '中国' };
let songs = null, songsAt = null, mz = mem.get('mz', { k: 'v', v: 'so', a: 'en' }), mq = [], mi = -1, myt = null, mytOk = false, scW = null, scIds = null, scWant = 0, songOn = 0;
const loadSongs = () => songsAt ??= fetch(HP.base + 'music.json').then(r => { if (!r.ok) throw 0; return r.json(); }).then(d => { songs = d; }).catch(e => { songsAt = null; throw e; });
const tune = r => ({ id: 'y-' + r[0], t: r[0], kind: 'song' });
// 형님 노래는 20위 안에 한 곡 걸러 하나씩 들어간다
const singList = () => { if (!songs) return []; const l = (songs[mz.k][mz[mz.k]] || []).filter(r => !bad.has('y-' + r[0]) && !hid.has(key(tune(r))) && !r[5]?.includes(HERE)); if (mz.k === 'v' && mz.v !== 'so') { const r = [...l]; OURS.forEach((o, i) => r.splice(Math.min(r.length, AT[i] ?? r.length), 0, o)); return r; } return mz.k === 'a' && /en|ko/.test(mz.a) ? [...OURS.flatMap((o, i) => [o, l[i]]).filter(Boolean), ...l.slice(OURS.length)] : l; };
const AT = [3, 11, 24, 45, 80, 130, 200, 300, 420, 560];   // 형님 노래: 뮤직비디오 칸마다 위·중간·아래에 골고루
// 노래마다 자기 주소가 있다(music/번호/). 그 주소로 들어오면 그 노래가 맨 위에 온다
let oneSong = '';
const sid = r => mine1(r) ? 'sc' + r[0] : r[0], firstSong = l => { const i = l.findIndex(x => sid(x) === route.id); return i > 0 ? [l[i], ...l.slice(0, i), ...l.slice(i + 1)] : l; };
const seekSong = () => { const id = route.id; if (!id || !songs || oneSong === id) return; oneSong = id; if (id.startsWith('sc')) { mz = { ...mz, k: 'a', a: 'en' }; return; } for (const k of ['v', 'a']) for (const c in songs[k]) if (songs[k][c].some(x => x[0] === id)) { mz = { ...mz, k, [k]: c }; return; } };
const kept = r => mem.get('msave', []).some(x => x[0] === r[0]), mark2 = '<svg class="i" viewBox="0 0 24 24"><path d="M6 3h12v18l-6-4.500L6 21z"/></svg>';
const keepBtn = (i, on) => `<button class="kp" data-keep="${i}" aria-pressed="${on}" aria-label="${T.save}">${mark2}</button>`;
const songPic = r => mine1(r) ? `${HP.base}icon-512.png` : `https://i.ytimg.com/vi/${r[0]}/hqdefault.jpg`;
const songRow = (r, i) => `<li><button class="tn" data-tune="${i}" aria-pressed="false"><span class="pic"><img alt="" loading="lazy" src="${songPic(r)}"></span><span><b>${r[3] ? '<em>AI</em>' : ''}${esc(r[1])}</b><small>${esc(r[2])}</small></span></button>${keepBtn(i, kept(r))}</li>`;
const songBox = () => `<div class="mpw"><div class="mp" data-on=""><div class="my"><div></div></div>${bar(1)}<iframe class="sc" title="SoundCloud" allow="autoplay" src="${SC_URL}"></iframe><button class="go" data-tune="0" aria-label="${T.play}">${icon}</button></div><div class="mr"><b></b><button class="bt" data-nextsong>${T.after}</button>${phone() ? `<button class="bt on" data-size>${T.sidefit}</button>` : ''}</div></div>`;
const songUl = (l, wide) => `<ol class="${wide ? 'mv' : 'ms'}">${l.map(songRow).join('')}</ol>`;
function musicIn(l) {                                          // 목록을 새로 걸 때: 틀고 있던 곡은 그대로 두고 표시만 다시
  const cur = mq[mi]; mq = l; mi = cur ? l.findIndex(x => x[0] === cur[0]) : -1; markSong();
  const b = $('.mp'); if (b && !b.dataset.on && l[0]) b.style.backgroundImage = `url("${songPic(l[0])}")`;
}
const markSong = () => document.querySelectorAll('.tn').forEach(b => b.setAttribute('aria-pressed', b.dataset.tune == mi));
const songEnd = () => { clearInterval(timer); songOn++; try { myt?.destroy(); } catch {} myt = null; mytOk = false; scW = null; scIds = null; mi = -1; };
const nextSong = () => { if (mq.length) song((mi + 1) % mq.length); };
async function song(i, tap) {
  const r = mq[i], b = $('.mp'), my = ++songOn; if (!r || !b) return; mi = i; markSong(); size(); $('.mpw').classList.add('go1'); $('.mr b').textContent = r[1]; $('.mr').classList.toggle('sc1', mine1(r)); clearInterval(timer); const live = () => my === songOn && b.isConnected;
  mem.set('mseen', [r, ...mem.get('mseen', []).filter(x => x[0] !== r[0])].slice(0, 100));
  if (mine1(r)) { b.dataset.on = 'sc'; try { myt?.pauseVideo?.(); } catch {} scWant = r[0]; return scGo(); }
  b.dataset.on = 'yt'; scWant = 0; if (tap) { if (!r[4]) setFit('tall'); else { anew = true; start1(false); } } try { scW?.pause(); } catch {}
  if (myt) { if (mytOk) myt.loadVideoById(r[0]); return; }
  try { await api(); } catch { opening = false; size(); return toast(T.neterr); }
  if (!live()) return;
  const now = () => mq[mi];
  player = myt = new YT.Player(b.querySelector('.my>div'), { width: '100%', height: '100%', videoId: r[0], playerVars: { autoplay: 1, playsinline: 1, fs: phone() ? 0 : 1, rel: 0, hl: lang, origin: location.origin }, events: {
    onReady: () => { mytOk = true; size(); const n = now(); if (n && !mine1(n) && n[0] !== r[0]) myt.loadVideoById(n[0]); },
    onStateChange: e => { { const n = now(); if (n) TR.w(e.data, tune(n)); } clearInterval(timer); if (e.data === 1) timer = setInterval(() => { const n = now(); if (n && !mine1(n) && myt.getCurrentTime() > 3) tell(tune(n), 0); }, 4000); if (e.data === 0) nextSong(); },
    onError: e => { const n = now(); if (!n || mine1(n)) return; if ([100, 101, 150].includes(e.data)) { const v = tune(n); bad.add(v.id); mem.set('bad', [...bad]); tell(v, e.data); } nextSong(); },
    onAutoplayBlocked: () => { myt.mute(); myt.playVideo(); }
  } });
}
const scGo = () => { if (!scWant || !scIds) return; const at = scIds.indexOf(scWant); if (at >= 0) scW.skip(at); };
async function songReady() {
  const f = $('.sc'); if (!f || HP.preview) return;
  try {
    await script('https://w.soundcloud.com/player/api.js');
    const w = scW = SC.Widget(f), E = SC.Widget.Events, live = () => f.isConnected && scW === w;
    const ids = () => w.getSounds(l => { if (!live() || !l?.length) return; scIds = l.map(x => x.id); scGo(); });
    w.bind(E.READY, ids); ids();
    w.bind(E.FINISH, () => { if (live() && scWant) nextSong(); });
    w.bind(E.PLAY, () => w.getCurrentSound(s => { if (!live() || !s) return; if (!scWant) return w.pause(); if (s.id !== scWant) return; played('song~' + s.id); TR.song(String(s.id), s.title); }));
  } catch {}
}
const musicTabs = () => `<div class="two"><button data-mk="v" aria-pressed="${mz.k === 'v'}">${T.mv}</button><button data-mk="a" aria-pressed="${mz.k === 'a'}">${T.ma}</button></div><div class="five">${SING.slice(mz.k === 'a' ? 1 : 0).map(c => `<button data-mt="${c}" aria-pressed="${mz[mz.k] === c}">${SINGN[c]}</button>`).join('')}</div>`;
function musicDraw() {
  const b = $('#mus'); if (!b) return; seekSong(); const l = firstSong(singList());
  b.innerHTML = musicTabs() + (songs ? songUl(l, mz.k === 'v') : '<p class="meta">…</p>'); musicIn(l);
  if (!songs) loadSongs().then(() => route.page === 'music' && musicDraw(), () => { const m = b.querySelector('.meta'); if (m) m.textContent = T.neterr; });
}
// ---- 최근 본 방과 내 방 ----
const ROOMS = ['drama', 'mini', 'video', 'short', 'music'], sortOf = v => clip(v) || mini(v) ? v.kind : 'drama';
let rm = mem.get('rm', { r: 'seen', k: 'drama' });
const roomCard = v => card(v).replace('</li>', `<button class="kp" data-save="${v.id}" aria-pressed="${mem.get('save', []).includes(v.id)}" aria-label="${T.save}">${mark2}</button></li>`);
function roomDraw() {
  const b = $('#room'); if (!b) return; const ids = mem.get(rm.r, []), of = k => k === 'music' ? mem.get(rm.r === 'seen' ? 'mseen' : 'msave', []) : ids.map(i => byId[i]).filter(v => v && sortOf(v) === k), l = of(rm.k), music = rm.k === 'music';
  const none = `<p class="hook">${rm.r === 'seen' ? T.noseen : T.empty}</p>`;
  songEnd(); b.innerHTML = `<div class="two"><button data-rr="seen" aria-pressed="${rm.r === 'seen'}">${T.recent}</button><button data-rr="save" aria-pressed="${rm.r === 'save'}">${T.my}</button></div><div class="five">${ROOMS.map(k => `<button data-rk="${k}" aria-pressed="${k === rm.k}">${T[k]}</button>`).join('')}</div>${!l.length ? none : music ? songBox() + songUl(l) : `<ul class="grid${rm.k === 'short' ? ' tall' : ''}">${l.map(roomCard).join('')}</ul>`}`;
  if (music && l.length) { musicIn([...l]); songReady(); }
}
// 최근 본 것은 종류마다 100개까지 남긴다
const saw = v => { const k = sortOf(v); let n = 0; mem.set('seen', [v.id, ...mem.get('seen', []).filter(x => x !== v.id)].filter(i => { const x = byId[i]; return !x || sortOf(x) !== k || ++n <= 100; }).slice(0, 600)); };
const GAMES = [['iron-tide', 'IRON TIDE'], ['sky-drop-bombs', 'SKY DROP BOMBS']];   // 형님이 만든 게임. GamePix에서 열린다
const card = v => `<li><a href="${url('d/' + v.id + '/')}" data-go="d/${v.id}/"><span class="pic">${img(v)}</span><b>${esc(name(v))}</b><small>${(film(v) ? [v.len, esc(v.by)] : mini(v) ? [v.len, esc(v.ch.trim())] : [v.y || '', kind(v)]).filter(Boolean).join(' · ')}</small></a></li>`;
const grid = l => `<ul class="grid${l.length && l.every(v => v.kind === 'short') ? ' tall' : ''}">${l.map(card).join('')}</ul>`;
let cc = mem.get('cc', 'us'), lastCc = cc === 'tv' || cc === 'film' ? 'us' : cc;
// 영화: 나라마다 나눈다. 보는 사람 나라 것부터 보여준다
const FC = ['in', 'ph', 'kr', 'us']; let fc = mem.get('fc', 0) || { PH: 'ph', KR: 'kr' }[HERE] || 'in';
let hubbed = 0;
const shelf = () => cc === 'film' ? list('film').filter(v => v.cc === fc && !bad.has(v.id)) : cc === 'tv' ? list('drama').sort((a, b) => name(a).localeCompare(name(b), lang)) : list('mini').filter(v => v.cc === cc && !bad.has(v.id));   // 서버가 조회수·좋아요 점수 순으로 준다
const pickFc = c => { fc = c; mem.set('fc', c); pickCc('film'); };
const pickCc = c => { cc = c; if (CC.includes(c)) lastCc = c; mem.set('cc', c); $('#view').innerHTML = pages.dramas(); $('#view').scrollTop = 0; };
const search = k => `<input id="q" data-k="${k}" type="search" placeholder="${k === 'drama' ? T.find : T.find2}" aria-label="${T.search}" autocomplete="off">`;
const starRow = () => `<div class="row"><a class="bt neon" href="${url('stars/')}" data-go="stars/">${T.stars}</a>${stars().slice(0, 12).map(a => `<a class="bt" href="${url('stars/' + slug(a) + '/')}" data-go="stars/${slug(a)}/">${esc(a)}</a>`).join('')}</div>`;
const find = (k, l) => `${search(k)}<div id="found">${l.length ? grid(l) : `<p class="hook">${T.soon}</p>`}</div>`;
const icon = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="11"/><path d="M9.5 7.5v9l7-4.5z"/></svg>';
const people = () => { const m = new Map(); for (const v of D) for (const a of actors(v)) m.set(a, [...(m.get(a) || []), v]); return m; };
// 해외에서 많이 알려진 배우부터. 앞쪽은 2026년과 2025년 해외한류실태조사, 나머지는 해외 흥행작을 보고 정했다
const FAME = 'Lee Min-ho,Song Hye-kyo,IU,Hyun Bin,Gong Yoo,Bae Yong-joon,Song Joong-ki,Park Seo-jun,Ji Chang-wook,Lee Jong-suk,Namkoong Min,Park Bo-gum,Kim Soo-hyun,Won Bin,Lee Dong-wook,Lee Byung-hun,Park Shin-hye,Kim Ji-won,Lee Young-ae,Im Yoon-ah,Lee Jun-ho,Kim Seon-ho,Kim Woo-bin,Park Min-young,So Ji-sub,Do Kyung-soo,Yim Si-wan,Bae Doona,Choi Ji-woo,Ha Ji-won,Gong Hyo-jin,Shin Hye-sun,Kim You-jung,Kim So-hyun,Yeo Jin-goo,Park Hyung-sik,Ok Taec-yeon,Lee Seung-gi,Yoo Seung-ho,Jang Hyuk,Joo Won,Han Hyo-joo,Jang Na-ra,Park Eun-bin,Seo Kang-joon,Yoo Ah-in,Kim Tae-hee,Moon Chae-won'.split(',');
const rank = n => { const i = FAME.indexOf(n); return i < 0 ? 999 : i; }, famed = m => [...m].sort((a, b) => rank(a[0]) - rank(b[0]) || b[1].length - a[1].length || a[0].localeCompare(b[0]));
const stars = () => famed(people()).map(a => a[0]);
const subBtn = () => HP.api ? `<button class="bt ${mem.get('sub', 0) ? '' : 'neon'}" data-sub>${mem.get('sub', 0) ? T.subscribed : T.subscribe}</button>` : '';
const pages = {
  d(id) {
    const v = byId[id]; if (!v) return id?.startsWith('m-') && miniAt && !mem.get('mini3', null) ? '<div class="pad"></div>' : pages.dramas();
    if (flows(v)) return '<div id="feed" tabindex="0"></div>';
    const saved = mem.get('save', []).includes(id), poster = HP.preview ? `<img alt="" src="${art(v)}">` : `<img alt="" src="${thumb(v, 1)}">`;
    const start = HP.preview ? `<a class="go" target="_blank" rel="noopener" href="${watchUrl(v)}">${icon}<span>${T.noplay}</span></a>` : `<button class="go" data-play aria-label="${T.play}">${icon}</button>`;
    return `<article class="watch"><div class="box${upright(v) ? ' tall' : ''}">${poster}${start}</div>${HP.preview ? '' : line}<div class="pad"><h1>${esc(name(v))}</h1>${v.h[lang] ? `<p class="hook">${esc(v.h[lang])}</p>` : ''}
<p class="meta">${[lang === 'ko' ? v.title : v.ko, v.y, len(v), kind(v), [T.kr, T.sub, T.sub2, T.dub][v.en]].filter((x, i, a) => x && x !== name(v)).map(esc).join(' · ')}</p>
${actors(v).length ? `<p class="meta">${T.with} ${actors(v).map(a => `<a href="${url('stars/' + slug(a) + '/')}" data-go="stars/${slug(a)}/">${esc(a)}</a>`).join(', ')}</p>` : ''}
${v.by ? `<p class="meta">${esc(v.by)}</p>` : ''}<p class="meta">YouTube · ${esc(v.ch)}</p>
<div class="act">${grow(v)}${subBtn()}${!HP.preview && v.v.length > 1 && v.v.length < 8 ? v.v.map((_, i) => `<button class="bt" data-part="${i}" aria-pressed="false">${T.part} ${i + 1}${lang === 'ko' ? '부' : ''}</button>`).join('') : ''}<button class="bt" data-save aria-pressed="${saved}">${saved ? T.saved : T.save}</button><button class="bt" data-share>${T.share}</button><a class="bt" target="_blank" rel="noopener" href="${watchUrl(v)}">${T.yt}</a></div>${!HP.preview && v.v.length > 7 ? `<div class="row parts">${v.v.map((_, i) => `<button class="bt" data-part="${i}" aria-pressed="false">${T.part} ${i + 1}${lang === 'ko' ? '부' : ''}</button>`).join('')}</div>` : ''}
<h2>${T.more}</h2>${grid(near(v).slice(0, 12))}</div></article>`;
  },
  dramas(at) {
    const go1 = { western: 'us', korea: 'kr', china: 'cn', india: 'in', world: 'etc' }[at]; if (go1 && !hubbed) { cc = go1; hubbed = 1; }   // 나라별 주소로 들어오면 그 나라부터
    const tv = cc === 'tv', mv = cc === 'film', l = shelf();
    return `<div class="pad"><h1 hidden>${T.drama}</h1>${search('drama')}<div class="two tri"><button data-cc="${lastCc}" aria-pressed="${!tv && !mv}">${T.mini}</button><button data-cc="tv" aria-pressed="${tv}">${T.tv}</button><button data-cc="film" aria-pressed="${mv}">${T.film}</button></div>${tv ? starRow() : mv ? `<div class="five four">${FC.map((c, i) => `<button data-fc="${c}" aria-pressed="${c === fc}">${T.fcc[i]}</button>`).join('')}</div>` : `<div class="five">${CC.map(c => `<button data-cc="${c}" aria-pressed="${c === cc}">${T.cc[CC.indexOf(c)]}</button>`).join('')}</div>`}<div id="found">${l.length ? grid(l) : `<p class="hook">${T.soon}</p>`}</div></div>`;
  },
  movies: () => { if (cc !== 'film') { cc = 'film'; mem.set('cc', cc); } return pages.dramas(); },
  videos: () => `<div class="pad"><h1 hidden>${T.video}</h1>${find('video', list('video'))}</div>`,
  shorts: () => `<div class="pad"><h1 hidden>${T.short}</h1>${find('short', list('short'))}</div>`,
  stars(id) {
    const m = people();
    if (id) { const a = [...m.keys()].find(n => slug(n) === id); if (a) return `<div class="pad"><h1>${esc(a)}</h1><h2></h2>${grid(m.get(a))}</div>`; }
    return `<div class="pad"><h1>${T.stars}</h1><h2></h2><ul class="who">${famed(m).map(([a, l]) => `<li><a href="${url('stars/' + slug(a) + '/')}" data-go="stars/${slug(a)}/">${esc(a)}<small>${l.length}</small></a></li>`).join('')}</ul></div>`;
  },
  search: () => `<div class="pad sr"><h1 hidden>${T.search}</h1><input id="q" data-k="all" type="search" placeholder="${T.findall}" aria-label="${T.search}" autocomplete="off"><div id="found"></div></div>`,
  my() {
    return `<div class="pad"><h1 hidden>${T.my}</h1><div id="room"></div>${HP.api ? `<div class="act">${subBtn()}</div>` : ''}<h2>${T.about}</h2><p class="meta">${T.abouttext}</p><p class="meta"><a href="https://www.youtube.com/t/terms" target="_blank" rel="noopener">YouTube Terms</a> &nbsp; <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Google Privacy</a>${HP.api ? ` &nbsp; <a href="${url('privacy/')}" data-go="privacy/">${T.privacy}</a>` : ''}</p></div>`;
  },
  new() { const l = (HP.news || []).map(i => byId[i]).filter(Boolean); return l.length ? `<div class="pad"><h1>${T.new}</h1><h2></h2>${grid(l)}</div>` : pages.dramas(); },
  privacy: () => `<div class="pad"><h1>${T.privacy}</h1>${T.priv.map(p => `<p class="say">${p}</p>`).join('')}</div>`,
  music: () => `<div class="pad"><h1 hidden>${T.music}</h1>${songBox()}<div id="mus"></div></div>`,
  games: () => `<div class="pad"><h1>${T.game}</h1><ul class="games">${GAMES.map(([s, n], i) => `<li><a data-game="${s}" href="https://www.gamepix.com/play/${s}" target="_blank" rel="noopener"><img alt="" src="https://img.gamepix.com/games/${s}/cover/${s}.png?w=640&ar=16:10"><b>${n}</b><p>${T.games[i]}</p><span class="bt neon">${T.playgame}</span></a></li>`).join('')}</ul></div>`
};
let auto = false;
const TRY = true;   // 2026-12-20 형님 지시: 올리면 위 영상이, 내리면 아래 영상이 커지는 첫 화면
function show() {
  stop(); songEnd(); fit = 'tall'; anew = true; $('#app').classList.remove('fit'); route = read(); if (!pages[route.page] && route.page !== 'home') route = { page: 'home' }; TR.page();
  const home = route.page === 'home', view = $('#view');
  $('#board').hidden = !home; view.hidden = home;
  if (home) { view.innerHTML = ''; if (!board) start(); } else { view.innerHTML = pages[route.page](route.id); view.scrollTop = 0; }
  if (auto || HP.preview) document.title = route.page === 'd' && byId[route.id] ? `${name(byId[route.id])} | HitPick` : 'HitPick';
  document.querySelectorAll('nav [data-go],.go2 a,.sb').forEach(a => a.toggleAttribute('aria-current', a.dataset.go === ({ stars: 'dramas', movies: 'dramas', d: { video: 'videos', short: 'shorts' }[byId[route.id]?.kind] || 'dramas' }[route.page] || route.page) + '/'));
  const flow = route.page === 'd' && flows(byId[route.id]); $('#app').classList.toggle('flow', flow);
  if (route.page === 'music') { musicDraw(); songReady(); }
  if (route.page === 'search') { $('#q')?.focus(); Promise.all([loadSongs().catch(() => {}), loadMini()]).then(() => { const i = $('#q'); if (i?.dataset.k === 'all' && i.value.trim()) findAll(i.value.trim().toLowerCase()); }); }
  if (route.page === 'my') roomDraw();
  if (flow) makeFeed(byId[route.id], auto);
  else if (route.page === 'd' && auto && !HP.preview && byId[route.id]) play(byId[route.id]);
  if (document.fullscreenElement && fit !== 'side') full(false);
  auto = true;                                                 // 주소로 바로 들어온 첫 화면만 재생 버튼을 보여준다
}
function start() {
  const ok = D.filter(v => !bad.has(v.id)), V = ok.filter(v => v.kind === 'video'), S = ok.filter(v => v.kind === 'short'), M = ok.filter(v => !clip(v) && !mini(v) && !film(v)), N = shuffle(ok.filter(mini));
  const z = n => shuffle(M.filter(v => v.z.includes(n))), or = (a, b) => a.length ? shuffle(a) : shuffle(b);
  const Z = { long: or(M.filter(v => !v.list), M), series: or(M.filter(v => v.list), M), star: z('star'), hit1: z('hit'), pick1: z('pick'), video: or(V, S.slice(S.length >> 1)), short: or(V.length ? S : S.slice(0, S.length >> 1), M) };
  const mix = or([...V, ...S], M), half = mix.length >> 1; Z.hit2 = mix.slice(0, half); Z.pick2 = mix.slice(half); if (V.length) { Z.hit2 = shuffle(V); Z.pick2 = shuffle(V); }
  if (TRY) {                                                   // 세 줄: 드라마 / 드라마와 동영상 / 동영상과 쇼츠를 번갈아
    const zip = (a, b) => !a.length ? b : !b.length ? a : Array.from({ length: 2 * Math.max(a.length, b.length) }, (_, i) => (i % 2 ? b : a)[(i >> 1) % (i % 2 ? b : a).length]);
    const l = zip(zip(Z.long, Z.series), N), m = zip(shuffle(M.filter(v => v.z.includes('hit') || v.z.includes('pick'))), shuffle(V)), r = zip(shuffle(V), shuffle(S));
    for (const k in Z) delete Z[k]; Object.assign(Z, { left: l, mid: m.length ? m : l, right: r.length ? r : l });
  }
  board = makeBoard($('#board'), { feeds: Z, names: [T.drama, `${T.video} · ${T.short}`], onOpen: v => go('d/' + v.id + '/'), onRoom: () => go('music/'), big: TRY, prefer });
}
function setup() {
  T = HP.ui[lang]; document.documentElement.lang = lang;
  for (const v of HP.data) Object.assign(v, { paint(el, b) { paint(el, b); } });
  for (const v of HP.data) { byId[v.id] = v; v.title ||= v.ko; v.label = name(v); }
  D = HP.data.filter(v => !hid.has(key(v)) && !v.b?.includes(HERE)); if (HP.one) addMini(HP.one); const c = mem.get('mini3', null); if (c) addMini(c.l); loadMini();
  for (const e of document.querySelectorAll('[data-t]')) e.textContent = T[e.dataset.t];
  for (const e of document.querySelectorAll('[data-l]')) e.setAttribute('aria-label', T[e.dataset.l]);
  for (const a of document.querySelectorAll('#app [data-go]')) a.href = url(a.dataset.go);
}
// ---- 구독 ----
const box = $('#sub'), ios = /iPhone|iPad/.test(navigator.userAgent) && !navigator.standalone, canPush = 'PushManager' in window && 'serviceWorker' in navigator;
function panel(fresh, mail) {
  const s = mem.get('sub', {});
  box.innerHTML = `<h2>${fresh ? T.thanks : T.subscribed}</h2><p>${T.thanks2}</p>${mail ? `<form><input name="m" type="email" required maxlength="120" autocomplete="email" placeholder="${T.mailph}" aria-label="${T.mailph}"><p class="meta">${T.mailnote} <a href="${url('privacy/')}" data-go="privacy/">${T.privacy}</a></p><button class="bt on">${T.mailsend}</button></form>` : `${canPush ? `<button class="bt ${s.push ? '' : 'on'}" data-push ${s.push ? 'disabled' : ''}>${s.push ? T.notified : T.notify}</button>` : ios ? `<p class="meta">${T.ios}</p>` : ''}<button class="bt" data-mail ${s.mail ? 'disabled' : ''}>${s.mail ? T.mailok : T.mail}</button>`}<button class="bt bare" data-close>${fresh ? T.later : T.close}</button>${fresh || mail ? '' : `<button class="bt bare" data-unsub>${T.unsub}</button>`}`;
  if (!box.open) box.showModal(); if (mail) box.querySelector('input').focus();
}
const mark = () => document.querySelectorAll('[data-sub]').forEach(b => { b.outerHTML = subBtn(); });
async function pushOn() {
  if (await Notification.requestPermission() !== 'granted') throw T.denied;
  await navigator.serviceWorker.register(`${HP.base}sw.js?l=${lang}`); const g = await navigator.serviceWorker.ready;
  const p = await g.pushManager.subscribe({ userVisibleOnly: true, applicationServerKey: HP.vapid }); await post('/push', { endpoint: p.endpoint });
}
box.addEventListener('click', async e => {
  if (e.target === box || e.target.closest('[data-close],[data-go]')) return box.close();
  if (e.target.closest('[data-mail]')) return panel(0, 1);
  const p = e.target.closest('[data-push]'), u = e.target.closest('[data-unsub]'); if (!p && !u) return;
  (p || u).disabled = true;
  try {
    if (p) { await pushOn(); mem.set('sub', { ...mem.get('sub', {}), push: 1 }); panel(); }
    else { await post('/forget'); try { await (await (await navigator.serviceWorker?.getRegistration())?.pushManager.getSubscription())?.unsubscribe(); } catch {} mem.set('sub', 0); mem.set('dev', null); taste = {}; mem.set('taste', null); box.close(); mark(); toast(T.unsubbed); }
  } catch (x) { (p || u).disabled = false; toast(x === T.denied ? x : T.neterr); }
});
box.addEventListener('submit', async e => {
  e.preventDefault(); const b = e.target.querySelector('button'); b.disabled = true;
  try { await post('/email', { email: e.target.m.value, agree: true }); mem.set('sub', { ...mem.get('sub', {}), mail: 1 }); panel(); } catch (x) { b.disabled = false; toast(x === 400 ? T.mailbad : T.neterr); }
});
const toast = t => { const e = $('#toast'); (box.open ? box : document.body).append(e); e.textContent = t; e.hidden = false; clearTimeout(toast.t); toast.t = setTimeout(() => { e.hidden = true; }, 1800); };
$('#lang').innerHTML = Object.entries(LANGS).map(([k, n]) => `<option value="${k}">${n}</option>`).join('');
$('#lang').value = lang;
$('#lang').onchange = e => {
  mem.set('lang', e.target.value);
  if (HP.preview) { lang = e.target.value; setup(); board?.stop(); board = null; $('#board').replaceChildren(); show(); }
  else { const r = location.pathname.slice(prefix(lang).length); location.href = prefix(e.target.value) + r; }
};
$('#h').onclick = () => route.page === 'home' ? board?.spin() : go('');
document.addEventListener('click', async e => {
  const g = e.target.closest('[data-go]'), v = byId[route?.id];
  if (g) { if (e.ctrlKey || e.metaKey || e.shiftKey) return; e.preventDefault(); return go(g.dataset.go); }
  const sb = e.target.closest('[data-sub]');
  if (sb) { if (mem.get('sub', 0)) return panel(); sb.disabled = true; try { await post('/sub'); mem.set('sub', {}); mark(); panel(1); } catch { sb.disabled = false; toast(T.neterr); } return; }
  const cb = e.target.closest('[data-cc]'); if (cb) return pickCc(cb.dataset.cc); const fb = e.target.closest('[data-fc]'); if (fb) return pickFc(fb.dataset.fc);
  if (e.target.closest('[data-play]')) return feed ? feed.play() : play(v);
  const gm = e.target.closest('[data-game]'); if (gm) { played('game~' + gm.dataset.game); TR.e('play', 'game:' + gm.dataset.game, 0, (GAMES.find(g => g[0] === gm.dataset.game) || [])[1] || gm.dataset.game); }
  if (e.target.closest('[data-nextsong]')) return nextSong();
  const tn = e.target.closest('[data-tune]'); if (tn) return song(+tn.dataset.tune, 1);
  const kp = e.target.closest('[data-keep]'); if (kp) { const r = mq[+kp.dataset.keep], on = !kept(r); mem.set('msave', on ? [r, ...mem.get('msave', [])] : mem.get('msave', []).filter(x => x[0] !== r[0])); kp.setAttribute('aria-pressed', on); return toast(on ? T.saved : T.unsaved); }
  const mk = e.target.closest('[data-mk],[data-mt]'); if (mk) { if (mk.dataset.mk) mz.k = mk.dataset.mk; else mz[mz.k] = mk.dataset.mt; mem.set('mz', mz); return musicDraw(); }
  const rr = e.target.closest('[data-rr],[data-rk]'); if (rr) { if (rr.dataset.rr) rm.r = rr.dataset.rr; else rm.k = rr.dataset.rk; mem.set('rm', rm); return roomDraw(); }
  const rs = e.target.closest('.kp[data-save]'); if (rs) { const id = rs.dataset.save, l = mem.get('save', []), on = !l.includes(id); mem.set('save', on ? [id, ...l] : l.filter(x => x !== id)); if (on) feel(byId[id], 2); rs.setAttribute('aria-pressed', on); return toast(on ? T.saved : T.unsaved); }
  if (e.target.closest('[data-after]')) return feed ? feed.next() : nextSong();
  if (e.target.closest('[data-size]')) {
    const up = standing(); if (!player) { if (route.page === 'music' || route.page === 'my') return; feed ? feed.play() : play(v); return; }
    if (up) { const go1 = feed ? fit === 'small' : !$('.big'); setFit(go1 ? 'tall' : 'small'); return full(go1 && !feed); }
    const go1 = !$('.big'); setFit(go1 ? 'side' : 'tall'); return full(go1);
  }
  if (e.target.closest('[data-next]')) return go('d/' + near(v)[0].id + '/');
  const p = e.target.closest('[data-part]'); if (p) return play(v, +p.dataset.part);
  const s = e.target.closest('[data-save]');
  if (s) { const l = mem.get('save', []), on = !l.includes(v.id); mem.set('save', on ? [v.id, ...l] : l.filter(x => x !== v.id)); if (on) feel(v, 2); s.setAttribute('aria-pressed', on); (s.querySelector('span') || s).textContent = on ? T.saved : T.save; }
  if (e.target.closest('[data-share]')) {
    const u = HP.preview ? watchUrl(v) : location.origin + location.pathname + '?r=share';   // 보내기
    try { if (navigator.share && !HP.preview) return await navigator.share({ title: name(v), text: v.h[lang], url: u }); await navigator.clipboard.writeText(u); toast(T.copied); } catch {}
  }
});
// 전체 검색: 어느 화면에서든 위쪽 돋보기로 들어온다. 드라마·영화·숏폼, 영상, 쇼츠, 음악, 게임을 한 번에 찾는다
const has = (q, ...a) => a.join(' ').toLowerCase().includes(q);
const allSongs = () => { const m = new Map(); for (const r of OURS) m.set(sid(r), [r, 'Choi Seven', '최세븐 AI']); if (songs) for (const k of ['v', 'a']) for (const c in songs[k]) for (const r of songs[k][c]) if (!m.has(r[0]) && !bad.has('y-' + r[0]) && !r[5]?.includes(HERE)) m.set(r[0], [r, SINGN[c], SINGW[c]]); return [...m.values()]; };
const SINGW = { so: 'Sohyang 소향 सोह्यांग', en: 'English pop', ko: '한국 Korea K-pop', in: 'India भारत Hindi', cn: 'China 中国 Chinese' };
const songLink = ([r, c]) => `<li><a class="tn" href="${url('music/' + sid(r) + '/')}" data-go="music/${sid(r)}/"><span class="pic"><img alt="" loading="lazy" src="${songPic(r)}"></span><span><b>${r[3] ? '<em>AI</em>' : ''}${esc(r[1])}</b><small>${esc(r[2] || c)}</small></span></a></li>`;
function findAll(q) {
  const b = $('#found'); if (!b) return; if (!q) { b.innerHTML = ''; return; }
  if (!songs) loadSongs().then(() => { const i = $('#q'); if (i?.dataset.k === 'all') findAll(i.value.trim().toLowerCase()); }, () => {});
  const hit = v => has(q, v.title, v.ch, v.ko, v.cast, v.by || '', name(v));
  const parts = [[T.drama, [...list('drama'), ...list('film'), ...list('mini')].filter(v => hit(v) && !bad.has(v.id))], [T.video, list('video').filter(hit)], [T.short, list('short').filter(hit)]];
  const ms = allSongs().filter(([r, c, w]) => has(q, r[1], r[2], c, w || '')), gs = GAMES.filter(([, n]) => has(q, n));
  const html = parts.filter(p => p[1].length).map(([t, l]) => `<h2>${t}</h2>${grid(l.slice(0, 60))}`).join('')
    + (ms.length ? `<h2>${T.music}</h2><ol class="ms">${ms.slice(0, 60).map(songLink).join('')}</ol>` : '')
    + (gs.length ? `<h2>${T.game}</h2><ul class="games">${gs.map(([g, n]) => { const i = GAMES.findIndex(x => x[0] === g); return `<li><a data-game="${g}" href="https://www.gamepix.com/play/${g}" target="_blank" rel="noopener"><img alt="" src="https://img.gamepix.com/games/${g}/cover/${g}.png?w=640&ar=16:10"><b>${n}</b><p>${T.games[i]}</p><span class="bt neon">${T.playgame}</span></a></li>`; }).join('')}</ul>` : '');
  b.innerHTML = html || `<p class="meta">${T.none}</p>`;
}
document.addEventListener('input', e => {
  if (e.target.id !== 'q') return;
  const q = e.target.value.trim().toLowerCase(), k = e.target.dataset.k; if (k === 'all') return findAll(q);
  if (k === 'drama' && !q) { const l = shelf(); $('#found').innerHTML = l.length ? grid(l) : `<p class="hook">${T.soon}</p>`; return; }
  const l = (k === 'drama' ? [...list('drama'), ...list('film'), ...list('mini')] : list(k)).filter(v => [v.title, v.ch, v.ko, v.cast, v.by || ''].join(' ').toLowerCase().includes(q));
  $('#found').innerHTML = l.length ? grid(l) : `<p class="meta">${T.none}</p>`;
});
// 드라마 화면에서 옆으로 밀면 다음 나라
let sx = null;
$('#view').addEventListener('touchstart', e => { sx = route.page === 'dramas' && cc !== 'tv' && e.touches.length === 1 && !e.target.closest('.row,input') ? [e.touches[0].clientX, e.touches[0].clientY] : null; }, { passive: true });
$('#view').addEventListener('touchend', e => { if (!sx) return; const dx = e.changedTouches[0].clientX - sx[0], dy = e.changedTouches[0].clientY - sx[1]; sx = null; if (Math.abs(dx) < 60 || Math.abs(dx) < Math.abs(dy) * 1.8) return; if (cc === 'film') { const i = FC.indexOf(fc) + (dx < 0 ? 1 : -1); if (FC[i]) pickFc(FC[i]); return; } const i = CC.indexOf(cc) + (dx < 0 ? 1 : -1); if (CC[i]) pickCc(CC[i]); }, { passive: true });
addEventListener(HP.preview ? 'hashchange' : 'popstate', show);
setup();
{ const m = /[?&]d=(m-[\w-]{11})/.exec(location.search); if (m) history.replaceState({}, '', url('d/' + m[1] + '/')); }
show();
