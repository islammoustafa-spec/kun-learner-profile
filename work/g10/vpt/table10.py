import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
im=Image.open('work/raw/g9vpt_table_rb.png').convert('RGBA')
a=np.array(im.split()[3]); a[a<40]=0
lab,n=ndi.label(a>0); sz=ndi.sum(a>0,lab,range(1,n+1)); keep=[k+1 for k,s in enumerate(sz) if s>0.003*sz.max()]
a=a*np.isin(lab,keep); im.putalpha(Image.fromarray(a.astype('uint8')))
ys,xs=np.where(a>0); bb=(xs.min(),ys.min(),xs.max()+1,ys.max()+1); print(bb)
P={'far':(1019,287),'left':(361,794),'near':(1024,1119),'right':(1682,776)}
def glow(base,pos,r=210):
    W,H=base.size; g=np.zeros((H,W),float); yy,xx=np.mgrid[0:H,0:W]
    d=np.hypot(xx-pos[0],yy-pos[1]); g=np.clip(1-d/r,0,1)**1.6
    arr=np.array(base.convert('RGB')).astype(float)/255
    gl=np.stack([g*1.0,g*0.82,g*0.25],-1)
    # halo behind + additive on top
    out=1-(1-arr)*(1-gl*0.85)
    return Image.fromarray((np.clip(out,0,1)*255).astype('uint8'))
def halo(size,pos,r,power=1.2):
    W,H=size; yy,xx=np.mgrid[0:H,0:W]; d=np.hypot(xx-pos[0],yy-pos[1]); return np.clip(1-d/r,0,1)**power
def tile(which,name):
    base=Image.new('RGB',im.size,(242,242,242)); arr=np.array(base).astype(float)
    if which:
        h=halo(im.size,P[which],300,1.0)[...,None]; col=np.array([255,205,50.])
        arr=arr*(1-h)+col*h
    base=Image.fromarray(arr.astype('uint8'))
    sh=Image.new('L',im.size,0); d=ImageDraw.Draw(sh)
    d.ellipse((bb[0]+80,bb[3]-150,bb[2]-80,bb[3]+10),fill=45); sh=sh.filter(ImageFilter.GaussianBlur(30))
    base.paste((120,120,120),(0,0),sh)
    base.paste(im,(0,0),im)
    if which:
        arr=np.array(base).astype(float)/255; g=halo(im.size,P[which],230,1.3)[...,None]
        gl=np.concatenate([g*1.0,g*0.85,g*0.3],-1)
        arr=1-(1-arr)*(1-gl*1.0); base=Image.fromarray((np.clip(arr,0,1)*255).astype('uint8'))
    cx,cy=(bb[0]+bb[2])/2,(bb[1]+bb[3])/2; side=max(bb[2]-bb[0],bb[3]-bb[1])/0.86
    box=(int(cx-side/2),int(cy-side/2),int(cx+side/2),int(cy+side/2))
    base.crop(box).resize((1024,1024),Image.LANCZOS).save(name,'WEBP',quality=92)
import sys
def run(q,order): # order: letters->position
    for L,w in order.items(): tile(w,f'output/grade 10/VPT/q{q}-{L}.webp')
run(377,{'a':'right','b':'far','c':'left','d':'near'})
run(378,{'a':'right','b':'far','c':'near','d':'left'})
run(379,{'a':'right','b':'near','c':'left','d':'far'})
