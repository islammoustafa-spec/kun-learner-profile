import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
ROOT = '/home/user/kun-learner-profile'
RAW = f'{ROOT}/work/raw'
OUT = f'{ROOT}/output/grade 3/RAR'
WEDIR = f'{ROOT}/output/grade 3/WE'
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
    im = Image.open(f'{RAW}/g3rar_pic_{name}.png').convert('RGB')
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

# ---------- answer picture: arrangement (visible bbox centred, same zoom for a question) ----------
def arrangement(strips, orient, order, flip=(), hole=None, size=1024, maxdim=600, gap=7):
    n = len(strips); sw, sh = strips[0].size
    tot_w, tot_h = (n*sw+(n-1)*gap, sh) if orient == 'v' else (sw, n*sh+(n-1)*gap)
    sc = maxdim/max(tot_w, tot_h)
    cv = Image.new('RGBA', (size*SS, size*SS), (242, 242, 242, 255))
    cw, ch = sw*sc*SS, sh*sc*SS
    pos_list = list(range(n))  # footprint of the full picture, so a gap stays a visible gap
    def off(p): return p*((sw+gap) if orient == 'v' else (sh+gap))*sc*SS
    lo, hi = off(pos_list[0]), off(pos_list[-1]) + (cw if orient == 'v' else ch)
    span = hi-lo
    for pos in pos_list:
        if pos == hole: continue
        if orient == 'v':
            px = size*SS/2 - span/2 + (off(pos)-lo); py = size*SS/2 - ch/2
        else:
            px = size*SS/2 - cw/2; py = size*SS/2 - span/2 + (off(pos)-lo)
        s = strips[order[pos]]
        if pos in flip: s = s.rotate(180)
        f = card(s, scale=sc*SS)
        put(cv, f, px+f.width/2, py+f.height/2, 0, thick=7, shadow=0.35)
    return cv.convert('RGB').resize((size, size), Image.LANCZOS)

def scene_bg(bgname):
    return Image.open(f'{RAW}/g3rar_bg_{bgname}.png').convert('RGB').resize((1672*SS, 941*SS), Image.LANCZOS).convert('RGBA')

def gold_glow(cv, box, rad=14):
    x0, y0, x1, y1 = [int(v) for v in box]
    g = Image.new('L', cv.size, 0); ImageDraw.Draw(g).rounded_rectangle((x0, y0, x1, y1), rad*SS, outline=255, width=14*SS)
    glow = g.filter(ImageFilter.GaussianBlur(22*SS)).point(lambda v: min(255, int(v*1.9)))
    cv.paste(Image.new('RGBA', cv.size, (255, 190, 30, 255)), (0, 0), glow)
    d2 = Image.new('L', cv.size, 0); ImageDraw.Draw(d2).rounded_rectangle((x0, y0, x1, y1), rad*SS, outline=255, width=7*SS)
    cv.paste(Image.new('RGBA', cv.size, (255, 190, 30, 255)), (0, 0), d2)

# table centre (fractions) per background
TB = {'train': (0.5, 0.66), 'toy': (0.62, 0.63), 'green': (0.5, 0.64), 'bike': (0.6, 0.68), 'recycle': (0.5, 0.58),
      'fire': (0.6, 0.64), 'honey': (0.5, 0.7), 'bakery': (0.55, 0.72), 'market': (0.5, 0.72), 'sort': (0.55, 0.68)}

def layout(orient, n):
    """offsets (fractions of canvas) of piece centres around the table centre, display size"""
    if orient == 'v':   # tall strips: size by height
        xs = {2: [-0.12, 0.13], 3: [-0.2, 0.0, 0.21], 4: [-0.27, -0.09, 0.1, 0.28]}[n]
        ys = {2: [-0.02, 0.03], 3: [0.03, -0.03, 0.04], 4: [0.02, -0.04, 0.04, -0.02]}[n]
        return list(zip(xs, ys)), 400
    pts = {2: [(-0.17, -0.02), (0.17, 0.03)], 3: [(-0.22, -0.08), (0.22, -0.04), (0.0, 0.12)],
           4: [(-0.17, -0.08), (0.17, -0.05), (-0.16, 0.08), (0.18, 0.1)]}[n]
    return pts, {2: 470, 3: 400, 4: 380}[n]

ANG = [-4, 3, -3, 4]
def place_scene(cv, strips, orient, perm, flipidx, bg, order_pos=None):
    n = len(strips); sw, sh = strips[0].size
    pts, tgt = layout(orient, n)
    cx, cy = TB[bg]
    sc = tgt/(sh if orient == 'v' else sw)
    for pos in range(n):
        k = perm[pos]; s = strips[k]
        if k == flipidx: s = s.rotate(180)
        f = card(s, scale=sc*SS)
        put(cv, f, (cx+pts[pos][0])*1672*SS, (cy+pts[pos][1])*941*SS, ANG[pos], thick=9)

def make_scene(bg, strips, orient, perm, flipidx, out):
    cv = scene_bg(bg); place_scene(cv, strips, orient, perm, flipidx, bg)
    cv = cv.convert('RGB').resize((1672, 941), Image.LANCZOS)
    os.makedirs(os.path.dirname(out), exist_ok=True); cv.save(out, 'WEBP', quality=90)

def make_we(bg, strips, out):
    cv = scene_bg(bg); sh = strips[0].size[1]
    # left: two pieces apart (front piece = right half, back = left half), right: complete in gold glow
    sc = 360/sh
    put(cv, card(strips[1], scale=sc*SS), 0.20*1672*SS, 0.68*941*SS, -4, thick=9)
    put(cv, card(strips[0], scale=sc*SS), 0.42*1672*SS, 0.72*941*SS, 4, thick=9)
    sc2 = 440/sh; g = 4
    fa = card(strips[0], scale=sc2*SS, radius=6); fb = card(strips[1], scale=sc2*SS, radius=6)
    wtot = fa.width+fb.width+g*SS; cxs = 0.76*1672*SS; cyy = 0.62*941*SS; x0 = cxs-wtot/2
    gold_glow(cv, (x0-18*SS, cyy-fa.height/2-18*SS, x0+wtot+18*SS, cyy+fa.height/2+18*SS))
    put(cv, fa, x0+fa.width/2, cyy, 0, thick=7); put(cv, fb, x0+fa.width+g*SS+fb.width/2, cyy, 0, thick=7)
    cv = cv.convert('RGB').resize((1672, 941), Image.LANCZOS)
    os.makedirs(os.path.dirname(out), exist_ok=True); cv.save(out, 'WEBP', quality=90)

# id: (qnum, name, orient, n, bg, scene perm, flip strip idx, swap pair, flip answer idx, hole idx, {letter: kind})
S = {
 'G3-RAR-001': (321, 'tent', 'h', 2, 'train', [1, 0], None, (0, 1), 1, 0, 'ABCD', ['ok', 'swap', 'flip', 'miss']),
 'G3-RAR-002': (322, 'cactus', 'h', 3, 'toy', [2, 0, 1], None, (0, 2), 1, 1, 'ABCD', ['swap', 'flip', 'miss', 'ok']),
 'G3-RAR-003': (323, 'castle', 'h', 3, 'green', [1, 2, 0], None, (0, 2), 1, 1, 'ABCD', ['flip', 'miss', 'ok', 'swap']),
 'G3-RAR-004': (324, 'heli', 'v', 3, 'bike', [2, 0, 1], None, (0, 2), 1, 1, 'ABCD', ['miss', 'ok', 'swap', 'flip']),
 'G3-RAR-005': (325, 'penguin', 'h', 3, 'recycle', [1, 2, 0], 2, (0, 1), 1, 1, 'ABCD', ['ok', 'swap', 'flip', 'miss']),
 'G3-RAR-006': (326, 'snowman', 'h', 4, 'fire', [2, 0, 3, 1], None, (0, 3), 2, 1, 'ABCD', ['swap', 'flip', 'miss', 'ok']),
 'G3-RAR-007': (327, 'teddy', 'h', 4, 'honey', [1, 3, 0, 2], 1, (0, 3), 2, 1, 'ABCD', ['flip', 'miss', 'ok', 'swap']),
 'G3-RAR-008': (328, 'scooter', 'v', 4, 'bakery', [2, 0, 3, 1], 3, (0, 3), 2, 1, 'ABCD', ['miss', 'ok', 'swap', 'flip']),
 'G3-RAR-009': (329, 'windmill', 'h', 4, 'market', [3, 1, 0, 2], 0, (0, 3), 2, 2, 'ABCD', ['ok', 'swap', 'flip', 'miss']),
 'G3-RAR-APP1': (330, 'butterfly', 'h', 2, 'sort', [1, 0], None, (0, 1), 1, 0, 'ABCD', ['swap', 'flip', 'miss', 'ok']),
}
def run(iid, scene=True, answers=True):
    q, name, orient, n, bg, perm, flipidx, sw, fl, hole, letters, kinds = S[iid]
    strips = split(prep(name, orient), orient, n)
    if scene: make_scene(bg, strips, orient, perm, flipidx, f'{OUT}/q{q}.webp')
    if answers:
        for L, kd in zip(letters, kinds):
            order = list(range(n)); flip = (); h = None
            if kd == 'swap': order[sw[0]], order[sw[1]] = order[sw[1]], order[sw[0]]
            elif kd == 'miss': h = hole
            elif kd == 'flip': flip = (fl,)
            arrangement(strips, orient, order, flip, h).save(f'{OUT}/q{q}-{L.lower()}.webp', 'WEBP', quality=92)
    print('done', iid)
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for a in sys.argv[1:]:
        if a == 'WE': make_we('bike', split(prep('car', 'v'), 'v', 2), f'{WEDIR}/G3-RAR-WE.webp'); print('WE')
        else: run(a)
