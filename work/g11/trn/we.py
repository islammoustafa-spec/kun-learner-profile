import sys; sys.path.insert(0,'work/g10/trn')
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import tiles3
W,H=1672,941
bg=Image.open('output/grade 11/TRN/q253.webp').convert('RGB').filter(ImageFilter.GaussianBlur(30))
bg=Image.blend(bg,Image.new('RGB',bg.size,(255,244,220)),0.5)
cv=bg.convert('RGBA')
objs=tiles3.extract('scarf')
def rib(c,w,h):
    o=objs[c].resize((w,h),Image.LANCZOS)
    if c=='white': o=tiles3.outline(o,3,(105,115,135))
    return o
def card(x,y,w,h):
    sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle((x+6,y+14,x+w+6,y+h+14),36,fill=110); sh=sh.filter(ImageFilter.GaussianBlur(14)); cv.paste((40,30,70,255),(0,0),sh)
    ImageDraw.Draw(cv).rounded_rectangle((x,y,x+w,y+h),36,fill=(255,252,244,255),outline=(60,50,106,255),width=8)
def put(o,x,y):
    sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).ellipse((x+o.width*.05,y+o.height-8,x+o.width*.95,y+o.height+10),fill=100); sh=sh.filter(ImageFilter.GaussianBlur(6)); cv.paste((60,40,20,255),(0,0),sh)
    cv.alpha_composite(o,(x,y))
def arrow(cx,top,s=36):
    pts=[(cx-s*.35,top),(cx+s*.35,top),(cx+s*.35,top+s*.6),(cx+s*.75,top+s*.6),(cx,top+s*1.3),(cx-s*.75,top+s*.6),(cx-s*.35,top+s*.6)]
    g=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g).polygon(pts,fill=(255,200,40,255)); cv.alpha_composite(g.filter(ImageFilter.GaussianBlur(10)))
    L=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L).polygon(pts,fill=(254,213,97,255),outline=(214,150,20,255)); cv.alpha_composite(L)
WD={'white':140,'green':100,'black':64}; base=372; HT=250
def pair(x,a,b):
    card(x,30,700,360)
    ax=x+170; bx=x+430
    ta,tb=rib(a,WD[a],HT),rib(b,WD[b],HT)
    put(ta,ax,base-ta.height); put(tb,bx,base-tb.height)
    arrow(ax+ta.width//2,base-ta.height-50)   # marks the wider
pair(100,'white','green'); pair(870,'green','black')
fx,fy,fw,fh=476,430,720,490; card(fx,fy,fw,fh)
y0=fy+fh-40; xs=[fx+110,fx+355,fx+530]; HB=370
for n,x in zip(['white','green','black'],xs):
    o=rib(n,int(WD[n]*1.3),HB)
    if n=='white':
        g=Image.new('RGBA',(W,H),(0,0,0,0)); box=(x-22,y0-o.height-22,x+o.width+22,y0+14)
        ImageDraw.Draw(g).rounded_rectangle(box,30,outline=(255,190,30,255),width=14); cv.alpha_composite(g.filter(ImageFilter.GaussianBlur(7)))
        ImageDraw.Draw(cv).rounded_rectangle(box,30,outline=(255,190,30,255),width=8)
    put(o,x,y0-o.height)
cv.convert('RGB').save('output/grade 11/WE/G11-TRN-WE.webp','WEBP',quality=90)
