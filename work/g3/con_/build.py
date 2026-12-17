import numpy as np, os, json, random
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
R='/home/user/kun-learner-profile/'
RAW=R+'work/raw/'
OUT=R+'output/grade 3/CON/'
os.makedirs(OUT,exist_ok=True)
BG=242
def tile(grid,pos):
    im=Image.open(RAW+grid).convert('RGB'); h=im.size[0]//2; r,c=divmod(pos,2)
    t=im.crop((c*h+8,r*h+8,(c+1)*h-8,(r+1)*h-8)); a=np.asarray(t).astype(float)
    g=a.mean(2); med=np.median(np.concatenate([g[:30].ravel(),g[:,:30].ravel(),g[:,-30:].ravel()]))
    sat=np.abs(a[...,0]-a[...,1])+np.abs(a[...,1]-a[...,2])
    sm=ndi.gaussian_filter(g,3); gy,gx=np.gradient(sm)
    ok=((np.hypot(gx,gy)<0.6)&(sat<14)).astype(float); ok=ndi.binary_erosion(ok>0,iterations=3).astype(float)
    den=ndi.gaussian_filter(ok,60); bgm=np.where(den>0.08,ndi.gaussian_filter(g*ok,60)/np.maximum(den,1e-3),med); bgm=np.clip(bgm,200,255)
    res=np.clip(a/bgm[...,None]*BG,0,255).astype('uint8')
    return Image.fromarray(res)
def mask_of(t,thr=40,shadowcut=True):
    a=np.asarray(t).astype(float); d=np.abs(a-BG).sum(2)
    m=d>thr; m=ndi.binary_opening(m,iterations=1); m=ndi.binary_closing(m,iterations=2); m=ndi.binary_fill_holes(m)
    lab,n=ndi.label(m); s=ndi.sum(m,lab,range(1,n+1)); m=lab==(1+int(np.argmax(s)))
    return m
def edge_mask(t,thr=7):
    g=np.asarray(t).astype(float).mean(2); g=ndi.gaussian_filter(g,1.2); gy,gx=np.gradient(g); e=np.hypot(gx,gy)>thr*0.35
    m=ndi.binary_closing(e,iterations=4); m=ndi.binary_fill_holes(m); m=ndi.binary_opening(m,iterations=2)
    lab,n=ndi.label(m); sz=ndi.sum(m,lab,range(1,n+1)); m=lab==(1+int(np.argmax(sz))); return ndi.binary_erosion(m,iterations=1)
def icon(grid,pos,thr=60,edge=False):
    t=tile(grid,pos)
    if edge:
        a=np.asarray(t).astype(float); d=np.abs(a-BG).sum(2); sat=np.abs(a[...,0]-a[...,1])+np.abs(a[...,1]-a[...,2])
        m=(d>edge)|(sat>50); m=ndi.binary_closing(m,iterations=3); m=ndi.binary_fill_holes(m); m=ndi.binary_opening(m,iterations=2)
        lab,n=ndi.label(m); sz=ndi.sum(m,lab,range(1,n+1)); m=lab==(1+int(np.argmax(sz)))
    else: m=mask_of(t,thr)
    ys,xs=np.where(m); b=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
    al=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.0))
    o=t.convert('RGBA'); o.putalpha(al); return o.crop(b)
def scaled(o,k): return o.resize((max(1,int(o.width*k)),max(1,int(o.height*k))),Image.LANCZOS)
def canvas(): return Image.new('RGB',(1024,1024),(BG,)*3)
def shadow(cv,x0,y1,w,strength=70,hh=None):
    hh=hh or max(8,int(w*.12)); sh=Image.new('L',(1024,1024),0)
    ImageDraw.Draw(sh).ellipse((x0+w*.06,y1-hh*.55,x0+w*.94,y1+hh*.6),fill=strength)
    sh=sh.filter(ImageFilter.GaussianBlur(max(4,hh*.5))); cv.paste((120,120,130),(0,0),sh)
def paste(cv,o,x,y): cv.paste(o,(int(x),int(y)),o)
def row(ic,N,pitch,cx=512,cy=520,shadow_s=70):
    cv=canvas(); w,h=ic.size; total=(N-1)*pitch+w; x=cx-total/2; base=cy+h/2
    for k in range(N): shadow(cv,x+k*pitch,base,w,shadow_s,hh=max(6,int(h*.12)))
    for k in range(N): paste(cv,ic,x+k*pitch,base-h)
    return cv
def single_glass(grid,pos,scale,cx=512,cy=520,pad=70):
    scale=float(scale)
    t=tile(grid,pos); a=np.asarray(t).astype(float); d=np.abs(a-BG).sum(2)>28
    d=ndi.binary_opening(d,iterations=2); lab,n=ndi.label(ndi.binary_dilation(d,iterations=8)); s=ndi.sum(d,lab,range(1,n+1))
    keep=np.isin(lab,[i+1 for i in range(n) if s[i]>400]); ys,xs=np.where(keep&d)
    b=(max(0,xs.min()-pad),max(0,ys.min()-pad),min(t.width,xs.max()+pad),min(t.height,ys.max()+pad))
    A=np.asarray(t).astype(float); dd=np.abs(A-BG).sum(2); w=np.clip((dd-14)/30,0,1); w=ndi.gaussian_filter(w,2)
    wb=np.where(dd<14,0,w); A=BG+(A-BG)*np.clip(w*1.0+ (dd>=45),0,1)[...,None]
    t=Image.fromarray(np.clip(A,0,255).astype('uint8'))
    c=t.crop(b); c=c.resize((int(c.width*scale),int(c.height*scale)),Image.LANCZOS)
    # feathered paste
    m=Image.new('L',c.size,0); ImageDraw.Draw(m).rectangle((pad*scale*.5,pad*scale*.5,c.width-pad*scale*.5,c.height-pad*scale*.5),fill=255)
    m=m.filter(ImageFilter.GaussianBlur(pad*scale*.18))
    objw=(xs.max()-xs.min())*scale; objh=(ys.max()-ys.min())*scale
    cv=canvas(); cv.paste(c,(int(cx+0.06*objw-c.width/2),int(cy-c.height/2)),m)
    return cv,(objw,objh)
def objsize(grid,pos):
    t=tile(grid,pos); a=np.asarray(t).astype(float); d=np.abs(a-BG).sum(2)>28
    d=ndi.binary_opening(d,iterations=2); lab,n=ndi.label(ndi.binary_dilation(d,iterations=8)); s=ndi.sum(d,lab,range(1,n+1))
    keep=np.isin(lab,[i+1 for i in range(n) if s[i]>400]); ys,xs=np.where(keep&d); return xs.max()-xs.min(),ys.max()-ys.min()
def save(cv,name): cv.save(OUT+name+'.webp','WEBP',quality=92); print(name)
