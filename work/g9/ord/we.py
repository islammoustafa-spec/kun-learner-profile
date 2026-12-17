import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
import sys; sys.path.insert(0,'work/g9/ord'); import compose
bg=Image.open('work/raw/g9ordbg_WE2.png').convert('RGB').resize((1672,941),Image.LANCZOS).convert('RGBA')
compose.lines(bg,ylast=540,hwlast=560)
def ship(n,w):
    o=Image.open(f'work/g9/ord/ships/{n}_cut.png').convert('RGBA'); return o.resize((w,int(o.height*w/o.width)),Image.LANCZOS)
def shadow(x,base,w):
    sh=Image.new('L',bg.size,0); ImageDraw.Draw(sh).ellipse((x-w*.45,base-w*.05,x+w*.45,base+w*.06),fill=90)
    sh=sh.filter(ImageFilter.GaussianBlur(w*.04)); bg.paste((10,40,70,255),(0,0),sh)
W=420
for n,x in [('round',376),('square',836),('triangle',1296)]:
    o=ship(n,W); base=915; pos=(x-W//2,base-o.height); shadow(x,base-8,W)
    if n=='triangle':
        pad=44; a=np.pad(np.asarray(o)[...,3]>40,pad); big=ndi.binary_dilation(a,iterations=24)
        gl=Image.fromarray((big*255).astype('uint8')); gl=gl.filter(ImageFilter.GaussianBlur(14))
        ring=Image.fromarray(((big&~ndi.binary_dilation(a,iterations=9))*255).astype('uint8')).filter(ImageFilter.GaussianBlur(2))
        bg.paste((255,190,30,255),(pos[0]-pad,pos[1]-pad),gl.point(lambda v:int(v*.75)))
        bg.paste((255,205,60,255),(pos[0]-pad,pos[1]-pad),ring)
    bg.alpha_composite(o,pos)
def card(x,y,ahead,behind,W=300,H=420):
    sh=Image.new('L',bg.size,0); ImageDraw.Draw(sh).rounded_rectangle((x+6,y+12,x+W+6,y+H+12),34,fill=110); sh=sh.filter(ImageFilter.GaussianBlur(14)); bg.paste((20,20,40,255),(0,0),sh)
    d=ImageDraw.Draw(bg); d.rounded_rectangle((x,y,x+W,y+H),34,fill=(255,255,255,255),outline=(60,50,106,255),width=6)
    a=ship(ahead,190); b=ship(behind,190)
    bg.alpha_composite(a,(x+(W-190)//2,y+18)); bg.alpha_composite(b,(x+(W-190)//2,y+H-18-b.height))
    cx=x+W//2; ym=(y+18+a.height+y+H-18-b.height)//2
    d.polygon([(cx,ym-24),(cx-30,ym+4),(cx-12,ym+4),(cx-12,ym+24),(cx+12,ym+24),(cx+12,ym+4),(cx+30,ym+4)],fill=(60,50,106,255))
card(40,40,'round','square'); card(1672-40-300,40,'square','triangle')
bg.convert('RGB').save('output/grade 9/WE/G9-ORD-WE.webp','WEBP',quality=90)
