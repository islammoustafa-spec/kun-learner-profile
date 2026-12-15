from PIL import Image, ImageDraw, ImageFilter
import numpy as np
S = 3; T = 1024
def card(big):
    N = 1024*S; im = Image.new('RGB', (N, N), (242, 242, 242))
    cw = 560*S; ch = 700*S; x0 = (N-cw)//2; y0 = (N-ch)//2 - 10*S; r = 70*S
    # shadow
    sh = Image.new('L', (N, N), 0); ImageDraw.Draw(sh).rounded_rectangle((x0+16*S, y0+ch-34*S, x0+cw-6*S, y0+ch+12*S), 24*S, fill=95)
    sh = sh.filter(ImageFilter.GaussianBlur(18*S)); im.paste((130, 130, 130), (0, 0), sh)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x0, y0, x0+cw, y0+ch), r, fill=(214, 204, 188))
    d.rounded_rectangle((x0+8*S, y0+6*S, x0+cw-8*S, y0+ch-16*S), r-8*S, fill=(250, 245, 234))
    d.rounded_rectangle((x0+30*S, y0+28*S, x0+cw-30*S, y0+ch-38*S), r-40*S, outline=(70, 58, 120), width=7*S)  # thin inset line
    # disc
    cx = x0+cw//2; cy = y0+ch//2-14*S
    R = int((0.33 if big else 0.085)*cw)
    # shadow under disc
    ds = Image.new('L', (N, N), 0); ImageDraw.Draw(ds).ellipse((cx-R+10*S, cy-R+16*S, cx+R+10*S, cy+R+16*S), fill=110)
    ds = ds.filter(ImageFilter.GaussianBlur(9*S)); im.paste((120, 110, 100), (0, 0), ds)
    d = ImageDraw.Draw(im)
    th = max(10, int(R*0.12))
    d.ellipse((cx-R, cy-R+th, cx+R, cy+R+th), fill=(205, 150, 20))  # side
    d.ellipse((cx-R, cy-R, cx+R, cy+R), fill=(254, 209, 40))         # top
    d.ellipse((cx-R+int(R*.08), cy-R+int(R*.08), cx+R-int(R*.08), cy+R-int(R*.08)), fill=(255, 214, 70))
    hl = Image.new('L', (N, N), 0); ImageDraw.Draw(hl).ellipse((cx-int(R*.7), cy-int(R*.8), cx+int(R*.1), cy-int(R*.15)), fill=70)
    hl = hl.filter(ImageFilter.GaussianBlur(R*0.25)); im.paste((255, 245, 190), (0, 0), hl)
    return im.resize((T, T), Image.LANCZOS)
O = 'output/grade 3/ODD'
for L, big in zip('abcd', [True, False, True, True]):
    card(big).save(f'{O}/q22-{L}.webp', 'WEBP', quality=92)
