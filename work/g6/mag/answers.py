import sys; sys.path.insert(0,'work/g6/mag')
import numpy as np
from PIL import Image, ImageFilter
import lib, build
BG=(242,242,242)
# key letter and answer texts per item: list of 'C','S','T','ALL' for A..D ; shapes
ANS={'001':'CSTL','002':'STLC','003':'TLCS','004':'LCST','005':'CSTL','006':'STLC','007':'TLCS','008':'LCST','009':'CSTL','APP1':'STLC'}
# decode: 'C' circle,'S' square,'T' triangle,'L' level (all same)
IDX={'C':0,'S':1,'T':2}
H=0.56
def to_tile(img,scale_h,glowed):
    # img RGBA panel with pad; crop to alpha bbox of panel-ish (exclude shadow) by its own bbox
    a=np.asarray(img.split()[3]); ys,xs=np.where(a>200); bb=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
    obj=img.crop(bb)
    return obj
def make(k):
    q,spec=build.ITEMS[k]
    im=Image.open(f'work/raw/g6mag{k}.png').convert('RGB').resize((1672,941))
    fb,ps=build.layout(k,im)
    ref_h=ps[0]['ph']+10  # px of panel in scene
    f=1024*H/ref_h
    for n,c in enumerate(ANS[k]):
        canvas=Image.new('RGBA',(1024,1024),BG+(255,))
        if c!='L':
            r=lib.render(ps[IDX[c]],pad=110); r=r.resize((int(r.width*f),int(r.height*f)),Image.LANCZOS)
            a=np.asarray(r.split()[3]); ys,xs=np.where(a>200)
            r=lib.glow(r,rad=int(18*f)+6,strength=0.7,grow=int(8*f))
            # centre by panel body bbox (alpha>200)
            cx=(xs.min()+xs.max())/2; cy=(ys.min()+ys.max())/2
            canvas.alpha_composite(r,(int(512-cx),int(512-cy)))
        else:
            # three equal sections on a level line
            ps3=[dict(ps[0],shape=s,rows=6,cols=6,dx=1,dy=1,cw=1,ch=1) for s in lib.BADGE]
            p0=ps[0]; pw=p0['pw']; aw=pw-2*0.05*pw; ah=p0['ph']-2*0.05*pw-p0['bz']; pp=min(aw/6,ah/6)
            for p in ps3: p.update(dx=pp,dy=pp,cw=pp*0.8,ch=pp*0.8)
            rs=[lib.render(p) for p in ps3]
            w3=1024*0.86; each=w3/3; f3=each/(pw+10)
            f3=min(f3,f)
            rs=[r.resize((int(r.width*f3),int(r.height*f3)),Image.LANCZOS) for r in rs]
            tot=Image.new('RGBA',(sum(r.width-int(60*f3) for r in rs)+int(60*f3),rs[0].height),(0,0,0,0)); x=0
            for r in rs: tot.alpha_composite(r,(x,0)); x+=r.width-int(60*f3)
            a=np.asarray(tot.split()[3]); ys,xs=np.where(a>200); cx=(xs.min()+xs.max())/2; cy=(ys.min()+ys.max())/2
            canvas.alpha_composite(tot,(int(512-cx),int(512-cy)))
        canvas.convert('RGB').save(f'output/grade 6/MAG/q{q}-{"abcd"[n]}.webp',quality=94)
if __name__=='__main__':
    for k in sys.argv[1:]: make(k); print(k)
