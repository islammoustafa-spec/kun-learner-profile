import sys, math, numpy as np
sys.path.insert(0,'work/g11/add')
from draw import *
from PIL import Image, ImageDraw, ImageFilter
S=2
def grad_cyl(w,h,c0,c1,c2,vertical=True):
    """shaded cylinder fill: array h,w,3, dark edge -> light highlight -> mid"""
    n=h if vertical else w
    t=np.linspace(0,1,n)
    c0,c1,c2=map(np.array,(c0,c1,c2))
    col=np.where(t[:,None]<0.3,(c0+(c1-c0)*(t[:,None]/0.3)),(c1+(c2-c1)*((t[:,None]-0.3)/0.7)))
    col=col*(1-0.35*np.clip((t[:,None]-0.85)/0.15,0,1))
    if vertical: return np.repeat(col[:,None,:],w,1)
    return np.repeat(col[None,:,:],h,0)
def paste_shape(L,mask,fillarr,box):
    x0,y0=box; a=np.zeros((L.height,L.width,4),np.uint8)
    h,w=fillarr.shape[:2]
    m=np.asarray(mask.resize((w,h))).astype(float)/255
    t=Image.fromarray(np.dstack([fillarr.clip(0,255),m*255]).astype('uint8'),'RGBA'); L.alpha_composite(t,(x0,y0))
def rrect_mask(w,h,r):
    m=Image.new('L',(w*S,h*S),0);ImageDraw.Draw(m).rounded_rectangle((0,0,w*S-1,h*S-1),radius=r*S,fill=255);return m.resize((w,h),Image.LANCZOS)
def ell_mask(w,h):
    m=Image.new('L',(w*S,h*S),0);ImageDraw.Draw(m).ellipse((0,0,w*S-1,h*S-1),fill=255);return m.resize((w,h),Image.LANCZOS)
def dial(im,cx,cy,r,needle=-40):
    d=Image.new('RGBA',(W,H),(0,0,0,0));dd=ImageDraw.Draw(d)
    dd.ellipse((cx-r-8,cy-r-8,cx+r+8,cy+r+8),fill=(150,155,170,255))
    dd.ellipse((cx-r-3,cy-r-3,cx+r+3,cy+r+3),fill=(235,238,245,255))
    dd.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(255,250,235,255))
    for k in range(9):
        a=math.radians(200-k*20+0);
        dd.line([(cx+math.cos(a)*r*0.72,cy-math.sin(a)*r*0.72),(cx+math.cos(a)*r*0.92,cy-math.sin(a)*r*0.92)],fill=(60,50,106,255),width=max(3,r//12))
    a=math.radians(90-needle)
    dd.line([(cx,cy),(cx+math.cos(a)*r*0.7,cy-math.sin(a)*r*0.7)],fill=(210,40,40,255),width=max(4,r//8))
    dd.ellipse((cx-r//7,cy-r//7,cx+r//7,cy+r//7),fill=(60,50,106,255))
    im.alpha_composite(shadow_layer(lambda D,c:D.ellipse((cx-r-8,cy-r-8,cx+r+8,cy+r+8),fill=c),5,(0,5),90))
    im.alpha_composite(d)
def contact_shadow(im,cx,cy,w,h):
    s=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(s).ellipse((cx-w//2,cy-h//2,cx+w//2,cy+h//2),fill=(30,20,10,130))
    im.alpha_composite(s.filter(ImageFilter.GaussianBlur(14)))
def winch(im,cx,base):
    contact_shadow(im,cx,base,330,40)
    # base plate
    bw,bh=330,36
    L=Image.new('RGBA',(W,H),(0,0,0,0))
    paste_shape(L,rrect_mask(bw,bh,12),grad_cyl(bw,bh,(120,110,170),(90,80,140),(50,42,95)),(cx-bw//2,base-bh))
    # side frames
    for fx in (cx-135,cx+95):
        fw,fh=40,200
        paste_shape(L,rrect_mask(fw,fh,10),grad_cyl(fw,fh,(110,100,160),(85,75,135),(55,46,100),False),(fx,base-bh-fh+10))
    # drum
    dw,dh=250,170
    paste_shape(L,rrect_mask(dw,dh,16),grad_cyl(dw,dh,(235,190,70),(255,225,120),(190,140,30)),(cx-dw//2,base-bh-dh-25))
    # flanges
    for fx in (cx-dw//2-14,cx+dw//2-8):
        paste_shape(L,rrect_mask(22,dh+36,9),grad_cyl(22,dh+36,(150,150,165),(230,230,240),(110,110,130),False),(fx,base-bh-dh-43))
    im.alpha_composite(shadow_layer(lambda D,c:D.rounded_rectangle((cx-dw//2,base-bh-dh-25,cx+dw//2,base-bh-25),radius=16,fill=c),6,(0,6),80))
    im.alpha_composite(L)
    # rope wraps
    d=ImageDraw.Draw(im);top=base-bh-dh-25;
    for i in range(1,10):
        x=cx-dw//2+i*(dw//10)+4
        d.line([(x,top+8),(x,top+dh-8)],fill=(196,150,85,255),width=17)
        d.line([(x-5,top+8),(x-5,top+dh-8)],fill=(226,190,120,255),width=5)
        d.line([(x+7,top+8),(x+7,top+dh-8)],fill=(150,105,55,255),width=4)
    # rope tail hanging
    d.line([(cx+dw//2-20,top+dh-8),(cx+dw//2+60,base-bh-10),(cx+dw//2+85,base-bh)],fill=(196,150,85,255),width=14)
    # crank handle on right flange
    hx,hy=cx+dw//2+6,top+dh//2
    d.line([(hx,hy),(hx+55,hy-70)],fill=(150,150,165,255),width=14);d.ellipse((hx+38,hy-92,hx+78,hy-52),fill=(210,40,40,255))
    # counter dial on left frame (round)
    dial(im,cx-dw//2-32,top-45,38,needle=-35)
def tank(im,cx,base):
    contact_shadow(im,cx,base,380,44)
    L=Image.new('RGBA',(W,H),(0,0,0,0))
    # legs/saddles
    for fx in (cx-130,cx+80):
        paste_shape(L,rrect_mask(50,70,8),grad_cyl(50,70,(110,100,160),(85,75,135),(55,46,100),False),(fx,base-70))
    # body
    bw,bh=360,200
    top=base-70-bh+30
    im.alpha_composite(shadow_layer(lambda D,c:D.rounded_rectangle((cx-bw//2,top,cx+bw//2,top+bh),radius=90,fill=c),6,(0,6),80))
    paste_shape(L,rrect_mask(bw,bh,95),grad_cyl(bw,bh,(190,40,35),(255,120,95),(135,20,25)),(cx-bw//2,top))
    # bands
    for fx in (cx-100,cx+80):
        paste_shape(L,rrect_mask(24,bh,4),grad_cyl(24,bh,(200,200,215),(245,245,250),(120,120,140)),(fx,top))
    im.alpha_composite(L)
    # top hatch + pipe
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((cx-18,top-24,cx+18,top+6),radius=8,fill=(70,62,120,255))
    d.rounded_rectangle((cx+bw//2-20,top+bh-40,cx+bw//2+70,top+bh-16),radius=10,fill=(110,100,160,255))
    d.ellipse((cx+bw//2+50,top+bh-62,cx+bw//2+98,top+bh-14),fill=(255,205,60,255))
    # fuel drop emblem
    ex,ey=cx-20,top+bh//2+6
    d.ellipse((ex-30,ey-18,ex+30,ey+42),fill=(255,214,100,255))
    d.polygon([(ex,ey-62),(ex-27,ey+6),(ex+27,ey+6)],fill=(255,214,100,255))
    # level meter dial
    dial(im,cx-bw//2+75,top+55,34,needle=30)
