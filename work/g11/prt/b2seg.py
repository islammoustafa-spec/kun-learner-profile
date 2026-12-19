import numpy as np
from scipy import ndimage as ndi
from PIL import Image

def rowbg(a, rect, mode='both'):
    x0, y0, x1, y1 = rect
    xa = max(0, x0 - 4); xb = min(a.shape[1] - 1, x1 + 4)
    L = a[y0:y1, max(0, xa - 8):xa + 1].mean(axis=1)
    R = a[y0:y1, xb:min(a.shape[1], xb + 9)].mean(axis=1)
    n = x1 - x0; t = np.linspace(0, 1, n)[None, :, None]
    if mode == 'L': return np.repeat(L[:, None, :], n, 1)
    if mode == 'R': return np.repeat(R[:, None, :], n, 1)
    return L[:, None, :] * (1 - t) + R[:, None, :] * t

def objmask(img, rect, mode='both', thr=55, minarea=1500, cthr=0.0, ret_bg=False):
    a = np.asarray(img).astype(float)
    x0, y0, x1, y1 = rect
    bg = rowbg(a, rect, mode)
    d = np.abs(a[y0:y1, x0:x1] - bg).sum(axis=2)
    m = d > thr
    if cthr > 0:
        pa = a[y0:y1, x0:x1]
        pn = pa / (np.linalg.norm(pa, axis=2, keepdims=True) + 1e-6); bn = bg / (np.linalg.norm(bg, axis=2, keepdims=True) + 1e-6)
        ch = np.linalg.norm(pn - bn, axis=2)
        m = m & (ch > cthr)
    m = ndi.median_filter(m.astype(np.uint8), size=5) > 0
    m = ndi.binary_closing(m, structure=np.ones((9, 9)))
    m = ndi.binary_fill_holes(m)
    m = ndi.binary_opening(m, structure=np.ones((5, 5)))
    lab, n = ndi.label(m)
    if n:
        sz = ndi.sum(m, lab, range(1, n + 1))
        keep = [i + 1 for i, s in enumerate(sz) if s >= minarea]
        m = np.isin(lab, keep)
    full = np.zeros(a.shape[:2], bool); full[y0:y1, x0:x1] = m
    if ret_bg:
        fb = a.copy(); fb[y0:y1, x0:x1] = bg
        return full, fb
    return full

def rowreflect(a, m):
    """fill masked pixels per row by reflecting the nearest clean pixels (keeps horizontal structure)"""
    out = a.copy(); h, w = m.shape
    for y in np.where(m.any(axis=1))[0]:
        row = m[y]
        d = np.diff(np.concatenate([[0], row.astype(int), [0]]))
        starts = np.where(d == 1)[0]; ends = np.where(d == -1)[0]
        for s, e in zip(starts, ends):
            n = e - s
            # clean space left / right
            ls = s; k = s
            while k > 0 and not row[k - 1]: k -= 1
            lc = s - k
            k2 = e
            while k2 < w and not row[k2]: k2 += 1
            rc = k2 - e
            if lc >= rc and lc > 4:
                for i in range(n):
                    j = s - 1 - (i % (2 * lc)) if (i % (2 * lc)) < lc else s - lc + ((i % (2 * lc)) - lc)
                    out[y, s + i] = a[y, max(0, min(w - 1, j))]
            elif rc > 4:
                for i in range(n):
                    t = i % (2 * rc)
                    j = e + t if t < rc else e + (2 * rc - 1 - t)
                    out[y, s + i] = a[y, max(0, min(w - 1, j))]
    return out

def hullmask(m, pad=4, minarea=3000):
    from scipy.spatial import ConvexHull
    from PIL import ImageDraw
    lab, n = ndi.label(m)
    out = Image.new('L', (m.shape[1], m.shape[0]), 0); d = ImageDraw.Draw(out)
    for i in range(1, n + 1):
        ys, xs = np.where(lab == i)
        if len(xs) < minarea: continue
        pts = np.stack([xs, ys], 1)
        if len(pts) > 20000: pts = pts[::max(1, len(pts) // 20000)]
        hv = ConvexHull(pts)
        d.polygon([tuple(pts[k]) for k in hv.vertices], fill=255)
    a = np.asarray(out) > 0
    return ndi.binary_dilation(a, structure=np.ones((3, 3)), iterations=pad)
