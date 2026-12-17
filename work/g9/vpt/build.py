import numpy as np, os
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
R='work/raw/'; OUT='output/grade 9/VPT/'
def load(f,i):
    im=Image.open(R+f).convert('RGBA'); h=im.width//2; r,c=divmod(i,2)
    t=im.crop((c*h,r*h,(c+1)*h,(r+1)*h)); a=np.array(t.split()[3]); a[a<40]=0
    lab,n=ndi.label(a>0)
    if n>1:
        sz=ndi.sum(a>0,lab,range(1,n+1)); keep=[k+1 for k,s in enumerate(sz) if s>0.02*sz.max()]; a=a*np.isin(lab,keep)
    t.putalpha(Image.fromarray(a.astype('uint8'))); ys,xs=np.where(a>0)
    return t.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
O={}
O['drone']=load('g9vpt_gridA_rb.png',0);O['radio']=load('g9vpt_gridA_rb.png',1);O['kit']=load('g9vpt_gridA_rb.png',2);O['trophy']=load('g9vpt_gridA_rb.png',3)
O['pot']=load('g9vpt_gridB_rb.png',0);O['duck']=load('g9vpt_gridB_rb.png',1);O['pine']=load('g9vpt_gridB_rb.png',2);O['robot']=load('g9vpt_gridB_rb.png',3)
O['chess']=load('g9vpt_gridC_rb.png',0);O['clock']=load('g9vpt_gridC_rb.png',1);O['ward']=load('g9vpt_gridC_rb.png',2);O['ball']=load('g9vpt_gridC_rb.png',3)
O['apple']=load('g9vpt_gridD_rb.png',0);O['calc']=load('g9vpt_gridD_rb.png',1);O['stapler']=load('g9vpt_gridD_rb.png',2);O['speaker']=load('g9vpt_gridD_rb.png',3)
O['tp_front']=load('g9vpt_gridT2_rb.png',0);O['tp_back']=load('g9vpt_gridT2_rb.png',1);O['tp_starR']=load('g9vpt_gridT2_rb.png',2);O['tp_starL']=load('g9vpt_gridT2_rb.png',3)
O['jug_front']=load('g9vpt_gridJ_rb.png',0);O['jug_back']=load('g9vpt_gridJ_rb.png',1);O['cp_back']=load('g9vpt_gridJ_rb.png',2);O['cp_front']=load('g9vpt_gridJ_rb.png',3)
def sc(o,s): # scale so max dim = s
    f=s/max(o.size); return o.resize((max(1,round(o.width*f)),max(1,round(o.height*f))),Image.LANCZOS)
def mirror(o): return o.transpose(Image.FLIP_LEFT_RIGHT)
def shadow(layer,boxes,strength=70):
    sh=Image.new('L',layer.size,0); d=ImageDraw.Draw(sh)
    for (x0,x1,yb) in boxes:
        w=x1-x0; d.ellipse((x0+w*0.05,yb-w*0.045,x1-w*0.05,yb+w*0.05),fill=strength)
    return sh.filter(ImageFilter.GaussianBlur(10))
def compose(items, size=2400):
    """items: list of (img, cx, bottom_y) ; draw in order. returns RGBA canvas trimmed, with shadows"""
    W=size; cv=Image.new('RGBA',(W,W),(0,0,0,0)); boxes=[]
    for im,cx,yb in items:
        x0=int(cx-im.width/2); y0=int(yb-im.height)
        boxes.append((x0,x0+im.width,yb))
    shd=shadow(cv,boxes,60)
    for im,cx,yb in items:
        x0=int(cx-im.width/2); y0=int(yb-im.height); cv.alpha_composite(im,(x0+W//4,y0+W//2)) if False else None
    return cv,shd
def layout_tile(items, zoom_box, name, T=1024, fill=0.78):
    """items placed in a free coordinate space (centres/bottoms in px). zoom_box=(w,h) common bbox of the whole set, used for one common zoom"""
    pad=300; Wc=3000; Hc=3000
    cv=Image.new('RGBA',(Wc,Hc),(0,0,0,0)); sh=Image.new('L',(Wc,Hc),0); d=ImageDraw.Draw(sh)
    for im,cx,yb in items:
        x0=int(cx-im.width/2)+Wc//2; y1=int(yb)+Hc//2; w=im.width
        d.ellipse((x0+w*0.04,y1-w*0.05,x0+w*0.96,y1+w*0.06),fill=70)
    sh=sh.filter(ImageFilter.GaussianBlur(12))
    for im,cx,yb in items:
        cv.alpha_composite(im,(int(cx-im.width/2)+Wc//2,int(yb-im.height)+Hc//2))
    a=np.array(cv.split()[3]); s=np.array(sh)
    m=(a>0)|(s>8); ys,xs=np.where(m); bb=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
    return cv,sh,bb
def finish(sets, name, fill=0.78, T=1024):
    """sets: dict letter->(items). one common zoom for all tiles; each tile centred by own bbox"""
    res={}
    for L,items in sets.items(): res[L]=layout_tile(items,None,name)
    # common zoom: max of bbox sizes
    mw=max(b[2]-b[0] for _,_,b in res.values()); mh=max(b[3]-b[1] for _,_,b in res.values())
    z=min(T*fill/mw, T*fill/mh)
    for L,(cv,sh,bb) in res.items():
        cvc=cv.crop(bb); shc=sh.crop(bb)
        nw,nh=round(cvc.width*z),round(cvc.height*z)
        cvc=cvc.resize((nw,nh),Image.LANCZOS); shc=shc.resize((nw,nh),Image.LANCZOS)
        out=Image.new('RGB',(T,T),(242,242,242)); ox,oy=(T-nw)//2,(T-nh)//2
        out.paste((110,110,110),(ox,oy),shc.point(lambda v:int(v*0.8)))
        out.paste(cvc,(ox,oy),cvc)
        out.save(f'{OUT}{name}-{L}.webp','WEBP',quality=92); print(name,L,(nw,nh),'zoom',round(z,3))
    return z
