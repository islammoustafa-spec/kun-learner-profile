import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
ROOT = '/home/user/kun-learner-profile'
RAW = f'{ROOT}/work/raw'
OUT = f'{ROOT}/output/grade 2/RAR'
SS = 2

def shift(a, dx, dy):
    out = np.zeros_like(a)
    h, w = a.shape
    xs0, xs1 = max(0, dx), min(w, w+dx); ys0, ys1 = max(0, dy), min(h, h+dy)
    out[ys0:ys1, xs0:xs1] = a[ys0-dy:ys1-dy, xs0-dx:xs1-dx]
    return out

def card(strip, scale=1.0, radius=10):
    """strip RGB PIL -> RGBA 3D-ish card (bevel + gloss), at SS scale."""
    w, h = int(strip.width*scale), int(strip.height*scale)
    s = strip.resize((w, h), Image.LANCZOS).convert('RGB')
    r = radius*SS
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w-1, h-1), r, fill=255)
    ma = np.asarray(m).astype(float)/255
    b = 4*SS
    hi = ma - np.minimum(ma, shift(ma, b, b)); lo = ma - np.minimum(ma, shift(ma, -b, -b))
    hi = np.asarray(Image.fromarray((hi*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.5*SS))).astype(float)/255
    lo = np.asarray(Image.fromarray((lo*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.5*SS))).astype(float)/255
    a = np.asarray(s).astype(float)
    yy = np.linspace(0, 1, h)[:, None, None]
    a = a*(1.06-0.14*yy)  # gloss gradient
    a = a*(1-0.45*lo[..., None]) + 255*0.55*hi[..., None]*(1)  # bevel
    a = np.clip(a, 0, 255).astype('uint8')
    im = Image.fromarray(a).convert('RGBA'); im.putalpha(m)
    return im

def put(canvas, face, cx, cy, angle=0, thick=9, shadow=1.0, light=(1, 1)):
    """paste face (rotated) centred at cx,cy on RGBA canvas with side thickness + soft shadow."""
    if angle: face = face.rotate(angle, resample=Image.BICUBIC, expand=True)
    x, y = int(cx-face.width/2), int(cy-face.height/2)
    al = face.split()[3]
    t = thick*SS
    # soft shadow
    pad = 60*SS
    sh = Image.new('L', (face.width+2*pad, face.height+2*pad), 0); sh.paste(al, (pad, pad))
    sh = sh.filter(ImageFilter.GaussianBlur(9*SS)).point(lambda v: int(v*0.55*shadow))
    canvas.paste(Image.new('RGBA', sh.size, (30, 20, 10, 255)), (x-pad+int(10*SS), y-pad+int(16*SS)), sh)
    tight = Image.new('L', (face.width+2*pad, face.height+2*pad), 0); tight.paste(al, (pad, pad))
    tight = tight.filter(ImageFilter.GaussianBlur(2.5*SS)).point(lambda v: int(v*0.6*shadow))
    canvas.paste(Image.new('RGBA', tight.size, (20, 12, 5, 255)), (x-pad+int(3*SS), y-pad+t+int(3*SS)), tight)
    # side / thickness: stack of offset copies
    side = Image.new('RGBA', face.size, (92, 72, 58, 255))
    for k in range(t, 0, -1):
        canvas.paste(side, (x, y+k), al)
    canvas.paste(face, (x, y), face)

def prep(name, orient):
    im = Image.open(f'{RAW}/rar_{name}.png').convert('RGB')
    tw, th = (1200, 900) if orient == 'v' else (900, 1200)
    # centre crop to aspect then resize
    ar = tw/th; w, h = im.size
    if w/h > ar: nw = int(h*ar); im = im.crop(((w-nw)//2, 0, (w-nw)//2+nw, h))
    else: nh = int(w/ar); im = im.crop((0, (h-nh)//2, w, (h-nh)//2+nh))
    return im.resize((tw, th), Image.LANCZOS)

def split(pic, orient, n):
    W, H = pic.size
    if orient == 'v': return [pic.crop((i*W//n, 0, (i+1)*W//n, H)) for i in range(n)]
    return [pic.crop((0, i*H//n, W, (i+1)*H//n)) for i in range(n)]

# ---------- answer picture: arrangement ----------
def arrangement(strips, orient, order, flip=(), hole=None, size=1024, maxdim=860, gap=7):
    """order: list of strip indices in position order. flip: positions shown rotated 180. hole: position index left empty."""
    n = len(strips); sw, sh = strips[0].size
    gp = gap
    if orient == 'v': tot_w, tot_h = n*sw+(n-1)*gp, sh
    else: tot_w, tot_h = sw, n*sh+(n-1)*gp
    sc = maxdim/max(tot_w, tot_h)
    cv = Image.new('RGBA', (size*SS, size*SS), (242, 242, 242, 255))
    Wp, Hp = tot_w*sc*SS, tot_h*sc*SS
    ox, oy = (size*SS-Wp)/2, (size*SS-Hp)/2 - 8*SS
    for pos in range(n):
        px = ox + (pos*(sw+gp)*sc*SS if orient == 'v' else 0)
        py = oy + (pos*(sh+gp)*sc*SS if orient == 'h' else 0)
        cw, ch = sw*sc*SS, sh*sc*SS
        if pos == hole:
            d = ImageDraw.Draw(cv)
            box = (px, py, px+cw, py+ch)
            d.rounded_rectangle(box, 10*SS, fill=(224, 224, 224, 255), outline=(206, 206, 206, 255), width=3*SS)
            continue
        s = strips[order[pos]]
        if pos in flip: s = s.rotate(180)
        f = card(s, scale=sc*SS)
        put(cv, f, px+f.width/2, py+f.height/2, 0, thick=7, shadow=0.7)
    return cv.convert('RGB').resize((size, size), Image.LANCZOS)

# ---------- scene ----------
def scene_bg(bgname):
    bg = Image.open(f'{RAW}/rar_bg_{bgname}.png').convert('RGB').resize((1672*SS, 941*SS), Image.LANCZOS)
    return bg.convert('RGBA')

def gold_glow(cv, box, rad=14):
    x0, y0, x1, y1 = [int(v) for v in box]
    g = Image.new('L', cv.size, 0); d = ImageDraw.Draw(g)
    d.rounded_rectangle((x0, y0, x1, y1), rad*SS, outline=255, width=14*SS)
    glow = g.filter(ImageFilter.GaussianBlur(22*SS)).point(lambda v: min(255, int(v*1.9)))
    cv.paste(Image.new('RGBA', cv.size, (255, 190, 30, 255)), (0, 0), glow)
    d2 = Image.new('L', cv.size, 0); ImageDraw.Draw(d2).rounded_rectangle((x0, y0, x1, y1), rad*SS, outline=255, width=7*SS)
    cv.paste(Image.new('RGBA', cv.size, (255, 190, 30, 255)), (0, 0), d2)

BGP = {'museum': (0.66, 0.40, 0.85), 'fossil': (0.70, 0.5, 1.0), 'cave': (0.68, 0.5, 1.0), 'ice': (0.72, 0.5, 1.0)}
def make_scene(bgname, strips, orient, perm, flipidx, tgt, out, cy=0.70):
    """perm: list of strip indices in shown order (left to right). flipidx: strip index (not position) shown upside down or None."""
    cv = scene_bg(bgname); n = len(strips); sw, sh = strips[0].size
    sc = tgt/(sh if orient == 'v' else sw)
    angles = [-4, 3, -3, 4]
    xs = np.linspace(0.5-0.28 if n > 2 else 0.5-0.12, 0.5+0.28 if n > 2 else 0.5+0.12, n)
    if n == 4: xs = np.linspace(0.2, 0.8, 4)
    yoff = [-18, 22, -10, 16]
    cy, cxo, spn = BGP[bgname]; xs = cxo + (np.array(xs)-0.5)*spn
    for pos in range(n):
        k = perm[pos]; s = strips[k]
        ang = angles[pos]
        if k == flipidx: s = s.rotate(180)
        f = card(s, scale=sc*SS)
        put(cv, f, xs[pos]*1672*SS, (cy*941+yoff[pos])*SS, ang, thick=9)
    cv = cv.convert('RGB').resize((1672, 941), Image.LANCZOS)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    cv.save(out, 'WEBP', quality=90)
    return cv

def make_we(bgname, strips, orient, out):
    cv = scene_bg(bgname); n = len(strips); sw, sh = strips[0].size
    # left: two pieces swapped & apart ; right: complete, gold frame
    sc = 380/ sh
    f0 = card(strips[1], scale=sc*SS); f1 = card(strips[0], scale=sc*SS)
    put(cv, f0, 215*SS, 660*SS, -4, thick=9); put(cv, f1, 520*SS, 680*SS, 4, thick=9)
    # complete picture on right, as two touching cards
    sc2 = 470/sh; g = 4
    fa = card(strips[0], scale=sc2*SS, radius=6); fb = card(strips[1], scale=sc2*SS, radius=6)
    wtot = fa.width+fb.width+g*SS; cxs = 1250*SS; cyy = 640*SS
    x0 = cxs-wtot/2
    box = (x0-18*SS, cyy-fa.height/2-18*SS, x0+wtot+18*SS, cyy+fa.height/2+18*SS)
    gold_glow(cv, box)
    put(cv, fa, x0+fa.width/2, cyy, 0, thick=7); put(cv, fb, x0+fa.width+g*SS+fb.width/2, cyy, 0, thick=7)
    cv = cv.convert('RGB').resize((1672, 941), Image.LANCZOS)
    cv.save(out, 'WEBP', quality=90)

# ---------- specs ----------
# id: (qnum, name, orient, n, bg, scene perm, flip strip idx, [(letter, kind, params)])
SPECS = {
 'G2-RAR-001': (307, 'boat', 'v', 2, 'museum', [1, 0], None, {'A': ('ok',), 'B': ('swap', 0, 1), 'C': ('miss', 1)}),
 'G2-RAR-002': (308, 'camel', 'v', 3, 'fossil', [2, 0, 1], None, {'A': ('swap', 0, 2), 'B': ('miss', 1), 'C': ('ok',)}),
 'G2-RAR-003': (309, 'lighthouse', 'h', 3, 'cave', [1, 2, 0], None, {'A': ('miss', 0), 'B': ('ok',), 'C': ('swap', 1, 2)}),
 'G2-RAR-004': (310, 'rocket', 'h', 3, 'ice', [2, 1, 0][::1], None, {'A': ('ok',), 'B': ('swap', 0, 1), 'C': ('miss', 2)}),
 'G2-RAR-005': (311, 'giraffe', 'h', 3, 'museum', [1, 2, 0], 2, {'A': ('swap', 0, 1), 'B': ('flip', 2), 'C': ('ok',)}),
 'G2-RAR-006': (312, 'palm', 'h', 3, 'fossil', [2, 0, 1], 0, {'A': ('flip', 0), 'B': ('ok',), 'C': ('swap', 1, 2)}),
 'G2-RAR-007': (313, 'train', 'v', 3, 'cave', [1, 0, 2], 1, {'A': ('ok',), 'B': ('swap', 0, 2), 'C': ('flip', 1)}),
 'G2-RAR-008': (314, 'elephant', 'v', 4, 'ice', [2, 0, 3, 1], None, {'A': ('swap', 1, 2), 'B': ('miss', 2), 'C': ('ok',)}),
 'G2-RAR-009': (315, 'ship', 'v', 4, 'museum', [3, 1, 0, 2], 3, {'A': ('flip', 3), 'B': ('ok',), 'C': ('swap', 0, 3)}),
 'G2-RAR-APP1': (316, 'fish', 'v', 2, 'fossil', [1, 0], None, {'A': ('ok',), 'B': ('swap', 0, 1), 'C': ('miss', 0)}),
}

def run(iid):
    q, name, orient, n, bg, perm, flipidx, answers = SPECS[iid]
    pic = prep(name, orient); strips = split(pic, orient, n)
    tgt = 430 if orient == 'v' else 400
    if n == 4: tgt = 400
    make_scene(bg, strips, orient, perm, flipidx, tgt, f'{OUT}/q{q}.webp')
    for L, spec in answers.items():
        order = list(range(n)); flip = (); hole = None
        if spec[0] == 'swap': order[spec[1]], order[spec[2]] = order[spec[2]], order[spec[1]]
        elif spec[0] == 'miss': hole = spec[1]
        elif spec[0] == 'flip': flip = (spec[1],)
        im = arrangement(strips, orient, order, flip, hole)
        im.save(f'{OUT}/q{q}-{L.lower()}.webp', 'WEBP', quality=92)
    print('done', iid)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for a in sys.argv[1:]:
        if a == 'WE':
            pic = prep('fish', 'v'); make_we('fossil', split(pic, 'v', 2), 'v', f'{OUT}/G2-RAR-WE.webp'); print('WE')
        else: run(a)
