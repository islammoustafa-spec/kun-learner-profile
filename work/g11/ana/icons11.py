from items10 import *
import math
from PIL import Image, ImageDraw
def comp(layers,N):
    out=Image.new('RGBA',(N,N),(0,0,0,0))
    for l in layers: out=Image.alpha_composite(out,l)
    return out
def lay(N,fn,bev=0.05):
    f=Flat(N); fn(f); return icon(f,bev)
def thick(f,pts,w,col):
    a=f.P(pts); f.d.line(a,fill=hexc(col)+(255,),width=int(w*SS),joint='curve')
    for x,y in (a[0],a[-1]): f.d.ellipse([x-w*SS/2,y-w*SS/2,x+w*SS/2,y+w*SS/2],fill=hexc(col)+(255,))
def pie(f,cx,cy,r,a0,a1,col):
    pts=[(cx,cy)]+[(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a))) for a in np.linspace(a0,a1,40)]
    f.poly(pts,col)
# ---- 001 icons
def anemometer(S=400):
    N=N_(S+40)
    base=lay(N,lambda f:(f.rrect(0,S*0.40,S*0.36,S*0.10,S*0.04,'#6F7C95'),f.rrect(0,S*0.05,S*0.07,S*0.8,S*0.03,'#9AA7BD')),0.06)
    def arms(f):
        thick(f,[(-S*0.40,-S*0.30),(0,-S*0.30)],S*0.045,'#C8D0DD'); thick(f,[(S*0.40,-S*0.30),(0,-S*0.30)],S*0.045,'#C8D0DD')
        f.ell(0,-S*0.30,S*0.07,S*0.07,'#E8ECF3')
    a=lay(N,arms,0.08)
    def cups(f):
        for x,fl in ((-S*0.40,-1),(S*0.40,1)):
            pie(f,x,-S*0.30,S*0.17,-90 if fl==1 else 90, 90 if fl==1 else 270,'#E2402B')
        f.ell(0,-S*0.30,S*0.115,S*0.115,'#E2402B')
    c=lay(N,cups,0.12)
    def cap(f): f.ell(0,-S*0.30,S*0.04,S*0.04,'#FFC21A')
    return comp([base,a,c,lay(N,cap,0.3)],N)
def barometer(S=400):
    N=N_(S+40)
    ring=lay(N,lambda f:f.ell(0,0,S/2,S/2,'#D9A21B'),0.09)
    face=lay(N,lambda f:f.ell(0,0,S*0.41,S*0.41,'#FFF4DA'),0.04)
    def marks(f):
        for k in range(11):
            a=math.radians(135+k*27); 
            r0=S*0.31; r1=S*0.37 if k%5==0 else S*0.34
            line(f,(r0*math.cos(a),r0*math.sin(a)),(r1*math.cos(a),r1*math.sin(a)),S*0.014,'#5A4A3A')
        # blue/green zone arc
        for k in range(0,40):
            a=math.radians(135+k*270/39); f.ell(S*0.25*math.cos(a),S*0.25*math.sin(a),S*0.012,S*0.012,'#3FA7E0')
    m=lay(N,marks,0.2)
    def need(f):
        a=math.radians(-60); line(f,(0,0),(S*0.30*math.cos(a),S*0.30*math.sin(a)),S*0.03,'#D6342B'); f.ell(0,0,S*0.05,S*0.05,'#3c326a')
    n=lay(N,need,0.1)
    return comp([ring,face,m,n],N)
def windspeed(S=400):
    N=N_(S+40)
    def w(f):
        col='#3FA7E0'
        def streak(y,x0,x1,curl):
            pts=[(x0+(x1-x0)*t/30,y+S*0.02*math.sin(t/30*6.0)) for t in range(31)]
            # curl at the end
            cx,cy=x1,y-curl
            for t in range(1,24):
                a=math.radians(90-t*14); pts.append((cx+curl*math.cos(a)*(1-t/40),cy+curl*math.sin(a)*(1-t/40)))
            thick(f,pts,S*0.07,col)
        streak(-S*0.22,-S*0.45,S*0.18,S*0.11); streak(S*0.02,-S*0.38,S*0.42,S*0.13); streak(S*0.26,-S*0.45,S*0.10,S*0.09)
    return lay(N,w,0.12)
def airpressure(S=400):
    N=N_(S+40)
    ball=lay(N,lambda f:f.ell(0,0,S*0.26,S*0.26,'#7CC8F2'),0.05)
    def arr(f):
        for ang in (0,90,180,270):
            a=math.radians(ang); ux,uy=math.cos(a),math.sin(a); px,py=-uy,ux
            tip=S*0.30; base=S*0.48; hw=S*0.07; sw=S*0.03
            hb=S*0.40
            pts=[(ux*tip,uy*tip),(ux*hb+px*hw,uy*hb+py*hw),(ux*hb+px*sw,uy*hb+py*sw),(ux*base+px*sw,uy*base+py*sw),(ux*base-px*sw,uy*base-py*sw),(ux*hb-px*sw,uy*hb-py*sw),(ux*hb-px*hw,uy*hb-py*hw)]
            f.poly(pts,'#E8602A')
    ar=lay(N,arr,0.07)
    def hl(f): f.ell(-S*0.07,-S*0.08,S*0.07,S*0.045,'#FFFFFF')
    return comp([ball,ar,lay(N,hl,0.4)],N)
def cloud(f,col,S):
    for x,y,r in ((-0.22,0.0,0.2),(0.0,-0.1,0.27),(0.25,0.0,0.2)): f.ell(S*x,S*y,S*r,S*r,col)
    f.rrect(0,S*0.06,S*0.68,S*0.2,S*0.1,col)
def rain(S=400):
    N=N_(S+40)
    c=lay(N,lambda f:cloud(f,'#A9BAD3',S*0.9),0.05)
    def drops(f):
        for x,y in ((-0.2,0.28),(0.0,0.38),(0.2,0.28)):
            cx,cy=S*x,S*y; r=S*0.06
            f.poly([(cx,cy-r*2.2),(cx+r*0.95,cy-r*0.4),(cx-r*0.95,cy-r*0.4)],'#2F8FE0'); f.ell(cx,cy,r,r,'#2F8FE0')
    return comp([c,lay(N,drops,0.3)],N)
if __name__=='__main__':
    ics=[anemometer(),barometer(),windspeed(),airpressure(),rain()]
    W=Image.new('RGB',(5*420,420),(242,242,242))
    for i,ic in enumerate(ics):
        ic=bbox_crop(ic); ic.thumbnail((400,400)); W.paste(ic,(i*420+10,10),ic)
    W.save('/tmp/claude-0/s/365946204365/scratchpad/ana11/i1.png')

# ================= 003 cubes
TEAL='#18A999'
def box_layer(N,x,y,w,h,dx,dy,col=TEAL):
    fr=hexc(col); top=tuple(min(255,int(c*1.22+22)) for c in fr); rt=tuple(int(c*0.68) for c in fr)
    def hx(t): return '#%02x%02x%02x'%t
    def fn(f):
        f.poly([(x+w,y),(x+w+dx,y-dy),(x+w+dx,y+h-dy),(x+w,y+h)],hx(rt))
        f.poly([(x,y),(x+dx,y-dy),(x+w+dx,y-dy),(x+w,y)],hx(top))
        f.poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],col)
    return lay(N,fn,0.025)
def cube1(S=300,dep=0.22):
    d=S*dep; N=N_(S+d+60); return comp([box_layer(N,-S/2-d/2,-S/2+d/2,S,S,d,d)],N)
def cube_slices(S=300,n=4,dep=0.22,gap=22):
    d=S*dep; w=S/n; N=N_(S+d+gap*n+60); L=[]
    tot=S+gap*(n-1)
    for i in range(n):
        x=-tot/2-d/2+i*(w+gap); L.append(box_layer(N,x,-S/2+d/2,w,S,d,d))
    return comp(L,N)
def cube8(s=150,dep=0.22,g=40,kx=0.85):
    d=s*dep; step=s+g; N=N_(2*step+d+step*kx+80); L=[]
    ox=-(step+s+step*kx+d)/2; oy=(step+s+step*kx*0.9)/2-s-d*0
    for k in (1,0):
        for j in (0,1):
            for i in (0,1):
                x=ox+i*step+k*step*kx; y=-(step+s)/2+j*step-k*step*kx*0.8+ (step*kx*0.8)/2
                L.append(box_layer(N,x,y,s,s,d,d))
    return comp(L,N)
# ================= 004 flag/key (items.py)
def flag(S=400,rot=0): return f_flag(N_(int(S*1.6)),rot) if False else f_flag(S,rot)
# ================= 006 shapes
CC=dict(sq='#2F6FD6',tri='#E0702A',ci='#1FA67A',star='#FFC21A',hex='#8A4FD6',heart='#E0456B')
def heart_pts(S):
    pts=[]
    for i in range(80):
        t=2*math.pi*i/80; x=16*math.sin(t)**3; y=-(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))
        pts.append((x/34*S,(y+1.5)/34*S))
    return pts
def kp(kind,S):
    return heart_pts(S) if kind=='heart' else kpts(kind,S)
def dark(col,k=0.62): 
    c=hexc(col); return '#%02x%02x%02x'%tuple(int(v*k) for v in c)
def shape6(kind,S,mode):
    f=Flat(N_(S+30)); pts=kp(kind,S); col=CC[kind]; f.poly(pts,col)
    if mode=='hollow':
        # subtract inner copy about centroid
        cx=sum(p[0] for p in pts)/len(pts); cy=sum(p[1] for p in pts)/len(pts)
        clearpoly(f,[(cx+(x-cx)*0.58,cy+(y-cy)*0.58) for x,y in pts])
    if mode=='stripe':
        ys=[p[1] for p in pts]; L=max(ys)-min(ys); cyy=(max(ys)+min(ys))/2
        m=Image.new('L',f.im.size,0); md=ImageDraw.Draw(m)
        for k in range(4):
            y0=cyy-L/2+L*(0.14+k*0.24)
            md.rectangle([0,f.c+y0*SS,f.im.size[0],f.c+(y0+L*0.11)*SS],fill=255)
        al=f.im.getchannel('A'); mm=Image.fromarray((np.asarray(m)&np.asarray(al)).astype('uint8'))
        f.im.paste(Image.new('RGBA',f.im.size,hexc(dark(col))+(255,)),(0,0),mm)
    return icon(f,0.06)
def row3(spec,S=220,gap=34):
    its=[]
    for i,(k,m) in enumerate(spec):
        its.append((shape6(k,S,m),(i-1)*(S+gap),0,S))
    return grp(its)
# ================= 008
O8='#E0702A'
def shape8(kind,S,striped=False,hollow=False,rot=0):
    f=Flat(int(S*1.4+40))
    if kind=='pen': pts=kpts('pen',S); L=S*0.95
    else: pts=arrow_pts(S*1.1,S*0.78); L=S*1.1
    f.poly(pts,O8)
    if striped: stripe(f,L,'#8E3E0C',nb=4)
    if hollow: hollowize(f,S*0.085)
    if rot: f.rot(rot)
    return icon(f,0.06)
def dots8(shape,rows,dd=50,gap=12,sgap=34):
    return with_dots(shape,rows,dd=dd,gap=gap,sgap=sgap)
# ================= APP1 solar cells
SILV='#CBD3E0'; BLUE='#2B4FA8'
def cell(polys,gap,S):
    N=N_(S+gap*3+80)
    f=Flat(N)
    for p in polys:
        cx=sum(x for x,y in p)/len(p); cy=sum(y for x,y in p)/len(p); d=math.hypot(cx,cy) or 1
        sx,sy=(cx/d*gap,cy/d*gap) if d>1e-6 else (0,0)
        f.poly([(x+sx,y+sy) for x,y in p],SILV)
    base=icon(f,0.04)
    a=np.asarray(f.im).copy(); m=a[...,3]>127
    e=ndi.distance_transform_edt(m)>S*0.045*SS
    inner=np.zeros_like(a); inner[...,0]=43;inner[...,1]=79;inner[...,2]=168;inner[...,3]=np.where(e,255,0)
    g=Flat(N); g.im=Image.fromarray(inner,'RGBA'); g.d=ImageDraw.Draw(g.im)
    return comp([base,icon(g,0.05)],N)
def cell_sq(S,n):
    h=S/2
    if n==1: P=[[(-h,-h),(h,-h),(h,h),(-h,h)]]
    if n==2: P=[[(-h,-h),(0,-h),(0,h),(-h,h)],[(0,-h),(h,-h),(h,h),(0,h)]]
    if n==4: P=[[(-h,-h),(0,-h),(0,0),(-h,0)],[(0,-h),(h,-h),(h,0),(0,0)],[(-h,0),(0,0),(0,h),(-h,h)],[(0,0),(h,0),(h,h),(0,h)]]
    return cell(P,0 if n==1 else 14,S)
def cell_ci(S,n):
    R=S/2
    if n==1: return cell([regpoly(96,R)],0,S)
    return cell([[(0,0)]+arcpts(R,a,a+90) for a in (0,90,180,270)],14,S)
# ================= 009 patterns
def clip_icon(ic,fn):
    a=np.asarray(ic).copy(); H,W=a.shape[:2]; yy,xx=np.mgrid[0:H,0:W]
    m=fn(xx-W/2,yy-H/2); a[...,3]=np.where(m,a[...,3],0); return Image.fromarray(a,'RGBA')
def snow_layers(R,N):
    col='#2F8FE0'; w=R*0.075
    def arms(f):
        for k in range(6):
            a=math.radians(-90+60*k); ux,uy=math.cos(a),math.sin(a); px,py=-uy,ux
            line(f,(0,0),(ux*R,uy*R),w,col)
            for t,bl in ((0.42,0.30),(0.70,0.22)):
                bx,by=ux*R*t,uy*R*t
                for s in (1,-1):
                    dx=ux*0.5+px*0.866*s; dy=uy*0.5+py*0.866*s
                    line(f,(bx,by),(bx+dx*R*bl,by+dy*R*bl),w*0.85,col)
    def core(f): f.poly(regpoly(6,R*0.17,0),'#BFE8FA')
    return [lay(N,arms,0.045),lay(N,core,0.15)]
def window_layers(R,N):
    def ring(f):
        f.ell(0,0,R,R,'#8A5A2B'); f.d.ellipse([f.c-R*0.9*SS,f.c-R*0.9*SS,f.c+R*0.9*SS,f.c+R*0.9*SS],fill=(0,0,0,0))
    def back(f): f.ell(0,0,R*0.92,R*0.92,'#FFF1D0')
    def petals(f):
        for k in range(6):
            a=-90+60*k; ca,sa=math.cos(math.radians(a)),math.sin(math.radians(a))
            L=[];Rr=[]
            for i in range(21):
                t=0.14+0.66*i/20; wd=R*0.17*math.sin(math.pi*i/20)
                L.append((ca*R*t-sa*wd,sa*R*t+ca*wd)); Rr.append((ca*R*t+sa*wd,sa*R*t-ca*wd))
            f.poly(L+Rr[::-1],'#3FA7E0')
    def inner(f):
        for k in range(6):
            a=-90+60*k; ca,sa=math.cos(math.radians(a)),math.sin(math.radians(a))
            L=[];Rr=[]
            for i in range(21):
                t=0.26+0.42*i/20; wd=R*0.075*math.sin(math.pi*i/20)
                L.append((ca*R*t-sa*wd,sa*R*t+ca*wd)); Rr.append((ca*R*t+sa*wd,sa*R*t-ca*wd))
            f.poly(L+Rr[::-1],'#D7F0FC')
    def gems(f):
        for k in range(6):
            a=math.radians(-60+60*k); f.ell(R*0.66*math.cos(a),R*0.66*math.sin(a),R*0.07,R*0.07,'#E8602A')
    def hub(f): f.ell(0,0,R*0.13,R*0.13,'#FFC21A')
    return [lay(N,back,0.04),lay(N,ring,0.04),lay(N,petals,0.07),lay(N,inner,0.12),lay(N,gems,0.3),lay(N,hub,0.25)]
def pattern6(kind,part,R):
    N=N_(2*R+60)
    L=snow_layers(R,N) if kind=='snow' else window_layers(R,N)
    ic=comp(L,N); c=N/2
    if part=='wedge':
        ic=clip_icon(ic,lambda x,y:(y<0)&(np.abs(x)<=-y*math.tan(math.radians(30))+0.5))
        im=ic.copy(); d=ImageDraw.Draw(im); col=(60,50,106,255); w=max(5,int(R*0.04))
        for s in (-1,1):
            p=(c,c); q=(c+s*R*0.5*1.0,c-R*0.866*1.0)
            Ln=math.hypot(q[0]-p[0],q[1]-p[1]); n=int(Ln/(R*0.12))
            for i in range(0,n,2):
                a=i/n;b=min(1,(i+1)/n)
                d.line([(p[0]+(q[0]-p[0])*a,p[1]+(q[1]-p[1])*a),(p[0]+(q[0]-p[0])*b,p[1]+(q[1]-p[1])*b)],fill=col,width=w)
        ic=im
    elif part=='half':
        ic=clip_icon(ic,lambda x,y:y<=0)
    return ic
# ================= WE maps
def map_flat(shape,W,H):
    f=Flat(N_(max(W,H)+80))
    if shape=='rect': base=[(-W/2,-H/2),(W/2,-H/2),(W/2,H/2),(-W/2,H/2)]
    else: base=regpoly(96,W/2)
    size=f.N*SS
    f.poly(base,'#F2DDA3')
    bm_=Image.new('L',(size,size),0); ImageDraw.Draw(bm_).polygon(f.P(base),fill=255)
    lay_=Image.new('RGBA',(size,size),(0,0,0,0)); fl=Flat(f.N); fl.im=lay_; fl.d=ImageDraw.Draw(lay_)
    sc=W/400
    # green land blobs, river, hills
    for cx,cy,r in ((-110,-60,70),(-70,-90,50),(120,70,60),(90,40,45)): fl.ell(cx*sc,cy*sc,r*sc,r*sc*0.8,'#7CC66B')
    thick(fl,[(-200*sc+i*20*sc,(-20+45*math.sin(i*0.55))*sc) for i in range(21)],26*sc,'#4DB0E0')
    for cx,cy in ((20,-90),(50,-70),(-30,80),(0,95)):
        fl.poly([(cx*sc-24*sc,cy*sc+18*sc),(cx*sc,cy*sc-26*sc),(cx*sc+24*sc,cy*sc+18*sc)],'#A9744A')
    for i in range(0,14,2): fl.ell((-150+i*22)*sc,(100-i*3)*sc,6*sc,6*sc,'#D6452B')
    a=np.asarray(lay_).copy(); a[...,3]=(a[...,3].astype(int)*np.asarray(bm_)//255).astype('uint8')
    f.im=Image.alpha_composite(f.im,Image.fromarray(a,'RGBA')); f.d=ImageDraw.Draw(f.im)
    return f
def map_icon(shape,W,H,cut=False,gap=16):
    f=map_flat(shape,W,H)
    if not cut: return icon(f,0.04)
    size=f.N*SS; arr=np.asarray(f.im); out=np.zeros_like(arr); c=size/2
    yy,xx=np.mgrid[0:size,0:size]
    for sx in (-1,1):
        for sy in (-1,1):
            m=((xx<c)==(sx<0))&((yy<c)==(sy<0))
            piece=np.where(m[...,None],arr,0).astype('uint8')
            dx=int(sx*gap*SS/2); dy=int(sy*gap*SS/2)
            sh=np.roll(np.roll(piece,dy,0),dx,1); out=np.where(sh[...,3:4]>0,sh,out)
    g=Flat(f.N); g.im=Image.fromarray(out,'RGBA'); g.d=ImageDraw.Draw(g.im)
    return icon(g,0.04)
