import sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
def cut(grid, outdir, q, letters, T=14):
    im = Image.open(grid).convert('RGB'); h = im.size[0]//2
    for i, L in enumerate(letters):
        r, c = divmod(i, 2)
        t = im.crop((c*h+14, r*h+14, (c+1)*h-14, (r+1)*h-14)); a = np.asarray(t).astype(float)
        # background plane fit from border strip
        H, W = a.shape[:2]; yy, xx = np.mgrid[0:H, 0:W]
        bm = np.zeros((H, W), bool); bm[:25] = bm[-25:] = True; bm[:, :25] = bm[:, -25:] = True
        A = np.stack([xx[bm], yy[bm], np.ones(bm.sum())], 1)
        bg = np.zeros_like(a)
        for k in range(3):
            co = np.linalg.lstsq(A, a[..., k][bm], rcond=None)[0]
            bg[..., k] = co[0]*xx + co[1]*yy + co[2]
        d = np.abs(a-bg).sum(2); d = ndi.gaussian_filter(d, 1.5)
        m = d > T; m = ndi.binary_opening(m, iterations=2)
        m = ndi.binary_dilation(m, iterations=6); m = ndi.binary_fill_holes(m)
        lab, n = ndi.label(m); s = ndi.sum(m, lab, range(1, n+1)); m = lab == (1+int(np.argmax(s)))
        ys, xs = np.where(m); y0, y1, x0, x1 = ys.min(), ys.max()+1, xs.min(), xs.max()+1
        pad = 40
        y0, x0 = max(0, y0-pad), max(0, x0-pad); y1, x1 = min(H, y1+pad), min(W, x1+pad)
        obj = t.crop((x0, y0, x1, y1))
        # flatten panel background to F2F2F2 away from object via soft mask
        soft = Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(14)).crop((x0, y0, x1, y1))
        flat = Image.new('RGB', obj.size, (242, 242, 242)); obj = Image.composite(obj, flat, soft)
        s_ = min(1.0, 900/max(obj.size))
        if s_ < 1: obj = obj.resize((int(obj.width*s_), int(obj.height*s_)), Image.LANCZOS)
        canvas = Image.new('RGB', (1024, 1024), (242, 242, 242)); canvas.paste(obj, ((1024-obj.width)//2, (1024-obj.height)//2))
        canvas.save(f'{outdir}/{q}-{L}.webp', 'WEBP', quality=92); print(q, L, obj.size)
if __name__ == '__main__': cut(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4])
