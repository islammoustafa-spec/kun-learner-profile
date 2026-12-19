import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g11/con_')
from beaker import *
def sv(cv,name): cv.save(SCR+name+'.png'); cv.save(OUT+name+'.webp','WEBP',quality=92)
def two(bg,y0,patch=None):
    cv=Image.new('RGB',(W,H),(60,50,106)); b=band2(bg,y0,patch=patch); cv.paste(b,(0,0)); cv.paste(b,(0,H-PH)); return cv
def dvd(cv): divider(cv)
A=lambda i: gcell('g9con_gridA_nobg.png',i)
CUP=None; JUG=toh(A(3),300)
# 241 wind farm
def s241():
    cv=two('g9con_004bg.png',150)
    yb=425; jug=toh(A(3),300); cup=toh(tint(swap_rb(A(1)),1.6,1.25,1.0),112)
    for off,after in ((0,False),(OFF,True)):
        put(cv,jug,430,yb+off)
        if not after: put(cv,jug,1240,yb+off)
        else:
            for i in range(8):
                put(cv,cup,740+i*117,yb+off)
    arrow(cv,430,yb-jug.height+6,h=62); dvd(cv); sv(cv,'q241'); return jug,cup
# wax
WAXC=(170,120,225)
def wax_pair():
    blk=wax_block(120,110,62,WAXC)
    pud=plane(blob_poly(118,100),WAXC,k=0.42,t=6,rnd=2.5,gloss=0.3)
    return blk,pud
def s242():
    cv=two('g11con_ruins.png',520)
    blk,pud=wax_pair()
    for off,after in ((0,False),(OFF,True)):
        sc=scale_rig(0,left=(blk,0,6),right=(blk if not after else pud,0,6)); sc=toh(sc,410)
        put(cv,sc,836,430+off,sh=False); ell(cv,Image.new('RGBA',(520,20)),836,430+off-4,sa=90)
    # arrow above left block
    scl=toh(scale_rig(0,left=(blk,0,6),right=(blk,0,6)),410)
    arrow(cv,836-scl.width*0.327,430-scl.height*0.55,h=60)
    dvd(cv); sv(cv,'q242'); return blk,pud
CB=(70,150,230); CY=(255,222,100)
def s243():
    cv=two('g10con_006bg.png',440)
    d=58; ca=counter(d,CB); cb=counter(d,CY)
    n=16; pitch=96; xs=rowx(n,pitch,836)
    ty,by=252,352
    for off,after in ((0,False),(OFF,True)):
        for x in xs: put(cv,ca,x,ty+off-(120 if after else 0),sa=100) if False else put(cv,ca,x,ty+off,sa=100)
        if not after:
            for x in xs: put(cv,cb,x,by+off,sa=100)
        else:
            cx,cy,rx,ry=836,362,215,70
            pts=[(cx+rx*math.cos(2*math.pi*i/n+math.pi/2),cy+ry*math.sin(2*math.pi*i/n+math.pi/2)) for i in range(n)]
            for (x,y) in sorted(pts,key=lambda p:p[1]): put(cv,cb,x,y+off,sa=100)
    arrow(cv,xs[0],ty-ca.height+4,h=58); dvd(cv); sv(cv,'q243'); return ca,cb
def s244():
    cv=two('g9con_007bg.png',330)
    N=28; pitch=49; lw,lh,th=68,42,9
    ch=straight_chain(N,pitch,lw,lh,th); wc,ext=wavy_chain(N,pitch,lw,lh,th,amp=52,wl=300)
    xL=(W-ch.width)//2; print(ch.size,wc.size)
    yt,yb=225,390
    for off,after in ((0,False),(OFF,True)):
        put(cv,ch,xL+ch.width/2,yt+off+ch.height//2,sa=90)
        if not after: put(cv,ch,xL+ch.width/2,yb+off+ch.height//2,sa=90)
        else: put(cv,wc,xL+wc.width/2,yb+off+wc.height//2+6,sa=90)
    arrow(cv,xL+lw/2,yt+8,h=60); dvd(cv); sv(cv,'q244'); return ch,wc
def s245():
    cv=two('g9con_008bg.png',250)
    L=toh(tint_water(lump()),340); P=toh(tint_water(pieces()),340)
    yb=440
    for off,after in ((0,False),(OFF,True)):
        put(cv,L,430,yb+off,sa=90); put(cv,L if not after else P,1240,yb+off,sa=90)
    arrow(cv,430,yb-L.height+4,h=62); dvd(cv); sv(cv,'q245'); return L,P
def juice(o):  # amber->orange
    return tint(o,1.0,1.22,0.9)
def s246():
    cv=two('g11con_delta.png',400)
    bt=bottle(290); bw=bowl(430); cup=toh(tint(A(1),1.3,1.55,0.8),125)
    yb=430
    for off,after in ((0,False),(OFF,True)):
        put(cv,bt,430,yb+off)
        if not after: put(cv,bt,1240,yb+off)
        else:
            put(cv,bw,1050,yb+off); put(cv,cup,1370,yb+off+6)
    arrow(cv,430,yb-bt.height+6,h=62); dvd(cv); sv(cv,'q246'); return bt,bw
TEAL=(60,160,160)
def tri_pieces(s,col1=TEAL,col2=(95,195,185),k=0.7,t=10):
    pa=plane([(0,s),(s,0),(s,s)],col1,k=k,t=t,rnd=2,gloss=0.3)
    pb=plane([(0,0),(s,s),(0,s)],col2,k=k,t=t,rnd=2,gloss=0.3)  # right piece: apex (0,0)... mirrored
    return pa,pb
def tri_big(s,k=0.7,t=10):
    """big triangle apex up, base 2s: two plane pieces on a transparent canvas"""
    wcv=int(2*s)+30; hcv=int(s*k)+t+20
    cv=Image.new('RGBA',(wcv,hcv),(0,0,0,0))
    l=plane([(0,s),(s,0),(s,s)],TEAL,k=k,t=t,rnd=2,gloss=0.3)
    r=plane([(s,0),(2*s,s),(s,s)],(95,195,185),k=k,t=t,rnd=2,gloss=0.3)
    cv.alpha_composite(l,(10,10)); cv.alpha_composite(r,(10+l.width-2,10))
    return cv.crop(cv.getchannel('A').getbbox())
def s247():
    cv=two('g9con_app1bgc.png',250,patch=[(2280,960,280,200,-560),(100,1080,400,120,520)])
    s=250; sq=plane(rect(s,s),TEAL,k=0.7,t=10,rnd=3,gloss=0.3); bt=tri_big(s)
    yb=420
    for off,after in ((0,False),(OFF,True)):
        put(cv,sq,330,yb+off,sa=100)
        if not after: put(cv,sq,1130,yb+off,sa=100)
        else: put(cv,bt,1130,yb+off,sa=100)
    arrow(cv,330,yb-sq.height+6,h=62); dvd(cv); sv(cv,'q247'); return sq,bt
def s248():
    cv=two('g11con_coral2.png',640)
    cw,cd=66,80; g=card(cw,cd,(30,150,160),k=0.7,t=10); b=card(cw,cd,(140,90,205),k=0.7,t=10)
    yt,yb=255,395
    for off,after in ((0,False),(OFF,True)):
        pit=87; xs=rowx(18,pit,836)
        for x in xs: put(cv,g,x,yt+off,sa=100)
        if not after:
            for x in xs: put(cv,b,x,yb+off,sa=100)
        else:
            for x in rowx(15,105,836): put(cv,b,x,yb+off,sa=100)
    arrow(cv,rowx(18,87,836)[0],yt-g.height+4,h=54); dvd(cv); sv(cv,'q248'); return g,b
def s249():
    cv=two('g9con_WEbg.png',250)
    jg=jar(210,False,seed=3); jr=jar(170,True,seed=5)
    big_g=jar(300,False,seed=3); big_r=jar(300,True,seed=5)
    for off,after in ((0,False),(OFF,True)):
        if not after:
            sc=toh(scale_rig(0,left=(jg,0,4),right=(jg,0,4)),420); put(cv,sc,836,440,sh=False); ell(cv,Image.new('RGBA',(520,20)),836,440-4,sa=90)
        else:
            put(cv,big_g,560,430+off); put(cv,big_r,1110,430+off)
    arrow(cv,836-420*0.327*791/649*0.62,440-420*0.52,h=58) if False else None
    sc0=toh(scale_rig(0,left=(jg,0,4),right=(jg,0,4)),420); arrow(cv,836-sc0.width*0.327,440-sc0.height*0.48,h=56)
    dvd(cv); sv(cv,'q249'); return jg,jr
SOL1=(25,65,160); SOL2=(20,135,120)
def s250():
    cv=two('g11con_canyon.png',480)
    cw,cd=84,104
    g=solar(cw,cd,SOL1,k=0.7,t=10); b=solar(cw,cd,SOL2,k=0.7,t=10)
    yt,yb=265,425
    for off,after in ((0,False),(OFF,True)):
        pt=(132 if after else 108)
        for x in rowx(11,pt,836): put(cv,g,x,yt+off,sa=100)
        for x in rowx(11,108,836): put(cv,b,x,yb+off,sa=100)
    arrow(cv,rowx(11,108,836)[0],yt-g.height+4,h=56); dvd(cv); sv(cv,'q250'); return g,b
if __name__=='__main__':
    for w in sys.argv[1:]: print(w,globals()['s'+w]())
