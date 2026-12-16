"""G6 RAR: hybrid. AI empty table scenes + AI pictures; pieces/answers/WE composed in code.
run: python3 work/g6/rar/make.py <ids...|WE|all>"""
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import base
from base import card, put, gold_glow, SS, RAW

ROOT = base.ROOT
OUT = f'{ROOT}/output/grade 6/RAR'
WEDIR = f'{ROOT}/output/grade 6/WE'
P = 300  # source px per piece

# id: (q, pic, cols, rows, bg, tableEdgeY, scene rows layout, nTurnedInScene, kinds ABCD)
S = {
 'G6-RAR-001': (361, 'canoe', 4, 1, '001', 0.52, [4], 0, 'ABCD', ['ok', 'swap', 'turn', 'miss']),
 'G6-RAR-002': (362, 'houses', 3, 2, '002', 0.68, [3, 3], 1, 'ABCD', ['swap', 'turn', 'miss', 'ok']),
 'G6-RAR-003': (363, 'airport', 3, 2, '003', 0.45, [3, 3], 1, 'ABCD', ['turn', 'miss', 'ok', 'swap']),
 'G6-RAR-004': (364, 'wheel', 3, 2, '004', 0.57, [3, 3], 2, 'ABCD', ['miss', 'ok', 'swap', 'turn']),
 'G6-RAR-005': (365, 'road', 3, 3, '005', 0.67, [5, 4], 2, 'ABCD', ['ok', 'swap', 'turn', 'miss']),
 'G6-RAR-006': (366, 'station', 3, 3, '006', 0.51, [5, 4], 2, 'ABCD', ['swap', 'turn', 'miss', 'ok']),
 'G6-RAR-007': (367, 'solar', 3, 3, '007', 0.54, [5, 4], 3, 'ABCD', ['turn', 'miss', 'ok', 'swap']),
 'G6-RAR-008': (368, 'steam', 4, 3, '008', 0.57, [6, 6], 3, 'ABCD', ['miss', 'ok', 'swap', 'turn']),
 'G6-RAR-009': (369, 'village', 4, 3, '009', 0.53, [6, 6], 4, 'ABCD', ['ok', 'swap', 'turn', 'miss']),
 'G6-RAR-APP1': (370, 'bicycle', 4, 1, '010', 0.54, [4], 0, 'ABCD', ['swap', 'turn', 'miss', 'ok']),
}

def prep(name, cols, rows):
    im = Image.open(f'{RAW}/g6rar_pic_{name}.png').convert('RGB')
    ar = 4 / 3 if rows == 1 else cols / rows; w, h = im.size
    if w / h > ar: nw = int(h * ar); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else: nh = int(w / ar); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    # strips: width P*cols/ (cols)  -> for 4x1 keep 4:3 source: piece is tall
    if rows == 1: tw, th = 1200, 900
    else: tw, th = cols * P, rows * P
    return im.resize((tw, th), Image.LANCZOS)

def pieces(pic, cols, rows):
    W, H = pic.size
    return [pic.crop((c * W // cols, r * H // rows, (c + 1) * W // cols, (r + 1) * H // rows)) for r in range(rows) for c in range(cols)]

def mean(im): return np.asarray(im.resize((8, 8))).astype(float).reshape(-1, 3)

def choose(pcs):
    """pick swap pair, turn piece, hole piece with strong visible difference."""
    n = len(pcs); m = [mean(p) for p in pcs]
    best = None
    for i in range(n):
        for j in range(i + 1, n):
            d = np.abs(m[i] - m[j]).mean()
            if best is None or d > best[0]: best = (d, i, j)
    swap = (best[1], best[2])
    turn = max(range(n), key=lambda i: np.abs(m[i] - np.asarray(pcs[i].rotate(180).resize((8, 8))).astype(float).reshape(-1, 3)).mean())
    cand = sorted(range(n), key=lambda i: -np.abs(m[i] - 242).mean())
    if n <= 4: hole = next(i for i in cand if i in (1, 2))
    else: hole = next(i for i in cand if i != turn and i not in swap)
    return swap, turn, hole

# ---------- answer tile ----------
def arrangement(pcs, cols, rows, order, turn=None, hole=None, size=1024, maxdim=620, gap=5):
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

# ---------- scene (v2: pieces lie flat on a high-angle table, homography onto the tabletop) ----------
NEWBG = {'001': 'bg3_001', '002': 'bg3_002', '003': 'bg2_003', '004': 'bg2_004', '005': 'bg2_005',
         '006': 'bg2_006', '007': 'bg2_007', '008': 'bg2_008', '009': 'bg2_009', '010': 'bg2_010'}
# usable tabletop quad per background in 1280x720 coords: TL, TR, BR, BL (inside the table, above the front lip)
QUAD = {
 '001': [(255, 292), (1015, 292), (1200, 610), (70, 610)],
 '002': [(205, 325), (1065, 325), (1215, 570), (65, 570)],
 '003': [(200, 270), (1080, 270), (1215, 585), (65, 585)],
 '004': [(240, 285), (1045, 285), (1215, 600), (55, 600)],
 '005': [(190, 350), (1095, 350), (1250, 610), (30, 610)],
 '006': [(210, 255), (1080, 255), (1205, 610), (75, 610)],
 '007': [(240, 322), (1040, 322), (1210, 600), (70, 600)],
 '008': [(220, 340), (1065, 340), (1240, 580), (40, 580)],
 '009': [(275, 205), (990, 205), (1220, 590), (65, 590)],
 '010': [(235, 325), (1030, 325), (1250, 615), (30, 615)],
}
FORE = 0.78  # vertical foreshortening of the table plane

def bg(name, new=True):
    f = NEWBG[name] if new else name
    path = f"{RAW}/g6rar_{f}.png" if new else f"{RAW}/g6rar_bg_{name}.png"
    return Image.open(path).convert('RGB').resize((1672 * SS, 941 * SS), Image.LANCZOS).convert('RGBA')

def homography(src, dst):
    A = []; B = []
    for (x, y), (u, v) in zip(src, dst):
        A.append([x, y, 1, 0, 0, 0, -u * x, -u * y]); B.append(u)
        A.append([0, 0, 0, x, y, 1, -v * x, -v * y]); B.append(v)
    return np.linalg.solve(np.array(A, float), np.array(B, float))

def plane_setup(bgn):
    k = 1672 / 1280
    q = [(x * k, y * k) for x, y in QUAD[bgn]]
    cx = sum(p[0] for p in q) / 4; cy = sum(p[1] for p in q) / 4
    q = [(cx + (x - cx) * 0.94, cy + (y - cy) * 0.94) for x, y in q]  # margin inside the table
    wb = q[2][0] - q[3][0]; wt = q[1][0] - q[0][0]; hh = (q[3][1] - q[0][1])
    Wp = (wb + wt) / 2; Hp = hh / FORE
    return q, Wp, Hp

def layout_grid(rowcounts, Wp, Hp, strips):
    rows = len(rowcounts); mx = max(rowcounts)
    if strips:
        n = rowcounts[0]; ph = Hp * 0.94; pw = ph / 3.0
        pw = min(pw, Wp / n / 1.25); ph = pw * 3
        pitch = Wp / n
        return [((i + .5) * pitch, Hp / 2) for i in range(n)], pw, ph
    pitchx = Wp / mx; pitchy = Hp / rows
    pw = min(pitchx / 1.24, pitchy / 1.15)
    pts = []
    for r, k in enumerate(rowcounts):
        off = (mx - k) * pitchx / 2
        for i in range(k): pts.append((off + (i + .5) * pitchx, (r + .5) * pitchy))
    return pts, pw, pw

def scene_pieces(cv, pcs, cols, rows, bgn, layout, nturn, seed, strips):
    rnd = random.Random(seed); n = len(pcs)
    q, Wp, Hp = plane_setup(bgn)
    pts, pw, ph = layout_grid(layout, Wp, Hp, strips)
    perm = list(range(n))
    while True:
        rnd.shuffle(perm)
        if all(perm[i] != i for i in range(n)): break
    m = [mean(p) for p in pcs]
    asym = sorted(range(n), key=lambda i: -np.abs(m[i] - np.asarray(pcs[i].rotate(90).resize((8, 8))).astype(float).reshape(-1, 3)).mean())
    turned = set(rnd.sample(asym[:nturn + 3], nturn)) if nturn else set()
    plane = Image.new('RGBA', (int(Wp * SS), int(Hp * SS)), (0, 0, 0, 0))
    sc = pw / pcs[0].size[0]
    for slot in range(n):
        k = perm[slot]; s = pcs[k]
        if k in turned: s = s.rotate(rnd.choice([90, 180, 270]), expand=True)
        f = card(s, scale=sc * SS, radius=5)
        x, y = pts[slot]
        rnd.uniform(-9, 9); rnd.uniform(-8, 8); ang = rnd.uniform(-5, 5) * 0.5
        put(plane, f, x * SS, y * SS, ang, thick=3, shadow=0.8)
    # homography: plane rect -> table quad (output px at SS)
    src = [(0, 0), (plane.width, 0), (plane.width, plane.height), (0, plane.height)]
    dst = [(x * SS, y * SS) for x, y in q]
    coef = homography(dst, src)  # output -> input for PIL
    layer = plane.transform(cv.size, Image.PERSPECTIVE, tuple(coef), Image.BICUBIC)
    cv.alpha_composite(layer)
    return perm, turned

def run(iid):
    q, name, cols, rows, bgn, edge, layout, nturn, letters, kinds = S[iid]
    strips = rows == 1
    pcs = pieces(prep(name, cols, rows), cols, rows)
    cv = bg(bgn)
    scene_pieces(cv, pcs, cols, rows, bgn, layout, nturn, q, strips)
    os.makedirs(OUT, exist_ok=True)
    cv.convert('RGB').resize((1672, 941), Image.LANCZOS).save(f'{OUT}/q{q}.webp', 'WEBP', quality=90)
    swap, turn, hole = choose(pcs)
    n = cols * rows
    for L, kd in zip(letters, kinds):
        order = list(range(n)); t = h = None
        if kd == 'swap': order[swap[0]], order[swap[1]] = order[swap[1]], order[swap[0]]
        elif kd == 'turn': t = turn
        elif kd == 'miss': h = hole
        arrangement(pcs, cols, rows, order, t, h).save(f'{OUT}/q{q}-{L.lower()}.webp', 'WEBP', quality=92)
    print('done', iid, 'swap', swap, 'turn', turn, 'hole', hole)

def we():
    pcs = pieces(prep('castle', 4, 1), 4, 1)
    cv = bg('010', new=False)
    ph = pcs[0].size[1]
    sc = 330 / ph
    pos = [(0.08, 0.76, -4), (0.19, 0.72, 3), (0.30, 0.77, -3), (0.41, 0.73, 4)]
    for slot, k in enumerate([2, 0, 3, 1]):
        f = card(pcs[k], scale=sc * SS, radius=7)
        put(cv, f, (pos[slot][0] + 0.03) * 1672 * SS, pos[slot][1] * 941 * SS, pos[slot][2], thick=8)
    sc2 = 360 / ph; g = 3
    fs = [card(p, scale=sc2 * SS, radius=4) for p in pcs]
    wtot = sum(f.width for f in fs) + g * SS * 3; cyy = 0.74 * 941 * SS; x0 = 0.74 * 1672 * SS - wtot / 2
    gold_glow(cv, (x0 - 18 * SS, cyy - fs[0].height / 2 - 18 * SS, x0 + wtot + 18 * SS, cyy + fs[0].height / 2 + 18 * SS))
    x = x0
    for f in fs:
        put(cv, f, x + f.width / 2, cyy, 0, thick=6); x += f.width + g * SS
    os.makedirs(WEDIR, exist_ok=True)
    cv.convert('RGB').resize((1672, 941), Image.LANCZOS).save(f'{WEDIR}/G6-RAR-WE.webp', 'WEBP', quality=90)
    print('WE')

if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['all']: a = list(S) + ['WE']
    for x in a:
        we() if x == 'WE' else run(x)
