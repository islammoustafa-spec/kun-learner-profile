import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g9/con_')
from lib import *
import random
def ell(cv,o,cx,yb,sa=75):
    w=o.width*0.62; hh=max(14,o.height*0.05)
    m=Image.new('L',cv.size,0); ImageDraw.Draw(m).ellipse((cx-w/2+10,yb-hh*0.6,cx+w/2+10,yb+hh*1.0),fill=sa)
    m=m.filter(ImageFilter.GaussianBlur(max(8,hh*0.6))); cv.paste((90,90,100),(0,0),m)
def glowbg(cv,objs,pad=60):
    x0=min(x-o.width/2 for o,x,y in objs); x1=max(x+o.width/2 for o,x,y in objs)
    y0=min(y-o.height for o,x,y in objs); y1=max(y for o,x,y in objs)
    m=Image.new('L',(1024,1024),0); ImageDraw.Draw(m).ellipse((x0-pad,y0-pad,x1+pad,y1+pad),fill=120)
    m=m.filter(ImageFilter.GaussianBlur(45)); cv.paste((255,205,60),(0,0),m)
def one(o,k=None,h=None,w=None,glow=False,name=None,cy=512):
    if h: o=toh(o,h)
    if w: o=tow(o,w)
    objs=[(o,512,cy+o.height/2)]
    cv=Image.new('RGB',(1024,1024),BG)
    if glow: glowbg(cv,objs)
    for ob,cx,yb in objs: ell(cv,ob,cx,yb)
    for ob,cx,yb in objs: cv.paste(ob,(int(cx-ob.width/2),int(yb-ob.height)),ob)
    save_tile(cv,name)
def group(items,name,glow=False,cy=512,one=False):
    """items: list of (img, x_left, y_top) relative; centred as a group"""
    objs=[(o,x+o.width/2,y+o.height) for o,x,y in centered(items,cy=cy)]
    cv=Image.new('RGB',(1024,1024),BG)
    if glow: glowbg(cv,objs)
    if one:
        x0=min(cx-o.width/2 for o,cx,yb in objs); x1=max(cx+o.width/2 for o,cx,yb in objs); yb=max(y for o,cx,y in objs)
        dummy=Image.new('RGBA',(int(x1-x0),int(objs[0][0].height*1.3)))
        ell(cv,dummy,(x0+x1)/2,yb-10,sa=70)
    else:
        for o,cx,yb in objs: ell(cv,o,cx,yb,sa=55)
    for o,cx,yb in sorted(objs,key=lambda t:t[2]): cv.paste(o,(int(cx-o.width/2),int(yb-o.height)),o)
    save_tile(cv,name)
A=[cell('g9con_gridA_nobg.png',i) for i in range(4)]
def bubbled():
    im=Image.open(RAW+'g9con_gridB_nobg.png').convert('RGBA'); al=im.getchannel('A')
    rnd=random.Random(5); ov=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
    for (x0,y0,x1,y1) in ((205,1500,320,1730),(1222,1355,1338,1570)):
        n=0
        while n<70:
            x=rnd.uniform(x0+8,x1-8); y=rnd.uniform(y0,y1-6); r=rnd.uniform(3,8)
            if al.getpixel((int(x),int(y)))>200:
                d.ellipse((x-r,y-r,x+r,y+r),fill=(255,255,255,70),outline=(255,255,255,230),width=2)
                d.ellipse((x-r*.5,y-r*.6,x-r*.1,y-r*.2),fill=(255,255,255,255)); n+=1
    im=Image.alpha_composite(im,ov); im.putalpha(al); im.save(RAW+'g9con_gridB_bub.png')
bubbled()
B=[cell('g9con_gridB_bub.png',i) for i in range(4)]
C=[cell('g9con_gridC_nobg.png',i) for i in range(4)]
flask,cup,dish,beaker=A
SCALE=C[0]; QM=C[1]; SOAP1=C[2]; SOAP3=C[3]
def scale_t(n): one(SCALE,w=700,name=n)
def q_t(n): one(QM,h=640,name=n)
# bubbles on the fizzing bottles
def bubbles(im,seed):
    im=im.copy(); rnd=random.Random(seed); d=ImageDraw.Draw(im,'RGBA')
    return im
# ---- 241
scale_t('q241-a'); q_t('q241-d')
one(flask,h=540,name='q241-c')
cu=toh(cup,165); pitch=178
group([(cu,i*pitch,0) for i in range(5)],'q241-b')
# ---- 242
k=700/B[0].width
one(B[0],w=700,name='q242-a'); one(B[1],w=700,name='q242-b'); q_t('q242-c'); scale_t('q242-d')
# ---- 243 (tiles code)
TEAL=(30,170,190); ORG=(245,130,40)
tw,td,tt=150,110,24
tl=plane(rect(tw,td),TEAL,t=tt-6)
group([(tl,c*172,r*(tl.height+14)) for r in range(3) for c in range(5)],'q243-a')
sl=plane(rect(tw,td),ORG,t=tt,edge_dark=0.8)
def pile():
    Hh=14*tt+sl.height
    cvp=Image.new('RGBA',(sl.width,Hh),(0,0,0,0))
    for i in range(15): cvp.paste(sl,(0,Hh-sl.height-i*tt),sl)
    d=ImageDraw.Draw(cvp)
    for i in range(1,15):
        y=Hh-i*tt-1; d.line((6,y,sl.width-6,y),fill=(255,205,150,255),width=3)
    return cvp
P=pile(); group([(P,0,0)],'q243-d')
q_t('q243-b'); scale_t('q243-c')
# ---- 244
RED=(235,70,100); L=840; d_=150
strip=plane(rect(L,d_),RED,t=14,rnd=4); pc=plane(rect(L//4,d_),RED,t=14,rnd=1.5)
one(strip,w=strip.width,name='q244-c')
group([(pc,i*pc.width,0) for i in range(4)],'q244-d')
q_t('q244-a'); scale_t('q244-b')
# ---- 245
scale_t('q245-a'); one(SOAP3,h=600,name='q245-b'); one(SOAP1,h=600,name='q245-c'); q_t('q245-d')
# ---- 246
kk=580/beaker.height
one(dish,w=int(dish.width*kk),name='q246-a'); scale_t('q246-b'); q_t('q246-c'); one(beaker,h=580,glow=True,name='q246-d')
# ---- 247
VIO=(140,70,200); s=340; K=0.8
sq=plane(rect(s,s),VIO,k=K,t=14,rnd=3)
one(sq,w=sq.width,name='q247-a')
from s007 import star
h=s/2; g=h+5
tris=[ [(-h,0),(h,0),(0,-h)], [(-h,0),(h,0),(0,h)], [(0,-h),(0,h),(h,0)], [(0,-h),(0,h),(-h,0)] ]
offs=[(0,-g),(0,g),(g,0),(-g,0)]; items=[]
for tr,(ox,oy) in zip(tris,offs):
    poly=[(x+ox,y+oy) for x,y in tr]
    im=plane(poly,VIO,k=K,t=14,rnd=1.5)
    items.append((im,min(p[0] for p in poly),min(p[1] for p in poly)*K))
group(items,'q247-d',one=True)
q_t('q247-b'); scale_t('q247-c')
# ---- 248
sp=goldspoon(toh(cell('g9con_gridS_nobg.png',0),150))
def grid(ic,rows,px,py): 
    it=[]
    for r,n in enumerate(rows):
        for i in range(n): it.append((ic,i*px,r*py))
    return it
group(grid(sp,[5,5,5,4],80,152),'q248-b',glow=True)
group(grid(sp,[5,5,5,2],150,178),'q248-c')
q_t('q248-a'); scale_t('q248-d')
# ---- 250
g_,b_=cell('g9con_gridS_nobg.png',2),cell('g9con_gridS_nobg.png',3)
g_=toh(g_,165); b_=toh(b_,165)
group(grid(g_,[5,5,1],170,190),'q250-a')
group(grid(b_,[5,5,1],136,172),'q250-b')
q_t('q250-c'); scale_t('q250-d')
# ---- 249
one(B[3],w=700,name='q249-b'); one(B[2],w=700,name='q249-c'); scale_t('q249-a'); q_t('q249-d')
