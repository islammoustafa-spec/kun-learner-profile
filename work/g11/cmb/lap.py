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
def laptop(im,bb,boardx):
    x0,y0,x1,y1=bb
    cx=(x0+x1)//2
    sw=min(x1-x0+60,boardx-40-(x0-30)); 
    left=max(10,cx-sw//2); right=left+sw
    base_h=46
    top=y0-24; sb=y1-base_h+4   # screen bottom
    # shadow on ground
    rr_shadow(im,(left-30,sb,right+30,y1+8),20,(0,16),26,110)
    d=ImageDraw.Draw(im)
    # screen lid
    rr_shadow(im,(left,top,right,sb),26,(10,14),16,110)
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((left,top,right,sb),26,fill=(60,50,106))
    d.rounded_rectangle((left+4,top+4,right-4,sb-4),24,outline=(110,100,170),width=3)
    sc=(left+22,top+22,right-22,sb-22)
    d.rounded_rectangle(sc,12,fill=(226,238,248))
    # screen gradient glow
    g=Image.new('RGBA',im.size,(0,0,0,0));gd=ImageDraw.Draw(g)
    gd.rounded_rectangle((sc[0],sc[1],sc[2],sc[1]+(sc[3]-sc[1])//3),12,fill=(255,255,255,120))
    im.alpha_composite(g);d=ImageDraw.Draw(im)
    # content: input card -> box1 -> box2 -> output card (vertical stack of 2 rows to fit)
    sx0,sy0,sx1,sy1=sc;w=sx1-sx0;h=sy1-sy0
    rows=2;rh=int(h*0.30);gap=(h-rows*rh)//(rows+1)
    for r in range(rows):
        yy=sy0+gap+r*(rh+gap);
        cw=int(w*0.22);bw=int(w*0.20);aw=int(w*0.07)
        xs=sx0+(w-(2*cw+2*bw+3*aw))//2;x=xs
        for k,kind in enumerate(['c','a','b1','a','b2','a','c']):
            pass
        items=[('c',cw),('a',aw),('b',bw),('a',aw),('b',bw),('a',aw),('c',cw)]
        tot=sum(i[1] for i in items)+0
        sc_=w*0.94/tot
        x=sx0+w*0.03;bi=0
        for kind,ww in items:
            ww=int(ww*sc_)
            if kind=='c':
                d.rounded_rectangle((x,yy,x+ww,yy+rh),8,fill=(255,255,255),outline=(190,200,220),width=3)
            elif kind=='b':
                col=[(110,200,150),(255,200,90)][bi];bi+=1
                d.rounded_rectangle((x,yy,x+ww,yy+rh),10,fill=(60,50,106))
                d.rounded_rectangle((x+4,yy+4,x+ww-4,yy+rh-6),8,fill=col)
                ccx=x+ww//2;ccy=yy+rh//2
                d.ellipse((ccx-9,ccy-9,ccx+9,ccy+9),fill=(255,244,190),outline=(60,50,106),width=3)
            else:
                ym=yy+rh//2
                d.line((x+3,ym,x+ww-12,ym),fill=(60,50,106),width=6)
                d.polygon([(x+ww-16,ym-11),(x+ww-1,ym),(x+ww-16,ym+11)],fill=(60,50,106))
            x+=ww
        bi=0
    # base slab
    rr_shadow(im,(left-26,sb,right+26,y1),16,(0,8),10,100)
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((left-26,sb,right+26,y1),16,fill=(86,76,140))
    d.rounded_rectangle((left-22,sb+3,right+22,sb+base_h//2),12,fill=(120,110,176))
    d.rounded_rectangle((cx-50,y1-22,cx+50,y1-10),6,fill=(60,50,106))
    return im
