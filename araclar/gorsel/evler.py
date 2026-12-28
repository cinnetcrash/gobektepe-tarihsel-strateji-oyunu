from kit import *

def ev0(v):   # dal ve saz kulübe
    r = rs(10 + v); T = Ag(); W = Ag(); R0, H = .74, 1.25; g = -math.pi / 2 + .02
    halka(T, R0 + .02, .13, r, .15, .085, bos=[(math.pi * 1.5 - .26, math.pi * 1.5 + .26, 1)], kal=.13)
    def P(u, q): ac = .30 * max(0, 1 - q / .52) ** .4; a = g + ac + u * (2 * math.pi - 2 * ac); q = min(q, 1); z = .06 + (H - .06) * q; k = (1 - q ** 2.1) ** .62; return np.array([math.cos(a) * R0 * k * .98, math.sin(a) * R0 * k * .98, z])
    for i in range(26): a = i / 26; dal(W, [P(a, q) * [.93, .93, 1] for q in (0, .3, .6, .85, 1)], [.022, .02, .017, .014, .01], AHSAP, 6, .2, r)
    saz_yuzey(P, r, 9, 270, .2, .026)
    for q in (.27, .52, .74): dal(W, [P(u, q) * [1.05, 1.05, 1] + [0, 0, .02] for u in np.linspace(0, 1, 30)], .011, hexc('#7a5630'), 5)
    for k in range(7): a = k * .9; dal(W, [(math.cos(a) * .07, math.sin(a) * .07, H - .12), (-math.cos(a) * .05, -math.sin(a) * .05, H + .16 + r.rand() * .06)], [.016, .01], AHSAP, 6, .2, r)
    y = -R0 * 1.0; D = Ag(); kutu(D, (-.17, y + .06, 0), (.17, y + .1, .55), hexc('#120a06')); D.bitir('deri')
    kapi_(W, None, (-.18, y - .02), (.18, y - .02), .56, r); saz_yuzey(lambda u, q: np.array([-.26 + .52 * u, y - .16 + .26 * q, .55 + .2 * q]), r, 3, 44, .5, .024)
    K = Ag(); K.ek([(-.16, y - .015, .53), (.05, y - .02, .53), (.0, y - .06, .3), (-.03, y - .03, .02), (-.17, y - .015, .02), (-.1, y - .035, .28)], [(0, 5, 2, 1), (5, 4, 3, 2), (0, 4, 5)], hexc(('#9a5f38', '#7f5c3a', '#b08050')[v])); K.bitir('deri')
    esya(v, r, W, T); T.bitir('tas'); W.bitir('ahsap')

def esya(v, r, W, T, m=.88):
    C = Ag()
    if v == 0: deri_ger(W, (m + .02, -.42), (m + .02, .12), .48, r)
    if v == 1: kup(C, (m - .05, -.62, 0), 1.1, r=r); kup(C, (m + .1, -.42, 0), .8, '#b86f43', r); sepet(C, (-.55, -m - .05, 0), .8, (('#8f1f2a', '#6b1f3a'), .02), r)
    if v == 2: odunluk(W, (m, -.3, 0), r, 9, .4, .036, math.pi / 2); cuval(C, (-.55, -m - .02, 0), .9, r)
    C.bitir('comlek', yumusak=True)

def ev1(v):   # yuvarlak taş duvar, konik saz çatı
    r = rs(20 + v); T = Ag(); W = Ag(); R = .70; h = .52; halka(T, R, h, r, .16, .085, bos=[(math.pi * 1.5 - .25, math.pi * 1.5 + .25, .5)], kal=.14); D = Ag(); donel(D, (0, 0, 0), [(R - .06, 0), (R - .06, h)], hexc('#5a4a34'), 30); D.bitir('toprak')
    P = lambda u, q: np.array([math.cos(u * 6.2832) * (.93 - .9 * max(0, q) ** .92), math.sin(u * 6.2832) * (.93 - .9 * max(0, q) ** .92), .43 + 1.0 * q]); E = Ag(); donel(E, (0, 0, 0), [(.9, .45), (.03, 1.40)], hexc('#5d4522'), 30); E.bitir('toprak')
    saz_yuzey(P, r, 9, 330, .19, .026); saz_yuzey(lambda u, q: np.array([math.cos(u * 6.2832) * (.15 - .12 * q), math.sin(u * 6.2832) * (.15 - .12 * q), 1.30 + .2 * q]), r, 2, 60, .6, .024, uc=.3)
    dal(W, [(math.cos(a) * .10, math.sin(a) * .10, 1.40) for a in np.linspace(0, 6.3, 16)], .015, hexc('#6b4a26'), 6)
    for i in range(18): a = i / 18 * 6.2832; dal(W, [(math.cos(a) * .55, math.sin(a) * .55, .78), (math.cos(a) * .95, math.sin(a) * .95, .40)], .02, AHSAP, 6, .1, r)
    y = -R; D = Ag(); kutu(D, (-.17, y + .05, 0), (.17, y + .08, .5), hexc('#120a06')); D.bitir('deri'); kapi_(W, None, (-.17, y - .07), (.17, y - .07), .5, r); K = Ag(); K.ek([(-.16, y - .07, .48), (.0, y - .075, .48), (-.03, y - .1, .25), (-.05, y - .08, .03), (-.17, y - .07, .03)], [(0, 4, 3, 2, 1)], hexc(('#9a5f38', '#7f5c3a', '#b08050')[v])); K.bitir('deri')
    esya(v, r, W, T); T.bitir('tas'); W.bitir('ahsap')

def damk(ag, W, a, b, z, renk, r, tr=.05):
    """düz toprak dam: sıkıştırılmış toprak ve korkuluk"""
    kutu(ag, (-a, -b, z - .06), (a, b, z), renk * .92); q = .045
    for p0, p1 in (((-a, -b), (a, -b)), ((a, -b), (a, b)), ((a, b), (-a, b)), ((-a, b), (-a, -b))): duvar(ag, p0, p1, tr, .07, renk, r, z0=z - .005, bol=.12)

def hatil(W, a, b, z, r, n=6):   # duvardan çıkan kiriş uçları
    for i in range(n): x = -a + 2 * a * (i + .7) / (n + .4); dal(W, [(x, -b + .1, z), (x, -b - .07, z)], .022, AHSAP, 8, .1, r); y = -b + 2 * b * (i + .7) / (n + .4); dal(W, [(a - .1, y, z), (a + .07, y, z)], .022, AHSAP, 8, .1, r)

def ev2(v):   # kerpiç ev, damdan girilir
    r = rs(30 + v); T = Ag(); K = Ag(); W = Ag(); a, b, h = .72, .70, .80; c = KERP * (1, .94, 1.08)[v]
    for p, q in (((-a, -b), (a, -b)), ((a, -b), (a, b))): orgu(T, p, q, .11, .2, r, .15, .1)
    kp = (.40, .62, 0, .48); dal(K, [(a, -b, 0), (a, -b, h)], .072, c, 12); dal(K, [(-a, -b, 0), (-a, -b, h)], .072, c, 12); duvar(K, (-a, -b), (a, -b), h, .13, c, r, delik=[(.40, .62, 0, .50)]); duvar(K, (a, -b), (a, b), h, .13, c, r, delik=[(.42, .56, .36, .52)]); kutu(K, (-a, -b, 0), (a - .1, b, .01), c * .4)
    D = Ag(); kutu(D, (-a + .1, -b + .1, 0), (a - .1, b, h - .1), hexc('#1d120a')); D.bitir('toprak'); damk(K, W, a + .02, b + .02, h + .02, hexc('#b98f60'), r); hatil(W, a, b, h - .10, r)
    x0 = -a + 2 * a * .40; x1 = -a + 2 * a * .62; dal(W, [(x0 - .06, -b - .07, .5), (x1 + .06, -b - .07, .5)], .03, AHSAP, 7, .1, r)
    kutu(D := Ag(), (-.16, .1, h), (.18, .4, h + .03), hexc('#140b06')); D.bitir('toprak'); [dal(W, [p, q], .022, AHSAP2, 6, .1, r) for p, q in (((-.2, .08, h + .04), (.22, .08, h + .04)), ((.2, .06, h + .04), (.2, .44, h + .04)), ((-.18, .06, h + .04), (-.18, .44, h + .04)), ((-.2, .42, h + .04), (.22, .42, h + .04)))]
    merdiven(W, (-.02, -.0, h - .05), (.02, .32, h + .42), r, 7, .15, (1, 0, 0)); C = Ag()
    if v == 0: kup(C, (.48, -.42, h + .02), .9, r=r); kup(C, (.52, -.2, h + .02), .7, '#b86f43', r)
    if v == 1: sepet(C, (-.42, -.38, h + .02), 1, (('#d9b25a', '#c39a40'), .016), r)
    if v == 2: cuval(C, (.46, -.4, h + .02), .8, r); cuval(C, (.3, -.48, h + .02), .7, r)
    C.bitir('comlek', yumusak=True); esya(v, r, W, T); T.bitir('tas'); W.bitir('ahsap'); K.bitir('kerpic')

def ev3(v):   # iki katlı kerpiç ev
    r = rs(40 + v); T = Ag(); K = Ag(); W = Ag(); C = Ag(); a, b, h = .78, .76, .66; c = SIVA * (1, .94, .97)[v]
    for p, q in (((-a, -b), (a, -b)), ((a, -b), (a, b))): orgu(T, p, q, .2, .19, r, .15, .1, delik=[(.5, .74, 0, 1)] if q[1] < 0 else ())
    dal(K, [(a, -b, 0), (a, -b, h)], .072, c, 12); dal(K, [(-a, -b, 0), (-a, -b, h)], .072, c, 12); duvar(K, (-a, -b), (a, -b), h, .13, c, r, delik=[(.52, .72, 0, .48), (.16, .28, .32, .47)]); duvar(K, (a, -b), (a, b), h, .13, c, r, delik=[(.28, .4, .32, .47), (.62, .74, .32, .47)]); D = Ag(); kutu(D, (-a + .1, -b + .1, 0), (a - .1, b, h - .08), hexc('#1d120a')); damk(K, W, a + .03, b + .03, h + .02, hexc('#bb9468'), r); hatil(W, a, b, h - .07, r, 7)
    u0, u1, y0, z = -.36, a - .06, -.18, h + .02; H = .58; K2 = c * 1.06; duvar(K, (u0, y0), (u1, y0), H, .12, K2, r, z0=z, delik=[(.16, .38, 0, .42), (.62, .78, .2, .38)]); duvar(K, (u1, y0), (u1, b - .02), H, .12, K2, r, z0=z, delik=[(.2, .36, .2, .38), (.62, .78, .2, .38)]); duvar(K, (u0, b - .02), (u0, y0), H, .12, K2, r, z0=z); kutu(D, (u0 + .1, y0 + .1, z), (u1 - .1, b - .1, z + H - .05), hexc('#1d120a')); D.bitir('toprak')
    G = Ag(); mx, my = (u0 + u1) / 2, (y0 + b) / 2; damk(G, W, (u1 - u0) / 2 + .03, (b - y0) / 2 + .03, 0, hexc('#bb9468'), r); G.v = [q + [mx, my, z + H + .02] for q in G.v]; G.bitir('kerpic')
    for i in range(6): x = u0 + (u1 - u0) * (i + .6) / 6; dal(W, [(x, y0 + .1, z + H - .07), (x, y0 - .13, z + H - .07)], .02, AHSAP, 7, .1, r); y = y0 + (b - y0) * (i + .6) / 6; dal(W, [(u1 - .1, y, z + H - .07), (u1 + .13, y, z + H - .07)], .02, AHSAP, 7, .1, r)
    x0 = -a + 2 * a * .52; x1 = -a + 2 * a * .72; kapi_(W, None, (x0 - .02, -b - .06), (x1 + .02, -b - .06), .48, r); merdiven(W, (-.62, -b - .28, 0), (-.56, -b + .02, h + .22), r, 9, .15, (1, 0, 0))
    saz_yuzey(lambda p, q: np.array([-.72 + .5 * p, -.72 + .5 * q, h + .40 + .1 * q]), r, 4, 60, .4, .022); [dal(W, [(x, y, h), (x, y, h + .42 + (.1 if y > -.4 else 0))], .015, AHSAP, 6, .1, r) for x in (-.70, -.24) for y in (-.7, -.24)]
    kup(C, (.35, -.55, h + .03), .8, r=r); kup(C, (.52, -.5, h + .03), .65, '#b86f43', r); C.bitir('comlek', yumusak=True); esya(v, r, W, T, .97); T.bitir('tas'); W.bitir('ahsap'); K.bitir('kerpic')

def kiremit(a, b, z, H, r, tas_=.04, renk=('#a8512f', '#94442a', '#b9623a', '#83391f'), mahya=.0, p=None, malz='kiremit'):
    kay = p
    """kırma çatı: alaturka kiremit sıraları; a,b yarı ölçüler, mahya x boyunca yarı uzunluk"""
    ag = Ag(); L = [hexc(x) for x in renk]; tep = [np.array([-mahya, 0, z + H]), np.array([mahya, 0, z + H])]; ko = [np.array(p, float) for p in ((-a, -b, z), (a, -b, z), (a, b, z), (-a, b, z))]
    for A, B, U0, U1 in ((ko[0], ko[1], tep[0], tep[1]), (ko[1], ko[2], tep[1], tep[1]), (ko[2], ko[3], tep[1], tep[0]), (ko[3], ko[0], tep[0], tep[0])):
        d = B - A; U = np.linalg.norm(d); d /= U; m = (U0 + U1) / 2 - (A + B) / 2; no = np.cross(d, m); no /= np.linalg.norm(no); ag.ek([A - no * .03, B - no * .03, U1 - no * .03, U0 - no * .03], [(0, 1, 2, 3)], L[3] * .5); Lm = np.linalg.norm(m); sy = max(4, int(Lm / .105)); n = int(U / .085)
        for j in range(sy):
            t0, t1 = j / sy, min(1, (j + 1.25) / sy)
            for i in range(n):
                u = (i + .5) / n; p0 = A + (B - A) * u; e0 = A + (U0 - A) * t0; e1 = B + (U1 - B) * t0; w = np.linalg.norm(e1 - e0); q = (p0 - A) @ d; s0 = (e0 - A) @ d; s1 = (e1 - A) @ d
                if q < s0 or q > s1: continue
                k = m / Lm; P0 = p0 + k * Lm * t0; P1 = p0 + k * Lm * t1; f0 = A + (U0 - A) * t1; g1 = B + (U1 - B) * t1; q1 = np.clip(q, (f0 - A) @ d, (g1 - A) @ d); P1 = P1 + d * (q1 - q); rr = U / n * .56; V = []
                for P, o in ((P0, .018), (P1, .0)):
                    for h in range(5): g = math.pi * h / 4; V.append(P + d * math.cos(g) * rr + no * (math.sin(g) * rr * .75 + o))
                ag.ek(V, [(h, h + 1, h + 6, h + 5) for h in range(4)] + [(0, 1, 2, 3, 4)], L[r.randint(4)] * (.8 + r.rand() * .4))
    W = Ag(); C = L[0] * 1.05
    for p, q in ((ko[0], tep[0]), (ko[1], tep[1]), (ko[2], tep[1]), (ko[3], tep[0]), (tep[0], tep[1])):
        U = np.linalg.norm(q - p);
        if U < .05: continue
        n = int(U / .11)
        for i in range(n): dal(ag, [p + (q - p) * i / n + [0, 0, .03], p + (q - p) * (i + 1.15) / n + [0, 0, .02]], [.045, .036], C * (.8 + r.rand() * .4), 8)
    if kay is not None: ag.v = [q + np.array([*kay, 0]) for q in ag.v]
    ag.bitir(malz); return ag

def ev4(v):   # taş konak
    r = rs(50 + v); T = Ag(); K = Ag(); W = Ag(); a, b, h = .80, .76, .66; L = ('#d6c9a8', '#c7b993', '#e3d8bb', '#b7a982')
    orgu(T, (-a, -b), (a, -b), h, .15, r, .2, .11, L, delik=[(.42, .64, 0, .5), (.12, .24, .28, .46), (.8, .92, .28, .46)], duz=.12, boz=.05); orgu(T, (a, -b), (a, b), h, .15, r, .2, .11, L, delik=[(.2, .33, .28, .46), (.62, .75, .28, .46)], duz=.12, boz=.05)
    D = Ag(); kutu(D, (-a + .07, -b + .07, 0), (a - .07, b, h), hexc('#241710')); a2, b2 = a + .06, b + .06; z = h; kutu(W, (-a2 - .02, -b2 - .02, z), (a2 + .02, b2, z + .06), AHSAP * 1.1)
    for i in range(9): x = -a2 + 2 * a2 * (i + .5) / 9; dal(W, [(x, -b2 + .1, z - .03), (x, -b2 - .06, z - .03)], .024, AHSAP, 6, .1, r); dal(W, [(a2 - .1, x * b2 / a2, z - .03), (a2 + .06, x * b2 / a2, z - .03)], .024, AHSAP, 6, .1, r)
    z += .06; H = .52; de = [(.14, .27, .14, .4), (.44, .57, .14, .4), (.74, .87, .14, .4)]; c = hexc(('#e6d5b2', '#dfc79c', '#e9dcc0')[v]); duvar(K, (-a2, -b2), (a2, -b2), H, .1, c, r, z0=z, delik=de); duvar(K, (a2, -b2), (a2, b2), H, .1, c, r, z0=z, delik=de); kutu(D, (-a2 + .06, -b2 + .06, z), (a2 - .06, b2, z + H), hexc('#2a1a10')); D.bitir('toprak')
    for t0, t1, s, e in de:   # pencere çerçevesi ve dikmeler
        for f in (lambda t, q: (-a2 + 2 * a2 * t, -b2 - .055, z + q), lambda t, q: (a2 + .055, -b2 + 2 * b2 * t, z + q)):
            for p, q in (((t0, s), (t1, s)), ((t0, e), (t1, e)), ((t0, s), (t0, e)), ((t1, s), (t1, e)), (((t0 + t1) / 2, s), ((t0 + t1) / 2, e))): dal(W, [f(*p), f(*q)], .014, AHSAP, 4)
    for t in (0, .355, .655, 1):
        for f in (lambda q: (-a2 + 2 * a2 * t, -b2 - .055, z + q), lambda q: (a2 + .055, -b2 + 2 * b2 * t, z + q)): dal(W, [f(0), f(H)], .024, AHSAP, 6, .1, r)
    kiremit(a2 + .14, b2 + .14, z + H - .02, .52, r, mahya=.12); x0 = -a + 2 * a * .42; x1 = -a + 2 * a * .64; kapi_(W, None, (x0 - .0, -b - .08), (x1, -b - .08), .49, r); P = Ag(); kutu(P, (x0 + .02, -b - .03, 0), (x1 - .02, -b, .48), hexc('#5a3a20')); P.bitir('ahsap'); [tas(T, ((x0 + x1) / 2, -b - .16 - i * .09, .02), (.2, .06, .03 - i * .008), hexc('#d6c9a8'), r, .2) for i in range(2)]
    esya(v, r, W, T, 1.0); T.bitir('tas'); W.bitir('ahsap'); K.bitir('kerpic')
