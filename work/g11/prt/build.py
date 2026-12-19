import sys, random
sys.path.insert(0, 'work/g11/prt')
from lib import *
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
        col = a[y, sx - 3:sx + 3].mean(0)
        a[y, x0:x1] = col
    im.paste(Image.fromarray(a.astype(np.uint8)), (0, 0))
    return im

def pick(cols):
    return lambda rng: rng.choice(cols)

# ---------- item makers
SEEDC = [(214, 170, 100), (150, 100, 55), (232, 208, 150), (120, 150, 72), (180, 120, 60)]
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

# ---------- 131 delta (room G=q132, flipped)
def s131():
    im = load(O10 % 132)
    patch_up(im, (200, 594, 470, 610), 760); patch_up(im, (480, 594, 715, 611), 760)
    im = fill_region(im, [(256, 610), (454, 610), (446, 647), (196, 647)], mk_seed, (11, 8), (150, 105, 60), seed=3)
    im = fill_region(im, [(502, 611), (704, 611), (706, 647), (460, 647)], mk_seed, (11, 8), (150, 105, 60), seed=4)
    im = flip(im)
    return win(im, (432, 128, 1262, 572), 4, 'g10prt_137b.png', (732, 117, 1295, 418))

# ---------- 132 pass (room A=q137)
def s132():
    im = load(O10 % 137)
    polys = [[(279, 424), (428, 424), (398, 511), (218, 511)], [(457, 424), (613, 424), (597, 511), (416, 511)], [(642, 424), (802, 424), (791, 511), (617, 511)]]
    for k, p in enumerate(polys):
        im = fill_region(im, p, mk_bead, (12, 9), (90, 60, 40), seed=10 + k)
    return win(im, (345, 117, 1295, 455), 4, 'g10prt_138.png', (420, 122, 1258, 380), excl=[(200, 418, 815, 470), (1180, 440, 1300, 470)])

# ---------- 133 coral (room D=q140)
def s133():
    im = load(O10 % 140)
    patch_up(im, (250, 512, 480, 529), 820); patch_up(im, (530, 512, 765, 529), 820)
    im = fill_region(im, [(258, 529), (476, 529), (428, 593), (184, 593)], mk_screw, (13, 9), (110, 80, 50), seed=5)
    im = fill_region(im, [(536, 529), (760, 529), (751, 593), (500, 593)], mk_screw, (13, 9), (110, 80, 50), seed=6)
    return win(im, (378, 185, 1282, 462), 55, 'g10prt_139.png', (322, 150, 1348, 465))

# ---------- 134 polar (room I=q134)
def s134():
    im = load(O10 % 134)
    return win(im, (262, 182, 1445, 520), 4, 'g10prt_140.png', (378, 190, 1280, 448))

# ---------- 135 canyon (room J flipped = q135)
def s135():
    im = load(O10 % 135)
    im = fill_region(im, [(407, 536), (627, 536), (597, 638), (354, 636)], mk_round, (31, 22), (70, 72, 78), seed=7)
    im = fill_region(im, [(652, 536), (876, 536), (886, 636), (625, 636)], mk_square, (31, 22), (70, 72, 78), seed=8)
    im = flip(im)
    return win(im, (202, 85, 1447, 520), 42, 'g9prt_q133_v5.png', (355, 150, 1315, 480))

# ---------- 136 boardwalk (room F=q131)
def s136():
    im = load(O10 % 131)
    b1 = [(202, 516), (235, 498), (270, 488), (310, 488), (350, 497), (395, 507), (430, 516), (359, 593), (109, 593)]
    b2 = [(465, 519), (495, 508), (530, 502), (560, 494), (600, 498), (650, 508), (693, 519), (656, 593), (406, 593)]
    im = fill_region(im, b1, marble(10), (21, 15), (60, 50, 70), seed=9)
    im = fill_region(im, b2, marble(19), (36, 26), (60, 50, 70), seed=11)
    return im

# ---------- 137 wind (room G=q132)
def s137():
    im = load(O10 % 132)
    patch_up(im, (200, 594, 470, 610), 760); patch_up(im, (480, 594, 715, 611), 760)
    im = fill_region(im, [(256, 610), (454, 610), (446, 647), (196, 647)], tile(4, 30), (24, 17), (120, 90, 60), seed=12)
    im = fill_region(im, [(502, 611), (606, 611), (606, 647), (462, 647)], tile(6, 30), (24, 17), (120, 90, 60), seed=13)
    im = fill_region(im, [(606, 611), (704, 611), (706, 647), (606, 647)], tile(3, 30), (24, 17), (120, 90, 60), seed=14)
    return im

# ---------- 139 telescopes (room C=q139)
def s139():
    im = load(O10 % 139)
    bx = [[(270, 545), (370, 540), (405, 560), (410, 582), (285, 586), (272, 560)],
          [(408, 552), (430, 538), (500, 540), (540, 563), (539, 580), (440, 583)],
          [(530, 548), (560, 540), (610, 538), (648, 552), (648, 575), (560, 582)]]
    ws = [12, 18, 26]
    for k, p in enumerate(bx):
        im = fill_region(im, p, clips(ws[k]), (ws[k] * .9, ws[k] * .55), (210, 210, 215) if k == 0 else (200, 170, 70) if k == 1 else (60, 100, 150), seed=20 + k)
    return win(im, (322, 133, 1348, 510), 5, 'g10prt_134.png', (300, 182, 1220, 520), excl=[(230, 498, 700, 512)])

# ---------- 140 cave (room J)
def s140():
    im = load(O10 % 135)
    im = fill_region(im, [(407, 536), (627, 536), (597, 638), (354, 636)], mk_shell_w, (27, 21), (90, 90, 95), seed=15)
    im = fill_region(im, [(652, 536), (876, 536), (886, 636), (625, 636)], mk_shell_s, (27, 21), (90, 90, 95), seed=16)
    return im

if __name__ == '__main__':
    names = sys.argv[1:] or ['131', '132', '133', '134', '135', '136', '137', '139', '140']
    for n in names:
        im = globals()['s' + n]()
        im.save(OUT + 'q%s.webp' % n, 'WEBP', quality=90)
        im.save('/tmp/claude-0/s/365946204365/scratchpad/p%s.jpg' % n, quality=88)
        print(n, im.size)
