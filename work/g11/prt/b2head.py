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