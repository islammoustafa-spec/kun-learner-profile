import numpy as np, sys, shutil
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
src='work/mag'; out='output/grade 2/MAG'
def glow(p):
    im=Image.open(p).convert('RGB'); a=np.asarray(im).astype(float)
    # object mask: differs from bg, excluding the soft shadow (grey)
    d=np.abs(a-242).sum(2)>30
    d=ndi.binary_closing(d,iterations=3); d=ndi.binary_fill_holes(d)
    lab,n=ndi.label(d); s=ndi.sum(d,lab,range(1,n+1)); m=lab==(1+int(np.argmax(s)))
    g=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.GaussianBlur(28))
    ga=np.asarray(g).astype(float)/255*0.95
    base=np.full_like(a,242); gold=np.array([255,190,30.])
    bg=base*(1-ga[...,None])+gold*ga[...,None]
    mm=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1))).astype(float)[...,None]/255
    res=bg*(1-mm)+a*mm
    return Image.fromarray(res.clip(0,255).astype('uint8'))
def clean(p):
    im=Image.open(p).convert('RGB'); a=np.asarray(im).astype(float).copy()
    sat=np.abs(a[...,0]-a[...,1])+np.abs(a[...,1]-a[...,2]); v=a.mean(2)
    mask=(sat<22)&(v<238)&(v>110); mask[:int(1024*.6)]=False
    lab,n=ndi.label(mask)  # keep only thin outlying shadow: remove all neutral below 0.6
    a[mask]=242
    return Image.fromarray(a.astype('uint8'))
glow(f'{src}/q123-a.webp').save(f'{src}/A.webp',quality=92)
glow(f'{src}/q123-b.webp').save(f'{src}/B.webp',quality=92)
clean(f'{src}/q123-c.webp').save(f'{src}/C.webp',quality=92)
