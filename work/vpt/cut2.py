import sys, os
sys.path.insert(0, '/home/user/kun-learner-profile/work')
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
INS = int(os.environ.get('INS', 8))
CLOSE = int(os.environ.get('CLOSE', 0))
THR = float(os.environ.get('THR', 6))
def cut(grid, outdir, q, letters):
    os.makedirs(outdir, exist_ok=True)
    im = Image.open(grid).convert('RGB'); W, H = im.size; h = W // 2
    for i, L in enumerate(letters):
        r, c = divmod(i, 2)
        t = im.crop((c*h+INS, r*h+INS, (c+1)*h-INS, (r+1)*h-INS)); a = np.asarray(t).astype(float)
        bg = np.median(np.concatenate([a[:20].reshape(-1, 3), a[:, :20].reshape(-1, 3)]), axis=0)
        g = ndi.gaussian_filter(a.sum(2), 1.0)
        gm = np.hypot(ndi.sobel(g, 0), ndi.sobel(g, 1)) / 8.0
        edge = ndi.binary_dilation(gm > THR, iterations=2)
        lab0, n0 = ndi.label(~edge)
        border = np.unique(np.concatenate([lab0[0], lab0[-1], lab0[:, 0], lab0[:, -1]]))
        bgm = np.isin(lab0, border[border > 0])
        m = ~bgm
        if CLOSE: m = ndi.binary_closing(m, iterations=CLOSE, border_value=0)
        m = ndi.binary_opening(m, iterations=2); m = ndi.binary_fill_holes(m)
        lab, n = ndi.label(m); sizes = ndi.sum(m, lab, range(1, n+1))
        keep = [k+1 for k, s in enumerate(sizes) if s > 0.04*sizes.max()]
        bl = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
        k2 = [k for k in keep if k not in bl]
        if k2: keep = k2
        m = np.isin(lab, keep)
        ys, xs = np.where(m); y0, y1, x0, x1 = ys.min(), ys.max()+1, xs.min(), xs.max()+1
        alpha = Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.5))
        obj = t.copy(); obj.putalpha(alpha); obj = obj.crop((x0, y0, x1, y1))
        s = min(1.0, 880/max(obj.size))
        if s < 1: obj = obj.resize((int(obj.width*s), int(obj.height*s)), Image.LANCZOS)
        canvas = Image.new('RGB', (1024, 1024), (242, 242, 242)); ox = (1024-obj.width)//2; oy = (1024-obj.height)//2
        sh = Image.new('L', (1024, 1024), 0); shadow = Image.new('L', (obj.width, 28), 0)
        ImageDraw.Draw(shadow).ellipse((0, 0, obj.width, 28), fill=70); sh.paste(shadow, (ox, oy+obj.height-14)); sh = sh.filter(ImageFilter.GaussianBlur(10))
        canvas.paste((150, 150, 150), (0, 0), sh); canvas.paste(obj, (ox, oy), obj)
        canvas.save(f'{outdir}/{q}-{L}.webp', 'WEBP', quality=92); print(f'{q}-{L}', obj.size, len(keep))
if __name__ == '__main__': cut(*sys.argv[1:5])
