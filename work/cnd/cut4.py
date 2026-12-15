import sys, os, numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
def cut(grid, outdir, q, letters, T=9, D=198):
    im = Image.open(grid).convert('RGB'); W = im.size[0]; h = W//2
    for i, L in enumerate(letters):
        r, c = divmod(i, 2)
        t = im.crop((c*h+8, r*h+8, (c+1)*h-8, (r+1)*h-8)); a = np.asarray(t).astype(float)
        bg = np.median(np.concatenate([a[:20].reshape(-1,3), a[:, :20].reshape(-1,3)]), axis=0)
        s = np.asarray(t.filter(ImageFilter.GaussianBlur(2))).astype(float)
        gy, gx = np.gradient(s, axis=(0,1)); g = np.sqrt((gx**2+gy**2).sum(2))
        sat = np.abs(a[...,0]-a[...,1])+np.abs(a[...,1]-a[...,2]); v = a.mean(2)
        cand = (g < T) & (sat < 14) & (v < D) & (v > 40)
        cand0 = cand; cand = ndi.binary_erosion(cand, iterations=4, border_value=1)
        lab, n = ndi.label(cand)
        border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:,0], lab[:,-1]]))) - {0}
        bgm = np.isin(lab, list(border)); bgm = ndi.binary_dilation(bgm, iterations=5) & cand0
        m = ~bgm
        if os.environ.get('NEUTRAL'): m &= ~((sat < 48) & (v < 225) & (v > 60))
        m = ndi.binary_opening(m, iterations=1); m = ndi.binary_closing(m, iterations=2)
        lab, n = ndi.label(m); sizes = ndi.sum(m, lab, range(1, n+1)); m = np.isin(lab, [i+1 for i,s in enumerate(sizes) if s > 0.02*sizes.max()])
        hh = ndi.binary_fill_holes(m) & ~m; hl,hn = ndi.label(hh); hs = ndi.sum(hh, hl, range(1,hn+1)); m |= np.isin(hl,[i+1 for i,x in enumerate(hs) if x<150])
        ys, xs = np.where(m); y0,y1,x0,x1 = ys.min(), ys.max()+1, xs.min(), xs.max()+1
        alpha = Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))
        obj = t.copy(); obj.putalpha(alpha); obj = obj.crop((x0,y0,x1,y1))
        sc = min(1.0, 840/max(obj.size))
        if sc < 1: obj = obj.resize((int(obj.width*sc), int(obj.height*sc)), Image.LANCZOS)
        canvas = Image.new('RGB', (1024,1024), (242,242,242)); ox=(1024-obj.width)//2; oy=(1024-obj.height)//2-10
        sh = Image.new('L',(1024,1024),0); shadow = Image.new('L',(obj.width,28),0)
        ImageDraw.Draw(shadow).ellipse((int(obj.width*.1),0,int(obj.width*.9),28), fill=70); sh.paste(shadow,(ox,oy+obj.height-10)); sh = sh.filter(ImageFilter.GaussianBlur(10))
        canvas.paste((150,150,150),(0,0),sh); canvas.paste(obj,(ox,oy),obj)
        canvas.save(f'{outdir}/{q}-{L}.webp','WEBP',quality=92); print(f'{q}-{L}', obj.size)
if __name__=='__main__':
    cut(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4], *(float(x) for x in sys.argv[5:]))
