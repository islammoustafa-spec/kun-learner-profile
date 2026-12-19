import sys, random
sys.path.insert(0, 'work/g11/prt')
import lib2
from lib2 import *
from PIL import Image, ImageOps, ImageDraw, ImageFilter
OUT = 'output/grade 11/PRT/'
O10 = 'output/grade 10/PRT/q%d.webp'
RAW = 'work/raw/'
def load(p): return Image.open(p).convert('RGB')
def raw(name): return load(RAW + name)
K = 2560 / 1672

def win(room, dest, rad, rawname, src, excl=(), inset=3):
    r = raw(rawname)
    sb = tuple(int(v * K) for v in src)
    d = (dest[0] + inset, dest[1] + inset, dest[2] - inset, dest[3] - inset)
    return transplant_window(room, d, rad, r, sb, excl)

def patch_up(im, box, sx=None):
    x0, y0, x1, y1 = box
    a = np.asarray(im).copy()
    for y in range(y0, y1):
        a[y, x0:x1] = a[y0 - 1, x0:x1]
    im.paste(Image.fromarray(a.astype(np.uint8)), (0, 0))
    return im

def pick(cols):
    return lambda rng: rng.choice(cols)

# ---------- item makers
SEEDC = [(214, 170, 100), (150, 100, 55), (232, 208, 150), (190, 150, 90), (180, 120, 60)]
def mk_seed(rng, i):
    c = rng.choice(SEEDC)
    return ellipsoid(rng.choice([15, 17, 13]), 8, c, spec=.35, rot=rng.uniform(0, 180))
BEADC = [(220, 40, 60), (40, 120, 230), (250, 190, 30), (40, 190, 110), (170, 70, 210), (255, 120, 40)]
def mk_bead(rng, i):
    c = rng.choice(BEADC); r = rng.choice([13, 14, 15])
    return ellipsoid(r, r, c, spec=1.0)
SCREWC = (196, 202, 214)
def mk_screw(rng, i):
    return rod(22, 4, SCREWC, head=1.8, rot=rng.uniform(0, 180), thread=True)
BTN = [(225, 60, 70), (50, 130, 230), (250, 200, 40), (60, 190, 120), (240, 130, 190), (250, 250, 245)]
def mk_round(rng, i):
    return disc(rng.choice([25, 27]), rng.choice(BTN), holes=rng.choice([2, 4]), rot=rng.uniform(0, 30), thick=3)
def mk_square(rng, i):
    return disc(rng.choice([25, 27]), rng.choice(BTN), holes=rng.choice([2, 4]), rot=rng.uniform(-10, 10), thick=4, square=True)
MARC = [((60, 120, 230), (250, 250, 250)), ((230, 50, 70), (255, 220, 60)), ((40, 180, 110), (250, 250, 250)), ((150, 70, 200), (255, 190, 220)), ((250, 160, 30), (255, 250, 200))]
def marble(r):
    def f(rng, i):
        c1, c2 = rng.choice(MARC); ph = rng.uniform(0, 6)
        return ellipsoid(r, r, c1, spec=1.1, col2=c2, pattern=lambda x, y: (0.5 + 0.5 * np.sin(x * 5 + y * 3 + ph) > .78).astype(float) * .85)
    return f
TILEC = [(214, 92, 60), (40, 150, 170), (240, 190, 60), (90, 90, 170), (60, 160, 90)]
def tile(sides, w):
    return lambda rng, i: poly_tile(w, sides, rng.choice(TILEC), rot=rng.uniform(-12, 12), thick=4)
def nail(l, t):
    return lambda rng, i: rod(l, t, (170, 172, 180), head=2.3, rot=rng.uniform(0, 180))
def clips(w):
    return lambda rng, i: clip(w, rot=rng.uniform(0, 180))
def mk_shell_w(rng, i): return shell(rng.choice([22, 24, 26]), False, rot=rng.uniform(-60, 60))
def mk_shell_s(rng, i): return shell(rng.choice([22, 24, 26]), True, rot=rng.uniform(-60, 60))

def flip(im): return ImageOps.mirror(im)
# ================= engine (build2): zoom canvas + move containers toward the table
import numpy as np
from PIL import ImageChops
W, H = 1672, 941
SC = '/tmp/claude-0/s/365946204365/scratchpad/'
empty = lambda rng, i: Image.new('RGBA', (1, 1), (0, 0, 0, 0))

def fxp(pl): return [(1672 - x, y) for x, y in pl]

def ghost(canvas, rect, mode='both', pad=22, seed=1):
    x0, y0, x1, y1 = [int(v) for v in rect]
    a = np.asarray(canvas).astype(float)
    h, w = a.shape[:2]
    xa = max(0, x0 - 14); xb = min(w - 1, x1 + 14)
    L = a[y0:y1, max(0, xa - 8):xa + 1].mean(axis=1)
    R = a[y0:y1, xb:min(w, xb + 9)].mean(axis=1)
    n = x1 - x0
    t = np.linspace(0, 1, n)[None, :, None]
    if mode == 'L': f = np.repeat(L[:, None, :], n, 1)
    elif mode == 'R': f = np.repeat(R[:, None, :], n, 1)
    else: f = L[:, None, :] * (1 - t) + R[:, None, :] * t
    rng = np.random.RandomState(seed)
    f = f + rng.normal(0, 1.6, f.shape)
    patch = Image.fromarray(np.clip(f, 0, 255).astype(np.uint8))
    m = Image.new('L', (n, y1 - y0), 255)
    ImageDraw.Draw(m).rectangle((0, 0, n, y1 - y0), outline=0, width=1)
    m = Image.new('L', (n, y1 - y0), 0); ImageDraw.Draw(m).rectangle((pad, pad, n - pad, y1 - y0 - pad), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(pad * .6))
    canvas.paste(patch, (x0, y0), m)
    return canvas

def compose(sp, wedict=None):
    z = sp['z']; zc = sp.get('zc', z); lib2.ZM = z
    room = load(O10 % sp['room'])
    for pu in sp.get('patch_up', []): patch_up(room, pu)
    if sp.get('flip'): room = flip(room)
    base0 = room
    hull = sp['hull']
    tb = sp['tb']
    # patch of the containers (original res): auto mask (differs from row-interpolated background) limited by loose hull
    from b2seg import objmask
    from scipy import ndimage as ndi
    grect, gmode = sp['ghost'][0]
    mm, bgfull = objmask(base0, [int(v) for v in grect], gmode, sp.get('thr', 22), cthr=sp.get('cthr', .035), ret_bg=True)
    hm = Image.new('L', base0.size, 0)
    polys_ = hull if isinstance(hull[0][0], (tuple, list)) else [hull]
    for pl_ in polys_: ImageDraw.Draw(hm).polygon(pl_, fill=255)
    hm = np.asarray(hm.filter(ImageFilter.MaxFilter(2 * sp.get('hpad', 7) + 1))) > 0
    core = objmask(base0, [int(v) for v in grect], gmode, sp.get('thr2', 55), cthr=sp.get('cthr', .035))
    from b2seg import hullmask
    core = core & hm
    core = ndi.binary_opening(core, structure=np.ones((9, 9)))
    mm = mm & hullmask(core, 3) & hm
    mm = ndi.binary_opening(mm, structure=np.ones((9, 9)))
    mm = ndi.binary_dilation(mm, structure=np.ones((5, 5)))
    # remove the old objects (+ their shadows) from the room before zooming
    a0 = np.asarray(base0).astype(float)
    dark = (bgfull.sum(axis=2) - a0.sum(axis=2)) > sp.get('shthr', .10) * bgfull.sum(axis=2)
    near = ndi.binary_dilation(mm, structure=np.ones((3, 3)), iterations=sp.get('shdil', 70))
    grx0, gry0, grx1, gry1 = [int(v) for v in grect]
    box_ = np.zeros(mm.shape, bool); box_[max(gry0, sp.get('fy', 760)):gry1, grx0:grx1] = True
    sh_ = ndi.binary_opening(dark & near & box_, structure=np.ones((3, 3)))
    gm = ndi.binary_dilation(mm, structure=np.ones((3, 3)), iterations=6) | ndi.binary_dilation(sh_, structure=np.ones((3, 3)), iterations=4)
    from b2seg import rowreflect
    gbin = gm
    refl = bgfull + np.random.RandomState(3).normal(0, 1.4, bgfull.shape)
    refl = ndi.uniform_filter(refl, size=(1, 3, 1)) if False else refl
    gm = Image.fromarray((gbin * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(4))
    room_clean = Image.composite(Image.fromarray(np.clip(refl, 0, 255).astype(np.uint8)), base0, gm)
    ys, xs = np.where(mm)
    hb = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
    pb = (int(hb[0]) - 6, int(hb[1]) - 6, int(hb[2]) + 6, int(hb[3]) + 6)
    pm = Image.fromarray((mm * 255).astype(np.uint8)).crop(pb).filter(ImageFilter.GaussianBlur(1.3))
    pimg = base0.crop(pb)
    pw, ph = int(round(pimg.width * zc)), int(round(pimg.height * zc))
    pimg = pimg.resize((pw, ph), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2, 50, 2))
    pm = pm.resize((pw, ph), Image.LANCZOS)
    # canvas
    canvas = room_clean.resize((int(W * z), int(H * z)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.5, 40, 2))
    m = int(sp.get('margin', .05) * W)
    right = sp.get('table_right', False)
    if right:
        cx0 = int(z * tb[2] + m - W)
        dest_x = cx0 + m - (hb[0] - pb[0]) * zc  # container left edge (hull) at cx0+m
        dest_x = cx0 + m - (hb[0] - pb[0]) * zc
    else:
        cx0 = int(z * tb[0] - m)
        dest_x = cx0 + W - m - (hb[2] - pb[0]) * zc
    dy = sp.get('dy', 0) * z
    dest_y = z * pb[1] + (zc - z) * 0 + dy
    # shift so patch keeps floor contact: bottom of hull maps to z*hb[3]+dy (scale about hull bottom)
    dest_y = z * hb[3] + dy - (hb[3] - pb[1]) * zc
    ybot = max(z * tb[3], z * hb[3] + dy)
    cy0 = int(ybot - sp.get('bot', .93) * H)
    cy0 = max(0, min(cy0, int(H * (z - 1))))
    cx0 = max(0, min(cx0, int(W * (z - 1))))
    # window (canvas coords)
    if 'win' in sp:
        dest, rad, rawname, src, excl = sp['win']
        r = raw(rawname); sb = tuple(int(v * K) for v in src)
        d = tuple(int(v * z) for v in dest)
        d = (d[0] + 3, d[1] + 3, d[2] - 3, d[3] - 3)
        canvas = transplant_window(canvas, d, int(rad * z), r, sb, [tuple(int(v * z) for v in e) for e in excl])
    # paste containers
    canvas = canvas.convert('RGBA')
    sh = Image.new('L', canvas.size, 0)
    shm = pm.point(lambda v: int(v * .34))
    sh.paste(shm, (int(dest_x + 14 * z), int(dest_y + 8 * z)))
    sh = sh.filter(ImageFilter.GaussianBlur(10 * z))
    shl = Image.new('RGBA', canvas.size, (50, 32, 20, 0)); shl.putalpha(sh)
    canvas.alpha_composite(shl)
    layer = Image.new('RGBA', canvas.size, (0, 0, 0, 0))
    pimg.putalpha(pm)
    layer.alpha_composite(pimg, (int(dest_x), int(dest_y)))
    canvas.alpha_composite(layer); canvas = canvas.convert('RGB')
    aff = dict(zc=zc, ox=dest_x - cx0 - (0), oy=dest_y - cy0, pb=pb, cx0=cx0, cy0=cy0, z=z)
    # tray fills (canvas coords)
    fm = sp.get('fills_move', False)
    lib2.ZM = zc if fm else z
    for (poly, mk, spc, bc, sd) in sp['fills']:
        if sp.get('flip'): poly = fxp(poly)
        if fm:
            poly = [((x - pb[0]) * zc + dest_x, (y - pb[1]) * zc + dest_y) for x, y in poly]; kk = zc
        else:
            poly = [(x * z, y * z) for x, y in poly]; kk = z
        canvas = fill_region(canvas, poly, mk, (spc[0] * kk, spc[1] * kk), bc, seed=sd)
    out = canvas.crop((cx0, cy0, cx0 + W, cy0 + H))
    # report
    tw = (tb[2] - tb[0]) * z; cw = (hb[2] - hb[0]) * zc
    print(sp['name'], 'z', z, 'table %.0f%%' % (tw / W * 100), 'cont %.0f%%' % (cw / W * 100), 'overlap %.0f px' % (tw + cw - (W - 2 * m)),
          'cy0', cy0, 'tabletop y', int(z * tb[1] - cy0), 'span-ok')
    return out, aff

def map_pt(aff, x, y):
    zc = aff['zc']; pb = aff['pb']
    return (aff['ox'] + (x - pb[0]) * zc, aff['oy'] + (y - pb[1]) * zc)

SPECS = {}
def R(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
def spec(n, **k): k['name'] = n; SPECS[n] = k

p131a = [(256, 610), (454, 610), (446, 647), (196, 647)]; p131b = [(502, 611), (704, 611), (706, 647), (460, 647)]
spec('131', fy=790, hpad=25, room=132, flip=True, patch_up=[(200, 600, 470, 610), (480, 600, 715, 610)],
     fills=[(p131a, mk_seed, (11, 8), (150, 105, 60), 3), (p131b, mk_seed, (11, 8), (150, 105, 60), 4)],
     win=((432, 128, 1262, 572), 4, 'g10prt_137b.png', (732, 117, 1295, 418), ()),
     tb=(905, 595, 1560, 860), table_right=True,
     hull=[(150, 680), (330, 635), (470, 630), (700, 640), (765, 655), (765, 840), (620, 875), (340, 880), (150, 850)],
     ghost=[((110, 600, 800, 905), 'both')], z=1.4, dy=45)

polys132 = [[(279, 424), (428, 424), (398, 511), (218, 511)], [(457, 424), (613, 424), (597, 511), (416, 511)], [(642, 424), (802, 424), (791, 511), (617, 511)]]
spec('132', fy=750, hpad=25, room=137,
     fills=[(p, mk_bead, (12, 9), (90, 60, 40), 10 + k) for k, p in enumerate(polys132)],
     win=((345, 117, 1295, 455), 4, 'g10prt_138.png', (420, 122, 1258, 380), [(200, 418, 815, 470), (1180, 440, 1300, 470)]),
     tb=(130, 415, 850, 800),
     hull=[R(915,515,1140,810),R(1120,435,1345,800),R(1305,525,1550,830)],
     ghost=[((900, 440, 1650, 840), 'both')], z=1.26, dy=45)

spec('133', fy=775, hpad=25, room=140, patch_up=[(250, 512, 480, 529), (530, 512, 765, 529)],
     fills=[([(258, 529), (476, 529), (428, 593), (184, 593)], mk_screw, (13, 9), (110, 80, 50), 5), ([(536, 529), (760, 529), (751, 593), (500, 593)], mk_screw, (13, 9), (110, 80, 50), 6)],
     win=((378, 185, 1282, 462), 55, 'g10prt_139.png', (322, 150, 1348, 465), ()),
     tb=(100, 500, 830, 860),
     hull=[R(955,595,1195,830),R(1080,690,1335,880),R(1225,590,1495,845)],
     ghost=[((940, 580, 1520, 900), 'both')], z=1.32, dy=45)

spec('134', fy=770, hpad=25, room=134,
     fills=[],
     win=((262, 182, 1445, 520), 4, 'g10prt_140.png', (378, 190, 1280, 448), ()),
     tb=(140, 505, 730, 840),
     hull=[R(915,630,1175,840),R(1045,540,1300,700),R(1205,635,1500,850)],
     ghost=[((900, 530, 1520, 900), 'both')], z=1.46, dy=45)

spec('135', fy=770, hpad=25, room=135, flip=True,
     fills=[([(407, 536), (627, 536), (597, 638), (354, 636)], mk_round, (31, 22), (70, 72, 78), 7), ([(652, 536), (876, 536), (886, 636), (625, 636)], mk_square, (31, 22), (70, 72, 78), 8)],
     win=((202, 85, 1447, 520), 42, 'g9prt_q133_v5.png', (355, 150, 1315, 480), ()),
     tb=(730, 535, 1425, 850), table_right=True,
     hull=[R(240,645,400,810),R(370,620,525,725),R(355,690,525,835),R(500,655,655,795)],
     ghost=[((200, 600, 700, 860), 'both')], z=1.54, dy=45)

b1 = [(202, 516), (235, 498), (270, 488), (310, 488), (350, 497), (395, 507), (430, 516), (359, 593), (109, 593)]
b2 = [(465, 519), (495, 508), (530, 502), (560, 494), (600, 498), (650, 508), (693, 519), (656, 593), (406, 593)]
spec('136', fy=760, hpad=10, room=131, fills_move=True, mover='table',
     fills=[(b1, marble(10), (11, 8), (70, 55, 50), 9), (b2, marble(19), (19, 13), (70, 55, 50), 11)],
     tb=(895, 400, 1640, 895), table_right=True,
     hull=[R(40, 430, 745, 870)],
     ghost=[((30, 420, 765, 890), 'both')], z=1.19, dy=0)

spec('137', fy=800, hpad=25, room=132, patch_up=[(200, 600, 470, 610), (480, 600, 715, 610)],
     fills=[([(256, 610), (454, 610), (446, 647), (196, 647)], tile(4, 30), (24, 17), (120, 90, 60), 12),
            ([(502, 611), (606, 611), (606, 647), (462, 647)], tile(6, 30), (24, 17), (120, 90, 60), 13),
            ([(606, 611), (704, 611), (706, 647), (606, 647)], tile(3, 30), (24, 17), (120, 90, 60), 14)],
     tb=(115, 585, 760, 860),
     hull=[(915, 690), (1000, 650), (1130, 640), (1240, 640), (1330, 655), (1450, 650), (1525, 700), (1525, 840), (1450, 870), (1200, 890), (1050, 890), (915, 840)],
     ghost=[((900, 630, 1560, 905), 'both')], z=1.36, dy=45)

spec('138', fy=740, hpad=10, room=131, flip=True, fills_move=True, mover='table',
     fills=[([(202, 516), (235, 498), (265, 490), (265, 593), (109, 593)], nail(24, 3), (13, 9), (60, 50, 45), 41),
            ([(265, 490), (310, 488), (350, 497), (395, 507), (430, 516), (359, 593), (265, 593)], nail(38, 4), (19, 12), (60, 50, 45), 42),
            (b2, nail(56, 5), (28, 15), (60, 50, 45), 43)],
     win=((464, 125, 1210, 502), 4, 'g10prt_133.png', (775, 128, 1258, 375), ()),
     tb=(45, 380, 775, 895),
     hull=[R(915, 455, 1570, 870)],
     ghost=[((905, 450, 1580, 880), 'both')], z=1.26, dy=0)

bx = [[(270, 545), (370, 540), (405, 560), (410, 582), (285, 586), (272, 560)],
      [(410, 560), (440, 553), (510, 553), (538, 566), (539, 580), (445, 584)],
      [(545, 558), (580, 551), (620, 550), (646, 560), (648, 576), (560, 582)]]
ws = [12, 18, 26]
big = [None, [(408, 552), (430, 538), (500, 538), (540, 560), (539, 580), (440, 583)], [(528, 548), (560, 538), (612, 536), (650, 552), (650, 578), (560, 584)]]
f139 = []
for k in (1, 2):
    f139.append((big[k], empty, (50, 50), (215, 165, 60) if k == 1 else (66, 104, 156), 1))
for k, p in enumerate(bx):
    f139.append((p, clips(ws[k]), (ws[k] * .72, ws[k] * .45), (210, 210, 215) if k == 0 else (200, 170, 70) if k == 1 else (60, 100, 150), 20 + k))
spec('139', fy=770, hpad=25, room=139, fills=f139,
     win=((322, 133, 1348, 515), 5, 'g10prt_134.png', (300, 182, 1220, 520), ()),
     tb=(150, 470, 700, 870),
     hull=[(930, 640), (1000, 600), (1170, 545), (1450, 550), (1475, 570), (1470, 780), (1400, 830), (1250, 880), (1100, 880), (940, 810)],
     ghost=[((910, 530, 1500, 900), 'both')], z=1.56, dy=45)

spec('140', fy=760, hpad=25, room=135,
     fills=[([(407, 536), (627, 536), (597, 638), (354, 636)], mk_shell_w, (17, 13), (120, 118, 118), 15), ([(652, 536), (876, 536), (886, 636), (625, 636)], mk_shell_s, (17, 13), (120, 118, 118), 16)],
     tb=(255, 500, 945, 850),
     hull=[(1020, 700), (1100, 650), (1160, 640), (1280, 650), (1330, 670), (1440, 680), (1500, 720), (1500, 790), (1430, 830), (1250, 830), (1100, 830), (1020, 800)],
     ghost=[((1000, 625, 1520, 850), 'both')], z=1.46, dy=45)

if __name__ == '__main__':
    names = sys.argv[1:] or list(SPECS)
    for n in names:
        out, aff = compose(SPECS[n])
        out.save(SC + 'n%s.jpg' % n, quality=90)
        print(n, out.size)
