import sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
sys.path.insert(0,'work/g11/ord'); import compose
from compose import bus,put,station,load
bg=load('WE'); station(bg)
W=420
for n,x in [('round',836-W-50),('square',836),('triangle',836+W+50)]:
    base=790; o=bus(n,W); pos=(x-W//2,base-o.height)
    if n=='triangle':
        pad=44; a=np.pad(np.asarray(o)[...,3]>40,pad); big=ndi.binary_dilation(a,iterations=24)
        gl=Image.fromarray((big*255).astype('uint8')).filter(ImageFilter.GaussianBlur(14))
        ring=Image.fromarray(((big&~ndi.binary_dilation(a,iterations=9))*255).astype('uint8')).filter(ImageFilter.GaussianBlur(2))
        bg.paste((255,190,30,255),(pos[0]-pad,pos[1]-pad),gl.point(lambda v:int(v*.75)))
        bg.paste((255,205,60,255),(pos[0]-pad,pos[1]-pad),ring)
    put(bg,n,x,base,W)
def card(x,y,ahead,behind,Wc=300,Hc=380):
    sh=Image.new('L',bg.size,0); ImageDraw.Draw(sh).rounded_rectangle((x+6,y+12,x+Wc+6,y+Hc+12),34,fill=110); sh=sh.filter(ImageFilter.GaussianBlur(14)); bg.paste((20,20,40,255),(0,0),sh)
    d=ImageDraw.Draw(bg); d.rounded_rectangle((x,y,x+Wc,y+Hc),34,fill=(255,255,255,255),outline=(60,50,106,255),width=6)
    a=bus(ahead,240); b=bus(behind,240)
    bg.alpha_composite(a,(x+(Wc-240)//2,y+28)); bg.alpha_composite(b,(x+(Wc-240)//2,y+Hc-28-b.height))
    cx=x+Wc//2; ym=(y+28+a.height+y+Hc-28-b.height)//2
    d.polygon([(cx,ym-22),(cx-28,ym+4),(cx-11,ym+4),(cx-11,ym+22),(cx+11,ym+22),(cx+11,ym+4),(cx+28,ym+4)],fill=(60,50,106,255))
card(40,30,'round','square'); card(1672-40-300,30,'square','triangle')
bg.convert('RGB').save('output/grade 11/WE/G11-ORD-WE.webp','WEBP',quality=90)
