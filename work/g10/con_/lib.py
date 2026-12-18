import numpy as np, os, sys
from PIL import Image, ImageFilter, ImageDraw, ImageChops
R='/home/user/kun-learner-profile/'
RAW=R+'work/raw/'
OUT=R+'output/grade 10/CON_/'
SCR='/tmp/claude-0/s/365946204365/scratchpad/'
W,H=1672,941; PH=470
BG=(242,242,242)
ARROW=Image.open(R+'work/g10/con_/arrow.png').convert('RGBA')

def band(png,y0,h=720):
    """crop a panel band (2560 wide) -> 1672x470"""
    im=Image.open(RAW+png).convert('RGB').crop((0,y0,2560,y0+h))
    return im.resize((W,PH),Image.LANCZOS)

def _lerp(a,b,t): return tuple(int(a[i]*(1-t)+b[i]*t) for i in range(3))

def plane(poly,col,k=0.7,t=10,ss=4,rnd=2.5,edge_dark=0.62,gloss=0.30):
    """planar shape lying on a table seen obliquely: poly in plane coords (x,y); y squashed by k; thickness t."""
    pts=[(x*ss,y*k*ss) for x,y in poly]
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    pad=6*ss
    x0,y0=min(xs)-pad,min(ys)-pad; w=int(max(xs)-x0+pad); h=int(max(ys)-y0+pad+t*ss)
    P=[(x-x0,y-y0) for x,y in pts]
    top=Image.new('L',(w,h),0); ImageDraw.Draw(top).polygon(P,fill=255)
    top=top.filter(ImageFilter.GaussianBlur(rnd*ss)).point(lambda v:255 if v>128 else 0)
    ed=ImageChops.offset(top,0,int(t*ss))
    full=ImageChops.lighter(top,ed)
    cv=Image.new('RGBA',(w,h),(0,0,0,0))
    dark=_lerp(col,(0,0,0),1-edge_dark)
    cv.paste(Image.new('RGBA',(w,h),dark+(255,)),(0,0),ed)
    # top face gradient
    g=np.zeros((h,w,3),float); yy=np.linspace(0,1,h)[:,None]
    light=_lerp(col,(255,255,255),0.35)
    for c in range(3): g[...,c]=light[c]*(1-yy)+col[c]*yy
    gi=Image.fromarray(g.astype('uint8'),'RGB').convert('RGBA')
    cv.paste(gi,(0,0),top)
    # rim highlight
    inner=top.filter(ImageFilter.MinFilter(2*ss+1))
    rim=ImageChops.subtract(top,inner)
    rimc=Image.new('RGBA',(w,h),_lerp(col,(255,255,255),0.6)+(255,))
    rimm=ImageChops.multiply(rim,Image.new('L',(w,h),150))
    cv.paste(rimc,(0,0),rimm)
    # gloss band upper left
    gl=Image.new('L',(w,h),0); d=ImageDraw.Draw(gl)
    d.polygon([(0,0),(w*0.75,0),(w*0.35,h*0.55),(0,h*0.55)],fill=int(255*gloss))
    gl=gl.filter(ImageFilter.GaussianBlur(6*ss)); gl=ImageChops.multiply(gl,top)
    cv.paste(Image.new('RGBA',(w,h),(255,255,255,255)),(0,0),gl)
    bb=cv.getchannel('A').getbbox(); cv=cv.crop(bb)
    return cv.resize((max(1,cv.width//ss),max(1,cv.height//ss)),Image.LANCZOS)

def rect(w,d): return [(0,0),(w,0),(w,d),(0,d)]

def shadow_under(cv,o,cx,yb,sa=90,blur=6,dx=6,dy=4,sq=0.45):
    """soft shadow from silhouette of o squashed, anchored at bottom centre"""
    a=o.getchannel('A')
    s=a.resize((o.width,max(2,int(o.height*sq))),Image.LANCZOS)
    m=Image.new('L',cv.size,0)
    m.paste(s,(int(cx-o.width/2+dx),int(yb-s.height+dy+2)))
    m=m.filter(ImageFilter.GaussianBlur(blur)).point(lambda v:int(v*sa/255))
    cv.paste((50,30,15),(0,0),m)

def put(cv,o,cx,yb,sh=True,sa=110):
    if sh: shadow_under(cv,o,cx,yb,sa=sa)
    cv.paste(o,(int(round(cx-o.width/2)),int(round(yb-o.height))),o)

def arrow(cv,cx,ytop,h=80):
    a=ARROW.resize((int(ARROW.width*h/ARROW.height),h),Image.LANCZOS)
    gm=Image.new('L',cv.size,0)
    pos=(int(cx-a.width/2),int(ytop-h-4)); gm.paste(a.getchannel('A'),pos)
    gm=gm.filter(ImageFilter.GaussianBlur(14)).point(lambda v:min(255,int(v*1.4)))
    cv.paste((255,225,90),(0,0),gm); cv.paste(a,pos,a)

def divider(cv):
    ImageDraw.Draw(cv).rectangle((0,PH-3,W,PH+2),fill=(60,50,106))

def two_panel(bg,y0=200):
    cv=Image.new('RGB',(W,H),(60,50,106))
    b=band(bg,y0)
    cv.paste(b,(0,0)); cv.paste(b,(0,H-PH))
    return cv
OFF=H-PH  # 471

def rowx(n,pitch,cx=836):
    t=(n-1)*pitch; return [cx-t/2+i*pitch for i in range(n)]

def glow(cv,box,col=(255,190,30),rad=22,blur=14,rr=28):
    gl=Image.new('L',cv.size,0); x0,y0,x1,y1=box
    ImageDraw.Draw(gl).rounded_rectangle((x0-rad,y0-rad,x1+rad,y1+rad),rr,fill=255)
    gl=gl.filter(ImageFilter.GaussianBlur(blur)); cv.paste(col,(0,0),gl)

# ---- answer tiles
def tile_canvas(objs,sstrength=70,glow_obj=None):
    """objs: list of (RGBA, cx, yb) in 1024 canvas"""
    cv=Image.new('RGB',(1024,1024),BG)
    for o,cx,yb in objs: shadow_under(cv,o,cx,yb,sa=sstrength,blur=10,dx=8,dy=6,sq=0.30)
    for o,cx,yb in objs: cv.paste(o,(int(round(cx-o.width/2)),int(round(yb-o.height))),o)
    return cv
def centered(objs_rel,cy=512,cx=512):
    """objs_rel: list of (img, x_left, y_top) in relative layout -> centre group bbox on canvas"""
    x0=min(x for _,x,_ in objs_rel); y0=min(y for _,_,y in objs_rel)
    x1=max(x+o.width for o,x,_ in objs_rel); y1=max(y+o.height for o,_,y in objs_rel)
    ox=cx-(x0+x1)/2; oy=cy-(y0+y1)/2
    return [(o,x+ox,y+oy) for o,x,y in objs_rel]
def save_tile(cv,name):
    cv.save(OUT+name+'.webp','WEBP',quality=92); print(name)

def cell(grid,pos,thr=40):
    im=Image.open(RAW+grid).convert('RGBA'); h=im.size[0]//2; r,c=divmod(pos,2)
    t=im.crop((c*h,r*h,(c+1)*h,(r+1)*h))
    a=np.asarray(t)[...,3]; ys,xs=np.where(a>thr)
    return t.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def sc(o,k): return o.resize((max(1,round(o.width*k)),max(1,round(o.height*k))),Image.LANCZOS)
def toh(o,h): return sc(o,h/o.height)
def tow(o,w): return sc(o,w/o.width)
def tint(o,r=1.0,g=1.0,b=1.0):
    a=np.asarray(o).astype(float); a[...,0]*=r; a[...,1]*=g; a[...,2]*=b
    return Image.fromarray(np.clip(a,0,255).astype('uint8'),'RGBA')
def goldspoon(o):
    a=np.asarray(o).astype(float); l=a[...,:3].mean(axis=2,keepdims=True)
    gold=np.concatenate([l*1.25,l*1.0,l*0.45],axis=2)
    a[...,:3]=np.clip(gold*0.85+a[...,:3]*0.15,0,255)
    return Image.fromarray(a.astype('uint8'),'RGBA')
