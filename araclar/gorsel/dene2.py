import sys, time; from kit import *; import importlib; from PIL import Image
O = os.environ.get('CIKTI', '/tmp'); w, h = int(sys.argv[1]), int(sys.argv[2]); L = []; kat = float(os.environ.get('KATI', 2))
for a in sys.argv[3:]:
    mod, n, *v = a.split(':'); KAR[0] = int(n.endswith('*')); n = n.rstrip('*'); t = time.time(); sahne(24); getattr(importlib.import_module(mod), n)(*map(int, v)); f = f"{O}/t{len(L)}.png"; t1 = time.time(); cek(f, w, h, w / 2, h * .72, kat); L.append(Image.open(f)); print(a, round(t1 - t, 1), round(time.time() - t1, 1), file=sys.stderr, flush=True)
c = min(len(L), int(os.environ.get('SUTUN', 6))); W, H = L[0].size; o = Image.new('RGBA', (W * c, H * -(-len(L) // c)), (150, 140, 88, 255)); [o.alpha_composite(m, (i % c * W, i // c * H)) for i, m in enumerate(L)]; o.convert('RGB').save(f'{O}/toplu.png')
