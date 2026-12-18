"""Pawn-statue tiles cut from the rembg'd scene (exact match with scene). python3 -I work/g10/trn/tiles4.py"""
import numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as ndi
import sys; sys.path.insert(0,'work/g10/trn')
import tiles3
im=Image.open('work/raw/g10trn_q252_nb.png').convert('RGBA'); A=np.asarray(im).copy()
COL=['red','blue','green','yellow','black','white']
Y0,YS,YB=1050,1066,1102
a=A[...,3]>128; top=a[:Y0].copy(); top[:,:]=top
lab,n=ndi.label(a[:1040]) ; # bodies above plinth
objs={}
H,W=a.shape; yy,xx=np.mgrid[0:H,0:W]
cands=[]
for k in range(1,n+1):
    ys,xs=np.where(lab==k)
    if len(ys)>20000: cands.append((xs.mean(),k))
cands.sort(); assert len(cands)==6,len(cands)
for (cx0,k),c in zip(cands,COL):
    row=np.where(a[Y0-5:Y0+5,:].any(0))[0]
    # plinth extent near cx0
    seg=a[Y0]; xs=np.where(seg[int(cx0)-260:int(cx0)+260])[0]+int(cx0)-260
    # contiguous run containing cx0
    r=seg.copy(); l=ndi.label(r)[0]; run=np.where(l==l[int(cx0)])[0]
    x0,x1=run.min(),run.max(); cx=(x0+x1)/2; hw=(x1-x0)/2+2
    keep=a.copy(); keep[:, :int(x0-30)]=False; keep[:,int(x1+30):]=False
    low=yy>YS; ell=((xx-cx)/hw)**2+((yy-YS)/(YB-YS))**2<=1
    keep[Y0-40:,:int(x0-3)]=False; keep[Y0-40:,int(x1+4):]=False
    keep&=~low|ell; keep[YB+2:]=False
    keep=ndi.binary_opening(keep,structure=np.ones((3,3)),iterations=2)|(keep&(yy<Y0-60))
    # drop neighbours: only component touching body
    l2,_=ndi.label(keep); m=l2==l2[int(np.where(lab==k)[0].mean()),int(np.where(lab==k)[1].mean())]
    ys,xs=np.where(m); sub=A[ys.min():ys.max()+1,xs.min():xs.max()+1].copy(); mm=m[ys.min():ys.max()+1,xs.min():xs.max()+1]
    sub[...,3]=np.asarray(Image.fromarray((mm*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.0)))
    objs[c]=Image.fromarray(sub)
res,s=tiles3.compose(objs)
for c,(cv,sz) in res.items(): cv.save(f'work/g10/trn/tiles/statue-{c}.png')
print('zoom',s,{c:v[1] for c,v in res.items()})
