import math, numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
N=1000
BLUE=(40,118,226); RED=(226,66,54); INDIGO=(60,50,106); YEL=(254,209,97)

def newm(): return Image.new('L',(N,N),0)
def _grad(mask,col,alt,pat,bev,k,gr):
    m=np.asarray(mask).astype(float)/255
    h=np.asarray(mask.filter(ImageFilter.GaussianBlur(bev))).astype(float)/255
    gy,gx=np.gradient(h); sh=(gx+gy)*bev*1.6*k
    ys,xs=np.where(m>0.5)
    if len(ys)==0: return Image.new('RGBA',(N,N),(0,0,0,0))
    y0,y1=ys.min(),ys.max()+1
    yy,xx=np.mgrid[0:N,0:N]
    rel=np.clip((yy-y0)/max(1,y1-y0),0,1)
    base=np.ones((N,N,3))*np.array(col,float)
    if pat is not None:
        pm=pat(yy,xx)[...,None]; base=np.where(pm,np.array(alt,float),base)
    base=base*(1.07-gr*rel[...,None])
    rgb=base*(1+sh[...,None])+255*np.clip(sh,0,1)[...,None]*0.35
    # soft gloss band near top
    gl=np.clip(1-np.abs(rel-0.28)/0.16,0,1)*0.10*(m>0.5)
    rgb=rgb+255*gl[...,None]
    a=np.asarray(mask.filter(ImageFilter.GaussianBlur(0.8))).astype(float)
    out=np.dstack([np.clip(rgb,0,255),a]).astype('uint8')
    return Image.fromarray(out,'RGBA')
def shaded(mask,col,alt=(255,255,255),pat=None,bev=None,k=1.0,gr=0.16):
    return _grad(mask,col,alt,pat,bev or 0.014*N,k,gr)
def put(c,layer,shadow=True,sa=80,dx=0.010,dy=0.016,br=0.010):
    if shadow:
        a=layer.getchannel('A').filter(ImageFilter.GaussianBlur(br*N)).point(lambda v:int(v*sa/255))
        sh=Image.new('RGBA',(N,N),(40,30,60,255)); sh.putalpha(a)
        sh=ImageChops.offset(sh,int(dx*N),int(dy*N)); c.alpha_composite(sh)
    c.alpha_composite(layer)
def rr(box,r,fill=255):
    m=newm(); ImageDraw.Draw(m).rounded_rectangle(box,radius=r,fill=fill); return m
def poly(pts,fill=255,round_=0):
    m=newm(); ImageDraw.Draw(m).polygon(pts,fill=fill)
    if round_: m=m.filter(ImageFilter.GaussianBlur(round_)).point(lambda v:255 if v>128 else 0)
    return m
def circ(cx,cy,r):
    m=newm(); ImageDraw.Draw(m).ellipse((cx-r,cy-r,cx+r,cy+r),fill=255); return m
def stripes(th=0.075,ang=0):
    t=th*N
    return lambda yy,xx:(((yy)//t)%2==1)
def dotpat(p=0.11,r=0.03):
    P=p*N;R=r*N
    return lambda yy,xx:(((xx%P)-P/2)**2+((yy%P)-P/2)**2)<R*R
def checks(s=0.07):
    t=s*N
    return lambda yy,xx:((yy//t+xx//t)%2==1)

def ball(d,col):
    S=3; n=int(d*S); yy,xx=np.mgrid[0:n,0:n].astype(float); c=(n-1)/2
    r=np.hypot(xx-c,yy-c)/(n/2); m=(r<=1)
    dist=np.hypot((xx-c)/(n/2)+0.35,(yy-c)/(n/2)+0.4)
    sh=np.clip(1.30-dist*0.55,0.55,1.1); rgb=np.zeros((n,n,4))
    for k in range(3): rgb[...,k]=np.clip(col[k]*sh+(255-col[k])*np.clip(1-dist*2.6,0,1)**2*0.9,0,255)
    rgb[...,3]=m*255
    return Image.fromarray(rgb.astype('uint8'),'RGBA').resize((int(d),int(d)),Image.LANCZOS)
def dot_positions(n,p,percol=5):
    cols=min(n,percol); rows=math.ceil(n/percol); pts=[]
    for i in range(n):
        r,q=divmod(i,percol); pts.append((q*p-(cols-1)*p/2, r*p-(rows-1)*p/2))
    return pts
def dots(c,n,cx,cy,p,d,col=RED):
    b=ball(d,col)
    for (x,y) in dot_positions(n,p):
        X=int(cx+x-d/2); Y=int(cy+y-d/2)
        a=b.getchannel('A').filter(ImageFilter.GaussianBlur(d*0.07)).point(lambda v:int(v*0.35))
        sh=Image.new('RGBA',b.size,(40,30,60,255)); sh.putalpha(a)
        c.alpha_composite(sh,(X+int(d*0.06),Y+int(d*0.09))); c.alpha_composite(b,(X,Y))
def dots_tile(n,col=RED):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); dots(c,n,N/2,N/2,0.172*N,0.135*N,col); return c

def tri(up=True,pat=None,alt=(255,255,255)):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); w=.62*N;h=.56*N;cx=N/2;cy=N*.52
    pts=[(cx,cy-h/2),(cx-w/2,cy+h/2),(cx+w/2,cy+h/2)] if up else [(cx,cy+h/2),(cx-w/2,cy-h/2),(cx+w/2,cy-h/2)]
    put(c,shaded(poly(pts,round_=14),BLUE,alt,pat,bev=.02*N)); return c

def star_poly(cx,cy,R,r=None):
    r=r or R*0.45; pts=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5; rad=R if i%2==0 else r; pts.append((cx+rad*math.cos(a),cy+rad*math.sin(a)))
    return pts
def sun(c,cx,cy,R):
    m=newm(); d=ImageDraw.Draw(m)
    for i in range(8):
        a=i*math.pi/4
        d.polygon([(cx+R*math.cos(a-.19),cy+R*math.sin(a-.19)),(cx+R*1.0*math.cos(a)*1.0*1.0+0,cy+R*math.sin(a)),(cx+R*math.cos(a+.19),cy+R*math.sin(a+.19))],fill=255)
    pts=[]
    for i in range(8):
        a=i*math.pi/4
        pts.append(((cx+R*0.95*math.cos(a-.2)),cy+R*0.95*math.sin(a-.2)))
    m=newm(); d=ImageDraw.Draw(m)
    for i in range(8):
        a=i*math.pi/4; rr_=R*0.62
        d.polygon([(cx+rr_*math.cos(a-.28),cy+rr_*math.sin(a-.28)),(cx+R*math.cos(a),cy+R*math.sin(a)),(cx+rr_*math.cos(a+.28),cy+rr_*math.sin(a+.28))],fill=255)
    put(c,shaded(m.filter(ImageFilter.GaussianBlur(3)).point(lambda v:255 if v>128 else 0),(255,170,40),bev=.012*N))
    put(c,shaded(circ(cx,cy,R*0.62),(255,138,20),bev=.02*N,gr=.25))
def moon(c,cx,cy,R):
    m=circ(cx,cy,R); cut=circ(cx+R*0.52,cy-R*0.18,R*0.84)
    m=ImageChops.subtract(m,cut); put(c,shaded(m,(150,125,235),bev=.018*N,gr=.2))
def star(c,cx,cy,R):
    put(c,shaded(poly(star_poly(cx,cy+R*0.06,R),round_=6),(255,205,30),bev=.02*N))
SIZES={'big':.40,'mid':.29,'small':.19}
def sms(shape,size):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); R=SIZES[size]*N
    {'sun':sun,'moon':moon,'star':star}[shape](c,N/2,N/2,R); return c

def bars(sides):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); t=.095*N; a=.20*N; b=.80*N; e=.13*N
    box={'top':(a,e,b,e+t),'bottom':(a,N-e-t,b,N-e),'left':(e,a,e+t,b),'right':(N-e-t,a,N-e,b)}
    for s in sides: put(c,shaded(rr(box[s],int(t/2)),(52,96,214),bev=.012*N))
    return c

def plane(direction,n):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); L=Image.new('RGBA',(N,N),(0,0,0,0))
    cx,cy,s=N/2,.27*N,.40*N
    P=lambda x,y:(cx+(x-.5)*s,cy+(y-.5)*s*0.95)
    left=[P(.5,0),P(0,.95),P(.5,.70)]; right=[P(.5,0),P(1,.95),P(.5,.70)]
    put(L,shaded(poly(left),(255,160,40),bev=.01*N)); put(L,shaded(poly(right),(220,100,20),bev=.01*N))
    ang={'up':0,'left':90,'down':180,'right':270}[direction]
    L=L.rotate(ang,center=(cx,cy),resample=Image.BICUBIC); c.alpha_composite(L)
    # dots below
    dd=Image.new('RGBA',(N,N),(0,0,0,0)); p=.108*N; d=.080*N
    rows=math.ceil(n/5); cols=min(n,5); cyd=.50*N+(rows-1)*p/2+ (0 if rows>1 else .06*N)
    dots(dd,n,N/2,.52*N+(rows-1)*p/2 if rows>1 else .62*N,p,d,RED); c.alpha_composite(dd)
    return c

def clock(h):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); cx=cy=N/2; R=.37*N
    put(c,shaded(circ(cx,cy,R),INDIGO,bev=.02*N))
    put(c,shaded(circ(cx,cy,R*0.86),(255,250,236),bev=.012*N,gr=.1),shadow=False)
    d=ImageDraw.Draw(c)
    for i in range(12):
        a=math.radians(i*30); r0=R*(0.70 if i%3 else 0.64); r1=R*0.80
        d.line((cx+r0*math.sin(a),cy-r0*math.cos(a),cx+r1*math.sin(a),cy-r1*math.cos(a)),fill=INDIGO+(255,),width=int(.016*N if i%3 else .026*N))
    a=math.radians(h*30); ux,uy=math.sin(a),-math.cos(a); px,py=-uy,ux; L=R*.62; w=.022*N
    pts=[(cx+px*w,cy+py*w),(cx+ux*L+px*w*.4,cy+uy*L+py*w*.4),(cx+ux*(L+.04*N),cy+uy*(L+.04*N)),(cx+ux*L-px*w*.4,cy+uy*L-py*w*.4),(cx-px*w,cy-py*w),(cx-ux*.07*N,cy-uy*.07*N)]
    put(c,shaded(poly(pts),RED,bev=.008*N),dx=.006,dy=.010,br=.005)
    put(c,shaded(circ(cx,cy,.04*N),(250,200,70),bev=.01*N),dx=.004,dy=.006,br=.004)
    return c

def compass():
    c=Image.new('RGBA',(N,N),(0,0,0,0)); cx=cy=N/2; R=.33*N
    put(c,shaded(circ(cx,cy,R),(222,160,40),bev=.025*N,gr=.3))
    put(c,shaded(circ(cx,cy,R*0.83),(255,248,225),bev=.012*N,gr=.1),shadow=False)
    d=ImageDraw.Draw(c)
    for i in range(8):
        a=math.radians(i*45); r0=R*(.58 if i%2==0 else .66); r1=R*.76
        d.line((cx+r0*math.sin(a),cy-r0*math.cos(a),cx+r1*math.sin(a),cy-r1*math.cos(a)),fill=INDIGO+(255,),width=int(.02*N))
    a=math.radians(35); ux,uy=math.sin(a),-math.cos(a); px,py=-uy,ux; L=R*.62; w=R*.17
    P=lambda l,s:(cx+ux*l+px*s,cy+uy*l+py*s)
    put(c,shaded(poly([P(L,0),P(0,w),P(0,-w)]),RED,bev=.006*N),dx=.005,dy=.008,br=.004)
    put(c,shaded(poly([P(-L,0),P(0,w),P(0,-w)]),(70,80,170),bev=.006*N),dx=.005,dy=.008,br=.004)
    put(c,shaded(circ(cx,cy,.032*N),(250,205,80),bev=.008*N),shadow=False)
    return c
def mapicon():
    c=Image.new('RGBA',(N,N),(0,0,0,0)); x0,x1,y0,y1=.20*N,.80*N,.26*N,.74*N; w=(x1-x0)/3
    cols=[(243,214,150),(226,190,120),(243,214,150)]
    for i in range(3):
        sk=.03*N*(1 if i%2==0 else -1)
        pts=[(x0+i*w,y0+(sk if i%2 else 0)),(x0+(i+1)*w,y0+(0 if i%2 else sk)),(x0+(i+1)*w,y1+(0 if i%2 else sk)),(x0+i*w,y1+(sk if i%2 else 0))]
        put(c,shaded(poly(pts),cols[i],bev=.008*N,gr=.12),sa=60)
    d=ImageDraw.Draw(c)
    # lake
    d.ellipse((.30*N,.56*N,.42*N,.66*N),fill=(90,160,230,255))
    # dashed route + red dot
    pts=[(.28*N,.40*N),(.40*N,.50*N),(.52*N,.40*N),(.64*N,.52*N),(.72*N,.46*N)]
    for (a,b) in zip(pts[:-1],pts[1:]):
        for t in np.linspace(0,1,7)[:-1:2]:
            p0=(a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t); p1=(a[0]+(b[0]-a[0])*(t+.1),a[1]+(b[1]-a[1])*(t+.1))
            d.line((*p0,*p1),fill=(150,40,30,255),width=int(.014*N))
    put(c,shaded(circ(.72*N,.46*N,.035*N),RED,bev=.008*N),dx=.004,dy=.006,br=.003)
    return c
def lantern():
    c=Image.new('RGBA',(N,N),(0,0,0,0)); cx=N/2
    d=ImageDraw.Draw(c); d.arc((cx-.12*N,.14*N,cx+.12*N,.36*N),180,360,fill=INDIGO+(255,),width=int(.025*N))
    put(c,shaded(poly([(cx-.10*N,.28*N),(cx+.10*N,.28*N),(cx+.17*N,.36*N),(cx-.17*N,.36*N)],round_=4),INDIGO,bev=.01*N))
    g=rr((cx-.17*N,.36*N,cx+.17*N,.66*N),int(.04*N))
    put(c,shaded(g,(255,206,70),bev=.02*N,gr=-.2))
    d=ImageDraw.Draw(c)
    d.ellipse((cx-.065*N,.43*N,cx+.065*N,.60*N),fill=(255,244,200,255))
    d.polygon([(cx,.43*N),(cx-.05*N,.55*N),(cx,.60*N),(cx+.05*N,.55*N)],fill=(255,140,30,255))
    for x in (cx-.17*N,cx-.06*N,cx+.06*N,cx+.17*N-.012*N): d.rectangle((x,.36*N,x+.012*N,.66*N),fill=INDIGO+(255,))
    put(c,shaded(rr((cx-.20*N,.64*N,cx+.20*N,.72*N),int(.025*N)),INDIGO,bev=.01*N))
    return c
def scl(im,f):
    s=int(N*f); r=im.resize((s,s),Image.LANCZOS); c=Image.new('RGBA',(N,N),(0,0,0,0)); c.alpha_composite(r,((N-s)//2,(N-s)//2)) if f<1 else c.paste(r.crop(((s-N)//2,(s-N)//2,(s-N)//2+N,(s-N)//2+N)),(0,0)); return c
def backpack():
    c=Image.new('RGBA',(N,N),(0,0,0,0)); cx=N/2
    hm=newm(); ImageDraw.Draw(hm).arc((cx-.09*N,.12*N,cx+.09*N,.32*N),180,360,fill=255,width=int(.03*N))
    put(c,shaded(hm,(40,120,115),bev=.008*N),dx=.004,dy=.006,br=.004)
    put(c,shaded(rr((cx-.25*N,.22*N,cx+.25*N,.78*N),int(.12*N)),(30,165,150),bev=.025*N))
    put(c,shaded(rr((cx-.25*N,.22*N,cx+.25*N,.44*N),int(.11*N)),(22,130,120),bev=.015*N),shadow=False)
    put(c,shaded(rr((cx-.17*N,.52*N,cx+.17*N,.72*N),int(.05*N)),(250,170,40),bev=.015*N),dx=.006,dy=.010,br=.006)
    put(c,shaded(rr((cx-.03*N,.40*N,cx+.03*N,.50*N),int(.015*N)),(254,209,97),bev=.008*N),dx=.004,dy=.006,br=.003)
    put(c,shaded(rr((cx-.30*N,.40*N,cx-.25*N,.70*N),int(.02*N)),(20,110,100),bev=.008*N),shadow=False)
    put(c,shaded(rr((cx+.25*N,.40*N,cx+.30*N,.70*N),int(.02*N)),(20,110,100),bev=.008*N),shadow=False)
    return c
def tool(kind):
    if kind=='backpack': return backpack()
    im={'compass':compass,'map':mapicon,'lantern':lantern}[kind]()
    return scl(im,1.3) if kind=='lantern' else (scl(im,1.1) if kind=='map' else im)

def toolbox(size,pat=None,alt=(255,255,255)):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); s={'big':.74,'small':.46}[size]*N; cx=N/2; cy=N*.55
    w=s; h=s*.62; x0=cx-w/2; y0=cy-h/2+s*.08
    d=ImageDraw.Draw(c)
    hm=newm(); ImageDraw.Draw(hm).arc((cx-w*.20,y0-h*.42,cx+w*.20,y0+h*.12),180,360,fill=255,width=int(w*.07))
    put(c,shaded(hm,(80,80,95),bev=.008*N),dx=.005,dy=.008,br=.004)
    put(c,shaded(rr((x0,y0,x0+w,y0+h),int(w*.07)),RED,alt,pat,bev=.016*N))
    # lid band + clasp
    put(c,shaded(rr((x0,y0,x0+w,y0+h*.22),int(w*.07)),(190,45,40),bev=.01*N),shadow=False)
    put(c,shaded(rr((cx-w*.07,y0+h*.12,cx+w*.07,y0+h*.40),int(w*.02)),(250,200,70),bev=.008*N),dx=.004,dy=.006,br=.003)
    return c
def basket(size,pat=None):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); s={'big':.74,'small':.46}[size]*N; cx=N/2; cy=N*.57
    wt=s; wb=s*.72; h=s*.58; y0=cy-h/2+s*.10
    hm=newm(); ImageDraw.Draw(hm).arc((cx-wt*.42,y0-h*.95,cx+wt*.42,y0+h*.55),180,360,fill=255,width=int(wt*.06))
    put(c,shaded(hm,(170,110,50),bev=.008*N),dx=.005,dy=.008,br=.004)
    body=poly([(cx-wt/2,y0),(cx+wt/2,y0),(cx+wb/2,y0+h),(cx-wb/2,y0+h)],round_=6)
    put(c,shaded(body,(222,168,86),(150,98,42),pat,bev=.016*N))
    put(c,shaded(rr((cx-wt/2-.01*N,y0-h*.06,cx+wt/2+.01*N,y0+h*.12),int(h*.08)),(190,130,56),bev=.01*N),shadow=False)
    return c

# ---------- tiles
def face():
    c=Image.new('RGBA',(N,N),(0,0,0,0)); m=rr((int(.02*N),int(.02*N),int(.98*N),int(.98*N)),int(.12*N))
    put(c,shaded(m,(250,250,252),bev=.035*N,k=0.6,gr=.03),shadow=False)
    ln=newm(); ImageDraw.Draw(ln).rounded_rectangle((.06*N,.06*N,.94*N,.94*N),radius=int(.09*N),outline=255,width=5)
    d=ImageDraw.Draw(c); 
    bl=Image.new('RGBA',(N,N),(150,185,235,120)); bl.putalpha(ln.point(lambda v:int(v*.5))); c.alpha_composite(bl)
    return c
def tile(content):
    t=face(); t.alpha_composite(content); return t
