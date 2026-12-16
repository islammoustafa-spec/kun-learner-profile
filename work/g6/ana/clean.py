import numpy as np, sys
from PIL import Image
from scipy import ndimage as ndi
def fix(path,out,box):
    im=Image.open(path).convert('RGB'); a=np.asarray(im).astype(float)
    x0,y0,x1,y1=box
    reg=a[y0:y1,x0:x1]
    m=(reg.min(2)>215)
    m=ndi.binary_dilation(m,iterations=8)
    for c in range(3):
        ch=reg[...,c]; w=(~m).astype(float)
        num=ndi.gaussian_filter(ch*w,25); den=ndi.gaussian_filter(w,25)
        fill=num/np.maximum(den,1e-3)
        reg[...,c]=np.where(m,fill,ch)
    a[y0:y1,x0:x1]=reg
    Image.fromarray(a.astype('uint8')).save(out)
if __name__=='__main__':
    R='/home/user/kun-learner-profile/work/raw/'
    fix(R+'g6ana_q32.png',R+'g6ana_q32c.png',(1408,995,1714,1148))
    fix(R+'g6ana_q34.png',R+'g6ana_q34c.png',(1745,1010,1990,1117))
    fix(R+'g6ana_q40.png',R+'g6ana_q40c.png',(1377,1010,1684,1117))
