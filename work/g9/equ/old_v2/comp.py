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
        arr=np.array(t); mm=m[ys.min():ys.max()+1,xs.min():xs.max()+1]
        arr[:,:,3]=np.where(mm,arr[:,:,3],0); out.append(Image.fromarray(arr))
    return out
def sized(ic,w): return ic.resize((int(w),int(ic.height*w/ic.width)),Image.LANCZOS)
def shadow(canvas,cx,y,w,op=110):
    sh=Image.new('L',canvas.size,0); d=ImageDraw.Draw(sh)
    d.ellipse((cx-w*0.55,y-w*0.09,cx+w*0.55,y+w*0.12),fill=op)
    sh=sh.filter(ImageFilter.GaussianBlur(w*0.05)); canvas.paste((40,25,10),(0,0),sh)
def pan(im,cx,base_y,main,n,extras,dw,cols=5,step=0.9,side=False):
    """main icon n times in rows of `cols`; extras: list of (icon,width) put in free slots after drums"""
    slots=[(main,k%cols,k//cols,dw) for k in range(n)]
    nxt=n
    for ic,w in extras:
        r,c=divmod(nxt,cols)
        if side or (c==0 and nxt>0 and False):
            slots.append((ic,cols,0,w)) 
        elif nxt==n and n%cols==0 and n>0:
            slots.append((ic,(cols-1)/2,n//cols,w))
        else:
            slots.append((ic,c,r,w))
        nxt+=1
    maxc=max(s[1] for s in slots); minc=min(s[1] for s in slots)
    x0=cx-(maxc+minc)/2*dw
    h=sized(main,dw).height*step
    for img,c,r,wd in sorted(slots,key=lambda s:s[2]):
        ic=sized(img,wd); x=x0+c*dw; y=base_y-r*h
        shadow(im,x,y,wd,110 if r==0 else 150)
        im.paste(ic,(int(x-ic.width/2),int(y-ic.height)),ic)
def save(im,out):
    im.resize((1672,941),Image.LANCZOS).save(out,'WEBP',quality=90)
