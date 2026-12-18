from glib import *
GOLD=(255,186,38); GREEN=(46,170,96); PINK=(236,84,140); PURPLE=(128,92,220); CREAM=(255,246,214)
def reg(n,R,cx=N/2,cy=N/2,rot=-90,rnd=6):
    pts=[(cx+R*math.cos(math.radians(rot+i*360/n)),cy+R*math.sin(math.radians(rot+i*360/n))) for i in range(n)]
    return poly(pts,round_=rnd)
def scaled(maskfn,f):  # helper
    return maskfn
# ---- bell
def bell(size,pat=None,alt=(255,255,255)):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); s={'big':1.0,'small':.62}[size]
    cx=N/2; cy=N*.50
    W=.78*N*s; Hh=.72*N*s
    top=cy-Hh/2; bot=cy+Hh/2-.06*N*s
    m=newm(); d=ImageDraw.Draw(m)
    d.ellipse((cx-W*.36,top,cx+W*.36,top+Hh*.78),fill=255)
    d.polygon([(cx-W*.36,top+Hh*.40),(cx+W*.36,top+Hh*.40),(cx+W*.5,bot),(cx-W*.5,bot)],fill=255)
    d.rounded_rectangle((cx-W*.54,bot-Hh*.09,cx+W*.54,bot+Hh*.04),radius=int(Hh*.05),fill=255)
    m=m.filter(ImageFilter.GaussianBlur(5)).point(lambda v:255 if v>128 else 0)
    # clapper
    put(c,shaded(circ(cx,bot+Hh*.03,W*.13),(190,120,40),bev=.012*N,gr=.1),dx=.004,dy=.006,br=.004)
    # knob
    put(c,shaded(circ(cx,top-.0*N,W*.07),(190,120,40),bev=.008*N),dx=.003,dy=.004,br=.003)
    k=s
    pp={'plain':None,'striped':stripes(.075*k) if pat=='striped' else None,'dotted':None}
    pt=None
    if pat=='striped':
        t=.085*N*k; y0=top
        pt=lambda yy,xx:(((yy-y0)//t)%2==1)
    elif pat=='dotted':
        P=.15*N*k; R_=.04*N*k
        pt=lambda yy,xx:(((xx%P)-P/2)**2+(((yy-top)%P)-P/2)**2)<R_*R_
    put(c,shaded(m,GOLD,alt,pt,bev=.025*N*max(k,.7),gr=.22))
    return c
# ---- gas cylinder
def cylinder(size,pat=None,alt=(255,255,255)):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); s={'big':1.0,'small':.64}[size]
    cx=N/2; w=.46*N*s; h=.70*N*s; cy=N*.54
    y0=cy-h/2; y1=cy+h/2
    # valve + handle
    put(c,shaded(rr((cx-.045*N*s,y0-.12*N*s,cx+.045*N*s,y0+.04*N*s),int(.02*N)),(90,90,105),bev=.01*N),dx=.004,dy=.006,br=.004)
    put(c,shaded(rr((cx-.09*N*s,y0-.15*N*s,cx+.09*N*s,y0-.10*N*s),int(.02*N)),(60,60,80),bev=.008*N),dx=.004,dy=.006,br=.003)
    m=newm(); d=ImageDraw.Draw(m)
    d.rounded_rectangle((cx-w/2,y0,cx+w/2,y1),radius=int(w*.42),fill=255)
    d.rectangle((cx-w/2,y0+h*.4,cx+w/2,y1-h*.05),fill=255)
    d.rounded_rectangle((cx-w/2,y1-h*.12,cx+w/2,y1),radius=int(w*.1),fill=255)
    m=m.filter(ImageFilter.GaussianBlur(3)).point(lambda v:255 if v>128 else 0)
    pt=None
    if pat=='striped':
        t=.085*N*s; pt=lambda yy,xx:(((yy-y0)//t)%2==1)
    elif pat=='dotted':
        P=.15*N*s; R_=.04*N*s; pt=lambda yy,xx:(((xx-cx)%P-P/2)**2+(((yy-y0)%P)-P/2)**2)<R_*R_
    put(c,shaded(m,RED,alt,pt,bev=.03*N*s,gr=.2))
    # collar
    put(c,shaded(rr((cx-w*.16,y0-.02*N*s,cx+w*.16,y0+.07*N*s),int(.02*N)),(150,150,165),bev=.008*N),dx=.003,dy=.004,br=.003,shadow=False)
    return c
# ---- lamp (WE)
def lamp(size,pat=None,alt=(255,255,255)):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); s={'big':1.0,'small':.64}[size]; cx=N/2
    top=N*.5-.40*N*s; bot=N*.5+.40*N*s; h=bot-top
    put(c,shaded(rr((cx-.03*N*s,top+h*.40,cx+.03*N*s,bot-h*.1),int(.02*N)),(110,100,130),bev=.008*N),dx=.004,dy=.006,br=.003)
    put(c,shaded(poly([(cx-.2*N*s,bot),(cx+.2*N*s,bot),(cx+.15*N*s,bot-h*.12),(cx-.15*N*s,bot-h*.12)],round_=4),INDIGO,bev=.012*N))
    sh=poly([(cx-.17*N*s,top),(cx+.17*N*s,top),(cx+.33*N*s,top+h*.46),(cx-.33*N*s,top+h*.46)],round_=5)
    pt=None
    if pat=='dotted':
        P=.15*N*s;R_=.04*N*s;pt=lambda yy,xx:(((xx-cx)%P-P/2)**2+(((yy-top)%P)-P/2)**2)<R_*R_
    put(c,shaded(sh,GOLD,alt,pt,bev=.02*N*s,gr=.2))
    return c
# ---- generic shapes (colour fill) 
def shp(kind,col=BLUE,cx=N/2,cy=N/2,R=.34*N):
    if kind=='circle': return circ(cx,cy,R)
    if kind=='square': return rr((cx-R*.88,cy-R*.88,cx+R*.88,cy+R*.88),int(R*.12))
    if kind=='tri': return poly([(cx,cy-R*.95),(cx-R*1.02,cy+R*.8),(cx+R*1.02,cy+R*.8)],round_=8)
    if kind=='octagon': return reg(8,R*1.08,cx,cy,rot=-67.5,rnd=5)
    if kind=='star': return poly(star_poly(cx,cy+R*.06,R*1.1),round_=5)
    if kind=='kite': return poly([(cx,cy-R*.95),(cx+R*.80,cy-R*.22),(cx,cy+R*1.28),(cx-R*.80,cy-R*.22)],round_=6)
    if kind=='cross':
        a=R*.36; m=newm(); d=ImageDraw.Draw(m); d.rounded_rectangle((cx-a,cy-R,cx+a,cy+R),radius=int(a*.35),fill=255); d.rounded_rectangle((cx-R,cy-a,cx+R,cy+a),radius=int(a*.35),fill=255); return m
    if kind=='crescent':
        m=circ(cx,cy,R*1.05); cut=circ(cx+R*.55,cy-R*.1,R*.88); return ImageChops.subtract(m,cut)
    if kind=='heart':
        m=newm(); d=ImageDraw.Draw(m); r=R*.52
        d.ellipse((cx-R*.98,cy-R*.85,cx-R*.98+2*r,cy-R*.85+2*r),fill=255); d.ellipse((cx+R*.98-2*r,cy-R*.85,cx+R*.98,cy-R*.85+2*r),fill=255)
        d.polygon([(cx-R*.98+r*.08,cy-R*.15),(cx+R*.98-r*.08,cy-R*.15),(cx,cy+R*1.0)],fill=255)
        return m.filter(ImageFilter.GaussianBlur(4)).point(lambda v:255 if v>128 else 0)
    if kind=='x':
        a=R*.30; m=newm(); d=ImageDraw.Draw(m); k=R*.95
        for sg in (1,-1):
            d.polygon([(cx-k,cy-sg*k+0),(cx-k+a*1.4,cy-sg*k),(cx+k,cy+sg*k),(cx+k-a*1.4,cy+sg*k)],fill=0)
        pts=lambda sg:[(cx-k,cy-sg*(k-a*1.0)),(cx-k+a*1.0,cy-sg*k),(cx+k,cy+sg*(k-a*1.0)),(cx+k-a*1.0,cy+sg*k)]
        for sg in (1,-1): d.polygon(pts(sg),fill=255)
        return m
    if kind=='bar':
        return rr((cx-R*.17,cy-R*1.05,cx+R*.17,cy+R*1.05),int(R*.15))
def sh(kind,col=BLUE,cx=N/2,cy=N/2,R=.34*N,pat=None,alt=(255,255,255),shadow=True):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); put(c,shaded(shp(kind,col,cx,cy,R),col,alt,pat,bev=.022*N),shadow=shadow); return c
SC={'circle':BLUE,'square':RED,'tri':GREEN,'star':(250,190,20),'heart':PINK,'octagon':PURPLE,'cross':RED,'crescent':PURPLE,'kite':BLUE}
def shape1(kind):
    return sh(kind,SC[kind],R=.36*N)
# ---- 004 tiles
def combo(base,inner):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); col=SC[base]
    put(c,shaded(shp(base,col,R=.40*N),col,bev=.025*N))
    # inner in cream
    ic=Image.new('RGBA',(N,N),(0,0,0,0)); cy=N/2+(.10*N if base=='tri' else 0)
    R=.20*N if inner=='dot' else (.20*N if inner=='x' else .26*N)
    if base=='tri': R*=.8
    k='circle' if inner=='dot' else inner
    put(ic,shaded(shp(k,CREAM,cy=cy,R=R*(1 if inner!='dot' else .85)),CREAM,bev=.012*N),shadow=False); c.alpha_composite(ic); return c
def alone(kind):
    c=Image.new('RGBA',(N,N),(0,0,0,0))
    if kind=='dot': put(c,shaded(circ(N/2,N/2,.17*N),BLUE,bev=.02*N)); return c
    if kind=='x': put(c,shaded(shp('x',RED,R=.34*N),RED,bev=.02*N)); return c
    if kind=='bar': put(c,shaded(shp('bar',BLUE,R=.36*N),BLUE,bev=.02*N)); return c
    return shape1(kind)
def beside():
    c=Image.new('RGBA',(N,N),(0,0,0,0))
    put(c,shaded(shp('tri',GREEN,cx=.36*N,cy=.52*N,R=.30*N),GREEN,bev=.02*N))
    put(c,shaded(shp('bar',BLUE,cx=.80*N,cy=.5*N,R=.30*N),BLUE,bev=.02*N)); return c
# ---- 007 fills
def fill3(kind,fill):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); col=BLUE; R=.36*N
    m=shp(kind,col,R=R)
    if fill=='solid': put(c,shaded(m,col,bev=.022*N)); return c
    if fill=='dotted':
        P=.13*N; R_=.033*N; ox=N/2
        pt=lambda yy,xx:(((xx-ox)%P-P/2)**2+(((yy-ox)%P)-P/2)**2)<R_*R_
        put(c,shaded(m,col,(255,255,255),pt,bev=.022*N)); return c
    # empty: ring
    inner=shp(kind,col,R=R*0.66)
    ring=ImageChops.subtract(m,inner); put(c,shaded(ring,col,bev=.016*N)); return c
# ---- 008 multi small shapes
def multi(kinds):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); n=len(kinds)
    pos={1:[(.5,.5)],2:[(.29,.5),(.71,.5)],3:[(.30,.34),(.70,.34),(.5,.72)]}[n]
    R={1:.30,2:.19,3:.17}[n]*N
    for k,(x,y) in zip(kinds,pos): put(c,shaded(shp(k,SC[k],cx=x*N,cy=y*N,R=R),SC[k],bev=.016*N))
    return c
# ---- 006 pencil
def pencil(deg):  # clockwise degrees, 0 = up
    c=Image.new('RGBA',(N,N),(0,0,0,0)); cx=N/2; w=.21*N; L=.84*N; y0=N/2-L/2
    tip=.20*N; er=.10*N; fe=.05*N
    put(c,shaded(rr((cx-w/2,y0+tip,cx+w/2,y0+L-er-fe),int(w*.05)),(254,200,40),bev=.02*N,gr=.12))
    # edge stripes
    d=ImageDraw.Draw(c); d.rectangle((cx-w*.03,y0+tip,cx+w*.03,y0+L-er-fe),fill=(214,150,20,255))
    put(c,shaded(poly([(cx-w/2,y0+tip),(cx+w/2,y0+tip),(cx,y0)],round_=2),(240,196,140),bev=.012*N),shadow=False)
    put(c,shaded(poly([(cx-w*.17,y0+tip*.30),(cx+w*.17,y0+tip*.30),(cx,y0)],round_=1),(60,55,70),bev=.006*N),shadow=False)
    put(c,shaded(rr((cx-w/2,y0+L-er-fe,cx+w/2,y0+L-er),2),(170,175,195),bev=.01*N),shadow=False)
    put(c,shaded(rr((cx-w/2,y0+L-er,cx+w/2,y0+L),int(w*.3)),(240,100,130),bev=.016*N),shadow=False)
    return c.rotate(-deg,resample=Image.BICUBIC,center=(N/2,N/2))
# ---- 009 beetle
def beetle(deg,n):
    c=Image.new('RGBA',(N,N),(0,0,0,0)); cx=N/2; cy=.51*N
    # legs
    for dy in (-.14,0,.14):
        for sg in (-1,1):
            lm=newm(); d=ImageDraw.Draw(lm); y=cy+dy*N
            d.line((cx+sg*.22*N,y,cx+sg*.40*N,y+(dy*.6)*N-.04*N),fill=255,width=int(.035*N)); lm=lm.filter(ImageFilter.GaussianBlur(1)).point(lambda v:255 if v>100 else 0)
            put(c,shaded(lm,(40,36,60),bev=.006*N),shadow=False)
    put(c,shaded(circ(cx,cy-.34*N,.11*N),(40,36,60),bev=.016*N),dx=.004,dy=.006,br=.004)
    for sg in (-1,1):
        put(c,shaded(circ(cx+sg*.06*N,cy-.43*N,.018*N),(40,36,60),bev=.004*N),shadow=False)
    body=newm(); ImageDraw.Draw(body).ellipse((cx-.31*N,cy-.30*N,cx+.31*N,cy+.36*N),fill=255)
    put(c,shaded(body,RED,bev=.04*N,gr=.25))
    d=ImageDraw.Draw(c); d.line((cx,cy-.28*N,cx,cy+.34*N),fill=(120,25,25,255),width=int(.012*N))
    dd=Image.new('RGBA',(N,N),(0,0,0,0)); p=.115*N; dm=.095*N
    if n<=5: pts=[((i-(n-1)/2)*p,.02*N) for i in range(n)]
    else:
        r1=5;r2=n-5; pts=[((i-2)*p,-.05*N) for i in range(5)]+[((i-(r2-1)/2)*p,.06*N) for i in range(r2)]
    b=ball(dm,(255,236,170))
    for (x,y) in pts:
        a=b.getchannel('A').filter(ImageFilter.GaussianBlur(dm*.07)).point(lambda v:int(v*.35))
        s_=Image.new('RGBA',b.size,(40,30,60,255)); s_.putalpha(a)
        X=int(cx+x-dm/2);Y=int(cy+y-dm/2); dd.alpha_composite(s_,(X+3,Y+4)); dd.alpha_composite(b,(X,Y))
    c.alpha_composite(dd)
    return c.rotate(-deg,resample=Image.BICUBIC,center=(N/2,N/2+0))
