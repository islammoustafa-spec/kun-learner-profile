"""Draw 3 blank cards pairs on the AI board. usage: draw.py bg.png out.webp x0 y0 x1 y1 [we]
(x0..y1 = board inner area in 1672x941 coordinates)"""
import sys
from PIL import Image, ImageDraw, ImageFilter
S=3
def rr(sz,r,fill,outline=None,w=0):
    im=Image.new('RGBA',(sz[0]*S,sz[1]*S),(0,0,0,0));d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,sz[0]*S-1,sz[1]*S-1),r*S,fill=fill,outline=outline,width=w*S);return im
def shade(canvas,box,r,off=8,blur=9,a=110):
    x0,y0,x1,y1=box;sh=Image.new('L',canvas.size,0)
    ImageDraw.Draw(sh).rounded_rectangle((x0+3,y0+off,x1+3,y1+off),r,fill=a)
    sh=sh.filter(ImageFilter.GaussianBlur(blur));canvas.paste((60,35,15),(0,0),sh)
def card(canvas,x,y,w,h,gold=False):
    r=22
    if gold:
        g=Image.new('RGBA',canvas.size,(0,0,0,0));ImageDraw.Draw(g).rounded_rectangle((x-14,y-14,x+w+14,y+h+14),r+12,fill=(255,190,30,230))
        g=g.filter(ImageFilter.GaussianBlur(16));canvas.alpha_composite(g)
    shade(canvas,(x,y,x+w,y+h),r)
    c=rr((w,h),r,(252,252,250,255),(215,210,200,255),3)
    # soft top gloss / bottom shade
    d=ImageDraw.Draw(c);d.rounded_rectangle((6*S,h*S-26*S,w*S-7*S,h*S-6*S),12*S,fill=(228,222,212,255))
    d.rounded_rectangle((6*S,6*S,w*S-7*S,h*S-22*S),16*S,fill=(255,255,254,255))
    c=c.resize((w,h),Image.LANCZOS);canvas.alpha_composite(c,(x,y))
    if gold:
        ImageDraw.Draw(canvas).rounded_rectangle((x-5,y-5,x+w+5,y+h+5),r+5,outline=(255,190,30,255),width=7)
def dashed(canvas,x,y,w,h):
    shade(canvas,(x,y,x+w,y+h),22,off=3,blur=6,a=50)
    L=Image.new('RGBA',(w*S,h*S),(0,0,0,0));d=ImageDraw.Draw(L)
    d.rounded_rectangle((0,0,w*S-1,h*S-1),22*S,fill=(255,255,255,120))
    import math
    # dashed outline along rounded rect: sample path
    r=22*S;W=w*S;H=h*S;pts=[]
    def arc(cx,cy,a0):
        for i in range(0,31):
            a=math.radians(a0+i*3);pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    pts.append((r,0));pts.append((W-r,0));arc(W-r,r,-90);pts.append((W,H-r));arc(W-r,H-r,0)
    pts.append((r,H));arc(r,H-r,90);pts.append((0,r));arc(r,r,180);pts.append((r,0))
    # walk
    import itertools
    dash,gap=28*S,18*S;pos=0;on=True;seg=[]
    for (ax,ay),(bx,by) in zip(pts,pts[1:]):
        l=math.hypot(bx-ax,by-ay);t=0
        while t<l:
            step=min((dash if on else gap)-pos,l-t)
            if on:d.line((ax+(bx-ax)*t/l,ay+(by-ay)*t/l,ax+(bx-ax)*(t+step)/l,ay+(by-ay)*(t+step)/l),fill=(255,255,255,255),width=7*S)
            t+=step;pos+=step
            if pos>=(dash if on else gap)-1e-6:on=not on;pos=0
    L=L.resize((w,h),Image.LANCZOS);canvas.alpha_composite(L,(x,y))
def arrow(canvas,x,y,w,h,col=(60,50,106,255)):
    A=Image.new('RGBA',(w*S,h*S),(0,0,0,0));d=ImageDraw.Draw(A)
    W,H=w*S,h*S;sh=int(H*.30)
    pts=[(0,H/2-sh/2),(W*.55,H/2-sh/2),(W*.55,0),(W,H/2),(W*.55,H),(W*.55,H/2+sh/2),(0,H/2+sh/2)]
    d.polygon(pts,fill=col)
    d.polygon([(0,H/2-sh/2),(W*.55,H/2-sh/2),(W*.55,0),(W,H/2),(W*.55,H*.1+0), (W*.55,H/2-sh/4),(0,H/2-sh/4)],fill=(95,84,150,255))
    A=A.resize((w,h),Image.LANCZOS)
    m=A.split()[3];s=Image.new('L',canvas.size,0);s.paste(m.point(lambda v:v*0.45),(x+3,y+7));s=s.filter(ImageFilter.GaussianBlur(5))
    canvas.paste((50,30,10),(0,0),s);canvas.alpha_composite(A,(x,y))
def start_arrow(canvas,cx,y,w=96,h=120):
    A=Image.new('RGBA',(w*S,h*S),(0,0,0,0));d=ImageDraw.Draw(A);W,H=w*S,h*S;sw=int(W*.42)
    pts=[(W/2-sw/2,0),(W/2+sw/2,0),(W/2+sw/2,H*.5),(W,H*.5),(W/2,H),(0,H*.5),(W/2-sw/2,H*.5)]
    d.polygon(pts,fill=(254,213,60,255),outline=(255,160,20,255),width=5*S)
    d.polygon([(W/2-sw/2+10*S,8*S),(W/2-sw/2+10*S+sw*.25,8*S),(W/2-sw/2+10*S+sw*.25,H*.45),(W/2-sw/2+10*S,H*.45)],fill=(255,244,170,255))
    A=A.resize((w,h),Image.LANCZOS)
    g=Image.new('RGBA',canvas.size,(0,0,0,0));gm=Image.new('L',canvas.size,0);gm.paste(A.split()[3],(cx-w//2,y))
    gm=gm.filter(ImageFilter.GaussianBlur(18)).point(lambda v:min(255,v*2));g.paste((255,230,90,255),(0,0),gm);canvas.alpha_composite(g)
    canvas.alpha_composite(A,(cx-w//2,y))
def build(bg,out,box,we=False,cw=190,chh=150):
    im=Image.open(bg).convert('RGBA').resize((1672,941),Image.LANCZOS)
    x0,y0,x1,y1=box;ag=120;gap=26
    tw=cw+gap+ag+gap+cw;sx=(x0+x1)//2-tw//2
    n=3;pad=(y1-y0-n*chh)//(n+1)
    for i in range(n):
        y=y0+pad+i*(chh+pad)
        card(im,sx,y,cw,chh)
        arrow(im,sx+cw+gap,y+chh//2-30,ag,60)
        xo=sx+cw+gap+ag+gap
        if i==2 and not we: dashed(im,xo,y,cw,chh)
        else: card(im,xo,y,cw,chh,gold=(we and i==2))
    # start arrow above first pair (first card)
    if not we: start_arrow(im,sx+cw//2,max(6,y0-112))
    im.convert('RGB').save(out,'WEBP',quality=90)
if __name__=='__main__':
    a=sys.argv;build(a[1],a[2],tuple(map(int,a[3:7])),a[7]=='we',int(a[8]),int(a[9]))
