from icons10 import *
TERRA=(214,112,58); WOOD=(150,98,50)
def starp(size,pat=None):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); k={'big':1.0,'small':.62}[size]; R=.47*N*k; cy=N*.54
    m=poly(star_poly(N/2,cy,R),round_=5)
    put(c,shaded(m,(250,190,20),(255,255,255),patfn(pat,k,cy-R),bev=.03*N*max(k,.7),gr=.2)); return c
def jar(size,pat=None):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); k={'big':1.0,'small':.62}[size]; cx=N/2; cy=N*.52
    w=.66*N*k; h=.70*N*k; x0=cx-w/2; y0=cy-h/2+.06*N*k
    put(c,shaded(rr((x0+w*.14,y0-.12*N*k,x0+w*.86,y0+.03*N*k),int(.03*N*k)),YEL,bev=.015*N*k),dx=.005,dy=.008,br=.005)
    m=newm(); d=ImageDraw.Draw(m); d.rounded_rectangle((x0,y0,x0+w,y0+h),radius=int(w*.28),fill=255)
    put(c,shaded(m,TEAL,(255,255,255),patfn(pat,k,y0,cx),bev=.03*N*max(k,.7),gr=.2)); return c
def tray(size,pat=None):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); k={'big':1.0,'small':.62}[size]; cx=N/2; cy=N*.5
    w=.84*N*k; h=.56*N*k; x0=cx-w/2; y0=cy-h/2
    put(c,shaded(rr((x0,y0,x0+w,y0+h),int(w*.06)),TERRA,(255,240,214),patfn(pat,k,y0,cx),bev=.03*N*max(k,.7),gr=.2))
    sy1=y0+h*.30
    put(c,shaded(rr((x0+w*.04,y0+h*.05,x0+w*.96,sy1),int(w*.04)),(92,60,34),bev=.012*N*k),shadow=False)
    for i in range(5):
        sx=x0+w*(.14+.18*i)
        put(c,shaded(circ(sx,y0+h*.17,w*.032),(130,205,90),bev=.006*N),shadow=False)
    return c
def leaf_img():
    c=Image.new('RGBA',(N,N),(0,0,0,0)); cx=N/2; y0=.04*N; y1=.96*N; w=.32*N; pts=[]; M=40
    for i in range(M+1): t=i/M; pts.append((cx+w*math.sin(math.pi*t),y0+(y1-y0)*t))
    for i in range(M,-1,-1): t=i/M; pts.append((cx-w*math.sin(math.pi*t),y0+(y1-y0)*t))
    put(c,shaded(poly(pts,round_=2),(70,176,70),bev=.05*N,gr=.2),shadow=False)
    d=ImageDraw.Draw(c); d.line((cx,y0+.10*N,cx,y1+.0*N),fill=(30,110,40,255),width=16)
    return c.crop((int(.16*N),0,int(.84*N),N))
_lf=None
def leaves(n):
    global _lf
    if _lf is None: _lf=leaf_img()
    c=Image.new('RGBA',(N,N),(0,0,0,0)); p=.19*N; hh=.21*N; ww=int(hh*_lf.width/_lf.height)
    b=_lf.resize((ww,int(hh)),Image.LANCZOS)
    for (x,y) in dot_positions(n,p):
        X=int(N/2+x-b.width/2); Y=int(N/2+y-b.height/2)
        a=b.getchannel('A').filter(ImageFilter.GaussianBlur(hh*.06)).point(lambda v:int(v*.35)); s_=Image.new('RGBA',b.size,(40,30,60,255)); s_.putalpha(a)
        c.alpha_composite(s_,(X+3,Y+5)); c.alpha_composite(b,(X,Y))
    return c
def kcc(kind):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); col={'kite':BLUE,'crescent':PURPLE,'cross':RED,'star':(250,190,20)}[kind]
    put(c,shaded(kmask(kind),col,bev=.03*N)); return c
def kmask(kind):
    R=.36*N
    if kind=='kite': return poly([(N/2,N*.08),(N/2+R*.9,N*.40),(N/2,N*.92),(N/2-R*.9,N*.40)],round_=6)
    if kind=='star': return poly(star_poly(N/2,N*.54,.47*N),round_=5)
    if kind=='cross': return shp('cross',R=.40*N)
    return shp('crescent',R=.40*N)
def fill11(kind,fill):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); col={'kite':BLUE,'crescent':PURPLE,'cross':RED}[kind]; m=kmask(kind)
    if fill=='solid': put(c,shaded(m,col,bev=.03*N)); return c
    if fill=='dotted':
        P=.13*N; R_=.034*N; pt=lambda yy,xx:(((xx-N/2)%P-P/2)**2+(((yy-N/2)%P)-P/2)**2)<R_*R_
        put(c,shaded(m,col,(255,255,255),pt,bev=.03*N)); return c
    inner=m.filter(ImageFilter.GaussianBlur(30)).point(lambda v:255 if v>=250 else 0)
    inner=inner.filter(ImageFilter.GaussianBlur(6)).point(lambda v:255 if v>128 else 0)
    ring=ImageChops.subtract(m,inner); put(c,shaded(ring,col,bev=.018*N)); return c
def arrow3(deg,col=BLUE):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); put(c,shaded(arrow_m(),(240,140,30),bev=.03*N))
    return scl(c.rotate(-deg,resample=Image.BICUBIC,center=(N/2,N/2)),.9)
def lines48(sides,diag=False):
    c=bars([s for s in sides])
    if diag:
        m=newm(); ImageDraw.Draw(m).line((.28*N,.72*N,.72*N,.28*N),fill=255,width=int(.095*N)); m=m.filter(ImageFilter.GaussianBlur(2)).point(lambda v:255 if v>128 else 0)
        ln=Image.new('RGBA',(N,N),(0,0,0,0)); put(ln,shaded(m,(52,96,214),bev=.012*N)); c.alpha_composite(ln)
    return c
def arrdots(deg,n):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); sc=1.0
    ar=poly([(N/2,.05*N),(N/2+.48*N,.42*N),(N/2+.32*N,.42*N),(N/2+.32*N,.95*N),(N/2-.32*N,.95*N),(N/2-.32*N,.42*N),(N/2-.48*N,.42*N)],round_=4)
    put(c,shaded(ar,BLUE,bev=.03*N))
    c=c.rotate(-deg,resample=Image.BICUBIC,center=(N/2,N/2))
    a=math.radians(deg); fx,fy=math.sin(a),-math.cos(a); sx=N/2-fx*.175*N; sy=N/2-fy*.175*N
    dd=Image.new('RGBA',(N,N),(0,0,0,0)); dots(dd,n,sx,sy,.098*N,.080*N,(255,246,214)); c.alpha_composite(dd)
    return scl(c,.9)
