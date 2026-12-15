import sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
def flat(grid, pos, dst):
    im = Image.open(grid).convert('RGB'); h = im.size[0]//2; r, c = divmod(pos, 2)
    t = im.crop((c*h+8, r*h+8, (c+1)*h-8, (r+1)*h-8)); a = np.asarray(t).astype(float)
    # bg estimate from the tile border region ring, fitted as smooth plane+blur using pixels close to the median
    g = a.mean(2); med = np.median(np.concatenate([g[:30].ravel(), g[:, :30].ravel(), g[:, -30:].ravel()]))
    sat = np.abs(a[...,0]-a[...,1])+np.abs(a[...,1]-a[...,2])
    sm = ndi.gaussian_filter(g, 3); gy, gx = np.gradient(sm)
    ok = ((np.hypot(gx, gy) < 0.6) & (sat < 14)).astype(float)
    ok = ndi.binary_erosion(ok > 0, iterations=3).astype(float)
    num = ndi.gaussian_filter(g*ok, 60); den = ndi.gaussian_filter(ok, 60) + 1e-6
    bgm = num/den
    res = np.clip(a / bgm[..., None] * 242, 0, 255)
    Image.fromarray(res.astype("uint8")).resize((1024,1024), Image.LANCZOS).save(dst, 'WEBP', quality=92)
if __name__ == '__main__': flat(sys.argv[1], int(sys.argv[2]), sys.argv[3])
