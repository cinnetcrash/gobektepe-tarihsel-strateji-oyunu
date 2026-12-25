'use strict';
// Çizim: izometrik dünya, önbellekli yapı görselleri, sis ve gece ışığı.
const TW = 32, TH = 16;
const cam = { x: 0, y: 0, z: 1 };
let cv, cx2, W = 0, H = 0, DPR = 1, ground, miniC, fogC, fogX, nightC, nightX, waterT = [];
let AL = 1;                          // iki simülasyon adımı arasındaki oran
const at = u => u.px === undefined || Math.abs(u.x - u.px) + Math.abs(u.y - u.py) > 1 ? [u.x, u.y] : [u.px + (u.x - u.px) * AL, u.py + (u.y - u.py) * AL];
const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
const iso = (x, y) => [(x - y) * TW, (x + y) * TH];
const toScr = (x, y) => { const [a, b] = iso(x, y); return [(a - cam.x) * cam.z + W / 2, (b - cam.y) * cam.z + H / 2]; };
const toTile = (sx, sy) => { const a = ((sx - W / 2) / cam.z + cam.x) / TW, b = ((sy - H / 2) / cam.z + cam.y) / TH; return [(a + b) / 2, (b - a) / 2]; };
const mk = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return c; };
const rgb = (c, m = 1) => `rgb(${c.map(v => clamp(v * m, 0, 255) | 0)})`;
function poly(c, f, ...p) { c.fillStyle = f; c.beginPath(); c.moveTo(p[0], p[1]); for (let i = 2; i < p.length; i += 2) c.lineTo(p[i], p[i + 1]); c.closePath(); c.fill(); }
function ell(c, f, x, y, a, b, r = 0) { c.fillStyle = f; c.beginPath(); c.ellipse(x, y, a, b, r, 0, 7); c.fill(); }
function line(c, s, w, ...p) { c.strokeStyle = s; c.lineWidth = w; c.lineCap = c.lineJoin = 'round'; c.beginPath(); c.moveTo(p[0], p[1]); for (let i = 2; i < p.length; i += 2) c.lineTo(p[i], p[i + 1]); c.stroke(); }

// ---- zemin ----
function buildGround() {
  const R = 8, S = N * R, s = SITES[G.site % SITES.length], n1 = noise(G.seed + 21, 5), n2 = noise(G.seed + 22, 2.2), n3 = noise(G.seed + 23, .55), lo = mk(S, S), lx = lo.getContext('2d'), im = lx.createImageData(S, S);
  waterT = []; const T = new Uint8Array(S * S), V = new Float32Array(S * S), F = new Float32Array(S * S);
  for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) {
    const fx = x / R, fy = y / R, o = y * S + x; F[o] = n3(fx, fy); V[o] = n1(fx, fy) * .7 + n2(fx, fy) * .3;
    T[o] = G.ter[ix(clamp(fx + (n2(fx + 9, fy) - .5) * 1.7 + (F[o] - .5) * .35, 0, N - 1) | 0, clamp(fy + (n2(fx, fy + 9) - .5) * 1.7 + (F[o] - .5) * .35, 0, N - 1) | 0)];
  }
  const q = (x, y) => clamp(y, 0, S - 1) * S + clamp(x, 0, S - 1), near = (x, y, d, k) => { let n = 0; for (const [a, b] of [[d, 0], [-d, 0], [0, d], [0, -d], [d, d], [-d, -d], [d, -d], [-d, d]]) if (T[q(x + a, y + b)] === k) n++; return n / 8; };
  for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) {
    const p = y * S + x, t = T[p], v = V[p], f = F[p], g = s.g, k = clamp((t === 1 ? .1 : .65) + (v - .5) * 1.1, 0, 1); let c = [0, 1, 2].map(i => g[0][i] * (1 - k) + g[1][i] * k);
    let m = .84 + v * .16 + f * .13 + clamp((V[q(x + 3, y + 3)] - V[q(x - 3, y - 3)]) * -1.1, -.13, .13);   // kuzeybatıdan gelen ışık
    if (t === 2) { c = [206, 194, 166]; m += (f - .5) * .12; }
    else if (t === 4) c = [168, 158, 124];
    else if (t === 3) { const d = near(x, y, 3, 3) * .35 + near(x, y, 7, 3) * .65; c = [118 - 78 * d, 172 - 66 * d, 160 - 44 * d]; m = .95 + f * .07; if (near(x, y, 1, 3) < 1) { c = [222, 230, 206]; m = 1; } }
    if (t !== 3) { const w = near(x, y, 2, 3) * .6 + near(x, y, 5, 3) * .4; if (w) { const e = Math.min(1, w * 2); c = c.map((z, i) => z * (1 - e) + [170, 146, 104][i] * e); m = m * (1 - e * .5) + .5 * e; } else if (t !== 2) { const e = near(x, y, 2, 2) * .5; c = c.map((z, i) => z * (1 - e) + [190, 172, 128][i] * e); } }
    const o = p * 4; im.data[o] = c[0] * m; im.data[o + 1] = c[1] * m; im.data[o + 2] = c[2] * m; im.data[o + 3] = 255;
  }
  lx.putImageData(im, 0, 0);
  ground = mk(N * TW * 2, N * TH * 2); const c = ground.getContext('2d'); c.save(); c.translate(N * TW, 0); c.imageSmoothingEnabled = true; c.imageSmoothingQuality = 'high';
  c.transform(TW / R, TH / R, -TW / R, TH / R, 0, 0); c.drawImage(lo, 0, 0); c.restore(); c.translate(N * TW, 0);
  const r = rng(G.seed + 5);
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
    const t = G.ter[ix(x, y)]; if (t === 3) { waterT.push([x, y]); continue; }
    const bloom = n2(x + 40, y) > .62 ? ['#d8452e', '#f0c84a', '#f4ead8'][(n1(x, y + 40) * 9 | 0) % 3] : null;
    for (let i = 0; i < 5; i++) {
      const [a, b] = iso(x + r(), y + r()), q = r();
      if (t === 2) { if (q < .4) { line(c, 'rgba(110,96,74,.35)', 1, a, b, a + 6 + q * 14, b + 2, a + 12 + q * 10, b - 1); } else if (q < .6) { ell(c, '#b9ac8b', a, b, 4, 2.2); ell(c, '#ded3b6', a - 1, b - 1, 3, 1.5); } }
      else if (t === 4) { ell(c, '#c8bd9c', a, b, 5, 2.6); }
      else if (q < .55) { const h = 3 + r() * 5, col = q < .2 ? 'rgba(226,200,120,.75)' : 'rgba(104,108,48,.55)'; line(c, col, 1, a - 2, b, a - 3.5, b - h * .8); line(c, col, 1, a, b, a, b - h); line(c, col, 1, a + 2, b, a + 3.5, b - h * .7); if (bloom && q < .2) { ell(c, 'rgba(60,40,20,.35)', a + .6, b - h + 1, 1.8, 1.4); ell(c, bloom, a, b - h, 1.7, 1.5); } }
      else if (q > .97) { ell(c, '#a89a78', a, b, 3, 1.8); ell(c, '#cfc3a2', a - .7, b - .7, 2, 1.1); }
    }
  }
  miniC = mk(400, 200); const mx = miniC.getContext('2d'); mx.imageSmoothingQuality = 'high'; mx.drawImage(ground, 0, 0, 400, 200);
  fogC = mk(N, N); fogX = fogC.getContext('2d');
}

// ---- görseller ----
const SP = {};
// k: anahtar, w,h: boyut, (ox,oy): dayanak
const winter = () => !!G && G.t > 0 && (dayN() - 1) % 4 === 3;
function spr(k, w, h, ox, oy, fn) {
  const sn = winter() && !/^(ocak|meat|findpinar|agil)/.test(k), K = sn ? k + '*' : k; w += 28; ox += 14;
  if (!SP[K]) { const c = mk(w * 3, h * 3), x = c.getContext('2d'); x.scale(3, 3); x.translate(ox, oy); fn(x); const f = finish(c, sn), l = mk(w, h), y = l.getContext('2d'); y.imageSmoothingQuality = 'high'; y.drawImage(f, 0, 0, w, h); SP[K] = { c: f, l, w, h, ox, oy }; } return SP[K];
}
// her görsele aynı ışık: sol üst kenar aydınlık, sağ alt koyu, hafif doku; kışın üstte kar
function finish(src, snow) {
  const w = src.width, h = src.height, im = src.getContext('2d').getImageData(0, 0, w, h), d = im.data, A = new Uint8Array(w * h), r = rng(w * 7 + h);
  for (let i = 0; i < A.length; i++) A[i] = d[i * 4 + 3] > 200 ? 1 : 0; const on = (x, y) => x >= 0 && y >= 0 && x < w && y < h && A[y * w + x];
  for (let x = 0; x < w; x++) { let top = -99; const deep = 9 + Math.sin(x * .33) * 3 + Math.sin(x * .13) * 3;
    for (let y = 0; y < h; y++) {
      const i = y * w + x; if (!A[i]) continue; if (!on(x, y - 1)) top = y; const o = i * 4; let m = .955 + r() * .09;
      if (!on(x - 3, y - 3)) m *= 1.17; if (!on(x + 3, y + 3)) m *= .74; if (!on(x + 1, y) || !on(x - 1, y) || !on(x, y + 1)) m *= .78;
      for (let j = 0; j < 3; j++) d[o + j] = clamp(d[o + j] * m, 0, 255);
      if (snow && y - top < deep && y < h * .8) { const e = y - top > deep - 3 ? .55 : .93; d[o] += (240 - d[o]) * e; d[o + 1] += (245 - d[o + 1]) * e; d[o + 2] += (250 - d[o + 2]) * e; }
    } }
  const c = mk(w, h); c.getContext('2d').putImageData(im, 0, 0); return c;
}
let far = false;   // uzak görünümde küçük görsel, az ayrıntı
const blit = (c, s, x, y) => c.drawImage(far ? s.l : s.c, x - s.ox, y - s.oy, s.w, s.h);
const shadow = (c, x, y, a, b) => { ell(c, 'rgba(40,20,10,.15)', x + a * .42, y + b * .28, a * 1.1, b * .95, .06); ell(c, 'rgba(40,20,10,.24)', x + a * .18, y + b * .16, a * .95, b); };

function relief(c, k) {   // dikilitaş kabartmaları; 10x10 kutu, merkez 0,0
  const s = '#7a6848'; c.strokeStyle = c.fillStyle = s; c.lineWidth = 1.5; c.lineCap = c.lineJoin = 'round';
  const L = (...p) => line(c, s, 1.5, ...p), E = (x, y, a, b, r) => ell(c, s, x, y, a, b, r);
  ({
    tilki() { E(0, 0, 3.6, 1.6, -.3); E(-3.6, -1.8, 1.5, 1.2); L(-4.4, -2.6, -4.6, -4); L(3, 1, 5, -2.6); L(-2, 1, -2.4, 4); L(2, 1, 2.4, 4); },
    domuz() { E(0, -.4, 4, 2.6); E(-4, .6, 1.6, 1.3); L(-2, 2, -2, 4); L(2, 2, 2, 4); L(-5, 1, -5.6, -.6); },
    turna() { E(.6, 0, 2.6, 1.7, .3); L(-1.4, -.6, -2, -4, -3, -4.6, -5, -4); L(.6, 1.5, .2, 5); L(1.6, 1.5, 2, 5); },
    akbaba() { E(0, 0, 1.8, 2.8); L(-1, -1, -5, -3, -4.6, 1); L(1, -1, 5, -3, 4.6, 1); E(0, -3.6, 1.2, 1.2); L(.6, -3.6, 2.6, -3); E(4.6, 3.4, 1.3, 1.3); },
    yilan() { L(-4, 4, -1.6, 2.4, -3.4, 0, -.6, -1.6, -2, -4); L(1, 4, 3.4, 2.4, 1.4, 0, 4, -1.6, 2.6, -4); },
    akrep() { E(0, .6, 1.8, 2.4); L(0, -2, 1.6, -4, 3.6, -3); L(-1.4, 2.4, -3.6, 3.4, -3, 5); L(1.4, 2.4, 3.6, 3.4, 3, 5); L(-1.6, 0, -4, -.6); L(1.6, 0, 4, -.6); },
    boga() { E(.6, .4, 3.8, 2.4); E(-3.6, -.6, 1.6, 1.8); L(-4, -2, -5.4, -4.4, -3.4, -4.8); L(-1.6, 2, -1.8, 4.6); L(3, 2, 3.2, 4.6); },
    leopar() { E(0, 0, 4, 1.7); E(-4, -1.6, 1.6, 1.5); L(3.6, 0, 5, -3, 3.6, -4.6); L(-2.6, 1, -3.4, 4); L(2.4, 1, 3.4, 4); },
    ceylan() { E(.4, .4, 3, 1.6); L(-2, 0, -3.4, -2.6); L(-3.4, -2.6, -2.4, -5); L(-3.4, -2.6, -4, -5); L(-1.4, 1.6, -2, 5); L(2.4, 1.6, 2.8, 5); },
    orumcek() { E(0, 0, 1.8, 2.2); for (const a of [-1, 1]) for (const b of [-2.6, -.8, 1, 2.8]) L(0, b * .3, a * 3.2, b * 1.1 - .8, a * 4.4, b * 1.3 + 1); },
    ordek() { E(.6, 1, 3.6, 2); E(-3, -1.8, 1.4, 1.3); L(-4, -1.8, -5.4, -1.2); L(3.6, 0, 5, -1.6); },
    koyun() { E(.6, 0, 3.6, 2.5); E(-3.4, -1, 1.5, 1.4); L(-3.4, -2.2, -1.8, -3.4, -1.2, -1.8); L(-1.2, 2, -1.2, 4.6); L(2.4, 2, 2.4, 4.6); },
  })[k]();
}
function tpillar(c, x, y, h, k) {   // T biçimli dikilitaş; taban merkezi x,y
  const w = h * .15, d = h * .09, H = h * .24, ow = h * .3;
  c.save(); c.translate(x, y); poly(c, 'rgba(40,20,10,.28)', -w, 0, w + d, -d * .5, w + d + h * .4, h * .1, w + h * .22, h * .16);
  poly(c, '#a8946a', w, 0, w + d, -d * .6, w + d, -h + H - d * .6, w, -h + H);
  const g = c.createLinearGradient(-w, 0, w, 0); g.addColorStop(0, '#f0e4c4'); g.addColorStop(1, '#d6c59c'); poly(c, g, -w, 0, w, 0, w, -h + H, -w, -h + H);
  poly(c, '#a08a60', ow, -h + H, ow + d, -h + H - d * .6, ow + d, -h - d * .6, ow, -h);
  poly(c, '#f8efd6', -ow, -h, -ow + d, -h - d * .6, ow + d, -h - d * .6, ow, -h);
  poly(c, '#e4d5b0', -ow, -h + H, -ow + h * .02, -h, ow, -h, ow, -h + H); poly(c, '#bca97e', -ow, -h + H, ow, -h + H, ow, -h + H + 1.4, -ow, -h + H + 1.4);
  if (winter()) poly(c, '#f4f8fa', -ow - .6, -h + h * .035, -ow + d, -h - d * .6 - 1.4, ow + d, -h - d * .6 - 1.4, ow + .6, -h + h * .02, ow * .4, -h + h * .05, -ow * .3, -h + h * .03);
  if (k) { c.translate(0, -h * .47); const q = h / 38; c.scale(q * .52, q * .72); relief(c, k); }
  c.restore();
}
function stones(c, pts, r, h) { for (const [x, y] of pts) { ell(c, '#8f7d5a', x, y + 1, r, r * .62); ell(c, '#c9b88f', x - .3, y - h, r * .95, r * .6); ell(c, '#e6d8b4', x - r * .25, y - h - r * .15, r * .55, r * .3); } }
function dome(c, w, h, base, dk) {
  shadow(c, 2, 2, w, w * .5); const g = c.createLinearGradient(-w, 0, w, 0); g.addColorStop(0, base); g.addColorStop(1, dk);
  c.fillStyle = g; c.beginPath(); c.moveTo(-w, 0); c.bezierCurveTo(-w * .95, -h * .8, -w * .4, -h, 0, -h); c.bezierCurveTo(w * .4, -h, w * .95, -h * .8, w, 0); c.ellipse(0, 0, w, w * .46, 0, 0, Math.PI); c.fill();
}
const BS = {
  ocak() { return spr('ocak', 130, 90, 65, 50, c => { ell(c, 'rgba(70,40,22,.35)', 0, 0, 46, 23); ell(c, '#5a4632', 0, 0, 25, 12.5); ell(c, '#33261c', 0, 0, 19, 9); const p = []; for (let i = 0; i < 14; i++) { const a = i / 14 * 6.283 - 1.6; p.push([Math.cos(a) * 25, Math.sin(a) * 12.5]); } p.sort((a, b) => a[1] - b[1]); stones(c, p, 5.2, 4); line(c, '#6b4a2c', 5, -12, 3, 9, -6); line(c, '#8a6239', 5, -10, -5, 12, 3); line(c, '#a57c4a', 1.4, -10, -6.4, 11, 1.4); line(c, '#6b4a2c', 6, -52, 6, -34, 14); line(c, '#8a6239', 6, 34, 15, 52, 6); }); },
  kulube() { return spr('kulube', 90, 80, 45, 54, c => { dome(c, 28, 40, '#d9b56c', '#94692f'); const q = rng(4); for (let k = 0; k < 5; k++) for (let i = -15; i < 16; i++) { const u = i / 15.5, w = 27 - k * k * 1.15, y0 = 9 - Math.abs(u) * 6 - k * 9.4, x = u * w; line(c, ['rgba(255,226,150,.5)', 'rgba(98,60,22,.5)', 'rgba(190,142,70,.6)'][q() * 3 | 0], 1, x, y0, x * .86 + q() - .5, y0 - 8 - q() * 3); } line(c, '#6e4a22', 1.6, -26, -10, 0, 1, 26, -10); line(c, '#6e4a22', 1.6, -21, -26, 0, -17, 21, -26); poly(c, '#3a2414', -7, 12, -6, -6, 0, -10, 6, -6, 7, 12); line(c, '#6e4a22', 2, 0, -38, -4, -46); line(c, '#6e4a22', 2, 0, -38, 4, -46); }); },
  ambar() { return spr('ambar', 90, 84, 45, 56, c => { shadow(c, 3, 2, 27, 13); const g = c.createLinearGradient(-24, 0, 24, 0); g.addColorStop(0, '#d8bd8c'); g.addColorStop(1, '#96774a'); c.fillStyle = g; c.beginPath(); c.moveTo(-23, -22); c.lineTo(-24, 0); c.ellipse(0, 0, 24, 12, 0, Math.PI, 0, true); c.lineTo(23, -22); c.fill(); poly(c, '#4a2f1a', -6, 11, -6, -8, 6, -8, 6, 11); const r = c.createLinearGradient(-30, 0, 30, 0); r.addColorStop(0, '#d2a552'); r.addColorStop(1, '#8a5e26'); c.fillStyle = r; c.beginPath(); c.moveTo(-31, -20); c.lineTo(0, -50); c.lineTo(31, -20); c.ellipse(0, -20, 31, 11, 0, 0, Math.PI); c.fill(); for (let i = -5; i < 6; i++) line(c, 'rgba(80,48,16,.4)', 1, i * 5.6, -11 - Math.abs(i) * 1.2, 0, -49); ell(c, '#b5623c', 24, 10, 6, 7); ell(c, '#5a2a18', 24, 5, 3.6, 1.7); ell(c, '#c97a4e', -25, 11, 5, 6); ell(c, '#5a2a18', -25, 7, 3, 1.4); }); },
  avkampi() { return spr('avkampi', 100, 84, 50, 56, c => { shadow(c, 4, 4, 32, 14); poly(c, '#b98a5a', -32, 6, -4, 16, 0, -40); poly(c, '#7c5230', -4, 16, 30, 2, 0, -40); poly(c, '#2f1c10', -20, 10.5, -9, 14, -6, -10); line(c, '#5b3c20', 2, -5, 16, 3, -48); line(c, '#5b3c20', 2, 5, -44, -3, -36); line(c, 'rgba(70,36,14,.5)', 1.2, 6, 9, 3, -22); ell(c, 'rgba(150,40,28,.75)', 14, -4, 4, 5); line(c, '#6e4a22', 2, 26, 16, 26, -8); line(c, '#6e4a22', 2, 42, 8, 42, -14); line(c, '#6e4a22', 2, 26, -7, 42, -13); poly(c, '#c49a68', 29, -8, 39, -12, 38, 1, 30, 4); line(c, '#8a6239', 1.6, -38, 14, -30, -20); poly(c, '#eee3c8', -30, -26, -27.6, -19, -32, -20); line(c, '#8a6239', 1.6, -34, 16, -38, -18); poly(c, '#eee3c8', -39, -24, -35.8, -18, -40, -17); }); },
  atolye() { return spr('atolye', 96, 80, 48, 52, c => { shadow(c, 4, 4, 34, 15); poly(c, '#c8b58c', -34, 0, 0, 17, 34, 0, 0, -17); for (const [x, y] of [[0, -14], [-30, 0], [30, 0], [0, 14]]) line(c, '#6b4a2c', 3, x, y, x, y - 28); tpillar(c, -9, 6, 26); poly(c, '#d8b469', -37, -26, 0, -9, 37, -26, 0, -47); poly(c, '#a5782f', -37, -26, 0, -9, 0, -5, -37, -22); poly(c, '#7e5820', 0, -9, 37, -26, 37, -22, 0, -5); for (let i = 1; i < 7; i++) line(c, 'rgba(90,56,18,.35)', 1, -37 + i * 5.3, -26 + i * 2.4, i * 5.3, -47 + i * 3); stones(c, [[14, 10], [20, 6], [9, 13]], 3.4, 2); }); },
  agil() { return spr('agil', 150, 96, 75, 50, c => { poly(c, '#a98d5c', -46, 0, 0, 23, 46, 0, 0, -23); const f = (x0, y0, x1, y1) => { for (let i = 0; i <= 5; i++) { const x = x0 + (x1 - x0) * i / 5, y = y0 + (y1 - y0) * i / 5; line(c, '#6b4a2c', 2.6, x, y, x, y - 13); } line(c, '#9a7040', 2.2, x0, y0 - 10, x1, y1 - 10); line(c, '#83592f', 2.2, x0, y0 - 5, x1, y1 - 5); }; f(-46, 0, 0, -23); f(0, -23, 46, 0); for (const [x, y, d] of [[-14, -4, 1], [10, -7, -1], [18, 4, 1], [-4, 9, -1]]) sheep(c, x, y, d); f(-46, 0, 0, 23); f(0, 23, 46, 0); }); },
  tarla(v) { return spr('tarla' + v, 140, 84, 70, 42, c => { poly(c, '#8b6238', -62, 0, 0, 31, 62, 0, 0, -31); for (let i = 0; i < 8; i++) { const t = (i + .5) / 8; line(c, '#70492a', 2, -62 + 62 * t, 31 * t, 62 * t, -31 + 31 * t); } if (v) for (let j = 0; j < 8; j++) for (let i = 0; i < 13; i++) { const a = (j + .5) / 8, b = (i + .5) / 13, x = (a - b) * 62, y = (a + b - 1) * 31, h = 5 + v * 4 + (i * 7 + j * 3) % 3; line(c, v > 1 ? '#c9962f' : '#8c9a3c', 1.3, x, y, x + 1, y - h); if (v > 1) ell(c, '#efc659', x + 1.4, y - h, 1.5, 3, .3); } }); },
  kule() { return spr('kule', 60, 116, 30, 98, c => { shadow(c, 6, 0, 18, 9); poly(c, '#cdb98c', -15, -2, 0, 7, 0, -58, -12, -64); poly(c, '#927b51', 0, 7, 15, -2, 12, -64, 0, -58); for (let i = 0; i < 7; i++) { line(c, 'rgba(90,70,40,.4)', 1, -14.6 + i * .3, -10 - i * 8.6, 0, -2 - i * 8.6); line(c, 'rgba(60,44,24,.4)', 1, 0, -2 - i * 8.6, 14.6 - i * .3, -10 - i * 8.6); } poly(c, '#7a5430', -18, -65, 0, -56, 18, -65, 0, -74); for (const [x, y] of [[-16, -65], [16, -65], [0, -57], [0, -73]]) line(c, '#5b3c20', 2, x, y, x, y - 15); poly(c, '#d2a552', -21, -78, 0, -68, 0, -94); poly(c, '#94692f', 0, -68, 21, -78, 0, -94); }); },
  duvar() { return spr('duvar', 76, 60, 38, 38, c => { shadow(c, 4, 2, 30, 14); poly(c, '#cbb88e', -31, -1, 0, 15, 0, -7, -31, -22); poly(c, '#93805a', 0, 15, 31, -1, 31, -22, 0, -7); poly(c, '#e9dcb9', -31, -22, 0, -7, 31, -22, 0, -37); for (const y of [0, 8]) { line(c, 'rgba(94,76,46,.55)', 1, -31, -15 + y, 0, 1 + y); line(c, 'rgba(58,44,24,.5)', 1, 0, 1 + y, 31, -15 + y); } for (const [x, y] of [[-20, -10], [-9, -2], [-15, 1], [-24, -1]]) line(c, 'rgba(94,76,46,.55)', 1, x, y, x, y + 6); for (const [x, y] of [[20, -10], [9, -2], [15, 1], [24, -1]]) line(c, 'rgba(58,44,24,.5)', 1, x, y, x, y + 6); }); },
  kapi() { return spr('kapi', 76, 72, 38, 52, c => { poly(c, '#b09a6c', -31, -1, 0, 15, 31, -1, 0, -16); for (const [x, y] of [[0, -14], [-29, 0], [29, 0], [0, 14]]) { line(c, '#5b3c20', 6, x, y, x, y - 30); line(c, '#8a6239', 2, x - 1.4, y, x - 1.4, y - 30); } poly(c, '#a5782f', -32, -29, 0, -14, 32, -29, 0, -45); poly(c, '#7e5820', -32, -29, 0, -14, 32, -29, 32, -25, 0, -10, -32, -25); }); },
  rcadir() { return spr('rcadir', 100, 84, 50, 56, c => { shadow(c, 4, 4, 32, 14); poly(c, '#8e3a2e', -32, 4, 0, 16, 2, -38); poly(c, '#55201c', 0, 16, 32, 2, 2, -38); poly(c, '#1f0e0b', -20, 8.5, -8, 13, -4, -10); line(c, '#3c2616', 2, 0, 16, 5, -47); line(c, '#3c2616', 2, 6, -44, -2, -34); line(c, '#e8d9b4', 1.6, 6, 6, 13, -4, 18, 4, 24, -4); ell(c, '#eadfc4', 40, 6, 4.4, 4); ell(c, '#2a1410', 38.6, 6, 1, 1.2); ell(c, '#2a1410', 41.6, 6, 1, 1.2); line(c, '#3c2616', 2, 40, 18, 40, 10); }); },
};
function sheep(c, x, y, d) { shadow(c, x, y + 1, 7, 3); for (const i of [-3, 3]) line(c, '#4a382a', 1.6, x + i, y, x + i, y - 4); ell(c, '#c9b998', x, y - 6.4, 7, 4.8); ell(c, '#efe5cc', x - .6, y - 7.6, 6, 3.8); ell(c, '#4a382a', x + 7 * d, y - 8, 2.6, 2.2); }
const RING = Array.from({ length: 10 }, (_, i) => { const a = (i + .5) / 10 * 6.283 - 1.57; return [Math.cos(a) * 62, Math.sin(a) * 31]; });
const PORD = [0, 1, 7, 4, 9, 2, 5, 8, 3, 6, 11, 10];   // dikiliş sırası: önce ortadaki ikizler
function pilPos(n) { const p = PORD[n]; return p < 2 ? [p ? 17 : -17, p ? 3 : -3, 64] : [...RING[p - 2], 40]; }
function drawTemple(c, X, Y, done, tot) {
  const x = 0, y = 0; c.save(); c.translate(X, Y); c.scale(1.5, 1.5);
  const wall = spr('tapwall', 200, 120, 100, 62, c => {
    ell(c, 'rgba(40,20,10,.25)', 6, 4, 82, 42); ell(c, '#c3ae80', 0, 0, 80, 40); ell(c, '#e2d3ab', 0, 1, 71, 34); ell(c, '#d2c096', 0, 2, 40, 19); const p = []; for (let i = 0; i < 46; i++) { const a = i / 46 * 6.283; if (a > 1.35 && a < 1.8) continue; p.push([Math.cos(a) * 75, Math.sin(a) * 37]); } p.sort((a, b) => a[1] - b[1]); stones(c, p, 6, 6);
  });
  blit(c, wall, x, y); const ps = tot.slice(0, 12).map((k, i) => [...pilPos(i), k]).sort((a, b) => a[1] - b[1]);
  for (const [a, b, h, k] of ps) tpillar(c, x + a, y + b, h, k);
  c.restore();
}
const FS = {   // keşif yerleri
  magara: c => { shadow(c, 4, 2, 32, 13); c.fillStyle = '#9c8a66'; c.beginPath(); c.moveTo(-34, 4); c.bezierCurveTo(-34, -30, -10, -42, 6, -36); c.bezierCurveTo(30, -34, 36, -10, 34, 4); c.ellipse(0, 4, 34, 11, 0, 0, Math.PI); c.fill(); c.fillStyle = '#d8c9a2'; c.beginPath(); c.moveTo(-32, 0); c.bezierCurveTo(-30, -28, -10, -40, 4, -35); c.bezierCurveTo(-8, -26, -16, -14, -17, 6); c.fill(); c.fillStyle = '#1c0f0c'; c.beginPath(); c.moveTo(-12, 13); c.bezierCurveTo(-13, -14, 13, -18, 15, 12); c.fill(); },
  mezar: c => { shadow(c, 3, 2, 24, 10); stones(c, [[-18, -4], [0, -9], [18, -4], [-20, 4], [20, 4], [-10, 10], [10, 10]], 5, 3); for (const [x, y] of [[-7, -1], [7, -1], [0, 5]]) { ell(c, '#f4ead0', x, y - 4, 5, 4.6); ell(c, '#2a1410', x - 1.8, y - 4, 1.2, 1.3); ell(c, '#2a1410', x + 1.8, y - 4, 1.2, 1.3); } },
  terk: c => { shadow(c, 3, 2, 28, 11); poly(c, '#8a6a48', -26, 4, 2, 12, -8, -16); poly(c, '#5a3f28', 2, 12, 16, 2, -8, -16); line(c, '#5b3c20', 2, -10, 8, -5, -26); line(c, '#5b3c20', 2, 8, 10, 26, -12); ell(c, '#33261c', 22, 8, 8, 4); stones(c, [[15, 8], [22, 4], [29, 8], [22, 12]], 2.6, 2); },
  pinar: c => { ell(c, '#b8a988', 0, 0, 30, 15); ell(c, '#3f9a9c', 0, 0, 23, 11); ell(c, '#8fdcd2', -4, -2, 13, 5); stones(c, [[-24, -4], [-12, -11], [8, -12], [23, -5], [25, 5], [-22, 8]], 5, 3); },
  obsidyen: c => { shadow(c, 3, 2, 26, 11); for (const [x, y, h] of [[-14, 0, 22], [0, 4, 34], [13, 1, 24], [-4, -4, 26]]) { poly(c, '#141218', x, y, x + 9, y - 4, x + 3, y - h); poly(c, '#3a3547', x - 8, y - 3, x, y, x + 3, y - h, x - 2, y - h * .8); line(c, '#b7a8e0', 1.2, x - 1, y - h * .8, x, y - 4); } },
  resim: c => { shadow(c, 4, 2, 30, 12); poly(c, '#9c8a66', 14, 8, 30, -2, 26, -36, 12, -34); poly(c, '#e0d0a8', -28, 2, 14, 8, 12, -34, -22, -40); c.save(); c.translate(-6, -16); c.scale(2.2, 2.2); relief(c, 'boga'); c.restore(); for (const [x, y] of [[-20, -31], [4, -28]]) ell(c, '#b8402c', x, y, 2.6, 3); },
};
const findSpr = k => spr('find' + k, 90, 80, 45, 52, FS[k]);
const LEAF = [['#4b5a28', '#6f7f36', '#94a04c'], ['#4b5a28', '#6f7f36', '#94a04c'], ['#7a4a1e', '#b8702a', '#e0a040'], ['#5f6a58', '#a9b3a6', '#f2f5f2']];
const NS = {
  tree(v) { const se = (dayN() - 1) % 4, F = LEAF[se]; return spr('tree' + v + (se < 2 ? 0 : se), 70, 84, 35, 70, c => { const s = [1, .86, 1.12][v]; shadow(c, 4, 1, 20 * s, 9 * s); c.scale(s, s); poly(c, '#5a3c22', -4.500, 1, -2.4, -8, -2, -18, 2, -18, 1.8, -7, 4.500, 1, 0, 2.4); line(c, '#5a3c22', 3, -1, -14, -10, -27); line(c, '#5a3c22', 3, 0, -14, 9, -28); line(c, '#94704a', 1.2, -2.4, -1, -1.4, -9, -1.2, -16); const r = rng(91 + v * 17), P = [];
    for (const [x, y, R] of [[[-11, -28, 10], [10, -29, 11], [0, -39, 12], [-2, -26, 10]], [[-8, -26, 10], [9, -30, 10], [-1, -36, 12], [3, -25, 9]], [[-13, -30, 10], [11, -27, 11], [-4, -41, 10], [6, -38, 11], [0, -27, 11]]][v]) { ell(c, F[0], x + 1, y + 2, R, R * .82); for (let i = 0; i < 30; i++) { const a = r() * 6.283, q = Math.sqrt(r()) * R; P.push([x + Math.cos(a) * q, y + Math.sin(a) * q * .82]); } }
    P.sort((a, b) => b[1] - a[1]); for (const [x, y] of P) { const l = -x * .035 - (y + 31) * .07 + r() * .7 - .35; ell(c, l > .45 ? F[2] : l > -.35 ? F[1] : F[0], x, y, 2.3 + r() * 1.3, 1.6 + r() * .8, r() * 3); } if (se < 2) for (const [x, y] of [[-12, -24], [4, -26], [10, -33], [-3, -40], [-6, -31]]) ell(c, '#d98a5a', x, y, 1.6, 1.4); }); },
  bush(v) { return spr('bush' + v, 48, 40, 24, 28, c => { shadow(c, 2, 1, 14, 6); for (const [x, y, r] of [[-7, -5, 8], [7, -5, 8], [0, -10, 9]]) { ell(c, '#46552a', x + 1, y + 1.4, r, r * .78); const q = rng(x * 3 + 50); for (let i = 0; i < 26; i++) { const a = q() * 6.283, e = Math.sqrt(q()) * r * .92, X = Math.cos(a) * e, Y = Math.sin(a) * e * .76; ell(c, -X - Y * 1.4 + q() * 5 > 3 ? '#a3b050' : -X - Y > -4 ? '#7b8a3c' : '#5a6a30', x + X, y + Y, 2, 1.3, q() * 3); } } if (v) for (const [x, y] of [[-9, -6], [-3, -11], [3, -5], [8, -8], [0, -15], [-6, -2], [10, -3], [5, -12]]) { ell(c, '#b3263a', x, y, 2, 1.9); ell(c, '#f08a86', x - .5, y - .6, .7, .6); } }); },
  wheat(v) { return spr('wheat' + v, 48, 36, 24, 26, c => { for (let i = 0; i < 13; i++) { const x = (i * 7.3 % 22) - 11, y = (i * 5.1 % 9) - 4, h = 9 + i * 3 % 6, k = (i % 3 - 1) * 2; line(c, '#b48a34', 1.1, x, y, x + k, y - h); if (v) ell(c, '#ecc25c', x + k, y - h - 1, 1.4, 3, k * .12); } }); },
  stone(v) { return spr('stone' + v, 66, 52, 33, 36, c => { const s = [.72, .9, 1.08][v]; c.scale(s, s); shadow(c, 4, 2, 24, 11); poly(c, '#a8987a', 2, 11, 25, -1, 21, -18, 4, -10); poly(c, '#d5c8a6', -26, 0, 2, 11, 4, -10, -19, -17); poly(c, '#f4ead0', -19, -17, 4, -10, 21, -18, 0, -27); line(c, '#8a7a5a', 1, -10, 5, -7, -12); line(c, '#8a7a5a', 1, 12, 5, 13, -12); poly(c, '#c5b792', 12, 15, 24, 10, 24, 4, 13, 7); poly(c, '#ece0c0', 13, 7, 24, 4, 18, 1, 8, 4); }); },
  flint(v) { return spr('flint' + v, 60, 46, 30, 32, c => { const s = v ? 1 : .75; c.scale(s, s); shadow(c, 3, 1, 20, 9); ell(c, '#cbbd98', 0, 0, 20, 9); for (const [x, y, h] of [[-9, 0, 14], [1, 3, 20], [10, 0, 12], [-2, -4, 12]]) { poly(c, '#2b2a31', x, y, x + 7, y - 3, x + 3, y - h); poly(c, '#565766', x - 6, y - 2, x, y, x + 3, y - h, x - 2, y - h * .8); line(c, '#a9adc0', .9, x - 1, y - h * .8, x, y - 3); } }); },
  meat() { return spr('meat', 40, 30, 20, 20, c => { shadow(c, 1, 1, 12, 5); ell(c, '#8f3b2a', 0, -4, 11, 6); ell(c, '#c4624a', -2, -6, 7, 3.4); for (const x of [-4, 0, 4]) line(c, '#f0e2c8', 1.6, x, -8, x + 1.6, -1); line(c, '#f0e2c8', 2.4, 9, -4, 15, -8); }); },
};
const nodeSpr = (n, i) => { const f = n.a / n.m; return n.t === 'tree' ? NS.tree(i * 7 % 3) : n.t === 'bush' ? NS.bush(f > .3 ? 1 : 0) : n.t === 'wheat' ? NS.wheat(f > .3 ? 1 : 0) : n.t === 'stone' ? NS.stone(f > .6 ? 2 : f > .25 ? 1 : 0) : n.t === 'flint' ? NS.flint(f > .4 ? 1 : 0) : NS.meat(); };

// ---- birimler ----
const SKIN = ['#b57a4c', '#9c643c', '#c68c5c'], HIDE = { insan: '#a9713a', mizrak: '#b8482c', okcu: '#4f7a5a', saman: '#ece0c4', savasci: '#c9743a', rmizrak: '#3d3a5c', rokcu: '#5a4a78', reis: '#231d3a' };
function drawUnit(c, u, t) {
  const [x0, y0] = iso(...at(u)), d = u.f, wk = u.mv ? Math.sin(t * 11 + u.id) : 0, sw = u.act ? Math.sin(t * 9 + u.id) : 0, atk = u.sw && G.t - u.sw < .25 ? 1 : 0;
  c.save(); c.translate(x0, y0); shadow(c, 0, 0, u.team === 2 || u.k === 'kopek' ? 10 : 7, 3.4);
  c.scale(d, 1);
  if (u.k === 'kurt' || u.k === 'kopek') {
    const a = u.k === 'kurt' ? '#6d665f' : '#c08a4e', b = u.k === 'kurt' ? '#948c82' : '#e0b27a';
    for (const [x, s] of [[-6, 1], [-4, -1], [5, -1], [7, 1]]) line(c, a, 2, x, -6, x + wk * 3 * s, 0); ell(c, a, 0, -8, 9, 4); ell(c, b, 0, -9.4, 7, 2.2); line(c, a, 2.6, -8, -9, -13, -12 + wk); ell(c, a, 9 + atk * 2, -12, 3.8, 3.2); line(c, a, 2.6, 11 + atk * 2, -11.4, 14 + atk * 2, -10.6); line(c, a, 2, 7, -14, 7, -17); if (u.k === 'kurt') ell(c, '#ffd84a', 10.4 + atk * 2, -12.6, .9, .9);
  } else if (u.k === 'ceylan') {
    for (const [x, s] of [[-5, 1], [-3, -1], [4, -1], [6, 1]]) line(c, '#9a6a38', 1.5, x, -8, x + wk * 4 * s, 0); ell(c, '#c8945a', 0, -10, 7.5, 3.6); ell(c, '#f3e6cc', 0, -7.9, 6, 1.5); line(c, '#c8945a', 2.6, 6, -11, 8.6, -17); ell(c, '#c8945a', 10, -18, 2.9, 2); line(c, '#3a2818', 1.1, 8.6, -19.4, 6.6, -26); line(c, '#3a2818', 1.1, 9.8, -19.6, 9.4, -26);
  } else if (u.k === 'okuz') {
    for (const [x, s] of [[-9, 1], [-6, -1], [7, -1], [10, 1]]) line(c, '#33211a', 3, x, -8, x + wk * 3 * s, 0); ell(c, '#4b3226', 0, -13, 14, 8); ell(c, '#6b4a38', -1, -16, 11, 4); ell(c, '#3b261d', 14, -14, 5, 5); line(c, '#f0e5cc', 2.2, 14, -18, 19, -22, 21, -20); line(c, '#f0e5cc', 2.2, 12, -18, 10, -24); line(c, '#33211a', 1.6, -13, -14, -16, -5);
  } else {
    const s = u.k === 'reis' ? 1.35 : u.k === 'savasci' ? 1.12 : 1; c.scale(s, s); const sk = SKIN[u.id % 3], hd = HIDE[u.k], hair = '#2c1c14';
    const ol = 'rgba(38,16,10,.8)', bob = u.mv ? Math.abs(wk) * -.8 : 0, L1 = -2 + wk * 3.4, L2 = 2 - wk * 3.4;
    line(c, ol, 4.4, -2, -8, L1, -.4); line(c, ol, 4.4, 2, -8, L2, -.4); c.translate(0, bob); poly(c, ol, -5.4, -19, 5.4, -19, 6.6, -5.2, 0, -4.800, -6.2, -5.800); ell(c, ol, .2, -22, 5.2, 5.2); c.translate(0, -bob);
    line(c, sk, 2.6, -2, -8, L1, -1); line(c, sk, 2.6, 2, -8, L2, -1); line(c, '#5a3a22', 2.4, L1 - .3, -.4, L1 + 1.6, -.4); line(c, '#5a3a22', 2.4, L2 - .3, -.4, L2 + 1.6, -.4); c.translate(0, bob);
    poly(c, hd, -4.4, -18, 4.4, -18, 5.4, -6.4, 2, -7.4, -1, -5.8, -5, -7); poly(c, 'rgba(0,0,0,.18)', 1, -18, 4.4, -18, 5.4, -6.4, 2, -7.4); line(c, '#e8d3a4', 1.2, -4.6, -11.6, 4.8, -11.2); line(c, 'rgba(255,240,205,.4)', 1, -3.6, -17, -4, -8.6); for (const i of [-3, -.5, 2]) line(c, '#efe0bd', 1.8, i, -17.8, i + 1.4, -17.4); line(c, sk, 2.2, -3.4, -16.4, -5.4 - wk, -11.4);
    const ax = 6 + sw * 2.6 + atk * 3, ay = -14 - sw * 4;
    if (u.k === 'insan') {
      line(c, sk, 2.2, 3, -16.4, ax, ay); if (u.st === 'gather' || u.st === 'build') { line(c, '#7a5430', 1.6, ax - 1, ay + 4, ax + 3, ay - 5); poly(c, u.cr === 'food' ? '#d8b469' : '#4a4a56', ax + 1, ay - 7, ax + 6.4, ay - 5, ax + 4, ay - 1.6); } else if (u.st === 'attack') line(c, '#7a5430', 1.5, ax - 7, ay + 3, ax + 8, ay - 5);
      if (u.ca > 1) { ell(c, { food: '#c4483a', wood: '#7a5430', stone: '#e8dcbc', flint: '#3c3c48' }[u.cr], -5.6, -14, 4, 4.6); ell(c, 'rgba(255,255,255,.22)', -6.6, -15.6, 1.8, 1.8); }
    } else if (u.k === 'okcu' || u.k === 'rokcu') { line(c, sk, 2.2, 3, -16, 8, -14.6); c.strokeStyle = '#6b4320'; c.lineWidth = 1.7; c.beginPath(); c.arc(5.4, -14, 7.6, -1.15, 1.15); c.stroke(); line(c, '#eadfc4', .7, 8.5, -21, atk ? 8 : 4.6, -14, 8.5, -7); line(c, '#6b4320', 3, -5.4, -19, -3, -10); }
    else if (u.k === 'saman') { line(c, sk, 2.2, 3, -16, 7, -14); line(c, '#6b4320', 1.7, 7, 0, 7, -25); ell(c, '#ff9a3c', 7, -26, 2, 2.4); poly(c, '#5c4c40', -4, -19, -9, -8, -5, -9); poly(c, '#5c4c40', -4, -18, -7, -4, -3, -6); }
    else { const p = atk * 5; line(c, sk, 2.2, 3, -16, 7 + p, -13); line(c, '#6b4320', 1.7, -4 + p, -8, 12 + p, -21); poly(c, u.k === 'savasci' || u.k === 'reis' ? '#f0913e' : '#3a3a46', 11 + p, -22.6, 17 + p, -25, 14 + p, -19.4); if (u.k === 'savasci' || u.k === 'reis') { ell(c, '#7a4a24', 3, -11, 4.4, 5.6); ell(c, '#e08a46', 3, -11, 2, 2.6); } }
    ell(c, sk, .4, -21.6, 3.7, 3.9); ell(c, 'rgba(255,225,190,.35)', 1.6, -22, 1.8, 2.2); ell(c, '#24120c', 2.3, -21.6, .6, .8); c.fillStyle = hair; c.beginPath(); c.ellipse(-.3, -22.6, 4.3, 3.9, 0, 2.6, 6.4); c.fill(); if (u.id % 2) line(c, hair, 2.4, -3.4, -21, -4.4, -17); 
    if (u.k === 'saman') { line(c, '#e8dcc0', 1.5, -2, -25, -5, -31); line(c, '#e8dcc0', 1.5, 2, -25, 5, -31); line(c, '#e8dcc0', 1.2, -4, -29, -7, -29); line(c, '#e8dcc0', 1.2, 4, -29, 7, -29); }
    if (u.team === 1) line(c, '#d8402c', 1.6, -3.4, -23, 4, -22.6); if (u.k === 'reis') for (const i of [-3, 0, 3]) line(c, '#f4ead0', 1.6, i, -25, i * 1.5, -31);
  }
  c.restore();
}
function flame(c, x, y, s, t) {
  const f = (k, col, w, h) => { const j = calm ? 0 : Math.sin(t * 9 + k * 2) * 2.2 + Math.sin(t * 15 + k) * 1.2; c.fillStyle = col; c.beginPath(); c.moveTo(x - w * s, y); c.quadraticCurveTo(x - w * s, y - h * s * .5, x + j * s, y - (h + j) * s); c.quadraticCurveTo(x + w * s, y - h * s * .45, x + w * s, y); c.quadraticCurveTo(x, y + 4 * s, x - w * s, y); c.fill(); };
  f(1, '#d8391c', 11, 34); f(2, '#ff7a1f', 8, 26); f(3, '#ffc23d', 5, 17); f(4, '#fff3b8', 2.4, 9);
}
function smoke(c, x, y, t, s, id) { for (let i = 0; i < 5; i++) { const p = (t * .16 + i * .2 + id * .37) % 1; ell(c, `rgba(226,214,200,${Math.sin(p * 3.14) * .26 * s})`, x + p * 22 * s + Math.sin(t * .9 + i * 2 + id) * 4 * p, y - p * 52 * s, (4 + p * 11) * s, (3.4 + p * 8) * s); } }
let cloudC = null; const cloud = () => { if (!cloudC) { cloudC = mk(256, 128); const x = cloudC.getContext('2d'); for (const [a, b, q] of [[80, 66, 60], [130, 56, 58], [175, 70, 56], [120, 80, 46]]) { x.save(); x.translate(a, b); x.scale(1, .6); const g = x.createRadialGradient(0, 0, 0, 0, 0, q); g.addColorStop(0, 'rgba(40,24,30,.5)'); g.addColorStop(1, 'rgba(40,24,30,0)'); x.fillStyle = g; x.fillRect(-q, -q, q * 2, q * 2); x.restore(); } } return cloudC; };
function bar(c, x, y, w, f, col) { c.fillStyle = 'rgba(30,12,8,.75)'; c.fillRect(x - w / 2 - 1, y - 1, w + 2, 5); c.fillStyle = col; c.fillRect(x - w / 2, y, w * clamp(f, 0, 1), 3); }

// ---- kare ----
const FX = []; let fogOld = 0;
function addFx(f) { if (FX.length < 160) { f.t0 = performance.now() / 1000; FX.push(f); } }
function resize() { DPR = Math.min(2, devicePixelRatio || 1); W = innerWidth; H = innerHeight; cv.width = W * DPR; cv.height = H * DPR; nightC = mk(Math.ceil(W / 4), Math.ceil(H / 4)); nightX = nightC.getContext('2d'); }
function initRender(c) { cv = c; cx2 = c.getContext('2d', { alpha: false }); resize(); addEventListener('resize', resize); }
function fogUpdate() {
  const im = fogX.createImageData(N, N), d = im.data; for (let i = 0; i < N * N; i++) { d[i * 4] = 44; d[i * 4 + 1] = 22; d[i * 4 + 2] = 18; d[i * 4 + 3] = G.vis[i] ? 0 : G.exp[i] ? 88 : 255; } fogX.putImageData(im, 0, 0);
}
function draw(ui) {
  const t = performance.now() / 1000, c = cx2, z = cam.z; AL = ui.al === undefined ? 1 : ui.al;
  c.setTransform(DPR, 0, 0, DPR, 0, 0); c.fillStyle = '#2c1612'; c.fillRect(0, 0, W, H);
  far = z * DPR <= 1;
  const base = () => c.setTransform(DPR * z, 0, 0, DPR * z, DPR * (W / 2 - cam.x * z), DPR * (H / 2 - cam.y * z));
  base(); c.drawImage(ground, -N * TW, 0);
  const se = (dayN() - 1) % 4, tint = ['rgba(120,170,60,.1)', '', 'rgba(200,110,30,.16)', 'rgba(238,243,248,.5)'][se]; if (tint) poly(c, tint, 0, 0, N * TW, N * TH, 0, 2 * N * TH, -N * TW, N * TH);
  const vx0 = cam.x - W / 2 / z - 90, vx1 = cam.x + W / 2 / z + 90, vy0 = cam.y - H / 2 / z - 60, vy1 = cam.y + H / 2 / z + 110, on = (x, y) => x > vx0 && x < vx1 && y > vy0 && y < vy1;
  for (const [x, y] of waterT) { if ((x * 3 + y * 5) % 3) continue; const [a, b] = iso(x + .5, y + .5); if (on(a, b)) { const s = calm ? 0 : Math.sin(t * 1.3 + x + y * 2); line(c, `rgba(214,240,228,${.18 + s * .12})`, 1.4, a - 9 + s * 4, b, a + 7 + s * 4, b); const g = calm ? 0 : Math.sin(t * 2.1 + x * 5 + y * 3); if (g > .75) ell(c, `rgba(255,252,226,${(g - .75) * 3})`, a + (x * 7 % 13) - 6, b + 5, 2.4, .9); } }
  const L = [];
  for (let i = 0; i < N * N; i++) { const n = G.node[i]; if (!n || !G.exp[i]) continue; const x = i % N, y = i / N | 0, [a, b] = iso(x + .5, y + .5); if (on(a, b)) L.push([x + y + 1, 0, n, a, b, i]); }
  for (const f of G.finds) if (G.exp[ix(f.x, f.y)]) { const [a, b] = iso(f.x + .5, f.y + .5); if (on(a, b)) L.push([f.x + f.y + 1, 3, f, a, b]); }
  for (const b of G.blds) { const [x, y] = iso(b.x + b.s / 2, b.y + b.s / 2); if (on(x, y) && (b.team === 0 || G.exp[ix(b.x, b.y)])) { if (B[b.k].walk) L.push([0, 1, b, x, y]); else if (b.k === 'tapinak') L.push([b.x + b.y + 2, 1, b, x, y]); else L.push([b.x + b.y + b.s, 1, b, x, y]); } }
  for (const u of G.units) { if (u.team && !G.vis[ix(u.x | 0, u.y | 0)]) continue; const [ax, ay] = at(u), [x, y] = iso(ax, ay); if (on(x, y)) L.push([ax + ay, 2, u, x, y]); }
  L.sort((a, b) => a[0] - b[0]);
  for (const [, k, o, x, y, i] of L) {
    if (k === 3) { const g = calm ? .5 : .5 + Math.sin(t * 2.5) * .25; c.strokeStyle = `rgba(255,236,150,${g})`; c.lineWidth = 2.5; c.beginPath(); c.ellipse(x, y, 42, 21, 0, 0, 7); c.stroke(); blit(c, findSpr(o.k), x, y); }
    else if (k === 0) {
      if (ui.hov === i) ell(c, 'rgba(255,240,200,.35)', x, y, 22, 11);
      if (calm || z < .8 || (o.t !== 'tree' && o.t !== 'wheat')) blit(c, nodeSpr(o, i), x, y); else { const w = (Math.sin(t * 1.1 + x * .013 + y * .02) + Math.sin(t * 2.3 + x * .05) * .4) * (o.t === 'tree' ? .022 : .09); c.save(); c.transform(1, 0, w, 1, x, y); blit(c, nodeSpr(o, i), 0, 0); c.restore(); }
    }
    else if (k === 1) {
      if (ui.sel.has(o.id)) { c.strokeStyle = o.team ? '#ff5a3c' : '#fff3c8'; c.lineWidth = 2; const s = o.s * TW, q = s / 2; c.beginPath(); c.moveTo(x, y - q); c.lineTo(x + s, y); c.lineTo(x, y + q); c.lineTo(x - s, y); c.closePath(); c.stroke(); }
      if (o.prog < 1) { const s = o.s * TW; poly(c, 'rgba(120,84,48,.55)', x, y - s / 2, x + s, y, x, y + s / 2, x - s, y); c.save(); c.globalAlpha = .3 + .7 * o.prog; }
      if (o.k === 'tapinak') drawTemple(c, x, y, o.prog, o.prog >= 1 ? G.tot : []); else if (o.k === 'tarla') blit(c, BS.tarla(o.prog < 1 ? 0 : o.wk0 ? 2 : 1), x, y); else blit(c, BS[o.k](), x, y);
      if (o.prog < 1) { c.restore(); bar(c, x, y - o.s * 14 - 14, 44, o.prog, '#ffc23d'); }
      if (o.k === 'ocak' && G.lit) flame(c, x, y + 2, G.res.wood > 0 || dark() < .5 ? 1.15 : .5, t);
      if (!calm && z > .65 && o.team === 0 && o.prog >= 1) { if (o.k === 'ocak' && G.lit) { smoke(c, x, y - 34, t, 1, 0); for (let e = 0; e < 7; e++) { const p = (t * .45 + e * .143) % 1; ell(c, `rgba(255,${190 - p * 90 | 0},70,${(1 - p) * .9})`, x + Math.sin(t * 2 + e * 2.4) * 9 * p + (e - 3) * 2.4, y - 14 - p * 58, 1.3, 1.3); } } else if (o.k === 'kulube' && G.lit) smoke(c, x, y - 42, t, .5, o.id); }
      if (o.prog >= 1 && o.hp < maxHp(o) - 1) bar(c, x, y - o.s * 14 - 20, 44, o.hp / maxHp(o), o.team ? '#ff5a3c' : '#a8c94a');
      if (o.team === 0 && o.q.length) bar(c, x, y - o.s * 14 - 12, 44, 1 - o.q[0].l / o.q[0].s, '#7ed0c4');
    } else {
      const s = ui.sel.has(o.id); if (s) { c.strokeStyle = o.team ? '#ff5a3c' : '#fff3c8'; c.lineWidth = 1.8; c.beginPath(); c.ellipse(x, y, 11, 5.5, 0, 0, 7); c.stroke(); }
      drawUnit(c, o, t); if (s || o.hp < maxHp(o) - .5) bar(c, x, y - 38, 20, o.hp / maxHp(o), o.team === 0 ? '#a8c94a' : '#ff5a3c');
    }
  }
  for (let i = FX.length - 1; i >= 0; i--) {
    const f = FX[i], a = (t - f.t0) / (f.t === 'arrow' ? .28 : f.t === 'txt' ? 1.4 : .7); if (a >= 1) { FX.splice(i, 1); continue; }
    const [x, y] = iso(f.x, f.y);
    if (f.t === 'arrow') { const [p, q] = iso(f.tx, f.ty), h = (f.h || 16) * (1 - a) + 10 * a + Math.sin(a * 3.14) * 16, X = x + (p - x) * a, Y = y + (q - y) * a - h, n = Math.hypot(p - x, q - y) || 1; line(c, '#f4e6c2', 1.8, X, Y, X - (p - x) / n * 11, Y - (q - y) / n * 11); }
    if (f.t === 'puff') for (let k = 0; k < 7; k++) ell(c, `rgba(220,200,160,${.6 * (1 - a)})`, x + Math.cos(k * .9) * (f.r || 14) * a, y + Math.sin(k * .9) * (f.r || 14) * .5 * a - 8 * a, 5 * (1 + a), 4 * (1 + a));
    if (f.t === 'bolt') { line(c, `rgba(255,236,160,${1 - a})`, 3, x + 8, y - 300, x - 9, y - 190, x + 7, y - 110, x - 5, y - 50, x, y - 6); ell(c, `rgba(255,200,80,${.6 * (1 - a)})`, x, y, 24 * a, 12 * a); }
    if (f.t === 'ping') { c.strokeStyle = f.c || '#fff3c8'; c.globalAlpha = 1 - a; c.lineWidth = 2.5; c.beginPath(); c.ellipse(x, y, 18 * (1 - a) + 3, 9 * (1 - a) + 1.5, 0, 0, 7); c.stroke(); c.globalAlpha = 1; }
    if (f.t === 'txt') { c.globalAlpha = 1 - a * a; c.font = '700 13px "Alegreya Sans",sans-serif'; c.textAlign = 'center'; c.strokeStyle = 'rgba(44,18,12,.9)'; c.lineWidth = 3; c.strokeText(f.s, x, y - 34 - a * 22); c.fillStyle = f.c || '#fff3c8'; c.fillText(f.s, x, y - 34 - a * 22); c.globalAlpha = 1; }
  }
  const dy = dark(); if (!calm && z > .65 && dy < .5) { c.globalAlpha = .3 * (1 - dy * 2); for (let i = 0; i < 5; i++) { const w = 2 * N * TW + 900, x = (i * 937 + t * 11) % w - N * TW - 450, y = (i * 613) % (2 * N * TH); if (x + 720 > vx0 && x < vx1 && y + 360 > vy0 && y < vy1) c.drawImage(cloud(), x, y, 720, 360); } c.globalAlpha = 1; }
  // sis
  if (t - fogOld > .25) { fogOld = t; fogUpdate(); }
  c.save(); c.transform(TW, TH, -TW, TH, 0, 0); c.imageSmoothingEnabled = true; c.drawImage(fogC, 0, 0); c.restore();
  // yerleştirme hayaleti
  if (ui.ghost) { const { k, x, y } = ui.ghost, s = B[k].s, ok = canPlace(k, x, y) && can(B[k].c), [a, b] = iso(x + s / 2, y + s / 2), q = s * TW; poly(c, ok ? 'rgba(190,220,90,.45)' : 'rgba(230,60,30,.5)', a, b - q / 2, a + q, b, a, b + q / 2, a - q, b); c.globalAlpha = .75; if (k === 'tapinak') drawTemple(c, a, b, 1, []); else blit(c, k === 'tarla' ? BS.tarla(2) : BS[k](), a, b); c.globalAlpha = 1; }
  if (ui.one && ui.one.ra) { const [a, b] = iso(...ui.one.ra); line(c, '#6b4320', 2, a, b, a, b - 24); poly(c, '#d8402c', a, b - 24, a + 14, b - 19, a, b - 14); }
  // gün batımı ve gece
  const dk = dark(); c.setTransform(1, 0, 0, 1, 0, 0);
  const hr = tod(), warm = Math.max(0, 1 - Math.abs(hr - (NIGHT0 - .07)) / .1, 1 - Math.abs(hr - .04) / .06); if (warm > .01) { c.fillStyle = `rgba(255,112,36,${.2 * warm})`; c.fillRect(0, 0, cv.width, cv.height); }
  if (dk > .01) {
    const q = nightX, w = nightC.width, h = nightC.height; q.globalCompositeOperation = 'source-over'; q.clearRect(0, 0, w, h); q.fillStyle = `rgba(30,14,48,${.7 * dk})`; q.fillRect(0, 0, w, h); q.globalCompositeOperation = 'destination-out';
    const hole = (x, y, r, a) => { const [sx, sy] = toScr(x, y), R = r * TW * 1.25 * z / 4; q.save(); q.translate(sx / 4, sy / 4); q.scale(1, .55); const g = q.createRadialGradient(0, 0, 0, 0, 0, R); g.addColorStop(0, `rgba(0,0,0,${a})`); g.addColorStop(.55, `rgba(0,0,0,${a * .75})`); g.addColorStop(1, 'rgba(0,0,0,0)'); q.fillStyle = g; q.fillRect(-R, -R, R * 2, R * 2); q.restore(); };
    const fl = calm ? 1 : 1 + Math.sin(t * 7) * .012 + Math.sin(t * 11.3) * .01;
    if (G.lit) hole(HX + .5, HY + .5, lightR() * 1.15 * fl, 1); for (const b of G.blds) if (b.team === 0 && b.prog >= 1 && (b.k === 'kule' || b.k === 'kulube' || b.k === 'tapinak')) hole(b.x + b.s / 2, b.y + b.s / 2, b.k === 'tapinak' ? 5 : 3, .7); for (const b of G.blds) if (b.team === 1) hole(b.x + 1, b.y + 1, 3, .6);
    c.imageSmoothingEnabled = true; c.drawImage(nightC, 0, 0, cv.width, cv.height);
    if (G.lit) { const [sx, sy] = toScr(HX + .5, HY + .5), R = lightR() * TW * z * fl; c.save(); c.setTransform(DPR, 0, 0, DPR * .55, DPR * sx, DPR * sy); c.globalCompositeOperation = 'lighter'; const g = c.createRadialGradient(0, 0, 0, 0, 0, R); g.addColorStop(0, `rgba(255,130,40,${.34 * dk})`); g.addColorStop(1, 'rgba(255,90,20,0)'); c.fillStyle = g; c.fillRect(-R, -R, R * 2, R * 2); c.restore(); }
  }
  c.setTransform(DPR, 0, 0, DPR, 0, 0);
  if (!calm && (se === 3 || se === 2)) {   // kar ve savrulan yaprak
    c.fillStyle = se === 3 ? 'rgba(255,255,255,.8)' : 'rgba(216,132,48,.75)'; const n = se === 3 ? 90 : 16;
    for (let i = 0; i < n; i++) { const r = 1 + i % 3 * .7, x = ((i * 137.5 + Math.sin(t * .8 + i) * 26 + t * (se === 3 ? 14 : 46) - cam.x * z * .4) % W + W) % W, y = ((i * 71.3 + t * (34 + i % 5 * 9) - cam.y * z * .4) % H + H) % H; if (se === 3) { c.fillRect(x, y, r * 1.4, r * 1.4); } else { c.beginPath(); c.ellipse(x, y, 4, 1.8, t * 2 + i, 0, 7); c.fill(); } }
  }
  if (ui.box) { const b = ui.box; c.fillStyle = 'rgba(255,243,200,.14)'; c.strokeStyle = '#fff3c8'; c.lineWidth = 1.5; c.fillRect(b[0], b[1], b[2] - b[0], b[3] - b[1]); c.strokeRect(b[0], b[1], b[2] - b[0], b[3] - b[1]); }
}
function drawMini(m) {
  const c = m.getContext('2d'), w = m.width, h = m.height, k = w / (2 * N); c.setTransform(1, 0, 0, 1, 0, 0); c.fillStyle = '#2c1612'; c.fillRect(0, 0, w, h);
  c.imageSmoothingEnabled = true; c.drawImage(miniC, 0, 0, w, h); c.setTransform(k, h / (2 * N), -k, h / (2 * N), w / 2, 0);
  for (let i = 0; i < N * N; i++) { const n = G.node[i]; if (n && G.exp[i]) { c.fillStyle = { tree: '#5c6b2c', bush: '#b3263a', wheat: '#ecc25c', stone: '#fff8e4', flint: '#2b2a31', meat: '#8f3b2a' }[n.t]; c.fillRect(i % N, i / N | 0, 1, 1); } }
  c.drawImage(fogC, 0, 0);
  for (const b of G.blds) if (b.team === 0 || G.exp[ix(b.x, b.y)]) { c.fillStyle = b.team ? '#ff4a2c' : '#fff3c8'; c.fillRect(b.x - .4, b.y - .4, b.s + .8, b.s + .8); }
  for (const f of G.finds) if (G.exp[ix(f.x, f.y)]) { c.fillStyle = '#6ff0e0'; c.fillRect(f.x - 1, f.y - 1, 3, 3); }
  if (G.campT <= 0 && G.raidN) { c.fillStyle = '#ff4a2c'; c.fillRect(G.camp[0] - 1, G.camp[1] - 1, 3.5, 3.5); }
  for (const u of G.units) if (u.team === 0 || G.vis[ix(u.x | 0, u.y | 0)]) { c.fillStyle = u.team === 0 ? '#ffb13d' : u.team === 1 || u.k === 'kurt' ? '#ff2c10' : '#e8d9b0'; c.fillRect(u.x - .7, u.y - .7, 1.5, 1.5); }
  c.setTransform(1, 0, 0, 1, 0, 0); c.strokeStyle = '#fff3c8'; c.lineWidth = 2; const sx = w / (2 * N * TW), sy = h / (2 * N * TH); c.strokeRect((cam.x - W / 2 / cam.z) * sx + w / 2, (cam.y - H / 2 / cam.z) * sy, W / cam.z * sx, H / cam.z * sy);
}

// ---- giriş tablosu: alacakaranlıkta Göbeklitepe ----
function drawTitle(cvs) {
  const w = cvs.width = cvs.clientWidth * DPR, h = cvs.height = cvs.clientHeight * DPR, c = cvs.getContext('2d'), r = rng(7), hz = h * .5;
  let g = c.createLinearGradient(0, 0, 0, hz); g.addColorStop(0, '#5d2a4a'); g.addColorStop(.45, '#c04a35'); g.addColorStop(.8, '#f08a3c'); g.addColorStop(1, '#ffc76a'); c.fillStyle = g; c.fillRect(0, 0, w, h);
  const S = Math.min(w, h * 1.5) / 1000, px = w * .5;
  ell(c, '#ffe2a0', w * .74, hz - 34 * S, 62 * S, 62 * S);
  for (let i = 0; i < 40; i++) { const a = r(); ell(c, `rgba(255,235,200,${.3 + r() * .5})`, r() * w, a * a * hz * .5, 1.5 * S, 1.5 * S); }
  for (const [y, a, col] of [[-18, 46, '#c9683f'], [6, 34, '#a24a36'], [34, 26, '#7d3330']]) { c.fillStyle = col; c.beginPath(); c.moveTo(0, h); for (let x = 0; x <= w; x += 8) c.lineTo(x, hz + (y - Math.sin(x / S / 170 + a) * a * .6 - Math.sin(x / S / 71 + a * 2) * a * .25) * S); c.lineTo(w, h); c.fill(); }
  g = c.createLinearGradient(0, hz, 0, h); g.addColorStop(0, '#8d4a2c'); g.addColorStop(1, '#3c1a16'); c.fillStyle = g; c.beginPath(); c.moveTo(0, h); c.lineTo(0, hz + 100 * S); c.quadraticCurveTo(px, hz + 10 * S, w, hz + 110 * S); c.lineTo(w, h); c.fill();
  c.save(); c.translate(px, hz + 150 * S); c.scale(S * 1.1, S * 1.1);
  ell(c, '#6a3421', 0, 0, 400, 78); ell(c, '#a5683c', 0, 4, 370, 68); const gl = c.createRadialGradient(0, 14, 0, 0, 14, 330); gl.addColorStop(0, 'rgba(255,190,90,.95)'); gl.addColorStop(1, 'rgba(255,120,40,0)'); c.save(); c.beginPath(); c.ellipse(0, 4, 370, 68, 0, 0, 7); c.clip(); c.fillStyle = gl; c.fillRect(-370, -80, 740, 170); c.restore();
  const ks = Object.keys(TOT); [[-300, -26, 130], [-190, -52, 122], [190, -52, 122], [300, -26, 130]].forEach((p, i) => tpillar(c, ...p, ks[i + 3])); tpillar(c, -92, -6, 270, 'tilki'); tpillar(c, 92, -6, 270, 'boga');
  c.restore(); c.save(); c.translate(px, hz + 172 * S); c.scale(S * 1.9, S * 1.9); for (const [x, y] of [[-22, 0], [-14, 6], [0, 8], [14, 6], [22, 0]]) stones(c, [[x, y]], 6, 4); flame(c, 0, 4, 1.35, 1); c.restore();
  c.save(); c.translate(px, hz + 176 * S); c.scale(S * 2.5, S * 2.5); const old = G; G = { t: 0 };
  for (const [x, y, f, k, id] of [[-74, 14, 1, 'saman', 2], [-50, 24, 1, 'insan', 3], [54, 22, -1, 'insan', 4], [80, 12, -1, 'mizrak', 1], [-104, 6, 1, 'okcu', 5], [106, 20, -1, 'kopek', 6]]) { const u = { x: (x / TW + y / TH) / 2, y: (y / TH - x / TW) / 2, f, k, id, team: 0, st: 'idle' }; drawUnit(c, u, 0); } G = old; c.restore();
}
