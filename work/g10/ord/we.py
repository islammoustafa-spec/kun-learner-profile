import numpy as np, sys
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
sys.path.insert(0,'work/g10/ord'); import compose
bg=compose.load('work/raw/g10ordbg2_WE.png')
plane=compose.plane
W=360
for n,x in [('round',400),('square',836),('triangle',1272)]:
    o=plane(n,W); base=840; pos=(x-W//2,base-o.height); compose.shadow(bg,x,base-o.height*.1,W)
    if n=='triangle':
        pad=44; a=np.pad(np.asarray(o)[...,3]>40,pad); big=ndi.binary_dilation(a,iterations=24)
        gl=Image.fromarray((big*255).astype('uint8')).filter(ImageFilter.GaussianBlur(14))
        ring=Image.fromarray(((big&~ndi.binary_dilation(a,iterations=9))*255).astype('uint8')).filter(ImageFilter.GaussianBlur(2))
        bg.paste((255,190,30,255),(pos[0]-pad,pos[1]-pad),gl.point(lambda v:int(v*.75)))
        bg.paste((255,205,60,255),(pos[0]-pad,pos[1]-pad),ring)
    bg.alpha_composite(o,pos)
def card(x,y,ahead,behind,Wc=300,Hc=420):
    sh=Image.new('L',bg.size,0); ImageDraw.Draw(sh).rounded_rectangle((x+6,y+12,x+Wc+6,y+Hc+12),34,fill=110); sh=sh.filter(ImageFilter.GaussianBlur(14)); bg.paste((20,20,40,255),(0,0),sh)
    d=ImageDraw.Draw(bg); d.rounded_rectangle((x,y,x+Wc,y+Hc),34,fill=(255,255,255,255),outline=(60,50,106,255),width=6)
    a=plane(ahead,230); b=plane(behind,230)
    bg.alpha_composite(a,(x+(Wc-230)//2,y+30)); bg.alpha_composite(b,(x+(Wc-230)//2,y+Hc-30-b.height))
    cx=x+Wc//2; ym=(y+30+a.height+y+Hc-30-b.height)//2
    d.polygon([(cx,ym-24),(cx-30,ym+4),(cx-12,ym+4),(cx-12,ym+24),(cx+12,ym+24),(cx+12,ym+4),(cx+30,ym+4)],fill=(60,50,106,255))
card(40,40,'round','square'); card(1672-40-300,40,'square','triangle')
bg.convert('RGB').save('output/grade 10/WE/G10-ORD-WE.webp','WEBP',quality=90)
