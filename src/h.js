// 주인이 고른 첫 화면 '빛의 선'을 그리는 코드. 색과 비율을 바꾸지 않는다
// layout(폭, 높이) -> 묶음(block)의 자리. 묶음 하나가 같은 종류의 영상 1~3칸이다.
// 밀 때는 group(left, mid, right)이 같은 묶음이 전부 같이 돈다
//  drawH(자리, 신호) -> SVG 글자
export function layout(aw, ah, names = [], three = false) {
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

export function drawH(o, signal = false) {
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
