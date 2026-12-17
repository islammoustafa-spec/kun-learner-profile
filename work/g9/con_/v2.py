"""v2: enlarged CON scenes q243, q248, q250 + answer tiles with ONE common zoom per set. Run: python3 -I work/g9/con_/v2.py [243|248|250]"""
import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g9/con_')
from lib import *
import lib
def band2(png,y0,h=720,patch=None):
    im=Image.open(RAW+png).convert('RGB')
    if patch:
        for (x,y,w,hh,dx) in patch:   # cover a stray item with wood from dx px to the left
            src=im.crop((x+dx,y,x+dx+w,y+hh)); m=Image.new('L',(w,hh),0); ImageDraw.Draw(m).rectangle((12,12,w-12,hh-12),fill=255)
            im.paste(src,(x,y),m.filter(ImageFilter.GaussianBlur(8)))
    return im.crop((0,y0,2560,y0+h)).resize((W,PH),Image.LANCZOS)
def two(bg,y0,patch=None):
    cv=Image.new('RGB',(W,H),(60,50,106)); b=band2(bg,y0,patch=patch); cv.paste(b,(0,0)); cv.paste(b,(0,H-PH)); return cv
def rowput(cv,ic,n,x0,pitch,yb,**k):
    for i in range(n): put(cv,ic,x0+ic.width/2+i*pitch,yb,**k)
def bbox_of(cv,box):  # for size reporting
    return None
# ---------------- helpers for tiles
def ell(cv,o,cx,yb,sa=75):
    w=o.width*0.62; hh=max(14,o.height*0.05)
    m=Image.new('L',cv.size,0); ImageDraw.Draw(m).ellipse((cx-w/2+10,yb-hh*0.6,cx+w/2+10,yb+hh*1.0),fill=sa)
    m=m.filter(ImageFilter.GaussianBlur(max(8,hh*0.6))); cv.paste((90,90,100),(0,0),m)
def glowbg(cv,objs,pad=60):
    x0=min(x-o.width/2 for o,x,y in objs); x1=max(x+o.width/2 for o,x,y in objs)
    y0=min(y-o.height for o,x,y in objs); y1=max(y for o,x,y in objs)
    m=Image.new('L',(1024,1024),0); ImageDraw.Draw(m).ellipse((x0-pad,y0-pad,x1+pad,y1+pad),fill=120)
    m=m.filter(ImageFilter.GaussianBlur(45)); cv.paste((255,205,60),(0,0),m)
SIZES={}
def group(items,name,glow=False,cy=512,pile=False):
    objs=[(o,x+o.width/2,y+o.height) for o,x,y in centered(items,cy=cy)]
    x0=min(cx-o.width/2 for o,cx,yb in objs); x1=max(cx+o.width/2 for o,cx,yb in objs); y0=min(yb-o.height for o,cx,yb in objs); y1=max(yb for o,cx,yb in objs)
    SIZES[name]=(round(x1-x0),round(y1-y0))
    cv=Image.new('RGB',(1024,1024),BG)
    if glow: glowbg(cv,objs,pad=50)
    if pile:
        ell(cv,Image.new('RGBA',(int(x1-x0),int(objs[0][0].height*1.3))),(x0+x1)/2,y1-10,sa=70)
    else:
        for o,cx,yb in objs: ell(cv,o,cx,yb,sa=55)
    for o,cx,yb in sorted(objs,key=lambda t:t[2]): cv.paste(o,(int(cx-o.width/2),int(yb-o.height)),o)
    save_tile(cv,name)
def one(o,name,w=None,h=None):
    if h: o=toh(o,h)
    if w: o=tow(o,w)
    group([(o,0,0)],name)
def grid(ic,rows,px,py): return [(ic,i*px,r*py) for r,n in enumerate(rows) for i in range(n)]
C=[cell('g9con_gridC_nobg.png',i) for i in range(4)]
SCALE,QM=C[0],C[1]
def fixed_pair(prefix_a,prefix_b):
    """card + scale, one common size rule: larger side 880 px"""
    one(QM,prefix_b,h=880); 
    return
# ---------------- q243
TEAL=(30,170,190); ORG=(245,130,40)
def s243():
    cv=two('g9con_003bg.png',330)
    tw,td=106,112; t=15
    top=plane(rect(tw,td),TEAL,t=t+3); bot=plane(rect(tw,td),ORG,t=t+3,edge_dark=0.8)
    pitch=111; xs=rowx(15,pitch,cx=836)
    th=top.height
    # before panel
    yt,yo=198,350
    for x in xs: put(cv,top,x,yt)
    for x in xs: put(cv,bot,x,yo)
    # after panel
    yt2=148+OFF
    for x in xs: put(cv,top,x,yt2)
    px=836; yb=OFF+452; pit=15
    for i in range(15): put(cv,bot,px,yb-i*pit,sh=(i==0))
    d=ImageDraw.Draw(cv)
    for i in range(1,15):
        y=yb-i*pit-pit+1; d.line((px-tw/2+5,y,px+tw/2-5,y),fill=(255,205,150),width=2)
    arrow(cv,xs[0],yt-top.height+8,h=62)
    divider(cv); print('q243 tile',top.size,'pile h',14*pit+bot.height)
    return cv,top,bot
def a243(top,bot):
    # one common zoom Z for the code tiles (a, d); card/scale sized to the same ~900 box
    Z=2.0; tw,td,t=round(106*Z),round(112*Z),round(15*Z)
    tl=plane(rect(tw,td),TEAL,t=t+4); sl=plane(rect(tw,td),ORG,t=t+4,edge_dark=0.8)
    pit=t*2          # looser stack pitch so layers read clearly
    pit=round(15*Z)
    group([(tl,c*(tw+10),r*(tl.height+8)) for r in range(4) for c in range(4) if r*4+c<15],'q243-a')
    Hh=14*pit+sl.height; P=Image.new('RGBA',(sl.width,Hh),(0,0,0,0))
    for i in range(15): P.paste(sl,(0,Hh-sl.height-i*pit),sl)
    dd=ImageDraw.Draw(P)
    for i in range(1,15):
        y=Hh-i*pit-1; dd.line((8,y,sl.width-8,y),fill=(255,205,150,255),width=3)
    group([(P,0,0)],'q243-d',pile=True)
    one(QM,'q243-b',h=880); one(SCALE,'q243-c',w=900)
# ---------------- q248
def sp(h): return goldspoon(toh(cell('g9con_gridS_nobg.png',0),h))
def s248():
    cv=two('g9con_008bg.png',540)
    s=sp(172); x0=70; yt,yb=262,452
    for off,after in ((0,False),(OFF,True)):
        if not after:
            rowput(cv,s,18,x0,82,yt+off,sa=70); rowput(cv,s,18,x0,82,yb+off,sa=70)
        else:
            rowput(cv,s,19,x0,76,yt+off,sa=70); rowput(cv,s,17,x0,96,yb+off,sa=70)
    arrow(cv,x0+s.width/2,yt-s.height+8,h=60)
    divider(cv); print('q248 spoon',s.size); return cv
def a248():
    Z=1.33; s=sp(round(150*Z))
    group(grid(s,[5,5,5,4],round(80*Z),round(152*Z)),'q248-b',glow=True)
    group(grid(s,[5,5,5,2],round(150*Z),round(178*Z)),'q248-c')
    one(QM,'q248-a',h=880); one(SCALE,'q248-d',w=900)
# ---------------- q250
def pk(h): return toh(cell('g9con_gridS_nobg.png',2),h), toh(cell('g9con_gridS_nobg.png',3),h)
def s250():
    cv=two('g9con_app1bgc.png',440,patch=[(2280,960,280,200,-560),(100,1080,400,120,520)])
    g,b=pk(146); x0=14; yt,yb=250,452
    for off,after in ((0,False),(OFF,True)):
        rowput(cv,g,11,x0,(150 if after else 133),yt+off,sa=80)
        rowput(cv,b,11,x0,133,yb+off,sa=80)
    arrow(cv,x0+g.width/2,yt-g.height+8,h=60)
    divider(cv); print('q250 packet',g.size); return cv
def a250():
    g,b=pk(190)
    group(grid(g,[4,4,3],250,222),'q250-a')
    group(grid(b,[4,4,3],g.width+8,g.height+10),'q250-b')
    one(QM,'q250-c',h=880); one(SCALE,'q250-d',w=900)
if __name__=='__main__':
    which=sys.argv[1:] or ['243','248','250']
    if '243' in which:
        cv,top,bot=s243(); cv.save(OUT+'q243.webp','WEBP',quality=92); cv.save(SCR+'v243.png'); a243(top,bot)
    if '248' in which:
        cv=s248(); cv.save(OUT+'q248.webp','WEBP',quality=92); cv.save(SCR+'v248.png'); a248()
    if '250' in which:
        cv=s250(); cv.save(OUT+'q250.webp','WEBP',quality=92); cv.save(SCR+'v250.png'); a250()
    print(SIZES)
