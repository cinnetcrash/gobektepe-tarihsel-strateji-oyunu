"""Taş Tepeler görsel atölyesi: modelleri kurar, oyunun açısıyla (2:1 izometrik) resimler.
Gerekenler: Python 3.13, bpy, numpy, pillow. Ölçü birimi: 1 = bir harita karesi.
Oyun x -> Blender X, oyun y -> Blender -Y. Işık sol üstten gelir."""
import bpy, math, os, sys, json, numpy as np
from mathutils import Matrix, Vector

PX = 32 * math.sqrt(2)      # bir karenin piksel ölçüsü
KAT = 3                     # görseller oyundaki boyun üç katı çizilir
rs = np.random.RandomState

# ---------- sahne ----------
def sahne(ornek=40, gunes=4.3, gok=.62):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; r = s.render; r.engine = 'CYCLES'; c = s.cycles
    c.samples = ornek; c.use_denoising = True; c.max_bounces = 5; c.diffuse_bounces = 3; c.glossy_bounces = 2; c.transparent_max_bounces = 8
    c.use_adaptive_sampling = True; c.adaptive_threshold = .02
    r.film_transparent = True; r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGBA'; r.use_persistent_data = False
    if os.environ.get('TEK'): r.threads_mode = 'FIXED'; r.threads = 1
    s.view_settings.view_transform = 'Standard'; s.view_settings.look = 'None'
    w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True
    b = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value = (.66, .74, .90, 1); b.inputs[1].default_value = gok
    if not w.node_tree.nodes.get('World Output'):
        o = w.node_tree.nodes.new('ShaderNodeOutputWorld'); w.node_tree.links.new(b.outputs[0], o.inputs[0])
    L = bpy.data.lights.new('gunes', 'SUN'); L.energy = gunes; L.angle = math.radians(2.5); L.color = (1, .90, .74)
    o = bpy.data.objects.new('gunes', L); s.collection.objects.link(o)
    # ekranda soldan, biraz önden ve yukarıdan
    o.rotation_euler = Vector((.42, 1.0, -1.0)).to_track_quat('-Z', 'Y').to_euler()
    cam = bpy.data.cameras.new('k'); cam.type = 'ORTHO'; cam.clip_end = 200; k = bpy.data.objects.new('k', cam); s.collection.objects.link(k); s.camera = k
    k.rotation_euler = (math.radians(60), 0, math.radians(45)); _M.clear()
    return s

def temas(yol, w, h, ox, oy, kat):
    """yalnız gökyüzü ışığıyla yere düşen yumuşak temas gölgesi"""
    s = bpy.context.scene; m = bpy.data.meshes.new('yer'); q = 12; m.from_pydata([(-q, -q, 0), (q, -q, 0), (q, q, 0), (-q, q, 0)], [], [(0, 1, 2, 3)]); o = bpy.data.objects.new('yer', m); s.collection.objects.link(o); o.is_shadow_catcher = True
    s.objects['gunes'].hide_render = True; e = s.cycles.samples; s.cycles.samples = 24; cek(yol, w, h, ox, oy, 1); s.cycles.samples = e; s.objects['gunes'].hide_render = False; bpy.data.objects.remove(o)

def cek(yol, w, h, ox, oy, kat=KAT):
    """w,h oyun pikseli; (ox,oy) dünya başlangıcının resimdeki yeri"""
    s = bpy.context.scene; s.render.resolution_x = round(w * kat); s.render.resolution_y = round(h * kat); s.render.resolution_percentage = 100
    k = s.camera; k.data.ortho_scale = max(w, h) / PX
    R = k.rotation_euler.to_matrix(); r, u, z = R.col[0], R.col[1], R.col[2]
    k.location = r * (-(ox - w / 2) / PX) + u * ((oy - h / 2) / PX) + z * 40
    s.render.filepath = yol; bpy.ops.render.render(write_still=True)

# ---------- malzeme ----------
_M = {}
KAR = [0]
def mal(ad, puruz=.9, kabart=.25, olcek=9., leke=.35, uzat=None, parlak=0., metal=0., isik=0., kar=1., ince=0., tugla=0.):
    """Köşe rengini (Col) gürültüyle lekeleyen, pürüzlü yüzey. uzat: doku yönü (x,y,z çarpanı)"""
    key = (ad, KAR[0])
    if key in _M: return _M[key]
    m = bpy.data.materials.new(ad); m.use_nodes = True; T = m.node_tree; n, l = T.nodes, T.links; n.clear()
    N = lambda t, **k: (lambda q: ([setattr(q, a, b) for a, b in k.items()], q)[1])(n.new(t))
    out = N('ShaderNodeOutputMaterial'); p = N('ShaderNodeBsdfPrincipled'); l.new(p.outputs[0], out.inputs[0])
    p.inputs['Roughness'].default_value = puruz; p.inputs['Metallic'].default_value = metal
    if 'Specular IOR Level' in p.inputs: p.inputs['Specular IOR Level'].default_value = .5 if (parlak or metal) else .12
    at = N('ShaderNodeAttribute', attribute_name='Col'); tc = N('ShaderNodeTexCoord'); mp = N('ShaderNodeMapping'); l.new(tc.outputs['Object'], mp.inputs[0])
    if uzat: mp.inputs['Scale'].default_value = uzat
    a = N('ShaderNodeTexNoise'); a.inputs['Scale'].default_value = olcek; a.inputs['Detail'].default_value = 6; a.inputs['Roughness'].default_value = .62; l.new(mp.outputs[0], a.inputs['Vector'])
    b = N('ShaderNodeTexNoise'); b.inputs['Scale'].default_value = olcek * .22; b.inputs['Detail'].default_value = 3; l.new(tc.outputs['Object'], b.inputs['Vector'])
    ad_ = N('ShaderNodeMath', operation='ADD'); l.new(a.outputs[0], ad_.inputs[0]); l.new(b.outputs[0], ad_.inputs[1])
    mr = N('ShaderNodeMapRange'); mr.inputs[1].default_value = .62; mr.inputs[2].default_value = 1.38; mr.inputs[3].default_value = 1 - leke; mr.inputs[4].default_value = 1 + leke * .8; l.new(ad_.outputs[0], mr.inputs[0])
    vm = N('ShaderNodeVectorMath', operation='SCALE'); l.new(at.outputs['Color'], vm.inputs[0]); l.new(mr.outputs[0], vm.inputs['Scale']); renk = vm.outputs[0]
    if tugla:   # duvar yüzünde tuğla sırası: (x+y, z)
        sp = N('ShaderNodeSeparateXYZ'); l.new(tc.outputs['Object'], sp.inputs[0]); to = N('ShaderNodeMath', operation='ADD'); l.new(sp.outputs[0], to.inputs[0]); l.new(sp.outputs[1], to.inputs[1]); cb = N('ShaderNodeCombineXYZ'); l.new(to.outputs[0], cb.inputs[0]); l.new(sp.outputs[2], cb.inputs[1])
        br = N('ShaderNodeTexBrick'); br.inputs['Color1'].default_value = (1.1, 1.05, 1.05, 1); br.inputs['Color2'].default_value = (.72, .68, .66, 1); br.inputs['Mortar'].default_value = (1.5, 1.9, 2.1, 1); br.inputs['Scale'].default_value = tugla; br.inputs['Mortar Size'].default_value = .035; br.inputs['Brick Width'].default_value = .62; br.inputs['Row Height'].default_value = .27; l.new(cb.outputs[0], br.inputs['Vector'])
        cx = N('ShaderNodeVectorMath', operation='MULTIPLY'); l.new(renk, cx.inputs[0]); l.new(br.outputs['Color'], cx.inputs[1]); renk = cx.outputs[0]
    if KAR[0] and kar:
        g = N('ShaderNodeNewGeometry'); sx = N('ShaderNodeSeparateXYZ'); l.new(g.outputs['Normal'], sx.inputs[0]); q = N('ShaderNodeMath', operation='ADD'); q.inputs[1].default_value = 0
        nz = N('ShaderNodeMath', operation='MULTIPLY'); nz.inputs[1].default_value = .5; l.new(b.outputs[0], nz.inputs[0]); l.new(sx.outputs[2], q.inputs[0]); l.new(nz.outputs[0], q.inputs[1])
        k = N('ShaderNodeMapRange'); k.inputs[1].default_value = .62 / kar; k.inputs[2].default_value = .82 / kar; l.new(q.outputs[0], k.inputs[0])
        mx = N('ShaderNodeMix', data_type='RGBA'); l.new(k.outputs[0], mx.inputs[0]); l.new(renk, mx.inputs[6]); mx.inputs[7].default_value = (.86, .90, .97, 1); renk = mx.outputs[2]
    l.new(renk, p.inputs['Base Color'])
    if isik: l.new(at.outputs['Color'], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = isik
    if kabart:
        bm = N('ShaderNodeBump'); bm.inputs['Strength'].default_value = min(1, kabart); bm.inputs['Distance'].default_value = .02 * max(1, kabart); l.new(a.outputs[0], bm.inputs['Height']); l.new(bm.outputs[0], p.inputs['Normal'])
    _M[key] = m; return m

M = dict(
    tas=lambda: mal('tas', .92, .55, 11, .30), kerpic=lambda: mal('kerpic', .97, .45, 8, .22), saz=lambda: mal('saz', .85, .1, 5, .22),
    ahsap=lambda: mal('ahsap', .85, .5, 10, .4, uzat=(3, 3, .5)), deri=lambda: mal('deri', .8, .3, 6, .3), comlek=lambda: mal('comlek', .6, .12, 9, .22, parlak=1),
    toprak=lambda: mal('toprak', 1, .8, 6, .35), yaprak=lambda: mal('yaprak', .7, 0, 4, .3, parlak=1), kumas=lambda: mal('kumas', .9, .2, 14, .18), metal=lambda: mal('metal', .32, .1, 9, .15, metal=1, kar=0),
    cakmak=lambda: mal('cakmak', .28, .25, 6, .3, parlak=1), ates=lambda: mal('ates', .9, 0, 3, .3, isik=5, kar=0), kiremit=lambda: mal('kiremit', .85, .3, 10, .28), ten=lambda: mal('ten', .62, .05, 6, .07, parlak=1, kar=0),
    et=lambda: mal('et', .5, .1, 7, .3, parlak=1, kar=0), kil=lambda: mal('kil', .75, .35, 16, .16, kar=0),
    tugla=lambda: mal('tugla', .92, .3, 12, .22, tugla=5.2), siva=lambda: mal('siva', .95, .2, 9, .10), beton=lambda: mal('beton', .93, .3, 13, .14), kursun=lambda: mal('kursun', .42, .15, 9, .2, metal=.55, parlak=1), celik=lambda: mal('celik', .3, .05, 7, .12, metal=.7, parlak=1),
    boya=lambda: mal('boya', .45, .04, 6, .08, parlak=1), cam=lambda: mal('cam', .08, 0, 4, .12, metal=.35, parlak=1, kar=0), lamba=lambda: mal('lamba', .5, 0, 3, .05, isik=1.6, kar=0))

def hexc(h):
    h = h.lstrip('#'); v = np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]); return np.where(v <= .04045, v / 12.92, ((v + .055) / 1.055) ** 2.4)

# ---------- ağ biriktirici ----------
class Ag:
    """Parçaları tek ağda toplar; her parça kendi rengini taşır."""
    def __init__(s): s.v, s.f, s.c, s.n = [], [], [], 0
    def ek(s, V, F, renk):
        V = np.asarray(V, float); c = np.broadcast_to(np.asarray(renk, float), (len(V), 3)); s.v.append(V); s.c.append(c); s.f += [tuple(i + s.n for i in f) for f in F]; s.n += len(V)
    def bitir(s, malz, ad='o', yumusak=False, alt=0):
        if not s.n: return None
        m = bpy.data.meshes.new(ad); m.from_pydata(np.concatenate(s.v).tolist(), [], s.f); m.update()
        a = m.color_attributes.new('Col', 'FLOAT_COLOR', 'POINT'); c = np.concatenate(s.c); a.data.foreach_set('color', np.hstack([c, np.ones((len(c), 1))]).ravel().astype('f'))
        if yumusak: m.polygons.foreach_set('use_smooth', [True] * len(m.polygons))
        m.materials.append(M[malz]() if isinstance(malz, str) else malz); o = bpy.data.objects.new(ad, m); bpy.context.scene.collection.objects.link(o)
        if alt: d = o.modifiers.new('s', 'SUBSURF'); d.levels = d.render_levels = alt
        return o

def _kutu(n=3):
    """yuvarlatılmış bölünmüş küp"""
    g = np.linspace(-1, 1, n + 1); V, F, ix = [], [], {}
    def P(p):
        k = tuple(np.round(p, 5));
        if k not in ix: ix[k] = len(V); V.append(k)
        return ix[k]
    for a in range(3):
        for sg in (-1, 1):
            for i in range(n):
                for j in range(n):
                    q = []
                    for (di, dj) in ((0, 0), (1, 0), (1, 1), (0, 1)):
                        p = [0, 0, 0]; p[a] = sg; p[(a + 1) % 3] = g[i + di]; p[(a + 2) % 3] = g[j + dj]; q.append(P(p))
                    F.append(q if sg > 0 else q[::-1])
    return np.array(V, float), F
KV, KF = _kutu(3); KV2, KF2 = _kutu(6)
def donz(a): c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
def don(rx=0, ry=0, rz=0): return np.array(Matrix.Rotation(rz, 3, 'Z') @ Matrix.Rotation(ry, 3, 'Y') @ Matrix.Rotation(rx, 3, 'X'))

def tas(ag, p, ol, renk, r, yuv=.35, boz=.12, R=None, ince=False):
    """yontulmuş ya da toplama taş: ol = yarı ölçüler"""
    V, F = (KV2, KF2) if ince else (KV, KF); n = V / np.linalg.norm(V, axis=1, keepdims=True); V = V * (1 - yuv) + n * yuv * 1.25
    f = r.rand(3, 3) * 5; ph = r.rand(3) * 6; V = V * (1 + boz * np.sin(V @ f.T + ph).sum(1, keepdims=True) * .6); V = V * np.asarray(ol)
    if R is not None: V = V @ np.asarray(R).T
    ag.ek(V + np.asarray(p), F, np.asarray(renk) * (1 + (r.rand() - .5) * .34) * (1 + (r.rand(3) - .5) * .06))

def kutu(ag, p0, p1, renk, R=None, m=(0, 0, 0)):
    a, b = np.minimum(p0, p1), np.maximum(p0, p1); V = np.array([[x, y, z] for x in (a[0], b[0]) for y in (a[1], b[1]) for z in (a[2], b[2])], float)
    if R is not None: V = (V - m) @ np.asarray(R).T + m
    ag.ek(V, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], renk)

def dal(ag, P, R, renk, n=8, egri=0, r=None):
    """noktalar boyunca kalınlığı değişen çubuk (kütük, direk, dal, ip)"""
    P = np.asarray(P, float); R = np.broadcast_to(np.asarray(R, float), (len(P),)); V, F = [], []
    d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1, keepdims=True) + 1e-9; u = np.cross(d[0], [0, 0, 1.]);
    if np.linalg.norm(u) < .1: u = np.cross(d[0], [1., 0, 0])
    for i in range(len(P)):
        u = u - d[i] * (u @ d[i]); u /= np.linalg.norm(u) + 1e-9; w = np.cross(d[i], u)
        for k in range(n): a = k / n * 2 * math.pi; q = 1 + (egri * (r.rand() - .5) if r is not None else 0); V.append(P[i] + (u * math.cos(a) + w * math.sin(a)) * R[i] * q)
    for i in range(len(P) - 1):
        for k in range(n): F.append((i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k))
    F.append(tuple(range(n))[::-1]); F.append(tuple((len(P) - 1) * n + k for k in range(n))); ag.ek(V, F, renk)

def kutuk(ag, a, b, R, renk, r, uc=None, n=10):
    """kabuklu kütük; uçlarında açık renk kesik"""
    a, b = np.asarray(a, float), np.asarray(b, float); m = (a + b) / 2 + (r.rand(3) - .5) * R * .5; dal(ag, [a, m, b], [R * 1.04, R, R * .94], np.asarray(renk) * (1 + (r.rand() - .5) * .35), n, .16, r)
    if uc is not None:
        d = (b - a) / np.linalg.norm(b - a)
        for p, s in ((a, -1), (b, 1)): dal(ag, [p + d * s * .001, p + d * s * R * .12], [R * .9, R * .86], np.asarray(uc) * (1 + (r.rand() - .5) * .2), n)

def donel(ag, p, prof, renk, n=20, ol=1., R=None):
    """döner gövde: prof = [(yarıçap, z)...]"""
    V = np.array([[q * math.cos(k / n * 2 * math.pi), q * math.sin(k / n * 2 * math.pi), z] for q, z in prof for k in range(n)]) * ol
    if R is not None: V = V @ np.asarray(R).T
    F = [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(len(prof) - 1) for k in range(n)]; ag.ek(V + np.asarray(p), F, renk)

def serit(ag, A, B, w, renk, yon=None):
    """çok sayıda ince sap: A'dan B'ye; w genişlik. Orta noktası hafif dışa kabarık"""
    A, B = np.asarray(A, float), np.asarray(B, float); n = len(A); d = B - A; e = np.cross(d, yon if yon is not None else [.57, -.57, .6]); e /= np.linalg.norm(e, axis=1, keepdims=True) + 1e-9
    e = e * (np.asarray(w).reshape(-1, 1) if np.ndim(w) else w) / 2; V = np.stack([A - e, A + e, B + e * .55, B - e * .55], 1).reshape(-1, 3); c = np.repeat(np.broadcast_to(renk, (n, 3)), 4, 0); ag.ek(V, [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(n)], c)

SAZR = [hexc(x) for x in ('#d6b36a', '#c09a52', '#e2c583', '#a9823f', '#8f6a34')]
def secr(r, L, n): L = np.asarray(L); return L[r.randint(0, len(L), n)] * (1 + (r.rand(n, 1) - .5) * .3)

def saz_yuzey(P, r, kat=7, sik=150, boy=.3, w=.02, L=SAZR, uc=.05):
    """P(u,v)->nokta, v=0 saçak v=1 tepe: üst üste binen saz katları"""
    ag = Ag()
    for k in range(kat):
        v1 = (k + .0) / kat; n = sik; u = (np.arange(n) + r.rand(n)) / n; v = v1 + r.rand(n) * .07; A = np.array([P(a, min(1, b + boy)) for a, b in zip(u, v)]); B = np.array([P(a + (q - .5) * .012, b - s * uc) for a, b, q, s in zip(u, v, r.rand(n), r.rand(n))])
        no = np.array([P(a, min(1, b + .02)) for a, b in zip(u, v)]); no = no - no.mean(0); no[:, 2] = np.abs(no[:, 2]) * .2 + .3; no /= np.linalg.norm(no, axis=1, keepdims=True)
        serit(ag, A + no * .012, B + no * (.03 + .03 * r.rand(n, 1)), w * (.7 + r.rand(n) * .7), secr(r, L, n) * (.72 + .28 * r.rand(n, 1)), yon=no.mean(0) * 0 + [.5, -.5, .7])
    return ag.bitir('saz', 'saz')

def orgu(ag, a, b, h, kal, r, tasb=.16, tash=.085, L=('#cdbf9e', '#bdae8b', '#ddd1b3', '#a99b7a'), delik=(), z0=0, duz=.3, boz=.1, dis=.35):
    """a'dan b'ye taş duvar; delik = [(t0,t1,z0,z1)] boşluklar"""
    a, b = np.array([*a, 0.]), np.array([*b, 0.]); d = b - a; U = np.linalg.norm(d); d /= U; ang = math.atan2(d[1], d[0]); L = [hexc(x) for x in L]; R = donz(ang); z = z0; k = 0
    while z < z0 + h - .01:
        hh = min(tash * (.8 + r.rand() * .5), z0 + h - z); t = -tasb * r.rand() * .5 if k % 2 else 0
        while t < U:
            w = tasb * (.6 + r.rand() * .9); w = min(w, U - t) if t > 0 else w
            if w < .03: break
            m = t + w / 2; zc = z + hh / 2
            if not any(p <= m / U <= q and s <= zc - z0 <= e for p, q, s, e in delik): tas(ag, a + d * m + [0, 0, zc], (w / 2 * .97, kal / 2 * (1 + r.rand() * .1), hh / 2 * .97), L[r.randint(len(L))], r, duz, boz, R)
            t += w
        z += hh; k += 1

def halka(ag, R, h, r, tasb=.17, tash=.09, L=('#cdbf9e', '#bdae8b', '#ddd1b3', '#a99b7a'), bos=(), kal=.12, z0=0, duz=.4, p=(0, 0)):
    """yuvarlak taş duvar; bos = [(açı0,açı1,yükseklik)]"""
    L = [hexc(x) for x in L]; z = z0; k = 0
    while z < z0 + h - .01:
        hh = tash * (.85 + r.rand() * .4); n = int(2 * math.pi * R / tasb)
        for i in range(n):
            a = (i + (k % 2) * .5 + r.rand() * .15) / n * 2 * math.pi
            if any(p0 <= a <= p1 and z - z0 < q for p0, p1, q in bos): continue
            tas(ag, (p[0] + math.cos(a) * R, p[1] + math.sin(a) * R, z + hh / 2), (kal / 2 * (1 + r.rand() * .3), math.pi * R / n * .98, hh / 2 * .98), L[r.randint(len(L))], r, duz, .12, donz(a))
        z += hh; k += 1

def duvar(ag, a, b, h, kal, renk, r, z0=0, delik=(), bol=.09):
    """sıvalı duvar: yüzü hafif dalgalı, delikli ızgara (kapı, pencere)"""
    a, b = np.array([*a, 0.]), np.array([*b, 0.]); d = b - a; U = np.linalg.norm(d); d /= U; n = np.array([d[1], -d[0], 0]); xs = sorted({0., 1., *[q for t in delik for q in t[:2]], *np.linspace(0, 1, max(2, int(U / bol)))}); zs = sorted({0., h, *[q for t in delik for q in t[2:]], *np.linspace(0, h, max(2, int(h / bol)))})
    ic = lambda x, z: any(p < x < q and s < z < e for p, q, s, e in delik); ph = r.rand(4) * 6; V, F = [], []; W = len(zs)
    for s in (1, -1):
        for x in xs:
            for z in zs: g = .012 * (math.sin(x * U * 5 + ph[0]) * math.sin(z * 6 + ph[1]) + .5 * math.sin(x * U * 13 + z * 9 + ph[2])); V.append(a + d * x * U + n * s * (kal / 2 + g) + [0, 0, z0 + z])
    K = len(xs) * W
    for i in range(len(xs) - 1):
        for j in range(W - 1):
            if ic((xs[i] + xs[i + 1]) / 2, (zs[j] + zs[j + 1]) / 2): continue
            q = [i * W + j, (i + 1) * W + j, (i + 1) * W + j + 1, i * W + j + 1]; F.append(q); F.append([k + K for k in q][::-1])
    for t0, t1, s, e in [(0, 1, 0, h), *delik]:   # kalınlık yüzeyleri
        P = [a + d * t * U + [0, 0, z0 + z] for t, z in ((t0, s), (t1, s), (t1, e), (t0, e))]; k = len(V)
        for q in P: V += [q + n * kal / 2, q - n * kal / 2]
        for i in range(4): j = (i + 1) % 4; F.append([k + i * 2, k + j * 2, k + j * 2 + 1, k + i * 2 + 1])
    ag.ek(V, F, renk)

AHSAP = hexc('#6e4b2a'); AHSAP2 = hexc('#8a6238'); KESIK = hexc('#c79a62'); KIREC = hexc('#d8ccac'); KERP = hexc('#c79a68'); SIVA = hexc('#dcc49c')

# ---------- eşyalar ----------
def kup(ag, p, s=1., renk='#a9552f', r=None):
    c = hexc(renk); donel(ag, p, [(0, 0), (.055, 0), (.095, .045), (.115, .11), (.10, .17), (.06, .21), (.05, .23), (.066, .25), (.055, .25), (.04, .225), (0, .2)], c * (1 + ((r.rand() if r is not None else .5) - .5) * .2), 18, s)
    donel(ag, p, [(.1165, .105), (.1175, .115), (.1165, .125)], hexc('#e8d3a4'), 18, s); donel(ag, p, [(.0, .222), (.042, .222)], hexc('#20100a'), 14, s)
def cuval(ag, p, s=1., r=None, renk='#c3a472'):
    r = r or rs(1); c = hexc(renk); donel(ag, p, [(0, 0), (.09, 0), (.115, .05), (.11, .12), (.075, .175), (.028, .2), (.022, .212), (.045, .245), (.03, .25), (0, .235)], c * (1 + (r.rand() - .5) * .25), 14, s, don(r.rand() * .2 - .1, r.rand() * .2 - .1, r.rand() * 6)); donel(ag, p, [(.03, .198), (.034, .206), (.03, .214)], hexc('#5b3a1c'), 10, s)
def sepet(ag, p, s=1., dolu=None, r=None, R=.13, h=.12):
    r = r or rs(2); p = np.asarray(p, float); L = [hexc(x) for x in ('#b58a4e', '#98703a', '#c9a062')]; n = 26
    for k in range(6):
        z = h * s * (k + .5) / 6; q = R * s * (.82 + .2 * k / 6)
        for i in range(n): a = i / n * 2 * math.pi; tas(ag, p + [math.cos(a) * q * (1 + (.03 if (i + k) % 2 else -.02)), math.sin(a) * q * (1 + (.03 if (i + k) % 2 else -.02)), z], (.008 * s, math.pi * q / n * 1.1, h * s / 11), L[(i + k) % 2], r, .5, 0, donz(a))
    donel(ag, p, [(R * s * 1.0, h * s), (R * s * 1.06, h * s * 1.03), (R * s * .98, h * s * 1.08)], L[1], 22); donel(ag, p, [(0, h * s * .75), (R * s * .95, h * s * .75)], hexc('#2b1a0e'), 16)
    if dolu:
        for i in range(int(26 * s)): e = math.sqrt(r.rand()) * R * s * .82; a = r.rand() * 6.3; q = dolu[1] * s; tas(ag, p + [math.cos(a) * e, math.sin(a) * e, h * s * .8 + (R * s - e) * .45 + r.rand() * q], (q, q, q * .95), hexc(dolu[0][i % len(dolu[0])]), r, 1, .03)
def kapi_(ag, ic, a, b, h, r, perde=None, kal=.05):
    """a-b arasında ahşap çerçeveli kapı; içi karanlık"""
    a, b = np.array([*a, 0.]), np.array([*b, 0.]); up = np.array([0, 0, h]); dal(ag, [a, a + up * 1.04], kal * .6, AHSAP, 7, .1, r); dal(ag, [b, b + up * 1.04], kal * .6, AHSAP, 7, .1, r); d = (b - a) / np.linalg.norm(b - a); dal(ag, [a - d * .07 + up, b + d * .07 + up], kal * .75, AHSAP * .9, 7, .1, r)
def merdiven(ag, a, b, r, n=8, w=.13, yon=(0, 1, 0)):
    a, b = np.asarray(a, float), np.asarray(b, float); y = np.asarray(yon, float) * w / 2
    for s in (-1, 1): dal(ag, [a + y * s, (a + b) / 2 + y * s, b + y * s], .017, AHSAP2, 6, .15, r)
    for i in range(1, n): q = a + (b - a) * i / n; dal(ag, [q - y * 1.15, q + y * 1.15], .012, AHSAP2 * 1.15, 5, .1, r)
def odunluk(ag, p, r, n=9, u=.34, R=.032, yon=0.):
    k = 0; s = int(math.ceil((math.sqrt(8 * n + 1) - 1) / 2)); D = donz(yon)
    for j in range(s):
        for i in range(s - j):
            if k >= n: return
            y = (i - (s - j - 1) / 2) * R * 2.05; z = R + j * R * 1.78; e = r.rand() * .04; kutuk(ag, np.asarray(p) + D @ [-u / 2 + e, y, z], np.asarray(p) + D @ [u / 2 + e, y, z], R * (.9 + r.rand() * .2), hexc('#5b4028'), r, KESIK); k += 1
def deri_ger(ag, a, b, h, r, renk='#a87446'):
    """iki kazık arasında gerili post"""
    a, b = np.array([*a, 0.]), np.array([*b, 0.]); d = b - a; up = np.array([0, 0, 1.])
    for q in (a, b): dal(ag, [q, q + up * h], .016, AHSAP, 6, .1, r)
    dal(ag, [a + up * h * .95 - d * .08, b + up * h * .95 + d * .08], .013, AHSAP, 6, .1, r); dal(ag, [a + up * h * .15, b + up * h * .15], .011, AHSAP, 6, .1, r)
    sek = [(.12, .93), (.3, .8), (.5, .86), (.7, .8), (.88, .93), (.8, .6), (.84, .38), (.95, .18), (.72, .26), (.5, .17), (.28, .26), (.05, .18), (.16, .38), (.2, .6)]; n = np.cross(d, up); n /= np.linalg.norm(n); ag.ek([a + d * u + up * h * v + n * .012 for u, v in [(.5, .55)] + sek], [(0, i + 1, (i + 1) % len(sek) + 1) for i in range(len(sek))], hexc(renk))
