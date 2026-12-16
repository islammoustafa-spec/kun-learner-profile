import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g6/con')
from lib import *
import numpy as np
W,H=1672,941
ARROW=Image.open(R+'work/g6/con/arrow.png')
def load(n): return Image.open(RAW+n).convert('RGB').resize((W,H),Image.LANCZOS)
def put(cv,o,cx,yb,shadow=True,sa=95):
    if shadow:
        w=o.width; hh=max(6,int(o.height*0.10))
        sh=Image.new('L',cv.size,0); ImageDraw.Draw(sh).ellipse((cx-w*.48,yb-hh*.7,cx+w*.48,yb+hh*.8),fill=sa)
        sh=sh.filter(ImageFilter.GaussianBlur(max(3,hh*.5))); cv.paste((60,35,20),(0,0),sh)
    cv.paste(o,(int(cx-o.width/2),int(yb-o.height)),o)
def arrow(cv,cx,ytop_obj,h=78):
    a=ARROW.resize((int(ARROW.width*h/ARROW.height),h),Image.LANCZOS)
    # glow
    g=Image.new('RGBA',cv.size,(0,0,0,0)); gm=Image.new('L',cv.size,0)
    gm.paste(a.getchannel('A'),(int(cx-a.width/2),int(ytop_obj-h-6)))
    gm=gm.filter(ImageFilter.GaussianBlur(14)).point(lambda v:min(255,int(v*1.4)))
    cv.paste((255,225,90),(0,0),gm)
    cv.paste(a,(int(cx-a.width/2),int(ytop_obj-h-6)),a)
def divider(cv):
    ImageDraw.Draw(cv).rectangle((0,H//2-3,W,H//2+2),fill=(60,50,106))
def rowx(n,pitch,cx=836): 
    t=(n-1)*pitch; return [cx-t/2+i*pitch for i in range(n)]
def pebble_scene():
    cv=load('g6con_003empty.png')
    gr=cell('gridD_nobg.png',0); br=cell('gridD_nobg.png',1)
    pw=72; g=sc(gr,pw/gr.width); b=sc(br,pw/br.width)
    OFF=474; yb_back=322; yb_front=358; pitch=74
    xs=[x for x in rowx(15,pitch,cx=640)]
    for off,pile in ((0,False),(OFF,True)):
        for x in xs: put(cv,g,x,yb_back+off)
        if not pile:
            for x in xs: put(cv,b,x,yb_front+off)
        else:
            # pile 5,4,3,2,1 at right
            pcx=1395; ph=b.height*0.78
            for r,n in enumerate([5,4,3,2,1]):
                y=yb_front+off-r*ph
                for x in rowx(n,pw*0.98,cx=pcx): put(cv,b,x,y,sa=70)
    arrow(cv,xs[0],yb_back-g.height+10)
    divider(cv); return cv
def key_scene():
    cv=load('g6con_008empty.png')
    kg=cell('gridE_nobg.png',0); ks=cell('gridE_nobg.png',1)
    kh=78; g=sc(kg,kh/kg.height); s=sc(ks,kh/ks.height)
    OFF=474; yb_back=262; yb_front=332
    top=rowx(12,112); 
    for x in top: put(cv,g,x,yb_back)
    for x in top: put(cv,s,x,yb_front)
    comp=rowx(14,g.width*1.12)
    for x in comp: put(cv,g,x,yb_back+OFF)
    for x in top: put(cv,s,x,yb_front+OFF)
    arrow(cv,top[0],yb_back-kh+8)
    divider(cv); return cv
def acorn_scene():
    cv=load('g6con_app1empty.png')
    a1=cell('gridE_nobg.png',2)
    ah=90; a=sc(a1,ah/a1.height)
    OFF=474; yb_back=272; yb_front=350
    row=rowx(10,112)
    wide=rowx(10,156)
    # two colour variants: top row natural, bottom row tinted (greener)
    arr=np.asarray(a).astype(float); t=arr.copy(); t[...,0]*=1.12; t[...,1]*=1.3; t[...,2]*=0.85
    a2=Image.fromarray(np.clip(t,0,255).astype('uint8'),'RGBA')
    for x in row: put(cv,a,x,yb_back); 
    for x in row: put(cv,a2,x,yb_front)
    for x in wide: put(cv,a,x,yb_back+OFF)
    for x in row: put(cv,a2,x,yb_front+OFF)
    arrow(cv,row[0],yb_back-ah+8)
    divider(cv); return cv
if __name__=='__main__':
    which=sys.argv[1]
    cv={'003':pebble_scene,'008':key_scene,'app1':acorn_scene}[which]()
    cv.save('/tmp/claude-0/s/365946204365/scratchpad/sc_'+which+'.png')
