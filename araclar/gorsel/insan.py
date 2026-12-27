"""İnsanlar: MakeHuman temel bedeni (CC0) + kendi giysi, silah ve duruşlarımız. Yüz +X yönünde.
MH klasörü: base.obj, default.mhskel, default_weights.mhw (bkz. BENIOKU.md)"""
from kit import *
import hayvan as HV
MH = os.environ.get('MH', os.path.expanduser('~/.cache/makehuman')); OLC = .0485
def _yukle():
    V, G, g = [], {}, None
    for l in open(f'{MH}/base.obj'):
        if l.startswith('v '): V.append([float(x) for x in l.split()[1:4]])
        elif l[0] == 'g': g = l.split()[1]
        elif l[0] == 'f': G.setdefault(g, []).append([int(x.split('/')[0]) - 1 for x in l.split()[1:]])
    V = np.array(V); d = json.load(open(f'{MH}/default.mhskel')); J = {k: V[v].mean(0) for k, v in d['joints'].items()}; w = json.load(open(f'{MH}/default_weights.mhw'))['weights']
    ev = lambda p: np.stack([p[..., 2], p[..., 0], p[..., 1] + 8.17], -1); B = {k: (ev(J[q['head']]), ev(J[q['tail']]), q['parent']) for k, q in d['bones'].items()}
    sira = []; 
    def gez(k):
        if k in sira: return
        if B[k][2]: gez(B[k][2])
        sira.append(k)
    for k in B: gez(k)
    W = np.zeros((len(V), len(sira)), 'f4')
    for k, L in w.items():
        for i, q in L: W[i, sira.index(k)] = q
    W /= np.maximum(W.sum(1, keepdims=True), 1e-6); return ev(V), {k: v for k, v in G.items() if 'joint' not in k}, B, sira, W
V0, G0, B0, SIRA, W0 = _yukle(); IX = {k: i for i, k in enumerate(SIRA)}
def hiza(a, b):
    a, b = a / np.linalg.norm(a), b / np.linalg.norm(b); return np.array(Vector(a).rotation_difference(Vector(b)).to_matrix())
yv = lambda *a: np.array(a, float)

class Beden:
    def __init__(s, kadin=0, genis=1., bas=1.13, el=1.18):
        V = V0.copy(); z = V[:, 2]; g = np.exp(-((z - 13.3) / 1.6) ** 2)[:, None]; kal = np.exp(-((z - 8.3) / 1.5) ** 2)[:, None]; bel = np.exp(-((z - 10.6) / 1.1) ** 2)[:, None]
        k = (1 + (.16 * genis if not kadin else -.04) * g + (.10 if kadin else 0) * kal - (.08 if kadin else 0) * bel); s.B = {a: (p * 1., q * 1., r) for a, (p, q, r) in B0.items()}
        def ge(P): z = P[..., 2:3]; g = np.exp(-((z - 13.3) / 1.6) ** 2); kal = np.exp(-((z - 8.3) / 1.5) ** 2); bel = np.exp(-((z - 10.6) / 1.1) ** 2); f = 1 + (.16 * genis if not kadin else -.04) * g + (.10 if kadin else 0) * kal - (.08 if kadin else 0) * bel; return np.concatenate([P[..., :1], P[..., 1:2] * f, z], -1)
        V = ge(V); s.B = {a: (ge(p), ge(q), r) for a, (p, q, r) in s.B.items()}
        if kadin: V[:, 0] += .30 * (W0[:, IX['breast.L']] + W0[:, IX['breast.R']])
        # okunaklılık için baş ve eller bir tutam büyük
        for kok, o in (('head', bas), ('wrist.L', el), ('wrist.R', el)):
            m = np.array([kok == b or s._alt(b, kok) for b in SIRA]); w = W0[:, m].sum(1, keepdims=True); c = s.B[kok][0]; V = V + w * (V - c) * (o - 1)
            for b in SIRA:
                if b == kok or s._alt(b, kok): p, q, r = s.B[b]; s.B[b] = (c + (p - c) * o, c + (q - c) * o, r)
        s.V = V * OLC; s.B = {a: (p * OLC, q * OLC, r) for a, (p, q, r) in s.B.items()}; s.kadin = kadin
    def _alt(s, b, k):
        while B0[b][2]:
            b = B0[b][2]
            if b == k: return True
        return False
    def poz(s, P):
        """P: egil, don, yana, bas(yukarı/aşağı), basd, L/R bacak=(uyluk,diz), elL/elR=hedef bilek yeri (dünya) ya da kolL/kolR=(üst,alt yön), cok (kalça alçalma)"""
        M = {}; G = np.eye(3); T = {}
        govd = don(0, P.get('egil', 0), 0) ; Rg = donz(P.get('don', 0)) @ don(P.get('yana', 0), 0, 0) @ govd
        hp = np.array([P.get('x', 0.), 0, -P.get('cok', 0.)])
        for b in SIRA:
            h, t, pr = s.B[b]; Rp, hw = (np.eye(3), h + hp) if pr is None else (M[pr][0], M[pr][0] @ (h - s.B[pr][0]) + M[pr][1]); R = Rp
            if b == 'spine05': R = donz(P.get('don', 0) * .3) @ don(P.get('yana', 0) * .4, P.get('egil', 0) * .45, 0) @ Rp
            elif b == 'spine03': R = Rg
            elif b == 'neck02': R = don(0, -P.get('egil', 0) * .5, 0) @ Rp
            elif b == 'head': R = donz(P.get('don', 0) * .25 + P.get('basd', 0)) @ don(P.get('basy', 0), P.get('bas', 0) + P.get('egil', 0) * .25, 0)
            for i, y in enumerate('LR'):
                sg = 1 if y == 'L' else -1
                if b == f'upperleg01.{y}': u, k = P.get('bac' + y, (0, .04)); ac = P.get('acik', .05); T[y] = (yv(math.sin(u), sg * ac, -math.cos(u)), yv(math.sin(u - k), sg * ac * .3, -math.cos(u - k))); e = s.B[f'lowerleg01.{y}'][0]; R = hiza(e - h, T[y][0])
                elif b == f'lowerleg01.{y}': e = s.B[f'foot.{y}'][0]; R = hiza(e - h, T[y][1])
                elif b == f'foot.{y}': u, k = P.get('bac' + y, (0, .04)); R = donz(sg * .16) @ don(0, max(-.1, (k - u) * .75) if u - k < 0 else -(u - k) * .3, 0)
                elif b == f'upperarm01.{y}':
                    e, w = s.B[f'lowerarm01.{y}'][0], s.B[f'wrist.{y}'][0]; a1, a2 = np.linalg.norm(e - h), np.linalg.norm(w - e)
                    if 'el' + y in P:
                        q = np.asarray(P['el' + y], float) - hw; D = np.clip(np.linalg.norm(q), .02, (a1 + a2) * .995); q = q / np.linalg.norm(q); ca = np.clip((a1 * a1 + D * D - a2 * a2) / (2 * a1 * D), -1, 1); po = Rg @ np.asarray(P.get('dir' + y, (-.5, sg * .75, -.6)), float); po = po - q * (po @ q); po /= np.linalg.norm(po) + 1e-9; d1 = q * ca + po * math.sqrt(1 - ca * ca); T['a' + y] = (d1, q * D - d1 * a1)
                    else: u, v = P.get('kol' + y, ((0, .2, -1), (.12, .08, -1))); T['a' + y] = (Rg @ (yv(*u) * [1, sg, 1]), Rg @ (yv(*v) * [1, sg, 1]))
                    R = hiza(e - h, T['a' + y][0])
                elif b == f'lowerarm01.{y}': R = hiza(s.B[f'wrist.{y}'][0] - h, T['a' + y][1])
            M[b] = (R, hw)
        s.M = M; Rm = np.array([M[b][0] for b in SIRA]); H0 = np.array([s.B[b][0] for b in SIRA]); H1 = np.array([M[b][1] for b in SIRA]); O = H1 - np.einsum('nij,nj->ni', Rm, H0)
        A = np.einsum('vn,nij->vij', W0, Rm); o = W0 @ O; X = np.einsum('vij,vj->vi', A, s.V) + o; dz = 0 if P.get('serbest') else -X[G_AYAK, 2].min(); X[:, 2] += dz; s.dz = dz; s.X = X; s.P = P; return s
    def yer(s, b, p=(0, 0, 0)):   # kemiğe bağlı nokta (dinlenme konumundaki eksenlerle)
        R, h = s.M[b]; return R @ np.asarray(p, float) + h + [0, 0, s.dz]
    def R(s, b): return s.M[b][0]
    def avuc(s, y): return s.yer(f'wrist.{y}', (s.B[f'finger3-1.{y}'][0] - s.B[f'wrist.{y}'][0]) * .95)
G_BED = np.unique(np.concatenate(G0['body'])); G_AYAK = np.array([i for i in G_BED if V0[i, 2] < 1.2])
def sec(g, f): return [q for q in G0[g] if f(V0[q].mean(0))]
def nor(X, F):
    n = np.zeros_like(X); a = np.array([q[:3] for q in F]); c = np.cross(X[a[:, 1]] - X[a[:, 0]], X[a[:, 2]] - X[a[:, 0]])
    for q in range(4): np.add.at(n, np.array([f[q % len(f)] for f in F]), c)
    return n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-12)
def kabuk(ag, s, F, renk, sis=0., f=None):
    X = s.X
    if sis: X = X + nor(X, F) * sis
    u = np.unique(np.concatenate(F)); m = np.zeros(len(X), int); m[u] = np.arange(len(u)); c = np.broadcast_to(renk, (len(u), 3)).copy()
    if f is not None: c = c * f(V0[u])[:, None]
    ag.ek(X[u], [[m[i] for i in q] for q in F], c)

def sac_(ag, s, r, renk, uzun=0, top=0):
    """saç tutamları: kafatasından çıkan ince şeritler"""
    c = hexc(renk); b = G_BED[(V0[G_BED, 2] > 15.45)]; P0 = V0[b]; m = (P0[:, 2] > 16.0 - (P0[:, 0] < .2) * .75 - (P0[:, 0] < -.3) * .5) & ~((P0[:, 0] > .75) & (P0[:, 2] < 16.15)); b = b[m]; n = 520 if uzun else 380; b = b[r.randint(0, len(b), n)]; X = s.X[b]; ck = s.yer('head', s.B['head'][1] * 0 + yv(.0, 0, .035)); N = X - ck; N /= np.linalg.norm(N, axis=1, keepdims=True); Rb = s.R('head')
    geri = Rb @ yv(-1, 0, 0); A = X + N * .003; as_ = Rb @ yv(-.35, 0, -1.)
    if uzun: L = .055 + .05 * r.rand(n, 1); arka = (N @ geri > -.1)[:, None]; B_ = A + N * .012 + as_ * L * np.where(arka, 1.25, .55); M_ = A + N * .016 + (as_ * .3 + geri * .1) * L
    else: L = .022 + .014 * r.rand(n, 1); B_ = A + N * .010 + (geri * .7 + as_ * .35) * L; M_ = A + N * .011 + geri * L * .4
    k = c * (.7 + .7 * r.rand(n, 1)); serit(ag, A, M_, .017, k, [.3, .4, .5]); serit(ag, M_, B_, .015, k, [.3, .4, .5]); V = np.array(sorted(set(b))); 
    F = [q for q in G0['body'] if V0[q].mean(0)[2] > 15.9 - (V0[q].mean(0)[0] < .1) * .8 and not (V0[q].mean(0)[0] > .72 and V0[q].mean(0)[2] < 16.25)]; kabuk(ag, s, F, c * .8, .005)
    if top: p = s.yer('head', yv(-.055, 0, .075)); tas(ag, p, (.026, .024, .026), c, r, 1, .08)
def sakal_(ag, s, r, renk):
    c = hexc(renk); b = G_BED[(V0[G_BED, 2] > 14.55) & (V0[G_BED, 2] < 15.0) & (V0[G_BED, 0] > .75) & (np.abs(V0[G_BED, 1]) < .75)]; n = 150; b = b[r.randint(0, len(b), n)]; A = s.X[b]; Rb = s.R('head'); d = Rb @ yv(.25, 0, -1); serit(ag, A, A + (d + r.normal(0, .18, (n, 3))) * (.018 + .02 * r.rand(n, 1)), .012, c * (.7 + .6 * r.rand(n, 1)), [.4, .4, .4])

def sapli(W, a, b, R=.0105, renk='#8a5c32'): dal(W, [a, (np.asarray(a) + b) / 2, b], R, hexc(renk), 7)
def arac(ad, g, d, W, C, D, r):
    """g: tutma yeri, d: sapın yönü (uca doğru)"""
    d = np.asarray(d, float); d /= np.linalg.norm(d); u = np.cross(d, [0, 0, 1.]); u = u / np.linalg.norm(u) if np.linalg.norm(u) > .1 else yv(0, 1, 0); n = np.cross(u, d)
    if ad == 'balta': sapli(W, g - d * .07, g + d * .19, .011); p = g + d * .165; V = [p + u * a + n * b + d * c for a, b, c in ((.016, .05, .0), (-.016, .05, .0), (.016, -.02, .024), (-.016, -.02, .024), (.016, -.02, -.024), (-.016, -.02, -.024), (.003, -.085, .04), (.003, -.085, -.04))]; C.ek(V, [(0, 2, 6, 7, 4), (1, 5, 7, 6, 3), (0, 1, 3, 2), (0, 4, 5, 1), (2, 3, 6), (4, 7, 5)], hexc('#5a5a5e')); dal(D, [p - d * .02, p + d * .02], .017, hexc('#c9a56a'), 8)
    elif ad == 'orak': sapli(W, g - d * .03, g + d * .05, .011); t = np.linspace(0, 2.5, 9); Q = [g + d * (.05 + .055 * math.sin(a)) + n * -.055 * (1 - math.cos(a)) for a in t]; dal(C, Q, [.010, .012, .012, .012, .011, .010, .008, .006, .002], hexc('#6a6660'), 6)
    elif ad in ('mizrak', 'zipkin', 'atmizrak'):
        L = dict(mizrak=(.36, .40), zipkin=(.26, .36), atmizrak=(.34, .46))[ad]; sapli(W, g - d * L[0], g + d * L[1], .0098); p = g + d * L[1]; w, L2 = (.026, .105) if ad != 'zipkin' else (.013, .08); dal(D, [p - d * .035, p], .0135, hexc('#d9c090'), 8); C.ek([p - u * w * .5, p + d * L2 * .3 - u * w, p + d * L2, p + d * L2 * .3 + u * w, p + u * w * .5, p + d * L2 * .3 + n * .007, p + d * L2 * .3 - n * .007], [(0, 1, 5), (1, 2, 5), (2, 3, 5), (3, 4, 5), (4, 0, 5), (1, 0, 6), (2, 1, 6), (3, 2, 6), (4, 3, 6), (0, 4, 6)], hexc(D.uc))
    elif ad == 'kilic': dal(W, [g - d * .035, g + d * .03], .010, hexc('#3a2416'), 7); tas(D, g - d * .042, (.013,) * 3, hexc('#c9a050'), r, 1); dal(D, [g + d * .033 - n * .045, g + d * .033 + n * .045], .008, hexc('#c9a050'), 7); C.ek([g + d * .035 + n * .018, g + d * .035 - n * .018, g + d * .28 + n * .014, g + d * .28 - n * .014, g + d * .33, g + d * .16 + u * .006, g + d * .16 - u * .006], [(0, 2, 5), (2, 4, 5), (4, 3, 5), (3, 1, 5), (1, 0, 5), (2, 0, 6), (4, 2, 6), (3, 4, 6), (1, 3, 6), (0, 1, 6)], hexc('#c4ccd4'))
    elif ad == 'topuz': sapli(W, g - d * .07, g + d * .24, .014, '#6a4526'); p = g + d * .24; tas(C, p, (.05, .05, .055), hexc('#6d6860'), r, .9, .1); [dal(D, [p - d * .03 + a, p + d * .03 - a], .007, hexc('#c9a56a'), 5) for a in (u * .05, n * .05)]
    elif ad == 'asa':
        sapli(W, g - d * .36, g + d * .30, .012, '#6e4a2a'); p = g + d * .31; tas(D, p + [0, 0, .02], (.032, .028, .034), hexc('#e4d9c0'), r, .9); [dal(D, [p + [0, s * .02, .03], p + [0, s * .06, .06], p + [0, s * .07, .12]], [.01, .008, .002], hexc('#cbb88f'), 6) for s in (-1, 1)]; [serit(D, [p - [0, 0, .02]], [p + yv(.02 * i, .03 * i - .03, -.09)], .016, hexc(x)) for i, x in enumerate(('#c4483a', '#e8d3a4', '#3f7a80'))]
def yay(W, F, g, ger, d=(1, 0, 0), h=.20):
    d = np.asarray(d, float); d /= np.linalg.norm(d); t = np.linspace(-1, 1, 13); k = .055 + ger * .03; Q = [g + d * (.0 - k * q * q) + [0, 0, h * q * (1 - ger * .06)] for q in t]; dal(W, Q, [.004, .007, .009, .010, .011, .0115, .012, .0115, .011, .010, .009, .007, .004], hexc('#8a5228'), 7); m = g - d * (k + ger * .15); dal(F, [Q[0], m, Q[-1]], .0022, hexc('#efe4cc'), 4)
    if ger > .1: dal(W, [m, m + d * .27], .0042, hexc('#c9a56a'), 5); p = m + d * .27; F.ek([p + [0, .009, 0], p - [0, .009, 0], p + d * .035], [(0, 1, 2)], hexc('#3a3940')); F.ek([m + [0, 0, .012], m - [0, 0, .012], m + d * .04 - [0, 0, .012], m + d * .04 + [0, 0, .012]], [(0, 1, 2, 3)], hexc('#efe4cc'))
def kalkan(K, C, p, n, tur, r):
    """yuvarlak kalkan: n dış yön"""
    n = np.asarray(n, float); n /= np.linalg.norm(n); R = hiza(yv(0, 0, 1), n); Rk = dict(deri=.115, bakir=.12, demir=.135, kara=.115)[tur]; c = hexc(dict(deri='#b98a58', bakir='#a5522a', demir='#8e2c20', kara='#3a2a40')[tur]); pr = [(0, .035), (Rk * .3, .032), (Rk * .7, .018), (Rk, 0), (Rk * .97, -.01), (0, -.002)]; donel(K, p, pr, c, 26, 1, R); ko = hexc(dict(deri='#5a3a20', bakir='#d08a4a', demir='#b2b2ae', kara='#8a8290')[tur]); H = C if tur in ('bakir', 'demir') else K; donel(H, p, [(Rk * .95, .003), (Rk * 1.03, .006), (Rk * 1.03, -.008), (Rk * .95, -.008)], ko, 26, 1, R); donel(H, p, [(0, .058), (.022, .05), (.032, .034)], ko, 12, 1, R)
    for i in range(6): a = i * 1.047; q = p + R @ yv(math.cos(a) * Rk * .62, math.sin(a) * Rk * .62, .024); tas(H if tur != 'deri' else K, q, (.009,) * 3, ko if tur != 'deri' else hexc('#7a3f24'), r, 1)
    if tur in ('demir', 'kara'): kr = hexc('#e8d3a4' if tur == 'demir' else '#a83a44'); [dal(K, [p + R @ yv(-math.cos(a) * Rk * .85, -math.sin(a) * Rk * .85, .012), p + R @ yv(-math.cos(a) * .035, -math.sin(a) * .035, .036)], .007, kr, 5) for a in (.78, 2.35, 3.92, 5.5)]

TENLER = ['#a9713f', '#8f5a32', '#ba8350']; SACLAR = ['#2a1b12', '#3a2416', '#1c1310', '#5a3820', '#2a1b12', '#6a4426']
# giyim: ust=(renk, kol uzunluğu), etek=(renk, dm cinsinden alt sınır), bacak=(renk, üst, alt)
GIY = dict(
    e0=dict(etek=('#94603a', 4.4), capraz='#94603a', sakal=1, sac=0), e1=dict(ust=('#8a8a5e', 2.3), etek=('#8a8a5e', 4.2), sakal=1, sac=3, kemer='#5a3820'), k0=dict(kadin=1, ust=('#c4a878', 2.2), etek=('#c4a878', 2.6), sac=1, uzun=1, kemer='#8a3a2a'), k1=dict(kadin=1, ust=('#a4583a', 2.2), etek=('#a4583a', 2.2), sac=3, uzun=1, kemer='#d8c090'),
    mizrak=dict(ust=('#a8482c', 2.2), etek=('#8a3a24', 4.6), pel='#6a4a30', sakal=1, sac=0, arac='mizrak', kalkan='deri', bant='#e8d3a4', tuy=1, tozluk='#8a6440'), okcu=dict(ust=('#74805a', 2.4), etek=('#626b48', 4.4), pel='#565840', sac=5, yay=1, okluk=1, tozluk='#7a5a3a', bant='#c9a050'),
    saman=dict(ust=('#d8caa6', 4.2), etek=('#cbbd98', .9), pel='#6a5a4c', sac='#8d8378', uzun=1, sakal=1, arac='asa', boynuz=1, kemer='#8a3a2a'), savasci=dict(ust=('#b8653a', 2.0), etek=('#7a3a24', 4.6), pel='#9c3826', sakal=1, sac=2, arac='mizrak', uc='#d8843c', kalkan='bakir', migfer='bakir', gogus='#c8783c', tozluk='#a8643a', olc=1.05),
    demir=dict(ust=('#8b8c8a', 4.0), etek=('#8b8c8a', 5.0), pel='#8e2c20', sakal=1, sac=0, arac='kilic', kalkan='demir', migfer='demir', zirh=1, bacak=('#4a3a30', 8.2, .8), tozluk='#8b8c8a', olc=1.07),
    rmizrak=dict(ust=('#575163', 2.2), etek=('#454050', 4.4), pel='#3a2434', sakal=1, sac=2, arac='mizrak', kalkan='kara', boya=1, bacak=('#4a3040', 8.2, 2.), bant='#d9cfb8'), rokcu=dict(ust=('#675a72', 2.4), etek=('#51465a', 4.4), sac=0, uzun=1, yay=1, okluk=1, boya=1, bacak=('#4a3040', 8.2, 2.), bant='#d9cfb8'),
    reis=dict(ust=('#443a4e', 3.2), etek=('#352d3c', 3.0), pel='#5a1c22', sakal=1, sac=2, arac='mizrak', uc='#d8843c', kalkan='bakir', migfer='bakir', boynuz=1, bacak=('#3a2a34', 8.2, 1.5), olc=1.24, kurk=1), ryikici=dict(etek=('#4a2a30', 4.2), capraz='#4a2a30', sakal=1, sac=2, arac='topuz', boya=1, bacak=('#4a3040', 8.2, 2.), genis=1.5, olc=1.12))
GIY |= dict(atli=dict(GIY['mizrak'], arac='atmizrak', at=1, uc='#c9974a', etek=('#8a3a24', 5.2)), atokcu=dict(GIY['okcu'], at=1, etek=('#626b48', 5.2)), zirhli=dict(GIY['demir'], arac='atmizrak', uc='#d4dce4', at=1, atzirh=1, etek=('#8b8c8a', 5.6)), ratli=dict(GIY['rmizrak'], arac='atmizrak', at=1, etek=('#454050', 5.2)))
_BD = {}
def giydir(g, P, seed=0, W=None, yuk=None, sal=0.):
    r = rs(seed); o = GIY[g]; ky = (o.get('kadin', 0), o.get('genis', 1.)); s = _BD.get(ky) or _BD.setdefault(ky, Beden(*ky)); s.poz(P); T, K, S, D, W, C, F, Z = [Ag() for _ in range(8)]; D.uc = o.get('uc', '#3f3e45'); ten = hexc(TENLER[(seed * 7 + len(g)) % 3])
    kabuk(T, s, G0['body'], ten); [kabuk(T, s, G0[f'helper-{y}-eye'], hexc('#2a1a12')) for y in 'lr']
    cl = lambda V: .93 + .14 * np.sin(V[:, 1] * 6 + V[:, 2] * .8) * np.sin(V[:, 0] * 5)
    if o.get('bacak'): c, a, b = o['bacak']; kabuk(K, s, sec('helper-tights', lambda q: b < q[2] < a and abs(q[1]) < 3.2), hexc(c), .004, cl)
    if o.get('tozluk'): kabuk(S, s, sec('helper-tights', lambda q: .3 < q[2] < 3.6), hexc(o['tozluk']), .007)
    else: kabuk(S, s, sec('helper-tights', lambda q: .0 < q[2] < 1.0), hexc('#6a4a2c'), .005)
    if o.get('ust'): c, ko = o['ust']; kabuk(Z if o.get('zirh') else K, s, sec('helper-tights', lambda q: 8.4 < q[2] < 14.25 and (abs(q[1]) < ko)), hexc(c), .010, cl)
    if o.get('capraz'): kabuk(S, s, sec('helper-tights', lambda q: 9.0 < q[2] < 14.2 and abs(q[1]) < 1.7 and (q[1] * 1.0 + (q[2] - 11.6) * .55) > -.35), hexc(o['capraz']), .010, cl)
    c, alt = o['etek']; kabuk(Z if o.get('zirh') else (S if o.get('capraz') else K), s, sec('helper-skirt', lambda q: q[2] > alt), hexc(c), .003, lambda V: cl(V) * (.9 + .15 * np.sin(np.arctan2(V[:, 1], V[:, 0]) * 14)))
    kb = sec('helper-tights', lambda q: 9.0 < q[2] < 9.75 and abs(q[1]) < 1.9); kabuk(S, s, kb, hexc(o.get('kemer', '#5a3820')), .018)
    if o.get('gogus'): kabuk(C, s, sec('helper-tights', lambda q: 10.2 < q[2] < 13.9 and abs(q[1]) < 1.35), hexc(o['gogus']), .018)
    if o.get('zirh'): [tas(C, s.yer(f'upperarm01.{y}', (0, 0, .012)), (.047, .043, .036), hexc('#a4a5a4'), r, 1) for y in 'LR']
    if o.get('kurk'): [tas(S, s.yer(b, (0, 0, .012)) + r.normal(0, .02, 3), (.04, .036, .03), hexc('#6a5a4a'), r, 1, .25) for b in ('upperarm01.L', 'upperarm01.R', 'neck01', 'shoulder01.L', 'shoulder01.R') for _ in range(4)]
    if g in ('k0', 'k1', 'saman', 'e0', 'okcu', 'reis'):   # kolye
        for i in range(15): a = (i / 14 - .5) * 2.4; q = s.yer('spine01', (.078 * math.cos(a) + .01, .062 * math.sin(a), .035 - .045 * math.cos(a))); tas(S, q, (.0075,) * 3, hexc('#efe0bd' if i % 3 else '#b03a2a'), r, 1)
    sr = o['sac'] if isinstance(o['sac'], str) else SACLAR[(o['sac'] + seed) % 6]
    if not o.get('migfer'): sac_(S, s, r, sr, o.get('uzun', 0), top=(g == 'e1' or g == 'rmizrak'))
    if o.get('sakal'): sakal_(S, s, r, sr)
    hb = lambda *p: s.yer('head', yv(*p)); Rh = s.R('head')
    if o.get('bant'): t = np.linspace(0, 6.2832, 20); dal(K, [hb(.012 + .068 * math.cos(a), .056 * math.sin(a), .066 + .006 * math.cos(a)) for a in t], .0065, hexc(o['bant']), 6)
    if o.get('tuy'): [F.ek([hb(-.05, y - .008, .07), hb(-.05, y + .008, .07), hb(-.075, y * 1.8 + .012, .155), hb(-.08, y * 1.8 - .008, .165)], [(0, 1, 2, 3)], hexc(x)) for y, x in ((-.012, '#efe4cc'), (.014, '#b03a2a'))]
    if o.get('migfer'):
        H = C; c = hexc('#d08a4a' if o['migfer'] == 'bakir' else '#b2b2ae'); donel(H, hb(.008, 0, .045), [(.077, -.005), (.079, .02), (.070, .05), (.046, .074), (.015, .086), (.006, .105), (0, .107)], c, 22, np.array([1.04, .93, 1.]), Rh); dal(H, [hb(.008 + .081 * math.cos(a), .074 * math.sin(a), .046) for a in np.linspace(0, 6.2832, 24)], .007, c * .8, 6)
        if o['migfer'] == 'demir': dal(H, [hb(.090, 0, .05), hb(.094, 0, .015)], .007, c * .9, 6); [H.ek([hb(-.01, y * .076, .045), hb(.045, y * .070, .045), hb(.05, y * .066, .0), hb(.0, y * .072, -.01)], [(0, 1, 2, 3), (3, 2, 1, 0)], c * .9) for y in (-1, 1)]; serit(F, np.repeat([hb(-.0, 0, .14)], 60, 0) + r.normal(0, .004, (60, 3)), np.array([hb(-.05 - .05 * q, .012 * r.normal(), .13 - .05 * q) for q in r.rand(60)]), .008, hexc('#a82a1e'))
    if o.get('boynuz'):
        for y in (-1, 1): dal(S, [hb(.01, y * .05, .085), hb(.0, y * .095, .12), hb(.01, y * .10, .18), hb(.035, y * .085, .215)], [.015, .013, .008, .002], hexc('#e0d2b0'), 8)
        if g == 'saman': tas(S, hb(-.005, 0, .085), (.075, .066, .035), hexc('#7a5a3c'), r, 1, .1)
    if o.get('boya'): [tas(S, hb(.077 - abs(y) * .5, y, .03 + (abs(y) < .01) * .035), (.006, .011, .005), hexc('#c23a2a'), r, 1) for y in (-.032, .032, 0)]
    if o.get('pel'):
        n, m = 12, 12; c = hexc(o['pel']); V = []; Rg = s.R('spine01'); uz = .46 if not o.get('at') else .30
        for i in range(n + 1):
            u = i / n * 2 - 1
            for j in range(m + 1):
                v = j / m; a = u * (1.05 - .15 * v); w = .082 + .055 * v; p = yv(-math.cos(a) * (.055 + .05 * v) + .012, math.sin(a) * w * 1.15, .055 - .02 * abs(u)); q = s.yer('spine01', p); q = q + yv(0, 0, -uz * v) + (Rg @ yv(-1, 0, 0)) * (.03 * v + (sal * .16 + .02) * v * v) + yv(0, 1, 0) * .012 * math.sin(a * 6 + sal * 3) * v; V.append(q)
        F2 = [(i * (m + 1) + j, i * (m + 1) + j + 1, (i + 1) * (m + 1) + j + 1, (i + 1) * (m + 1) + j) for i in range(n) for j in range(m)]; K.ek(V, F2, c)
    # eller
    ar = P.get('arac', o.get('arac'))
    if ar: arac(ar, s.avuc('R'), P.get('yon', (0, 0, 1)), W, C, D, r)
    if o.get('yay'): yay(W, F, s.avuc('L'), P.get('ger', 0), P.get('yaydon', (.9, .0, -.35)))
    if o.get('okluk'):
        p = s.yer('spine02', (-.085, -.03, -.05)); d = s.R('spine02') @ yv(-.12, -.32, 1.); d /= np.linalg.norm(d); dal(S, [p - d * .05, p + d * .13], [.026, .031], hexc('#6a4326'), 10)
        for i in range(7): q = p + d * .12 + r.normal(0, .010, 3); dal(W, [q, q + d * .07], .0035, hexc('#c9a56a'), 4); F.ek([q + d * .045 + [0, .011, 0], q + d * .045 - [0, .011, 0], q + d * .085 - [0, .011, 0], q + d * .085 + [0, .011, 0]], [(0, 1, 2, 3)], hexc('#efe4cc' if i % 3 else '#b03a2a'))
    if o.get('kalkan'): n_ = yv(*P.get('kaly', (.55, .75, .1))); kalkan(S, C, s.avuc('L') + n_ / np.linalg.norm(n_) * .035, n_, o['kalkan'], r)
    return dict(ten=(T, 1), kumas=(K, 1), deri=(S, 0), comlek=(D, 0), ahsap=(W, 0), kilic=(C, 0), kumas2=(F, 0), zirh=(Z, 1)), s

# ---------- duruşlar (h: yürüyüş evresi 0-1) ----------
S_ = lambda f: math.sin(f * 2 * math.pi)
def adim(f, gen=.50, diz=1.0):
    L = {}
    for y, q in (('L', f), ('R', f + .5)): c = math.cos(q * 2 * math.pi); L['bac' + y] = (gen * S_(q) + .10 * max(0, c), .10 + diz * max(0, c) ** 1.3 * .95 + .12 * max(0, -c))
    return L
def durus(o, hal, i, n):
    sil = o.get('arac'); f = i / max(1, n); P = dict(bacL=(.03, .05), bacR=(-.05, .06), acik=.09, bas=0.)
    mz = sil in ('mizrak',); kl = o.get('kalkan')
    if hal == 'dur':
        P |= dict(kolL=((.02, .22, -1), (.30, .02, -1)), kolR=((.02, .20, -1), (.28, .02, -1)))
        if mz: P |= dict(elR=(.13, -.17, .50), yon=(.02, -.02, 1))
        if sil == 'asa': P |= dict(elR=(.15, -.16, .50), yon=(.05, -.03, 1))
        if sil == 'kilic': P |= dict(elR=(.12, -.19, .42), yon=(.55, -.1, .85))
        if sil == 'topuz': P |= dict(elR=(.12, -.17, .43), yon=(.2, -.35, 1))
        if kl: P |= dict(elL=(.13, .13, .50))
        if o.get('yay'): P |= dict(elL=(.13, .16, .43))
    elif hal == 'yuru':
        a = S_(f); P |= adim(f) | dict(egil=.09, kolL=((-.55 * a, .17, -1), (-.55 * a + .55, .02, -1)), kolR=((.55 * a, .17, -1), (.55 * a + .55, .02, -1)), don=-.10 * a)
        if mz: P |= dict(elR=(.13 + .03 * a, -.16, .47), yon=(.42, -.03, 1))
        if sil == 'asa': P |= dict(elR=(.15 + .06 * a, -.16, .50), yon=(.05 - .25 * a, -.03, 1))
        if sil == 'kilic': P |= dict(elR=(.10 + .06 * a, -.19, .42), yon=(.65, -.1, .75))
        if sil == 'topuz': P |= dict(elR=(.10 + .05 * a, -.15, .52), yon=(-.35, -.35, 1))
        if kl: P |= dict(elL=(.14 - .02 * a, .13, .50))
        if o.get('yay'): P |= dict(elL=(.13 - .05 * a, .16, .43))
    elif hal == 'kes':   # balta: kaldır, indir
        k = [.0, .35, .8, 1., .45, .05][i]; k = [1., .9, .45, .0, .12, .6][i]; g = yv(.17 + .06 * (1 - k), -.05 + .02 * k, .36 + .36 * k); d = yv(.75 - 1.25 * k, 0, -.45 + 1.5 * k); d /= np.linalg.norm(d); P |= dict(egil=.42 - .38 * k, acik=.14, bacL=(.42, .42), bacR=(-.26, .16), arac='balta', elR=g, elL=g - d * .055 + [0, .02, 0], yon=d, don=.12 - .3 * k, bas=.12)
    elif hal == 'topla':   # eğilip eliyle toplar
        k = [0, .6, 1, .4][i]; P |= dict(egil=.95 - .12 * k, cok=0, acik=.13, bacL=(.72, 1.05), bacR=(-.02, .62), arac=None, elR=(.24 + .05 * k, -.06, .15 + .10 * (1 - k)), elL=(.24 + .05 * (1 - k), .08, .16 + .08 * k), bas=.1)
    elif hal == 'bic':   # orak
        k = [0, .5, 1, .5][i]; P |= dict(egil=.85, acik=.14, bacL=(.62, .85), bacR=(-.12, .5), arac='orak', elR=(.26 - .08 * k, -.22 + .22 * k, .24), elL=(.25, .10, .27), yon=(.5, -.8 + 1.5 * k, -.12), don=.25 * k - .1, bas=.1)
    elif hal == 'zip':   # zıpkınla balık
        k = [0, .3, 1, .5][i]; d = yv(.55, .03, -.85); P |= dict(egil=.18 + .32 * k, acik=.14, bacL=(.36, .34), bacR=(-.26, .14), arac='zipkin', elR=(.10 + .11 * k, -.12, .56 - .16 * k), elL=(.20 + .09 * k, .03, .46 - .16 * k), yon=d, bas=.22)
    elif hal == 'vur':
        k = [0, 1, .7, .25][i]; P |= dict(egil=.05 + .22 * k, acik=.12, bacL=(.30 + .25 * k, .35 + .2 * k), bacR=(-.30 - .16 * k, .16), don=.35 * k - .35, bas=.05)
        if mz: P |= dict(elR=(-.02 + .22 * k, -.13, .52), yon=(1, .06, -.03))
        if sil == 'kilic': a = 2.2 - 2.4 * k; P |= dict(elR=(.10 + .13 * k, -.17 + .1 * k, .72 - .20 * k), yon=(math.cos(a), .2 * k, math.sin(a)))
        if sil == 'topuz': a = 2.3 - 2.7 * k; g = yv(.12 + .12 * k, -.06, .74 - .30 * k); d = yv(math.cos(a), 0, math.sin(a)); P |= dict(elR=g, elL=g - d * .05 + [0, .02, 0], yon=d, egil=.4 * k)
        if sil == 'asa': P |= dict(elR=(.18, -.14, .56 + .12 * k), yon=(.1 + .3 * k, 0, 1), elL=(.18, .16, .60 + .1 * k))
        if kl: P |= dict(elL=(.17, .10, .54), kaly=(.95, .35, .1))
        if o.get('yay'): g = [1, .0, .15, .6][i]; P = dict(bacL=(.24, .16), bacR=(-.24, .12), acik=.12, egil=.02, don=-.75, basd=.5, elL=(.235, .02, .62), elR=(.235 - .10 - .145 * g, -.03 - .02 * g, .625), ger=g, yaydon=(1, -.0, 0), dirR=(-.3, -1, .1))
    if hal in ('dus', 'yat'):
        P |= dict(serbest=1, arac=None, egil=-.1, acik=.2, bacL=(.35, .5), bacR=(.05, .15), kolL=((.2, 1, .0), (.5, 1, .3)), kolR=((-.2, 1, -.4), (.2, .6, .5)), bas=-.2)
    return P
N_ = dict(dur=1, yuru=8, kes=6, topla=4, bic=4, zip=4, vur=4, dus=1, yat=1)
MALZ = dict(ten='ten', kumas='kumas', deri='deri', comlek='comlek', ahsap='ahsap', kumas2='kumas', kilic=None, zirh=None)
def kisi(g, hal, i, k, seed=0):
    """k: yön 0 (bize doğru) .. 4 (bizden öteye)"""
    o = GIY[g]; yon = math.radians(-45 + 45 * k); n = N_[hal]; q = o.get('olc', 1.); R = donz(yon) * q; kay = np.zeros(3); at = o.get('at'); P = durus(o, hal, i, n)
    if at:   # atlı: bacaklar iki yana açık, gövde dik
        f = None if hal == 'dur' else i / n if hal == 'yuru' else .0; ol = hal in ('dus', 'yat'); sil = o.get('arac'); hop = 0 if f is None else .018 * math.sin(f * 4 * math.pi)
        if not ol:
            v = [0, 1, .7, .25][i] if hal == 'vur' else 0; P2 = dict(bacL=(1.0, 1.15), bacR=(1.0, 1.15), acik=.62, serbest=1, egil=.06 + .1 * v, elL=(.20, .06, .47), don=-.3 + .4 * v if hal == 'vur' else 0)
            if sil: P2 |= dict(elR=(.10 + .16 * v, -.18, .52), yon=(1, .05, .62 * (1 - v) - .22 * (hal == 'vur')))
            if o.get('kalkan'): P2 |= dict(elL=(.15, .14, .52), kaly=(.35, .95, .1))
            if o.get('yay'):
                g_ = [1, .0, .15, .6][i] if hal == 'vur' else 0
                if hal == 'vur': P2 |= dict(don=-.75, basd=.5, elL=(.235, .02, .62), elR=(.09 - .145 * g_, -.03, .625), ger=g_, yaydon=(1, 0, 0), dirR=(-.3, -1, .1))
                else: P2 |= dict(elL=(.16, .15, .50), elR=(.17, -.04, .47))
            P = P2; kay = yv(-.02, 0, .165 + hop)
        H = Ag(); dn = dict(atli=0, atokcu=2, zirhli=1, ratli=3)[g]; V, F, C, _, y, bi = HV.hayvan('at', f, yon=0, don_=dn, h=.0125, yat=hal == 'yat', p=(0, -.12 if ol else 0, 0)); Mx = lambda q: q @ donz(yon).T; H.ek(Mx(V), F.tolist(), C); H.ek(Mx(np.concatenate(y.v) + ([0, -.12, 0] if ol else 0)), y.f, np.concatenate(y.c)); H.bitir('deri', yumusak=True)
        if not ol:   # keçe eyer örtüsü ve dizgin
            E = Ag(); c = hexc('#97958e' if o.get('atzirh') else '#4a2530' if g == 'ratli' else '#b03a26' if g == 'atli' else '#4f6a4a'); n1, n2 = 10, 14; L0, L1 = (-.24, .22) if o.get('atzirh') else (-.14, .12); zc, Rr = .515 + hop, .142; Va = []
            for a in range(n1 + 1):
                for b in range(n2 + 1): x = L0 + (L1 - L0) * a / n1; t = (b / n2 * 2 - 1) * (2.25 if o.get('atzirh') else 1.75); e = max(0, abs(t) - 1.5) * .12; Va.append((x, math.sin(min(abs(t), 1.57)) * np.sign(t) * Rr, zc + math.cos(min(abs(t), 1.57)) * Rr - e * 1.3))
            E.ek(Mx(np.array(Va)), [(a * (n2 + 1) + b, (a + 1) * (n2 + 1) + b, (a + 1) * (n2 + 1) + b + 1, a * (n2 + 1) + b + 1) for a in range(n1) for b in range(n2)], c); E.bitir(METAL() if o.get('atzirh') else 'kumas')
            b0, b1, bd, _, _ = bi; Y = Ag(); m = b1 + bd * .17; dal(Y, [Mx(p) for p in (m + [0, .03, 0], b0 + [.02, .075, .06], yv(.12, .05, .66 + hop), b0 + [.02, -.075, .06], m + [0, -.03, 0])], .005, hexc('#3a2416'), 5); dal(Y, [Mx(m + yv(0, math.cos(t) * .04, math.sin(t) * .04)) for t in np.linspace(0, 6.283, 12)], .006, hexc('#3a2416'), 5)
            if o.get('atzirh'): dal(Y, [Mx(b1 + bd * .02 + [0, 0, .055]), Mx(b1 + bd * .15 + [0, 0, .045])], [.035, .022], hexc('#a4a5a4'), 8)
            Y.bitir('deri')
    pr, s = giydir(g, P, seed, sal=dict(yuru=.8, vur=.3).get(hal, 0) * (1.3 if at else 1)); Dn = None
    if hal in ('dus', 'yat'): e = -.85 if hal == 'dus' else -1.48; Dn = don(0, e, 0); mm = min((np.concatenate(a.v) @ Dn.T)[:, 2].min() for a, _ in pr.values() if a.n); kay = yv(.38 if hal == 'yat' else .18, .34 if at else 0, -mm)
    for ad, (a, yum) in pr.items():
        if not a.n: continue
        a.v = [((q @ Dn.T if Dn is not None else q) + kay) @ R.T for q in a.v]; a.bitir(METAL() if ad in ('zirh',) or (ad == 'kilic' and (o.get('uc') or o.get('migfer') or o.get('zirh'))) else mal('tasuc', .5, .2, 9, .25, parlak=1, kar=0) if ad == 'kilic' else MALZ[ad], yumusak=bool(yum))
def METAL(): return mal('maden', .38, .15, 60, .12, metal=.45, parlak=1, kar=0)

def yuk(tur, k):
    """sırtta taşınan yük; insanla aynı eksende, tek başına"""
    r = rs(4); s = _BD.get((0, 1.)) or _BD.setdefault((0, 1.), Beden(0, 1.)); s.poz(durus(GIY['e0'], 'dur', 0, 1)); W, C, T, F = Ag(), Ag(), Ag(), Ag(); p = s.yer('spine02', (-.135, 0, -.075)); cep = lambda d, m=.95: sepet(C, p, m, d, r, .10, .15)
    if tur == 'wood':
        for i in range(9): y, z = [(j, k2) for k2 in range(3) for j in range(3)][i]; q = p + yv(-.03 + .05 * z - .02, 0, .05 + y * .045) ; q = p + yv(-.02 - z * .04, (r.rand() - .5) * .03, .02 + y * .043); kutuk(W, q - [0, .17, 0], q + [0, .17, 0], .022, hexc('#6b4a2c'), r, KESIK, 7)
        for y in (-.09, .09): dal(C, [p + yv(-.05 + .075 * math.cos(t), y, .062 + .075 * math.sin(t)) for t in np.linspace(0, 6.283, 12)], .006, hexc('#c9a56a'), 5)
    elif tur == 'stone': cep((('#cfc3a2', '#bdb08d', '#ddd2b4'), .034))
    elif tur == 'flint': cep((('#2e2d34', '#4b4a50', '#3a3940'), .030))
    elif tur == 'meyve': cep((('#a01f30', '#7f1a2a', '#c23a40'), .02))
    elif tur == 'elma': cep((('#b92a22', '#c94a30', '#a8a03a'), .028))
    elif tur == 'ekmek': cep((('#c88a46', '#d9a25a', '#b87838'), .036))
    elif tur == 'tahil': n = 160; A = p + yv(-.02, 0, -.03) + r.normal(0, 1, (n, 3)) * [.02, .02, .01]; d = r.normal(0, .09, (n, 3)) + [-.10, 0, 1]; B = A + d * .30; serit(F, A, B, .007, secr(r, SAZR, n)); serit(F, B, B + d * .07, .016, hexc('#dcb35a')); dal(C, [p + yv(-.035 + .042 * math.cos(t), .042 * math.sin(t), .10) for t in np.linspace(0, 6.283, 12)], .007, hexc('#8a5a30'), 5)
    elif tur == 'un': cuval(C, p + yv(-.02, 0, -.02), .95, r, '#dccfae')
    elif tur == 'et': tas(T, p + yv(-.02, 0, .08), (.055, .11, .085), hexc('#8a3226'), r, .8, .12); tas(T, p + yv(-.045, .03, .10), (.035, .06, .05), hexc('#b05444'), r, .8, .1); [dal(C, [p + yv(-.076, -.05 + i * .032, .04), p + yv(-.082, -.05 + i * .032, .13)], .006, hexc('#e6d8bc'), 5) for i in range(4)]
    elif tur == 'balik':
        cep(None); [tas(T, p + yv(r.normal(-.0, .03), r.normal(0, .035), .15 + i * .010), (.02, .062, .022), hexc(('#7f9aa0', '#5f7f88', '#a5b8b8')[i % 3]), r, .9, .05, don(r.rand() * .8 - .2, 0, r.rand() * 3)) for i in range(6)]
    elif tur in ('su', 'sarap'): kup(C, p + yv(-.02, 0, -.05), 1.05, '#b86f43' if tur == 'su' else '#8f3f2a', r)
    for a, m, y in ((W, 'ahsap', 0), (C, 'comlek', 1), (T, 'et', 1), (F, 'saz', 0)):
        if a.n: a.v = [q @ donz(math.radians(-45 + 45 * k)).T for q in a.v]; a.bitir(m, yumusak=bool(y))
