import sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
# usage: cut2.py grid.png outdir q letters [thr]
grid, outdir, q, letters = sys.argv[1:5]; thr = int(sys.argv[5]) if len(sys.argv) > 5 else 245
im = Image.open(grid).convert('RGB'); W = im.size[0]; h = W//2
for i, L in enumerate(letters):
    r, c = divmod(i, 2)
    t = im.crop((c*h+10, r*h+10, (c+1)*h-10, (r+1)*h-10)); a = np.asarray(t).astype(int)
    bg = np.median(np.concatenate([a[:20].reshape(-1,3), a[:,:20].reshape(-1,3)]), axis=0)
    m = (a.min(2) > bg.mean()+30) | ((a[:,:,2]-a[:,:,0]) > 60)
    m = ndi.binary_closing(m, iterations=6); m = ndi.binary_fill_holes(m); m = ndi.binary_opening(m, iterations=6)
    lab, n = ndi.label(m); sizes = ndi.sum(m, lab, range(1, n+1)); m = lab == (1+int(np.argmax(sizes)))
    m = ndi.binary_dilation(m, iterations=3)
    ys, xs = np.where(m); y0, y1, x0, x1 = ys.min(), ys.max()+1, xs.min(), xs.max()+1
    sd = max(x1-x0, y1-y0); x1 = x0+sd; y1 = y0+sd
    rr = Image.new('L', t.size, 0); ImageDraw.Draw(rr).rounded_rectangle((x0, y0, x1-1, y1-1), radius=int(sd*0.07), fill=255)
    alpha = rr.filter(ImageFilter.GaussianBlur(1.2))
    obj = t.copy(); obj.putalpha(alpha); obj = obj.crop((x0, y0, x1, y1))
    s = 760/max(obj.size); obj = obj.resize((int(obj.width*s), int(obj.height*s)), Image.LANCZOS)
    canvas = Image.new('RGB', (1024, 1024), (242,242,242)); ox = (1024-obj.width)//2; oy = (1024-obj.height)//2
    sh = Image.new('L', (1024,1024), 0); shadow = Image.new('L', (obj.width, 30), 0)
    ImageDraw.Draw(shadow).ellipse((0,0,obj.width,30), fill=70); sh.paste(shadow, (ox, oy+obj.height-15)); sh = sh.filter(ImageFilter.GaussianBlur(12))
    canvas.paste((150,150,150), (0,0), sh); canvas.paste(obj, (ox,oy), obj)
    canvas.save(f'{outdir}/{q}-{L}.webp', 'WEBP', quality=92); print(f'{q}-{L}', (x1-x0, y1-y0))
