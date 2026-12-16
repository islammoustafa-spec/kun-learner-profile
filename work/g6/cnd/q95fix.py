import sys; sys.path.insert(0,'work/g6/cnd')
import numpy as np
from PIL import Image
import cutg6
def arrows(o):
    a=np.array(o); h,w=a.shape[:2]
    cols=np.zeros(w,bool); cols[:int(w*0.14)]=True; cols[int(w*0.86):]=True
    m=(a[:,:,3]>20)&(a[:,:,:3].min(2)>185)&cols[None,:]
    a[m,0]=255;a[m,1]=140;a[m,2]=30;a[m,3]=255
    print('recoloured',m.sum()); return Image.fromarray(a)
cutg6.cut('work/raw/g6cnd_g95.png','output/grade 6/CND','q95','abcd',580,post={3:arrows})
