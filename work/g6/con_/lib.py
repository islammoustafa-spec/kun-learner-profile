import numpy as np, os
from PIL import Image, ImageFilter, ImageDraw
R='/home/user/kun-learner-profile/'
RAW=R+'work/raw/'
OUT=R+'output/grade 6/CON/'
BG=(242,242,242)
def cell(grid,pos,thr=40):
    im=Image.open(RAW+grid).convert('RGBA'); h=im.size[0]//2; r,c=divmod(pos,2)
    t=im.crop((c*h,r*h,(c+1)*h,(r+1)*h))
    a=np.asarray(t)[...,3]; ys,xs=np.where(a>thr)
    return t.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def sc(o,k): return o.resize((max(1,round(o.width*k)),max(1,round(o.height*k))),Image.LANCZOS)
def tile(objs,cy=None,shadow=True,sstrength=55):
    """objs: list of (RGBA, x_center, y_bottom) placed on 1024 canvas"""
    cv=Image.new('RGB',(1024,1024),BG)
    for o,cx,yb in objs:
        if shadow:
            w=o.width; hh=max(10,int(o.height*0.07))
            sh=Image.new('L',(1024,1024),0); ImageDraw.Draw(sh).ellipse((cx-w*.45,yb-hh*.6,cx+w*.45,yb+hh*.9),fill=sstrength)
            sh=sh.filter(ImageFilter.GaussianBlur(max(5,hh*.7))); cv.paste((110,110,120),(0,0),sh)
    for o,cx,yb in objs:
        cv.paste(o,(int(cx-o.width/2),int(yb-o.height)),o)
    return cv
def single(o,target,mode='max',cy=520,shadow=True):
    """scale so max(w,h)=target (or w=target)"""
    k=target/(max(o.width,o.height) if mode=='max' else o.width)
    o2=sc(o,k); yb=cy+o2.height/2
    return tile([(o2,512,yb)],shadow=shadow)
def save(cv,name):
    cv.save(OUT+name+'.webp','WEBP',quality=92); print(name)
