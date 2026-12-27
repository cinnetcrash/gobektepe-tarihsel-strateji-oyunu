from kit import *
from evler import kiremit, hatil, damk
from doga import zemin, kaya, otcuk, cit, KR
import hayvan as HV

def saz_kirma(a, b, z, H, r, sik=150, kat=6, mah=0., L=SAZR, w=.026):
    """dört yana eğimli saz çatı"""
    U = Ag(); t0, t1 = np.array([-mah, 0, z + H]), np.array([mah, 0, z + H]); k = [np.array(p, float) for p in ((-a, -b, z), (a, -b, z), (a, b, z), (-a, b, z))]; U.ek([*[q - [0, 0, .03] for q in k], t0 - [0, 0, .04], t1 - [0, 0, .04]], [(0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4)], hexc('#6b5026')); U.bitir('toprak')
    for A, B, T0, T1 in ((k[0], k[1], t0, t1), (k[1], k[2], t1, t1), (k[2], k[3], t1, t0), (k[3], k[0], t0, t0)): saz_yuzey(lambda u, q: (A * (1 - q) + T0 * q) * (1 - u) + (B * (1 - q) + T1 * q) * u, r, kat, sik, .26, w, L)
def saz_kubbe(R, z, H, r, sik=300, kat=8, us=.92, uc=.03):
    E = Ag(); donel(E, (0, 0, 0), [(R - .03, z + .02), (.03, z + H - .03)], hexc('#5d4522'), 30); E.bitir('toprak'); saz_yuzey(lambda u, q: np.array([math.cos(u * 6.2832) * (R - (R - uc) * max(0, q) ** us), math.sin(u * 6.2832) * (R - (R - uc) * max(0, q) ** us), z + H * q]), r, kat, sik, .19, .026)
def direk(W, x, y, h, r, R=.035): dal(W, [(x, y, 0), (x + r.normal(0, .008), y, h * .5), (x, y, h)], [R * 1.1, R, R], AHSAP, 8, .15, r)
def kose(K, a, b, h, c, R=.072):
    for x, y in ((a, -b), (-a, -b), (a, b)): dal(K, [(x, y, 0), (x, y, h)], R, c, 12)
def sup(ag, p, s=1): ag.v = [q * s + np.array(p) for q in ag.v]

# ---------- ocak, ateş, çatı ----------
def korlu(R, r, T, W, n, ks):
    G = Ag(); donel(G, (0, 0, 0), [(0, .015), (R * .85, .02), (R * 1.02, .0)], hexc('#3a2c22'), 24); G.bitir('toprak'); O = Ag()
    for i in range(n): a = i / n * 6.283; kaya(T, (math.cos(a) * R, math.sin(a) * R, 0), (ks, ks * .9, ks * .8), r, hexc(('#a89a7c', '#8e8168', '#bdb092')[i % 3]) * .85, 16)
    for i in range(40): a = r.rand() * 6.28; e = math.sqrt(r.rand()) * R * .7; q = .012 + r.rand() * .022; tas(O, (math.cos(a) * e, math.sin(a) * e, .02), (q, q, q * .6), hexc('#ff6a18') * (.3 + r.rand()) if i % 3 == 0 else hexc('#1c1512'), r, .5, .2)
    O.bitir(mal('kor', .9, .2, 9, .3, isik=1.4, kar=0))
    for i in range(6): a = i / 6 * 6.28 + .3; kutuk(W, (math.cos(a) * R * .72, math.sin(a) * R * .72, .035), (-math.cos(a) * .02, -math.sin(a) * .02, .14), .032, hexc('#3a2618') if i % 2 else hexc('#5b4028'), r, hexc('#7a5a3a'), 8)
def ocak():
    r = rs(1); T, W = Ag(), Ag(); zemin(1.02, r, '#8a7350', 0, daire=1); korlu(.52, r, T, W, 17, .085)
    for a in (.5, 2.3, 3.6, 5.6): q = np.array([math.cos(a) * .86, math.sin(a) * .86]); d = np.array([-math.sin(a), math.cos(a)]) * .2; kutuk(W, (*(q - d), .06), (*(q + d), .06), .06, hexc('#5b4028'), r, KESIK, 12)
    T.bitir('tas'); W.bitir('ahsap')
def ates(): r = rs(2); T, W = Ag(), Ag(); zemin(.5, r, '#8a7350', 0, daire=1); korlu(.30, r, T, W, 12, .062); T.bitir('tas'); W.bitir('ahsap')
KDP = [(-.98, -.62), (-.62, -.98), (.62, .98), (.98, .62), (.98, -.62), (.62, -.98)]
def cati(k, on):
    """ocağın üstündeki çatı. on=0 arka direkler, on=1 ön direkler ve örtü"""
    r = rs(5 + k); T, W, K = Ag(), Ag(), Ag(); Rd = 1.02; h = 1.78; n = 6
    for i in range(n):
        a = -math.pi / 4 + math.radians(30) + i * math.pi / 3; x, y = math.cos(a) * Rd, math.sin(a) * Rd; ar = (x - y) < 0
        if ar == bool(on): continue
        if k > 2:
            z = 0
            while z < h - .12: tas(T, (x, y, z + .06), (.095, .095, .06), hexc(('#d6c9a8', '#c7b993', '#e3d8bb')[r.randint(3)]), r, .15, .05, donz(a)); z += .118
            tas(T, (x, y, h - .05), (.14, .14, .045), hexc('#e3d8bb'), r, .1, .03, donz(a)); tas(T, (x, y, .04), (.14, .14, .05), hexc('#c7b993'), r, .15, .05, donz(a))
        else:
            dal(W, [(x, y, 0), (x + r.normal(0, .012), y, h * .5), (x, y, h)], [.055, .048, .044], AHSAP, 9, .15, r)
            if k: [kaya(T, (x + math.cos(b) * .08, y + math.sin(b) * .08, 0), (.05, .05, .045), r, hexc(KR[int(b) % 3]), 12) for b in (0, 1.6, 3.1, 4.7)]
    if on:
        R, z, H = 1.40, 1.62, 1.18; uc = .24; dal(W, [(math.cos(a) * Rd, math.sin(a) * Rd, h) for a in np.linspace(0, 6.2832, 40)], .042, AHSAP, 7)
        for i in range(20): a = i / 20 * 6.2832; dal(W, [(math.cos(a) * (R - .04), math.sin(a) * (R - .04), z + .0), (math.cos(a) * uc, math.sin(a) * uc, z + H - .02)], .02, AHSAP, 6)
        E = Ag(); donel(E, (0, 0, 0), [(R - .06, z + .04), (uc, z + H - .02)], hexc('#5d4522') if k < 2 else hexc('#5a3018'), 40); E.bitir('toprak')
        if k < 2: saz_yuzey(lambda u, q: np.array([math.cos(u * 6.2832) * (R - (R - uc) * max(0, min(1, q))), math.sin(u * 6.2832) * (R - (R - uc) * max(0, min(1, q))), z + H * min(1.02, q)]), r, 10, 470, .16, .028); dal(W, [(math.cos(a) * uc, math.sin(a) * uc, z + H + .02) for a in np.linspace(0, 6.2832, 24)], .03, hexc('#6b4a26'), 7)
        elif k == 2:   # tahta örtü
            for j in range(8):
                for i in range(34):
                    a = (i + (j % 2) * .5) / 34 * 6.2832; q0, q1 = j / 8, min(1, (j + 1.35) / 8); f = lambda q, d: np.array([math.cos(a + d) * (R - (R - uc) * q), math.sin(a + d) * (R - (R - uc) * q), z + H * q]); w = 3.1416 / 34 * .94; o = np.array([math.cos(a) * .02, math.sin(a) * .02, .025]); W.ek([f(q0, -w) + o, f(q0, w) + o, f(q1, w), f(q1, -w), f(q0, -w), f(q0, w)], [(0, 1, 2, 3), (4, 5, 1, 0)], hexc(('#8f6a42', '#7a5732', '#a37c50', '#6b4a2a')[r.randint(4)]) * (.8 + .4 * r.rand()))
        else:
            C = Ag()
            for j in range(11):
                n = int(50 - j * 3.4)
                for i in range(n):
                    a = (i + (j % 2) * .5) / n * 6.2832; q0, q1 = j / 11, min(1, (j + 1.25) / 11); f = lambda q, d, o: np.array([math.cos(a + d) * (R - (R - uc) * q + o * .7), math.sin(a + d) * (R - (R - uc) * q + o * .7), z + H * q + o * .7]); w = 3.1416 / n * 1.05; V = [f(q, math.cos(g) * w, math.sin(g) * .035 + u) for q, u in ((q0, .02), (q1, 0)) for g in np.linspace(0, 3.1416, 5)]; C.ek(V, [(h, h + 1, h + 6, h + 5) for h in range(4)] + [(0, 1, 2, 3, 4)], hexc(('#a8512f', '#94442a', '#b9623a', '#83391f')[r.randint(4)]) * (.8 + .4 * r.rand()))
            C.bitir('kiremit'); dal(T, [(math.cos(a) * uc, math.sin(a) * uc, z + H + .01) for a in np.linspace(0, 6.2832, 24)], .045, hexc('#c7b993'), 7)
    T.bitir('tas'); W.bitir('ahsap')

# ---------- stok ----------
def stok():
    r = rs(3); W = Ag(); q = 1.36; T = Ag(); zemin(1.42, r, '#8f7850', 500, .06)
    for i in range(19):
        x = -q + 2 * q * (i + .5) / 19; dal(W, [(x, -q, .04), (x + r.normal(0, .01), 0, .045), (x, q, .04)], .066, hexc(('#7d5c38', '#8f6c44', '#6e5030')[r.randint(3)]), 7, .1, r)
    for x, y in ((-q, -q), (q, -q), (q, q), (-q, q)): dal(W, [(x, y, 0), (x, y, .55)], .04, AHSAP, 8, .15, r)
    for a, b in (((-q, q), (q, q)), ((-q, -q), (-q, q))): dal(W, [(*a, .42), (*b, .42)], .024, AHSAP2, 6, .1, r)
    W.bitir('ahsap')
def yodun(n): r = rs(n); W = Ag(); odunluk(W, (0, 0, .08), r, (4, 9, 16, 24)[n - 1], .78, .058, math.pi / 2 * 0); W.bitir('ahsap')
def ytas(n):
    r = rs(n); T = Ag(); L = ('#d6c9a8', '#c7b993', '#e3d8bb'); k = [(-.16, -.12, 0), (.16, -.12, 0), (-.16, .11, 0), (.16, .11, 0), (0, -.01, 1), (.02, -.35, 0), (-.0, -.23, 1), (.0, -.02, 2), (.46, -.1, 0), (.30, -.06, 1), (-.28, .06, 1), (.16, -.02, 2)]
    for x, y, z in k[:(2, 4, 8, 12)[n - 1]]: tas(T, (x, y, .15 + z * .14), (.145 + r.rand() * .02, .105, .068), hexc(L[r.randint(3)]), r, .12, .05, donz(r.normal(0, .15)), 1)
    T.bitir('tas')
def ycak(n):
    r = rs(n); C = Ag(); donel(C, (0, 0, .07), [(.11 + n * .05, 0), (.05 + n * .03, n * .045), (0, n * .065)], hexc('#2a292f'), 14)
    for i in range(12 + n * 22): e = math.sqrt(r.rand()) * (.10 + n * .06); a = r.rand() * 6.28; q = .022 + r.rand() * .022; kaya(C, (math.cos(a) * e, math.sin(a) * e, .08 + (1 - e / (.10 + n * .06)) * n * .06), (q, q * .8, q), r, hexc(('#2e2d34', '#3d3b42', '#56524e')[i % 3]), 9)
    C.bitir('cakmak')
def mizrak(W, C, a, b, uc='#3a3940', k=1):
    a, b = np.asarray(a, float), np.asarray(b, float); d = (b - a) / np.linalg.norm(b - a); dal(W, [a, b], .0115 * k, hexc('#94683a'), 6); dal(W, [b - d * .05, b], .016 * k, hexc('#d9c090'), 6); u = np.cross(d, [.6, -.6, .5]); u /= np.linalg.norm(u); n = np.cross(d, u); C.ek([b - u * .028 * k, b + u * .028 * k, b + d * .12 * k, b + n * .01, b - n * .01], [(0, 3, 2), (3, 1, 2), (0, 2, 4), (4, 2, 1)], hexc(uc))
def ysilah(m, o):
    r = rs(9); W, C, F = Ag(), Ag(), Ag(); a, b = np.array([-.28, -.28, .08]), np.array([.28, .28, .08])
    for q in (a, b): dal(W, [q, q + [0, 0, .62]], .025, AHSAP, 7, .1, r)
    dal(W, [a + [-.04, -.04, .5], b + [.04, .04, .5]], .02, AHSAP2, 7, .1, r); dal(W, [a + [0, 0, .12], b + [0, 0, .12]], .018, AHSAP2, 7, .1, r)
    for i in range(m * 3): q = a + (b - a) * (i + .7) / 13.; mizrak(W, C, q + [.10, -.10, 0], q + [-.02, .02, .84])
    for j in range(o):   # ok demetleri
        q = np.array([.14 + j * .10, -.30 + j * .10, .07])
        for i in range(16): d = r.normal(0, .018, 3); p0 = q + d * [1, 1, 0]; p1 = p0 + [d[0], d[1], .36]; dal(W, [p0, p1], .0045, hexc('#c9a56a'), 4); F.ek([p1 + [-.012, -.012, 0], p1 + [.012, .012, 0], p1 + [.012, .012, .055], p1 + [-.012, -.012, .055]], [(0, 1, 2, 3)], hexc('#efe4cc') if i % 3 else hexc('#a83a2a'))
        donel(W, q + [0, 0, .12], [(.05, 0), (.052, .03), (.05, .06)], hexc('#6b4320'), 10)
    W.bitir('ahsap'); C.bitir('cakmak'); F.bitir('kumas')
def ykup(n):
    r = rs(n); C = Ag()
    for x, y, s, c in ((-.12, .12, 1.25, '#a9552f'), (.13, .06, 1.35, '#b86f43'), (-.05, -.10, 1.4, '#9c4c2a'), (.18, -.2, 1.15, '#a9552f'))[:n]: kup(C, (x, y, .07), s, c, r)
    C.bitir('comlek', yumusak=True)
def erzak(n):
    r = rs(4); C = Ag(); yer = [('c', -.62, -.50), ('k', .75, -.16), ('c', -.46, -.68), ('b', .60, -.42), ('c', -.74, -.32), ('k', .84, .06)]
    for t, x, y in yer[:n]: cuval(C, (x, y, 0), 1.15, r) if t == 'c' else kup(C, (x, y, 0), 1.15, r=r) if t == 'k' else sepet(C, (x, y, 0), 1.15, (('#d9b25a', '#b98a34'), .018), r)
    C.bitir('comlek', yumusak=True)
def ambar():
    r = rs(8); T, W, K = Ag(), Ag(), Ag(); R = .56; h = .66
    for i in range(10): a = i / 10 * 6.283; kaya(T, (math.cos(a) * .48, math.sin(a) * .48, 0), (.09, .09, .1), r, hexc(KR[i % 3]), 14)
    donel(W, (0, 0, .13), [(0, 0), (.66, 0), (.66, .05), (0, .05)], AHSAP2, 30); donel(K, (0, 0, .17), [(R, 0), (R + .02, .12), (R + .01, .3), (R - .02, h)], hexc('#c9a678'), 40); K.bitir('kerpic', yumusak=True)
    for z in (.32, .56): dal(W, [(math.cos(a) * (R + .025), math.sin(a) * (R + .025), z) for a in np.linspace(0, 6.2832, 40)], .014, hexc('#8a6238'), 6)
    a = -math.pi / 2 + .12; q = np.array([math.cos(a), math.sin(a), 0]); t = np.array([-q[1], q[0], 0]); D = Ag(); D.ek([q * (R + .035) + t * x + [0, 0, z] for x, z in ((-.13, .2), (.13, .2), (.13, .6), (-.13, .6))], [(0, 1, 2, 3)], hexc('#5a3a20')); D.bitir('ahsap'); [dal(W, [q * (R + .045) + t * x + [0, 0, .19], q * (R + .045) + t * x + [0, 0, .63]], .02, AHSAP, 6) for x in (-.14, .14)]; dal(W, [q * (R + .045) - t * .19 + [0, 0, .63], q * (R + .045) + t * .19 + [0, 0, .63]], .024, AHSAP, 6)
    for i in range(3): dal(W, [q * (.95 - i * .1) - t * .14 + [0, 0, .04 + i * .05], q * (.95 - i * .1) + t * .14 + [0, 0, .04 + i * .05]], .035, AHSAP2, 7)
    saz_kubbe(.80, .76, .86, r, 280, 8); T.bitir('tas'); W.bitir('ahsap')

# ---------- kamp, atölye, işlikler ----------
def cadir(a, b, H, r, renk, kd, bez):
    """sırık iskeletli deri çadır: kesit boyunca sarkık"""
    W, D = Ag(), Ag(); n, m = 26, 14; V = []; c = []; L = [hexc(x) for x in renk]
    for i in range(n + 1):
        t = i / n * 2 * math.pi
        for j in range(m + 1): v = j / m; k = (1 - v) * (1 - .22 * math.sin(v * 3.14)) + .04; f = 1 + .045 * math.cos(t * 9) * (1 - v); V.append((math.cos(t) * a * k * f, math.sin(t) * b * k * f, H * v)); c.append(L[(int(i / n * 9) * 3 + int(v * 3.2) * 2) % len(L)] * (.92 + .16 * r.rand()))
    F = [(i * (m + 1) + j, (i + 1) * (m + 1) + j, (i + 1) * (m + 1) + j + 1, i * (m + 1) + j + 1) for i in range(n) for j in range(m) if not (kd[0] < (i + .5) / n < kd[1] and j < 8)]; D.ek(V, F, np.array(c)); o = D.bitir('deri', yumusak=True); I = Ag(); donel(I, (0, 0, 0), [(a * .8, .01), (.02, H * .8)], hexc('#1a0f08'), 20, np.array([1, b / a, 1])); I.bitir('toprak')
    for i in range(9): t = i / 9 * 6.283 + .2; dal(W, [(math.cos(t) * a * 1.02, math.sin(t) * b * 1.02, 0), (0, 0, H * .97), (-math.cos(t) * a * .16, -math.sin(t) * b * .16, H * 1.17)], [.02, .017, .012], AHSAP, 6, .1, r)
    for i in range(18): t = i / 18 * 6.283; kaya(bez, (math.cos(t) * a * 1.03, math.sin(t) * b * 1.03, 0), (.045, .045, .035), r, hexc(KR[i % 3]), 10)
    return W
def avkampi():
    r = rs(5); T, C = Ag(), Ag(); W = cadir(.62, .60, 1.12, r, ('#b58352', '#a06f42', '#c39664', '#8f6038'), (.70, .80), T); deri_ger(W, (.62, -.60), (.92, -.10), .52, r); deri_ger(W, (.90, .08), (.90, .52), .46, r, '#8a5a34')
    for i in range(3): mizrak(W, C, (-.86 + i * .07, -.52 + i * .05, 0), (-.62 + i * .02, -.30 + i * .06, .92))
    odunluk(W, (-.5, -.80, 0), r, 4, .3, .032); T.bitir('tas'); C.bitir('cakmak'); W.bitir('ahsap')
def rcadir():
    r = rs(6); T, C, K = Ag(), Ag(), Ag(); W = cadir(.66, .62, 1.16, r, ('#8a3a2c', '#6d2a22', '#9c4634', '#5a221c'), (.70, .80), T)
    for i, (x, y) in enumerate(((.72, -.62), (-.80, -.50))):
        dal(W, [(x, y, 0), (x, y, .56)], .02, hexc('#4a3020'), 7, .1, r); tas(K, (x, y, .62), (.055, .055, .062), hexc('#e4d9c0'), r, 1); tas(K, (x + .02, y - .02, .56), (.036, .036, .03), hexc('#d6c9ae'), r, .8)
        for s in (-1, 1): tas(K, (x + .034 + s * .02, y - .034 + s * .02, .622), (.013, .013, .015), hexc('#20120c'), r, 1)
    for i in range(3): mizrak(W, C, (.40 + i * .08, -.88 + i * .03, 0), (.46 + i * .03, -.66 + i * .04, .85))
    T.bitir('tas'); C.bitir('cakmak'); K.bitir('comlek', yumusak=True); W.bitir('ahsap')
def sundurma(r, W, a, b, h, H, arka=1, L=SAZR):
    for x in (-a, a):
        for y in (-b, b): direk(W, x, y, h, r)
    direk(W, 0, b, h, r); direk(W, 0, -b, h, r, .03)
    for p, q in (((-a, -b), (a, -b)), ((a, -b), (a, b)), ((a, b), (-a, b)), ((-a, b), (-a, -b))): dal(W, [(*p, h), (*q, h)], .03, AHSAP, 7, .1, r)
    saz_kirma(a + .16, b + .16, h - .02, H, r, 140, 6)
def tpil(T, h, r, k=None, renk='#cfc2a0', kol=0):
    """T biçimli dikilitaş; geniş yüz -Y yönünde"""
    w, d = h * .155, h * .062; c = hexc(renk); g = h * .20
    def blok(x, y, z, a, b, e):
        V = KV2.copy(); n = V / np.linalg.norm(V, axis=1, keepdims=True); V = V * .93 + n * .10; V = V * [a, b, e] + [x, y, z]; V += .006 * h * np.sin(V @ (rs(int(h * 90)).rand(3, 3) * 34 / h)).sum(1, keepdims=True) * .3; T.ek(V, KF2, c)
    blok(0, 0, (h - g) / 2, w, d, (h - g) / 2 + .01); blok(-h * .012, 0, h - g / 2, h * .275, d * 1.25, g / 2)
    if kol:   # kollar, eller, kemer
        for s in (-1, 1): dal(T, [(s * w * 1.0, -d * .4, h * .70), (s * w * .98, -d * .9, h * .52), (s * w * .62, -d * 1.12, h * .36), (s * w * .14, -d * 1.12, h * .30)], [h * .020, h * .020, h * .018, h * .014], c * 1.02, 8)
        kutu(T, (-w * 1.02, -d * 1.12, h * .16), (w * 1.02, d * 1.1, h * .215), c * .94); kutu(T, (-w * .22, -d * 1.18, h * .05), (w * .22, -d, h * .16), c * .9)
    if k: kabart(T, k, h, w, d, c)
KB = dict(   # kabartmalar: E(x,y,a,b,açı) gövde, L kırık çizgi; 10x10 kutu
    tilki=([(0, 0, 3.6, 1.6, -.3), (-3.6, -1.8, 1.5, 1.2, 0)], [(-4.4, -2.6, -4.6, -4), (3, 1, 5, -2.6), (-2, 1, -2.4, 4), (2, 1, 2.4, 4)]), domuz=([(0, -.4, 4, 2.6, 0), (-4, .6, 1.6, 1.3, 0)], [(-2, 2, -2, 4), (2, 2, 2, 4), (-5, 1, -5.6, -.6)]),
    turna=([(.6, 0, 2.6, 1.7, .3)], [(-1.4, -.6, -2, -4, -3, -4.6, -5, -4), (.6, 1.5, .2, 5), (1.6, 1.5, 2, 5)]), akbaba=([(0, 0, 1.8, 2.8, 0), (0, -3.6, 1.2, 1.2, 0), (4.6, 3.4, 1.3, 1.3, 0)], [(-1, -1, -5, -3, -4.6, 1), (1, -1, 5, -3, 4.6, 1), (.6, -3.6, 2.6, -3)]),
    yilan=([], [(-4, 4, -1.6, 2.4, -3.4, 0, -.6, -1.6, -2, -4), (1, 4, 3.4, 2.4, 1.4, 0, 4, -1.6, 2.6, -4)]), akrep=([(0, .6, 1.8, 2.4, 0)], [(0, -2, 1.6, -4, 3.6, -3), (-1.4, 2.4, -3.6, 3.4, -3, 5), (1.4, 2.4, 3.6, 3.4, 3, 5), (-1.6, 0, -4, -.6), (1.6, 0, 4, -.6)]),
    boga=([(.6, .4, 3.8, 2.4, 0), (-3.6, -.6, 1.6, 1.8, 0)], [(-4, -2, -5.4, -4.4, -3.4, -4.8), (-1.6, 2, -1.8, 4.6), (3, 2, 3.2, 4.6)]), leopar=([(0, 0, 4, 1.7, 0), (-4, -1.6, 1.6, 1.5, 0)], [(3.6, 0, 5, -3, 3.6, -4.6), (-2.6, 1, -3.4, 4), (2.4, 1, 3.4, 4)]),
    ceylan=([(.4, .4, 3, 1.6, 0)], [(-2, 0, -3.4, -2.6), (-3.4, -2.6, -2.4, -5), (-3.4, -2.6, -4, -5), (-1.4, 1.6, -2, 5), (2.4, 1.6, 2.8, 5)]), orumcek=([(0, 0, 1.8, 2.2, 0)], [(0, b * .3, a * 3.2, b * 1.1 - .8, a * 4.4, b * 1.3 + 1) for a in (-1, 1) for b in (-2.6, -.8, 1, 2.8)]),
    ordek=([(.6, 1, 3.6, 2, 0), (-3, -1.8, 1.4, 1.3, 0)], [(-4, -1.8, -5.4, -1.2), (3.6, 0, 5, -1.6)]), koyun=([(.6, 0, 3.6, 2.5, 0), (-3.4, -1, 1.5, 1.4, 0)], [(-3.4, -2.2, -1.8, -3.4, -1.2, -1.8), (-1.2, 2, -1.2, 4.6), (2.4, 2, 2.4, 4.6)]))
def kabart(T, k, h, w, d, c):
    s = w / 6.0; z0 = h * .56; c = c * .80; P = lambda x, y: np.array([x * s, -d * 1.02, z0 - y * s * 1.25])
    for x, y, a, b, q in KB[k][0]: V = KV2 / np.linalg.norm(KV2, axis=1, keepdims=True) * [a * s, d * .28, b * s * 1.2]; T.ek(V @ don(0, q, 0).T + P(x, y), KF2, c)
    for L in KB[k][1]: dal(T, [P(L[i], L[i + 1]) for i in range(0, len(L), 2)], s * .55, c, 7)
YON = math.radians(-28)
def pil(kucuk, i):
    r = rs(i); T = Ag(); h = 1.53 if kucuk else 2.45; k = [*KB, None][i]; tpil(T, h, r, k, kol=not kucuk); T.v = [q @ donz(-YON).T for q in T.v]; T.bitir('tas')
def tapwall():
    r = rs(12); T, G = Ag(), Ag(); L = ['#cfc3a2', '#bdb08d', '#ddd2b4', '#ab9d7b']; bos = [(math.radians(300), math.radians(330), 9)]
    donel(G, (0, 0, 0), [(0, .02), (2.42, .02)], hexc('#c4b288'), 60); G.bitir('toprak')
    for R, h, kal in ((2.72, .42, .22), (2.50, .22, .26)): halka(T, R, h, r, .21, .10, L, bos, kal)
    for i in range(70): a = r.rand() * 6.28; e = math.sqrt(r.rand()) * 2.25; tas(T, (math.cos(a) * e, math.sin(a) * e, .012), (.11 + .1 * r.rand(), .10 + .08 * r.rand(), .015), hexc(L[i % 4]) * .95, r, .4, .15, donz(r.rand() * 3))
    donel(T, (0, 0, 0), [(0, .12), (.86, .12), (.9, .10), (.9, 0)], hexc('#d6c9a8'), 44); a = math.radians(315)
    for i in range(5): tas(T, (math.cos(a) * (2.45 + i * .14), math.sin(a) * (2.45 + i * .14), .03), (.075, .52, .035), hexc(L[i % 3]), r, .2, .06, donz(a))
    for i in range(60): a = r.rand() * 6.28; e = 2.9 + r.rand() * .16; q = .03 + .05 * r.rand(); kaya(T, (math.cos(a) * e, math.sin(a) * e, 0), (q, q, q * .7), r, hexc(KR[i % 3]), 10)
    T.bitir('tas')
def atolye():
    r = rs(7); T, W, C = Ag(), Ag(), Ag(); zemin(.9, r, '#a8946a', 160, .05); sundurma(r, W, .66, .62, .80, .52); P = Ag(); tpil(P, .74, r, 'boga'); P.v = [q @ donz(.35).T + [-.28, -.14, 0] for q in P.v]; P.bitir('tas')
    tas(T, (.22, -.28, .13), (.17, .14, .13), hexc('#cfc2a0'), r, .2, .08); dal(W, [(.14, -.3, .28), (.36, -.24, .28)], .016, AHSAP2, 6); tas(T, (.36, -.24, .285), (.035, .045, .035), hexc('#5a5650'), r, .4); 
    for i in range(24): a = r.rand() * 6.28; e = .5 + .42 * r.rand(); q = .015 + .035 * r.rand(); kaya(T, (math.cos(a) * e, math.sin(a) * e, 0), (q, q, q * .7), r, hexc(KR[i % 3]), 10)
    tas(T, (.76, -.76, .08), (.16, .1, .08), hexc('#ddd2b4'), r, .12, .05, donz(.4)); T.bitir('tas'); W.bitir('ahsap')
def silahlik():
    r = rs(8); T, W, C, F = Ag(), Ag(), Ag(), Ag(); zemin(.92, r, '#a08a62', 160, .05); a, b, h = .72, .66, .84; duvar(W, (-a, b), (a, b), h * .9, .05, hexc('#7a5732'), r, bol=.1); duvar(W, (-a, b), (-a, -b + .1), h * .9, .05, hexc('#7a5732'), r, bol=.1); sundurma(r, W, a, b, h, .52)
    for i in range(7): x = -.6 + i * .11; mizrak(W, C, (x, b - .2, 0), (x + .01, b - .08, .82))
    for i in range(3):   # yaylar
        x = .24 + i * .15; t = np.linspace(-1, 1, 9); dal(W, [(x + .07 * (1 - q * q), b - .1, .45 + q * .26) for q in t], .012, hexc('#a06a38'), 6); dal(F, [(x, b - .1, .19), (x, b - .1, .71)], .003, hexc('#efe4cc'), 4)
    kutuk(W, (.06, -.30, 0), (.06, -.30, .28), .16, hexc('#6b4a2c'), r, KESIK, 16); [kaya(C, (.02 + i * .06, -.32 + (i % 2) * .08, .30), (.03, .03, .03), r, hexc('#33323a'), 9) for i in range(3)]; tas(T, (.12, -.24, .33), (.04, .035, .03), hexc('#8a8478'), r, .7)
    for i in range(14): dal(W, [(.36 + i * .012, -.62 + r.rand() * .1, .02 + (i % 4) * .012), (.80 + i * .008, -.30 + r.rand() * .1, .03 + (i % 4) * .012)], .008, hexc('#c9a56a'), 5)
    for i in range(24): q = .008 + .014 * r.rand(); kaya(C, (.06 + r.normal(0, .2), -.40 + r.normal(0, .14), 0), (q, q, q * .5), r, hexc('#46434a'), 7)
    T.bitir('tas'); W.bitir('ahsap'); C.bitir('cakmak'); F.bitir('kumas')
def kerpic_ev(r, a, b, h, c, dl, ds, W, T, dam=1, tb=.12):
    K = Ag(); D = Ag(); kd = [q for q in dl if q[2] == 0]; 
    for p, q in (((-a, -b), (a, -b)), ((a, -b), (a, b))): orgu(T, p, q, tb, .19, r, .15, .1, delik=[(k[0], k[1], 0, 1) for k in (dl if q[1] < 0 else ds) if k[2] == 0])
    kose(K, a, b, h, c); duvar(K, (-a, -b), (a, -b), h, .13, c, r, delik=dl); duvar(K, (a, -b), (a, b), h, .13, c, r, delik=ds); kutu(D, (-a + .12, -b + .12, 0), (a - .12, b, h - .08), hexc('#1d120a')); D.bitir('toprak')
    for t0, t1, s, e in dl: dal(W, [(-a + 2 * a * t0 - .05, -b - .06, e + .02), (-a + 2 * a * t1 + .05, -b - .06, e + .02)], .026, AHSAP, 7, .1, r)
    for t0, t1, s, e in ds: dal(W, [(a + .06, -b + 2 * b * t0 - .05, e + .02), (a + .06, -b + 2 * b * t1 + .05, e + .02)], .026, AHSAP, 7, .1, r)
    if dam: damk(K, W, a + .03, b + .03, h + .02, hexc('#bb9468'), r); hatil(W, a, b, h - .08, r)
    K.bitir('kerpic')
def degirmen():
    r = rs(9); T, W, C = Ag(), Ag(), Ag(); zemin(.96, r, '#a8946a', 160, .05); q = [.12, .12, 0]; kerpic_ev(r, .66, .62, .76, hexc('#d2b083'), [(.12, .24, .36, .52)], [(.36, .58, 0, .5)], W, T)
    p = np.array([-.30, -.98, 0]); S = hexc('#c3b797'); donel(T, p, [(0, 0), (.36, 0), (.38, .05), (.37, .12), (.33, .16), (.0, .16)], S, 34); donel(C, p, [(0, .165), (.30, .165)], hexc('#efe6d0'), 26); donel(T, p, [(.24, .16), (.25, .20), (.25, .31), (.22, .34), (.05, .34), (.045, .28), (0, .28)], S * 1.06, 32); dal(W, [p + [.17, -.02, .33], p + [.17, -.02, .56]], .02, AHSAP, 7); 
    for i in range(120): a = r.rand() * 6.28; e = .25 + .1 * r.rand(); tas(C, p + [math.cos(a) * e, math.sin(a) * e, .165], (.014, .014, .012), hexc('#f3ebd8'), r, 1, 0)
    for x, y, s in ((.74, -.74, 1.2), (.90, -.56, 1.05), (.66, -.92, 1.0)): cuval(C, (x, y, 0), s, r, '#d8c7a2')
    T.bitir('tas'); W.bitir('ahsap'); C.bitir('kumas', yumusak=True)
def firin():
    r = rs(10); T, W, K, C, F = Ag(), Ag(), Ag(), Ag(), Ag(); zemin(.96, r, '#a8946a', 160, .05); a, b = .62, .56
    for p, q in (((-a, -b), (a, -b)), ((a, -b), (a, b)), ((a, b), (-a, b)), ((-a, b), (-a, -b))): orgu(T, p, q, .26, .14, r, .17, .09, duz=.2)
    kutu(T, (-a, -b, .1), (a, b, .25), hexc('#b9a985')); ph = np.array([-.04, .02, .25]); prof = [(.50, 0), (.51, .10), (.47, .28), (.36, .44), (.20, .54), (.09, .57), (.08, .66), (.05, .66), (.05, .55)]; donel(K, ph, prof, hexc('#cf9d6c'), 36, np.array([1, .95, 1])); K.bitir('kerpic', yumusak=True)
    y = -b + .055; g = lambda R, n=16: [(math.cos(t) * R, math.sin(t) * R * 1.12) for t in np.linspace(0, math.pi, n)]; A = [(x - .04, z + .28) for x, z in g(.19)]; T2 = [(x - .04, z + .28) for x, z in g(.24)]
    for i in range(11): t = math.pi * (i + .5) / 11; tas(T, (-.04 + math.cos(t) * .225, y - .03, .28 + math.sin(t) * .25), (.036, .075, .036), hexc(KR[i % 3]) * 1.02, r, .3, .08, don(0, -t + math.pi / 2, 0))
    B = Ag(); B.ek([(x, y + .0, z) for x, z in A], [tuple(range(16))[::-1]], hexc('#1a0b06')); B.bitir('toprak'); 
    for i in range(26): q = .02 + .025 * r.rand(); tas(F, (-.04 + r.normal(0, .07), y - .01, .29 + r.rand() * .05), (q, q, q), hexc('#ff6416') * (.4 + r.rand()), r, .8)
    F.bitir('ates'); M_ = Ag(); kutu(M_, (.62, -.80, .28), (1.0, -.34, .31), AHSAP2); [dal(M_, [(x, y, 0), (x, y, .28)], .02, AHSAP, 6) for x in (.66, .96) for y in (-.76, -.38)]; M_.bitir('ahsap')
    for i, (x, y) in enumerate(((.72, -.70), (.86, -.64), (.74, -.52), (.9, -.46), (.80, -.58))): tas(C, (x, y, .345 + (i == 4) * .06), (.075, .055, .04), hexc('#c88a46'), r, .9, .04, donz(r.rand() * 3))
    C.bitir('comlek', yumusak=True); odunluk(W, (-.56, -.86, 0), r, 9, .34, .036); T.bitir('tas'); W.bitir('ahsap')
def sirahane():
    r = rs(11); T, W, C = Ag(), Ag(), Ag(); zemin(.96, r, '#a8946a', 160, .05); a, b, h = .66, .62, .66; kerpic_ev(r, a, b, h, hexc('#bd835c'), [(.16, .30, .30, .46)], [(.38, .62, 0, .48)], W, T, 0); saz_kirma(a + .18, b + .18, h - .02, .62, r, 150, 7, .1)
    for x, y, s, c in ((-.72, -.86, 1.7, '#a9552f'), (-.40, -.92, 1.95, '#b86f43'), (-.08, -.90, 1.6, '#9c4c2a')): kup(C, (x, y, 0), s, c, r)
    sepet(C, (.74, -.72, 0), 1.6, (('#b92a22', '#c94a30', '#a01f1c'), .032), r); sepet(C, (.95, -.42, 0), 1.2, (('#b92a22', '#c94a30'), .03), r); C.bitir('comlek', yumusak=True); T.bitir('tas'); W.bitir('ahsap')
def agil():
    r = rs(12); W, H, C = Ag(), Ag(), Ag(); q = 1.30; zemin(1.36, r, '#8f7a50', 900, .05)
    for a, b in (((-q, -q), (q, -q)), ((q, -q), (q, q)), ((q, q), (-q, q)), ((-q, q), (-q, -q))): cit(W, a, b, r, 8, .34)
    for x, y in ((.35, .35), (1.18, .35), (.35, 1.18), (1.18, 1.18)): direk(W, x, y, .62, r)
    saz_yuzey(lambda u, v: np.array([.22 + 1.08 * u, .22 + 1.08 * v, .56 + .26 * v]), r, 5, 90, .3, .026); kutu(W, (-.5, .92, .10), (.1, 1.12, .22), AHSAP2); O = Ag(); basakli(O, r, (-.2, 1.02, .2), .24, .08, 120); O.bitir('saz')
    for i, (t, x, y, a, o, d) in enumerate((('koyun', -.75, -.55, .4, 1, 0), ('koyun', .05, -.9, 2.5, 0, 0), ('keci', .75, -.55, 1.0, 0, 0), ('koyun', -.2, .1, -.6, 1, 0), ('keci', -.85, .45, -1.2, 0, 1), ('koyun', .8, .2, 3.4, 0, 0))): HV.koy(H, t, None, p=(x, y, 0), yon=a, otla=o, don_=d, seed=i, h=.011)
    H.bitir('deri', yumusak=True); W.bitir('ahsap')
def basakli(O, r, p, a, b, n): A = np.array(p) + r.normal(0, 1, (n, 3)) * [a / 2, b / 2, .015]; serit(O, A, A + r.normal(0, .06, (n, 3)) + [0, 0, .02], .012, secr(r, SAZR, n))
def ahir():
    r = rs(13); T, W, H, O = Ag(), Ag(), Ag(), Ag(); zemin(1.32, r, '#9a8458', 500, .05); a, b, h = 1.12, .60, .86; y0 = .30
    orgu(T, (-a, y0 + b), (a, y0 + b), h, .14, r, .2, .11); orgu(T, (-a, y0 + b), (-a, y0 - b), h, .14, r, .2, .11); orgu(T, (a, y0 - b), (a, y0 + b), h, .15, r, .19, .11, delik=[(.34, .62, .42, .68)])
    D = Ag(); kutu(D, (-a + .1, y0 + .1, 0), (a - .1, y0 + b - .05, h), hexc('#20140c')); D.bitir('toprak')
    for x in (-a, -a / 3, a / 3, a): direk(W, x, y0 - b, h, r, .045)
    dal(W, [(-a - .06, y0 - b, h), (a + .06, y0 - b, h)], .04, AHSAP, 8, .1, r)
    for x0, x1 in ((-a, -a / 3), (-a / 3, a / 3)):
        for z in (.2, .40): dal(W, [(x0, y0 - b, z), (x1, y0 - b, z)], .02, AHSAP2, 6, .1, r)
    Y = Ag()   # çatı: iki yana eğimli saz
    Mv = lambda q: q + np.array([0, y0, 0]); saz_yuzey(lambda u, v: np.array([-1.26 + 2.52 * u, y0 - .80 + .80 * v, .78 + .56 * v]), r, 7, 260, .24, .028); saz_yuzey(lambda u, v: np.array([-1.26 + 2.52 * u, y0 + .80 - .80 * v, .78 + .56 * v]), r, 5, 160, .24, .028); U = Ag(); U.ek([(-1.24, y0 - .78, .76), (1.24, y0 - .78, .76), (1.24, y0, 1.32), (-1.24, y0, 1.32), (1.24, y0 + .78, .76), (-1.24, y0 + .78, .76)], [(0, 1, 2, 3), (3, 2, 4, 5), (1, 4, 2)], hexc('#6b5026')); U.bitir('toprak'); dal(W, [(-1.28, y0, 1.36), (1.28, y0, 1.36)], .035, hexc('#7a5a30'), 7)
    HV.koy(H, 'at', None, p=(-.72, -.02, 0), yon=-1.5, don_=0, h=.013); HV.koy(H, 'at', None, p=(.05, .0, 0), yon=-1.75, don_=2, h=.013); HV.koy(H, 'at', None, p=(.98, -.78, 0), yon=2.7, don_=1, otla=1, h=.013); H.bitir('deri', yumusak=True)
    for x, y, s in ((-.95, -.86, 1), (-.62, -.98, .9), (-.80, -.92, 1.9)): V = np.array([x, y, .12 * s if s < 1.5 else .33]); kutu(W, V - [.15, .1, .1], V + [.15, .1, .1], hexc('#b8923e')); n = 260; q = V + (r.rand((n), 3) * 2 - 1) * [.155, .105, .105] if False else V + (r.rand(n, 3) * 2 - 1) * [.155, .105, .105]; serit(O, q, q + r.normal(0, .05, (n, 3)), .012, secr(r, [hexc(x_) for x_ in ('#d6b050', '#c39a3c', '#e2c46a')], n))
    O.bitir('saz'); kutu(W, (.35, -1.06, .06), (.85, -.86, .20), AHSAP2); T.bitir('tas'); W.bitir('ahsap')

# ---------- sur, kapı, kule ----------
SUR = [dict(h=.56, L=('#cdbf9e', '#bdae8b', '#ddd1b3', '#a99b7a')), dict(h=.66, L=None, c='#c4935f'), dict(h=.72, L=None, c='#cda672'), dict(h=.80, L=('#cfc8b4', '#beb7a2', '#ddd6c4', '#aca58f')), dict(h=.94, L=('#b9bab4', '#a6a8a3', '#cbccc6', '#93958f'))]
def blokd(T, K, v, x0, y0, x1, y1, z, h, r):
    """çağına göre örülmüş kütle"""
    S = SUR[v]
    if S['L']:
        f = (.17, .10, .34, .12) if v == 0 else (.24, .135, .10, .045)
        for p, q in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1))): orgu(T, p, q, h, .12, r, f[0], f[1], S['L'], duz=f[2], boz=f[3], z0=z)
        if v == 0: orgu(T, (x1, y1), (x0, y1), h, .12, r, .17, .1, S['L'], z0=z); orgu(T, (x0, y1), (x0, y0), h, .12, r, .17, .1, S['L'], z0=z)
        kutu(T, (x0 + .01, y0 + .01, z), (x1 - .01, y1, z + h - .015), hexc(S['L'][1]) * .8)
        if v: n = 4; [tas(T, (x0 + (x1 - x0) * (i + .5) / n, y0 + (y1 - y0) * (j + .5) / n, z + h - .02), ((x1 - x0) / n / 2 * .97, (y1 - y0) / n / 2 * .97, .025), hexc(S['L'][r.randint(4)]), r, .1, .04) for i in range(n) for j in range(n)]
        else: [tas(T, (x0 + (x1 - x0) * r.rand(), y0 + (y1 - y0) * r.rand(), z + h), (.08, .07, .04), hexc(S['L'][r.randint(4)]), r, .5) for i in range(40)]
    else:
        c = hexc(S['c']); duvar(K, (x0, y0), (x1, y0), h, .1, c, r, z0=z); duvar(K, (x1, y0), (x1, y1), h, .1, c, r, z0=z); dal(K, [(x1, y0, z), (x1, y0, z + h)], .056, c, 12); dal(K, [(x0, y0, z), (x0, y0, z + h)], .054, c, 12); dal(K, [(x1, y1, z), (x1, y1, z + h)], .054, c, 12); kutu(K, (x0 - .052, y0 - .052, z + .05), (x1 + .052, y1 + .052, z + h + .006), c * 1.02)
def dis(T, K, v, x0, y0, x1, y1, z, r, n=3, s=.085, h=.15):
    S = SUR[v]; ko = set()
    for i in range(n):
        t = i / (n - 1); ko |= {(round(x0 + s + (x1 - x0 - 2 * s) * t, 4), y0 + s), (round(x0 + s + (x1 - x0 - 2 * s) * t, 4), y1 - s), (x0 + s, round(y0 + s + (y1 - y0 - 2 * s) * t, 4)), (x1 - s, round(y0 + s + (y1 - y0 - 2 * s) * t, 4))}
    for x, y in ko:
        if S['L']: tas(T, (x, y, z + h / 2), (s, s, h / 2), hexc(S['L'][r.randint(4)]), r, .10, .04, None, 1); tas(T, (x, y, z + h + .02), (s * 1.12, s * 1.12, .025), hexc(S['L'][2]), r, .15, .04)
        else: tas(K, (x, y, z + h / 2), (s, s, h / 2), hexc(S['c']) * 1.05, r, .22, .05, None, 1)
def duvarb(v):
    r = rs(20 + v); T, K, W = Ag(), Ag(), Ag(); q = .485; h = SUR[v]['h']
    if SUR[v]['L'] is None: [orgu(T, a, b, .14, .14, r, .15, .1) for a, b in (((-q, -q), (q, -q)), ((q, -q), (q, q)))]
    blokd(T, K, v, -q, -q, q, q, 0, h, r)
    if v == 1: hatil(W, q, q, h - .14, r, 4)
    if v > 1: dis(T, K, v, -q, -q, q, q, h, r, 3 if v < 4 else 4, .085 if v < 4 else .075)
    T.bitir('tas'); K.bitir('kerpic'); W.bitir('ahsap')
MET = [None, '#b06a34', '#c08a3a', '#4a4e54', '#565b62']
def kapib(v):
    r = rs(30 + v); T, K, W, P, C = Ag(), Ag(), Ag(), Ag(), Ag(); q = .485; zemin(.52, r, '#a08a62')
    if not v:
        for x, y in ((-q + .05, -q + .05), (q - .05, -q + .05), (q - .05, q - .05), (-q + .05, q - .05)): dal(W, [(x, y, 0), (x, y, .86)], .065, AHSAP, 9, .15, r)
        for y in (-q + .05, q - .05): dal(W, [(-q - .06, y, .84), (q + .06, y, .84)], .05, AHSAP2, 8, .12, r)
        for i in range(7): x = -q + (i + .5) / 7 * 2 * q; dal(W, [(x, -q - .06, .91), (x, q + .06, .91)], .06, AHSAP2 * (.8 + .4 * r.rand()), 7, .1, r)
        T.bitir('tas'); W.bitir('ahsap'); return
    h = SUR[v]['h'] + .12; w = .23
    for x0, y0 in ((-q, -q), (q - w, -q), (q - w, q - w), (-q, q - w)): blokd(T, K, v, x0, y0, x0 + w, y0 + w, 0, h, r)
    blokd(T, K, v, -q, -q, q, q, h, .2, r); dis(T, K, v, -q, -q, q, q, h + .2, r, 3 if v < 4 else 4, .08, .13) if v > 1 else None
    D = Ag(); kutu(D, (-q + .06, -q + .16, 0), (q - .16, q - .06, h), hexc('#2a1c12')); D.bitir('toprak')
    for f in (lambda u, o, z: (-q + w + (2 * q - 2 * w) * u, -q + .10 - o, z), lambda u, o, z: (q - .10 + o, -q + w + (2 * q - 2 * w) * u, z)):
        for i in range(8):
            u0, u1 = i / 8 + .008, (i + 1) / 8 - .008; c = hexc('#7a5230') * (.75 + .4 * r.rand()); P.ek([f(u0, 0, .01), f(u1, 0, .01), f(u1, 0, h), f(u0, 0, h), f(u0, .02, .01), f(u1, .02, .01), f(u1, .02, h), f(u0, .02, h)], [(4, 5, 6, 7), (0, 4, 7, 3), (5, 1, 2, 6)], c)
        for z in (.2, .5, .78): C.ek([f(0, .03, z * h - .025), f(1, .03, z * h - .025), f(1, .03, z * h + .025), f(0, .03, z * h + .025)], [(0, 1, 2, 3)], hexc(MET[v])); [tas(C, f((i + .5) / 6, .035, z * h), (.013, .013, .013), hexc(MET[v]) * 1.4, r, 1) for i in range(6)]
    P.bitir('ahsap'); C.bitir('metal'); T.bitir('tas'); K.bitir('kerpic'); W.bitir('ahsap')
def bayrak(W, F, p, h, renk, w=.36):
    p = np.asarray(p, float); dal(W, [p, p + [0, 0, h]], .014, AHSAP, 6); n = 12; V = []
    for i in range(n + 1): u = i / n; o = .035 * math.sin(u * 7) * (u + .2); V += [p + [u * w * .71 + o, u * w * .71 - o, h * .98 - u * .03], p + [u * w * .71 + o, u * w * .71 - o, h * .98 - .24 + u * .07]]
    F.ek(V, [(i * 2, i * 2 + 2, i * 2 + 3, i * 2 + 1) for i in range(n)], hexc(renk))
def flama(F, x, z, y, renk, w=.09, h=.36, sag=1):
    f = (lambda a, b: (x, a + y, b)) if sag else (lambda a, b: (a + y, x, b)); F.ek([f(-w, z), f(w, z), f(w, z - h), f(0, z - h * .84), f(-w, z - h)], [(0, 1, 2, 3, 4)], hexc(renk)); F.ek([f(.045 * math.cos(t), z - h * .4 + .045 * math.sin(t)) + np.array([.006 if sag else 0, 0 if sag else -.006, 0]) for t in np.linspace(0, 6.283, 13)[:-1]], [tuple(range(12))], hexc('#efdca8'))
def kuleb(v):
    r = rs(40 + v); T, K, W, F, D = Ag(), Ag(), Ag(), Ag(), Ag(); q = (.30, .33, .35, .37, .40)[v]; h = (1.62, 1.74, 1.90, 2.10, 2.34)[v]
    if v > 2: blokd(T, K, v, -q - .07, -q - .07, q + .07, q + .07, 0, .28, r)
    if v in (1, 2): [orgu(T, a, b, .2, .16, r, .15, .1) for a, b in (((-q, -q), (q, -q)), ((q, -q), (q, q)))]
    blokd(T, K, v, -q, -q, q, q, 0, h, r); e = q + (.10 if v > 2 else 0); kutu(D, (-.13, -e - .085, 0), (.10, -e - .02, .46), hexc('#4a2f1a')); [dal(W, [(x, -e - .09, 0), (x, -e - .09, .47)], .02, AHSAP, 6) for x in (-.14, .11)]; dal(W, [(-.2, -e - .09, .48), (.17, -e - .09, .48)], .028, AHSAP, 6)
    for z in (.42, .70):
        for s in (0, 1): g = Ag(); kutu(g, (-.022, -q - .068, h * z), (.022, -q - .05, h * z + .2), hexc('#140b06')) if s == 0 else kutu(g, (q + .05, -.022 + .12, h * z), (q + .068, .022 + .12, h * z + .2), hexc('#140b06')); g.bitir('toprak')
    c = '#b03a26' if v < 4 else '#a82a22'; flama(F, q + .075, h * .86, -.12, c); Q = q + .14
    if v < 3:
        kutu(W, (-Q, -Q, h), (Q, Q, h + .05), AHSAP2); [dal(W, [(x, y, h - .2), (x * 1.3, y * 1.3, h + .01)], .022, AHSAP, 6) for x, y in ((q, -q), (-q, -q), (q, q), (0, -q), (q, 0))]
        if v < 2:
            for x, y in ((-Q, -Q), (Q, -Q), (Q, Q), (-Q, Q)): dal(W, [(x * .95, y * .95, h), (x * .95, y * .95, h + .52)], .026, AHSAP, 7)
            for a, b in (((-Q, -Q), (Q, -Q)), ((Q, -Q), (Q, Q)), ((Q, Q), (-Q, Q)), ((-Q, Q), (-Q, -Q))):
                for z in (.13, .24): dal(W, [(a[0] * .95, a[1] * .95, h + z), (b[0] * .95, b[1] * .95, h + z)], .017, AHSAP2, 6)
        else: dis(T, K, v, -Q, -Q, Q, Q, h + .05, r, 4, .07, .13); [dal(W, [(x, y, h), (x, y, h + .56)], .026, AHSAP, 7) for x, y in ((-Q * .7, -Q * .7), (Q * .7, -Q * .7), (Q * .7, Q * .7), (-Q * .7, Q * .7))]
        saz_kirma(Q + .10, Q + .10, h + .52, .42, r, 90, 5)
    else:
        for i in range(5): x = -Q + 2 * Q * (i + .5) / 5; tas(T, (x, -q - .10, h - .06), (.045, .08, .07), hexc(SUR[v]['L'][0]), r, .2); tas(T, (q + .10, x, h - .06), (.08, .045, .07), hexc(SUR[v]['L'][0]), r, .2)
        blokd(T, K, v, -Q, -Q, Q, Q, h, .17, r); dis(T, K, v, -Q, -Q, Q, Q, h + .17, r, 4, .075, .15); bayrak(W, F, (0, 0, h + .15), .85, c)
    D.bitir('ahsap'); T.bitir('tas'); K.bitir('kerpic'); W.bitir('ahsap'); F.bitir('kumas')

# ---------- keşif yerleri ----------
def f_magara():
    r = rs(50); T = Ag(); kaya(T, (.0, .28, 0), (.80, .56, .74), r, hexc('#b0a27e'), 34); kaya(T, (.62, -.02, 0), (.40, .42, .46), r, hexc('#a6987a'), 26); kaya(T, (-.62, .02, 0), (.36, .40, .52), r, hexc('#bcae8a'), 26); kaya(T, (.0, .0, .66), (.52, .34, .24), r, hexc('#b5a782'), 24); D = Ag(); V = [(math.cos(t) * .27, -.30, .0 + max(0, math.sin(t)) * .56) for t in np.linspace(0, math.pi, 14)]; D.ek(V, [tuple(range(14))[::-1]], hexc('#120a07')); D.bitir('toprak')
    for i in range(9): t = math.pi * (i + .3) / 9; kaya(T, (math.cos(t) * .32, -.30, math.sin(t) * .56), (.11, .10, .09), r, hexc(KR[i % 3]) * .92, 16)
    for i in range(16): a = 3.6 + 2.4 * r.rand(); e = .7 + r.rand() * .35; q = .04 + .05 * r.rand(); kaya(T, (math.cos(a) * e, math.sin(a) * e * .8, 0), (q, q, q * .7), r, hexc(KR[i % 3]), 10)
    T.bitir('tas'); otcuk(r, (.7, -.4), 50); otcuk(r, (-.72, -.36), 40)
def f_mezar():
    r = rs(51); T, K = Ag(), Ag(); zemin(.66, r, '#94805a', 80, .06, daire=1); [kaya(T, (math.cos(a) * .55, math.sin(a) * .5, 0), (.11, .1, .1), r, hexc(KR[int(a * 3) % 3]), 16) for a in np.arange(0, 6.2, .52)]
    for x, y in ((-.16, .1), (.18, .06), (.02, -.16)):
        tas(K, (x, y, .11), (.085, .085, .095), hexc('#e4d9c0'), r, 1); tas(K, (x + .04, y - .04, .05), (.052, .052, .04), hexc('#d6c9ae'), r, .8)
        for s in (-1, 1): tas(K, (x + .055 + s * .03, y - .055 + s * .03, .11), (.02, .02, .023), hexc('#1c100a'), r, 1)
    for i in range(5): a = r.rand() * 6; p = np.array([r.normal(0, .25), r.normal(0, .2), .03]); dal(K, [p, p + [math.cos(a) * .2, math.sin(a) * .2, 0]], [.014, .011], hexc('#dccfb4'), 6)
    T.bitir('tas'); K.bitir('comlek', yumusak=True)
def f_terk():
    r = rs(52); T, W, D = Ag(), Ag(), Ag(); n = 14; V = [(0, 0, 0)] * 0
    for i in range(n + 1):
        for j in range(n + 1): u, v = i / n, j / n; V.append((-.62 + .8 * u, .30 - .72 * v + .1 * u, .72 * (1 - v) * (1 - .55 * u) * (1 - .3 * math.sin(v * 3.1)) + .03 * math.sin(u * 14 + v * 5)))
    D.ek(V, [(i * (n + 1) + j, i * (n + 1) + j + 1, (i + 1) * (n + 1) + j + 1, (i + 1) * (n + 1) + j) for i in range(n) for j in range(n) if not (i > 9 and j > 8)], hexc('#8a6442')); D.bitir('deri', yumusak=True); dal(W, [(-.66, .34, 0), (-.5, .24, .92)], .024, AHSAP, 7, .1, r); dal(W, [(.26, .5, 0), (-.46, .2, .82)], .022, AHSAP, 7, .1, r); dal(W, [(.0, -.5, .03), (.5, -.3, .04)], .022, AHSAP, 7, .1, r); [kaya(T, (.50 + math.cos(a) * .19, -.02 + math.sin(a) * .19, 0), (.05, .05, .045), r, hexc(KR[int(a) % 3]) * .8, 12) for a in np.arange(0, 6.2, .7)]; C = Ag(); kup(C, (.1, -.32, .05), 1, r=r); C.v = [q for q in C.v]; C.bitir('comlek', yumusak=True); T.bitir('tas'); W.bitir('ahsap')
def f_pinar():
    r = rs(53); T, S = Ag(), Ag(); donel(S, (0, 0, 0), [(0, .035), (.50, .035)], hexc('#2f7f86'), 40); S.bitir(mal('su', .06, .12, 7, .2, parlak=1, kar=0)); [kaya(T, (math.cos(a) * .58, math.sin(a) * .56, 0), (.12 + .05 * r.rand(), .11, .10 + .05 * r.rand()), r, hexc(KR[int(a * 3) % 3]) * .95, 18) for a in np.arange(0, 6.2, .43)]; kaya(T, (-.2, .62, 0), (.28, .2, .30), r, hexc(KR[0]), 24); T.bitir('tas'); [otcuk(r, (math.cos(a) * .66, math.sin(a) * .64), 60, .13, .3, ('#5f7a38', '#7f9444', '#4d6630')) for a in (.4, 2.2, 3.5, 5.3)]
def f_obsidyen():
    r = rs(54); C, T = Ag(), Ag()
    for x, y, h in ((-.2, .1, .5), (.05, -.05, .78), (.26, .1, .52), (-.05, .26, .62), (.1, -.26, .34), (-.3, -.14, .3)):
        w = .11; n = 6; ph = r.rand() * 6; d = r.normal(0, .12, 2); B = [np.array([x + math.cos(k / n * 6.28 + ph) * w, y + math.sin(k / n * 6.28 + ph) * w, 0]) for k in range(n)]; M_ = [q * [1, 1, 0] + [d[0] * .6, d[1] * .6, h * .7] for q in B]; C.ek(B + M_ + [np.array([x + d[0], y + d[1], h])], [(k, (k + 1) % n, (k + 1) % n + n, k + n) for k in range(n)] + [(k + n, (k + 1) % n + n, 2 * n) for k in range(n)], hexc('#17151d'))
    C.bitir(mal('obs', .08, .1, 5, .3, parlak=1)); [kaya(T, (math.cos(a) * .42, math.sin(a) * .4, 0), (.09, .09, .06), r, hexc(KR[int(a * 3) % 3]) * .85, 12) for a in np.arange(0, 6.2, .6)]; T.bitir('tas')
def f_resim():
    r = rs(55); T = Ag(); kaya(T, (0, .24, 0), (.72, .20, .82), r, hexc('#c9bc98'), 30, .4); kaya(T, (.6, .1, 0), (.2, .24, .26), r, hexc(KR[1]), 20); kaya(T, (-.62, .12, 0), (.18, .2, .2), r, hexc(KR[2]), 20); P = Ag(); s = .072; pp = lambda x, y: np.array([x * s - .05, -.02, .46 - y * s])
    B = Ag(); kutu(B, (-.55, .0, .05), (.52, .2, .86), hexc('#d6caa8')); B.bitir('tas')
    for x, y, a, b, q in KB['boga'][0]: V = KV2 / np.linalg.norm(KV2, axis=1, keepdims=True) * [a * s, .012, b * s]; P.ek(V + pp(x, y), KF2, hexc('#8f2f1e'))
    for L in KB['boga'][1]: dal(P, [pp(L[i], L[i + 1]) for i in range(0, len(L), 2)], .016, hexc('#8f2f1e'), 6)
    for x, z in ((-.42, .75), (.38, .7), (.42, .55)): tas(P, (x, -.01, z), (.035, .01, .045), hexc('#a8402a'), r, 1)
    P.bitir('kumas'); T.bitir('tas')
