"""G11 TRN tiles cut from rembg'd scenes. python3 -I work/g11/trn/tiles.py [kind...]"""
import sys,re,json,os,numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as ndi
sys.path.insert(0,'work/g10/trn')
import tiles3
COL=['red','blue','green','yellow','black','white']
RAW={'mast':'q251','train':'q252','river':'q253','rope':'q254b','ladder':'q255','antenna':'q256','corridor':'q258','pipe':'q259'}
def debench(R,a):
    H,W=a.shape; frac=a.mean(1); yb0=int(np.argmax(frac>0.35))
    top=a.copy(); top[yb0-4:]=False
    lab,n=ndi.label(ndi.binary_dilation(top,iterations=6)); sz=ndi.sum(top,lab,range(1,n+1))
    ks=np.argsort(sz)[::-1][:6]+1; cols=np.zeros(W,bool); rng=[]
    for k in ks:
        xs=np.where(((lab==k)&top).any(0))[0]; rng.append((xs.min(),xs.max()))
    pad=45; keepc=np.zeros(W,bool)
    for x0,x1 in rng: keepc[max(0,x0-pad):x1+pad]=True
    out=a.copy(); R=R.astype(float)
    for y in range(yb0-4,H):
        gap=a[y]&~keepc
        if gap.sum()<30: out[y]=False; continue
        wood=np.median(R[y][gap],0)
        d=np.sqrt(((R[y]-wood)**2).sum(1))
        out[y]=a[y]&keepc&(d>60)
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
    lab,n=ndi.label(ndi.binary_dilation(a,iterations=10)); sz=ndi.sum(a,lab,range(1,n+1))
    top=np.argsort(sz)[::-1][:6]+1; assert len(top)==6
    comps=[]
    for k in top:
        m=a&(lab==k); ys,xs=np.where(m); comps.append((xs.mean(),k,m))
    comps.sort(key=lambda t:t[0]); out={}
    for c,(cx,k,m) in zip(COL,comps):
        ys,xs=np.where(m); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        mm=m[y0:y1,x0:x1]; sub=A[y0:y1,x0:x1].copy(); rs=np.asarray(raw)[y0:y1,x0:x1]
        solid=sub[...,3]>=230
        core=ndi.binary_fill_holes(ndi.binary_closing(mm,iterations=3))
        repl=core&~solid; sub[repl,:3]=rs[repl]
        sub[...,3]=np.where(core,255,0)
        # deskew strips
        if kind in ('train','river','rope','corridor','pipe'):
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
