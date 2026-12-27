"""Zemin ayrıntısı: kendini tekrar eden ot, taş ve çakıl örtüleri (saydam zeminli). python doku.py; python zemin.py [paketle] -> ../../gorsel/zemin.js"""
import io, base64; from kit import *; from doga import kaya, KR; from PIL import Image
C = os.environ.get('CIKTI', '/tmp/gorsel'); P = 5; W, H = 64 * P, 32 * P
def kopya(ag):   # her yöne birer kopya: kenarlar birbirini tutsun
    V, F, C = np.concatenate(ag.v), ag.f, np.concatenate(ag.c); n = Ag()
    for i in range(-2, 3):
        for j in range(-2, 3):
            if abs(i) + abs(j) < 4: n.ek(V + [i * P, j * P, 0], F, C)
    return n
def ot(r, n, h, L, kume=0, w=.013, eg=.45):
    ag = Ag()
    if kume: m = r.rand(kume, 2) * P; X = m[r.randint(0, kume, n)] + r.normal(0, .07, (n, 2))
    else: X = r.rand(n, 2) * P
    A = np.hstack([X, np.zeros((n, 1))]); B = A + np.stack([r.normal(0, h * eg, n), r.normal(0, h * eg, n), h * (.4 + .8 * r.rand(n))], 1); serit(ag, A, B, w, secr(r, [hexc(x) for x in L], n), [.6, -.6, .4]); return ag
def taslar(r, n, a, b, L):
    ag = Ag(); [kaya(ag, (*(r.rand(2) * P), -.01), (q, q * (.7 + .4 * r.rand()), q * .55), r, hexc(L[i % len(L)]), 10) for i, q in enumerate(a + (b - a) * r.rand(n) ** 2.5)]; return ag
def uret():
    for ad, f in dict(
        cim=lambda r: [(ot(r, 5200, .055, ('#6f7a34', '#7f8a3c', '#5c6a2c', '#93924a')), 'saz'), (ot(r, 1500, .10, ('#7c8638', '#99964a', '#66742f'), 46), 'saz'), (taslar(r, 16, .015, .05, KR), 'tas')],
        kuru=lambda r: [(ot(r, 2300, .05, ('#b39a56', '#a08a4a', '#c2aa66', '#8c7e40')), 'saz'), (ot(r, 1100, .10, ('#bda25a', '#a8904c', '#d0b872', '#8f8544'), 34), 'saz'), (taslar(r, 60, .012, .06, KR), 'tas')],
        kaya=lambda r: [(taslar(r, 170, .012, .11, ('#b7aa87', '#a59876', '#c6b996', '#948868')), 'tas'), (ot(r, 420, .07, ('#a8944e', '#8c8644', '#b9a560'), 20), 'saz')],
        cakil=lambda r: [(taslar(r, 520, .015, .075, ('#a39a84', '#8b8270', '#b9ae95', '#75705f', '#9c8f78')), 'tas')]).items():
        s = sahne(48); parca = f(rs(len(ad) * 7))
        for ag, m in parca: kopya(ag).bitir(m)
        y = f'{C}/zemin_{ad}.png'; cek(y, W, H, W / 2, H / 2, 3)
        m = bpy.data.meshes.new('yer'); q = P * 3; m.from_pydata([(-q, -q, 0), (q, -q, 0), (q, q, 0), (-q, q, 0)], [], [(0, 1, 2, 3)]); o = bpy.data.objects.new('yer', m); s.collection.objects.link(o); o.is_shadow_catcher = True; cek(f'{C}/zemin_g.png', W, H, W / 2, H / 2, 3)
        a = np.asarray(Image.open(f'{C}/zemin_g.png').convert('RGBA')).copy(); b = np.asarray(Image.open(y).convert('RGBA')); k = b[..., 3] < 128; a[k, :3] = (30, 20, 10); a[k, 3] = np.clip(a[k, 3].astype(float) * .8, 0, 255); Image.fromarray(a).save(f'{C}/zemin_{ad}_son.png')
def paketle():
    R = [(k, Image.open(f'{C}/{f}.png').convert('RGBA')) for k, f in [*((k, f'zemin_{k}_son') for k in ('cim', 'kuru', 'kaya', 'cakil')), ('alev', 'alev'), ('dalga', 'dalga'), ('benek', 'benek')]]; d = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../gorsel'); os.makedirs(d, exist_ok=True); L = []
    for k, m in R: b = io.BytesIO(); m.save(b, 'WEBP', quality=72 if k in ('cim', 'kuru', 'kaya', 'cakil') else 82, alpha_quality=80, method=6); L.append('{k:' + json.dumps({k: [0, 0, *m.size, 0, 0]}) + ',im:"data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode() + '"}'); print(k, len(b.getvalue()) // 1024, 'KB')
    open(f'{d}/zemin.js', 'w').write('(self.GZ=self.GZ||{}).zemin=[' + ',\n'.join(L) + '];\n')
if sys.argv[1:] != ['paketle']: uret()
paketle()
