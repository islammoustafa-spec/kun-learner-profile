import sys,numpy as np
sys.path.insert(0,'work/g11/cmb')
from draw import *
from PIL import Image,ImageDraw,ImageFilter
def lockbox_bbox(im):
    a=np.array(im.convert('RGB')).astype(int)
    m=(abs(a[...,0]-60)<22)&(abs(a[...,1]-50)<22)&(abs(a[...,2]-106)<28)
    m[:,int(W*0.45):]=False
    ys,xs=np.where(m)
    # robust: use percentiles
    return int(np.percentile(xs,0.5)),int(np.percentile(ys,0.3)),int(np.percentile(xs,99.5)),int(np.percentile(ys,99.7))
def laptop(im,bb,boardx,extra=50):
    x0,y0,x1,y1=bb
    left=max(x0-40,40);right=min(x1+40,boardx-30);cx=(left+right)//2;w=right-left
    base_h=40;top_total=y0-extra;sh=min(y1-top_total-base_h-120,int(w*0.9))
    pl_top=top_total+sh+base_h
    sb=pl_top-base_h; top=sb-sh
    # contact shadow
    rr_shadow(im,(left-20,y1-30,right+20,y1+4),18,(0,12),24,120)
    # wooden plinth
    d=ImageDraw.Draw(im)
    rr_shadow(im,(left-10,pl_top,right+10,y1),14,(6,10),12,90)
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((left-10,pl_top,right+10,y1),14,fill=(150,98,52))
    d.rounded_rectangle((left-6,pl_top+4,right+6,y1-6),12,fill=(196,138,78))
    d.rounded_rectangle((left-6,pl_top+4,right+6,pl_top+26),10,fill=(222,170,104))
    d.rounded_rectangle((left+20,pl_top+44,right-20,y1-26),10,fill=(180,124,68),outline=(150,98,52),width=4)
    # screen lid
    rr_shadow(im,(left,top,right,sb),24,(8,12),14,110)
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((left,top,right,sb),24,fill=(60,50,106))
    d.rounded_rectangle((left+4,top+4,right-4,sb-4),22,outline=(110,100,170),width=3)
    sc=(left+20,top+20,right-20,sb-20)
    d.rounded_rectangle(sc,10,fill=(226,238,248))
    g=Image.new('RGBA',im.size,(0,0,0,0));gd=ImageDraw.Draw(g)
    gd.rounded_rectangle((sc[0],sc[1],sc[2],sc[1]+(sc[3]-sc[1])//4),10,fill=(255,255,255,120))
    im.alpha_composite(g);d=ImageDraw.Draw(im)
    sx0,sy0,sx1,sy1=sc;sw_=sx1-sx0;shh=sy1-sy0
    items=[('c',1.0),('a',0.5),('b',1.0),('a',0.5),('b',1.0),('a',0.5),('c',1.0)]
    tot=sum(i[1] for i in items);u=sw_*0.92/tot
    rh=int(min(shh*0.55,u*1.5));yy=sy0+(shh-rh)//2
    x=sx0+sw_*0.04;bi=0
    for kind,m in items:
        ww=int(m*u)
        if kind=='c':
            d.rounded_rectangle((x+2,yy+rh*0.1,x+ww-2,yy+rh*0.9),8,fill=(255,255,255),outline=(190,200,220),width=3)
        elif kind=='b':
            col=[(110,200,150),(255,200,90)][bi];bi+=1
            d.rounded_rectangle((x+2,yy,x+ww-2,yy+rh),12,fill=(60,50,106))
            d.rounded_rectangle((x+7,yy+7,x+ww-7,yy+rh-10),9,fill=col)
            ccx=x+ww//2;ccy=yy+rh//2
            d.ellipse((ccx-14,ccy-14,ccx+14,ccy+14),fill=(255,244,190),outline=(60,50,106),width=4)
        else:
            ym=yy+rh//2
            d.line((x+2,ym,x+ww-14,ym),fill=(60,50,106),width=6)
            d.polygon([(x+ww-18,ym-11),(x+ww-2,ym),(x+ww-18,ym+11)],fill=(60,50,106))
        x+=ww
    # keyboard base
    rr_shadow(im,(left-24,sb,right+24,pl_top),14,(0,6),8,100)
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((left-24,sb,right+24,pl_top),14,fill=(86,76,140))
    d.rounded_rectangle((left-20,sb+3,right+20,sb+base_h//2),10,fill=(128,118,184))
    d.rounded_rectangle((cx-45,pl_top-16,cx+45,pl_top-7),5,fill=(60,50,106))
    return im
