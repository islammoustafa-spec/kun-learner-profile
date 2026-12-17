import numpy as np
from PIL import Image, ImageFilter
raw=np.asarray(Image.open('work/raw/g9cnd_g96b.png').convert('RGB')).astype(int)
rm=Image.open('work/raw/g9cnd_g96brm.png').convert('RGBA'); a=np.asarray(rm).copy()
R,G,B=raw[...,0],raw[...,1],raw[...,2]
w=((B-R)>95)&(G>150)&(B>190)
# keep only wave pixels near the satellite quadrants (not battery etc): quadrants b,c,d
w[:1024,:1024]=False
from scipy import ndimage as ndi
w=ndi.binary_opening(w,iterations=1); w=ndi.binary_dilation(w,iterations=2)
al=Image.fromarray((w*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))
al=np.asarray(al)
new=a.copy()
m=(al>0)&(a[...,3]<200)
new[m,:3]=raw[m]
new[m,3]=np.maximum(a[m,3],al[m])
Image.fromarray(new).save('work/raw/g9cnd_g96bfix.png')
