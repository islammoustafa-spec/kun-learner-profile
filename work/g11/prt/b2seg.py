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
