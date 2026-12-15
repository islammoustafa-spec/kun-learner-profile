import sys, os
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
INS=10; THR=float(os.environ.get('THR',6)); OPEN=int(os.environ.get('OPEN',7)); FR=float(os.environ.get('FR',0.04)); LIM=int(os.environ.get('LIM',800))
def obj_of(im,i):
    h=im.width//2; r,c=divmod(i,2)
    t=im.crop((c*h+INS,r*h+INS,(c+1)*h-INS,(r+1)*h-INS)); a=np.asarray(t).astype(float)
    g=ndi.gaussian_filter(a.sum(2),1.0); gm=np.hypot(ndi.sobel(g,0),ndi.sobel(g,1))/8.0
    edge=ndi.binary_dilation(gm>THR,iterations=2)
    lab0,_=ndi.label(~edge)
    border=np.unique(np.concatenate([lab0[0],lab0[-1],lab0[:,0],lab0[:,-1]]))
    m=~np.isin(lab0,border[border>0])
    m=ndi.binary_fill_holes(ndi.binary_opening(m,iterations=2))
    y,x=np.ogrid[-OPEN:OPEN+1,-OPEN:OPEN+1]; disk=(x*x+y*y)<=OPEN*OPEN
    m2=ndi.binary_opening(m,structure=disk); m2=ndi.binary_dilation(m2,iterations=2)&m
    lab,n=ndi.label(m2); sizes=ndi.sum(m2,lab,range(1,n+1))
    keep=[k+1 for k,s in enumerate(sizes) if s>FR*sizes.max()]
    m2=np.isin(lab,keep)
    ys,xs=np.where(m2); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    alpha=Image.fromarray((m2*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.0))
    o=t.copy(); o.putalpha(alpha); return o.crop((x0,y0,x1,y1))
def cut(grid,outdir,q,letters):
    im=Image.open(grid).convert('RGB'); k=im.width/2048
    objs=[obj_of(im,i) for i in range(len(letters))]
    s=min(1.0,min(LIM/max(o.size) for o in objs)); 
    for L,o in zip(letters,objs):
        o2=o.resize((max(1,int(o.width*s)),max(1,int(o.height*s))),Image.LANCZOS)
        c=Image.new('RGB',(1024,1024),(242,242,242)); c.paste(o2,((1024-o2.width)//2,(1024-o2.height)//2),o2)
        c.save(f'{outdir}/{q}-{L}.webp','WEBP',quality=92); print(q,L,o.size,'->',o2.size)
if __name__=='__main__': cut(sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4])
