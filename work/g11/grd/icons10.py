from icons9 import *
CREAM=(255,246,214); TEAL=(28,160,170); PUR=(124,88,214)
def patfn(pat,k=1.0,top=0,cx=N/2):
    if pat=='striped':
        t=.085*N*k; return lambda yy,xx:(((yy-top)//t)%2==1)
    if pat=='checked':
        t=.085*N*k; return lambda yy,xx:((((yy-top)//t)+((xx-cx+N)//t))%2==1)
    if pat=='dotted':
        P=.15*N*k; R_=.04*N*k; return lambda yy,xx:(((xx-cx)%P-P/2)**2+(((yy-top)%P)-P/2)**2)<R_*R_
    return None
def hexa(size,pat=None):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); k={'big':1.0,'small':.62}[size]; R=.45*N*k
    m=reg(6,R,rot=0,rnd=5)
    put(c,shaded(m,GREEN,(255,255,255),patfn(pat,k,N/2-R),bev=.03*N*max(k,.7),gr=.2)); return c
# ---- tile shapes 43/44
def pent(): return reg(5,.43*N,cy=N*.53,rnd=6)
def ring_m(R=.40*N,w=.13*N): return ImageChops.subtract(circ(N/2,N/2,R),circ(N/2,N/2,R-w))
def arrow_m():
    cx=N/2; return poly([(cx,.08*N),(cx+.34*N,.46*N),(cx+.14*N,.46*N),(cx+.14*N,.92*N),(cx-.14*N,.92*N),(cx-.14*N,.46*N),(cx-.34*N,.46*N)],round_=4)
def bm(kind):
    if kind=='pentagon': return pent(),GREEN
    if kind=='ring': return ring_m(),(236,84,140)
    if kind=='arrow': return arrow_m(),(240,140,30)
    if kind=='star': return poly(star_poly(N/2,N*.54,.47*N),round_=5),(250,190,20)
    if kind=='square': return rr((.12*N,.12*N,.88*N,.88*N),int(.06*N)),RED
    if kind=='circle': return circ(N/2,N/2,.44*N),BLUE
    if kind=='hexagon': return reg(6,.46*N,rot=0,rnd=5),GREEN
def g43(kind):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); m,col=bm(kind); put(c,shaded(m,col,bev=.025*N)); return c
def lineinner(kind,cx=N/2,cy=N/2,L=.30*N):
    if kind=='diag':
        m=newm(); ImageDraw.Draw(m).line((cx-L,cy+L,cx+L,cy-L),fill=255,width=int(.09*N)); return m.filter(ImageFilter.GaussianBlur(2)).point(lambda v:255 if v>128 else 0)
    if kind=='hline': return rr((cx-L*1.15,cy-.045*N,cx+L*1.15,cy+.045*N),int(.04*N))
    if kind=='dots2':
        m=circ(cx-.115*N,cy,.085*N); return ImageChops.lighter(m,circ(cx+.115*N,cy,.085*N))
def alone44(kind):
    c=Image.new('RGBA',(N,N),(0,0,0,0))
    if kind in('square','circle','hexagon'): return g43(kind)
    col={'diag':RED,'hline':BLUE,'dots2':BLUE}[kind]
    if kind=='dots2':
        for x in (.31*N,.69*N): put(c,shaded(circ(x,N/2,.13*N),col,bev=.025*N))
        return c
    L=.40*N if kind=='diag' else .30*N
    m=lineinner(kind,L=L*1.0)
    if kind=='diag': m=newm(); ImageDraw.Draw(m).line((.15*N,.85*N,.85*N,.15*N),fill=255,width=int(.12*N)); m=m.filter(ImageFilter.GaussianBlur(2)).point(lambda v:255 if v>128 else 0)
    if kind=='hline': m=rr((.10*N,N/2-.06*N,.90*N,N/2+.06*N),int(.05*N))
    put(c,shaded(m,col,bev=.025*N)); return c
def combo44(base,inner):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); m,col=bm(base); put(c,shaded(m,col,bev=.03*N))
    ic=Image.new('RGBA',(N,N),(0,0,0,0)); cy=N/2
    if inner=='dots2':
        for x in (.36*N,.64*N): put(ic,shaded(circ(x,cy,.09*N),CREAM,bev=.015*N),shadow=False)
    elif inner=='diag':
        m2=newm(); ImageDraw.Draw(m2).line((.30*N,.70*N,.70*N,.30*N),fill=255,width=int(.07*N)); m2=m2.filter(ImageFilter.GaussianBlur(2)).point(lambda v:255 if v>128 else 0); put(ic,shaded(m2,CREAM,bev=.012*N),shadow=False)
    else:
        put(ic,shaded(rr((.26*N,N/2-.04*N,.74*N,N/2+.04*N),int(.035*N)),CREAM,bev=.012*N),shadow=False)
    c.alpha_composite(ic); return c
def beside44():
    c=Image.new('RGBA',(N,N),(0,0,0,0))
    put(c,shaded(reg(6,.27*N,cx=.32*N,cy=N/2,rot=0,rnd=4),GREEN,bev=.02*N))
    for y in (.36*N,.64*N): put(c,shaded(circ(.76*N,y,.09*N),BLUE,bev=.015*N))
    return c
# ---- 45 ring tiles
_ring=None
def ringimg(d):
    global _ring
    if _ring is None:
        c=Image.new('RGBA',(N,N),(0,0,0,0)); put(c,shaded(ring_m(.48*N,.22*N),BLUE,bev=.03*N,gr=.15),shadow=False); _ring=c.crop((int(.02*N),int(.02*N),int(.98*N),int(.98*N)))
    return _ring.resize((int(d),int(d)),Image.LANCZOS)
def rings_tile(n):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); p=.172*N; d=.14*N; b=ringimg(d)
    for (x,y) in dot_positions(n,p):
        X=int(N/2+x-d/2); Y=int(N/2+y-d/2)
        a=b.getchannel('A').filter(ImageFilter.GaussianBlur(d*.06)).point(lambda v:int(v*.35))
        s_=Image.new('RGBA',b.size,(40,30,60,255)); s_.putalpha(a)
        c.alpha_composite(s_,(X+3,Y+5)); c.alpha_composite(b,(X,Y))
    return c
# ---- 46 feather
def feather(deg):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); cx=N/2; y0=.05*N; y1=.80*N; w=.21*N
    pts=[]; M=40
    for i in range(M+1):
        t=i/M; pts.append((cx+w*math.sin(math.pi*t**0.8)*(1 if True else 1),y0+(y1-y0)*t))
    for i in range(M,-1,-1):
        t=i/M; pts.append((cx-w*math.sin(math.pi*t**0.8),y0+(y1-y0)*t))
    m=poly(pts,round_=2)
    put(c,shaded(m,TEAL,bev=.03*N,gr=.2))
    d=ImageDraw.Draw(c)
    q=rr((cx-.012*N,y0+.06*N,cx+.012*N,.93*N),int(.012*N)); put(c,shaded(q,(250,205,80),bev=.006*N),shadow=False)
    for i in range(1,6):
        yy=y0+(y1-y0)*i/6.4; ww=w*math.sin(math.pi*(i/6.4)**0.8)
        d.line((cx,yy+.03*N,cx+ww*.85,yy-.04*N),fill=(20,110,118,255),width=5); d.line((cx,yy+.03*N,cx-ww*.85,yy-.04*N),fill=(20,110,118,255),width=5)
    return c.rotate(-deg,resample=Image.BICUBIC,center=(N/2,N/2))
# ---- 47
def fill47(kind,fill):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); col={'tri':GREEN,'hexagon':RED,'circle':BLUE}[kind]; R=.40*N; cx=cy=N/2
    def mk(R,cy):
        if kind=='circle': return circ(cx,cy,R*1.05)
        if kind=='hexagon': return reg(6,R*1.13,cx,cy,rot=0,rnd=5)
        return poly([(cx,cy-R*1.0),(cx-R*1.08,cy+R*.84),(cx+R*1.08,cy+R*.84)],round_=8)
    cy0=cy+(-.06*N if kind=='tri' else 0)
    m=mk(R,cy0)
    if fill=='solid': put(c,shaded(m,col,bev=.025*N)); return c
    if fill=='striped': put(c,shaded(m,col,(255,255,255),patfn('striped',1.0,cy0-R),bev=.025*N)); return c
    f=.62; cyi=cy0+(.217*R*1.0*(1-f)*(1.0) if kind=='tri' else 0)
    inner=mk(R*f,cyi); put(c,shaded(ImageChops.subtract(m,inner),col,bev=.02*N)); return c
# ---- 48
POS={'top':(.5,.25),'right':(.75,.5),'bottom':(.5,.75),'left':(.25,.5)}
def sq48(sides):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); s=.12*N
    for k in sides:
        x,y=POS[k]; put(c,shaded(rr((x*N-s,y*N-s,x*N+s,y*N+s),int(.03*N)),BLUE,bev=.022*N,gr=.2))
    return c
# ---- 49 snail
def snail(deg,n):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); cx=N/2
    b=Image.new('RGBA',(N,N),(0,0,0,0)); SK=(120,176,80)
    put(b,shaded(rr((cx-.15*N,.20*N,cx+.15*N,.95*N),int(.15*N)),SK,bev=.03*N,gr=.2))
    put(b,shaded(circ(cx,.18*N,.14*N),SK,bev=.02*N),dx=.003,dy=.004,br=.004)
    for sg in (-1,1):
        st=newm(); ImageDraw.Draw(st).line((cx+sg*.06*N,.12*N,cx+sg*.14*N,.01*N),fill=255,width=int(.03*N)); st=st.filter(ImageFilter.GaussianBlur(1)).point(lambda v:255 if v>128 else 0)
        put(b,shaded(st,(90,140,60),bev=.006*N),shadow=False); put(b,shaded(circ(cx+sg*.14*N,.025*N,.035*N),(40,36,60),bev=.01*N),shadow=False)
    c.alpha_composite(b.rotate(-deg,resample=Image.BICUBIC,center=(N/2,N/2)))
    sx,sy=.0,.07*N
    a=math.radians(deg); ox=-math.sin(a)*(-sy)*-1; 
    # shell centre offset toward the back (opposite of facing)
    fx,fy=math.sin(a),-math.cos(a); scx=cx-fx*sy; scy=N/2-fy*sy
    put(c,shaded(circ(scx,scy,.31*N),(240,150,40),bev=.05*N,gr=.25))
    dd=Image.new('RGBA',(N,N),(0,0,0,0)); dots(dd,n,scx,scy,.100*N,.078*N,(255,244,214)); c.alpha_composite(dd)
    return c
# ---- 50 server / WE book
def server(size,pat=None):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); k={'big':1.0,'small':.62}[size]; w=.60*N*k; h=.82*N*k; cx=N/2; cy=N*.5
    x0=cx-w/2; y0=cy-h/2
    for fx in (x0+w*.08,x0+w*.70): put(c,shaded(rr((fx,y0+h-.01*N,fx+w*.22,y0+h+.035*N*k),int(.01*N)),(60,60,75),bev=.008*N),shadow=False)
    put(c,shaded(rr((x0,y0,x0+w,y0+h),int(w*.10)),(46,140,200),(255,255,255),patfn(pat,k,y0,cx),bev=.03*N*max(k,.7),gr=.2))
    # dark front strip with leds and slots at bottom
    sy0=y0+h*.80; sy1=y0+h*.94
    put(c,shaded(rr((x0+w*.08,sy0,x0+w*.92,sy1),int(w*.04)),(34,40,66),bev=.008*N),shadow=False)
    for i,col in enumerate(((60,220,110),(254,209,97))): put(c,shaded(circ(x0+w*(.20+.13*i),(sy0+sy1)/2,w*.045),col,bev=.006*N),shadow=False)
    for i in range(3): put(c,shaded(rr((x0+w*(.52+.11*i),sy0+(sy1-sy0)*.2,x0+w*(.52+.11*i)+w*.05,sy1-(sy1-sy0)*.2),int(w*.02)),(120,130,160),bev=.004*N),shadow=False)
    return c
def book(size,pat=None):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); k={'big':1.0,'small':.62}[size]; w=.62*N*k; h=.84*N*k; cx=N/2; cy=N*.5
    x0=cx-w/2; y0=cy-h/2
    put(c,shaded(rr((x0+w*.04,y0+h*.03,x0+w+w*.03,y0+h+h*.02),int(w*.05)),(250,240,205),bev=.01*N),shadow=False)
    put(c,shaded(rr((x0,y0,x0+w,y0+h),int(w*.06)),RED,(255,255,255),patfn(pat,k,y0,cx),bev=.03*N*max(k,.7),gr=.2))
    put(c,shaded(rr((x0,y0,x0+w*.12,y0+h),int(w*.05)),(160,34,40),bev=.012*N),shadow=False)
    put(c,shaded(rr((x0+w*.24,y0+h*.10,x0+w*.82,y0+h*.22),int(w*.03)),(254,209,97),bev=.008*N),dx=.004,dy=.006,br=.003)
    return c
