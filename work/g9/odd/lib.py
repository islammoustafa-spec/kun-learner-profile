import numpy as np, math
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
def find_cards(im):
    a=np.asarray(im.convert('RGB')).astype(int)
    m=(a[...,0]>215)&(a[...,1]>205)&(a[...,2]>185)&((a[...,0]-a[...,2])<55)
    m=ndi.binary_opening(m,iterations=3)
    lab,n=ndi.label(m); sz=ndi.sum(m,lab,range(1,n+1))
    idx=np.argsort(sz)[::-1][:4]
    boxes=[]
    for i in idx:
        ys,xs=np.where(lab==i+1); boxes.append((xs.min(),ys.min(),xs.max(),ys.max()))
    boxes.sort(); return boxes
def shaded_disc(d,base,light=(-.4,-.5,.77),S=3):
    n=d*S; y,x=np.mgrid[0:n,0:n]; c=(n-1)/2; r=n/2
    dx=(x-c)/r; dy=(y-c)/r; rr=np.sqrt(dx**2+dy**2); m=(rr<=1).astype(float)
    z=np.sqrt(np.clip(1-rr**2,0,1)); df=np.clip(dx*light[0]+dy*light[1]+z*light[2],0,1)
    col=np.array(base,float)[None,None,:]*(0.5+0.75*df[...,None])+(df**30)[...,None]*150
    a=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(S*.6))
    im=Image.fromarray(np.clip(col,0,255).astype('uint8')).convert('RGBA'); im.putalpha(a)
    return im.resize((d,d),Image.LANCZOS)
def shadow_paste(base,layer,xy,off=(6,10),blur=8,alpha=90):
    al=layer.split()[3].point(lambda v:v*alpha//255)
    sh=Image.new('RGBA',layer.size,(60,40,30,0)); sh.putalpha(al)
    big=Image.new('RGBA',base.size,(0,0,0,0)); big.paste(sh,(xy[0]+off[0],xy[1]+off[1]),sh)
    big=big.filter(ImageFilter.GaussianBlur(blur)); base.alpha_composite(big)
    base.alpha_composite(layer,xy)
