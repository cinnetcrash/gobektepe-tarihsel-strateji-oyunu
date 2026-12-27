"""Alev kareleri ve su dalgası (yalnız numpy). python doku.py -> $CIKTI/alev.png, dalga.png"""
import numpy as np, os; from PIL import Image; from scipy.ndimage import gaussian_filter, map_coordinates
C = os.environ.get('CIKTI', '/tmp/gorsel')
def gur(h, w, s, t):   # iki yönde de kendini tekrar eden gürültü
    r = np.random.default_rng(t).normal(size=(h, w)); g = gaussian_filter(r, s, mode='wrap'); return g / g.std()
def alev(K=20, w=150, h=210):
    P = 420; n1, n2, n3 = gur(P, 300, (26, 13), 1), gur(P, 300, (12, 6), 2), gur(P, 300, (5, 3), 3); y, x = np.mgrid[0:h, 0:w].astype(float); Y = 1 - y / h; X = (x / w - .5) * 2; O = []
    for k in range(K):
        f = k / K; o = lambda n, v, dx=0: map_coordinates(n, [(y * 1.0 + f * P * v) % P, (x + dx) % 300], order=1, mode='wrap')
        a, b, c = o(n1, 1), o(n2, 1, 40), o(n3, 2, 90); q = np.clip(Y, 0, 1); X2 = X + (a * .20 + b * .10) * q ** .9 * 1.15
        d = np.zeros((h, w))
        for mx, bo, ge, ki in ((0, 1., .46, 0), (-.30, .66, .32, .6), (.31, .72, .33, 1.4)):   # üç alev dili
            bo = bo * (1 + .10 * np.sin(f * 6.283 + ki * 3)); u = np.clip(q / bo, 0, 1); gn = ge * np.clip(1 - u, 0, 1) ** .8 * (.72 + .5 * np.clip(u / .18, 0, 1)) + .01; e = np.clip(1 - np.abs(X2 - mx * (1 - .55 * u)) / gn, 0, 1) ** .8 * (1 - u ** 1.6); d = np.maximum(d, e) + .25 * np.minimum(d, e)
        d = np.clip(d * (1.02 + b * .16 + c * .15) - .10 - .24 * q + a * .05, 0, 1) * np.clip((q - .16 * X2 ** 2 - .01) / .10, 0, 1); d = gaussian_filter(d, .8)
        T = np.clip(d * 1.02, 0, 1)[..., None]; kr = np.array([[90, 14, 6], [196, 44, 10], [246, 110, 18], [255, 186, 62], [255, 240, 176]], float); u = T[..., 0] * 4; i = np.clip(u.astype(int), 0, 3); g = (u - i)[..., None]; R = kr[i] * (1 - g) + kr[i + 1] * g; A = np.clip(d * 3.4, 0, 1) ** 1.3 * 245; O.append(np.dstack([R, A]).astype('u1'))
    Image.fromarray(np.hstack(O)).save(f'{C}/alev.png')
def dalga(n=768):
    r = np.random.default_rng(4); y, x = np.mgrid[0:n, 0:n] / n * 2 * np.pi; H = np.zeros((n, n))
    for _ in range(90): k = r.integers(3, 34); a = r.normal(1.57, .75); i, j = round(k * np.cos(a)), round(k * np.sin(a)); m = max(1, np.hypot(i, j)); H += np.sin(i * x + j * y + r.random() * 6.28) / m ** 1.05
    H /= H.std(); gy, gx = np.gradient(H); g = (gx * .5 - gy); g /= g.std(); isik = np.clip((g - 1.15) / 1.9, 0, 1) ** 1.25; golge = np.clip((-g - .2) / 2.6, 0, 1); A = np.zeros((n, n, 4)); A[..., :3] = np.where(isik[..., None] > .01, [236, 246, 240], [10, 44, 56]); A[..., 3] = np.where(isik > .01, isik * 235, golge * 120); Image.fromarray(A.astype('u1')).save(f'{C}/dalga.png')
def benek(n=512):   # toprak ve taş pürüzü: her arazinin üstüne biner
    H = sum(a * gur(n, n, (k * .62, k), 20 + i) for i, (k, a) in enumerate(((26, 1.1), (9, .9), (3.2, .75), (1.2, .5)))); gy, gx = np.gradient(gaussian_filter(H, .7, mode='wrap')); g = gx - gy; g = g / g.std() * .75 + H / H.std() * .45
    A = np.zeros((n, n, 4)); A[..., :3] = np.where(g[..., None] > 0, [255, 244, 214], [44, 28, 14]); A[..., 3] = np.clip(np.abs(g) * 30, 0, 95); Image.fromarray(A.astype('u1')).save(f'{C}/benek.png')
alev(); dalga(); benek()
