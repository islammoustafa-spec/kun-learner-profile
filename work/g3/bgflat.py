import sys,glob,shutil,os
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
def flat(p,old):
    im=Image.open(p).convert('RGB'); a=np.asarray(im).astype(int)
    g=a.mean(2); sp=a.max(2)-a.min(2)
    m=(g>=241)&(sp<=4)
    lab,n=ndi.label(m)
    edge=set(lab[0,:])|set(lab[-1,:])|set(lab[:,0])|set(lab[:,-1]); edge.discard(0)
    bg=np.isin(lab,list(edge))
    bg=ndi.binary_dilation(bg,iterations=1)&(g>=238)&(sp<=6)|bg
    o=a.copy(); o[bg]=242
    shutil.copy(p,os.path.join(old,os.path.basename(p)))
    Image.fromarray(o.astype('uint8')).save(p,'WEBP',quality=92)
if __name__=='__main__':
    old=sys.argv[1]
    for p in sys.argv[2:]: flat(p,old)
