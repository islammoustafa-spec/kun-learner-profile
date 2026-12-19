import numpy as np
from PIL import Image, ImageDraw, ImageFilter
im=Image.open('../../raw/g10ana_q32.png').convert('RGB'); a=np.asarray(im).astype(float)
H,W=a.shape[:2]
wins=[(795,295,1215,672),(1350,295,1770,672),(795,862,1215,1245),(1350,862,1770,1245)]
out=a.copy()
yy,xx=np.mgrid[0:H,0:W]
for (x0,y0,x1,y1) in wins:
    ins=14
    px0,py0,px1,py1=x0+ins,y0+ins,x1-ins,y1-ins
    pm=Image.new('L',(W,H),0); ImageDraw.Draw(pm).rounded_rectangle([px0,py0,px1,py1],44,fill=255)
    fill=np.zeros_like(a)
    for y in range(py0-2,py1+3):
        L=a[y,x0+6:x0+13].mean(0); R=a[y,x1-13:x1-6].mean(0)
        t=np.linspace(0,1,W)[None,:]
        t=np.clip((np.arange(W)-x0)/(x1-x0),0,1)[:,None]
        fill[y]=L*(1-t)+R*t
    # smooth rows to avoid noise
    fill[py0-2:py1+3]=np.stack([np.convolve(np.pad(fill[py0-2:py1+3,:,c],((6,6),(0,0)),mode='edge')[:,0],np.ones(13)/13,'valid')[:,None]*0+0 for c in range(3)],-1) if False else fill[py0-2:py1+3]
    m=np.asarray(pm.filter(ImageFilter.GaussianBlur(4))).astype(float)/255
    out=out*(1-m[...,None])+fill*m[...,None]
Image.fromarray(np.clip(out,0,255).astype('uint8')).save('../../raw/g11ana_tea_empty.png')
Image.fromarray(np.clip(out,0,255).astype('uint8')).resize((1280,720)).save('/tmp/claude-0/s/365946204365/scratchpad/tea.png')
