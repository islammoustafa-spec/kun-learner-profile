"""G11 TRN tiles cut from rembg'd scenes. python3 -I work/g11/trn/tiles.py [kind...]"""
import sys,re,json,os,numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as ndi
sys.path.insert(0,'work/g10/trn')
import tiles3
COL=['red','blue','green','yellow','black','white']
pad0=45
RAW={'mast':'q251','train':'q252','river':'q253','rope':'q254b','ladder':'q255','antenna':'q256','corridor':'q258','pipe':'q259'}
def debench(R,a):
    H,W=a.shape; frac=a.mean(1); yb0=int(np.argmax(frac>0.8))
    top=a.copy(); top[yb0-4:]=False
    l1,n1=ndi.label(top.sum(0)>=20); ks=sorted(range(1,n1+1),key=lambda i:-(l1==i).sum())[:6]; rng=[]
    for k in ks:
        xs=np.where(l1==k)[0]; rng.append((xs.min(),xs.max()))
    global RNG; RNG=sorted(rng)
    cols=None
    pad=45; keepc=np.zeros(W,bool)
    for x0,x1 in rng: keepc[max(0,x0-pad):x1+pad]=True
    out=a.copy(); R=R.astype(float)
    for y in range(yb0-4,H):
        gap=a[y]&~keepc
        if gap.sum()<30: out[y]=False; continue
        wood=np.median(R[y][gap],0)
        d=np.sqrt(((R[y]-wood)**2).sum(1))
        r,g,b=R[y][:,0],R[y][:,1],R[y][:,2]; ratio=(g-b)/np.maximum(r-b,1)
        hue_wood=(r>g)&(g>b)&(r-b>45)&(ratio>0.3)&(ratio<0.68)
        out[y]=a[y]&keepc&~hue_wood&(d>45)
    out=ndi.binary_opening(out,iterations=2)
    return out
def detable(R,a):
    ys=np.where(a.any(1))[0]; yb=ys.max(); Rf=R.astype(float)
    y=int(ys.min()+0.45*(yb-ys.min())); xs=np.where(a[y])[0]; x0=xs.min()
    samp=Rf[y-60:y+60,x0+8:x0+40].reshape(-1,3); wood=np.median(samp,0); print('wood',wood)
    d=np.sqrt(((Rf-wood)**2).sum(2))
    out=a&(d>75); out=ndi.binary_opening(out,iterations=3)
    out=ndi.binary_closing(out,iterations=6)
    return out
def extract(kind):
    im=Image.open(f'work/raw/g11trn_{kind}_nb.png').convert('RGBA')
    raw=Image.open(f'work/raw/g11trn_{RAW[kind]}.png').convert('RGB'); assert raw.size==im.size
    A=np.asarray(im); a=A[...,3]>100
    if kind in ('mast','ladder','antenna'): a=debench(np.asarray(raw),a)
    if kind=='river': a=detable(np.asarray(raw),a)
    if kind in ('mast','ladder','antenna'):
        lab=np.zeros(a.shape,int)
        for j,(x0,x1) in enumerate(RNG,1): lab[:,max(0,x0-pad0):x1+pad0]=j
        lab=lab*a; n=6
    else:
        lab,n=ndi.label(ndi.binary_dilation(a,iterations=10))
    sz=ndi.sum(a,lab,range(1,n+1))
    top=np.argsort(sz)[::-1][:6]+1; assert len(top)==6
    comps=[]
    for k in top:
        m=a&(lab==k)
        if kind in ('mast','ladder','antenna'):
            l2,n2=ndi.label(ndi.binary_dilation(m,iterations=4)); 
            if n2>1:
                sz2=ndi.sum(m,l2,range(1,n2+1)); m=m&(l2==1+int(np.argmax(sz2)))
        ys,xs=np.where(m); comps.append((xs.mean(),k,m))
    comps.sort(key=lambda t:t[0]); out={}
    for c,(cx,k,m) in zip(COL,comps):
        ys,xs=np.where(m); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        mm=m[y0:y1,x0:x1]; sub=A[y0:y1,x0:x1].copy(); rs=np.asarray(raw)[y0:y1,x0:x1]
        solid=sub[...,3]>=230
        if kind=='ladder':
            core=mm.copy(); h=ndi.binary_fill_holes(core)&~core; l3,n3=ndi.label(h)
            for i3 in range(1,n3+1):
                if (l3==i3).sum()<400: core|=(l3==i3)
        else: core=ndi.binary_fill_holes(ndi.binary_closing(mm,iterations=3))
        if kind in ('mast','antenna'):
            h0=int(core.shape[0]*0.93); core[h0:]=ndi.binary_opening(core[h0:],structure=np.ones((3,3)),iterations=7)
            lc,nc=ndi.label(core); szc=ndi.sum(core,lc,range(1,nc+1)); core=lc==1+int(np.argmax(szc))
        repl=core&~solid; sub[repl,:3]=rs[repl]
        sub[...,3]=np.where(core,255,0)
        # deskew strips
        if kind=='corridor':
            ys2,xs2=np.where(core); P=np.c_[xs2,ys2].astype(float)
            TL=P[np.argmin(P[:,0]+P[:,1])]; BR=P[np.argmax(P[:,0]+P[:,1])]; TR=P[np.argmax(P[:,0]-P[:,1])]; BL=P[np.argmin(P[:,0]-P[:,1])]
            wd=(np.linalg.norm(TR-TL)+np.linalg.norm(BR-BL))/2; ht=(np.linalg.norm(BL-TL)+np.linalg.norm(BR-TR))/2
            o=Image.fromarray(sub).transform((int(wd),int(ht)),Image.QUAD,tuple(TL)+tuple(BL)+tuple(BR)+tuple(TR),Image.BICUBIC); sub=np.asarray(o)
        elif kind in ('train','river','rope','pipe'):
            ys2,xs2=np.where(core); X=np.c_[xs2-xs2.mean(),ys2-ys2.mean()]
            w,v=np.linalg.eigh(np.cov(X.T)); d=v[:,1]; ang=np.degrees(np.arctan2(d[0],d[1]))
            if ang>90: ang-=180
            if ang<-90: ang+=180
            o=Image.fromarray(sub); o=o.rotate(-ang,expand=True,resample=Image.BICUBIC) if abs(ang)>0.7 else o
            sub=np.asarray(o)
            print(kind,c,'angle',round(ang,1))
        o=Image.fromarray(sub); bb=o.split()[3].point(lambda v:255 if v>128 else 0).getbbox(); o=o.crop(bb)
        al=o.split()[3].filter(ImageFilter.GaussianBlur(1.0)); o.putalpha(al)
        out[c]=o
    return out
def run(kinds):
    for k in kinds:
        objs=extract(k)
        res,s=tiles3.compose(objs); os.makedirs('work/g11/trn/tiles',exist_ok=True)
        for c,(cv,sz) in res.items(): cv.save(f'work/g11/trn/tiles/{k}-{c}.png')
        print(k,'zoom',round(s,3),{c:v[1] for c,v in res.items()})
if __name__=='__main__': run(sys.argv[1:] or list(RAW))
