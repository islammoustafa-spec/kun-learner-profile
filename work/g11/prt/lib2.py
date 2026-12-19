import numpy as np, random, math
from PIL import Image, ImageDraw, ImageFilter
S = 4
ZM = 1.0
def _z(v, lo=1): return max(lo, int(round(v*ZM)))
L = np.array([-0.45, -0.6, 0.66]); L /= np.linalg.norm(L)
H = L + np.array([0, 0, 1.0]); H /= np.linalg.norm(H)

def _fin(arr, mask, w, h, rot=0):
    a = np.dstack([np.clip(arr, 0, 255), mask * 255]).astype(np.uint8)
    im = Image.fromarray(a, 'RGBA').resize((w, h), Image.LANCZOS)
    if rot:
        pad = int(max(w, h) * .6)
        big = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); big.paste(im, (pad, pad))
        im = big.rotate(rot, resample=Image.BICUBIC)
        im = im.crop(im.getbbox())
    return im

def ellipsoid(w, h, col, spec=.5, rot=0, pattern=None, col2=None, k=0.0):
    w=_z(w); h=_z(h)
    W, Hh = w * S, h * S
    y, x = np.mgrid[0:Hh, 0:W]
    x = (x + .5) / W * 2 - 1; y = (y + .5) / Hh * 2 - 1
    r2 = x * x + y * y; m = (r2 <= 1).astype(float)
    nz = np.sqrt(np.clip(1 - r2, 0, 1))
    d = np.clip(x * L[0] + y * L[1] + nz * L[2], 0, 1)
    sp = np.clip(x * H[0] + y * H[1] + nz * H[2], 0, 1) ** 40 * spec
    sh = 0.50 + 0.62 * d
    base = np.zeros((Hh, W, 3)) + np.array(col, float)
    if pattern is not None and col2 is not None:
        t = pattern(x, y)[..., None]
        base = base * (1 - t) + np.array(col2, float) * t
    rgb = base * sh[..., None] + 255 * sp[..., None]
    # slight edge darkening
    rgb *= (1 - 0.25 * (r2 ** 3))[..., None]
    return _fin(rgb, m, w, h, rot)

def disc(w, col, holes=0, rot=0, thick=3, hole_col=(40, 38, 36), square=False, flat=0.78):
    w=_z(w); thick=_z(thick)
    h = int(w * flat); W = w * S; Hh = (h + thick) * S
    im = Image.new('RGBA', (W, Hh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    dark = tuple(int(c * .55) for c in col); lite = tuple(min(255, int(c * 1.18)) for c in col)
    box = (0, 0, W - 1, h * S - 1)
    def shape(b, c):
        if square: d.rounded_rectangle(b, radius=int(W * .12), fill=c)
        else: d.ellipse(b, fill=c)
    shape((0, thick * S, W - 1, Hh - 1), dark)
    shape(box, col)
    inset = int(W * .06)
    b2 = (inset, int(inset * flat), W - 1 - inset, h * S - 1 - int(inset * flat))
    if square: d.rounded_rectangle(b2, radius=int(W * .1), outline=lite, width=max(2, int(W * .05)))
    else: d.ellipse(b2, outline=lite, width=max(2, int(W * .05)))
    # glossy highlight
    d.ellipse((int(W * .15), int(h * S * .1), int(W * .5), int(h * S * .3)), fill=tuple(min(255, c + 60) for c in col))
    cx, cy = W // 2, h * S // 2
    if holes:
        pos = [(0, 0)] if holes == 1 else [(-.16, -.1), (.16, .1)] if holes == 2 else [(-.16, -.12), (.16, -.12), (-.16, .12), (.16, .12)]
        r = int(W * .06 if holes > 1 else W * .14)
        for px, py in pos:
            x0, y0 = cx + px * W, cy + py * h * S * 1.2
            d.ellipse((x0 - r, y0 - r * flat, x0 + r, y0 + r * flat), fill=hole_col)
    out = im.resize((w, h + thick), Image.LANCZOS)
    if rot:
        pad = w
        big = Image.new('RGBA', (w + 2 * pad, h + thick + 2 * pad), (0, 0, 0, 0)); big.paste(out, (pad, pad))
        out = big.rotate(rot, resample=Image.BICUBIC); out = out.crop(out.getbbox())
    return out

def poly_tile(w, sides, col, rot=0, thick=4, flat=.72):
    w=_z(w); thick=_z(thick)
    # projected regular polygon tile with thickness
    W = w * S; Hh = int((w * flat + thick) * S) + 4
    im = Image.new('RGBA', (W, Hh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    r = W / 2 - 2
    off = {4: math.pi / 4, 6: 0, 3: -math.pi / 2}[sides]
    pts = [(W / 2 + r * math.cos(off + 2 * math.pi * i / sides + math.radians(rot)),
            (Hh - thick * S) / 2 + r * flat * math.sin(off + 2 * math.pi * i / sides + math.radians(rot))) for i in range(sides)]
    dark = tuple(int(c * .55) for c in col); lite = tuple(min(255, int(c * 1.2)) for c in col)
    for t in range(thick * S, 0, -2):
        d.polygon([(x, y + t) for x, y in pts], fill=dark)
    d.polygon(pts, fill=col)
    d.line(pts + [pts[0]], fill=lite, width=max(2, int(W * .04)), joint='curve')
    d.polygon([(W / 2 + (x - W / 2) * .55, (Hh - thick * S) / 2 + (y - (Hh - thick * S) / 2) * .55 - 2) for x, y in pts], fill=tuple(min(255, int(c * 1.08)) for c in col))
    return im.crop(im.getbbox()).resize((max(1, int(im.crop(im.getbbox()).width / S)), max(1, int(im.crop(im.getbbox()).height / S))), Image.LANCZOS)

def rod(length, thick, col, head=1.9, rot=0, thread=False):
    length=_z(length); thick=_z(thick)
    # screw / nail lying: shaft + head, drawn horizontally then rotated
    W = (length + int(thick * head)) * S; Hh = int(thick * head * 1.4) * S
    im = Image.new('RGBA', (W, Hh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cy = Hh // 2; t = thick * S
    hd = int(thick * head * S)
    # shaft with vertical shading bands
    for i in range(t):
        f = 1 - abs((i - t / 2) / (t / 2))
        c = tuple(int(v * (0.55 + .6 * f)) for v in col)
        d.line([(hd // 2, cy - t // 2 + i), (W - 1, cy - t // 2 + i)], fill=c, width=1)
    # point
    d.polygon([(W - 1, cy - t // 2), (W - 1 - t, cy), (W - 1, cy + t // 2)], fill=tuple(int(v * .7) for v in col))
    if thread:
        for x in range(hd + t, W - t, max(3, int(t * .9))):
            d.line([(x, cy - t // 2), (x + t // 2, cy + t // 2)], fill=tuple(int(v * .5) for v in col), width=max(1, S // 2))
    d.ellipse((0, cy - hd // 2, hd, cy + hd // 2), fill=tuple(int(v * .6) for v in col))
    d.ellipse((S, cy - hd // 2 + S, hd - S, cy + hd // 2 - S), fill=col)
    d.ellipse((hd * .2, cy - hd * .4, hd * .55, cy - hd * .1), fill=tuple(min(255, v + 60) for v in col))
    out = im.resize((W // S, Hh // S), Image.LANCZOS)
    if rot:
        pad = 20
        big = Image.new('RGBA', (out.width + 2 * pad, out.height + 2 * pad), (0, 0, 0, 0)); big.paste(out, (pad, pad))
        out = big.rotate(rot, resample=Image.BICUBIC, expand=True); out = out.crop(out.getbbox())
    return out

def clip(w, col=(190, 196, 208), rot=0):
    w=_z(w)
    h = int(w * .42); W = w * S; Hh = h * S
    im = Image.new('RGBA', (W, Hh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lw = max(3, int(h * S * .11))
    dark = tuple(int(v * .5) for v in col)
    def loop(box, c):
        d.rounded_rectangle(box, radius=int(Hh * .4), outline=c, width=lw)
    for off, c in ((S, dark), (0, col)):
        loop((lw // 2, lw // 2 + off, W - lw, Hh - lw - 2 * S + off), c)
        loop((int(W * .2), int(Hh * .22) + off, int(W * .94), int(Hh * .78) - 2 * S + off), c)
    out = im.resize((w, h), Image.LANCZOS)
    if rot:
        pad = w // 2
        big = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); big.paste(out, (pad, pad))
        out = big.rotate(rot, resample=Image.BICUBIC); out = out.crop(out.getbbox())
    return out

def shell(w, striped, rot=0):
    w=_z(w)
    h = int(w * .85); W = w * S; Hh = h * S
    y, x = np.mgrid[0:Hh, 0:W]; x = (x + .5) / W * 2 - 1; y = (y + .5) / Hh * 2 - 1
    # fan: apex at bottom (0,0.85)
    ax, ay = x, y - 0.85
    rr = np.sqrt(ax ** 2 + ay ** 2); ang = np.arctan2(ax, -ay)
    m = ((rr <= 1.55 * (1 - 0.0 * np.abs(ang))) & (np.abs(ang) < 1.05) & (y < 0.9)).astype(float)
    m *= (rr <= 1.7).astype(float)
    m *= ((x ** 2 / 0.95 + (y + .1) ** 2 / 1.0) <= 1.0).astype(float)
    ridge = 0.5 + 0.5 * np.sin(ang * 18)
    nz = np.sqrt(np.clip(1 - 0.5 * (x ** 2 + y ** 2), 0, 1))
    d = np.clip(x * L[0] + y * L[1] + nz * L[2], 0, 1)
    sh = 0.62 + 0.5 * d
    if striped:
        base = np.array([236, 214, 170.]); dark = np.array([120, 66, 34.])
        t = (ridge > .55).astype(float)[..., None]
        rgb = (base * (1 - t) + dark * t) * sh[..., None]
    else:
        base = np.array([250, 246, 238.])
        rgb = base * (0.86 + 0.14 * ridge)[..., None] * sh[..., None]
    rgb += 40 * (np.clip(x * H[0] + y * H[1] + nz * H[2], 0, 1) ** 30)[..., None]
    return _fin(rgb, m, w, h, rot)

def clipmask_poly(size, poly, blur=0.8):
    m = Image.new('L', (size[0] * 2, size[1] * 2), 0)
    ImageDraw.Draw(m).polygon([(x * 2, y * 2) for x, y in poly], fill=255)
    return m.resize(size, Image.LANCZOS)

def pt_in(poly, x, y):
    n = len(poly); ins = False; j = n - 1
    for i in range(n):
        xi, yi = poly[i]; xj, yj = poly[j]
        if ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi + 1e-9) + xi): ins = not ins
        j = i
    return ins

def fill_region(base, poly, make, spacing, base_col, seed=1, jit=.45, shadow=True, rows_shade=True, margin=0, rect_bias=None):
    """Fill polygon with items; returns new image. make(rng,i)->RGBA sprite."""
    rng = random.Random(seed)
    layer = Image.new('RGBA', base.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.polygon(poly, fill=base_col + (255,))
    xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
    pts = []
    sy = spacing[1]; sx = spacing[0]
    y = min(ys) - sy * .3; r = 0
    while y < max(ys) + sy:
        x = min(xs) - sx * .3 + (sx / 2 if r % 2 else 0)
        while x < max(xs) + sx:
            px = x + rng.uniform(-jit, jit) * sx; py = y + rng.uniform(-jit, jit) * sy
            if pt_in(poly, px, py): pts.append((px, py))
            x += sx
        y += sy; r += 1
    pts.sort(key=lambda p: p[1])
    for i, (px, py) in enumerate(pts):
        sp = make(rng, i)
        if shadow:
            sh = Image.new('RGBA', sp.size, (0, 0, 0, 0))
            a = sp.split()[3].point(lambda v: int(v * .45))
            sh = Image.merge('RGBA', (Image.new('L', sp.size, 20), Image.new('L', sp.size, 14), Image.new('L', sp.size, 10), a))
            layer.alpha_composite(sh.filter(ImageFilter.GaussianBlur(1.2)), (int(px - sp.width / 2 + 2), int(py - sp.height / 2 + 3)))
        layer.alpha_composite(sp, (int(px - sp.width / 2), int(py - sp.height / 2)))
    m = clipmask_poly(base.size, poly)
    a = layer.split()[3]
    from PIL import ImageChops
    layer.putalpha(ImageChops.multiply(a, m))
    out = base.convert('RGBA'); out.alpha_composite(layer)
    return out.convert('RGB')

def rounded_mask(size, box, rad, excl=()):
    m = Image.new('L', (size[0] * 3, size[1] * 3), 0); d = ImageDraw.Draw(m)
    x0, y0, x1, y1 = [v * 3 for v in box]
    d.rounded_rectangle((x0, y0, x1, y1), radius=rad * 3, fill=255)
    for e in excl:
        d.rectangle([v * 3 for v in e], fill=0)
    return m.resize(size, Image.LANCZOS)

def transplant_window(room, dest_box, rad, src, src_box, excl=(), glass=0.0):
    sc = src.crop(src_box).resize((dest_box[2] - dest_box[0], dest_box[3] - dest_box[1]), Image.LANCZOS)
    layer = Image.new('RGB', room.size); layer.paste(sc, dest_box[:2])
    m = rounded_mask(room.size, dest_box, rad, excl)
    return Image.composite(layer, room, m)
