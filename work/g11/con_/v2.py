import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g11/con_')
from kit import *
def sv(cv,name): cv.save(SCR+name+'.png'); cv.save(OUT+name+'.webp','WEBP',quality=92)
K=1672/2560
_TEX=None
def table_tex(hh):
    global _TEX
    im=Image.open(RAW+'g11con_delta.png').convert('RGB').crop((0,740,2560,1440))
    return im.resize((W,int(700*K)),Image.LANCZOS).crop((0,0,W,hh))
def synth_panel(bg,y_end,strip_rows,flip=False):
    im=Image.open(RAW+bg).convert('RGB')
    sc=im.crop((0,y_end-strip_rows,2560,y_end)).resize((W,round(strip_rows*K)),Image.LANCZOS)
    sh=sc.height; p=Image.new('RGB',(W,PH)); p.paste(sc,(0,0)); p.paste(table_tex(PH-sh),(0,sh))
    d=ImageDraw.Draw(p)
    # soft seam: blend a few rows
    seam=Image.new('L',(W,24),0)
    for i in range(24): ImageDraw.Draw(seam).line((0,i,W,i),fill=int(150*(1-i/24)))
    p.paste((255,236,200),(0,sh),seam)
    d.line((0,sh,W,sh),fill=(255,246,226),width=2)
    return p,sh
def native_panel(bg,y0):
    im=Image.open(RAW+bg).convert('RGB').crop((0,y0,2560,y0+720)).resize((W,PH),Image.LANCZOS); return im
SPEC={ # name:(kind,bg,y_end/y0,strip)
 'wind':('s','g9con_004bg.png',470,300),'ruins':('n','g11con_ruins.png',520,0),'tele':('s','g10con_006bg.png',790,215),
 'cave':('s','g9con_007bg.png',515,300),'tea':('s','g9con_008bg.png',385,260),'delta':('n','g11con_delta.png',400,0),
 'pass':('s','g9con_app1bgc.png',395,280),'coral':('n','g11con_coral2.png',640,0),'polar':('s','g9con_WEbg.png',505,330),'canyon':('n','g11con_canyon.png',480,0)}
def two(name):
    k,bg,a,b=SPEC[name]
    p=native_panel(bg,a) if k=='n' else synth_panel(bg,a,b)[0]
    cv=Image.new('RGB',(W,H),(60,50,106)); cv.paste(p,(0,0)); cv.paste(p,(0,H-PH)); return cv
# ---- cells
def C(g,i,thr=40): return gcell('g11con_grid%s_nobg.png'%g,i,thr=thr)
JUG,CUPW,BOT,BOWL=[C('P',i) for i in range(4)]
JARS,JARR,WAXB,WAXP=[C('Q',i) for i in range(4)]
BLO_L,BLO_P,BHI_L,BHI_P=[C('R',i,25) for i in range(4)]
def orange(o):
    a=np.asarray(o).astype(float); r,g,b=a[...,0].copy(),a[...,1].copy(),a[...,2].copy()
    a[...,0]=np.clip(b*1.05+10,0,255); a[...,1]=np.clip(g*0.82,0,255); a[...,2]=np.clip(r*0.55,0,255)
    return Image.fromarray(a.astype('uint8'),'RGBA')
CUPJ=orange(CUPW)
def hl(o): return o
def ytop(o,yb): return yb-o.height
def groundshadow(cv,x,y,w,sa=95):
    m=Image.new('L',cv.size,0); ImageDraw.Draw(m).ellipse((x-w/2,y-9,x+w/2,y+11),fill=sa); m=m.filter(ImageFilter.GaussianBlur(9)); cv.paste((70,50,30),(0,0),m)
def finish(cv,name): divider(cv); sv(cv,name)
# ================= scenes
def s241():
    cv=two('wind'); jug=toh(JUG,300); cup=toh(CUPW,135)
    yb=430
    for off,after in ((0,False),(OFF,True)):
        put(cv,jug,430,yb+off,sa=70)
        if not after: put(cv,jug,1240,yb+off,sa=70)
        else:
            for i in range(5): put(cv,cup,730+i*160,yb+off-112,sa=70)
            for i in range(3): put(cv,cup,810+i*160,yb+off+4,sa=70)
    arrow(cv,430,yb-jug.height+8,h=62); finish(cv,'q241')
def scale_pan(name,bgn,theta_l,theta_r,L,R,h=440,yb=450,arrow_on=True,off_l=0):
    pass
def mkscale(left,right,theta=0,h=440):
    sc=scale_rig(theta,left=left,right=right); return toh(sc,h)
def s242():
    cv=two('ruins'); wb=toh(WAXB,70); wp=toh(WAXP,70)  # sized below
    wb=tow(WAXB,150); wp=tow(WAXP,150)
    for off,after in ((0,False),(OFF,True)):
        sc=mkscale((wb,0,4),(wb if not after else wp,0,4),h=458); put(cv,sc,836,462+off,sh=False); groundshadow(cv,836,458+off,sc.width*0.72)
    sc0=mkscale((wb,0,4),(wb,0,4),h=458)
    arrow(cv,836-sc0.width*0.327,236,h=58); finish(cv,'q242')
    return sc0.size
def row_discs(cv,col,x0,pitch,n,y,d,off=0):
    for i in range(n): put(cv,disc(d,col),x0+i*pitch,y+off,sa=100)
CB=(70,150,235); CY=(250,200,60)
def s243():
    cv=two('tele'); d=84; ca=disc(d,CB,k=0.6,t=11); cb=disc(d,CY,k=0.6,t=11)
    n=16; pitch=98; xs=rowx(n,pitch,836); ty,by=232,350
    for off,after in ((0,False),(OFF,True)):
        for x in xs: put(cv,ca,x,ty+off,sa=100)
        if not after:
            for x in xs: put(cv,cb,x,by+off,sa=100)
        else:
            cx,cy,rx,ry=836,375,290,82
            pts=[(cx+rx*math.cos(2*math.pi*i/n+math.pi/2),cy+ry*math.sin(2*math.pi*i/n+math.pi/2)) for i in range(n)]
            for (x,y) in sorted(pts,key=lambda p:p[1]): put(cv,cb,x,y+off,sa=100)
    arrow(cv,xs[0],ty-ca.height+4,h=58); finish(cv,'q243')
def chains(n=19,pitch=72,k=0.8):
    ch=chain(straight_pts(n,pitch),k=k); wc=chain(wavy_pts(n,pitch,48,300),k=k); return ch,wc
def s244():
    cv=two('cave'); ch,wc=chains()
    xL=(W-ch.width)//2; yt,yb=262,405
    for off,after in ((0,False),(OFF,True)):
        put(cv,ch,xL+ch.width/2,yt+off+ch.height/2,sa=100)
        if not after: put(cv,ch,xL+ch.width/2,yb+off+ch.height/2,sa=100)
        else: put(cv,wc,xL+wc.width/2,yb+off+wc.height/2-10,sa=100)
    arrow(cv,xL+40,yt-4,h=58); finish(cv,'q244'); return ch.size,wc.size
def s245():
    cv=two('tea'); L=toh(BLO_L,330); P=toh(BLO_P,330); yb=440
    for off,after in ((0,False),(OFF,True)):
        put(cv,L,430,yb+off); put(cv,L if not after else P,1240,yb+off)
    arrow(cv,430,yb-L.height+8,h=62); finish(cv,'q245')
def s246():
    cv=two('delta'); bt=toh(BOT,300); bw=tow(BOWL,420); cup=toh(CUPJ,125); yb=440
    for off,after in ((0,False),(OFF,True)):
        put(cv,bt,430,yb+off)
        if not after: put(cv,bt,1240,yb+off)
        else: put(cv,bw,1090,yb+off-4); put(cv,cup,1430,yb+off+6)
    arrow(cv,430,yb-bt.height+8,h=62); finish(cv,'q246')
FAB=(95,155,235); FAB2=(95,155,235)
def big_tri(s,k=0.74):
    l=cloth([(0,s),(s,0),(s,s)],FAB,k=k,seed=1,gingham=34); r=cloth([(s,0),(2*s,s),(s,s)],FAB2,k=k,seed=2,gingham=34)
    cv=Image.new('RGBA',(2*s+8,max(l.height,r.height)),(0,0,0,0)); cv.alpha_composite(l,(0,0)); cv.alpha_composite(r,(s,0)); return cv.crop(cv.getchannel('A').getbbox())
def s247():
    cv=two('pass'); s=300; sq=cloth(rect(s,s),FAB,seed=1,gingham=34); bt=big_tri(s); yb=440
    for off,after in ((0,False),(OFF,True)):
        put(cv,sq,400,yb+off)
        if not after: put(cv,sq,1250,yb+off)
        else: put(cv,bt,1250,yb+off)
    arrow(cv,400,yb-sq.height+8,h=62); finish(cv,'q247'); return sq.size,bt.size
TG=(35,170,165); TC=(240,125,105)
def s248():
    cv=two('coral'); tw=72; g=tile3d(tw,TG,t=10); b=tile3d(tw,TC,t=10); yt,yb=262,398
    xs=rowx(18,90,836)
    for off,after in ((0,False),(OFF,True)):
        for x in xs: put(cv,g,x,yt+off,sa=100)
        if not after:
            for x in xs: put(cv,b,x,yb+off,sa=100)
        else:
            for x in rowx(15,108,836): put(cv,b,x,yb+off,sa=100)
    arrow(cv,xs[0],yt-g.height+4,h=54); finish(cv,'q248')
def s249():
    cv=two('polar'); jg=tow(JARS,150); jr=tow(JARR,150)
    big_g=toh(JARS,330); big_r=toh(JARR,330); yb=440
    for off,after in ((0,False),(OFF,True)):
        if not after:
            sc=mkscale((jg,0,4),(jg,0,4)); put(cv,sc,836,yb,sh=False); groundshadow(cv,836,yb-4,sc.width*0.72)
        else: put(cv,big_g,560,yb+off); put(cv,big_r,1110,yb+off)
    sc0=mkscale((jg,0,4),(jg,0,4)); arrow(cv,836-sc0.width*0.327,yb-sc0.height*0.70,h=58); finish(cv,'q249')
SB=(70,140,225); SG=(40,165,125)
def s250():
    cv=two('canyon'); cw=88; g=solar2(cw,SB,t=10); b=solar2(cw,SG,t=10); yt,yb=268,420
    for off,after in ((0,False),(OFF,True)):
        for x in rowx(11,(135 if after else 104),836): put(cv,g,x,yt+off,sa=100)
        for x in rowx(11,104,836): put(cv,b,x,yb+off,sa=100)
    arrow(cv,rowx(11,104,836)[0],yt-g.height+4,h=54); finish(cv,'q250')
if __name__=='__main__':
    for w in sys.argv[1:]: print(w,globals()['s'+w]())
