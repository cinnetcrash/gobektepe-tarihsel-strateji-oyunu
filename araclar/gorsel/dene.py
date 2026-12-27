import sys, time; from kit import *; import importlib
mod, ad = sys.argv[1], sys.argv[2:]; m = importlib.import_module(mod); O = os.environ.get('CIKTI', '/tmp')
for a in ad:
    n, *v = a.split(':'); kis = n.endswith('*'); n = n.rstrip('*'); KAR[0] = int(kis); t = time.time(); sahne(24); getattr(m, n)(*map(int, v)); t1 = time.time(); cek(f"{O}/{a.replace(':','_').replace('*','k')}.png", 190, 200, 95, 140, 2); print(a, round(t1 - t, 1), round(time.time() - t1, 1), flush=True)
