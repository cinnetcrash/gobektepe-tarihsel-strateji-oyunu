"""Bütün görselleri üretir.
  python uret.py ciz bina|kis|birim|dag|dagk|cag9..cag14|cag9k.. [i n]   -> işin i. parçasını (n parçaya bölünmüş) çizer
  python uret.py topla                      -> kırpar, atlaslara dizer, ../../gorsel/*.js yazar"""
import sys, time, glob, base64, io, zlib; from kit import *; from PIL import Image
CIK = os.environ.get('CIKTI', '/tmp/gorsel'); K3 = 3
MEVSIMSIZ = {'ocak', 'ates', 'meat', 'findpinar'}
CAG = {5: ('lejyoner', '*balista'), 6: ('arbaletci', 'sovalye'), 7: ('tufekli', '*top'), 8: ('piyade',), 9: ('*tank',), 10: ('asker', '*tank2')}
def cag_isler(k, kis):   # k: mimari basamak (çağ - 4)
    L = []; A = lambda K, mod, fn, a, w, h, oy, t=1: L.append((K, mod, fn, a, w, h, w / 2, oy, t))
    for v in range(3): A(f'ev{k}{v}', 'donem', 'ev', (k, v), 190, 220, 150)
    for o in (0, 1): A(f'cati{k}' + 'ao'[o], 'donem', 'cati_', (k, o), 170, 220, 160, 0)
    A(f'duvar{k}', 'donem', 'duvar_', (k,), 90, 120, 84); A(f'kapi{k}', 'donem', 'kapi_d', (k,), 90, 130, 90); A(f'kule{k}', 'donem', 'kule_', (k,), 100, 200, 160)
    for y in ('okul', 'dokum', 'ahir'): A(f'{y}{k}', 'donem', 'yapi', (y, k), 260, 240, 150)
    for y in ('degirmen', 'firin', 'sirahane', 'ambar', 'avkampi', 'atolye', 'silahlik'): A(f'{y}{k}', 'donem', 'yapi', (y, k), 190, 220, 150)
    if kis: return [(q[0] + '*', *q[1:]) for q in L]
    for n in (1, 2, 3): A(f'as{k}{n}', 'donem', 'asama', (k, n), 190, 220, 150)
    from insan import N_
    def kisi(g, hl, w, h, oy):
        for a in hl: [A(f'{g}/{a}{i}/{y}', 'insan', 'kisi', (g, a, i, y), w, h, oy, 0) for i in range(N_[a]) for y in range(5)]
        for a in ('dus', 'yat'): [A(f'{g}/{a}0/{y}', 'insan', 'kisi', (g, a, 0, y), 150, 124, 74, 0) for y in (1, 3)]
    if k != 9: [kisi(c + str(min(k, 9)), ('dur', 'yuru', 'kes', 'topla', 'bic', 'zip'), 110, 92, 68) for c in 'ek']
    for g in CAG[k]:
        if g[0] == '*': [A(f'{g[1:]}/{a}/{y}', 'donem', 'arac', (g[1:], y, v), 150, 140, 100) for a, v in (('dur0', 0), ('vur1', 1)) for y in range(5)]
        else: kisi(g, ('dur', 'yuru', 'vur'), 130, 124, 92)
    return L
def dag_isler(kis): return [(f'dag{b}{v}' + '*' * kis, 'donem', 'dag', (b, v), w, h, w / 2, oy, 1) for b, w, h, oy in ((0, 240, 200, 130), (1, 400, 340, 220), (2, 540, 460, 300)) for v in (0, 1, 2)]
def isler(grup):
    if grup.startswith('cag'): return cag_isler(int(grup[3:].rstrip('k')) - 4, grup.endswith('k'))
    if grup.startswith('dag'): return dag_isler(grup.endswith('k'))
    L = []; A = lambda k, mod, fn, a, w, h, oy, t=1: L.append((k, mod, fn, a, w, h, w / 2, oy, t)); kis = grup == 'kis'
    if grup in ('bina', 'kis'):
        for v in range(3):
            A(f'kulube{v}', 'evler', 'ev0', (v,), 160, 150, 105)
            if not kis: [A(f'as{k}{v + 1}', 'donem', 'asama', (k, v + 1), 190, 220, 150) for k in range(5)]
            for k in range(1, 5): A(f'ev{k}{v}', 'evler', f'ev{k}', (v,), 190, 200, 140)
        for k in range(5):
            for o in (0, 1): A(f'cati{k}' + 'ao'[o], 'yapilar', 'cati', (k, o), 170, 220, 160, 0)
        for k, w, h, oy in (('ocak', 160, 110, 62), ('ates', 100, 80, 46), ('stok', 220, 170, 95), ('ambar', 140, 150, 100), ('avkampi', 180, 150, 95), ('atolye', 170, 150, 95), ('silahlik', 170, 150, 95), ('degirmen', 180, 150, 90), ('firin', 180, 140, 85), ('sirahane', 180, 150, 90), ('agil', 210, 170, 100), ('ahir', 210, 190, 115), ('rcadir', 150, 150, 100)): A(k, 'yapilar', k, (), w, h, oy)
        if not kis:
            for n in range(1, 5): A(f'yodun{n}', 'yapilar', 'yodun', (n,), 90, 80, 52); A(f'ytas{n}', 'yapilar', 'ytas', (n,), 90, 80, 52); A(f'ykup{n}', 'yapilar', 'ykup', (n,), 70, 70, 44)
            for n in range(1, 4): A(f'ycak{n}', 'yapilar', 'ycak', (n,), 70, 60, 36)
            for m in range(5):
                for o in range(5):
                    if m + o: A(f'ysilah{m}_{o}', 'yapilar', 'ysilah', (m, o), 90, 100, 66)
        for n in range(1, 7): A(f'erzak{n}', 'yapilar', 'erzak', (n,), 150, 90, 45)
        for v in range(3): A(f'tarla{v}', 'doga', 'tarla', (v,), 150, 110, 62)
        for v in range(5): e = str(v) if v else ''; A('kule' + e, 'yapilar', 'kuleb', (v,), 100, 200, 160); A('duvar' + e, 'yapilar', 'duvarb', (v,), 90, 110, 78); A('kapi' + e, 'yapilar', 'kapib', (v,), 90, 120, 88)
        A('okul4', 'donem', 'yapi', ('okul', 4), 260, 240, 150)
        A('tapwall', 'yapilar', 'tapwall', (), 300, 210, 110)
        from yapilar import KB
        for i, k in enumerate([*KB, 'undefined']): A(f'pil64{k}', 'yapilar', 'pil', (0, i), 110, 150, 120); A(f'pil40{k}', 'yapilar', 'pil', (1, i), 80, 100, 78)
        for se in ((3,) if kis else (0, 1, 2)):
            for k in (0, 1):
                if not (k and se in (0, 3)): A(f'bahce{k}{se}', 'doga', 'bahce', (k, se), 210, 170, 100); A(f'elma{k}{se}', 'doga', 'elma', (k, se), 90, 90, 70)
        for v in range(3):
            for se in ((3,) if kis else (0, 2)): A(f'tree{v}{se}', 'doga', 'tree', (v, 1 if se == 0 else se), 120, 130, 104)
            A(f'stone{v}', 'doga', 'stone', (v,), 90, 80, 50)
            for n in ('ot', 'kamis', 'cakil', 'cali'): A(f'd{n}{v}', 'doga', f'd_{n}', (v,), 70, 70, 48)
        for v in (3, 4): A(f'ardic{v}', 'doga', 'ardic', (v,), 80, 120, 96)
        for v in (0, 1): A(f'bush{v}', 'doga', 'bush', (v,), 60, 60, 40); A(f'wheat{v}', 'doga', 'wheat', (v,), 60, 60, 40); A(f'flint{v}', 'doga', 'flint', (v,), 80, 60, 38)
        A('meat', 'doga', 'meat', (), 60, 50, 30); A('dkutuk0', 'doga', 'd_kutuk', (0,), 70, 60, 38); A('dkafatasi0', 'doga', 'd_kafatasi', (0,), 60, 50, 34)
        for n in ('magara', 'mezar', 'terk', 'pinar', 'obsidyen', 'resim'): A(f'find{n}', 'yapilar', f'f_{n}', (), 140, 120, 80)
        if kis: L = [(k + '*', *q) for k, *q in L if k not in MEVSIMSIZ]
    else:
        from insan import GIY, N_
        for g in GIY:
            if g not in ESKI: continue
            at = GIY[g].get('at'); w, h, oy = (130, 124, 92) if at else (110, 92, 68); hl = ('dur', 'yuru', 'kes', 'topla', 'bic', 'zip') if g in ('e0', 'e1', 'k0', 'k1') else ('dur', 'yuru', 'vur')
            for a in hl:
                for i in range(N_[a]):
                    for k in range(5): A(f'{g}/{a}{i}/{k}', 'insan', 'kisi', (g, a, i, k), w, h, oy, 0)
            for a in ('dus', 'yat'):
                for k in (1, 3): A(f'{g}/{a}0/{k}', 'insan', 'kisi', (g, a, 0, k), 150, 124, 74, 0)
        for t in ('wood', 'stone', 'flint', 'meyve', 'elma', 'ekmek', 'tahil', 'un', 'et', 'balik', 'su', 'sarap'):
            for k in range(5): A(f'yuk/{t}/{k}', 'insan', 'yuk', (t, k), 80, 80, 60, 0)
        for ad, tur, dn, vr in (('kopek0', 'kopek', 0, 1), ('kopek1', 'kopek', 1, 1), ('kurt0', 'kurt', 0, 1), ('ceylan0', 'ceylan', 0, 0), ('okuz0', 'okuz', 0, 1), ('yilki0', 'at', 0, 0), ('yilki1', 'at', 2, 0), ('yilki2', 'at', 4, 0)):
            for k in range(5):
                A(f'{ad}/dur0/{k}', 'hayvan', 'tek', (tur, k, -1, dn), 120, 100, 72, 0); [A(f'{ad}/yuru{i}/{k}', 'hayvan', 'tek', (tur, k, i, dn), 120, 100, 72, 0) for i in range(8)]
                if vr: [A(f'{ad}/vur{i}/{k}', 'hayvan', 'tek', (tur, k, -1, dn, q), 120, 100, 72, 0) for i, q in enumerate((0, 1))]
    return L
ESKI = {'e0', 'e1', 'k0', 'k1', 'mizrak', 'okcu', 'saman', 'savasci', 'demir', 'rmizrak', 'rokcu', 'reis', 'ryikici', 'atli', 'atokcu', 'zirhli', 'ratli'}; KAT = lambda g: 1.5 if g.startswith('dag') else 3
dosya = lambda k: f"{CIK}/{k.replace('/', '-').replace('*', '_k')}"
def ciz(grup, i=0, n=1, yalniz=None):
    import importlib; os.makedirs(CIK, exist_ok=True); t = time.time(); J = isler(grup)[i::n]
    for j, (k, mod, fn, a, w, h, ox, oy, tm) in enumerate(J):
        f = dosya(k)
        if os.path.exists(f + '.json') and not yalniz: continue
        if yalniz and not any(k.startswith(y) for y in yalniz): continue
        K3 = KAT(grup); KAR[0] = int(grup == 'kis' or grup.endswith('k')); sahne(26 if grup == 'birim' else 32); getattr(importlib.import_module(mod), fn)(*a); cek(f + '.png', w, h, ox, oy, K3)
        if tm: temas(f + '_g.png', w, h, ox, oy, K3)
        json.dump([w, h, ox, oy, tm], open(f + '.json', 'w'))
        if j % 20 == 0: print(grup, i, j, len(J), round(time.time() - t), flush=True)
    print('bitti', grup, i, round(time.time() - t), flush=True)
def oku(k, K3=3):
    f = dosya(k); w, h, ox, oy, tm = json.load(open(f + '.json')); m = Image.open(f + '.png').convert('RGBA')
    if tm:
        g = np.asarray(Image.open(f + '_g.png').convert('RGBA').resize(m.size, Image.BICUBIC)).astype(float); a = np.clip(g[..., 3] / 255 * 1.0, 0, .55); h_, w_ = a.shape; ky = np.minimum(np.arange(h_), np.arange(h_)[::-1])[:, None]; kx = np.minimum(np.arange(w_), np.arange(w_)[::-1])[None]; a = np.clip(a - .035, 0, 1) * np.clip(np.minimum(ky, kx) / (12 * K3), 0, 1); a = np.where(a < .008, 0, a); z = np.zeros(g.shape, 'u1'); z[..., 0], z[..., 1], z[..., 2] = 34, 22, 14; z[..., 3] = a * 255; alt = Image.fromarray(z); ana = np.asarray(m); alt.alpha_composite(m); m = alt
    q = np.asarray(m)[..., 3] > 3
    if not q.any(): return None
    y, x = np.where(q.any(1))[0], np.where(q.any(0))[0]; x0, y0, x1, y1 = x[0], y[0], x[-1] + 1, y[-1] + 1; return m.crop((x0, y0, x1, y1)), round(ox * K3 - x0, 1), round(oy * K3 - y0, 1)
def atlas(ad, K, kal=84, W=2048, kat=3):
    R = [(k, oku(k, kat)) for k in K]; R = sorted([(k, r) for k, r in R if r], key=lambda q: -q[1][0].size[1]); say = []; x = y = sh = 0; P = 2; cur = []
    for k, (m, ox, oy) in R:
        w, h = m.size
        if x + w + P > W: x, y, sh = 0, y + sh + P, 0
        if y + h + P > 4096: say.append((cur, y)); cur, x, y, sh = [], 0, 0, 0
        cur.append((k, m, x, y, ox, oy)); x += w + P; sh = max(sh, h)
    say.append((cur, y + sh)); o = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../gorsel'); os.makedirs(o, exist_ok=True); T = 0; J = []
    for cur, H in say:
        A = Image.new('RGBA', (W, H + P)); [A.paste(m, (x, y)) for k, m, x, y, ox, oy in cur]; b = io.BytesIO(); A.save(b, 'WEBP', quality=kal, alpha_quality=88, method=6); J.append('{k:' + json.dumps({k: [int(x), int(y), *m.size, float(ox), float(oy)] + [kat] * (kat != 3) for k, m, x, y, ox, oy in cur}, separators=(',', ':')) + ',im:"data:image/webp;base64,' + base64.b64encode(b.getvalue()).decode() + '"}')
    s = f'(self.GZ=self.GZ||{{}}).{ad}=[' + ',\n'.join(J) + '];\n'; open(f'{o}/{ad}.js', 'w').write(s); print(ad, len(R), 'görsel', len(say), 'atlas', round(len(s) / 1e6, 2), 'MB')
def topla(grp=None):
    if not grp or 'bina' in grp: atlas('bina', [q[0] for q in isler('bina')])
    if not grp or 'kis' in grp: atlas('kis', [q[0] for q in isler('kis')], 78)
    for g in [f'cag{a}{q}' for a in range(9, 15) for q in ('', 'k')] + ['dag', 'dagk']:
        if not grp or g in grp: atlas(g, [q[0] for q in isler(g)], 80, kat=KAT(g))
    if not grp or 'halk' in grp or 'asker' in grp:
        B = [q[0] for q in isler('birim')]; h = [k for k in B if k.split('/')[0] in ('e0', 'e1', 'k0', 'k1', 'yuk', 'saman') or k.split('/')[0][:-1] in ('kopek', 'kurt', 'ceylan', 'okuz', 'yilki')]; atlas('halk', h, 80); atlas('asker', [k for k in B if k not in set(h)], 80)
if __name__ == '__main__':
    if sys.argv[1] == 'ciz': g, *r = sys.argv[2:]; ciz(g, *(int(x) for x in r[:2]), yalniz=r[2:] or None)
    else: topla(sys.argv[2:])
