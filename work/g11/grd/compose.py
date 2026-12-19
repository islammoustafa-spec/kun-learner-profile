import sys,os,math
sys.path.insert(0,'work/g11/grd')
from items import *
from PIL import Image, ImageDraw, ImageFilter, ImageChops
W,H=1672,941
_tc={}
def tile_img(spec,t):
    key=(spec,t)
    if key not in _tc:
        _tc[key]=tile(T(spec)).resize((t,t),Image.LANCZOS)
    return _tc[key]
def shadow(canvas,alpha_img,pos,off=(6,10),blur=10,op=90):
    a=alpha_img.getchannel('A').filter(ImageFilter.GaussianBlur(blur)).point(lambda v:int(v*op/255))
    sh=Image.new('RGBA',alpha_img.size,(30,25,50,255)); sh.putalpha(a)
    big=Image.new('RGBA',canvas.size,(0,0,0,0)); big.alpha_composite(sh,(pos[0]+off[0],pos[1]+off[1])); canvas.alpha_composite(big)
def dashed_rr(d,box,r,dash=26,gap=16,w=7,col=(255,255,255,255)):
    x0,y0,x1,y1=box; pts=[]
    # sample perimeter
    def arc(cx,cy,a0):
        return [(cx+r*math.cos(math.radians(a0+i*3)),cy+r*math.sin(math.radians(a0+i*3))) for i in range(31)]
    pts+=[(x0+r,y0),(x1-r,y0)]+arc(x1-r,y0+r,-90)+[(x1,y0+r),(x1,y1-r)]+arc(x1-r,y1-r,0)+[(x1-r,y1),(x0+r,y1)]+arc(x0+r,y1-r,90)+[(x0,y1-r),(x0,y0+r)]+arc(x0+r,y0+r,180)
    # resample by arclength
    seg=[];L=0
    for a,b in zip(pts[:-1],pts[1:]):
        l=math.dist(a,b); seg.append((a,b,L,l)); L+=l
    def at(s):
        for a,b,s0,l in seg:
            if s<=s0+l: t=(s-s0)/max(l,1e-6); return (a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t)
        return pts[-1]
    s=0
    while s<L-1:
        e=min(s+dash,L); p=[at(x) for x in np.linspace(s,e,max(2,int((e-s)/3)))]
        d.line(p,fill=col,width=w,joint='curve')
        for q in (p[0],p[-1]): d.ellipse((q[0]-w/2,q[1]-w/2,q[0]+w/2,q[1]+w/2),fill=col)
        s+=dash+gap
def panel_img(n,rows,t,fill_slot=None,glow=False):
    gap=int(t*.06); pad=int(t*.11); inner=n*t+(n-1)*gap; P=inner+2*pad
    m=40; c=Image.new('RGBA',(P+2*m,P+2*m),(0,0,0,0))
    # frame
    fm=Image.new('L',(N,N),0); ImageDraw.Draw(fm).rounded_rectangle((0,0,N-1,N-1),radius=int(.05*N),fill=255)
    fr=shaded(fm,(66,54,122),bev=.03*N,k=1.0,gr=.18).resize((P,P),Image.LANCZOS)
    c.alpha_composite(fr,(m,m))
    d=ImageDraw.Draw(c)
    # yellow trim line
    d.rounded_rectangle((m+pad*.55,m+pad*.55,m+P-pad*.55,m+P-pad*.55),radius=int(pad*.3),outline=(254,209,97,255),width=max(3,int(pad*.09)))
    # recess
    d.rounded_rectangle((m+pad-6,m+pad-6,m+P-pad+6,m+P-pad+6),radius=10,fill=(36,30,70,255))
    slot=None
    for r in range(n):
        for q in range(n):
            x=m+pad+q*(t+gap); y=m+pad+r*(t+gap); sp=rows[r][q]
            if sp is None:
                if fill_slot is None:
                    d.rounded_rectangle((x,y,x+t-1,y+t-1),radius=int(t*.12),fill=(88,80,140,255))
                    ii=Image.new('L',c.size,0); ImageDraw.Draw(ii).rounded_rectangle((x,y,x+t-1,y+t-1),radius=int(t*.12),fill=255)
                    d=ImageDraw.Draw(c)
                    dashed_rr(d,(x+t*.08,y+t*.08,x+t*.92,y+t*.92),int(t*.1),dash=t*.12,gap=t*.07,w=max(5,int(t*.03)))
                else:
                    slot=(x,y)
                    ti=tile_img(fill_slot,t)
                    if glow:
                        g=Image.new('L',c.size,0); ImageDraw.Draw(g).rounded_rectangle((x-6,y-6,x+t+6,y+t+6),radius=int(t*.14),fill=255)
                        g=g.filter(ImageFilter.GaussianBlur(14)); gl=Image.new('RGBA',c.size,(255,190,30,255)); gl.putalpha(g); c.alpha_composite(gl)
                        d=ImageDraw.Draw(c); d.rounded_rectangle((x-5,y-5,x+t+5,y+t+5),radius=int(t*.14),outline=(255,190,30,255),width=7)
                    shadow(c,ti,(x,y),(3,5),5,110); c.alpha_composite(ti,(x,y)); d=ImageDraw.Draw(c)
            else:
                ti=tile_img(sp,t); shadow(c,ti,(x,y),(3,5),5,110); c.alpha_composite(ti,(x,y)); d=ImageDraw.Draw(c)
    return c,m
def scene(bgpath,n,rows,out,fill_slot=None,glow=False,top=None):
    bg=Image.open(bgpath).convert('RGBA').resize((W,H),Image.LANCZOS)
    t={3:238,2:350}[n]
    pn,m=panel_img(n,rows,t,fill_slot,glow)
    pw=pn.width-2*m; ph=pn.height-2*m
    x=(W-pw)//2; y=top if top is not None else {3:30,2:36}[n]
    foot=int(H*.915)
    # posts
    c=bg.copy(); 
    for px in (x+int(pw*.16),x+int(pw*.84)-int(pw*.07)):
        pm=Image.new('L',(N,N),0)
        w_=int(pw*.07); h_=foot-(y+ph-20)
        post=Image.new('RGBA',(w_,h_),(0,0,0,0))
        pmk=Image.new('L',(300,max(300,int(300*h_/w_))),0); ImageDraw.Draw(pmk).rounded_rectangle((0,0,pmk.width-1,pmk.height-1),radius=30,fill=255)
        # wood shaded using tall mask scaled
        arr=np.asarray(pmk).astype(float)/255
        hh=np.asarray(pmk.filter(ImageFilter.GaussianBlur(14))).astype(float)/255
        gy,gx=np.gradient(hh); sh=(gx)*14*1.6
        xs=np.linspace(0,1,pmk.width)[None,:]; grain=0.94+0.06*np.sin(xs*40)
        col=np.stack([200*grain*(1+sh),140*grain*(1+sh),78*grain*(1+sh)],-1).clip(0,255)
        pim=Image.fromarray(np.dstack([col,arr*255]).astype('uint8'),'RGBA').resize((w_,h_),Image.LANCZOS)
        # ground shadow
        gs=Image.new('RGBA',c.size,(0,0,0,0)); ImageDraw.Draw(gs).ellipse((px-w_*.5,foot-12,px+w_*1.5,foot+14),fill=(30,25,40,110)); gs=gs.filter(ImageFilter.GaussianBlur(9)); c.alpha_composite(gs)
        shadow(c,pim,(px,y+ph-20),(8,6),8,90); c.alpha_composite(pim,(px,y+ph-20))
    full=Image.new('RGBA',c.size,(0,0,0,0)); full.alpha_composite(pn,(x-m,y-m))
    shadow(c,full,(0,0),(10,14),16,110)
    c.alpha_composite(full)
    os.makedirs(os.path.dirname(out),exist_ok=True)
    c.convert('RGB').save(out,'WEBP',quality=90); return out
def answers(specs,outs,frac=.60):
    ims=[T(sp) for sp in specs]
    bbs=[im.getchannel('A').point(lambda v:255 if v>30 else 0).getbbox() for im in ims]
    mx=max(max(b[2]-b[0],b[3]-b[1]) for b in bbs); f=frac*1024/mx
    for im,b,o in zip(ims,bbs,outs):
        cr=im.crop(b); cr=cr.resize((max(1,int(cr.width*f)),max(1,int(cr.height*f))),Image.LANCZOS)
        cv=Image.new('RGBA',(1024,1024),(242,242,242,255))
        x=(1024-cr.width)//2; y=(1024-cr.height)//2
        # soft ground shadow
        g=Image.new('L',(1024,1024),0); ImageDraw.Draw(g).ellipse((x+cr.width*.12,y+cr.height-cr.height*.02,x+cr.width*.88,y+cr.height+cr.height*.07+8),fill=70); g=g.filter(ImageFilter.GaussianBlur(16))
        gg=Image.new('RGBA',(1024,1024),(110,110,125,255)); gg.putalpha(g); cv.alpha_composite(gg)
        shadow(cv,cr,(x,y),(4,8),12,60)
        cv.alpha_composite(cr,(x,y)); cv.convert('RGB').save(o,'WEBP',quality=92)
