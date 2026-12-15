import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
def cell(path,r,c):
    im=Image.open(path).convert('RGB'); h=im.size[0]//2
    return im.crop((c*h+8,r*h+8,(c+1)*h-8,(r+1)*h-8))
def mask(t):
    a=np.asarray(t).astype(float)
    # background model: smooth fit of border pixels via heavy blur of border-masked image
    H,W,_=a.shape
    chroma=a.max(2)-a.min(2)
    lum=a.mean(2)
    # bg estimate: large median of whole image per channel along gradient -> use fitted plane on border
    ys,xs=np.mgrid[0:H,0:W]
    b=np.zeros((H,W),bool); b[:40]=b[-40:]=True; b[:,:40]=True; b[:,-40:]=True
    A=np.stack([xs[b],ys[b],np.ones(b.sum())],1)
    bg=np.zeros_like(a)
    for k in range(3):
        co=np.linalg.lstsq(A,a[...,k][b],rcond=None)[0]
        bg[...,k]=co[0]*xs+co[1]*ys+co[2]
    d=np.abs(a-bg).max(2)
    m=(d>14)|(chroma>45)
    # shadow: darker but unsaturated -> remove
    sh=(chroma<28)&(lum<bg.mean(2)-3)&(lum>bg.mean(2)-60)&(d<45)
    m&=~sh
    m=ndi.binary_closing(m,iterations=3); m=ndi.binary_fill_holes(m); m=ndi.binary_opening(m,iterations=4)
    lab,n=ndi.label(m); s=ndi.sum(m,lab,range(1,n+1)); m=lab==(1+int(np.argmax(s)))
    return m
def tile(t,m,target,flat=242):
    ys,xs=np.where(m); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    al=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.0))
    o=t.copy(); o.putalpha(al); return o.crop((x0,y0,x1,y1))
src={'star':('work/raw/ord2_boats1.png',0,0),'square':('work/raw/ord2_boats1.png',0,1),'triangle':('work/raw/ord2_boats1.png',1,0),'round':('work/raw/ord2_boats1.png',1,1),'diamond':('work/raw/ord2_boats2.png',0,0)}
objs={}
for k,(p,r,c) in src.items():
    t=cell(p,r,c); m=mask(t); objs[k]=tile(t,m,0); print(k,objs[k].size)
# same zoom: scale so the mean width = 560
import statistics
k=560/statistics.mean(o.width for o in objs.values())
for n,o in objs.items():
    o=o.resize((int(o.width*k),int(o.height*k)),Image.LANCZOS)
    cv=Image.new('RGB',(1024,1024),(242,242,242)); ox=(1024-o.width)//2; oy=(1024-o.height)//2
    sh=Image.new('L',(1024,1024),0); ImageDraw.Draw(sh).ellipse((ox+o.width*.08,oy+o.height-o.height*.1,ox+o.width*.92,oy+o.height+o.height*.04),fill=60)
    sh=sh.filter(ImageFilter.GaussianBlur(18)); cv.paste((150,150,160),(0,0),sh); cv.paste(o,(ox,oy),o)
    cv.save(f'work/g3/ord/boats/{n}.png'); o.save(f'work/g3/ord/boats/{n}_cut.png'); print(n,o.size)
