import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g9/equ')
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
from chain import chain_mask, thin
def front_mask(bgim,g,thr=0.10):
    cx,cy,a,b=g; W,H=bgim.size
    x0=int(cx-a-80); x1=int(cx+a+80); y0=int(cy-700); y1=int(cy+b+40)
    sub=bgim.crop((x0,y0,x1,y1)); m=thin(chain_mask(sub))
    m=ndi.binary_dilation(m,iterations=1)
    lab,n=ndi.label(m,structure=np.ones((3,3)))
    keep=np.zeros_like(m)
    for i,s in enumerate(ndi.find_objects(lab)):
        comp=lab[s]==i+1
        if comp.sum()<150 or (s[0].stop-s[0].start)<60: continue
        ys,xs=np.where(comp); bottom=ys.max()+s[0].start+y0
        if bottom>cy+thr*b:  # chain ends at a ring in front of the floor centre line
            keep[s]|=comp
    full=np.zeros((H,W),bool); full[y0:y1,x0:x1]=keep[:y1-y0,:x1-x0]
    return full
