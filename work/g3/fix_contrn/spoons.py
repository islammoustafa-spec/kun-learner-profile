import numpy as np, random
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
R='/home/user/kun-learner-profile/'
im=Image.open(R+'work/raw/g3fix_q226_src.png').convert('RGB'); a=np.asarray(im).astype(float)
mx=a.max(2); mn=a.min(2); sat=(mx-mn)/np.maximum(mx,1)
reg=np.zeros(sat.shape,bool); reg[200:305,255:1395]=True
m=(sat<0.21)&reg
m=ndi.binary_closing(m,iterations=2); m=ndi.binary_opening(m,iterations=1); m=ndi.binary_fill_holes(m)
lab,n=ndi.label(m); sz=ndi.sum(m,lab,range(1,n+1))
comps=[i+1 for i in range(n) if sz[i]>1200]
print(n,len(comps),[int(sz[c-1]) for c in comps])
sp=[]
for c in comps:
    mm=lab==c; ys,xs=np.where(mm); b=(xs.min()-3,ys.min()-3,xs.max()+4,ys.max()+4)
    al=Image.fromarray((mm*255).astype('uint8')).filter(ImageFilter.GaussianBlur(0.8))
    o=im.convert('RGBA'); o.putalpha(al); sp.append(o.crop(b)); print(sp[-1].size)
import pickle; pickle.dump([s for s in sp],open('/tmp/claude-0/s/365946204365/scratchpad/sp.pkl','wb'))
