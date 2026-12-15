import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
src,out,x0,y0,x1,y1,bx0,by0,bx1,by1=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:])
im=Image.open(src).convert('RGB'); a=np.asarray(im).astype(float)
reg=a[y0:y1,x0:x1]
# white-ish dashed pixels
m=np.ones(reg.shape[:2],bool)
# fill: per row linear interpolation between left/right clean columns, per column fallback
L=a[y0:y1,x0-25:x0-5].mean(1); R=a[y0:y1,x1+5:x1+25].mean(1)
t=np.linspace(0,1,x1-x0)[None,:,None]
fill=L[:,None,:]*(1-t)+R[:,None,:]*t
res=reg.copy(); res[m]=fill[m]
a[y0:y1,x0:x1]=res
im2=Image.fromarray(a.astype('uint8')).filter(ImageFilter.GaussianBlur(0))
# blur only patched mask softly
bl=Image.fromarray(a.astype('uint8')).filter(ImageFilter.GaussianBlur(6))
mk=np.zeros(a.shape[:2]);mk[y0:y1,x0:x1]=ndi.gaussian_filter(m.astype(float),8)
res=Image.composite(bl,im2,Image.fromarray((mk*255).astype('uint8')))
d=ImageDraw.Draw(res)
# dashed rounded rectangle
def dashed(d,x0,y0,x1,y1,r=50,w=9,dash=36,gap=24,col=(255,255,255)):
    import math
    pts=[]
    def line(ax,ay,bx,by):
        n=int(math.hypot(bx-ax,by-ay))
        return [(ax+(bx-ax)*k/n,ay+(by-ay)*k/n) for k in range(n)]
    def arc(cx,cy,a0):
        return [(cx+r*math.cos(math.radians(a0+k*90/60)),cy+r*math.sin(math.radians(a0+k*90/60))) for k in range(60)]
    pts+=line(x0+r,y0,x1-r,y0)+arc(x1-r,y0+r,-90)+line(x1,y0+r,x1,y1-r)+arc(x1-r,y1-r,0)+line(x1-r,y1,x0+r,y1)+arc(x0+r,y1-r,90)+line(x0,y1-r,x0,y0+r)+arc(x0+r,y0+r,180)
    pos=0;per=dash+gap;seg=[]
    for p in pts:
        if pos%per<dash: seg.append(p)
        else:
            if len(seg)>1: d.line(seg,fill=col,width=w)
            seg=[]
        pos+=1
    if len(seg)>1: d.line(seg,fill=col,width=w)
dashed(d,bx0,by0,bx1,by1)
res.save(out)
