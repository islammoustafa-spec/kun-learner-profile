import numpy as np
from PIL import Image
from scipy import ndimage as ndi
im=Image.open('/home/user/kun-learner-profile/work/raw/g11odd_g27.png').convert('RGB')
t=np.asarray(im.crop((1024,0,2048,1024))).astype(float)
h,w,_=t.shape
yy,xx=np.mgrid[0:h,0:w]
# fit quadratic bg on border region excluding centre box
m=np.ones((h,w),bool); m[150:700,150:900]=False
# exclude shadow area approx lower right of cloud: use border only
A=np.stack([np.ones(h*w),xx.ravel(),yy.ravel(),xx.ravel()**2,yy.ravel()**2,(xx*yy).ravel()],1)
bg=np.zeros_like(t)
for c in range(3):
    co,*_=np.linalg.lstsq(A[m.ravel()],t[...,c].ravel()[m.ravel()],rcond=None)
    bg[...,c]=(A@co).reshape(h,w)
d=np.abs(t-bg).sum(2)
a=np.clip((d-5)/20,0,1)
a=ndi.binary_closing(ndi.binary_opening(a>0.5,iterations=2),iterations=8)
lab,n=ndi.label(a); sz=ndi.sum(a,lab,range(1,n+1)); a=lab==(np.argmax(sz)+1)
a=ndi.binary_fill_holes(a)
al=ndi.gaussian_filter(ndi.binary_opening(a,iterations=5).astype(float),3)*np.clip((775-yy)/12,0,1)
Image.fromarray(np.dstack([t.astype('uint8'),(al*255).astype('uint8')]),'RGBA').save('cloud_cut.png')
bgc=Image.new('RGBA',(w,h),(190,120,200,255)); bgc.alpha_composite(Image.open('cloud_cut.png')); bgc.convert('RGB').resize((512,512)).save('/tmp/claude-0/s/365946204365/scratchpad/cloud.png')
