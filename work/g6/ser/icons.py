from PIL import Image
import numpy as np
R='work/raw/g6ser_ic%s_nb.png'
M={'A':['stone','marble','jar','crate_3q'],'C':['crate','brick','tile','card'],'D':['circle','square','triangle','arrow']}
for k,names in M.items():
    im=Image.open(R%k).convert('RGBA'); h=im.width//2
    for i,n in enumerate(names):
        r,c=divmod(i,2); t=im.crop((c*h,r*h,(c+1)*h,(r+1)*h))
        a=np.asarray(t)[...,3]; ys,xs=np.where(a>20)
        t=t.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1)); t.save(f'work/g6/ser/icons/{n}.png'); print(n,t.size)
