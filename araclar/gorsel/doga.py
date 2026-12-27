from kit import *
from scipy.spatial import ConvexHull
YAP = {0: ['#5f7a30', '#4d6828', '#7d9440', '#8fa04a'], 1: ['#5a6e2c', '#4a5d25', '#74863a', '#879146'], 2: ['#b5702a', '#9a5a22', '#d1963c', '#c4822e'], 3: ['#6b5a40']}

def yapraklar(ag, P, N, r, L, boy=.05, en=.028):
    """P noktalarında, N dışa bakan yönde yaprak karoları"""
    n = len(P); d = N + r.normal(0, .55, (n, 3)); d /= np.linalg.norm(d, axis=1, keepdims=True); d[:, 2] -= .25; e = np.cross(d, r.normal(0, 1, (n, 3))); e /= np.linalg.norm(e, axis=1, keepdims=True) + 1e-9; b = boy * (.6 + .8 * r.rand(n, 1)); w = en * (.6 + .8 * r.rand(n, 1)); V = np.stack([P, P + d * b * .5 + e * w, P + d * b, P + d * b * .5 - e * w], 1).reshape(-1, 3); ag.ek(V, [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(n)], np.repeat(secr(r, [hexc(x) for x in L], n), 4, 0))

def govde(W, r, H, R, dalN, yay, renk='#5e4630', bas=.32):
    """gövde ve dallar; dal uçlarını döndürür"""
    c = hexc(renk); P = [np.array([0, 0, -.02])]; d = np.array([0, 0, 1.]);
    for i in range(5): d = d + r.normal(0, .16, 3) * [1, 1, .2]; d /= np.linalg.norm(d); P.append(P[-1] + d * H / 5)
    dal(W, P, [R * 1.5, R, R * .85, R * .7, R * .5, R * .3], c, 9, .25, r); uc = [P[-1]]
    for i in range(6): a = i / 6 * 6.28 + r.rand(); dal(W, [(0, 0, .05), (math.cos(a) * R * 1.4, math.sin(a) * R * 1.4, .02), (math.cos(a) * R * 2.6, math.sin(a) * R * 2.6, -.02)], [R * .6, R * .45, R * .1], c, 6, .1, r)
    for i in range(dalN):
        t = bas + (1 - bas) * (i + .3) / dalN; k = t * 5; j = min(4, int(k)); q = P[j] + (P[j + 1] - P[j]) * (k - j); a = i * 2.4 + r.rand(); u = np.array([math.cos(a), math.sin(a), .75 + r.rand() * .4]); u /= np.linalg.norm(u); L = yay * (1.1 - .45 * t) * (.8 + .4 * r.rand()); m = q + u * L * .55 + [0, 0, .02]; e = q + u * L + [0, 0, .05]; dal(W, [q, m, e], [R * .5, R * .32, R * .12], c, 6, .2, r); uc += [e, m * .5 + e * .5]
        for _ in range(2): v = u + r.normal(0, .5, 3); v /= np.linalg.norm(v); f = m + v * L * .5; dal(W, [m, f], [R * .24, R * .07], c, 5, .1, r); uc.append(f)
    return uc

def tac(Y, r, uc, L, top=.2, sik=420, boy=.055, en=.03, bas=.72):
    for q in uc:
        R = top * (.75 + .5 * r.rand()); N = r.normal(0, 1, (sik, 3)); N /= np.linalg.norm(N, axis=1, keepdims=True); P = np.asarray(q) + N * R * (r.rand(sik, 1) ** .35) * [1, 1, bas]; yapraklar(Y, P, N, r, L, boy, en)

def tree(v, se):
    r = rs(91 + v * 17); W = Ag(); Y = Ag(); H = (1.02, .84, 1.16)[v]; uc = govde(W, r, H, (.06, .05, .066)[v], (7, 6, 8)[v], (.42, .36, .46)[v])
    if se < 3: tac(Y, r, uc, YAP[se], (.19, .17, .2)[v], 190 if se == 2 else 260)
    else: # kış: çıplak ince dallar
        for q in uc:
            for _ in range(7): u = r.normal(0, 1, 3); u[2] = abs(u[2]) + .4; u /= np.linalg.norm(u); e = q + u * .2 * (.6 + r.rand()); dal(W, [q, (q + e) / 2 + r.normal(0, .015, 3), e], [.009, .006, .002], hexc('#6a5440'), 4)
    Y.bitir('yaprak'); W.bitir('ahsap')

def ardic(v):
    r = rs(v * 9); W = Ag(); Y = Ag(); H = 1.62 if v > 3 else 1.32; dal(W, [(0, 0, -.02), (.02, .01, .3), (0, 0, H * .9)], [.07, .05, .01], hexc('#5a4030'), 8, .2, r)
    for i in range(46):
        t = (i + .5) / 46; z = .16 + (H - .16) * t; R = .36 * (1 - t) ** .75 * min(1, .55 + t * 3) + .04; a = i * 2.4; q = np.array([math.cos(a) * R * .55, math.sin(a) * R * .55, z]); n = 210; N = r.normal(0, 1, (n, 3)); N /= np.linalg.norm(N, axis=1, keepdims=True); P = q + N * (.10 + .10 * (1 - t)) * r.rand(n, 1) ** .4 * [1, 1, .8]; yapraklar(Y, P, N * .7 + [0, 0, .7], r, ['#3c5230', '#2f4428', '#4d6638', '#5c7444'], .05, .012)
    Y.bitir('yaprak'); W.bitir('ahsap')

def bush(v):
    r = rs(50); W = Ag(); Y = Ag(); uc = [np.array([math.cos(a) * d, math.sin(a) * d, z]) for a, d, z in ((0, .15, .14), (1.3, .16, .16), (2.6, .15, .13), (3.9, .16, .15), (5.2, .15, .14), (0, 0, .27), (2, .06, .24))]
    for q in uc: dal(W, [(0, 0, 0), q], [.016, .006], AHSAP, 5)
    tac(Y, r, uc, ['#61782f', '#4e6428', '#7e9040', '#6b8236'], .13, 230, .045, .024, .85); Y.bitir('yaprak'); W.bitir('ahsap')
    if v:
        B = Ag();
        for i in range(70): q = uc[i % 7]; N = r.normal(0, 1, 3) + [.5, -.5, .5]; N /= np.linalg.norm(N); tas(B, q + N * .125, (.0155,) * 3, hexc('#a01f30'), r, 1, 0)
        B.bitir('comlek', yumusak=True)

def basak(ag, r, X, Y, h, sari, u=1.):
    n = len(X); A = np.stack([X, Y, np.zeros(n)], 1); B = A + np.stack([r.normal(.02, .025, n), r.normal(.0, .025, n), h * (.8 + .35 * r.rand(n))], 1); L = ['#b98f3e', '#cfa650', '#a67c32'] if sari else ['#6f8434', '#879a40', '#5c722c']; serit(ag, A, B, .010, secr(r, [hexc(x) for x in L], n) * .8, [.6, -.6, .4])
    m = A * .55 + B * .45; serit(ag, m, m + np.stack([r.normal(0, .05, n), r.normal(0, .05, n), .03 + r.rand(n) * .03], 1), .012, secr(r, [hexc(x) for x in L], n) * .75, [.6, -.6, .4])
    if sari: d = np.stack([r.normal(.018, .015, n), r.normal(0, .015, n), np.full(n, .06)], 1); serit(ag, B, B + d, .026, secr(r, [hexc(x) for x in ('#dcb35a', '#e6c26c', '#c99a42')], n), [.6, -.6, .4]); serit(ag, B + d * .6, B + d * 1.7, .008, hexc('#e6cf8c'), [.6, -.6, .4])

def wheat(v):
    r = rs(5); ag = Ag(); n = 170; a = r.rand(n) * 6.28; e = np.sqrt(r.rand(n)) * .27; basak(ag, r, np.cos(a) * e, np.sin(a) * e, .34 if v else .12, v or 1); ag.bitir('saz')

def kaya(ag, p, ol, r, renk, n=16, puf=1):
    """köşeli kireçtaşı: rastgele noktaların kabuğu, yüzü hafif pürüzlü"""
    Q = r.normal(0, 1, (n, 3)); Q /= np.linalg.norm(Q, axis=1, keepdims=True); Q *= .85 + .3 * r.rand(n, 1); h = ConvexHull(Q); c = Q.mean(0); T = Q[h.simplices]; F = []; V = []
    for t in T:
        if np.cross(t[1] - t[0], t[2] - t[0]) @ (t.mean(0) - c) < 0: t = t[::-1]
        m = 5; ix = {}
        for i in range(m + 1):
            for j in range(m + 1 - i): ix[i, j] = len(V); V.append(t[0] + (t[1] - t[0]) * i / m + (t[2] - t[0]) * j / m)
        for i in range(m):
            for j in range(m - i):
                F.append((ix[i, j], ix[i + 1, j], ix[i, j + 1]));
                if i + j < m - 1: F.append((ix[i + 1, j], ix[i + 1, j + 1], ix[i, j + 1]))
    V = np.array(V); f = r.normal(0, 4, (3, 3)); V = V * (1 + .035 * puf * np.sin(V @ f + 2).sum(1, keepdims=True) + .015 * puf * np.sin(V @ f * 3.1).sum(1, keepdims=True)); V[:, 2] = np.maximum(V[:, 2], -.45); ag.ek(V * ol + np.array(p) + [0, 0, .42 * ol[2]], F, np.asarray(renk) * (.9 + .2 * r.rand()))

KR = ['#bdb08d', '#ab9d7b', '#cabd9b']
def otcuk(r, p, n=40, R=.12, h=.12, L=('#7a8038', '#93913f', '#b3a052', '#5f6a2e')):
    ag = Ag(); a = r.rand(n) * 6.28; e = np.sqrt(r.rand(n)) * R; A = np.stack([p[0] + np.cos(a) * e, p[1] + np.sin(a) * e, np.zeros(n)], 1); B = A + np.stack([r.normal(0, h * .35, n), r.normal(0, h * .35, n), h * (.5 + .7 * r.rand(n))], 1); serit(ag, A, B, .014, secr(r, [hexc(x) for x in L], n), [.6, -.6, .4]); ag.bitir('saz')
def stone(v):
    r = rs(7 + v); T = Ag(); s = (.66, .84, 1.0)[v]; kaya(T, (.02, .08, 0), (.36 * s, .34 * s, .27 * s), r, hexc(KR[0]), 30)
    kaya(T, (-.24 * s, -.12 * s, 0), (.21 * s, .22 * s, .17 * s), r, hexc(KR[2]), 24)
    if v: kaya(T, (.27, -.16, 0), (.19 * s, .20 * s, .15 * s), r, hexc(KR[1]), 24)
    if v > 1: kaya(T, (.02, -.32, 0), (.14, .13, .10), r, hexc(KR[0]), 20); kaya(T, (.30, .20, 0), (.20, .18, .22), r, hexc(KR[2]), 22)
    for i in range(9 + v * 4): a = r.rand() * 6.28; e = .36 + .16 * r.rand(); q = .02 + .035 * r.rand(); kaya(T, (math.cos(a) * e * s, math.sin(a) * e * s, 0), (q, q, q * .8), r, hexc(KR[i % 3]), 12)
    T.bitir('tas'); otcuk(r, (.32 * s, .1), 30); otcuk(r, (-.28 * s, -.28 * s), 26)
def flint(v):
    r = rs(3 + v); T = Ag(); C = Ag(); s = 1 if v else .72; kaya(T, (0, .04, -.03), (.33 * s, .30 * s, .14 * s), r, hexc('#cbbd98'), 14)
    for i in range(22 if v else 12):
        a = r.rand() * 6.28; e = math.sqrt(r.rand()) * .25 * s; h = (.10 + .16 * r.rand()) * s; q = np.array([math.cos(a) * e, math.sin(a) * e, .02]); w = .035 + .035 * r.rand(); d = np.array([math.cos(a) * .3, math.sin(a) * .3, 1]); n = 5; B = [q + [math.cos(k / n * 6.28) * w, math.sin(k / n * 6.28) * w, 0] for k in range(n)]; M = [q + d * h * .55 + [math.cos(k / n * 6.28 + .3) * w * .95, math.sin(k / n * 6.28 + .3) * w * .95, 0] for k in range(n)]; C.ek(B + M + [q + d * h + [w * .3, 0, 0]], [(k, (k + 1) % n, (k + 1) % n + n, k + n) for k in range(n)] + [(k + n, (k + 1) % n + n, 2 * n) for k in range(n)], hexc(('#2e2d34', '#3d3b42', '#4b4a50')[i % 3]))
    for i in range(12): a = r.rand() * 6.28; e = .3 + .1 * r.rand(); kaya(T, (math.cos(a) * e * s, math.sin(a) * e * s, 0), (.03, .03, .025), r, hexc(KR[i % 3]), 8)
    T.bitir('tas'); C.bitir('cakmak')
def meat():
    r = rs(1); T = Ag(); K = Ag(); tas(T, (0, 0, .09), (.2, .13, .09), hexc('#8a3226'), r, .8, .12); tas(T, (-.1, -.06, .10), (.1, .08, .06), hexc('#a8483a'), r, .8, .1)
    for i in range(5): x = -.10 + i * .055; dal(K, [(x, .13, .06), (x, .05, .19), (x, -.08, .185), (x, -.14, .08)], .010, hexc('#e6d8bc'), 6)
    dal(K, [(.17, 0, .1), (.32, .05, .13)], [.02, .016], hexc('#eadfc6'), 8); tas(K, (.335, .055, .135), (.028, .03, .025), hexc('#eadfc6'), r, 1); T.bitir('et', yumusak=True); K.bitir('comlek', yumusak=True)
def elma_(W, Y, B, r, p, s, se, dolu):
    w, y = Ag(), Ag(); uc = govde(w, r, .62, .045, 6, .32, '#6a5038', .4); p = np.array([*p, 0.])
    if se < 3:
        tac(y, r, uc, YAP[se] if se else ['#6f8a38', '#7f9a44', '#5f7a30'], .165, 230, .05, .027)
        if se == 0: # bahar çiçeği
            for q in uc: N = r.normal(0, 1, (60, 3)); N /= np.linalg.norm(N, axis=1, keepdims=True); yapraklar(y, q + N * .16 * [1, 1, .75], N, r, ['#f6e6e6', '#f2ccd2', '#fff4f0'], .035, .02)
    else:
        for q in uc:
            for _ in range(5): u = r.normal(0, 1, 3); u[2] = abs(u[2]) + .4; u /= np.linalg.norm(u); dal(w, [q, q + u * .15], [.007, .002], hexc('#6a5440'), 4)
    for a, b in ((w, W), (y, Y)):
        if a.n: b.ek(np.concatenate(a.v) * s + p, a.f, np.concatenate(a.c))
    if dolu and se in (1, 2):
        for i in range(44): q = uc[r.randint(len(uc))]; N = r.normal(0, 1, 3) + [.45, -.45, 0]; N /= np.linalg.norm(N); tas(B, (q + N * .165 * [1, 1, .8]) * s + p, (.027 * s,) * 3, hexc('#b92a22'), r, 1, 0)
def elma(v, se):
    W, Y, B = Ag(), Ag(), Ag(); elma_(W, Y, B, rs(77), (0, 0), 1.1, se, v); Y.bitir('yaprak'); W.bitir('ahsap'); B.bitir('comlek', yumusak=True)
def cit(W, a, b, r, n, h=.3):
    a, b = np.array([*a, 0.]), np.array([*b, 0.])
    for i in range(n + 1): q = a + (b - a) * i / n; dal(W, [q, q + [r.normal(0, .01), r.normal(0, .01), h * (.92 + .16 * r.rand())]], .022, AHSAP2 * .85, 6, .2, r)
    for z in (.45, .85):
        for i in range(n): p, q = a + (b - a) * i / n, a + (b - a) * (i + 1) / n; k = (b - a) / np.linalg.norm(b - a) * .05; dal(W, [p - k + [0, 0, h * z + r.normal(0, .01)], q + k + [0, 0, h * z + r.normal(0, .01)]], .015, AHSAP2 * 1.05, 5, .2, r)
def bahce(k, se):
    r = rs(6); W, Y, B = Ag(), Ag(), Ag(); q = 1.36
    for i in range(3):
        for j in range(3): elma_(W, Y, B, rs(77 + i * 3 + j), ((i - 1) * .9, (j - 1) * .9), .88, se, k)
    for a, b in (((-q, -q), (q, -q)), ((q, -q), (q, q)), ((q, q), (-q, q)), ((-q, q), (-q, -q))): cit(W, a, b, r, 8, .22)
    zemin(1.42, r, '#7f7a44' if se < 2 else '#94834a', 2600, .07); Y.bitir('yaprak'); W.bitir('ahsap'); B.bitir('comlek', yumusak=True)
def zemin(R, r, renk, ot=0, h=.08, L=('#7a8038', '#93913f', '#a8984c', '#6a7434'), daire=0, malz='toprak'):
    """kenarı düzensiz, ince toprak örtü"""
    n = 40; g = Ag(); V = [(0, 0, .012)]; F = []
    for j in range(1, 13):
        for i in range(n * 2):
            a = i / n * math.pi; c, s = math.cos(a), math.sin(a); k = 1 if daire else 1 / max(abs(c), abs(s)); q = j / 12 * R * k * (1 + (.05 * math.sin(a * 7 + 1) + .03 * math.sin(a * 13)) * (j / 12) ** 4); V.append((c * q, s * q, .012 + .008 * math.sin(c * q * 9) * math.sin(s * q * 8) if j < 12 else -.01))
    m = n * 2
    for i in range(m): F.append((0, 1 + i, 1 + (i + 1) % m))
    for j in range(11):
        for i in range(m): F.append((1 + j * m + i, 1 + (j + 1) * m + i, 1 + (j + 1) * m + (i + 1) % m, 1 + j * m + (i + 1) % m))
    g.ek(V, F, hexc(renk)); g.bitir(malz, yumusak=True)
    if ot: O = Ag(); X = (r.rand(ot, 2) * 2 - 1) * R * .96; A = np.hstack([X, np.zeros((ot, 1))]); B = A + np.stack([r.normal(0, h * .35, ot), r.normal(0, h * .35, ot), h * (.4 + .7 * r.rand(ot))], 1); serit(O, A, B, .012, secr(r, [hexc(x) for x in L], ot), [.6, -.6, .4]); O.bitir('saz')
def tarla(v):
    r = rs(4); q = .95; g = Ag(); n = 72; V = []; 
    for i in range(n + 1):
        for j in range(n + 1): x, y = (i / n * 2 - 1) * q, (j / n * 2 - 1) * q; V.append((x, y, (-.02 if i in (0, n) or j in (0, n) else .035 + .028 * math.sin(y * 6.283 / .19) + .008 * r.rand())))
    g.ek(V, [(i * (n + 1) + j, (i + 1) * (n + 1) + j, (i + 1) * (n + 1) + j + 1, i * (n + 1) + j + 1) for i in range(n) for j in range(n)], hexc('#77532f')); g.bitir('toprak', yumusak=True)
    if v: m = 2600 if v > 1 else 1500; ag = Ag(); k = r.randint(0, 10, m); Y = -q + .19 * (k + .25) + r.normal(0, .025, m); X = (r.rand(m) * 2 - 1) * q * .97; basak(ag, r, X, np.clip(Y, -q, q), .30 if v > 1 else .16, v > 1); ag.bitir('saz')

# ---- süs bitkileri ----
def d_ot(v):
    r = rs(v + 3); otcuk(r, (0, 0), 90, .17, .22); 
    if v: B = Ag(); [tas(B, (r.normal(0, .08), r.normal(0, .08), .16 + r.rand() * .08), (.017, .017, .013), hexc(('#c8402a', '#efe4d0', '#e2b43c')[(v + (i % 5 == 0)) % 3]), r, 1, 0) for i in range(11)]; B.bitir('comlek', yumusak=True)
def d_kamis(v):
    r = rs(v + 9); otcuk(r, (0, 0), 70, .20, .52, ('#6a7a3c', '#7f8a44', '#55662f', '#95964e')); W = Ag()
    for i in range(7): x, y = r.normal(0, .09, 2); h = .42 + r.rand() * .2; e = np.array([x + r.normal(0, .05), y + r.normal(0, .05), h]); dal(W, [(x, y, 0), e], .006, hexc('#7d8446'), 4); dal(W, [e, e + [0, 0, .02], e + [.004, 0, .09], e + [.005, 0, .105]], [.006, .017, .016, .004], hexc('#6b4226'), 8)
    W.bitir('deri')
def d_cakil(v): r = rs(v + 20); T = Ag(); [kaya(T, (r.normal(0, .12), r.normal(0, .12), 0), (q, q * .9, q * .7), r, hexc(KR[i % 3]), 10) for i, q in enumerate([.10, .075, .05, .035, .03, .025, .02][:5 + v])]; T.bitir('tas'); otcuk(r, (.08, .08), 14, .1, .1)
def d_cali(v):
    r = rs(v + 31); W = Ag(); Y = Ag(); uc = []
    for i in range(16): a = r.rand() * 6.28; u = np.array([math.cos(a) * .16, math.sin(a) * .16, .14 + r.rand() * .12]); dal(W, [(0, 0, 0), u * .6, u], [.008, .006, .003], hexc('#7a6242'), 4, .2, r); uc.append(u)
    tac(Y, r, uc, ['#7f8446', '#94955a', '#6b7038'], .055, 50, .03, .012); Y.bitir('yaprak'); W.bitir('ahsap')
def d_kutuk(v): r = rs(3); W = Ag(); kutuk(W, (-.26, -.26, .06), (.22, .16, .06), .062, hexc('#5a4430'), r, KESIK, 14); dal(W, [(0, -.03, .1), (.03, -.02, .22), (.06, -.04, .3)], [.026, .018, .006], hexc('#5a4430'), 7, .2, r); W.bitir('ahsap'); otcuk(r, (.0, -.16), 26, .12, .1)
def d_kafatasi(v):
    r = rs(2); K = Ag(); c = hexc('#e4d9c0'); tas(K, (0, 0, .09), (.055, .055, .055), c, r, .9); dal(K, [(0, 0, .09), (.05, -.05, .055), (.09, -.09, .03)], [.05, .036, .022], c, 10)
    for s in (-1, 1): dal(K, [(s * .03, s * .03, .11), (s * .11 - .01, s * .11 + .01, .13), (s * .17, s * .17, .2), (s * .15 + .02, s * .15 - .02, .27)], [.02, .017, .012, .003], hexc('#c9b88f'), 8); tas(K, (.03 + s * .026, -.03 + s * .026, .095), (.013, .013, .015), hexc('#2a1a12'), r, 1)
    K.bitir('comlek', yumusak=True); otcuk(r, (-.05, .06), 16, .1, .1)
