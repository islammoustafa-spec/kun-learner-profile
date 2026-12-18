import numpy as np, random, os, sys
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
ROOT='/home/user/kun-learner-profile/'
IC=ROOT+'work/g10/cls/icons/'; RAW=ROOT+'work/raw/g9cls_'
RAWMAP={261:'b265',262:'b266',263:'b267',264:'b268',265:'b269',266:'b270',267:'g10b267',268:'b261',269:'b262',270:'b263'}
def rawpath(q): 
    n=RAWMAP[q]; return ROOT+'work/raw/'+(n[3:].join(['g10cls_','.png']) if n.startswith('g10') else 'g9cls_'+n+'.png')
OUT=ROOT+'output/grade 10/'
GOLD=(255,190,30)
_cache={}
def icon(n):
    if n not in _cache: _cache[n]=Image.open(IC+n+'.png').convert('RGBA')
    return _cache[n]
def hue(im,deg):
    r,g,b,a=im.split(); h,s,v=Image.merge('RGB',(r,g,b)).convert('HSV').split()
    h=h.point(lambda x:(x+int(deg/360*255))%256)
    rgb=Image.merge('HSV',(h,s,v)).convert('RGB'); rgb.putalpha(a); return rgb
# base icon + hue variants
VAR={'teddy':[('teddy',0),('teddy',0),('teddy',0)],
 'car':[('car',0),('car',200),('car',100)],
 'shirt':[('shirt',0),('shirt',120),('shirt',-120),('shirt',40)],
 'hat':[('hat',0),('hat',-50),('hat',170)],
 'carrot':[('carrot',0)],'potato':[('potato',0)],'chair':[('chair',0)],'table':[('table',0)],
 'pencil':[('pencil',0),('pencil2',0),('pencil',-40),('pencil',200),('pencil2',140)],
 'ruler':[('ruler',0)],
 'cup':[('cup',0),('cup2',0),('cup',-30),('cup2',60),('cup',100)],
 'plate':[('plate',0),('plate',150),('plate',-100)],
 'pillow':[('pillow',0),('pillow',150),('pillow',-120),('pillow',60),('pillow',100)],
 'sandal':[('sandal',0)],'boot':[('boot',0)],
 'button':[('button',0),('button2',0),('button',100),('button',60),('button2',-80)],
 'lemon':[('lemon',0)],'orange':[('orange',0)],'apple':[('apple',0)],'banana':[('banana',0)],'scale':[('scale',0)]}
ROT={'pencil':40,'ruler':25,'carrot':45,'banana':25,'sandal':20,'boot':15,'car':10,'plate':10,'potato':60,'lemon':40,'orange':60,'apple':12,'button':60,'cup':10,'pillow':14,'shirt':12,'hat':10,'teddy':10,'chair':6,'table':6,'scale':0}
def sprite(t,k,size,rng,rot=None):
    n,d=VAR[t][k%len(VAR[t])]; im=icon(n)
    if d: im=hue(im,d)
    w,h=im.size; s=size/np.sqrt(w*h); s=min(s,2.0*size/max(w,h)) if False else s
    if max(w,h)*s>2.0*size: s=2.0*size/max(w,h)
    im=im.resize((max(1,int(w*s)),max(1,int(h*s))),Image.LANCZOS)
    if rng.random()<0.5 and t not in('teddy',): im=im.transpose(Image.FLIP_LEFT_RIGHT)
    a=rot if rot is not None else rng.uniform(-ROT[t],ROT[t])
    if a: im=im.rotate(a,expand=True,resample=Image.BICUBIC)
    return im
def grid_for(N):
    best=None
    for c in range(2,7):
        for r in range(2,5):
            if c*r>=N and (best is None or (c*r-N,abs(c/r-1.5))<(best[0]*best[1]-N,abs(best[0]/best[1]-1.5))): best=(c,r)
    return best
def layout(N,W,H,rng):
    c,r=grid_for(N); cells=[(i,j) for i in range(c) for j in range(r)]; rng.shuffle(cells); cells=cells[:N]
    cw,ch=W/c,H/r; return [((i+.5)*cw+rng.uniform(-.13,.13)*cw,(j+.5)*ch+rng.uniform(-.13,.13)*ch) for i,j in cells]
def shadow(layer):
    a=layer.split()[3]; sh=Image.new('RGBA',layer.size,(60,40,20,0)); sh.putalpha(a.point(lambda x:int(x*0.42)))
    sh=sh.filter(ImageFilter.GaussianBlur(7)); out=Image.new('RGBA',layer.size,(0,0,0,0)); out.alpha_composite(sh,(9,13)); return out
def make_items(spec,cw,ch,seed,S=None):
    """spec: list of (type,count,scale). returns list of dict(type,group,sprite,x,y)"""
    rng=random.Random(seed); N=sum(c for _,c,_ in spec)
    c_,r_=grid_for(N); S=min((S or 150)*1.0 if S else 1e9, 0.82*min(cw/c_,ch/r_)); S=min(S,230)
    pos=layout(N,cw,ch,rng); items=[]; k=0
    seq=[]
    for gi,(t,c,sc) in enumerate(spec):
        for q in range(c): seq.append((gi,t,sc,q))
    rng.shuffle(seq)
    for (gi,t,sc,q),(x,y) in zip(seq,pos):
        items.append(dict(g=gi,t=t,sp=sprite(t,q+gi,S*sc,rng),x=x,y=y))
    return items
def render(items,size,offs=(0,0),extra=None):
    lay=Image.new('RGBA',size,(0,0,0,0))
    for it in items:
        s=it['sp']; lay.alpha_composite(s,(int(it['x']+offs[0]-s.width/2),int(it['y']+offs[1]-s.height/2)))
    return lay
def render_with_shadow(items,size,offs=(0,0)):
    out=Image.new('RGBA',size,(0,0,0,0))
    for it in items:   # per item so overlapping items don't merge shadows oddly
        l=render([it],size,offs); out.alpha_composite(shadow(l)); out.alpha_composite(l)
    return out
def hull_line(mask,margin,width,col=GOLD):
    from scipy.spatial import ConvexHull
    ys,xs=np.where(mask[::3,::3]); pts=np.stack([xs*3,ys*3],1); hv=pts[ConvexHull(pts).vertices]
    poly=Image.new('L',mask.shape[::-1],0); ImageDraw.Draw(poly).polygon([tuple(p) for p in hv],fill=255)
    d=ndi.distance_transform_edt(np.asarray(poly)==0)
    def band(m,w): return np.clip(w/2-np.abs(d-m)+0.5,0,1)
    H,W=mask.shape; out=np.zeros((H,W,4),float)
    dark=band(margin,width+5); main=band(margin,width); hi=band(margin-width*0.15,width*0.35)
    # inside-poly region (d==0) must not be coloured
    for a,c,al in((dark,(205,130,0),0.9),(main,col,1.0),(hi,(255,232,130),0.85)):
        al_=a*al; 
        for k in range(3): out[...,k]=out[...,k]*(1-al_)+c[k]*al_
        out[...,3]=1-(1-out[...,3])*(1-al_)
    img=Image.fromarray(np.clip(out*np.array([1,1,1,255]),0,255).astype('uint8'),'RGBA'); return img
MANUAL={262:(477,195,1168,711),268:(499,225,1167,695)}
def detect_quad(scene,q=None):
    if q in MANUAL:
        x0,y0,x1,y1=MANUAL[q]; return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)],None
    if q is not None and q>=261: return detect_rect(scene,q)
    if q in MANUAL:
        x0,y0,x1,y1=MANUAL[q]; return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)],None
    a=np.asarray(scene.convert('RGB')).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
    m=(r>205)&(g>192)&(b>165)&((r-b)<55)&(r-b>=-1); m=ndi.binary_opening(m,iterations=12)
    lab,n=ndi.label(m); s=ndi.sum(m,lab,range(1,n+1)); m=lab==(1+int(np.argmax(s))); m=ndi.binary_fill_holes(m)
    ys,xs=np.where(m); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
    def fit(pts):
        pts=np.array(pts,float); 
        for _ in range(3):
            A=np.polyfit(pts[:,0],pts[:,1],1); res=np.abs(np.polyval(A,pts[:,0])-pts[:,1]); pts=pts[res<=max(2,np.percentile(res,80))]
        return A
    cols=range(int(x0+.2*(x1-x0)),int(x0+.8*(x1-x0)),4); rows=range(int(y0+.2*(y1-y0)),int(y0+.8*(y1-y0)),4)
    top=fit([(x,np.where(m[:,x])[0].min()) for x in cols]); bot=fit([(x,np.where(m[:,x])[0].max()) for x in cols])
    lef=fit([(np.where(m[y])[0].min(),y) for y in rows][::1] and [(y,np.where(m[y])[0].min()) for y in rows]); rig=fit([(y,np.where(m[y])[0].max()) for y in rows])
    # top/bot: y=a x+b ; lef/rig: x=a y+b
    def inter(h,v):
        # y=h0 x+h1 ; x=v0 y+v1
        y=(h[0]*v[1]+h[1])/(1-h[0]*v[0]); x=v[0]*y+v[1]; return (x,y)
    tl,tr,br,bl=inter(top,lef),inter(top,rig),inter(bot,rig),inter(bot,lef)
    return [tl,tr,br,bl],m
def coeffs(dst,src):
    A=[];B=[]
    for (x,y),(u,v) in zip(dst,src):
        A.append([x,y,1,0,0,0,-u*x,-u*y]);B.append(u); A.append([0,0,0,x,y,1,-v*x,-v*y]);B.append(v)
    return np.linalg.solve(np.array(A,float),np.array(B,float))
def warp_onto(scene,layer,quad,fx=1.0):
    W,H=scene.size; cw,ch=layer.size
    # extend quad fx unchanged; map scene->layer
    c=coeffs(quad,[(0,0),(cw,0),(cw,ch),(0,ch)])
    big=Image.new('RGBA',(W,H),(0,0,0,0))
    w=layer.transform((W,H),Image.PERSPECTIVE,c,Image.BICUBIC)
    # clip layer to quad area implicitly by transform; composite
    out=scene.convert('RGBA'); out.alpha_composite(w); return out.convert('RGB')
CW,CH=1200,800
def card_layer(items,extra=None):
    lay=render_with_shadow(items,(CW,CH))
    return lay
def inset_quad(quad,f=0.06):
    (tl,tr,br,bl)=[np.array(p) for p in quad]
    # build quad of inner area: bilinear interpolation
    def P(u,v): return tuple((1-v)*((1-u)*tl+u*tr)+v*((1-u)*bl+u*br))
    return [P(f,f*1.4),P(1-f,f*1.4),P(1-f,1-f*1.4),P(f,1-f*1.4)]

def detect_rect(scene,q=None):
    a=np.asarray(scene.convert('RGB')).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
    m=(r>215)&(g>205)&(b>180)&((r-b)<50)&(r-b>=-3); m=ndi.binary_opening(m,iterations=14)
    lab,n=ndi.label(m); s=ndi.sum(m,lab,range(1,n+1)); m=lab==(1+int(np.argmax(s))); m=ndi.binary_fill_holes(m)
    ys,xs=np.where(m); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
    cols=range(int(x0+.25*(x1-x0)),int(x0+.75*(x1-x0)),6); rows=range(int(y0+.25*(y1-y0)),int(y0+.75*(y1-y0)),6)
    top=np.median([np.where(m[:,x])[0].min() for x in cols]); bot=np.median([np.where(m[:,x])[0].max() for x in cols])
    lef=np.median([np.where(m[y])[0].min() for y in rows]); rig=np.median([np.where(m[y])[0].max() for y in rows])
    return [(lef,top),(rig,top),(rig,bot),(lef,bot)],m
