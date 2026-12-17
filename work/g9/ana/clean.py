import numpy as np
from PIL import Image
from scipy import ndimage as ndi
R='/home/user/kun-learner-profile/work/raw/'
def fix(path,out,box):
    im=Image.open(path).convert('RGB'); a=np.asarray(im).astype(float)
    x0,y0,x1,y1=box; reg=a[y0:y1,x0:x1]
    m=ndi.binary_dilation(reg.min(2)>200,iterations=5)
    for c in range(3):
        ch=reg[...,c]; w=(~m).astype(float)
        fill=ndi.gaussian_filter(ch*w,12)/np.maximum(ndi.gaussian_filter(w,12),1e-3)
        reg[...,c]=np.where(m,fill,ch)
    a[y0:y1,x0:x1]=reg; Image.fromarray(a.astype('uint8')).save(out)
fix(R+'g9ana_q31.png',R+'g9ana_q31c.png',(1470,1070,1730,1112))
fix(R+'g9ana_q32.png',R+'g9ana_q32c.png',(1470,1075,1690,1115))
for q in (31,32):
    Image.open(R+f'g9ana_q{q}c.png').convert('RGB').resize((1672,941),Image.LANCZOS).save(f'/home/user/kun-learner-profile/output/grade 9/ANA/q{q}.webp','WEBP',quality=90)
