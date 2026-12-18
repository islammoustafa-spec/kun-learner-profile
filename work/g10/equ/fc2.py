import numpy as np, math
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
def ridge(bgim):
    g=np.asarray(bgim.convert('L')).astype(float)
    f=np.abs(g-ndi.gaussian_filter(g,5))
    return ndi.gaussian_filter(f,1.0)
def find_chains(F,g):
    cx,cy,a,b=g; H,W=F.shape
    th=np.radians(np.arange(0,360,2))
    rings=[(cx+a*0.97*math.cos(t),cy+b*0.97*math.sin(t)) for t in th]
    best=None
    for hx in range(int(cx-140),int(cx+141),14):
        for hy in range(110,360,14):
            sc=[]
            for rx,ry in rings:
                n=int(math.hypot(rx-hx,ry-hy)/4)
                xs=np.linspace(hx,rx,n).astype(int); ys=np.linspace(hy,ry,n).astype(int)
                # skip near ends
                s=F[ys[n//10:],xs[n//10:]]
                sc.append(np.mean(np.minimum(s,12)))   # cap so bright blobs dont dominate
            sc=np.array(sc)
            # pick 3 best separated peaks
            pk=[];idx=np.argsort(-sc)
            for i in idx:
                if all(min(abs(i-j),len(sc)-abs(i-j))>12 for j in pk): pk.append(i)
                if len(pk)==3: break
            tot=sum(sc[i] for i in pk)
            if best is None or tot>best[0]: best=(tot,hx,hy,[(rings[i],sc[i]) for i in pk])
    return best
