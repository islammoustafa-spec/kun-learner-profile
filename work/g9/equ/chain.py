import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
def chain_mask(bg):
    a=np.asarray(bg.convert('RGB')).astype(float)/255
    mx=a.max(2); mn=a.min(2); r,g,b=a[...,0],a[...,1],a[...,2]
    sat=(mx-mn)/(mx+1e-6)
    m=(r>g)&(g>b)&(sat>0.38)&(sat<0.85)&(mx>0.35)&(mx<0.95)&((g-b)>0.12)
    return m
def thin(m,r=4):
    st=ndi.generate_binary_structure(2,1)
    big=ndi.binary_opening(m,structure=ndi.iterate_structure(st,r))
    big=ndi.binary_dilation(big,structure=st,iterations=2)
    return m&~big
def front_chain(im,bg,box):
    x0,y0,x1,y1=[int(v) for v in box]
    sub=bg.crop((x0,y0,x1,y1)); m=thin(chain_mask(sub))
    m=ndi.binary_opening(m,structure=np.ones((1,1)))
    # keep components that are elongated (>= 25 px)
    lab,n=ndi.label(m,structure=np.ones((3,3)))
    if n:
        sl=ndi.find_objects(lab); good=[]
        for i,s in enumerate(sl):
            ext=max(s[0].stop-s[0].start,s[1].stop-s[1].start)
            hh=s[0].stop-s[0].start; ww=s[1].stop-s[1].start
            if hh>=170 and hh>=1.3*ww and (lab[s]==i+1).sum()>=120: good.append(i+1)
        keep=np.isin(lab,good)
    else: keep=m
    keep=ndi.binary_dilation(keep,iterations=1)
    mk=Image.fromarray((keep*255).astype('uint8')).filter(ImageFilter.GaussianBlur(0.8))
    im.paste(sub,(x0,y0),mk)
    return keep.sum()
