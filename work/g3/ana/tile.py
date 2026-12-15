import sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
SC=840
MODE="pct"
OKT=14
OUT='/home/user/kun-learner-profile/output/grade 3/ANA/'
def tiles(grid,q,letters='abcd',thr=28,marg=22,fade=110):
    im=Image.open(grid).convert('RGB'); W,H=im.size; h=W//2
    for i,L in enumerate(letters):
        r,c=divmod(i,2)
        t=np.asarray(im.crop((c*h+marg,r*h+marg,(c+1)*h-marg,(r+1)*h-marg))).astype(float)
        n=t.shape[0]
        # background estimate from border strip
        strip=np.concatenate([t[:14].reshape(-1,3),t[-14:].reshape(-1,3),t[:,:14].reshape(-1,3),t[:,-14:].reshape(-1,3)])
        med=np.median(t.reshape(-1,3),axis=0)
        ok=(np.abs(t-med).sum(2)<OKT).astype(float)
        sm=np.stack([ndi.gaussian_filter(t[...,k]*ok,70) for k in range(3)],-1)/np.maximum(ndi.gaussian_filter(ok,70),1e-3)[...,None]
        w0=np.clip(ndi.gaussian_filter(ok,70)*8,0,1)[...,None]
        bgm=sm*w0+med*(1-w0)
        if MODE=='strip': bgm=np.median(strip,axis=0)
        t=np.clip(t*(242/bgm),0,255)
        # feather edges
        yy,xx=np.mgrid[0:n,0:n]; d=np.minimum(np.minimum(yy,n-1-yy),np.minimum(xx,n-1-xx)).astype(float)
        w=np.clip(d/fade,0,1)[...,None]; w=w*w*(3-2*w)
        t=t*w+242*(1-w)
        dev=np.abs(t-242).sum(2)>thr*1.5
        dev=ndi.binary_opening(dev,iterations=2)
        lab,k=ndi.label(dev); cy=cx=n/2
        if k:
            sizes=ndi.sum(dev,lab,range(1,k+1)); keep=np.isin(lab,[j+1 for j,s in enumerate(sizes) if s>0.08*sizes.max()])
            ys,xs=np.where(keep); cy=(ys.min()+ys.max())/2; cx=(xs.min()+xs.max())/2
        S=SC/n
        tile=Image.fromarray(t.astype('uint8')).resize((SC,SC),Image.LANCZOS)
        cv=Image.new('RGB',(1024,1024),(242,242,242))
        ox=int(round(512-cx*S)); oy=int(round(512-cy*S))
        ox=max(0,min(1024-SC,ox)); oy=max(0,min(1024-SC,oy))
        cv.paste(tile,(ox,oy)); cv.save(f'{OUT}{q}-{L}.webp','WEBP',quality=92)
if __name__=='__main__':
    if len(sys.argv)>3: OKT=float(sys.argv[3])
    if len(sys.argv)>4: MODE=sys.argv[4]
    tiles(sys.argv[1],sys.argv[2],marg=int(sys.argv[5]) if len(sys.argv)>5 else 22)
