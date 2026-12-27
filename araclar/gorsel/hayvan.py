"""Dört ayaklılar: koni kapsüllerin yumuşak birleşimi. Baş +X yönünde, ölçü birimi kare."""
from kit import *
from skimage.measure import marching_cubes

def yogur(K, renkler, h=.012, yum=.02, pay=.04):
    """K: [(p0,p1,r0,r1,renkNo[,yumuşaklık])]; tek deri hâlinde ağ döndürür (V,F,renk)"""
    P0 = np.array([k[0] for k in K], float); P1 = np.array([k[1] for k in K], float); R0 = np.array([k[2] for k in K]); R1 = np.array([k[3] for k in K]); lo = np.minimum(P0, P1).min(0) - max(R0.max(), R1.max()) - pay; hi = np.maximum(P0, P1).max(0) + max(R0.max(), R1.max()) + pay
    ax = [np.arange(a, b + h, h) for a, b in zip(lo, hi)]; X = np.stack(np.meshgrid(*ax, indexing='ij'), -1).astype('f4'); D = np.full(X.shape[:3], 9, 'f4')
    def uz(X, i):
        d = (P1[i] - P0[i]).astype('f4'); L = float(d @ d) + 1e-9; t = np.clip(((X - P0[i].astype('f4')) @ d) / L, 0, 1); return np.linalg.norm(X - P0[i].astype('f4') - t[..., None] * d, axis=-1) - (R0[i] + (R1[i] - R0[i]) * t)
    for i in range(len(K)):
        q = uz(X, i); y = K[i][5] if len(K[i]) > 5 else yum; m = np.clip(.5 + .5 * (D - q) / y, 0, 1); D = D * (1 - m) + q * m - y * m * (1 - m)
    V, F, _, _ = marching_cubes(D, 0); V = V * h + lo; W = np.stack([np.exp(-np.clip(uz(V, i), -.02, 1) / (.012 if R0[i] > .03 else .005)) for i in range(len(K))], 1); W /= W.sum(1, keepdims=True); C = np.array([renkler[k[4]] for k in K]); return V, F[:, ::-1], W @ C

# boy: omuz yüksekliği. ölçüler omuz yüksekliğine oranla
TUR = dict(
    at=dict(H=.64, uz=.98, gog=.20, bel=.165, sag=.19, bo=(.30, .46), br=(.15, .085), bas=.36, bar=(.085, .05), bac=.052, kuy='at', kul=.10),
    okuz=dict(H=.70, uz=1.08, gog=.27, bel=.24, sag=.21, bo=(.20, .02), br=(.21, .15), bas=.32, bar=(.115, .075), bac=.066, kuy='ip', kul=.10, boynuz='okuz'),
    kurt=dict(H=.34, uz=1.15, gog=.21, bel=.15, sag=.17, bo=(.28, .22), br=(.17, .13), bas=.36, bar=(.115, .05), bac=.055, kuy='kurt', kul=.16, sivri=1),
    kopek=dict(H=.31, uz=1.05, gog=.20, bel=.13, sag=.15, bo=(.24, .30), br=(.13, .11), bas=.36, bar=(.11, .055), bac=.05, kuy='kopek', kul=.15, sivri=1),
    ceylan=dict(H=.38, uz=.95, gog=.17, bel=.14, sag=.15, bo=(.22, .46), br=(.10, .065), bas=.27, bar=(.07, .035), bac=.03, kuy='kisa', kul=.15, boynuz='ceylan'),
    koyun=dict(H=.32, uz=.95, gog=.27, bel=.28, sag=.27, bo=(.16, .16), br=(.17, .12), bas=.28, bar=(.085, .055), bac=.045, kuy='kisa', kul=.13, yun=1),
    keci=dict(H=.33, uz=.95, gog=.20, bel=.20, sag=.19, bo=(.18, .28), br=(.12, .085), bas=.28, bar=(.08, .045), bac=.042, kuy='kisa', kul=.13, boynuz='keci'),
)
DON = dict(at=[('#7a4526', '#1d120c', '#2a1810', '#8a5230'), ('#4a2c1c', '#120c08', '#1a100a', '#55341f'), ('#b88a52', '#e6d3a8', '#6b4a2a', '#c99a60'), ('#2e2420', '#100c0a', '#14100e', '#3a2e28'), ('#a39888', '#5e564c', '#4a433c', '#b5aa9a')],
    okuz=[('#33231a', '#17100c', '#1c130e', '#463024')], kurt=[('#6b645a', '#3e3934', '#4a4540', '#b3a894')], kopek=[('#a8713a', '#8a5a2c', '#8f5d2e', '#dcb886'), ('#5a4232', '#2c1f18', '#3a2a20', '#a58a6a')], ceylan=[('#b87f45', '#3a2a1c', '#a06c38', '#efe2c8')], koyun=[('#d8ccb0', '#c8bb9c', '#4a3a2c', '#e6dcc4')], keci=[('#6d4a30', '#2a1c14', '#3a281c', '#8a6242'), ('#d5c9b2', '#a99c84', '#8a7a62', '#e6dcc8')])

def hayvan(tur, faz=None, vur=0, otla=0, don_=0, seed=0, p=(0, 0, 0), yon=0., olcek=1., h=None, yat=0, kos=1.):
    """faz: 0-1 yürüyüş evresi (None: durur)"""
    t = TUR[tur]; H = t['H'] * olcek; D = [hexc(x) for x in DON[tur][don_ % len(DON[tur])]]; R = [D[0], D[1], D[2], D[3], hexc('#15100d'), hexc('#d9cdb4')]; r = rs(seed); K = []; E = lambda a, b, r0, r1, c=0, y=None: K.append((np.array(a, float) * H, np.array(b, float) * H, r0 * H, r1 * H, c, (y or .05) * H))
    L = t['uz']; zc = 1 - t['gog'] * .95; xg, xs = L * .36, -L * .38; hop = 0 if faz is None else .02 * math.sin(faz * 4 * math.pi) * kos
    zg, zs = zc + hop, 1 - t['sag'] * 1.0 - hop; E((xg, 0, zg), (0, 0, (zg + zs) / 2 - .02), t['gog'], t['bel'], 0, .1); E((0, 0, (zg + zs) / 2 - .02), (xs, 0, zs), t['bel'], t['sag'], 0, .1); E((xg * .8, 0, zg - t['gog'] * .5), (xs * .7, 0, zs - t['bel'] * .3), t['gog'] * .5, t['bel'] * .55, 3, .08)
    if tur == 'okuz': E((xg * .8, 0, 1.02), (xg * .3, 0, .98), .13, .1, 1, .12)
    if tur in ('kurt', 'ceylan', 'kopek'): E((xg * .8, 0, zg + t['gog'] * .72), (xs * .9, 0, zs + t['sag'] * .66), t['gog'] * .36, t['sag'] * .40, 1 if tur == 'kurt' else 0, .06)
    # boyun ve baş
    bx, bz = t['bo']; b0 = np.array([xg + .04, 0, zg + t['gog'] * .45]); b1 = b0 + [bx + vur * .08, 0, bz - vur * .12]
    if otla: b1 = b0 + [bx + .22, 0, -(b0[2] - .16)]
    E(b0, b1, t['br'][0], t['br'][1], 0, .08); ey = -.55 if not otla else -.25; bd = np.array([math.cos(ey), 0, math.sin(ey)]) if bz > .1 else np.array([.92, 0, -.39]); m = b1 + bd * t['bas']; E(b1, b1 + bd * t['bas'] * .45, t['bar'][0], t['bar'][0] * .85, 0, .03); E(b1 + bd * t['bas'] * .4, m, t['bar'][0] * .8, t['bar'][1], 3 if tur in ('kurt', 'kopek', 'okuz') else 0, .03); E(m, m + bd * .02, t['bar'][1] * .75, t['bar'][1] * .6, 4, .01)
    up = np.array([-bd[2], 0, bd[0]]);
    for s in (-1, 1):
        q = b1 + up * t['bar'][0] * .7 + [0, s * t['bar'][0] * .6, 0]; k = t['kul']; e = q + up * k * (1 if t.get('sivri') or tur == 'at' else .25) + [-.02, s * k * (.2 if t.get('sivri') or tur == 'at' else .85), 0]; E(q, e, .035 if tur != 'koyun' else .04, .012, 1 if tur in ('kurt',) else 0, .015); g = b1 + bd * t['bas'] * .28 + up * t['bar'][0] * .45 + [0, s * t['bar'][0] * .78, 0]; E(g, g, .02, .02, 4, .004)
        bz_ = t.get('boynuz')
        if bz_ == 'okuz':
            w = q + up * .02; prev = w
            for i in range(1, 6): a = i / 5; n = w + np.array([.05 + .20 * a ** 2, s * (.30 * math.sin(a * 2.0)), .02 + .30 * a ** 2]); E(prev, n, .042 * (1.1 - a + .1), .042 * (1.1 - a), 5, .006); prev = n
        if bz_ in ('ceylan', 'keci'):
            w = q; prev = w; B = .42 if bz_ == 'ceylan' else .36
            for i in range(1, 6): a = i / 5; n = w + np.array([-(.10 if bz_ == 'ceylan' else .24) * math.sin(a * 2.6) , s * .07 * math.sin(a * 2.2), B * a * (1 if bz_ == 'ceylan' else .75)]); E(prev, n, .026 * (1.15 - a), .026 * (1.05 - a), 4, .006); prev = n
    # kuyruk
    k0 = np.array([xs - t['sag'] * .85, 0, zs + t['sag'] * .55]); sl = 0 if faz is None else .06 * math.sin(faz * 6.283)
    if t['kuy'] == 'at': E(k0, k0 + [-.12, sl, -.16], .04, .062, 1, .03); E(k0 + [-.12, sl, -.16], k0 + [-.14, sl * 1.6, -.52], .062, .025, 1, .03)
    elif t['kuy'] == 'ip': E(k0, k0 + [-.05, sl, -.42], .025, .018, 0); E(k0 + [-.05, sl, -.42], k0 + [-.04, sl, -.56], .035, .02, 1)
    elif t['kuy'] == 'kurt': E(k0, k0 + [-.2, sl, -.2], .055, .085, 0, .03); E(k0 + [-.2, sl, -.2], k0 + [-.3, sl, -.42], .08, .03, 1, .03)
    elif t['kuy'] == 'kopek': E(k0, k0 + [-.16, sl, .14], .045, .045, 0, .02); E(k0 + [-.16, sl, .14], k0 + [-.08, sl * 2, .34], .045, .025, 0, .02)
    else: E(k0, k0 + [-.07, sl, -.07], .045, .035, 5 if tur == 'ceylan' else 0, .02)
    # bacaklar
    for i, (x, z, on) in enumerate(((xg, zg, 1), (xg, zg, 1), (xs, zs, 0), (xs, zs, 0))):
        s = 1 if i % 2 == 0 else -1; g = t['gog'] if on else t['sag']; A = np.array([x + (.0 if on else -.02), s * g * .52, z - g * .2]); a = 0; kv = 0
        if faz is not None:
            f = (faz + (0, .5, .75, .25)[i]) * 2 * math.pi; a = .48 * kos * math.sin(f); kv = max(0, math.cos(f)) * .95 * kos
        L1 = (A[2]) * .5; L2 = A[2] - L1 - .02; yb = 1 if on else -1
        if on: a1 = a + .04; a2 = a1 - .04 - kv
        else: a1 = a + .30; a2 = a1 - .55 - kv * .8; L1 *= 1.02; L2 = (A[2] - .02 - L1 * math.cos(.30)) / math.cos(.25)
        B = A + [math.sin(a1) * L1, 0, -math.cos(a1) * L1]; C = B + [math.sin(a2) * L2, 0, -math.cos(a2) * L2]; b = t['bac']
        E(A, B, b * (2.1 if on else 2.6) * (1.0 if tur != 'ceylan' else 1.25), b * 1.05, 0, .06); E(B, C, b * 1.05, b * .72, 2, .02); E(C + [.0, 0, .008], C + [.035, 0, -.0], b * .78, b * .80, 4, .008)
    V, F, C = yogur(K, R, h or max(.007, H * .02), .02)
    if t.get('yun'): q = V / H; V = V + np.where((q[:, 2] > .42) & (q[:, 0] < xg + .22), 1, 0)[:, None] * (np.sin(q * 46).prod(1, keepdims=True) * .012 * H) * np.sign(V - V.mean(0))
    # yele
    ag = Ag()
    if tur == 'at':
        for i in range(60): u = i / 60; q = (b0 + [-.06, 0, .10]) * (1 - u) + (b1 + up * .08) * u; A = np.array([q + [r.rand() * .03, (r.rand() - .5) * .03, .03]]); B = A + [-.05 - .05 * r.rand(), .05 + .05 * r.rand() - (.12 if i % 2 else 0), -.10 - .07 * r.rand()]; serit(ag, A * H, B * H, .06 * H, R[1], [1, -1, .8])
    if yat: M_ = don(math.pi / 2 * .93, 0, 0); V = V @ M_.T; V[:, 2] -= V[:, 2].min(); ag.v = [q @ M_.T + [0, 0, .1 * H] for q in ag.v]
    Rz = donz(yon); return V @ Rz.T * 1. + np.array(p), F, C, [((q @ Rz.T) + np.array(p), None) for q in ag.v], ag, (b0 * H, b1 * H, bd, zg * H, xs * H)

def koy(ag, *a, malz=None, **k):
    V, F, C, _, y, _ = hayvan(*a, **k); ag.ek(V, F.tolist(), C)
    if y.n: yn = k.get('yon', 0.); ag.ek(np.concatenate(y.v) @ donz(yn).T + np.array(k.get('p', (0, 0, 0))), y.f, np.concatenate(y.c))

def tek(tur, k, faz=-1, don_=0, vur=0, otla=0):
    ag = Ag(); koy(ag, tur, None if faz < 0 else faz / 8, don_=don_, vur=vur, otla=otla, yon=math.radians(-45 + 45 * k)); ag.bitir('deri', yumusak=True)
def surusu():
    ag = Ag()
    for i, t in enumerate(('at', 'okuz', 'kurt', 'kopek', 'ceylan', 'koyun', 'keci')): koy(ag, t, None if i % 2 else .1, p=((i % 4) * .9 - 1.6 + (i // 4) * .9, (i % 4) * .9 - 1.2 - (i // 4) * .9 , 0), yon=math.radians(45))
    ag.bitir('deri', yumusak=True)
