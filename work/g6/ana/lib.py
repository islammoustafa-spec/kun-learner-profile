import math, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
SS=3   # supersample
def hexc(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
class Flat:
    """flat RGBA canvas (square N px, drawn at final-ish res), shaded later"""
    def __init__(s,N=600):
        s.N=N; s.im=Image.new('RGBA',(N*SS,N*SS),(0,0,0,0)); s.d=ImageDraw.Draw(s.im); s.c=N*SS/2
    def P(s,pts): return [(s.c+x*SS,s.c+y*SS) for x,y in pts]
    def poly(s,pts,col): s.d.polygon(s.P(pts),fill=hexc(col)+(255,))
    def ell(s,cx,cy,rx,ry,col):
        s.d.ellipse([s.c+(cx-rx)*SS,s.c+(cy-ry)*SS,s.c+(cx+rx)*SS,s.c+(cy+ry)*SS],fill=hexc(col)+(255,))
    def rrect(s,cx,cy,w,h,r,col):
        s.d.rounded_rectangle([s.c+(cx-w/2)*SS,s.c+(cy-h/2)*SS,s.c+(cx+w/2)*SS,s.c+(cy+h/2)*SS],r*SS,fill=hexc(col)+(255,))
    def rot(s,deg_cw):
        s.im=s.im.rotate(-deg_cw,resample=Image.BICUBIC); s.d=ImageDraw.Draw(s.im)
def shade(im,bev=0.07,spec=True):
    """3D toy shading from alpha. im RGBA hi-res -> RGBA hi-res"""
    a=np.asarray(im).astype(float); al=a[...,3]/255.0
    m=al>0.5
    dist=ndi.distance_transform_edt(m)
    n=im.size[0]; r=bev*n
    h=np.minimum(dist,r)/r
    h=ndi.gaussian_filter(h,r*0.25)
    gy,gx=np.gradient(h)
    g=r*0.9
    nx,ny=-gx*g,-gy*g
    nz=np.ones_like(nx); L=np.sqrt(nx**2+ny**2+nz**2); nx/=L;ny/=L;nz/=L
    lx,ly,lz=-0.5,-0.6,0.62; ln=math.sqrt(lx*lx+ly*ly+lz*lz); lx/=ln;ly/=ln;lz/=ln
    dif=np.clip(nx*lx+ny*ly+nz*lz,0,1)
    base=0.5*(0+lz)  # flat reference
    k=(dif/ (lz))**1.0
    k=np.clip(k,0.72,1.22)
    rgb=a[...,:3]*k[...,None]
    if spec:
        hx,hy,hz=lx,ly,lz+1; hn=math.sqrt(hx*hx+hy*hy+hz*hz)
        sp=np.clip((nx*hx+ny*hy+nz*hz)/hn,0,1)**30*0.5
        rgb=rgb+255*sp[...,None]*(np.abs(k-1)>0.02)[...,None]
    out=np.dstack([np.clip(rgb,0,255),a[...,3]]).astype('uint8')
    return Image.fromarray(out,'RGBA')
def icon(flat,bev=0.07):
    """flat->shaded, downsampled to N x N RGBA"""
    sh=shade(flat.im,bev)
    return sh.resize((flat.N,flat.N),Image.LANCZOS)
def bbox_crop(im):
    bb=im.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox()
    return im.crop(bb)
def shadow_of(im,blur=10,op=0.35,off=(0,0)):
    al=im.getchannel('A'); w,h=im.size
    pad=int(blur*3)
    sh=Image.new('L',(w+2*pad,h+2*pad),0); sh.paste(al,(pad,pad)); sh=sh.filter(ImageFilter.GaussianBlur(blur)).point(lambda v:int(v*op))
    return sh,pad
def paste_icon(bg,im,cx,cy,size=None,blur=None,op=0.30,shift=(4,8),shcol=(60,40,20)):
    """paste RGBA icon (cropped to bbox) centered at cx,cy scaled so max dim=size"""
    im=bbox_crop(im)
    if size: s=size/max(im.size); im=im.resize((max(1,round(im.width*s)),max(1,round(im.height*s))),Image.LANCZOS)
    b=blur or max(3,max(im.size)//30)
    sh,pad=shadow_of(im,b,op)
    x=int(round(cx-im.width/2)); y=int(round(cy-im.height/2))
    bg.paste(shcol,(x-pad+shift[0]*max(1,b//5),y-pad+shift[1]*max(1,b//5)),sh)
    bg.paste(im,(x,y),im)
    return (x,y,im.width,im.height)
# ---------- shapes (flat)
def regpoly(n,R,rot=0):
    return [(R*math.cos(rot+2*math.pi*i/n),R*math.sin(rot+2*math.pi*i/n)) for i in range(n)]
def star_pts(R,r=None,rot=-math.pi/2):
    r=r or R*0.48
    return [((R if i%2==0 else r)*math.cos(rot+math.pi*i/5),(R if i%2==0 else r)*math.sin(rot+math.pi*i/5)) for i in range(10)]
def f_star(N,R,col='#FFC21A'):
    f=Flat(N); f.poly(star_pts(R),col); return icon(f,0.09)
def f_moon(N,R,col='#C9CDD6'):
    f=Flat(N); f.ell(0,0,R,R,col)
    # cut crescent: erase with offset circle
    f.d.ellipse([f.c+(R*0.35-R*0.85)*SS,f.c+(-R*0.15-R*0.85)*SS,f.c+(R*0.35+R*0.85)*SS,f.c+(-R*0.15+R*0.85)*SS],fill=(0,0,0,0))
    f.rot(-25); return icon(f,0.10)
def f_disc(N,R,col,dots=None,dotcol='#FFFFFF',dotr=None):
    f=Flat(N); f.ell(0,0,R,R,col)
    if dots:
        dr=dotr or R*0.13
        for x,y in dots: f.ell(x,y,dr,dr,dotcol)
    return icon(f,0.09)
def f_square(N,S,col,dots=None,dotcol='#FFFFFF',dotr=None):
    f=Flat(N); f.rrect(0,0,S,S,S*0.12,col)
    if dots:
        dr=dotr or S*0.09
        for x,y in dots: f.ell(x,y,dr,dr,dotcol)
    return icon(f,0.07)
def dotgrid(rows,cols,gap,cx=0,cy=0):
    return [(cx+(j-(cols-1)/2)*gap, cy+(i-(rows-1)/2)*gap) for i in range(rows) for j in range(cols)]
def arrow_pts(L,W,hd=0.5):
    # pointing up, centered, length L width W (head width W)
    sw=W*0.42; hl=L*hd
    return [(0,-L/2),(W/2,-L/2+hl),(sw/2,-L/2+hl),(sw/2,L/2),(-sw/2,L/2),(-sw/2,-L/2+hl),(-W/2,-L/2+hl)]
def f_arrow(N,L,W,col='#2FB54A',rot=0,stripes=None):
    f=Flat(N); f.poly(arrow_pts(L,W),col)
    if stripes:
        # transverse stripes (perpendicular to axis) in darker colour, clipped to arrow
        m=Image.new('L',f.im.size,0); md=ImageDraw.Draw(m)
        k=-L/2+L*0.18
        while k<L/2:
            md.polygon(f.P([(-W,k),(W,k),(W,k+L*0.09),(-W,k+L*0.09)]),fill=255); k+=L*0.18
        dark=Image.new('RGBA',f.im.size,hexc(stripes)+(255,))
        al=f.im.getchannel('A'); mm=Image.fromarray((np.asarray(m)&np.asarray(al)).astype('uint8'))
        f.im.paste(dark,(0,0),mm)
    f.rot(rot); return icon(f,0.07)
def f_key(N,L,rot=0,col='#E8A91C'):
    f=Flat(N); b=L*0.17
    cy=L/2-b-L*0.0
    f.ell(0,L/2-b,b,b,col)           # bow at bottom
    f.d.ellipse([f.c-b*0.4*SS,f.c+(L/2-b-b*0.4)*SS,f.c+b*0.4*SS,f.c+(L/2-b+b*0.4)*SS],fill=(0,0,0,0))
    f.rrect(0,-L*0.02,L*0.11,L*0.75,L*0.03,col)
    # teeth
    f.rrect(L*0.07,-L/2+L*0.08,L*0.13,L*0.06,L*0.01,col)
    f.rrect(L*0.06,-L/2+L*0.2,L*0.11,L*0.06,L*0.01,col)
    f.rot(rot); return icon(f,0.06)
def f_fish(N,L,rot=0,col='#2B9BE0',stripes=None,tail='#1B6FB0'):
    """fish pointing LEFT; length L"""
    f=Flat(N); H=L*0.5
    f.poly([(L*0.12,0),(L*0.5,-H*0.62),(L*0.5,H*0.62)],tail)
    f.ell(-L*0.06,0,L*0.42,H*0.5,col)
    if stripes:
        m=Image.new('L',f.im.size,0); md=ImageDraw.Draw(m)
        for x in (-0.18,0.0,0.18):
            md.rectangle([f.c+(L*x-L*0.035)*SS,f.c-H*SS,f.c+(L*x+L*0.035)*SS,f.c+H*SS],fill=255)
        al=Image.new('L',f.im.size,0); ad=ImageDraw.Draw(al)
        ad.ellipse([f.c+(-L*0.06-L*0.42)*SS,f.c-H*0.5*SS,f.c+(-L*0.06+L*0.42)*SS,f.c+H*0.5*SS],fill=255)
        mm=Image.fromarray((np.asarray(m)&np.asarray(al)).astype('uint8'))
        f.im.paste(Image.new('RGBA',f.im.size,hexc(stripes)+(255,)),(0,0),mm)
    f.ell(-L*0.28,-H*0.1,L*0.045,L*0.045,'#FFFFFF'); f.ell(-L*0.285,-H*0.1,L*0.022,L*0.022,'#202020')
    f.rot(rot); return icon(f,0.08)
def shape_pieces(poly,wedges,gap):
    """poly points (cx,cy origin 0), wedges list of (a0,a1) rad; returns list of polygons masks via PIL"""
    pass
def f_cut_poly(N,n,R,pieces,col='#F28A1E',rot0=0,gap=0.05,mode='wedge'):
    """regular n-gon radius R; pieces: list of (a0,a1) angle ranges in degrees (cw from +x, y down) -> separated"""
    f=Flat(N); poly=regpoly(n,R,rot0)
    size=N*SS
    base=Image.new('L',(size,size),0); ImageDraw.Draw(base).polygon(f.P(poly),fill=255)
    for a0,a1 in pieces:
        w=Image.new('L',(size,size),0)
        am=(a0+a1)/2
        pts=[(0,0)]+[(3*R*math.cos(math.radians(a)),3*R*math.sin(math.radians(a))) for a in np.linspace(a0,a1,12)]
        ImageDraw.Draw(w).polygon(f.P(pts),fill=255)
        pm=Image.fromarray((np.asarray(base)&np.asarray(w)).astype('uint8'))
        dx=gap*R*math.cos(math.radians(am))*SS; dy=gap*R*math.sin(math.radians(am))*SS
        pm=pm.transform(pm.size,Image.AFFINE,(1,0,-dx,0,1,-dy))
        f.im.paste(Image.new('RGBA',f.im.size,hexc(col)+(255,)),(0,0),pm)
    return f
def f_poly_whole(N,n,R,col='#F28A1E',rot0=0):
    f=Flat(N); f.poly(regpoly(n,R,rot0),col); return icon(f,0.07)
def shaded_icon(f,bev=0.07): return icon(f,bev)
