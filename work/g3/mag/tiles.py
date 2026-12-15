import numpy as np
from PIL import Image
im=Image.open('work/raw/mag-ansgrid.png').convert('RGB'); W,H=im.size; h=W//2
# boxes in 400-unit quadrant coords (x0,x1,y0,y1) incl. soft shadow
BX=[(105,292,62,345),(105,292,62,345),(105,292,55,335),(26,368,92,312)]
sc=0.74; out=[]
for i in range(4):
    r,c=divmod(i,2); t=np.asarray(im.crop((c*h+6,r*h+6,(c+1)*h-6,(r+1)*h-6))).astype(float); n=t.shape[0]
    yy,xx=np.mgrid[0:t.shape[0],0:t.shape[1]]
    ring=np.zeros(t.shape[:2],bool); ring[:25]=ring[-25:]=True; ring[:,:25]=ring[:,-25:]=True
    A=np.stack([xx[ring],yy[ring],np.ones(ring.sum())],1).astype(float); bg=np.zeros_like(t)
    for ch in range(3):
        co=np.linalg.lstsq(A,t[...,ch][ring],rcond=None)[0]; bg[...,ch]=co[0]*xx+co[1]*yy+co[2]
    o=(t*242/bg).clip(0,255)
    k=h/400*1.0; x0,x1,y0,y1=[int(v*k) for v in BX[i]]
    msk=np.zeros(t.shape[:2]); msk[y0:y1,x0:x1]=1
    from scipy import ndimage as ndi
    msk=ndi.gaussian_filter(ndi.binary_erosion(msk>0,iterations=30).astype(float),22)
    o=242+(o-242)*msk[...,None]
    img=Image.fromarray(o.astype('uint8')); img=img.resize((int(img.width*sc),int(img.height*sc)),Image.LANCZOS)
    cx=(x0+x1)/2*sc; cy=(y0+y1)/2*sc
    canvas=Image.new('RGB',(1024,1024),(242,242,242)); canvas.paste(img,(int(512-cx),int(512-cy)))
    canvas.save(f'work/g3/mag/tiles/t-{"abcd"[i]}.webp',quality=94)
