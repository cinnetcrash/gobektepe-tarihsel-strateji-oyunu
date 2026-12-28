"""Tarih çağlarının yapıları. k: mimari basamak
5 Klasik (Roma), 6 Ortaçağ, 7 Barut (Osmanlı), 8 Sanayi, 9 Motor (1900-50), 10 2000'ler
SERIT_: klan kuşağının izlediği çizgi, oyundaki piksel ölçüsüyle."""
from kit import *
from evler import kiremit
from yapilar import zemin, kaya, KR, mizrak
import hayvan as HV
H_ = hexc
SERIT_ = {}
def pks(x, y, z): return [round((x + y) * 32, 1), round((x - y) * 16 - z * 39.19, 1)]
def kusak(ad, a, b, z, w=5, a0=None, b1=None):
    """ön ve sağ duvarı saran kuşak: (-a,-b) (a,-b) (a,b)"""
    SERIT_.setdefault(ad, []).append([w, *pks(-a if a0 is None else a0, -b, z), *pks(a, -b, z), *pks(a, b if b1 is None else b1, z)])

class Y_:
    """malzemesine göre parça toplayan yapı"""
    def __init__(s, seed): s.r = rs(seed); s.A = {}
    def __getattr__(s, m):
        if m.startswith('_'): raise AttributeError(m)
        return s.A.setdefault(m, Ag())
    def bitir(s):
        for m, a in s.A.items():
            if a.n: a.bitir({'mermer': 'tas'}.get(m, m), yumusak=m in ('kursun', 'comlek'))
def box(ag, x0, y0, z0, x1, y1, z1, c): kutu(ag, (x0, y0, z0), (x1, y1, z1), H_(c) if isinstance(c, str) else c)
def yuzler(a, b, cx=0, cy=0): return (2 * a, lambda u, o, z: (cx - a + 2 * a * u, cy - b - o, z)), (2 * b, lambda u, o, z: (cx + a + o, cy - b + 2 * b * u, z))
def pen(Y, F, u, z, w, h, cer='#efe9dc', cam='#2c3a46', bol=1, yat=1, kemer=0, denizlik=1, m='boya', d=.02):
    U, f = F; e = w / 2 / U; k = .022 / U; kutu(getattr(Y, m), f(u - e - k, -.01, z - .02), f(u + e + k, d, z + h + .02), H_(cer)); kutu(Y.cam, f(u - e, 0, z), f(u + e, d + .006, z + h), H_(cam))
    for i in range(1, bol + 1): q = u - e + 2 * e * i / (bol + 1); kutu(getattr(Y, m), f(q - .006 / U, 0, z), f(q + .006 / U, d + .012, z + h), H_(cer))
    for i in range(1, yat + 1): q = z + h * i / (yat + 1); kutu(getattr(Y, m), f(u - e, 0, q - .006), f(u + e, d + .012, q + .006), H_(cer))
    if denizlik: kutu(getattr(Y, m), f(u - e - 2 * k, 0, z - .045), f(u + e + 2 * k, d + .03, z - .018), H_(cer))
    if kemer: n = 9; V = [f(u + (e + k) * math.cos(t), d, z + h + .02 + math.sin(t) * w * .42) for t in np.linspace(0, math.pi, n)]; getattr(Y, m).ek(V + [f(u, d, z + h)], [(i, i + 1, n) for i in range(n - 1)], H_(cer)); V = [f(u + e * .8 * math.cos(t), d + .008, z + h + .012 + math.sin(t) * w * .30) for t in np.linspace(0, math.pi, n)]; Y.cam.ek(V + [f(u, d + .008, z + h)], [(i, i + 1, n) for i in range(n - 1)], H_(cam))
def kapic(Y, F, u, w, h, c='#5a3820', cer='#e6dcc6', kemer=0, z=0, cift=1, m='siva'):
    U, f = F; e = w / 2 / U; k = .035 / U; kutu(getattr(Y, m), f(u - e - k, -.01, z), f(u + e + k, .03, z + h + .035), H_(cer)); kutu(Y.ahsap, f(u - e, 0, z), f(u + e, .038, z + h), H_(c))
    for i in range(1, 5): q = u - e + 2 * e * i / 5; kutu(Y.ahsap, f(q - .004 / U, 0, z), f(q + .004 / U, .044, z + h), H_(c) * .55)
    if kemer: n = 11; V = [f(u + (e + k) * math.cos(t), .03, z + h + .03 + math.sin(t) * w * kemer) for t in np.linspace(0, math.pi, n)]; getattr(Y, m).ek(V + [f(u, .03, z + h)], [(i, i + 1, n) for i in range(n - 1)], H_(cer)); V = [f(u + e * math.cos(t), .038, z + h + .0 + math.sin(t) * w * kemer * .8) for t in np.linspace(0, math.pi, n)]; Y.ahsap.ek(V + [f(u, .038, z + h - .01)], [(i, i + 1, n) for i in range(n - 1)], H_(c) * .8)
def sutun(ag, x, y, z0, h, R=.045, c='#efe8d8', bas=1):
    c = H_(c); donel(ag, (x, y, z0), [(R * 1.5, 0), (R * 1.5, .03), (R * 1.08, .05), (R, h * .4), (R * .88, h - .07), (R * 1.25, h - .045), (R * 1.35, h - .03)], c, 14)
    kutu(ag, (x - R * 1.6, y - R * 1.6, z0 + h - .035), (x + R * 1.6, y + R * 1.6, z0 + h), c); kutu(ag, (x - R * 1.7, y - R * 1.7, z0 - .0), (x + R * 1.7, y + R * 1.7, z0 + .022), c)
def kubbe(Y, x, y, z, R, c='#7f8c96', m='kursun', yuk=.85, dil=16, alem='#d8b04a'):
    pr = [(R * 1.06, 0), (R * 1.06, .03)] + [(R * math.cos(t), .03 + R * yuk * math.sin(t)) for t in np.linspace(0, math.pi / 2 * .98, 12)]; donel(getattr(Y, m), (x, y, z), pr, H_(c), 28)
    for i in range(dil): a = i / dil * 6.2832; dal(getattr(Y, m), [(x + math.cos(a) * R * 1.005 * math.cos(t), y + math.sin(a) * R * 1.005 * math.cos(t), z + .03 + R * yuk * 1.005 * math.sin(t)) for t in np.linspace(0, 1.5, 8)], .007, H_(c) * 1.25, 4)
    if alem: donel(Y.celik, (x, y, z + .02 + R * yuk), [(.018, 0), (.03, .03), (.012, .055), (.02, .08), (.004, .13)], H_(alem), 10)
def baca(Y, x, y, z0, z1, w=.07, c='#8f4430', m='tugla', ag='#3a2a24'): box(getattr(Y, m), x - w, y - w, z0, x + w, y + w, z1, c); box(getattr(Y, m), x - w * 1.25, y - w * 1.25, z1 - .06, x + w * 1.25, y + w * 1.25, z1, H_(c) * 1.1); box(Y.toprak, x - w * .7, y - w * .7, z1, x + w * .7, y + w * .7, z1 + .006, '#120c0a')
def fbaca(Y, x, y, h, R=.09, c='#9a4a34', m='tugla'): donel(getattr(Y, m), (x, y, 0), [(R * 1.5, 0), (R * 1.5, .16), (R * 1.15, .2), (R * .8, h - .1), (R * 1.05, h - .08), (R * 1.05, h), (R * .7, h), (R * .7, h - .06), (0, h - .06)], H_(c), 18); donel(Y.siva, (x, y, h - .2), [(R * .86, 0), (R * .86, .05)], H_('#e6dcc6'), 18)
def cizgi(ag, P, R, c, n=6): dal(ag, P, R, H_(c) if isinstance(c, str) else c, n)
def sandik(Y, x, y, z, s, c='#9a7648'):
    box(Y.ahsap, x - s, y - s * .8, z, x + s, y + s * .8, z + s * 1.3, c)
    for q in (.0, .5, 1.): box(Y.ahsap, x - s * 1.03, y - s * .85, z + q * s * 1.15, x + s * 1.03, y + s * .85, z + q * s * 1.15 + .02, H_(c) * .65)
def fici(Y, p, s=1., yon=None, c='#8a5a32'):
    R = None if yon is None else don(0, math.pi / 2, yon); donel(Y.ahsap, p, [(0, 0), (.085, 0), (.105, .07), (.11, .13), (.105, .19), (.085, .26), (0, .25)], H_(c) * (.85 + .3 * Y.r.rand()), 16, s, R)
    for z in (.03, .09, .17, .23): q = .092 + .02 * math.sin(z / .26 * 3.14); donel(Y.celik, p, [(q, z - .008), (q + .004, z), (q, z + .008)], H_('#4a4642'), 16, s, R)
def kum(Y, a, b, n=5, kat=2):   # kum torbası sırası
    a, b = np.array([*a, 0.]), np.array([*b, 0.]); d = (b - a) / n; ang = math.atan2(d[1], d[0])
    for k in range(kat):
        for i in range(n - (k % 2)): tas(Y.kumas, a + d * (i + .5 + (k % 2) * .5) + [0, 0, .04 + k * .066], (np.linalg.norm(d) * .54, .05, .04), H_('#b09a6c'), Y.r, .8, .08, donz(ang))
def agac(Y, x, y, h=.5, c='#5b7a3a'):
    dal(Y.ahsap, [(x, y, 0), (x + .01, y, h * .5)], [.025, .018], AHSAP, 6)
    for i in range(9): a = i * 2.4; tas(Y.yaprak, (x + math.cos(a) * h * .16 * (i > 0), y + math.sin(a) * h * .16 * (i > 0), h * (.55 + .05 * (i % 4))), (h * .2, h * .2, h * .18), H_(c) * (.8 + .4 * Y.r.rand()), Y.r, .9, .25)
def sivri(Y, a, b, z, H, renk=('#5d5148', '#4f443c', '#6b5e52', '#443a33'), mah=.0, p=None): kiremit(a, b, z, H, Y.r, renk=renk, mahya=mah, p=p)
ALAT = ('#b5573a', '#a34a30', '#c2683f', '#8f3f28'); OSM = ('#a8543a', '#9a4a32', '#b56242', '#84402c'); ARD = ('#59626b', '#4c545d', '#677079', '#3f474f'); TAHTA = ('#6e5138', '#5d4430', '#7d5d41', '#4d3828')
def duzdam(Y, a, b, z, c, m='beton', ko=.08, zc='#8d8a82', cx=0, cy=0, kal=.04):
    box(getattr(Y, m), cx - a + kal, cy - b + kal, z - .01, cx + a - kal, cy + b - kal, z + .02, zc)
    for x0, y0, x1, y1 in ((-a, -b, a, -b + kal), (a - kal, -b + kal, a, b), (-a, b - kal, a - kal, b), (-a, -b + kal, -a + kal, b - kal)): box(getattr(Y, m), cx + x0, cy + y0, z, cx + x1, cy + y1, z + ko, c)
def gunes(Y, x, y, z, w=.17, d=.11):
    R = don(math.radians(28), 0, 0); m = (x, y, z)
    kutu(Y.boya, (x - w, y - d, z), (x + w, y + d, z + .012), H_('#d8dde2'), R, m); kutu(Y.cam, (x - w * .95, y - d * .93, z + .008), (x + w * .95, y + d * .93, z + .018), H_('#16294a'), R, m)
    for i in range(1, 4): kutu(Y.boya, (x - w + w * i / 2 - .003, y - d * .93, z + .01), (x - w + w * i / 2 + .003, y + d * .93, z + .021), H_('#9fb0c4'), R, m)
def klima(Y, x, y, z, s=.07): box(Y.boya, x - s, y - s * .8, z, x + s, y + s * .8, z + s * 1.2, '#d3d6d6'); donel(Y.boya, (x, y, z + s * 1.2), [(s * .6, 0), (s * .6, .01), (0, .01)], H_('#5a6066'), 14)
def canak(Y, x, y, z, R=.09, yon=-.6): Rm = don(0, math.radians(50), yon); donel(Y.boya, (x, y, z + R), [(0, 0), (R * .6, .02 * R / .09), (R, .055 * R / .09), (R * .97, .06 * R / .09), (R * .55, .03 * R / .09), (0, .01)], H_('#e6e8e8'), 18, 1, Rm); cizgi(Y.celik, [(x, y, z), (x, y, z + R)], .012, '#6a7076')
def beden(k, Y, a, b, h, cx=0, cy=0, z=0, kd=None, ks=None, w=0, kat=1, n=2, m_=2, c=None, pc=None):
    """dönemin duvarı: k basamağı, kd/ks ön ve sağ yüzde kapı yeri (u) ; n,m_ pencere sayısı"""
    F, S = yuzler(a, b, cx, cy); r = Y.r; hk = h / kat; bos = lambda u, q: q is not None and abs(u - q) < .17
    if k == 5:
        c = c or '#e9e0cb'; box(Y.siva, cx - a, cy - b, z, cx + a, cy + b, z + h, c); box(Y.siva, cx - a - .012, cy - b - .012, z, cx + a + .012, cy + b, z + .16, '#a5452f'); box(Y.mermer, cx - a - .02, cy - b - .02, z + h - .05, cx + a + .02, cy + b, z + h, '#efe8d8')
    elif k == 6:
        L = ('#d3bf94', '#c4ae80', '#dfcda6', '#b59f73'); orgu(Y.tas, (cx - a, cy - b), (cx + a, cy - b), h, .1, r, .19, .10, L, duz=.08, boz=.03, z0=z); orgu(Y.tas, (cx + a, cy - b), (cx + a, cy + b), h, .1, r, .19, .10, L, duz=.08, boz=.03, z0=z); box(Y.tas, cx - a + .02, cy - b + .02, z, cx + a - .02, cy + b, z + h - .01, '#8a7752')
    elif k == 7:
        L = ('#cfc2a4', '#bdb092', '#dbd0b4'); orgu(Y.tas, (cx - a, cy - b), (cx + a, cy - b), h, .1, r, .17, .09, L, duz=.12, boz=.04, z0=z); orgu(Y.tas, (cx + a, cy - b), (cx + a, cy + b), h, .1, r, .17, .09, L, duz=.12, boz=.04, z0=z); box(Y.tas, cx - a + .02, cy - b + .02, z, cx + a - .02, cy + b, z + h - .01, '#8a8068')
        for q in np.arange(z + .16, z + h - .05, .2): box(Y.tugla, cx - a - .058, cy - b - .058, q, cx + a + .058, cy + b, q + .035, '#b0573c')
    elif k == 8:
        box(Y.tugla, cx - a, cy - b, z, cx + a, cy + b, z + h, c or '#a04a34'); box(Y.siva, cx - a - .02, cy - b - .02, z, cx + a + .02, cy + b, z + .07, '#b9ae98'); box(Y.siva, cx - a - .035, cy - b - .035, z + h - .045, cx + a + .035, cy + b, z + h, '#d5cab2')
        for x, y in ((cx - a, cy - b), (cx + a, cy - b), (cx + a, cy + b)): box(Y.tugla, x - .028, y - .028, z, x + .028, y + .028, z + h - .045, H_('#8f3f2c'))
        for i in range(1, kat): box(Y.siva, cx - a - .015, cy - b - .015, z + hk * i - .015, cx + a + .015, cy + b, z + hk * i + .015, '#d5cab2')
    elif k == 9:
        box(Y.siva, cx - a, cy - b, z, cx + a, cy + b, z + h, c or '#d9cfb6'); box(Y.beton, cx - a - .015, cy - b - .015, z, cx + a + .015, cy + b, z + .09, '#8d897e')
        for i in range(1, kat + 1): box(Y.beton, cx - a - .03, cy - b - .03, z + hk * i - .035, cx + a + .03, cy + b, z + hk * i, '#ece5d2')
    else:
        box(Y.boya, cx - a, cy - b, z, cx + a, cy + b, z + h, c or '#e9ebea')
    pn = dict(d=.02); hh = hk * .42; zz = hk * .36
    for i in range(kat):
        for FF, q, nn in ((F, kd, n), (S, ks, m_)):
            for j in range(nn):
                u = (j + .5) / nn
                if i == 0 and bos(u, q): continue
                wz = z + hk * i + zz; W = w or min(.17, FF[0] / nn * .45)
                if k == 5: pen(Y, FF, u, wz + .03, W * .7, hh * .8, '#c9b48e', '#33271d', 1, 1, m='siva')
                elif k == 6: pen(Y, FF, u, wz, W * .65, hh * .8, '#e6d8b4', '#2b2620', 1, 0, .6 and 1, d=.065, m='siva')
                elif k == 7: pen(Y, FF, u, wz, W * .8, hh, '#e8dfc8', '#2c2a28', 2, 2, 1, d=.066, m='siva')
                elif k == 8: pen(Y, FF, u, wz, W * .85, hh * 1.05, '#ded4be', '#27323c', 1, 2, 1, m='siva')
                elif k == 9: pen(Y, FF, u, wz, W * 1.25, hh, '#5a5f60', '#31414c', 3, 1, 0)
                else: pen(Y, FF, u, z + hk * i + hk * .1, FF[0] / nn * .86, hk * .78, '#f4f5f4', '#2f5068', 2, 0, 0, 0)
    for FF, q in ((F, kd), (S, ks)):
        if q is None: continue
        kh = min(.46, hk * .72); d = {5: ('#6a3a24', '#e9e0cb', .0), 6: ('#5a3a22', '#e6d8b4', .75), 7: ('#4e3220', '#e8dfc8', .55), 8: ('#2f4a40', '#d5cab2', .5), 9: ('#5a4632', '#ece5d2', 0), 10: ('#39424a', '#f4f5f4', 0)}[k]
        U, f = FF; ff = (U, (lambda f: lambda u, o, z_: f(u, o + (.05 if k in (6, 7) else 0), z_))(f)); kapic(Y, ff, q, .24, kh, d[0], d[1], d[2], z)
    return F, S
def ust(k, Y, a, b, z, H=None, mah=0, p=(0, 0), sac=.1):
    if k == 5: kiremit(a + sac, b + sac, z, H or .34, Y.r, renk=ALAT, mahya=mah, p=p)
    elif k == 6: kiremit(a + sac, b + sac, z, H or .75, Y.r, renk=TAHTA, mahya=mah, p=p)
    elif k == 7: kiremit(a + sac * 1.5, b + sac * 1.5, z, H or .34, Y.r, renk=OSM, mahya=mah, p=p)
    elif k == 8: kiremit(a + sac * .8, b + sac * .8, z, H or .42, Y.r, renk=ARD, mahya=mah, p=p)
    elif k == 9: duzdam(Y, a + .03, b + .03, z, '#e4dcc8', cx=p[0], cy=p[1])
    else: duzdam(Y, a + .02, b + .02, z, '#dfe3e3', 'boya', .06, '#a9aeb0', p[0], p[1], .03)

# ---------- evler ----------
def ev(k, v):
    Y = Y_(k * 10 + v); r = Y.r; globals()[f'_ev{k}'](Y, r, v); Y.bitir()
def _ev5(Y, r, v):
    a, b = .84, .80; zemin(.98, r, '#b8a888', 60, .03); box(Y.mermer, -a - .06, -b - .06, 0, a + .06, b, .05, '#d9cfb8'); z = .05
    beden(5, Y, a - .02, .52, .60, 0, .26, z, kd=.5, n=3, m_=2, c=('#ece2cc', '#ead2ae', '#e6d9c4')[v])
    for x in np.linspace(-a + .08, a - .08, 5): sutun(Y.mermer, x, -b + .07, z, .56, .042, '#efe8d8')
    box(Y.mermer, -a + .01, -b, z + .56, a - .01, -b + .15, z + .63, '#efe8d8'); kiremit(a + .08, b + .08, z + .62, .34, r, renk=ALAT, mahya=.12); kusak(f'ev5', a, b, z + .60, 4)
    if v == 1: beden(5, Y, .40, .36, .40, .12, .22, z + .82, n=2, m_=2); kiremit(.50, .46, z + 1.22, .22, r, renk=ALAT, p=(.12, .22))
    if v == 0: agac(Y, .60, -.98, .44, '#5f7f3f'); kup(Y.comlek, (-.72, -.98, 0), 1.1, r=r)
    if v == 2:
        for x in (-.8, -.56): kup(Y.comlek, (x, -.99, 0), 1.0, '#b86f43', r)
        donel(Y.mermer, (.62, -1.0, 0), [(.06, 0), (.04, .05), (.04, .12), (.13, .18), (.14, .21), (.11, .2), (0, .19)], H_('#efe8d8'), 18)
def _ev6(Y, r, v):
    a, b, h = .74, .70, .56; zemin(.96, r, '#9a8c68', 80, .04); beden(6, Y, a, b, h, kd=.5, n=3, m_=2); z = h; a2, b2 = a + .08, b + .08; H = .52; c = ('#e8dcc0', '#dcc7a0', '#e4cfb4')[v]; box(Y.ahsap, -a2 - .02, -b2 - .02, z - .03, a2 + .02, b2, z + .04, '#4a3422'); box(Y.siva, -a2, -b2, z + .04, a2, b2, z + H, c)
    for U, f in yuzler(a2, b2):   # ahşap çatkı
        g = lambda u0, z0, u1, z1, w=.022: cizgi(Y.ahsap, [f(u0, .008, z0), f(u1, .008, z1)], w, '#4a3422', 4)
        for u in np.linspace(0, 1, 5): g(u, z + .04, u, z + H)
        g(0, z + H - .02, 1, z + H - .02); g(0, z + .22, 1, z + .22); [g(p, z + .04, q, z + H) for p, q in ((0, .25), (1, .75))]
        for u in (.375, .625): pen(Y, (U, f), u, z + .25, .13, .19, '#4a3422', '#2c2a26', 1, 1, m='ahsap')
    kiremit(a2 + .12, b2 + .12, z + H, .92, r, renk=TAHTA, mahya=.34); kusak('ev6', a2, b2, z + .01, 4); baca(Y, .30, .30, z + .8, z + H + .98, .065, '#a5977a', 'tas')
    if v == 0:
        for i in range(9): kutuk(Y.ahsap, (.90 + (i % 3) * .065, -.5, .04 + (i // 3) * .06), (.90 + (i % 3) * .065, -.1, .04 + (i // 3) * .06), .032, H_('#5b4028'), r, KESIK, 7)
    if v == 1: fici(Y, (-.60, -.92, 0), 1.1); fici(Y, (-.36, -.96, 0), .95)
    if v == 2: sepet(Y.comlek, (.55, -.92, 0), 1.1, (('#8fa04a', '#a9b45a'), .03), r); cuval(Y.comlek, (-.55, -.9, 0), 1., r)
def _ev7(Y, r, v):
    a, b, h = .76, .72, .50; zemin(.96, r, '#a89a78', 70, .04); beden(7, Y, a, b, h, kd=.32, n=3, m_=2); c = ('#a24a36', '#d8a850', '#dcdcd0')[v]; z = h; a2, b2 = a + .07, b + .07; H = .56
    box(Y.ahsap, -a2 - .015, -b2 - .015, z - .02, a2 + .015, b2, z + .03, '#4a3020'); box(Y.siva, -a2, -b2, z + .03, a2, b2, z + H, c)
    x0, x1 = -.02, a2 - .12; box(Y.siva, x0, -b2 - .15, z + .06, x1, -b2, z + H, c); box(Y.ahsap, x0 - .015, -b2 - .165, z + .03, x1 + .015, -b2, z + .065, '#4a3020')   # cumba
    for x in (x0 + .06, (x0 + x1) / 2, x1 - .06): cizgi(Y.ahsap, [(x, -b2 + .06, z - .16), (x, -b2 - .13, z + .04)], .02, '#4a3020')
    F, S = yuzler(a2, b2); FC = (x1 - x0, lambda u, o, q: (x0 + (x1 - x0) * u, -b2 - .15 - o, q)); w = .115
    for u in (.10, .24, .38): pen(Y, F, u, z + .16, w, .30, '#efe9dc', '#2a2c2e', 1, 3)
    for u in (.18, .5, .82): pen(Y, FC, u, z + .16, w, .30, '#efe9dc', '#2a2c2e', 1, 3)
    for u in (.14, .32, .5, .68, .86): pen(Y, S, u, z + .16, w, .30, '#efe9dc', '#2a2c2e', 1, 3)
    for x, y in ((-a2, -b2), (a2, -b2), (a2, b2), (x0, -b2 - .15), (x1, -b2 - .15)): box(Y.ahsap, x - .02, y - .02, z + .03, x + .02, y + .02, z + H, '#efe9dc' if v < 2 else '#6a4a30')
    kiremit(a2 + .20, b2 + .22, z + H, .36, r, renk=OSM, mahya=.10); kusak('ev7', a2, b2, z + .08, 4); baca(Y, -.2, .3, z + H + .1, z + H + .46, .06, '#cfc2a4', 'tas')
    if v == 0: agac(Y, -.78, -.96, .5)
    if v == 1: kup(Y.comlek, (.78, -.95, 0), 1, r=r); sepet(Y.comlek, (-.3, -.98, 0), .9, (('#b92a22', '#c94a30'), .028), r)
    if v == 2: box(Y.ahsap, -.8, -.98, .1, -.3, -.86, .14, '#7a5a3a'); [box(Y.ahsap, x, -.96, 0, x + .03, -.88, .1, '#5a3a20') for x in (-.78, -.35)]
def _ev8(Y, r, v):
    a, b, h = .72, .72, 1.16; box(Y.beton, -.95, -.95, 0, .95, .95, .02, '#a39c8c'); beden(8, Y, a, b, h, kd=.5, n=3, m_=3, kat=2, c=('#a04a34', '#8f4636', '#b0593c')[v]); kiremit(a + .07, b + .07, h, .42, r, renk=ARD, mahya=.22); kusak('ev8', a + .02, b, h * .5, 4)
    for x, y in ((-.36, .1), (.4, .36)): baca(Y, x, y, h + .1, h + .56, .07); [donel(Y.comlek, (x + q, y, h + .56), [(.022, 0), (.018, .07), (.012, .07)], H_('#b5633f'), 8) for q in (-.03, .03)]
    for i in range(3): box(Y.siva, -.17 + i * .01, -b - .20 + i * .06, 0, .17 - i * .01, -b, .035 + i * .035, '#cfc6b2')
    if v != 1:   # çatı penceresi
        box(Y.siva, -.12, -.52, h + .12, .12, -.2, h + .33, '#d5cab2'); pen(Y, (.24, lambda u, o, z: (-.12 + .24 * u, -.52 - o, z)), .5, h + .16, .12, .12, '#efe9dc', '#27323c', 1, 1); kiremit(.17, .22, h + .33, .14, r, renk=ARD, p=(0, -.34))
    for x in np.arange(-.92, .95, .1):   # demir parmaklık
        if abs(x) > .2: cizgi(Y.celik, [(x, -.93, 0), (x, -.93, .2)], .008, '#22262a', 4)
    [cizgi(Y.celik, [(p, -.93, .16), (q, -.93, .16)], .008, '#22262a', 4) for p, q in ((-.93, -.22), (.22, .93))]
    if v == 1: cizgi(Y.celik, [(.85, -.88, 0), (.85, -.88, .62)], .014, '#22262a'); tas(Y.lamba, (.85, -.88, .67), (.035, .035, .05), H_('#ffd890'), r, .4, 0)
def _ev9(Y, r, v):
    a, b, h = .74, .74, 1.56; c = ('#dccfae', '#b9c0ae', '#d3ab8c')[v]; box(Y.beton, -.95, -.95, 0, .95, .95, .02, '#97938a'); F, S = beden(9, Y, a, b, h, kd=.78, n=3, m_=3, kat=3, c=c); duzdam(Y, a + .04, b + .04, h, '#ece5d2', ko=.10); kusak('ev9', a + .02, b, h / 3 - .02, 4); hk = h / 3
    for i in (1, 2):   # yuvarlak köşeli balkon
        z = hk * i; P = [(-a + .06, -b), (-a + .06, -b - .14), (-a + .12, -b - .20), (-.10, -b - .20), (-.04, -b - .14), (-.04, -b)]; V = [(x, y, z - .03) for x, y in P] + [(x, y, z + .01) for x, y in P]; n = 6; Y.beton.ek(V, [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(j, (j + 1) % n, (j + 1) % n + n, j + n) for j in range(n)], H_('#ece5d2'))
        for q in (.07, .13, .19): cizgi(Y.celik, [(x, y, z + q) for x, y in P], .009, '#3c4246', 5)
        for x, y in P[1:5]: cizgi(Y.celik, [(x, y, z), (x, y, z + .19)], .009, '#3c4246', 5)
    donel(Y.beton, (.36, .30, h), [(0, .3), (.02, .1), (.02, .1), (.16, .1), (.16, .34), (.0, .36)], H_('#9a978c'), 18); [cizgi(Y.celik, [(.36 + x, .3 + y, h), (.36 + x, .3 + y, h + .12)], .012, '#4a5054') for x in (-.1, .1) for y in (-.1, .1)]
    if v == 0:
        cizgi(Y.celik, [(-.5, -.3, h), (-.5, -.3, h + .34)], .01, '#4a5054'); cizgi(Y.celik, [(-.0, .1, h), (-.0, .1, h + .34)], .01, '#4a5054'); cizgi(Y.kumas, [(-.5, -.3, h + .32), (0, .1, h + .32)], .004, '#e8e4da', 4)
        for i, q in enumerate(('#e8e4da', '#7d98ac', '#e8e4da', '#c98a5a')): t = .15 + i * .2; p = np.array([-.5 + .5 * t, -.3 + .4 * t, h + .32]); d = np.array([.06, .048, 0]); Y.kumas.ek([p - d, p + d, p + d - [0, 0, .17], p - d - [0, 0, .17]], [(0, 1, 2, 3)], H_(q))
    if v == 1: box(Y.siva, -.4, -.1, h, .0, .4, h + .3, c); duzdam(Y, .22, .27, h + .3, '#ece5d2', ko=.03, cx=-.2, cy=.15)
    if v == 2: agac(Y, .82, -.86, .52); cizgi(Y.celik, [(-.3, .2, h), (-.3, .2, h + .5)], .01, '#4a5054'); [cizgi(Y.celik, [(-.3 - q, .2, h + z), (-.3 + q, .2, h + z)], .006, '#4a5054', 4) for q, z in ((.12, .48), (.09, .42), (.06, .36))]
def _ev10(Y, r, v):
    a, b, h, kat = .72, .72, 1.92, 4; hk = h / kat; vur = ('#b9855a', '#4d6a78', '#c4684a')[v]; box(Y.beton, -.96, -.96, 0, .96, .96, .025, '#b9bab6'); box(Y.cam, -a + .04, -b + .04, .02, a - .04, b, h, '#33566e'); kusak('ev10', a + .03, b, hk - .015, 4)
    for i in range(kat + 1): box(Y.boya, -a - .03, -b - .03, hk * i + (.0 if i else .02), a + .03, b, hk * i + .05, '#eef0ef')
    F, S = yuzler(a, b)
    for i in range(kat):   # duvar parçaları, balkonlar
        z = hk * i + .05; e = i % 2 if v != 1 else 0
        for U, f in (F, S):
            for u0, u1, cc in ((0, .10, '#eef0ef'), (.90, 1, '#eef0ef'), ((.38, .56, vur) if not e else (.46, .64, vur))): kutu(Y.boya, f(u0, -.03, z), f(u1, .012, z + hk - .05), H_(cc))
            for u in (.24, .74): kutu(Y.celik, f(u - .004, -.02, z), f(u + .004, .006, z + hk - .05), H_('#c4cace'))
        if i:
            U, f = F if i % 2 else S; kutu(Y.boya, f(.58, 0, z - .05), f(.92, .20, z - .01), H_('#eef0ef')); kutu(Y.cam, f(.58, .19, z), f(.92, .2, z + .16), H_('#8fb4c4')); kutu(Y.celik, f(.57, .185, z + .16), f(.93, .205, z + .175), H_('#d4d9dc'))
    kutu(Y.cam, F[1](.40, .0, .03), F[1](.60, .02, .40), H_('#1d2f3a')); kutu(Y.boya, F[1](.36, 0, .42), F[1](.64, .2, .45), H_(vur)); duzdam(Y, a + .03, b + .03, h + .04, '#eef0ef', 'boya', .07, '#9aa0a2', kal=.03)
    [gunes(Y, x, y, h + .11) for x, y in (((-.4, -.3), (-.02, -.3), (-.4, .05), (-.02, .05)) if v != 1 else ((-.4, .1), (-.0, .1)))]; klima(Y, .42, .30, h + .06); klima(Y, .42, .02, h + .06, .055)
    if v == 1: box(Y.toprak, -.6, -.62, h + .05, .5, -.3, h + .09, '#4a5a30'); [tas(Y.yaprak, (-.55 + i * .1, -.46 + r.normal(0, .05), h + .13), (.07, .07, .06), H_('#6a8a42') * (.8 + .4 * r.rand()), r, .9, .2) for i in range(11)]
    if v == 2: canak(Y, .1, .42, h + .06, .09)
    agac(Y, (-.84, .86, -.86)[v], -.87, .46, '#64863e')

# ---------- sur, kapı, kule ----------
def dis5(Y, x0, y0, x1, y1, z, s, h, c, m='tas', n=3):
    ko = set()
    for i in range(n): t = i / (n - 1); ko |= {(round(x0 + s + (x1 - x0 - 2 * s) * t, 4), y0 + s), (round(x0 + s + (x1 - x0 - 2 * s) * t, 4), y1 - s), (x0 + s, round(y0 + s + (y1 - y0 - 2 * s) * t, 4)), (x1 - s, round(y0 + s + (y1 - y0 - 2 * s) * t, 4))}
    for x, y in ko: tas(getattr(Y, m), (x, y, z + h / 2), (s, s, h / 2), H_(c), Y.r, .08, .03, None, 1)
def tasb(Y, x0, y0, x1, y1, z, h, L, tb=.24, th=.135, duz=.08):
    r = Y.r; orgu(Y.tas, (x0, y0), (x1, y0), h, .12, r, tb, th, L, duz=duz, boz=.035, z0=z); orgu(Y.tas, (x1, y0), (x1, y1), h, .12, r, tb, th, L, duz=duz, boz=.035, z0=z); box(Y.tas, x0 + .01, y0 + .01, z, x1 - .01, y1, z + h - .012, H_(L[1]) * .8)
SL = {5: ('#ddd4bc', '#cfc5aa', '#e8e0ca', '#bfb496'), 6: ('#bfae8a', '#ae9d79', '#cdbd99', '#9c8b69'), 7: ('#c9bda0', '#b8ab8c', '#d6cbb0', '#a69a7c')}
SH = {5: .86, 6: 1.02, 7: .78, 8: .86, 9: .84, 10: .92}
def tel(Y, a, b, z, n=9):   # dikenli tel halkası
    a, b = np.array(a, float), np.array(b, float); t = np.linspace(0, 1, n * 12); d = (b - a) / np.linalg.norm(b - a); e = np.cross(d, [0, 0, 1]); P = [a + (b - a) * q + e * math.cos(q * n * 6.283) * .055 + np.array([0, 0, z + .055 + math.sin(q * n * 6.283) * .055]) for q in t]; dal(Y.celik, P, .0055, H_('#5a6064'), 4)
def surg(k, Y, x0, y0, x1, y1, z, h):
    """dönemin sur kütlesi"""
    if k <= 6: tasb(Y, x0, y0, x1, y1, z, h, SL[k])
    elif k == 7: tasb(Y, x0, y0, x1, y1, z, h, SL[7], .26, .12)
    elif k == 8: box(Y.tugla, x0, y0, z, x1, y1, z + h, '#a04a34'); box(Y.siva, x0 - .015, y0 - .015, z, x1 + .015, y1, z + .1, '#b9ae98')
    elif k == 9: box(Y.beton, x0, y0, z, x1, y1, z + h, '#a8a396'); [box(Y.beton, x0 - .008, y0 - .008, z + q, x1 + .008, y1, z + q + .012, '#8d897d') for q in np.arange(.22, h - .05, .22)]
    else: box(Y.beton, x0, y0, z, x1, y1, z + h * .55, '#c3c6c4'); box(Y.cam, x0 + .03, y0 + .03, z + h * .55, x1 - .03, y1 - .03, z + h - .04, '#3c6076'); box(Y.boya, x0, y0, z + h - .05, x1, y1, z + h, '#eef0ef')
def duvar_(k):
    Y = Y_(60 + k); q = .485; h = SH[k]; r = Y.r
    if k == 7:   # eğimli tabya
        for s, e in ((0, .10), (.2, .06), (.4, .02)): tasb(Y, -q + .1 - e, -q + .1 - e, q - .1 + e, q, s, .2, SL[7])
        tasb(Y, -q + .06, -q + .06, q - .06, q, .6, .08, SL[5]); box(Y.toprak, -q + .1, -q + .1, .66, q - .1, q, .71, '#74803e'); [tas(Y.yaprak, (r.uniform(-.36, .36), r.uniform(-.36, .4), .72), (.05, .05, .02), H_('#7f8d46') * (.8 + .4 * r.rand()), r, .8, .3) for i in range(24)]
    else: surg(k, Y, -q, -q, q, q, 0, h)
    if k == 5: box(Y.tas, -q - .03, -q - .03, h - .02, q + .03, q, h + .03, '#e8e0ca'); dis5(Y, -q, -q, q, q, h + .03, .09, .15, '#ddd4bc'); [box(Y.tugla, -q - .066, -q - .066, z, q + .066, q, z + .03, '#b5573a') for z in (.28, .58)]
    if k == 6:
        for t in np.linspace(-q + .06, q - .06, 5): box(Y.tas, t - .035, -q - .11, h - .12, t + .035, -q, h, '#ae9d79'); box(Y.tas, q, t - .035, h - .12, q + .11, t + .035, h, '#ae9d79')
        box(Y.tas, -q, -q - .12, h, q + .12, q, h + .07, '#bfae8a'); dis5(Y, -q, -q - .12, q + .12, q, h + .07, .07, .19, '#cdbd99', n=4)
    if k == 8: box(Y.siva, -q - .03, -q - .03, h, q + .03, q, h + .05, '#d5cab2'); [cizgi(Y.celik, [(x, y, h + .05), (x, y, h + .20)], [.011, .004], '#22262a', 5) for t in np.linspace(-q + .03, q - .03, 7) for x, y in ((t, -q + .02), (q - .02, t))]; [cizgi(Y.celik, [(p[0], p[1], h + .13), (s[0], s[1], h + .13)], .008, '#22262a', 5) for p, s in (((-q, -q + .02), (q, -q + .02)), ((q - .02, -q), (q - .02, q)))]
    if k == 9: tel(Y, (-q, -q + .1, 0), (q, -q + .1, 0), h); tel(Y, (q - .1, -q, 0), (q - .1, q, 0), h)
    if k == 10: [box(Y.celik, x - .02, y - .02, .005, x + .02, y + .02, h + .1, '#d4d9dc') for x, y in ((-q + .013, -q + .013), (q - .013, -q + .013), (q - .013, q - .013), (0, -q + .013), (q - .013, 0))]; tas(Y.boya, (q - .02, -q + .02, h + .14), (.05, .035, .03), H_('#2a3036'), r, .3, 0)
    Y.bitir(); z = {5: .50, 6: .55, 7: .52, 8: .45, 9: .5, 10: .42}[k]; kusak(f'duvar{k}', q + (.07 if k < 8 else 0), q, z, 4)
def kapi_d(k):
    Y = Y_(70 + k); r = Y.r; q = .485; h = SH[k] + .10; w = .20; zemin(.52, r, '#a08a62' if k < 8 else '#8d8a82')
    for x0, y0 in ((-q, -q), (q - w, -q), (q - w, q - w), (-q, q - w)): surg(k, Y, x0, y0, x0 + w, y0 + w, 0, h - (.02 if k > 7 else 0))
    e = .012 if k > 7 else 0; surg(min(k, 9), Y, -q - e, -q - e, q + e, q + e, h - .10, .22); T = h + .12
    if k == 10: box(Y.boya, -q - .03, -q - .03, h - .11, q + .03, q + .02, h + .13, '#eef0ef')
    if k == 5: dis5(Y, -q, -q, q, q, T, .08, .13, '#ddd4bc')
    if k == 6: dis5(Y, -q, -q, q, q, T, .07, .17, '#cdbd99', n=4)
    if k == 7: ust(7, Y, q - .02, q - .02, T, .26)
    if k == 8: box(Y.siva, -q - .03, -q - .03, T, q + .03, q, T + .05, '#d5cab2')
    if k == 9: tel(Y, (-q, -q + .1, 0), (q, -q + .1, 0), T); box(Y.lamba, -.08, -q - .03, T - .1, .08, -q, T - .04, '#ffe9b0')
    if k == 10: box(Y.lamba, -.2, -q - .02, T - .13, .2, -q - .008, T - .08, '#9fe0ff'); canak(Y, .2, .2, T, .08)
    kutu(Y.toprak, (-q + .06, -q + .16, 0), (q - .16, q - .06, h - .1), H_('#20160f'))
    L = 2 * q - 2 * w; m, c = {5: ('ahsap', '#7a4a2a'), 6: ('ahsap', '#5a3a22'), 7: ('ahsap', '#4e3220'), 8: ('celik', '#2f4a40'), 9: ('celik', '#565c50'), 10: ('celik', '#aab2b6')}[k]
    for f in (lambda u, o, z: (-q + w + L * u, -q + .10 - o, z), lambda u, o, z: (q - .10 + o, -q + w + L * u, z)):
        n = 6
        for i in range(n): kutu(getattr(Y, m), f(i / n + .008, 0, .02), f((i + 1) / n - .008, .03, h - .11), H_(c) * (.8 + .35 * r.rand()))
        for z in (.18, .5): kutu(Y.celik, f(0, .03, z), f(1, .042, z + .035), H_('#3a3c40'))
    Y.bitir(); kusak(f'kapi{k}', q + (.05 if k < 8 else 0), q, h + .02, 4)
def top_(Y, p, yon, s=1., c='#2f3236', teker=1, kn=None):
    """namlu -> yon (radyan, X'ten)"""
    R = donz(yon); P = lambda x, y, z: np.array(p) + R @ np.array([x, y, z]) * s; L = [(-.16, .2), (.22, .25)]; dal(Y.celik, [P(-.18, 0, .185), P(-.14, 0, .19), P(.02, 0, .205), P(.24, 0, .235), P(.27, 0, .24)], np.array([.035, .058, .05, .038, .046]) * s, H_(c), 14); dal(Y.toprak, [P(.268, 0, .24), P(.275, 0, .241)], .026 * s, H_('#0a0808'), 12)
    if teker:
        kc = H_(kn or '#6a4426')
        for y in (-.11, .11):
            t = np.linspace(0, 6.2832, 20); dal(Y.ahsap, [P(math.cos(a) * .13 - .02, y, .13 + math.sin(a) * .13) for a in t], .016 * s, kc, 6); [dal(Y.ahsap, [P(-.02, y, .13), P(-.02 + math.cos(a) * .13, y, .13 + math.sin(a) * .13)], .009 * s, kc, 4) for a in np.linspace(0, 6.2832, 9)[:-1]]
        dal(Y.ahsap, [P(-.02, -.12, .13), P(-.02, .12, .13)], .02 * s, kc, 6); [dal(Y.ahsap, [P(.06, y, .19), P(-.12, y, .14), P(-.38, y * .5, .03)], .024 * s, kc, 5) for y in (-.055, .055)]
def kule_(k):
    Y = Y_(80 + k); r = Y.r; q = .40; kaya and None; h = {5: 1.75, 6: 1.95, 7: 1.15, 8: 1.7, 9: 1.45, 10: 1.75}[k]
    if k == 5:
        tasb(Y, -q - .05, -q - .05, q + .05, q, 0, .3, SL[5]); tasb(Y, -q, -q, q, q, .3, h - .3, SL[5]); box(Y.tas, -q - .05, -q - .05, h, q + .05, q + .05, h + .05, '#e8e0ca'); F, S = yuzler(q, q)
        for FF in (F, S): [pen(Y, FF, u, z, .1, .2, '#cfc5aa', '#1d1712', 0, 0, 1, m='siva', d=.066) for u, z in ((.5, .75), (.28, 1.3), (.72, 1.3))]
        for x, y in ((-q, -q), (q, -q), (q, q), (-q, q), (0, -q), (q, 0)): sutun(Y.mermer, x * .92, y * .92, h + .05, .34, .032)
        box(Y.toprak, -.2, -.2, h + .05, .2, .2, h + .4, '#2a1c14'); kiremit(q + .10, q + .10, h + .38, .34, r, renk=ALAT); box(Y.tugla, -q - .066, -q - .066, 1.1, q + .066, q, 1.14, '#b5573a'); kusak('kule5', q + .07, q, h - .12, 5)
    elif k == 6:
        halka(Y.tas, .44, h, r, .2, .115, SL[6], kal=.13, duz=.1); donel(Y.tas, (0, 0, 0), [(.40, 0), (.40, h)], H_('#8a7752'), 24)
        for i in range(16): a = i / 16 * 6.2832; box(Y.tas, 0, 0, 0, 0, 0, 0, '#000000'); tas(Y.tas, (math.cos(a) * .53, math.sin(a) * .53, h - .05), (.07, .035, .07), H_('#ae9d79'), r, .1, .03, donz(a)); tas(Y.tas, (math.cos(a) * .56, math.sin(a) * .56, h + .20), (.045, .065, .10), H_('#cdbd99'), r, .1, .03, donz(a))
        donel(Y.tas, (0, 0, h), [(0, .02), (.62, .02), (.62, .10), (.0, .10)], H_('#bfae8a'), 32); donel(Y.tas, (0, 0, h), [(.36, .1), (.36, .42), (0, .42)], H_('#ae9d79'), 28); n = 26
        for j in range(8):
            for i in range(n): a = (i + (j % 2) * .5) / n * 6.2832; q0, q1 = j / 8, min(1, (j + 1.3) / 8); f = lambda t, d: np.array([math.cos(a + d) * .46 * (1 - t), math.sin(a + d) * .46 * (1 - t), h + .42 + .78 * t]); w = 3.1416 / n; o = np.array([math.cos(a) * .014, math.sin(a) * .014, .02]); Y.kiremit.ek([f(q0, -w) + o, f(q0, w) + o, f(q1, w), f(q1, -w)], [(0, 1, 2, 3)], H_(TAHTA[r.randint(4)]) * (.8 + .4 * r.rand()))
        for a, z in ((-1.3, .7), (-.3, 1.15), (-1.35, 1.5)): kutu(Y.toprak, (.47, -.025, z), (.53, .025, z + .24), H_('#140e0a'), donz(a), (0, 0, 0))
        SERIT_['kule6'] = [[5, 'y', 0, round(-(h - .32) * 39.19, 1), 23.5, 11.5, -.2, 3.34]]
    elif k == 7:
        for s, e in ((0, .14), (.24, .10), (.48, .06), (.72, .02)): tasb(Y, -.42 - e * .5, -.42 - e * .5, .42 + e * .5, .42, s, .25, SL[7])
        tasb(Y, -.44, -.44, .44, .44, .96, .08, SL[5]); 
        for x, y in ((-.34, -.36), (0, -.36), (.34, -.36), (.36, 0), (.36, .34), (-.34, .34), (-.36, 0)): tas(Y.tas, (x, y, 1.13), (.10, .10, .1), H_('#c9bda0'), r, .12, .04, None, 1)
        top_(Y, (-.02, -.14, 1.04), -1.57, 1.15, '#8a6a34'); top_(Y, (.12, .14, 1.04), 0, 1.15, '#8a6a34'); kusak('kule7', .47, .42, .82, 5)
    elif k == 8:
        surg(8, Y, -.36, -.36, .36, .36, 0, h - .35); F, S = yuzler(.36, .36); [pen(Y, FF, .5, z, .13, .24, '#ded4be', '#27323c', 1, 2, 1, m='siva') for FF in (F, S) for z in (.3, .8)]
        z = h - .35; box(Y.celik, -.46, -.46, z, .46, .46, z + .035, '#30383c'); [cizgi(Y.celik, [(x, y, z), (x, y, z + .2)], .012, '#30383c', 5) for x in np.linspace(-.44, .44, 5) for y in (-.44, .44)]; [cizgi(Y.celik, [(x, y, z), (x, y, z + .2)], .012, '#30383c', 5) for y in np.linspace(-.44, .44, 5) for x in (-.44, .44)]; [cizgi(Y.celik, [(-.44, -.44, z + e), (.44, -.44, z + e), (.44, .44, z + e)], .012, '#30383c', 5) for e in (.1, .2)]
        [cizgi(Y.celik, [(x * .3, y * .3, z), (x * .3, y * .3, z + .42)], .02, '#30383c') for x in (-1, 1) for y in (-1, 1)]; kiremit(.40, .40, z + .42, .30, r, renk=ARD); top_(Y, (-.0, -.06, z - .12), -1.2, 1.2, '#30383c', 0); kusak('kule8', .37, .36, z - .10, 5)
    elif k == 9:
        surg(9, Y, -.40, -.40, .40, .40, 0, h - .42); z = h - .42; box(Y.beton, -.50, -.50, z, .50, .50, z + .10, '#b5b0a2'); box(Y.toprak, -.42, -.42, z + .1, .42, .42, z + .22, '#14110e'); [box(Y.beton, x - .06, y - .06, z + .1, x + .06, y + .06, z + .24, '#b5b0a2') for x in (-.42, .42) for y in (-.42, .42)]; box(Y.beton, -.52, -.52, z + .22, .52, .52, z + .36, '#a8a396')
        for p, d in (((-.02, -.4), (0, -1)), ((.4, .02), (1, 0))): cizgi(Y.celik, [(p[0], p[1], z + .16), (p[0] + d[0] * .26, p[1] + d[1] * .26, z + .165)], .018, '#24282a', 8)
        kum(Y, (-.44, -.6), (.44, -.6), 5, 2); kum(Y, (.6, -.44), (.6, .4), 5, 2); donel(Y.celik, (.1, .1, z + .36), [(.03, 0), (.03, .10), (.0, .1)], H_('#4a5054'), 10); donel(Y.boya, (.1, .1, z + .52), [(0, -.05), (.09, -.04), (.09, .05), (0, .05)], H_('#4a5054'), 18, 1, don(math.pi / 2 * .85, 0, .8)); tas(Y.lamba, (.14, .03, z + .51), (.07, .02, .07), H_('#fff0c0'), r, .9, 0, donz(.8)); kusak('kule9', .40, .40, z - .10, 5)
    else:
        box(Y.beton, -.44, -.44, 0, .44, .44, .10, '#b9bab6'); surg(10, Y, -.32, -.32, .32, .32, .1, h - .65); z = h - .55; box(Y.boya, -.44, -.44, z, .44, .44, z + .06, '#eef0ef'); box(Y.cam, -.38, -.38, z + .06, .38, .38, z + .26, '#24465c'); box(Y.boya, -.46, -.46, z + .26, .46, .46, z + .31, '#eef0ef')
        [box(Y.celik, x - .012, y - .012, z + .06, x + .012, y + .012, z + .26, '#d4d9dc') for x in (-.38, 0, .38) for y in (-.38, .38)]; canak(Y, -.2, .16, z + .31, .16)
        for i in range(2):   # füze rampası
            for j in range(2): cizgi(Y.boya, [(.06 + i * .11, -.10 + 0, z + .42 + j * .1), (.06 + i * .11, -.46, z + .56 + j * .1)], .04, '#c8cdc8', 10); cizgi(Y.boya, [(.06 + i * .11, -.46, z + .56 + j * .1), (.06 + i * .11, -.54, z + .59 + j * .1)], [.035, .006], '#3a4046', 10)
        box(Y.celik, .0, -.2, z + .31, .24, -.04, z + .46, '#4a5258'); kusak('kule10', .33, .32, .66, 5)
    if k not in (9, 10): [kaya(Y.tas, (x, y, 0), (.06, .06, .04), r, H_(KR[int(abs(x * 9)) % 3]), 10) for x, y in ((-.5, -.55), (.56, -.5), (.55, .35), (-.1, -.6))]
    Y.bitir()

# ---------- ocağın çatısı ----------
def cati_(k, on):
    Y = Y_(90 + k); r = Y.r; Rd = 1.02; h = 1.62 if k != 10 else 1.62; n = 6
    for i in range(n):
        a = -math.pi / 4 + math.radians(30) + i * math.pi / 3; x, y = math.cos(a) * Rd, math.sin(a) * Rd
        if (x - y < 0) == bool(on): continue
        if k == 5: sutun(Y.mermer, x, y, 0, h, .085, '#efe8d8')
        elif k == 6: donel(Y.tas, (x, y, 0), [(.13, 0), (.13, .08), (.09, .1), (.09, h - .16), (.13, h - .08), (.15, h)], H_('#cdbd99'), 8)
        elif k == 7: donel(Y.mermer, (x, y, 0), [(.11, 0), (.11, .06), (.07, .09), (.062, h - .16), (.10, h - .06), (.11, h)], H_('#e6e0d0'), 14)
        elif k == 8: donel(Y.boya, (x, y, 0), [(.09, 0), (.09, .16), (.05, .2), (.035, .26), (.032, h - .2), (.06, h - .14), (.05, h)], H_('#2f4a40'), 12); [cizgi(Y.boya, [(x, y, h - .3), (x * (1 - e * .12) - e * 0, y * (1 - e * .12), h - .02)], .014, '#2f4a40', 5) for e in (1, -1)]
        elif k == 9: box(Y.beton, x - .09, y - .09, 0, x + .09, y + .09, h, '#c9c2ae')
        else: cizgi(Y.boya, [(x, y, 0), (x * 1.12, y * 1.12, h)], [.05, .035], '#e6e9e9', 10)
    if on:
        R, z = 1.40, 1.62; uc = .24; hl = lambda ag, q, zz, w, c: dal(ag, [(math.cos(t) * q, math.sin(t) * q, zz) for t in np.linspace(0, 6.2832, 44)], w, H_(c), 8)
        def kon(m, renk, H, ka, nn, us=1., kab=.03):
            for j in range(ka):
                n2 = max(8, int(nn * (1 - .7 * j / ka)))
                for i in range(n2):
                    a = (i + (j % 2) * .5) / n2 * 6.2832; q0, q1 = j / ka, min(1, (j + 1.28) / ka); g = lambda t: (R - (R - uc) * t ** us if us == 1 else uc + (R - uc) * (1 - t ** us)); f = lambda t, d, o: np.array([math.cos(a + d) * (g(t) + o * .6), math.sin(a + d) * (g(t) + o * .6), z + H * t + o]); w = 3.1416 / n2 * 1.03
                    getattr(Y, m).ek([f(q0, -w, kab * .4), f(q0, 0, kab), f(q0, w, kab * .4), f(q1, w, 0), f(q1, 0, kab * .5), f(q1, -w, 0)], [(0, 1, 4, 5), (1, 2, 3, 4)], H_(renk[r.randint(len(renk))]) * (.82 + .36 * r.rand()))
        ic = lambda H, c='#2a1a10': donel(Y.toprak, (0, 0, 0), [(R - .06, z + .02), (uc, z + H - .03)], H_(c), 40)
        if k == 5: hl(Y.mermer, Rd, h, .09, '#efe8d8'); hl(Y.mermer, 1.32, z, .05, '#e8e0ca'); ic(.72); kon('kiremit', ALAT, .72, 9, 52, kab=.045); hl(Y.mermer, uc, z + .74, .05, '#efe8d8')
        if k == 6: hl(Y.tas, Rd, h, .09, '#bfae8a'); ic(1.25); kon('tas', SL[6], 1.25, 11, 26, kab=.012); hl(Y.tas, 1.38, z, .05, '#cdbd99'); hl(Y.tas, uc, z + 1.26, .05, '#cdbd99')
        if k == 7: hl(Y.mermer, Rd, h, .07, '#e6e0d0'); ic(.95); kon('kursun', ('#7f8c96', '#76838d', '#8895a0'), .95, 9, 34, 2.1, .012); hl(Y.ahsap, 1.40, z, .04, '#6a4a30'); hl(Y.celik, uc, z + .97, .035, '#d8b04a')
        if k == 8: hl(Y.boya, Rd, h, .05, '#2f4a40'); ic(.85); kon('kursun', ('#6f9a88', '#648d7c', '#7aa594'), .85, 8, 32, 1.7, .012); hl(Y.boya, 1.40, z, .035, '#e6dcc6'); hl(Y.boya, uc, z + .87, .035, '#2f4a40')
        if k == 9:
            for q, zz in ((1.40, z), (1.05, z + .20), (.7, z + .40)): donel(Y.beton, (0, 0, zz), [(uc, 0), (q, 0), (q, .16), (uc, .16)], H_('#d9d2be'), 44); hl(Y.beton, q, zz + .15, .025, '#ece5d2')
            hl(Y.celik, uc + .03, z + .58, .04, '#3c4246')
        if k == 10:
            donel(Y.cam, (0, 0, 0), [(R, z + .03), (1.0, z + .24), (.6, z + .5), (uc, z + .86)], H_('#5f93ac'), 48); hl(Y.boya, 1.40, z + .03, .05, '#f4f5f4'); hl(Y.boya, uc, z + .87, .045, '#f4f5f4'); hl(Y.boya, .82, z + .355, .018, '#f4f5f4')
            for i in range(18): a = i / 18 * 6.2832; cizgi(Y.boya, [(math.cos(a) * q, math.sin(a) * q, zz + .008) for q, zz in ((R, z + .03), (1.0, z + .24), (.6, z + .5), (uc, z + .86))], .013, '#f4f5f4', 5)
    Y.bitir()

# ---------- öteki yapılar ----------
SN = {5: .3, 6: .5, 7: .3, 8: .34, 9: .0, 10: .0}
def yapi(ad, k):
    Y = Y_(100 + k * 20 + sum(map(ord, ad)) % 20); r = Y.r; s3 = ad in ('ahir', 'okul', 'dokum'); q = 1.42 if s3 else .96
    if k < 8: zemin(q, r, '#a8946a' if k < 7 else '#a39a80', 500 if s3 else 140, .04)
    else: box(Y.beton, -q, -q, 0, q, q, .02, {8: '#9a9284', 9: '#97938a', 10: '#b9bab6'}[k])
    globals()['y_' + ad](k, Y, r); Y.bitir()
def ek_ekmek(Y, x, y, z): [tas(Y.comlek, (x + i % 3 * .11, y + i // 3 * .1, z), (.055, .042, .03), H_('#c88a46'), Y.r, .9, .04) for i in range(6)]
def tente(Y, x0, x1, y, z, c='#b5432c', d=.28):
    n = 8
    for i in range(n): u, v = x0 + (x1 - x0) * i / n, x0 + (x1 - x0) * (i + 1) / n; Y.kumas.ek([(u, y, z), (v, y, z), (v, y - d, z - .12), (u, y - d, z - .12), (v, y - d, z - .17), (u, y - d, z - .17)], [(0, 1, 2, 3), (3, 2, 4, 5)], H_(c if i % 2 else '#efe6d0'))
def y_firin(k, Y, r):
    a, b, h = .64, .60, .62 if k < 9 else .68; F, S = beden(k, Y, a, b, h, 0, .12, 0, ks=.5, n=0, m_=0); ust(k, Y, a, b, h, SN[k], .08, (0, .12)); kusak(f'firin{k}', a, b, h - .10, 5); SERIT_[f'firin{k}'][-1][1:] = [*pks(-a, .12 - b, h - .1), *pks(a, .12 - b, h - .1), *pks(a, .12 + b, h - .1)]
    y0 = .12 - b; o = .07 if k in (6, 7) else .02; n = 13   # ağzı ateşli kemer
    if k < 9: V = [(-.22 + .20 * math.cos(t), y0 - o - .012, .22 + .17 * math.sin(t)) for t in np.linspace(0, math.pi, n)]; Y.tugla.ek([(-.22 + .27 * math.cos(t), y0 - o - .006, .20 + .25 * math.sin(t)) for t in np.linspace(0, math.pi, n)], [tuple(range(n))[::-1]], H_('#b0573c')); Y.toprak.ek(V, [tuple(range(n))[::-1]], H_('#1a0b06')); [tas(Y.ates, (-.22 + r.normal(0, .07), y0 - o - .02, .235 + r.rand() * .04), (.02, .02, .02), H_('#ff6416') * (.4 + r.rand()), r, .8) for i in range(22)]
    else: pen(Y, F, .32, .16, .5, .32, '#f4f5f4', '#6a4a2c', 1, 0, 0); ek_ekmek(Y, -.42, y0 - .06, .1)
    baca(Y, -.3, .3, h, h + (.62 if k < 9 else .42), .085, '#a04a34' if k < 9 else '#c9c2ae', 'tugla' if k < 9 else 'beton'); tente(Y, .05 if k < 9 else -.6, .60, y0 - o, h - .08, '#b5432c' if k < 10 else '#3f7f86'); box(Y.ahsap, .1, -.92, .24, .62, -.66, .27, '#8a6238'); [box(Y.ahsap, x, y, 0, x + .03, y + .03, .24, '#6a4426') for x in (.12, .57) for y in (-.9, -.70)]; ek_ekmek(Y, .2, -.84, .30)
def y_degirmen(k, Y, r):
    if k in (6, 7):   # yel değirmeni
        c = '#efe8d6' if k == 7 else None; H = 1.15
        if c: donel(Y.siva, (0, .05, 0), [(.56, 0), (.50, .5), (.43, H), (0, H)], H_(c), 36)
        else: halka(Y.tas, .50, H, r, .19, .11, SL[6], kal=.12, duz=.1, p=(0, .05)); donel(Y.tas, (0, .05, 0), [(.46, 0), (.46, H)], H_('#8a7752'), 24)
        n = 22
        for j in range(6):
            for i in range(n): a = (i + (j % 2) * .5) / n * 6.2832; q0, q1 = j / 6, min(1, (j + 1.3) / 6); f = lambda t, d: np.array([math.cos(a + d) * .60 * (1 - t), .05 + math.sin(a + d) * .60 * (1 - t), H + .60 * t]); w = 3.1416 / n; Y.kiremit.ek([f(q0, -w) + [0, 0, .025], f(q0, w) + [0, 0, .025], f(q1, w), f(q1, -w)], [(0, 1, 2, 3)], H_((TAHTA if k == 6 else OSM)[r.randint(4)]) * (.8 + .4 * r.rand()))
        g = np.array([.08, -.62, H + .02]); e = np.array([.22, -.97, 0.]); e /= np.linalg.norm(e); u = np.array([.97, .22, 0]); cizgi(Y.ahsap, [(0, 0, H + .05), g + e * .05], .035, '#5a3a22')
        for i in range(4):
            a = .5 + i * 1.5708; d = u * math.cos(a) + np.array([0, 0, 1]) * math.sin(a); t = u * -math.sin(a) + np.array([0, 0, 1]) * math.cos(a); cizgi(Y.ahsap, [g, g + d * .78], .016, '#5a3a22'); [cizgi(Y.ahsap, [g + d * x, g + d * x + t * .17], .008, '#6a4a2c', 4) for x in np.linspace(.18, .76, 8)]; cizgi(Y.ahsap, [g + d * .18 + t * .17, g + d * .76 + t * .17], .008, '#6a4a2c', 4); Y.kumas.ek([g + d * .18 + e * .01, g + d * .76 + e * .01, g + d * .76 + t * .165 + e * .012, g + d * .18 + t * .165 + e * .012], [(0, 1, 2, 3)], H_('#efe6d0'))
        kutu(Y.ahsap, (.53, -.12, 0), (.60, .12, .42), H_('#4e3220'), donz(-.35), (0, .05, 0)); [pen(Y, (1, lambda u, o, z, a=a: (math.cos(a) * (.5 + o) - math.sin(a) * (u - .5), .05 + math.sin(a) * (.5 + o) + math.cos(a) * (u - .5), z)), .5, .72, .02, .14, d=.05) for a in ()]; SERIT_[f'degirmen{k}'] = [[5, 'y', 1.6, round(-.8 - .82 * 39.19, 1), 24, 12, -.2, 3.34]]
    else:
        a, b, h = .60, .58, {5: .62, 8: 1.12, 9: 1.2, 10: .62}[k]; beden(k, Y, a, b, h, -.08, .14, 0, ks=.5, n=2, m_=2, kat=1 if h < 1 else 2); ust(k, Y, a, b, h, None, .08, (-.08, .14)); SERIT_[f'degirmen{k}'] = [[5, *pks(-.08 - a, .14 - b, h * .5 - .02 if h > 1 else h - .1), *pks(a - .08, .14 - b, h * .5 - .02 if h > 1 else h - .1), *pks(a - .08, .14 + b, h * .5 - .02 if h > 1 else h - .1)]]
        if k == 5:   # su çarkı
            t = np.linspace(0, 6.2832, 28); y0 = -.56; [dal(Y.ahsap, [(-.2 + math.cos(q) * .40, y, .36 + math.sin(q) * .40) for q in t], .02, H_('#6a4a2c'), 5) for y in (y0, y0 - .18)]
            for q in np.linspace(0, 6.2832, 13)[:-1]: kutu(Y.ahsap, (-.2 + .32, y0 - .19, .355), (-.2 + .46, y0 + .01, .372), H_('#8a6238'), don(0, -q, 0), (-.2, 0, .36)); [cizgi(Y.ahsap, [(-.2, y, .36), (-.2 + math.cos(q) * .40, y, .36 + math.sin(q) * .40)], .012, '#6a4a2c', 4) for y in (y0, y0 - .18)]
            box(Y.mermer, -.75, -.86, 0, .35, -.5, .035, '#cfc5aa'); box(Y.cam, -.72, -.83, .03, .32, -.53, .042, '#4f7f8a')
        if k == 8: fbaca(Y, .74, .62, 1.75)
        if k == 9: [donel(Y.beton, (.76, y, 0), [(.19, 0), (.19, 1.15), (.12, 1.28), (0, 1.3)], H_('#c9c2ae'), 22) for y in (.55, .12)]
        if k == 10:   # rüzgâr türbini
            donel(Y.boya, (.70, .60, 0), [(.05, 0), (.026, 2.2), (0, 2.2)], H_('#f4f5f4'), 14); g = np.array([.70, .55, 2.2]); tas(Y.boya, g + [0, .05, 0], (.045, .09, .045), H_('#f4f5f4'), r, .6, 0)
            for i in range(3): q = 1.2 + i * 2.0944; d = np.array([math.cos(q) * .8, -math.cos(q) * .3 * 0, math.sin(q) * .8]); e = np.array([-math.sin(q), 0, math.cos(q)]); Y.boya.ek([g + d * .02 - e * .02, g + d * .3 - e * .045, g + d, g + d * .3 + e * .03, g + d * .02 + e * .02], [(0, 1, 2, 3, 4)], H_('#ffffff'))
    [cuval(Y.kumas, (x, y, 0), s, r, '#d8c7a2') for x, y, s in ((.62, -.80, 1.15), (.80, -.62, 1.0), (.44, -.88, .95))]
def y_sirahane(k, Y, r):
    a, b, h = .66, .58, .62 if k < 9 else .7; beden(k, Y, a, b, h, -.02, .16, 0, kd=.68, n=3, m_=2); ust(k, Y, a, b, h, None, .12, (-.02, .16)); SERIT_[f'sirahane{k}'] = [[5, *pks(-.02 - a, .16 - b, h - .08), *pks(a - .02, .16 - b, h - .08), *pks(a - .02, .16 + b, h - .08)]]
    if k == 5: [kup(Y.comlek, (x, -.82 + (i % 2) * .1, 0), 1.5, c, r) for i, (x, c) in enumerate(((-.78, '#a9552f'), (-.52, '#b86f43'), (-.26, '#9c4c2a')))]
    elif k < 10: [fici(Y, (-.80 + i * .25, -.62, .11), 1.15, -1.5708) for i in range(3)]; fici(Y, (-.68, -.62, .33), 1.1, -1.5708); fici(Y, (-.42, -.62, .33), 1.1, -1.5708)
    else: [donel(Y.celik, (x, -.72, 0), [(.12, .05), (.13, .1), (.13, .5), (.06, .58), (.03, .62), (0, .62)], H_('#cfd6da'), 20) for x in (-.76, -.46, -.16)]
    sepet(Y.comlek, (.74, -.76, 0), 1.35, (('#b92a22', '#c94a30', '#a01f1c'), .032), r)
def y_ambar(k, Y, r):
    if k in (9, 10):
        c = '#cfc8b4' if k == 9 else '#d3d9dc'; m = 'beton' if k == 9 else 'celik'
        for x, y, h in ((-.36, .40, 1.2), (.42, .40, 1.2), (.42, -.36, 1.0)):
            donel(getattr(Y, m), (x, y, 0), [(.36, 0), (.36, h), (.30, h + .08), (.05, h + .22), (0, h + .22)], H_(c), 32); [donel(getattr(Y, m), (x, y, z), [(.362, 0), (.372, .012), (.362, .024)], H_(c) * .8, 32) for z in np.arange(.15, h, .16)]
        cizgi(Y.celik, [(-.36, .40, 1.45), (.42, .40, 1.45), (.42, -.36, 1.26)], .035, '#5a6066', 8); merdiven(Y.celik, (.05, .2, 0), (.05, .2, 1.2), r, 12, .1, (1, 0, 0)); box(Y.boya if k == 10 else Y.siva, -.80, -.72, 0, -.10, -.14, .42, '#e9ebea' if k == 10 else '#d9cfb6'); duzdam(Y, .37, .31, .42, '#ece5d2', ko=.04, cx=-.45, cy=-.43); F = (.7, lambda u, o, z: (-.8 + .7 * u, -.72 - o, z)); kutu(Y.celik, F[1](.2, 0, 0), F[1](.75, .015, .32), H_('#7a868c')); SERIT_[f'ambar{k}'] = [[5, *pks(-.80, -.72, .37), *pks(-.10, -.72, .37), *pks(-.10, -.14, .37)]]
    else:
        a, b, h = .70, .64, {5: .62, 6: .66, 7: .62, 8: .84}[k]; z = .16 if k == 5 else 0
        if k == 5: [box(Y.mermer, x - .07, y - .07, 0, x + .07, y + .07, .16, '#cfc5aa') for x in np.linspace(-.62, .62, 5) for y in (-.56, 0, .56)]
        beden(k, Y, a, b, h, 0, .04, z, kd=.5, n=4, m_=3, w=.1); ust(k, Y, a, b, z + h, None, .18, (0, .04)); SERIT_[f'ambar{k}'] = [[5, *pks(-a, .04 - b, z + h - .1), *pks(a, .04 - b, z + h - .1), *pks(a, .04 + b, z + h - .1)]]
        if k in (5, 6): [box(Y.siva if k == 5 else Y.tas, x - .04, -.60 - .10, z, x + .04, -.60, z + h * .8, '#e9e0cb' if k == 5 else '#c4ae80') for x in (-.62, -.31, .31, .62)]
        if k == 8: donel(Y.tugla, (.70, .62, 0), [(.24, 0), (.24, 1.2), (.0, 1.42)], H_('#8f4636'), 24)
    [cuval(Y.kumas, (x, y, 0), 1.0, r) for x, y in ((.60, -.86), (.80, -.78), (.70, -.66))]
def y_avkampi(k, Y, r):
    a, b, h, kat = {5: (.70, .46, .62, 1), 6: (.70, .46, .72, 1), 7: (.72, .46, .96, 2), 8: (.72, .46, 1.05, 2), 9: (.74, .46, .98, 2), 10: (.74, .46, 1.0, 2)}[k]; beden(k, Y, a, b, h, 0, .36, 0, kd=.5, n=5, m_=2, kat=kat, w=.11); ust(k, Y, a, b, h, None, .3, (0, .36)); z = h / kat; SERIT_[f'avkampi{k}'] = [[5, *pks(-a, .36 - b, z - .06), *pks(a, .36 - b, z - .06), *pks(a, .36 + b, z - .06)]]
    if k == 6: [box(Y.tas, x - .1, -.12, 0, x + .1, .10, h + .3, '#c4ae80') or dis5(Y, x - .1, -.12, x + .1, .10, h + .3, .045, .08, '#dfcda6', n=2) for x in (-.70, .70)]
    if k < 8:
        cizgi(Y.ahsap, [(-.78, -.55, .30), (-.16, -.55, .30)], .016, '#6a4426'); [cizgi(Y.ahsap, [(x, -.55, 0), (x, -.55, .34)], .018, '#6a4426') for x in (-.78, -.16)]; [mizrak(Y.ahsap, Y.celik, (-.72 + i * .1, -.66, 0), (-.72 + i * .1, -.5, .66)) for i in range(6)]
        for i in range(3): R = don(math.pi / 2 - .25, 0, 0); donel(Y.deri, (.22 + i * .24, -.66, .13), [(0, .035), (.05, .03), (.12, .005), (.12, -.01), (0, -.01)], H_('#a5452f' if k == 5 else '#6a4a30'), 18, 1, R); donel(Y.celik, (.22 + i * .24, -.665, .13), [(0, .055), (.03, .035)], H_('#c9b070'), 10, 1, R)
    else:
        kum(Y, (-.82, -.72), (-.18, -.72), 5, 3); [sandik(Y, x, -.62, z, .11, '#6f6a48' if k > 8 else '#9a7648') for x, z in ((.30, 0), (.56, 0), (.43, .15))]
        if k == 8: top_(Y, (.80, -.30, 0), -1.0, .9)
        if k == 10: canak(Y, .4, .4, h + .02, .15); gunes(Y, -.4, .3, h + .1); gunes(Y, -.02, .3, h + .1)
        if k == 9: cizgi(Y.celik, [(-.5, .4, h), (-.5, .4, h + .7)], .012, '#4a5054'); [cizgi(Y.celik, [(-.5, .4, h + .66), (-.5 + x, .4 + y, h)], .004, '#4a5054', 4) for x, y in ((-.2, -.2), (.25, 0))]
def disli(Y, p, R, yon, c='#7a5a34', m='ahsap'): donel(getattr(Y, m), p, [(R * .3, -.02), (R, -.02), (R, .02), (R * .3, .02)], H_(c), 20, 1, yon); [kutu(getattr(Y, m), (R * .96, -.018, -.02), (R * 1.14, .018, .02), H_(c), yon @ donz(i / 12 * 6.2832), (0, 0, 0)) or None for i in range(0)]
def y_atolye(k, Y, r):
    a, b, h = .68, .54, .66 if k < 8 else .74; beden(k, Y, a, b, h, 0, .26, 0, ks=.5, n=2, m_=0); SERIT_[f'atolye{k}'] = [[5, *pks(-a, .26 - b, h - .09), *pks(a, .26 - b, h - .09), *pks(a, .26 + b, h - .09)]]
    if k in (8, 9):   # testere dişi çatı
        for i in range(3): x0 = -a + i * 2 * a / 3; x1 = x0 + 2 * a / 3; Y.boya.ek([(x0, -.28, h), (x0, .80, h), (x0, .80, h + .30), (x0, -.28, h + .30), (x1, -.28, h), (x1, .80, h)], [(3, 2, 5, 4), (0, 3, 4), (1, 5, 2)], H_('#59626b' if k == 8 else '#8d897e')); Y.cam.ek([(x0 - .005, -.24, h + .03), (x0 - .005, .76, h + .03), (x0 - .005, .76, h + .27), (x0 - .005, -.24, h + .27)], [(0, 1, 2, 3)], H_('#4a6474'))
        fbaca(Y, .84, .70, 1.35, .07) if k == 8 else None
    else: ust(k, Y, a, b, h, None, .14, (0, .26))
    box(Y.ahsap, -.75, -.74, .24, -.12, -.48, .28, '#8a6238'); [box(Y.ahsap, x, y, 0, x + .035, y + .035, .24, '#6a4426') for x in (-.73, -.18) for y in (-.72, -.53)]; [cizgi(Y.celik, [(-.68 + i * .13, -.70, .29), (-.62 + i * .13, -.54, .29)], .011, '#8a9096') for i in range(4)]
    if k < 8: tas(Y.tas, (.34, -.66, .15), (.16, .15, .15), H_('#cfc2a0'), r, .15, .05); t = np.linspace(0, 6.2832, 24); dal(Y.ahsap, [(.72 + math.cos(q) * .2, -.52, .2 + math.sin(q) * .2) for q in t], .022, H_('#7a5a34'), 6); [cizgi(Y.ahsap, [(.72, -.52, .2), (.72 + math.cos(q) * .2, -.52, .2 + math.sin(q) * .2)], .013, '#7a5a34', 5) for q in np.linspace(0, 6.2832, 9)[:-1]]
    else: R = don(math.pi / 2, 0, 0); donel(Y.celik, (.42, -.60, .2), [(.05, -.03), (.2, -.03), (.2, .03), (.05, .03)], H_('#4a5258'), 24, 1, R); [kutu(Y.celik, (.42 + .19 * math.cos(q) - .025, -.63, .2 + .19 * math.sin(q) - .025), (.42 + .19 * math.cos(q) + .025, -.57, .2 + .19 * math.sin(q) + .025), H_('#4a5258')) for q in np.linspace(0, 6.2832, 13)[:-1]]; sandik(Y, .78, -.62, 0, .12)
    if k == 10: gunes(Y, -.35, .2, h + .1); gunes(Y, .05, .2, h + .1); klima(Y, .45, .3, h + .02)
def y_silahlik(k, Y, r):
    a, b, h = .62, .56, .60 if k < 8 else .70; beden(k, Y, a, b, h, .06, .24, 0, kd=.30, n=0, m_=2); ust(k, Y, a, b, h, None, .1, (.06, .24)); SERIT_[f'silahlik{k}'] = [[5, *pks(.06 - a, .24 - b, h - .08), *pks(a + .06, .24 - b, h - .08), *pks(a + .06, .24 + b, h - .08)]]
    baca(Y, .40, .20, h * .5, h + (.75 if k != 6 else 1.0), .10, '#8f4430' if k != 6 else '#a5977a', 'tugla' if k != 6 else 'tas'); y0 = .24 - .56 - (.07 if k in (6, 7) else .02); box(Y.toprak, .20, y0 - .012, .16, .52, y0, .42, '#1a0b06'); [tas(Y.ates, (.36 + r.normal(0, .07), y0 - .02, .19 + r.rand() * .06), (.022, .02, .022), H_('#ff6416') * (.4 + r.rand()), r, .8) for i in range(24)]
    kutuk(Y.ahsap, (-.12, -.68, 0), (-.12, -.68, .2), .11, H_('#6b4a2c'), r, KESIK, 14); box(Y.celik, -.22, -.72, .22, -.0, -.64, .28, '#4a4e54'); box(Y.celik, -.17, -.71, .2, -.07, -.65, .24, '#4a4e54'); cizgi(Y.celik, [(-.22, -.68, .25), (-.32, -.68, .27)], [.028, .006], '#4a4e54', 8)
    if k < 7: [cizgi(Y.celik, [(-.80 + i * .1, -.50, .06), (-.80 + i * .1, -.42, .5)], [.016, .008], '#b9c0c6', 4) for i in range(5)]; cizgi(Y.ahsap, [(-.86, -.44, .34), (-.34, -.44, .34)], .014, '#6a4426')
    elif k == 7: top_(Y, (.62, -.70, 0), -1.1, .95, '#8a6a34'); [tas(Y.celik, (.2 + (i % 3) * .08, -.86 + (i // 3) * .07, .04 + (i // 6) * .06), (.038,) * 3, H_('#2f3236'), r, 1, 0) for i in range(8)]
    else: [cizgi(Y.ahsap, [(-.82 + i * .09, -.54, .04), (-.82 + i * .09, -.46, .28)], .014, '#6a4426') or cizgi(Y.celik, [(-.82 + i * .09, -.46, .28), (-.82 + i * .09, -.41, .56)], .009, '#2a2e32') for i in range(5)]; [sandik(Y, x, -.66, z, .11, '#6f6a48') for x, z in ((.40, 0), (.66, 0), (.52, .15))]
def y_ahir(k, Y, r):
    a, b, h = 1.18, .56, .70; beden(k, Y, a, b, h, 0, .62, 0, n=0, m_=2); ust(k, Y, a, b, h, None, .62, (0, .62)); SERIT_[f'ahir{k}'] = [[6, *pks(-a, .62 - b, h - .08), *pks(a, .62 - b, h - .08), *pks(a, .62 + b, h - .08)]]; F = yuzler(a, b, 0, .62)[0]; o = .066 if k in (6, 7) else .02
    for u in (.17, .5, .83): U, f = F; e = .16 / U; kutu(Y.siva, f(u - e - .02, 0, 0), f(u + e + .02, o + .02, .54), H_('#e6dcc6')); kutu(Y.toprak, f(u - e, 0, 0), f(u + e, o + .028, .50), H_('#1c120b')); kutu(Y.ahsap, f(u - e, 0, 0), f(u + e, o + .045, .24), H_('#7a5230'))
    if k < 9: HV.koy(Y.deri, 'at', None, p=(-.72, -.45, 0), yon=-.7, don_=0, h=.013); HV.koy(Y.deri, 'at', None, p=(.35, -.62, 0), yon=-2.2, don_=2, h=.013); HV.koy(Y.deri, 'at', None, p=(.98, -.95, 0), yon=2.7, don_=1, otla=1, h=.013)
    else: HV.koy(Y.deri, 'at', None, p=(-.72, -.45, 0), yon=-.7, don_=1, h=.013); HV.koy(Y.deri, 'at', None, p=(.55, -.62, 0), yon=-2.2, don_=2, h=.013)
    from doga import cit; W = Y.ahsap; cit(W, (-1.34, -1.34), (1.34, -1.34), r, 7, .3); cit(W, (1.34, -1.34), (1.34, .0), r, 4, .3)
    for x, y in ((-1.05, -1.0), (-.72, -1.08)): box(Y.toprak, x - .15, y - .1, 0, x + .15, y + .1, .2, '#b8923e'); q = np.array([x, y, .1]) + (r.rand(260, 3) * 2 - 1) * [.155, .105, .105]; serit(Y.saz, q, q + r.normal(0, .04, (260, 3)), .012, secr(r, SAZR, 260))
def y_okul(k, Y, r):
    if k <= 4:   # tablet evi
        from yapilar import kerpic_ev; T, W = Y.tas, Y.ahsap; kerpic_ev(r, 1.05, .62, .78, H_('#cfa877'), [(.42, .58, 0, .52), (.12, .2, .36, .54), (.8, .88, .36, .54)], [(.3, .42, .36, .54), (.62, .74, .36, .54)], W, T, 1, .16)
        for m, a in Y.A.items(): a.v = [q + [0, .55, 0] for q in a.v]
        for o in list(bpy.data.objects):
            if o.type == 'MESH': o.location.y += .55 if o.name.startswith('o') or True else 0
        kiremit(.62, .40, 1.26, .22, r, renk=('#8a6a42', '#7a5c38', '#9a7850', '#6a4e2e'), p=(0, .7)); box(Y.kerpic, -.56, .36, .84, .56, 1.04, 1.26, '#d8b486')
        for x in (-1.0, -.5, .5, 1.0): cizgi(Y.ahsap, [(x, -.55, 0), (x, -.55, .60)], .03, '#5a3a20')
        cizgi(Y.ahsap, [(-1.05, -.55, .6), (1.05, -.55, .6)], .03, '#6a4426'); [cizgi(Y.ahsap, [(x, -.62, .62), (x, .0, .66)], .02, '#7a5230') for x in np.linspace(-1, 1, 12)]
        box(Y.ahsap, -.9, -1.16, .2, .1, -.86, .24, '#8a6238'); [box(Y.ahsap, x, y, 0, x + .04, y + .04, .2, '#6a4426') for x in (-.88, .04) for y in (-1.14, -.92)]
        for i in range(7): kutu(Y.kil, (-.82 + i * .125, -1.08, .24), (-.73 + i * .125, -.96, .265), H_('#c98d5c')); [box(Y.toprak, -.81 + i * .125, -1.07 + j * .03, .264, -.74 + i * .125, -1.062 + j * .03, .268, '#7a4e2c') for j in range(4)]
        [tas(Y.comlek, (.55 + i * .22, -1.0, .03), (.08, .08, .03), H_('#b58a4e'), r, .6) for i in range(3)]; kup(Y.comlek, (1.15, -.75, 0), 1.3, r=r); SERIT_['okul4'] = [[6, *pks(-1.05, -.07, .68), *pks(1.05, -.07, .68), *pks(1.05, 1.17, .68)]]; return
    if k == 5:   # akademi: alınlıklı, sütunlu
        [box(Y.mermer, -1.20 - e, -.92 - e, z, 1.20 + e, 1.0, z + .05, '#e0d7c2') for e, z in ((.14, 0), (.07, .05), (0, .10))]; z = .15; a, b = 1.02, .60; beden(5, Y, a, b, .92, 0, .30, z, kd=.5, n=5, m_=4, w=.13)
        for x in np.linspace(-1.08, 1.08, 6): sutun(Y.mermer, x, -.78, z, .88, .062)
        for y in (-.4, .05, .5, .95): sutun(Y.mermer, 1.08, y, z, .88, .062)
        box(Y.mermer, -1.18, -.88, z + .88, 1.18, 1.0, z + 1.02, '#efe8d8'); zz = z + 1.02; kiremit(1.24, .98, zz + .06, .46, r, renk=ALAT, mahya=1.10, p=(0, .06)); SERIT_['okul5'] = [[6, *pks(-1.18, -.88, z + .95), *pks(1.18, -.88, z + .95), *pks(1.18, 1.0, z + .95)]]
        Y.mermer.ek([(-.62, -.95, zz), (.62, -.95, zz), (0, -.95, zz + .40), (-.62, -.4, zz), (.62, -.4, zz), (0, .1, zz + .40)], [(0, 1, 2), (0, 2, 5, 3), (1, 4, 5, 2)], H_('#efe8d8')); Y.mermer.ek([(-.48, -.955, zz + .05), (.48, -.955, zz + .05), (0, -.955, zz + .34)], [(0, 1, 2)], H_('#b9a98a')); tas(Y.mermer, (0, -.96, zz + .15), (.09, .03, .08), H_('#efe8d8'), r, 1, .1)
        for x in (-.95, .95): box(Y.mermer, x - .09, -1.22, 0, x + .09, -1.04, .2, '#d9cfb8'); dal(Y.mermer, [(x, -1.13, .2), (x, -1.13, .36), (x, -1.12, .50)], [.05, .045, .055], H_('#f2ece0'), 9); tas(Y.mermer, (x, -1.13, .57), (.035, .04, .045), H_('#f2ece0'), r, 1, .05)
    elif k == 6:   # medrese: taç kapı, kümbet
        a, b, h = 1.12, .95, .74; beden(6, Y, a, b, h, 0, .16, 0, n=5, m_=4, w=.13); box(Y.tas, -a - .06, .16 - b - .06, h - .02, a + .06, .16 + b, h + .05, '#dfcda6'); duzdam(Y, a, b, h + .05, '#cdbd99', 'tas', .08, '#b3a27c', 0, .16, .08); y0 = .16 - b; F = (.84, lambda u, o, z: (-.42 + .84 * u, y0 - .22 - o, z))
        tasb(Y, -.42, y0 - .22, .42, y0 + .1, 0, 1.24, SL[5], .22, .12); box(Y.tas, -.47, y0 - .29, 1.24, .47, y0 + .12, 1.32, '#e8e0ca'); n = 15; al = lambda R, H, e: [(math.copysign(R * (1 - abs(t) ** 1.0) ** .0 * abs(t), t), y0 - .285 - e, .46 + H * (1 - abs(t) ** 1.8)) for t in np.linspace(-1, 1, n)]
        for R, H, e, c in ((.33, .60, 0, '#c4ae80'), (.27, .52, .006, '#2f7f8a'), (.22, .46, .012, '#1c1410')): P = al(R, H, e); Y.siva.ek([(P[0][0], P[0][1], 0), *P, (P[-1][0], P[-1][1], 0)], [tuple(range(n + 2))[::-1]], H_(c))
        kutu(Y.ahsap, (-.17, y0 - .31, 0), (.17, y0 - .3, .5), H_('#5a3a22')); donel(Y.tas, (.62, .55, h), [(.36, 0), (.36, .34), (.40, .36)], H_('#cdbd99'), 12); donel(Y.tas, (.62, .55, h + .36), [(.42, 0), (.02, .72), (0, .72)], H_('#b3a27c'), 12); [cizgi(Y.tas, [(.62 + math.cos(q) * .42, .55 + math.sin(q) * .42, h + .36), (.62, .55, h + 1.08)], .012, '#dfcda6', 4) for q in np.linspace(0, 6.2832, 13)[:-1]]
        kubbe(Y, -.55, .60, h + .04, .34, '#c4ae80', 'siva', .8, 0, None); donel(Y.tugla, (-1.0, y0 + .1, 0), [(.12, 0), (.11, 1.55), (.15, 1.58), (.15, 1.68), (.09, 1.7), (.08, 1.9), (0, 2.1)], H_('#b0683e'), 14); [donel(Y.siva, (-1.0, y0 + .1, z), [(.122, 0), (.122, .05)], H_('#2f8f96'), 14) for z in (.9, 1.2, 1.48)]; SERIT_['okul6'] = [[6, *pks(-a, y0, h - .1), *pks(a, y0, h - .1), *pks(a, .16 + b, h - .1)]]
    elif k == 7:   # üniversite: kurşun kubbeler, revak
        a, b, h = 1.12, .80, .70; beden(7, Y, a, b, h, 0, .34, 0, n=0, m_=4, w=.14); y0 = .34 - b; box(Y.mermer, -a - .02, y0 - .36, h - .04, a + .08, .34 + b, h + .05, '#e6e0d0'); xs = np.linspace(-a + .06, a - .06, 6)
        for x in xs: donel(Y.mermer, (x, y0 - .30, 0), [(.06, 0), (.045, .05), (.04, h - .16), (.07, h - .08), (.07, h - .04)], H_('#e6e0d0'), 12)
        for i in range(5):
            xm = (xs[i] + xs[i + 1]) / 2; R = (xs[1] - xs[0]) / 2; P = [(xm + R * math.cos(t), y0 - .33, h - .26 + .2 * math.sin(t)) for t in np.linspace(0, math.pi, 13)]; Y.siva.ek([(xm + R, y0 - .33, h - .04), *P, (xm - R, y0 - .33, h - .04)], [tuple(range(15))[::-1]] if 0 else [(0, j + 1, j + 2) if j < 6 else (14, j + 1, j + 2) for j in range(12)] + [(0, 7, 14)], H_('#d8b89a' if i % 2 else '#e6e0d0')); kubbe(Y, xm, y0 - .16, h + .04, .19, dil=0, alem=None)
        kapic(Y, (2 * a, lambda u, o, z: (-a + 2 * a * u, y0 - .06 - o, z)), .5, .28, .42, '#4e3220', '#e6e0d0', .5); [pen(Y, (2 * a, lambda u, o, z: (-a + 2 * a * u, y0 - .05 - o, z)), u, .24, .13, .2, m='siva') for u in (.12, .3, .7, .88)]
        donel(Y.tas, (0, .42, h), [(.62, 0), (.60, .24), (.64, .26), (.64, .30)], H_('#d6cbb0'), 24); [kutu(Y.cam, (.585, -.04, h + .07), (.612, .04, h + .2), H_('#2a2c2e'), donz(q), (0, 0, 0)) for q in ()]; kubbe(Y, 0, .42, h + .30, .58); [kubbe(Y, x, .42 + e, h + .04, .22, dil=0, alem=None) for x in (-.86, .86) for e in (-.2, .36)]; SERIT_['okul7'] = [[6, *pks(-a, y0 - .36, h), *pks(a + .08, y0 - .36, h), *pks(a + .08, .34 + b, h)]]
    elif k == 8:   # tuğla üniversite, saat kulesi
        a, b, h = 1.14, .62, 1.10; beden(8, Y, a, b, h, 0, .44, 0, n=6, m_=3, kat=2, w=.14); kiremit(a + .06, b + .06, h, .44, r, renk=ARD, mahya=.6, p=(0, .44)); y0 = .44 - b; q = .27; H = 1.85; box(Y.tugla, -q, y0 - .24, 0, q, y0 + .3, H, '#a04a34'); [box(Y.siva, -q - .03, y0 - .27, z, q + .03, y0 + .33, z + .05, '#d5cab2') for z in (.62, 1.2, H)]
        F = (2 * q, lambda u, o, z: (-q + 2 * q * u, y0 - .24 - o, z)); S = (.54, lambda u, o, z: (q + o, y0 - .24 + .54 * u, z)); kapic(Y, F, .5, .26, .40, '#2f4a40', '#d5cab2', .5); [pen(Y, X, .5, .78, .16, .26, '#ded4be', '#27323c', 1, 2, 1, m='siva') for X in (F, S)]
        for (U, f), R in ((F, don(math.pi / 2, 0, 0)), (S, don(0, math.pi / 2, 0))): p = np.array(f(.5, .012, 1.52)); donel(Y.siva, p, [(0, .012), (.15, .012), (.165, 0), (.165, -.02)], H_('#f4eede'), 24, 1, R); d1 = np.array(f(.62, .03, 1.60)); dal(Y.celik, [np.array(f(.5, .03, 1.52)), d1], .009, H_('#1c1c1c'), 5); dal(Y.celik, [np.array(f(.5, .03, 1.52)), np.array(f(.5, .03, 1.64))], .008, H_('#1c1c1c'), 5)
        kiremit(q + .06, .33, H + .05, .62, r, renk=('#6f9a88', '#648d7c', '#7aa594', '#5a8272'), p=(0, y0 + .03)); [agac(Y, x, -1.0, .55) for x in (-.9, .9)]; SERIT_['okul8'] = [[6, *pks(-a, y0, h * .5), *pks(a, y0, h * .5), *pks(a, .44 + b, h * .5)]]; box(Y.beton, -.2, -1.4, .02, .2, -.4, .03, '#c4bba6')
    elif k == 9:
        a, b, h = 1.16, .60, 1.08; beden(9, Y, a, b, h, 0, .50, 0, n=7, m_=3, kat=2, w=.15); duzdam(Y, a + .04, b + .04, h, '#ece5d2', cx=0, cy=.5); y0 = .5 - b; box(Y.siva, -.40, y0 - .30, 0, .40, y0 + .5, 1.72, '#e4dac2'); duzdam(Y, .43, .43, 1.72, '#ece5d2', cx=0, cy=y0 + .1)
        [box(Y.beton, x - .035, y0 - .36, .0, x + .035, y0 - .28, 1.5, '#ece5d2') for x in np.linspace(-.34, .34, 5)]; box(Y.cam, -.30, y0 - .315, .45, .30, y0 - .30, 1.45, '#31414c'); box(Y.beton, -.44, y0 - .40, 1.5, .44, y0 - .26, 1.58, '#ece5d2'); [box(Y.ahsap, x - .055, y0 - .325, 0, x + .055, y0 - .30, .38, '#5a4632') for x in (-.17, 0, .17)]; [box(Y.beton, -.5 - e, y0 - .42 - e, 0, .5 + e, y0 - .3, .09 - e * .6, '#d9d2be') for e in (0, .07, .13)]
        donel(Y.kursun, (0, y0 + .15, 1.76), [(.30, 0), (.30, .12)] + [(.30 * math.cos(t), .12 + .26 * math.sin(t)) for t in np.linspace(0, 1.57, 9)], H_('#8a979f'), 26); kutu(Y.toprak, (-.05, y0 - .17, 1.86), (.05, y0 + .1, 2.14), H_('#1a1c1e')); [agac(Y, x, -1.02, .5) for x in (-.95, -.68, .68, .95)]; SERIT_['okul9'] = [[6, *pks(-a, y0, h * .5 - .02), *pks(a, y0, h * .5 - .02), *pks(a, .5 + b, h * .5 - .02)]]
    else:   # araştırma merkezi
        a, b, h = 1.10, .56, 1.30; beden(10, Y, a, b, h, 0, .56, 0, n=6, m_=3, kat=3); duzdam(Y, a + .03, b + .03, h, '#f4f5f4', 'boya', .07, '#9aa0a2', 0, .56, .03); y0 = 0.
        t = np.linspace(-math.pi / 2, 0, 7); D = [(math.cos(p) * .62 * math.cos(q), math.sin(p) * .62 * math.cos(q), .62 * math.sin(q)) for q in np.linspace(0, 1.5, 7) for p in np.linspace(0, 6.2832, 25)]; Y.cam.ek(np.array(D) + [-.34, -.52, .10], [(j * 25 + i, j * 25 + i + 1, (j + 1) * 25 + i + 1, (j + 1) * 25 + i) for j in range(6) for i in range(24)], H_('#5a9ab8'))
        for p in np.linspace(0, 6.2832, 13)[:-1]: cizgi(Y.boya, [(-.34 + math.cos(p) * .625 * math.cos(q), -.52 + math.sin(p) * .625 * math.cos(q), .10 + .625 * math.sin(q)) for q in np.linspace(0, 1.55, 8)], .012, '#f4f5f4', 5)
        for q in (.35, .75, 1.1): cizgi(Y.boya, [(-.34 + math.cos(p) * .625 * math.cos(q), -.52 + math.sin(p) * .625 * math.cos(q), .10 + .625 * math.sin(q)) for p in np.linspace(0, 6.2832, 30)], .010, '#f4f5f4', 5)
        donel(Y.boya, (-.34, -.52, 0), [(.68, 0), (.68, .10), (.62, .11)], H_('#eef0ef'), 36); [gunes(Y, x, .5, h + .12, .2, .13) for x in (-.8, -.36, .08)]; canak(Y, .72, .60, h + .04, .24); klima(Y, .4, .8, h + .03); box(Y.boya, .55, -.62, 0, 1.12, -.05, .56, '#c4684a'); box(Y.cam, .60, -.635, .1, 1.07, -.62, .46, '#2f5068'); box(Y.cam, 1.12, -.57, .1, 1.135, -.1, .46, '#2f5068'); duzdam(Y, .30, .30, .56, '#eef0ef', 'boya', .04, '#9aa0a2', .835, -.335, .03); [agac(Y, x, y, .46, '#64863e') for x, y in ((.5, -1.12), (.9, -1.1), (1.24, -.9))]
        P = [np.array([1.25, -1.2 + 0, .05 + z]) + np.array([math.cos(z * 9 + s) * .07, math.sin(z * 9 + s) * .07, 0]) for s in (0, math.pi) for z in np.linspace(0, .7, 24)]; dal(Y.boya, P[:24], .014, H_('#4d8aa8'), 6); dal(Y.boya, P[24:], .014, H_('#c4684a'), 6); [cizgi(Y.boya, [P[i], P[i + 24]], .007, '#eef0ef', 4) for i in range(1, 24, 3)]; SERIT_['okul10'] = [[6, *pks(-a, 0, h / 3 - .02), *pks(a, 0, h / 3 - .02), *pks(a, .56 + b, h / 3 - .02)]]
def balista(Y, p, yon, s=1.):
    R = donz(yon); P = lambda x, y, z: np.array(p) + R @ np.array([x, y, z]) * s; c = H_('#7a5230'); W = lambda q, w=.022: dal(Y.ahsap, q, w * s, c * (.85 + .3 * Y.r.rand()), 6)
    W([P(-.34, 0, .24), P(.30, 0, .34)], .034); [W([P(.12, y, 0), P(.10, 0, .30)]) for y in (-.17, .17)]; W([P(-.34, 0, .0), P(-.22, 0, .25)]); W([P(.17, -.10, .24), P(.17, -.10, .42)], .03); W([P(.17, .10, .24), P(.17, .10, .42)], .03); [W([P(.17, -.13, z), P(.17, .13, z)], .024) for z in (.25, .42)]
    for sg in (-1, 1): W([P(.18, sg * .10, .33), P(.05, sg * .38, .33)], .018); dal(Y.kumas, [P(.05, sg * .38, .33), P(-.16, 0, .285)], .006 * s, H_('#e8dcc0'), 4); dal(Y.kumas, [P(.17, sg * .10, .26), P(.17, sg * .10, .41)], .042 * s, H_('#cbb88f'), 8)
    dal(Y.ahsap, [P(-.16, 0, .30), P(.42, 0, .39)], .011 * s, H_('#c9a56a'), 5); dal(Y.celik, [P(.42, 0, .39), P(.50, 0, .40)], [.022 * s, .003], H_('#4a4e54'), 6)
def y_dokum(k, Y, r):
    if k in (5, 6):   # kuşatma atölyesi
        a, b, h = 1.10, .50, .74; beden(k, Y, a, b, h, 0, .72, 0, n=0, m_=2); ust(k, Y, a, b, h, .36 if k == 5 else .62, .6, (0, .72)); F = yuzler(a, b, 0, .72)[0]; SERIT_[f'dokum{k}'] = [[6, *pks(-a, .22, h - .08), *pks(a, .22, h - .08), *pks(a, 1.22, h - .08)]]; o = .02 if k == 5 else .066
        for u in (.25, .75): kutu(Y.toprak, F[1](u - .17, 0, 0), F[1](u + .17, o + .012, .56), H_('#1c120b')); [kutu(Y.ahsap, F[1](u + s * .18 - .012, 0, 0), F[1](u + s * .18 + .012, o + .04, .6), H_('#5a3a20')) for s in (-1, 1)]; kutu(Y.ahsap, F[1](u - .2, 0, .56), F[1](u + .2, o + .045, .61), H_('#5a3a20'))
        balista(Y, (-.45, -.55, 0), -1.1, 1.35)
        if k == 5: balista(Y, (.62, -.60, 0), -.6, 1.2)
        else:   # mancınık
            c = '#7a5230'; [cizgi(Y.ahsap, [(.62 + x, -.62 + y, 0), (.62 + x, -.62, .62)], .03, c) for x in (-.14, .14) for y in (-.26, .26)]; [cizgi(Y.ahsap, [(.62 + x, -.95, .03), (.62 + x, -.25, .03)], .032, c) for x in (-.14, .14)]; cizgi(Y.ahsap, [(.44, -.62, .62), (.80, -.62, .62)], .03, c); cizgi(Y.ahsap, [(.62, -.42, .40), (.62, -.62, .64), (.62, -1.0, 1.10)], [.034, .03, .016], '#8a6238'); box(Y.ahsap, .50, -.50, .22, .74, -.30, .44, '#6a4a2c'); [cizgi(Y.kumas, [(.62, -1.0, 1.10), (.62, -1.05, .75)], .006, '#e8dcc0')]; tas(Y.tas, (.62, -1.05, .72), (.05, .05, .05), H_('#9a9080'), r, 1, .1)
        for i in range(7): kutuk(Y.ahsap, (-1.25 + (i % 4) * .085 + (i // 4) * .04, -1.2, .05 + (i // 4) * .07), (-1.25 + (i % 4) * .085 + (i // 4) * .04, -.6, .05 + (i // 4) * .07), .04, H_('#6b4a2c'), r, KESIK, 8)
        [tas(Y.tas, (.95 + (i % 3) * .11, -1.18 + (i // 3) * .1, .05), (.05, .05, .05), H_('#b8ab8c'), r, 1, .1) for i in range(6)]
    elif k == 7:   # top dökümhanesi
        a, b, h = .95, .56, .84; beden(7, Y, a, b, h, -.15, .62, 0, kd=.5, n=4, m_=2, w=.14); ust(7, Y, a, b, h, .40, .3, (-.15, .62)); donel(Y.tugla, (.98, .55, 0), [(.40, 0), (.36, .6), (.20, 1.0), (.15, 1.7), (.18, 1.72), (.18, 1.8), (.12, 1.8), (0, 1.7)], H_('#a8543a'), 22); kutu(Y.toprak, (.30, -.10, .05), (.41, .10, .30), H_('#1a0b06'), donz(-1.0), (0, 0, 0)) if 0 else None
        p = np.array([.98, .55 - .38, .16]); tas(Y.toprak, p, (.14, .03, .14), H_('#1a0b06'), r, .7, 0); [tas(Y.ates, p + [r.normal(0, .05), -.03, -.05 + r.rand() * .07], (.025, .02, .025), H_('#ff6416') * (.4 + r.rand()), r, .8) for i in range(26)]
        top_(Y, (-.75, -.62, 0), -1.0, 1.5, '#8a6a34'); top_(Y, (.05, -.72, 0), -1.0, 1.5, '#8a6a34'); [dal(Y.celik, [(.55 + i * .13, -.95, .06 + z), (.95 + i * .13, -.55, .06 + z)], [.055, .038], H_('#8a6a34'), 12) for i, z in ((0, 0), (1, 0), (.5, .1))]; [tas(Y.celik, (-1.2 + (i % 4) * .1, -1.18 + (i // 4 % 2) * .1, .05 + (i // 8) * .08), (.048,) * 3, H_('#2f3236'), r, 1, 0) for i in range(11)]; SERIT_['dokum7'] = [[6, *pks(-1.10, .06, h - .08), *pks(.80, .06, h - .08), *pks(.80, 1.18, h - .08)]]
    else:
        a, b, h = 1.18, .70, {8: .86, 9: .84, 10: .92}[k]; y1 = .54; beden(k, Y, a, b, h, 0, y1, 0, n=0, m_=3, w=.2); y0 = y1 - b; SERIT_[f'dokum{k}'] = [[6, *pks(-a, y0, h - .07), *pks(a, y0, h - .07), *pks(a, y1 + b, h - .07)]]; F = yuzler(a, b, 0, y1)[0]
        if k < 10:
            for i in range(4): x0 = -a + i * a / 2; x1 = x0 + a / 2; Y.boya.ek([(x0, y0, h), (x0, y1 + b, h), (x0, y1 + b, h + .34), (x0, y0, h + .34), (x1, y0, h), (x1, y1 + b, h)], [(3, 2, 5, 4), (0, 3, 4), (1, 5, 2)], H_('#59626b' if k == 8 else '#8d897e')); pen(Y, (1, lambda u, o, z, x0=x0: (x0 + u * .5, y0 - o, z)), .28, h + .05, .16, .13, '#ded4be', '#31414c', 1, 0, 0, 0)
        else: n = 14; P = [(math.cos(t) * b, math.sin(t) * .42) for t in np.linspace(0, math.pi, n)]; Y.boya.ek([(x, y1 + p, h + q) for x in (-a - .03, a + .03) for p, q in P], [(i, i + 1, i + 1 + n, i + n) for i in range(n - 1)] + [tuple(range(n)), tuple(range(n, 2 * n))[::-1]], H_('#dfe4e6')); [cizgi(Y.celik, [(x, y1 + p * 1.01, h + q * 1.01) for p, q in P], .014, '#b4bcc0', 5) for x in np.linspace(-a, a, 7)]
        for u in (.24, .70): kutu(Y.beton if k > 8 else Y.siva, F[1](u - .18, 0, 0), F[1](u + .18, .03, .64), H_('#d5cab2' if k == 8 else '#c9c2ae' if k == 9 else '#c4cace')); kutu(Y.toprak, F[1](u - .155, 0, 0), F[1](u + .155, .038, .58), H_('#15171a')); [kutu(Y.celik, F[1](u - .155, 0, z), F[1](u + .155, .05, z + .07), H_('#7a868c')) for z in (.36, .44, .52)]
        if k == 8: fbaca(Y, -.75, 1.05, 2.0, .10); fbaca(Y, -.2, 1.05, 1.8, .10); top_(Y, (-.55, -.72, 0), -1.1, 1.4, '#30383c'); [sandik(Y, x, -1.0, z, .13) for x, z in ((.55, 0), (.86, 0), (.70, .17))]
        if k == 9: fbaca(Y, -1.0, 1.05, 1.7, .11, '#a8a396', 'beton'); tank(Y, (-.45, -.72, 0), -1.0, 1.0, 1); [sandik(Y, x, -1.05, z, .13, '#6f6a48') for x, z in ((.60, 0), (.92, 0), (.76, .17))]
        if k == 10: tank(Y, (-.45, -.75, 0), -1.0, 1.0, 2); [gunes(Y, x, .22, h + .34, .2, .12) for x in ()]; canak(Y, 1.0, 1.0, h + .3, .16); [donel(Y.boya, (x, -1.05, 0), [(.12, 0), (.12, .42), (0, .46)], H_('#c4684a' if i else '#d3d9dc'), 16) for i, x in enumerate((.60, .92))]
        if k > 8: [box(Y.boya, -1.38 + i * .32, -1.38, .02, -1.22 + i * .32, -1.32, .026, '#e8b83a') for i in range(9)]

# ---------- araçlar: +X'e bakar ----------
def tank(Y, p, yon, s=1., tur=1, tr=0., geri=0., ates=0):
    """tur 1: 1940'lar, 2: 2000'ler. tr: taret açısı, geri: namlu geri tepmesi"""
    R = donz(yon); Rt = donz(yon + tr); m = np.array(p, float); r = Y.r; P = lambda q: m + (np.asarray(q, float) @ R.T) * s; Q = lambda q: m + (np.asarray(q, float) @ Rt.T) * s
    c = H_('#7d7455' if tur == 1 else '#9a8f72'); k2 = H_('#2a2826'); L, B, h = (.40, .25, .17) if tur == 1 else (.46, .27, .16); pr = lambda ag, V, F, cc, f=P: ag.ek(f(V), F, cc)
    def kes(ag, X, y0, y1, cc, f=P): n = len(X); V = [(x, y, z) for y in (y0, y1) for x, z in X]; pr(ag, V, [tuple(range(n)), tuple(range(n, 2 * n))[::-1]] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)], cc, f)
    for sg in (-1, 1):   # palet ve tekerler
        y0, y1 = sorted((sg * B * .60, sg * B)); X = [(-L, .09), (-L * .84, .015), (L * .84, .015), (L, .09), (L * .9, h * .95), (-L * .9, h * .95)]; kes(Y.deri, X, y0, y1, k2)
        for i in range(26): t = i / 26; pr(Y.deri, [(x, y, z) for x in (-L * .86 + t * L * 1.72 - .006, -L * .86 + t * L * 1.72 + .006) for y in (y0 - .004, y1 + .004) for z in (.004, .018)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6)], k2 * 1.8)
        for i in range(6): x = -L * .72 + i * L * .29; donel(Y.boya, P((x, sg * B * 1.01, .072)), [(0, .0), (.045 * s, .0), (.05 * s, -.02 * s)], c * .8, 14, 1, donz(yon) @ don(-sg * math.pi / 2, 0, 0))
        kes(Y.boya, [(-L * .98, h - .004), (L * .98, h - .004), (L * 1.0, h + .02), (-L * .98, h + .02)], y0 - .012, y1 + .012, c * .92)
        if tur == 2: kes(Y.boya, [(-L * .95, .10), (L * .9, .10), (L * .95, h), (-L * .95, h)], sg * B, sg * (B + .015), c)
    kes(Y.boya, [(-L * .90, .06), (L * .85, .06), (L * 1.0, .12), (L * (.72 if tur == 1 else .60), h + .072), (-L * .90, h + .072)], -B * .62, B * .62, c); kes(Y.boya, [(-L * .92, h), (L * .80, h), (L * .62, h + .08), (-L * .92, h + .08)], -B * .98, B * .98, c)
    kes(Y.kumas, [(-L * .60, h + .082), (-L * .44, h + .082), (-L * .44, h + .086), (-L * .60, h + .086)], -B * .98, B * .98, H_('#b8301f')); z = h + .08   # klan kuşağı
    if tur == 1: donel(Y.boya, Q((-.02, 0, z)), np.array([(.0, 0), (.165, 0), (.165, .05), (.14, .11), (.0, .125)]) * s, c * 1.05, 20); donel(Y.boya, Q((-.06, .05, z + .11)), np.array([(.05, 0), (.05, .035), (0, .04)]) * s, c * .9, 12); g0, g1, gr, gz = .13, .56, .020, z + .065
    else: kes(Y.boya, [(-.26, z), (.12, z), (.22, z + .04), (.08, z + .115), (-.26, z + .10)], -.17, .17, c * 1.05, Q); kes(Y.boya, [(-.30, z + .02), (-.26, z + .02), (-.26, z + .09), (-.30, z + .09)], -.14, .14, c * .8, Q); donel(Y.boya, Q((-.08, .07, z + .10)), np.array([(.045, 0), (.045, .03), (0, .035)]) * s, c * .9, 12); dal(Y.celik, [Q((-.08, .07, z + .15)), Q((.08, .07, z + .16))], .010 * s, H_('#24282a'), 6); dal(Y.celik, [Q((-.24, -.12, z + .1)), Q((-.25, -.12, z + .40))], .003 * s, H_('#24282a'), 4); g0, g1, gr, gz = .18, .74, .022, z + .06
    g1 -= geri; dal(Y.boya, [Q((g0 - .04, 0, gz)), Q((g0 + .05, 0, gz))], gr * 2.2 * s, c * .9, 12); dal(Y.boya, [Q((g0, 0, gz)), Q((g1, 0, gz + .008))], gr * s, c * .85, 10); dal(Y.boya, [Q((g1 - .05, 0, gz + .008)), Q((g1, 0, gz + .008))], gr * 1.45 * s, c * .7, 10); [Y.kumas.ek([Q((x, w, gz + gr + .01)) for x, w in ((g0 + .1, -.02), (g0 + .1, .02))] + [Q((x, w, gz + gr + .01)) for x, w in ((g0 + .15, .02), (g0 + .15, -.02))], [(0, 1, 2, 3)], H_('#b8301f'))]
    if ates: alev_(Y, Q((g1, 0, gz)), Rt @ np.array([1., 0, 0]), 1.0 * s)
def alev_(Y, p, d, s=1.):
    """namlu ağzı alevi ve dumanı"""
    r = rs(5); d = np.asarray(d, float); p = np.asarray(p, float)
    for i in range(14): t = r.rand(); q = p + d * (.03 + .24 * t) * s + r.normal(0, .03 * (.3 + t), 3) * s; e = (.030 * (1 - t) + .012) * s; tas(Y.ates, q, (e, e, e), H_('#ffb040' if t < .5 else '#ff7a20'), r, 1, .1)
    for i in range(5): q = p + d * (.12 + .3 * r.rand()) * s + r.normal(0, .06, 3) * s + [0, 0, .03]; e = .045 * s; tas(Y.siva, q, (e, e, e), H_('#d8d2c6'), r, 1, .2)
def arac(tur, k, vur):
    """k: yön 0 (bize doğru) .. 4 (bizden öteye)"""
    Y = Y_(9); a = math.radians(-45 + 45 * k); d = donz(a) @ np.array([1., 0, 0])
    if tur == 'balista': balista(Y, (0, 0, .06), a, 1.25); [dal(Y.ahsap, [donz(a) @ np.array([-.02 + math.cos(t) * .14, y, .14 + math.sin(t) * .14]) for t in np.linspace(0, 6.2832, 18)], .018, H_('#6a4426'), 6) for y in (-.2, .2)]; [dal(Y.ahsap, [donz(a) @ np.array([-.02, y, .14]), donz(a) @ np.array([-.02 + math.cos(t) * .14, y, .14 + math.sin(t) * .14])], .011, H_('#6a4426'), 4) for y in (-.2, .2) for t in np.linspace(0, 6.2832, 7)[:-1]]; dal(Y.ahsap, [donz(a) @ np.array([-.02, y, .14]) for y in (-.22, .22)], .022, H_('#6a4426'), 6); Y.kumas.ek([donz(a) @ np.array([.215, y, z]) for y, z in ((-.13, .36), (.13, .36), (.13, .56), (-.13, .56))], [(0, 1, 2, 3), (3, 2, 1, 0)], H_('#b8301f'))
    elif tur == 'top':
        top_(Y, donz(a) @ np.array([-.05 * vur, 0, 0]), a, 1.55, '#8a6a34'); Y.kumas.ek([donz(a) @ np.array([x, y, .185 + .0]) for x, y in ((-.36, -.05), (-.28, -.07), (-.28, .07), (-.36, .05))], [(0, 1, 2, 3)], H_('#b8301f'))
        if vur: alev_(Y, donz(a) @ np.array([.38, 0, .37]), d, 1.1)
    else: tank(Y, (0, 0, 0), a, 1.12, 1 if tur == 'tank' else 2, geri=.07 * vur, ates=vur)
    Y.bitir()

# ---------- dağlar ----------
def dag(bo, v):
    """bo 0,1,2: 3, 5, 7 karelik kütle; sırtlı, yarlı kaya, tepesi karlı"""
    from mathutils import noise as NZ
    r = rs(300 + bo * 10 + v); R = (1.55, 2.6, 3.6)[bo]; H = (1.5, 2.9, 4.4)[bo]; n = (90, 130, 170)[bo]; of = Vector((v * 17.3 + bo * 5, bo * 9.1, 3.7)); g = np.linspace(-R * 1.08, R * 1.08, n); tp = [(r.uniform(-.22, .22) * R, r.uniform(-.22, .22) * R, 1.)] + [(math.cos(q) * R * .42, math.sin(q) * R * .42, r.uniform(.45, .75)) for q in (r.rand() * 6.28 + np.arange(1 + bo) * 2.1)]
    V, C = [], []; kaya_ = [H_(x) for x in ('#8f8574', '#a59a84', '#766c5e')]; ot = H_('#8b8248'); kar = np.array([.88, .91, .97])
    for x in g:
        for y in g:
            e = max(abs(x), abs(y)) / R; d = math.hypot(x, y) / R; d = .55 * d + .45 * e; h = 0
            for tx, ty, k in tp: q = math.hypot(x - tx, y - ty) / (R * (.95 if k == 1. else .62)); h = max(h, k * max(0, 1 - q) ** 1.15)
            s = NZ.ridged_multi_fractal(Vector((x, y, 0)) * (1.5 / R * 1.4) + of, 1.0, 2.1, 6, 1.0, 2.0) ; t = NZ.fractal(Vector((x, y, 0)) * 2.4 + of, 1., 2., 5); ke = min(1, max(0, (1.02 - d) / .22)); z = H * (h * (.62 + .30 * s) + .05 * t * min(1, h * 4)) * ke; z = max(z, 0) - (.02 if ke <= 0 else 0); V.append((x, y, z)); w = .5 + .5 * NZ.fractal(Vector((x, y, z * 1.4)) * 1.3 + of, 1., 2., 4); w = min(1, max(0, w)); C.append((kaya_[2] * (1 - w) + kaya_[1] * w) * (.62 + .30 * min(1.4, max(0, s))) * (.92 + .16 * r.rand()))
    V = np.array(V); C = np.array(C); Z = V[:, 2].reshape(n, n); gx, gy = np.gradient(Z, g, g); eg = np.hypot(gx, gy).ravel(); zz = V[:, 2]; m = np.clip(np.clip((.95 - eg) * 1.6, 0, 1) * np.clip(1.5 - zz / H * 4.2, 0, 1) + np.clip(1 - zz / .16, 0, 1), 0, 1) * np.clip(.72 + r.normal(0, .12, len(zz)), 0, 1); C = C * (1 - m[:, None]) + ot * m[:, None]
    if bo or KAR[0]: q = np.clip((zz / H - (.52 if not KAR[0] else .12) + r.normal(0, .02, len(zz))) * 9, 0, 1) * np.clip((2.4 - eg) * 1.4, 0, 1); C = C * (1 - q[:, None]) + kar * q[:, None]
    F = [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1) if max(Z[i, j], Z[i + 1, j], Z[i, j + 1], Z[i + 1, j + 1]) > .015]; A = Ag(); A.ek(V, F, C); A.bitir(mal('dag', .95, .9, 5, .22, kar=.5), yumusak=False); Y = Y_(4)
    for i in range((14, 30, 46)[bo]): a = r.rand() * 6.28; e = R * (.86 + .16 * r.rand()); q = .04 + .10 * r.rand() ** 2; kaya(Y.tas, (math.cos(a) * e, math.sin(a) * e, 0), (q, q, q * .8), r, H_(('#8f8574', '#a59a84', '#766c5e')[i % 3]), 12)
    for i in range((3, 8, 14)[bo]):   # eteğinde ardıçlar
        a = r.rand() * 6.28; e = R * (.62 + .3 * r.rand()); x, y = math.cos(a) * e, math.sin(a) * e; i_, j_ = min(n - 1, int((x / (R * 1.08) + 1) / 2 * n)), min(n - 1, int((y / (R * 1.08) + 1) / 2 * n)); z = Z[i_, j_]
        if z / H > .4: continue
        dal(Y.ahsap, [(x, y, z - .05), (x, y, z + .15)], .02, AHSAP, 5); [donel(Y.yaprak, (x, y, z + .06 + q * .13), [(.15 - q * .035, 0), (.02, .2)], H_('#4f6234') * (.8 + .4 * r.rand()), 9) for q in range(3)]
    Y.bitir()

# ---------- kurulum adımları: biten modelin alttan kesilmiş hâli, iskele ve malzeme ----------
def asama(k, n):
    """k ev basamağı, n 1 temel, 2 duvar, 3 çatısız"""
    import evler, bmesh
    if k == 0: evler.ev0(0)
    elif k < 5: getattr(evler, f'ev{k}')(0)
    else: ev(k, 0)
    duv = {0: 1.0, 1: .52, 2: .78, 3: 1.18, 4: 1.2, 5: .64, 6: 1.08, 7: 1.06, 8: 1.16, 9: 1.56, 10: 1.94}[k]; zc = {1: .10 if k else .13, 2: duv * .52, 3: duv - .015}[n]
    for o in list(bpy.data.objects):
        if o.type != 'MESH': continue
        me = o.data; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, zc), plane_no=(0, 0, 1), clear_outer=True); bm.to_mesh(me); bm.free()
        if not len(me.vertices): bpy.data.objects.remove(o)
    Y = Y_(k * 3 + n); r = Y.r; zemin(.98, r, '#9a8258', 60, .02); q = .93
    if k > 4 and (n > 1 or k == 5):   # kesilen kütlenin üstü: döşeme
        a, b, cy = {5: (.81, .51, .26), 6: (.73, .69, 0) if zc < .6 else (.81, .77, 0), 7: (.75, .71, 0) if zc < .5 else (.82, .78, 0), 8: (.71, .71, 0), 9: (.73, .73, 0), 10: (.71, .71, 0)}[k]; c = ('#a9834f', '#9a7443', '#b8925c') if k < 9 else ('#b9b6ac', '#b4b1a6', '#bebbb2'); m = 9
        for i in range(m): box(Y.ahsap if k < 9 else Y.beton, -a, cy - b + 2 * b * i / m, zc - .03, a, cy - b + 2 * b * (i + .97) / m, zc + .006, c[i % 3])
    if n == 1:
        for x, y in ((-q, -q), (q, -q), (q, q), (-q, q)): cizgi(Y.ahsap, [(x, y, 0), (x, y, .24)], .018, AHSAP)
        [cizgi(Y.kumas, [a, b], .005, '#efe4cc', 4) for a, b in (((-q, -q, .2), (q, -q, .2)), ((q, -q, .2), (q, q, .2)))]
    else:   # iskele
        h = min(zc + .22, duv + .25); c = AHSAP2 if k < 9 else H_('#8a959c'); ag = Y.ahsap if k < 9 else Y.celik; R = .018
        for x in np.linspace(-q, q, 4): cizgi(ag, [(x, -q, 0), (x, -q, h)], R, c)
        for y in np.linspace(-q, q, 4)[1:]: cizgi(ag, [(q, y, 0), (q, y, h)], R, c)
        for z in np.arange(.42, h, .42): cizgi(ag, [(-q - .05, -q, z), (q + .05, -q, z)], R, c); cizgi(ag, [(q, -q - .05, z), (q, q + .05, z)], R, c); box(Y.ahsap, -q, -q, z, q * .35, -q + .13, z + .02, '#a9834f'); box(Y.ahsap, q - .13, -q * .2, z, q, q, z + .02, '#a9834f')
        cizgi(ag, [(-q, -q, 0), (-q / 3, -q, h * .9)], R * .8, c); cizgi(ag, [(q, q, 0), (q, q / 3, h * .9)], R * .8, c); merdiven(Y.ahsap, (.32, -1.10, 0), (.32, -q - .02, min(h, .9)), r, 8, .14, (1, 0, 0))
        if n == 3 and k not in (2, 3, 9, 10):   # çatı makasları
            z = duv; H = .5; [cizgi(Y.ahsap, [(x, -.78, z), (x * .6, 0, z + H), (x, .78, z)], .02, '#b58a55') for x in np.linspace(-.72, .72, 6)]; cizgi(Y.ahsap, [(-.44, 0, z + H), (.44, 0, z + H)], .024, '#b58a55')
    p = (-.55, -1.08, 0)   # malzeme yığını
    if n < 3:
        if k < 2: odunluk(Y.ahsap, (.55, -1.05, 0), r, 6, .4, .032)
        elif k < 8: [tas(Y.tas, (p[0] + (i % 3) * .13, p[1], .045 + i // 3 * .085), (.06, .05, .04), H_('#cdbd99' if k != 2 else '#c4935f'), r, .15, .04) for i in range(6)]
        elif k == 8: box(Y.tugla, -.70, -1.14, 0, -.36, -1.0, .2, '#a04a34')
        else: [cuval(Y.kumas, (p[0] + i * .16, p[1], 0), .8, r, '#b9b6ac') for i in range(3)]
    Y.bitir()
