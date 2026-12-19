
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
    _, bgfull = objmask(base0, [int(v) for v in grect], gmode, 55, ret_bg=True)
    pmk = Image.new('L', base0.size, 0)
    for pl_ in sp['poly']: ImageDraw.Draw(pmk).polygon(pl_, fill=255)
    mm = np.asarray(pmk) > 0
    if 'sat' in sp:
        hsv = np.asarray(base0.convert('HSV')).astype(float)
        sm = ndi.binary_closing(hsv[..., 1] / 255 > sp['sat'], structure=np.ones((7, 7)))
        sm = ndi.binary_fill_holes(sm)
        mm = mm & sm
        mm = ndi.binary_opening(mm, structure=np.ones((5, 5)))
    if sp.get('erode', 1): mm = ndi.binary_erosion(mm, structure=np.ones((3, 3)), iterations=sp.get('erode', 1))
    mm = ndi.binary_dilation(mm, structure=np.ones((3, 3)), iterations=1)
    # remove the old objects (+ their shadows) from the room before zooming
    a0 = np.asarray(base0).astype(float)
    dark = (bgfull.sum(axis=2) - a0.sum(axis=2)) > sp.get('shthr', .10) * bgfull.sum(axis=2)
    near = ndi.binary_dilation(mm, structure=np.ones((3, 3)), iterations=sp.get('shdil', 70))
    grx0, gry0, grx1, gry1 = [int(v) for v in grect]
    box_ = np.zeros(mm.shape, bool); box_[max(gry0, sp.get('fy', 760)):gry1, grx0:grx1] = True
    sh_ = ndi.binary_opening(dark & near & box_, structure=np.ones((3, 3)))
    gm = ndi.binary_dilation(mm, structure=np.ones((3, 3)), iterations=sp.get('gdil', 32)) | ndi.binary_dilation(sh_, structure=np.ones((3, 3)), iterations=4)
    from b2seg import rowreflect
    gbin = gm
    sx0, sx1 = sp['strip']
    rowR = ndi.uniform_filter1d(a0[:, sx0:sx1].mean(axis=1), 5, axis=0)
    if 'strip2' in sp:
        lx0, lx1 = sp['strip2']
        rowL = ndi.uniform_filter1d(a0[:, lx0:lx1].mean(axis=1), 5, axis=0)
        xc = (lx0 + lx1) / 2; xr = (sx0 + sx1) / 2
        t = np.clip((np.arange(a0.shape[1]) - xc) / (xr - xc), 0, 1)[None, :, None]
        refl = rowL[:, None, :] * (1 - t) + rowR[:, None, :] * t
        if 'splity' in sp:
            yy = np.arange(a0.shape[0]) < sp['splity']
            src_ = rowL if sp.get('hi', 'L') == 'L' else rowR
            refl[yy] = np.repeat(src_[yy][:, None, :], a0.shape[1], 1)
    else:
        refl = np.repeat(rowR[:, None, :], a0.shape[1], 1)
    hole_ = ndi.binary_dilation(gbin, structure=np.ones((3, 3)), iterations=2)
    ring = ndi.binary_dilation(hole_, structure=np.ones((3, 3)), iterations=18) & ~ndi.binary_dilation(hole_, structure=np.ones((3, 3)), iterations=6)
    rf = ring.astype(float); sgc = sp.get('csig', 34)
    den = ndi.gaussian_filter(rf, sgc)
    corr = np.stack([ndi.gaussian_filter((a0[..., c] - refl[..., c]) * rf, sgc) for c in range(3)], -1) / (den[..., None] + 1e-6)
    wgt = np.clip(den * 25, 0, 1)[..., None]
    refl = refl + corr * wgt * sp.get('corrw', 1.0)
    refl = refl + np.random.RandomState(3).normal(0, 1.3, refl.shape)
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
    room_clean.save(SC + 'rc%s.png' % sp['name'])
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
