import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
R='/home/user/kun-learner-profile/work/raw/'
def _crop(im,thr=40):
    a=np.asarray(im)[:,:,3]; ys,xs=np.where(a>thr)
    return im.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def cell(f,r,c,n=3,thr=40):
    im=Image.open(R+f).convert('RGBA'); s=im.width//n
    return _crop(im.crop((c*s,r*s,(c+1)*s,(r+1)*s)),thr)
def comps(im,minarea=3000):
    """connected components of alpha; returns list of RGBA crops sorted left->right"""
    a=np.asarray(im)[:,:,3]>40
    a=ndi.binary_dilation(a,iterations=6)
    l,n=ndi.label(a); out=[]
    for i,s in enumerate(ndi.find_objects(l)):
        m=(l[s]==i+1)
        if m.sum()<minarea: continue
        sub=np.asarray(im)[s].copy(); mm=ndi.binary_dilation(m,iterations=2)
        sub[~mm,3]=0
        out.append((s[1].start,Image.fromarray(sub)))
    return [o for _,o in sorted(out,key=lambda t:t[0])]
ICON={}
def load():
    A,B,C='g11cnd_sArm.png','g11cnd_sBrm.png','g11cnd_sCrm.png'
    names={A:['dehum','hygro','cupflame','ice','scaleH','scaleL','truck','srvbad','srvok'],
           B:['snail','fastweb','salt','unlock','lock','camera','receipt','labelbox','melt'],
           C:['rise','dam','cold','heater','robot','kettle','meltcup','brokenfan','detector']}
    for f,ns in names.items():
        for i,n in enumerate(ns): ICON[n]=cell(f,i//3,i%3)
    g9='g9cnd_g91rm.png'; ICON['fan']=cell(g9,0,0,2); ICON['window']=cell(g9,1,0,2)
    ICON['docok']=cell('g9cnd_g97rm.png',0,0,2); ICON['box']=cell('g9cnd_g97rm.png',1,1,2)
    ICON['rivlow']=cell('g9cnd_g98rm.png',0,0,2)
    ICON['smoke']=cell('g10cnd_g93.png',0,1,2)
    ICON['bulbhg']=cell('g10cnd_g95.png',1,1,2)
    bh=comps(ICON['bulbhg'],2000); ICON['bulb']=bh[0]
    # question mark: left component of g10 g94 TR (? + bridge)
    q=comps(cell('g10cnd_g94.png',0,1,2),1500); ICON['q']=q[0]
    return ICON
def shadow_paste(canvas,o,cx,cy,blur=10,op=90,dy=8):
    """paste RGBA o centred at cx,cy on RGBA canvas with soft shadow"""
    x=int(cx-o.width/2); y=int(cy-o.height/2)
    a=o.split()[3]
    sh=Image.new('RGBA',o.size,(0,0,0,0)); sh.putalpha(a.point(lambda v:v*op//255))
    pad=blur*3; big=Image.new('RGBA',(o.width+2*pad,o.height+2*pad),(0,0,0,0)); big.paste(sh,(pad,pad))
    big=big.filter(ImageFilter.GaussianBlur(blur)); canvas.alpha_composite(big,(x-pad,y-pad+dy)) if x-pad>=0 and y-pad+dy>=0 else canvas.paste(big,(x-pad,y-pad+dy),big)
    canvas.alpha_composite(o,(x,y)) if x>=0 and y>=0 else canvas.paste(o,(x,y),o)
def fit(o,w,h):
    s=min(w/o.width,h/o.height); return o.resize((max(1,int(o.width*s)),max(1,int(o.height*s))),Image.LANCZOS)
def redX(size):
    """glossy red 3D X, RGBA size x size"""
    S=size*2; im=Image.new('RGBA',(S,S),(0,0,0,0)); 
    def bar(p0,p1,col,wd):
        l=Image.new('L',(S,S),0); d=ImageDraw.Draw(l); d.line([p0,p1],fill=255,width=wd)
        r=wd//2; 
        for p in (p0,p1): d.ellipse((p[0]-r,p[1]-r,p[0]+r,p[1]+r),fill=255)
        return l
    m=int(S*0.1); wd=int(S*0.2)
    l=Image.new('L',(S,S),0)
    l=Image.composite(Image.new('L',(S,S),255),l,bar((m,m),(S-m,S-m),0,wd))
    l=Image.composite(Image.new('L',(S,S),255),l,bar((S-m,m),(m,S-m),0,wd))
    la=np.asarray(l).astype(float)/255
    # shading: gradient by distance transform
    dt=ndi.distance_transform_edt(la>0.5); dt=dt/dt.max()
    base=np.zeros((S,S,3)); 
    top=np.array([255,95,85]); dark=np.array([170,10,20])
    t=np.clip(dt,0,1)[...,None]**0.6
    base=dark*(1-t)+top*t
    # light from top-left
    gy,gx=np.gradient(ndi.gaussian_filter(dt,6)); sh=np.clip(-(gx+gy)*40,-0.35,0.35)[...,None]
    base=np.clip(base*(1+sh),0,255)
    out=np.dstack([base,la*255]).astype('uint8'); im=Image.fromarray(out,'RGBA')
    return im.resize((size,size),Image.LANCZOS)
def cross(o,frac=0.85):
    o=o.copy(); s=int(max(o.size)*frac); X=redX(s)
    big=Image.new('RGBA',(max(o.width,s),max(o.height,s)),(0,0,0,0))
    big.alpha_composite(o,((big.width-o.width)//2,(big.height-o.height)//2))
    # shadow of X
    sh=X.copy(); sh.putalpha(X.split()[3].point(lambda v:v//3)); sh=sh.filter(ImageFilter.GaussianBlur(5))
    ox=(big.width-s)//2; oy=(big.height-s)//2
    big.alpha_composite(sh,(ox+4,oy+8)); big.alpha_composite(X,(ox,oy)); return big
def arrow(size,direction='down',col=(255,255,255)):
    """white bevelled block arrow RGBA, size = height"""
    S=size*2; w=int(S*0.7); im=Image.new('L',(w,S),0); d=ImageDraw.Draw(im)
    sw=int(w*0.36); hh=int(S*0.45)
    d.polygon([(w//2-sw//2,0),(w//2+sw//2,0),(w//2+sw//2,S-hh),(w,S-hh),(w//2,S),(0,S-hh),(w//2-sw//2,S-hh)],fill=255)
    m=im.filter(ImageFilter.GaussianBlur(1.2)); a=np.asarray(m).astype(float)/255
    dt=ndi.distance_transform_edt(a>0.5); dt=np.clip(dt/18,0,1)
    base=np.array(col,float)*(0.80+0.2*dt[...,None])
    out=np.dstack([base,a*255]).astype('uint8'); r=Image.fromarray(out,'RGBA').resize((w//2,size),Image.LANCZOS)
    if direction=='up': r=r.rotate(180)
    elif direction=='left': r=r.rotate(-90,expand=True)
    elif direction=='right': r=r.rotate(90,expand=True)
    return r
def flat_tile(o,size=1024,fill=0.62,common=None):
    pass
