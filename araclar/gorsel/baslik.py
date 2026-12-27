"""Giriş tablosu: alacakaranlıkta çember. python baslik.py -> ../../gorsel/baslik.webp"""
from kit import *; import yapilar as Y, insan as I, doga as D
from yapilar import KB
def yer(P, ad, *a, x=0, y=0, a_=0, k=1):   # sahneye ekle ve yerine taşı
    on = set(bpy.data.objects); ad(*a); 
    for o in set(bpy.data.objects) - on: o.matrix_world = Matrix.Translation((x, y, 0)) @ Matrix.Rotation(a_, 4, 'Z') @ Matrix.Scale(k, 4) @ o.matrix_world
def kur(W=2400, H=1350, orn=96, yol='/tmp/baslik.png'):
    s = sahne(orn); bpy.context.view_layer.update(); r = rs(5); g = s.objects['gunes']; bpy.data.objects.remove(g)
    # arazi: önde tepe, arkada dağ sırtları
    def zem(x, y): return .10 * np.sin(x * .35 + 1) * np.sin(y * .3) - .012 * np.maximum(0, np.hypot(x, y * .8) - 5) ** 1.6
    n = 220; a = np.linspace(-1, 1, n); X, Yy = np.meshgrid(np.sign(a) * np.abs(a) ** 1.6 * 60, np.sign(a) * np.abs(a) ** 1.6 * 60); Z = zem(X, Yy) + .03 * r.rand(n, n) - .02; V = np.stack([X, Yy, Z], -1).reshape(-1, 3); F = [(i * n + j, i * n + j + 1, (i + 1) * n + j + 1, (i + 1) * n + j) for i in range(n - 1) for j in range(n - 1)]; A = Ag(); A.ek(V, F, hexc('#a57a48') * (.8 + .4 * r.rand(len(V), 1))); A.bitir('toprak', yumusak=True)
    for k, (uz, yk, c) in enumerate(((70, 4.5, '#6a4038'), (110, 11, '#7d4a44'), (170, 22, '#96605a'))):
        x = np.linspace(-uz * 1.6, uz * 1.6, 160); h = yk * (.62 + .22 * np.sin(x / uz * 4 + k * 2) + .10 * np.sin(x / uz * 11 + k) + .05 * np.sin(x / uz * 31)); B = Ag(); m = len(x); B.ek(np.concatenate([np.stack([x, 0 * x + uz, 0 * x - 25], 1), np.stack([x, 0 * x + uz + yk, h - 3], 1)]), [(i, i + 1, m + i + 1, m + i) for i in range(m - 1)], hexc(c)); B.bitir('toprak')
    # otlar
    G = Ag(); q = 26000; P = np.stack([r.normal(0, 7, q), r.uniform(-7.5, 14, q)], 1); P = P[np.hypot(P[:, 0], P[:, 1]) > 3.3]; q = len(P); A0 = np.stack([P[:, 0], P[:, 1], zem(P[:, 0], P[:, 1])], 1); h = .06 + .12 * r.rand(q); serit(G, A0, A0 + np.stack([r.normal(0, .035, q), r.normal(0, .035, q), h], 1), .014, secr(r, [hexc(c) for c in ('#b39350', '#8f7a3e', '#c9ab66', '#77682f')], q), [.7, -.7, .2]); G.bitir('saz')
    # çember: iki büyük taş ortada, on taş çevrede, örgü duvar
    yer(0, Y.tapwall, a_=-.78)
    for i, x in ((0, -.88), (6, .88)): yer(0, Y.pil, 0, i, x=x, y=.25, a_=-.78 + (.12 if x < 0 else -.12), k=1.04)
    for j in range(10):
        a = (j + .5) / 10 * 2 * math.pi; x, y = math.cos(a) * 2.05, math.sin(a) * 2.05
        if y < -1.2 and abs(x) < 1.6: continue
        yer(0, Y.pil, 1, (j + 1) % 12, x=x, y=y, a_=a + .78)
    # insanlar ve dostlar
    for g_, hal, i, x, y, bak, sd in (('saman', 'vur', 1, -.72, -2.75, .2, 1), ('mizrak', 'dur', 0, 1.95, -3.2, 2.5, 1), ('okcu', 'dur', 0, -2.45, -3.3, .6, 2), ('k0', 'dur', 0, .98, -2.7, 2.7, 1), ('e0', 'topla', 1, .55, -3.45, 1.9, 1), ('e1', 'dur', 0, -1.15, -3.5, .7, 3), ('k1', 'dur', 0, 2.75, -2.9, 2.6, 2)):
        yer(0, I.kisi, g_, hal, i, 1, sd, x=x, y=y, a_=bak)   # k=1: +X'e bakar
    import hayvan as HV; yer(0, HV.tek, 'kopek', 1, -1, 0, x=-1.75, y=-3.75, a_=.6)
    yer(0, Y.ates, x=0, y=-3.05)
    for x, y, t in ((-7.5, 6, 0), (8.6, 7, 1), (6.4, 3.5, 2), (-10, 10, 2), (12, 12, 0)): yer(0, D.tree, t, 2, x=x, y=y)
    for x, y, t in ((-5.6, 3.4, 3), (4.9, 6.2, 4)): yer(0, D.ardic, t, x=x, y=y)
    # ışık: batan güneş arkadan sağdan, gökyüzü mor, ateş önde
    def isik(tur, ad, e, renk, konum, **k): d = bpy.data.lights.new(ad, tur); d.energy = e; d.color = renk; [setattr(d, a, b) for a, b in k.items()]; o = bpy.data.objects.new(ad, d); o.location = konum; s.collection.objects.link(o); return o
    o = isik('SUN', 'aksam', 3.0, (1, .46, .20), (0, 0, 0), angle=.03); o.rotation_euler = Vector((-.75, -1.0, -.26)).to_track_quat('-Z', 'Y').to_euler()
    isik('POINT', 'ates', 95, (1, .42, .12), (0, -3.05, .42), shadow_soft_size=.12); isik('AREA', 'dolgu', 60, (.62, .5, .9), (-5, -9, 6), size=9).rotation_euler = Vector((5, 9, -5.5)).to_track_quat('-Z', 'Y').to_euler()
    w = s.world; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear(); out = nt.nodes.new('ShaderNodeOutputWorld'); bg = nt.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value = (.36, .20, .34, 1); bg.inputs[1].default_value = .55; nt.links.new(bg.outputs[0], out.inputs[0])
    c = s.camera; c.data.type = 'PERSP'; c.data.lens = 40; c.data.sensor_width = 36; c.data.clip_end = 900; c.location = (0, -11.4, 2.5); c.rotation_euler = (Vector((0, 0, 1.5)) - c.location).to_track_quat('-Z', 'Y').to_euler()
    q = s.render; q.film_transparent = True; q.resolution_x, q.resolution_y, q.resolution_percentage = W, H, 100; q.pixel_aspect_x = q.pixel_aspect_y = 1; q.filepath = yol; q.image_settings.file_format = 'PNG'; q.image_settings.color_mode = 'RGBA'; bpy.ops.render.render(write_still=True)
    from bpy_extras.object_utils import world_to_camera_view as wc; p = wc(s, c, Vector((0, -3.05, .12))); print('ATES', p.x, 1 - p.y, 'BIRIM', (wc(s, c, Vector((1, -3.05, 0))).x - p.x) * W)
if __name__ == '__main__':
    k = float(sys.argv[1]) if len(sys.argv) > 1 else 1; kur(int(2400 * k), int(1350 * k), int(96 * k) + 16)
    from PIL import Image; Image.open('/tmp/baslik.png').save(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../gorsel/baslik.webp'), quality=84, alpha_quality=80, method=6)
