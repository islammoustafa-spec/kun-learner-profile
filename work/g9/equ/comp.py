import sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
R='/home/user/kun-learner-profile/work/raw/'
def icons(path):
    im=Image.open(path).convert('RGBA'); W=im.size[0]//2; out=[]
    for i in range(4):
        r,c=divmod(i,2); t=im.crop((c*W,r*W,(c+1)*W,(r+1)*W)); a=np.array(t)[:,:,3]
        a2=ndi.binary_opening(a>40,iterations=2); lab,n=ndi.label(a2)
        s=ndi.sum(a2,lab,range(1,n+1)); m=lab==1+int(np.argmax(s))
        ys,xs=np.where(m); t=t.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
        # kill pixels not in main component
        arr=np.array(t); mm=m[ys.min():ys.max()+1,xs.min():xs.max()+1]
        arr[:,:,3]=np.where(mm,arr[:,:,3],0); out.append(Image.fromarray(arr))
    return out
def sized(ic,w):
    return ic.resize((int(w),int(ic.height*w/ic.width)),Image.LANCZOS)
def shadow(canvas,cx,y,w,op=110):
    sh=Image.new('L',canvas.size,0); d=ImageDraw.Draw(sh)
    d.ellipse((cx-w*0.55,y-w*0.09,cx+w*0.55,y+w*0.12),fill=op)
    sh=sh.filter(ImageFilter.GaussianBlur(w*0.05)); canvas.paste((40,25,10),(0,0),sh)
def build(bg,pans,drum,nd,weight,ww,base_y,dw=150,cols=5,extra=None,dy_scale=0.9):
    """pans: list of cx; nd: list drums per pan; weight: list of icon or None; ww: widths. returns image"""
    im=Image.open(bg).convert('RGB')
    for cx,n,wt,w in zip(pans,nd,weight,ww):
        d=sized(drum,dw); step=d.height*dy_scale
        items=[]  # (img,col,row)
        rows=(n+cols-1)//cols if n else 0
        slots=[]
        for k in range(n): slots.append((drum,k%cols,k//cols,dw))
        # weight slot
        if wt is not None:
            if n==0: slots.append((wt,2,0,w))
            else:
                last=n-1; r=last//cols; c=last%cols
                if c<cols-1: slots.append((wt,c+1,r,w))
                else: slots.append((wt,(cols-1)/2,r+1,w))
        # position: columns centred
        x0=cx-(cols-1)/2*dw
        # draw bottom rows first (back-to-front: upper rows first so lower overlap? use bottom last)
        for img,c,r,wd in sorted(slots,key=lambda s:s[2]):
            ic=sized(img,wd); x=x0+c*dw; y=base_y-r*step
            shadow(im,x,y,wd,110 if r==0 else 150)
            im.paste(ic,(int(x-ic.width/2),int(y-ic.height)),ic)
    return im
