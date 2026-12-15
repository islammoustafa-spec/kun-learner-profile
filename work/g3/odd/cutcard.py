import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
grid, outdir, q = sys.argv[1:4]
im = Image.open(grid).convert('RGB'); W = im.size[0]; h = W//2
tiles = []
for i in range(4):
    r, c = divmod(i, 2)
    t = im.crop((c*h+6, r*h+6, (c+1)*h-6, (r+1)*h-6)); a = np.asarray(t).astype(int)
    m = (a[...,0] < 100) & (a[...,1] < 85) & (a[...,2] < 160) & (a[...,2] > a[...,0] + 15)
    m = ndi.binary_closing(m, iterations=3)
    lab, n = ndi.label(m); sz = ndi.sum(m, lab, range(1, n+1)); m = lab == (1+int(np.argmax(sz)))
    ys, xs = np.where(m); box = (xs.min(), ys.min(), xs.max()+1, ys.max()+1)
    tiles.append((t, box))
ws = [b[2]-b[0] for _, b in tiles]; hs = [b[3]-b[1] for _, b in tiles]
asp = float(np.median([hh/ww for ww, hh in zip(ws, hs)]))
TW = 700; TH = int(TW*asp)
print(q, 'aspect', round(asp, 3), list(zip(ws, hs)))
for i, (t, box) in enumerate(tiles):
    L = 'abcd'[i]
    card = t.crop(box).resize((TW*2, TH*2), Image.LANCZOS)
    rad = int(0.11*TW*2)
    mk = Image.new('L', card.size, 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, card.width-1, card.height-1), rad, fill=255)
    mk = mk.resize((TW, TH), Image.LANCZOS); card = card.resize((TW, TH), Image.LANCZOS)
    canvas = Image.new('RGB', (1024, 1024), (242, 242, 242))
    ox, oy = (1024-TW)//2, (1024-TH)//2 - 8
    sh = Image.new('L', (1024, 1024), 0); ImageDraw.Draw(sh).rounded_rectangle((ox+14, oy+TH-30, ox+TW-6, oy+TH+14), 20, fill=85)
    sh = sh.filter(ImageFilter.GaussianBlur(16)); canvas.paste((140, 140, 140), (0, 0), sh)
    canvas.paste(card, (ox, oy), mk); canvas.save(f'{outdir}/{q}-{L}.webp', 'WEBP', quality=92)
