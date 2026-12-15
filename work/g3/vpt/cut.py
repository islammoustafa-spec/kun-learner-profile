import sys, os, json
import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
INS=8; THR=float(os.environ.get('THR',6)); OPEN=int(os.environ.get('OPEN',9)); T=560
def obj_of(t):
    a=np.asarray(t).astype(float)
    g=ndi.gaussian_filter(a.sum(2),1.0); gm=np.hypot(ndi.sobel(g,0),ndi.sobel(g,1))/8.0
    edge=ndi.binary_dilation(gm>THR,iterations=2)
    lab0,_=ndi.label(~edge)
    border=np.unique(np.concatenate([lab0[0],lab0[-1],lab0[:,0],lab0[:,-1]]))
    m=~np.isin(lab0,border[border>0])
    m=ndi.binary_fill_holes(ndi.binary_opening(m,iterations=2))
    y,x=np.ogrid[-OPEN:OPEN+1,-OPEN:OPEN+1]; disk=(x*x+y*y)<=OPEN*OPEN
    m2=ndi.binary_opening(m,structure=disk); m2=ndi.binary_dilation(m2,iterations=2)&m
    lab,n=ndi.label(m2); sizes=ndi.sum(m2,lab,range(1,n+1))
    keep=[k+1 for k,s in enumerate(sizes) if s>0.04*sizes.max()]
    m2=np.isin(lab,keep)
    ys,xs=np.where(m2); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    alpha=Image.fromarray((m2*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))
    o=t.copy(); o.putalpha(alpha); return o.crop((x0,y0,x1,y1))
def build(specs, outdir, q):
    """specs: list of (letter, gridpng, index, mirror, mult)"""
    objs=[]
    for L,gp,i,mir,mult in specs:
        im=Image.open(gp).convert('RGB'); h=im.width//2; r,c=divmod(i,2)
        t=im.crop((c*h+INS,r*h+INS,(c+1)*h-INS,(r+1)*h-INS))
        o=obj_of(t)
        if mir: o=o.transpose(Image.FLIP_LEFT_RIGHT)
        objs.append((L,o,mult))
    # common scale: largest bbox dim -> T
    base=min(T/max(o.size) for L,o,m in objs)
    for L,o,m in objs:
        f=base*m; o2=o.resize((max(1,int(o.width*f)),max(1,int(o.height*f))),Image.LANCZOS)
        c=Image.new('RGB',(1024,1024),(242,242,242))
        ox,oy=(1024-o2.width)//2,(1024-o2.height)//2
        sh=Image.new('L',(1024,1024),0); d=ImageDraw.Draw(sh)
        d.ellipse((ox+o2.width*0.1,oy+o2.height-12,ox+o2.width*0.9,oy+o2.height+16),fill=55)
        sh=sh.filter(ImageFilter.GaussianBlur(14)); c.paste((120,120,120),(0,0),sh)
        c.paste(o2,(ox,oy),o2); c.save(f'{outdir}/{q}-{L}.webp','WEBP',quality=92); print(q,L,o.size,'->',o2.size)
