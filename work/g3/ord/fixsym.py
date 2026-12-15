import numpy as np
from PIL import Image
from scipy import ndimage as ndi
def fix(n,box,out):
    im=Image.open(f'ord2_{n}.png').convert('RGB'); a=np.asarray(im).astype(float)
    x0,y0,x1,y1=box; t=a[y0:y1,x0:x1].copy()
    L=t.mean(2); m=L>np.median(L)+0.3*(L.max()-np.median(L))
    m=ndi.binary_dilation(m,iterations=5)
    # restrict to blob nearest centre
    for k in range(3):
        c=t[...,k]; known=~m
        f=np.where(known,c,c[known].mean())
        for i in range(600):
            f=np.where(known,c,ndi.uniform_filter(f,5,mode='nearest'))
        t[...,k]=f
    a[y0:y1,x0:x1]=t
    Image.fromarray(a.astype('uint8')).save(out)
    Image.fromarray(a.astype('uint8')).crop((x0-60,y0-60,x1+60,y1+60)).resize(((x1-x0+120)*3,(y1-y0+120)*3)).save(out.replace('.png','_chk.png'))
import sys
#fix('s006',(2015,265,2090,365),'ord2_s006f.png')
fix('s003',(695,185,745,230),'ord2_s003f.png')
fix('s008',(1780,225,1835,280),'ord2_s008f.png')
