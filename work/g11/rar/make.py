"""G10 RAR: AI top-down table backgrounds + AI pictures; pieces/answers/WE composed in code (flat on table via homography).
run: python3 work/g11/rar/make.py <ids...|WE|all> [--check]"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import base
from base import card, put, SS, RAW
ROOT = base.ROOT
OUT = f'{ROOT}/output/grade 11/RAR'; WEDIR = f'{ROOT}/output/grade 11/WE'
P = 300
# id: (q, pic, cols, rows, bgfile, nTurned, kinds)
S = {
 'G11-RAR-001': (361, 'bonsai', 1, 4, 'bg_003', 0, ['ok', 'swap', 'turn', 'miss']),
 'G11-RAR-002': (362, 'tidal', 4, 3, 'bg_004', 3, ['swap', 'turn', 'miss', 'ok']),
 'G11-RAR-003': (363, 'observatory', 4, 4, 'bg_005', 4, ['turn', 'miss', 'ok', 'swap']),
 'G11-RAR-004': (364, 'ship', 5, 4, 'bg_006', 5, ['miss', 'ok', 'swap', 'turn']),
 'G11-RAR-005': (365, 'dam', 5, 4, 'bg_007', 6, ['ok', 'swap', 'turn', 'miss']),
 'G11-RAR-006': (366, 'metro', 5, 5, 'bg_008b', 6, ['swap', 'turn', 'miss', 'ok']),
 'G11-RAR-007': (367, 'forest', 5, 5, 'bg_009', 8, ['turn', 'miss', 'ok', 'swap']),
 'G11-RAR-008': (368, 'solar', 6, 5, 'bg_010', 8, ['miss', 'ok', 'swap', 'turn']),
 'G11-RAR-009': (369, 'sky', 6, 6, 'g9_mangrove', 9, ['ok', 'swap', 'turn', 'miss']),
 'G11-RAR-APP1': (370, 'tractor', 1, 4, 'bg_001', 0, ['swap', 'turn', 'miss', 'ok']),
}
QUAD = {
 'bg_001': [(560,335),(2070,335),(2480,1250),(210,1250)],
 'bg_002': [(110,590),(1750,270),(2470,980),(450,1190)],
 'bg_002c': [(400,190),(2120,190),(2230,1200),(325,1200)],
 'bg_003': [(660,310),(1980,300),(2520,1215),(60,1215)],
 'bg_004': [(690,190),(1900,190),(2420,1280),(90,1280)],
 'bg_005': [(340,150),(2230,150),(2490,1250),(60,1250)],
 'bg_006': [(530,225),(2030,225),(2270,1175),(290,1175)],
 'bg_007': [(310,130),(2215,130),(2390,1340),(170,1340)],
 'bg_008b': [(450,290),(2110,285),(2230,1060),(330,1060)],
 'bg_009': [(300,250),(2200,250),(2450,1290),(110,1290)],
 'g9_mangrove': [(520,215),(2100,215),(2370,1300),(150,1300)],
 'bg_010': [(420,100),(2100,100),(2490,1330),(80,1330)],
}
CROP = {}
FORE = 0.85
MARGIN = 0.95

def bg(name):
    im = Image.open(f'{RAW}/g9rar_bg2_010.png' if name=='g9_mangrove' else f'{RAW}/g10rar_{name}.png').convert('RGB')
    if name in CROP:
        s = im.width / 512; x0, y0, x1, y1 = [v * s for v in CROP[name]]
        im = im.crop((int(x0), int(y0), int(x1), int(y1)))
    return im.resize((1672 * SS, 941 * SS), Image.LANCZOS).convert('RGBA')

def quad_px(name):
    q = QUAD[name]
    if name in CROP:
        x0, y0, x1, y1 = CROP[name]; k = 1672 / (x1 - x0)
        q = [((x - x0) * k, (y - y0) * k) for x, y in q]
    else:
        k = 1672 / 2560; q = [(x * k, y * k) for x, y in q]
    cx = sum(p[0] for p in q) / 4; cy = sum(p[1] for p in q) / 4
    return [(cx + (x - cx) * MARGIN, cy + (y - cy) * MARGIN) for x, y in q]

def homography(src, dst):
    A = []; B = []
    for (x, y), (u, v) in zip(src, dst):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); B.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B.append(v)
    return np.linalg.solve(np.array(A, float), np.array(B, float))

def plane_dims(q):
    wb = q[2][0] - q[3][0]; wt = q[1][0] - q[0][0]; hh = q[3][1] - q[0][1]
    return (wb + wt) / 2, hh / FORE

def warp(plane, q, cv):
    src = [(0, 0), (plane.width, 0), (plane.width, plane.height), (0, plane.height)]
    dst = [(x * SS, y * SS) for x, y in q]
    coef = homography(dst, src)
    layer = plane.transform(cv.size, Image.PERSPECTIVE, tuple(coef), Image.BICUBIC)
    cv.alpha_composite(layer)

# ---------- pictures / pieces ----------
def prep(name, cols, rows):
    im = Image.open(f'{RAW}/g11rar_pic_{name}.png').convert('RGB')
    if rows == 4 and cols == 1: ar = 4 / 3; tw, th = 1200, 900
    else: ar = cols / rows; tw, th = cols * P, rows * P
    w, h = im.size
    if w / h > ar: nw = int(h * ar); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else: nh = int(w / ar); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    return im.resize((tw, th), Image.LANCZOS)

def pieces(pic, cols, rows):
    W, H = pic.size
    return [pic.crop((c * W // cols, r * H // rows, (c + 1) * W // cols, (r + 1) * H // rows)) for r in range(rows) for c in range(cols)]

def mean(im): return np.asarray(im.resize((8, 8))).astype(float).reshape(-1, 3)

def choose(pcs):
    n = len(pcs); m = [mean(p) for p in pcs]
    best = None
    for i in range(n):
        for j in range(i + 1, n):
            d = np.abs(m[i] - m[j]).mean()
            if best is None or d > best[0]: best = (d, i, j)
    swap = (best[1], best[2])
    rot = lambda i: np.abs(m[i] - np.asarray(pcs[i].rotate(180).resize((8, 8))).astype(float).reshape(-1, 3)).mean()
    turn = max(range(n), key=rot)
    cand = sorted(range(n), key=lambda i: -np.abs(m[i] - 242).mean())
    if n <= 4: hole = next(i for i in cand if i in (1, 2))
    else: hole = next(i for i in cand if i != turn and i not in swap)
    return swap, turn, hole

def arrangement(pcs, cols, rows, order, turn=None, hole=None, size=1024, maxdim=820, gap=5):
    pw, ph = pcs[0].size
    totw, toth = cols * pw + (cols - 1) * gap, rows * ph + (rows - 1) * gap
    sc = maxdim / max(totw, toth)
    cv = Image.new('RGBA', (size * SS, size * SS), (242, 242, 242, 255))
    x0 = size * SS / 2 - totw * sc * SS / 2; y0 = size * SS / 2 - toth * sc * SS / 2
    for pos in range(cols * rows):
        if pos == hole: continue
        r, c = divmod(pos, cols)
        s = pcs[order[pos]]
        if pos == turn: s = s.rotate(180)
        f = card(s, scale=sc * SS, radius=3)
        cx = x0 + (c * (pw + gap) + pw / 2) * sc * SS; cy = y0 + (r * (ph + gap) + ph / 2) * sc * SS
        put(cv, f, cx, cy, 0, thick=4, shadow=0.35)
    return cv.convert('RGB').resize((size, size), Image.LANCZOS)

# ---------- scene layout ----------
def best_layout(n, a, Wp, Hp):
    """a = piece aspect w/h. returns (row counts, pw, ph) maximizing piece size."""
    best = None
    for r in range(1, 7):
        base_ = n // r; extra = n % r
        rc = [base_ + (1 if i < extra else 0) for i in range(r)]
        mx = max(rc)
        pw = min(Wp / mx / 1.14, (Hp / r / 1.14) * a)
        if best is None or pw > best[1]: best = (rc, pw)
    rc, pw = best
    return rc, pw, pw / a

def scene_pieces(plane, pcs, cols, rows, q, nturn, seed):
    Wp, Hp = plane.width / SS, plane.height / SS
    rnd = random.Random(seed); n = len(pcs)
    a = pcs[0].size[0] / pcs[0].size[1]
    rc, pw, ph = best_layout(n, a, Wp, Hp)
    r_ = len(rc); mx = max(rc)
    pitchx = Wp / mx; pitchy = Hp / r_
    pts = []
    for r, k in enumerate(rc):
        off = (mx - k) * pitchx / 2
        for i in range(k): pts.append((off + (i + .5) * pitchx, (r + .5) * pitchy))
    perm = list(range(n))
    while True:
        rnd.shuffle(perm)
        if all(perm[i] != i for i in range(n)): break
    m = [mean(p) for p in pcs]
    asym = sorted(range(n), key=lambda i: -np.abs(m[i] - np.asarray(pcs[i].rotate(90).resize((8, 8))).astype(float).reshape(-1, 3)).mean())
    turned = set(rnd.sample(asym[:nturn + 3], nturn)) if nturn else set()
    if n <= 4: pw *= 0.88
    elif n <= 12: pw *= 1.0
    sc = pw / pcs[0].size[0]
    for slot in range(n):
        k = perm[slot]; s = pcs[k]
        if k in turned: s = s.rotate(rnd.choice([90, 180, 270]), expand=True)
        f = card(s, scale=sc * SS, radius=5)
        x, y = pts[slot]
        ang = rnd.uniform(-3, 3) if n > 12 else rnd.uniform(-1.0, 1.0)
        if n <= 4: x += rnd.uniform(-0.04, 0.04) * Wp
        put(plane, f, x * SS, y * SS, ang, thick=3, shadow=0.8)
    return perm, turned, (rc, pw, ph)

def make_plane(q):
    Wp, Hp = plane_dims(q)
    return Image.new('RGBA', (int(Wp * SS), int(Hp * SS)), (0, 0, 0, 0))

def run(iid, check=False):
    qn, name, cols, rows, bgn, nturn, kinds = S[iid]
    pcs = pieces(prep(name, cols, rows), cols, rows)
    cv = bg(bgn); q = quad_px(bgn)
    plane = make_plane(q)
    perm, turned, info = scene_pieces(plane, pcs, cols, rows, q, nturn, qn)
    warp(plane, q, cv)
    os.makedirs(OUT, exist_ok=True)
    cv.convert('RGB').resize((1672, 941), Image.LANCZOS).save(f'{OUT}/q{qn}.webp', 'WEBP', quality=90)
    swap, turn, hole = choose(pcs); n = cols * rows
    for L, kd in zip('abcd', kinds):
        order = list(range(n)); t = h = None
        if kd == 'swap': order[swap[0]], order[swap[1]] = order[swap[1]], order[swap[0]]
        elif kd == 'turn': t = turn
        elif kd == 'miss': h = hole
        arrangement(pcs, cols, rows, order, t, h).save(f'{OUT}/q{qn}-{L}.webp', 'WEBP', quality=92)
    print('done', iid, 'layout', info, 'swap', swap, 'turn', turn, 'hole', hole)

def gold(plane, box, rad=14):
    x0, y0, x1, y1 = [int(v * SS) for v in box]
    g = Image.new('L', plane.size, 0); ImageDraw.Draw(g).rounded_rectangle((x0, y0, x1, y1), rad * SS, outline=255, width=14 * SS)
    glow = g.filter(ImageFilter.GaussianBlur(22 * SS)).point(lambda v: min(255, int(v * 1.9)))
    plane.paste(Image.new('RGBA', plane.size, (255, 190, 30, 255)), (0, 0), glow)
    d2 = Image.new('L', plane.size, 0); ImageDraw.Draw(d2).rounded_rectangle((x0, y0, x1, y1), rad * SS, outline=255, width=7 * SS)
    plane.paste(Image.new('RGBA', plane.size, (255, 190, 30, 255)), (0, 0), d2)

def we():
    bgn = 'bg_001'
    pcs = pieces(prep('hovercraft', 1, 4), 1, 4)
    cv = bg(bgn); q = quad_px(bgn); plane = make_plane(q)
    Wp, Hp = plane.width / SS, plane.height / SS
    pw0 = pcs[0].size[0]; sc = (Wp * 0.40) / pw0     # loose strips: left
    ph = pcs[0].size[1] * sc
    ys = [Hp * 0.17, Hp * 0.40, Hp * 0.63, Hp * 0.86]
    rnd = random.Random(5)
    for slot, k in enumerate([2, 0, 3, 1]):
        f = card(pcs[k], scale=sc * SS, radius=5)
        put(plane, f, Wp * 0.24 * SS + rnd.uniform(-10, 10) * SS, ys[slot] * SS, rnd.uniform(-2, 2), thick=3, shadow=0.8)
    sc2 = (Wp * 0.40) / pw0; g = 3
    fs = [card(p, scale=sc2 * SS, radius=3) for p in pcs]
    toth = sum(f.height for f in fs) + g * SS * 3
    cx = Wp * 0.74 * SS; y0 = Hp / 2 * SS - toth / 2
    fw = fs[0].width / SS
    gold(plane, (cx / SS - fw / 2 - 16, y0 / SS - 16, cx / SS + fw / 2 + 16, (y0 + toth) / SS + 16))
    y = y0
    for f in fs:
        put(plane, f, cx, y + f.height / 2, 0, thick=5); y += f.height + g * SS
    warp(plane, q, cv)
    os.makedirs(WEDIR, exist_ok=True)
    cv.convert('RGB').resize((1672, 941), Image.LANCZOS).save(f'{WEDIR}/G11-RAR-WE.webp', 'WEBP', quality=90)
    print('WE')

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    if a == ['all']: a = list(S) + ['WE']
    for x in a:
        we() if x == 'WE' else run(x)
