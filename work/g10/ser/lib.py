import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
IC='work/g10/ser/icons/'
_c={}
def ic(n):
    if n not in _c: _c[n]=Image.open(IC+n+'.png').convert('RGBA')
    return _c[n]
def fitw(im,w): return im.resize((max(1,round(w)),max(1,round(im.height*w/im.width))),Image.LANCZOS)
def fith(im,h): return im.resize((max(1,round(im.width*h/im.height)),max(1,round(h))),Image.LANCZOS)
def fitwh(im,w,h): return im.resize((max(1,round(w)),max(1,round(h))),Image.LANCZOS)
def canvas(w,h): return Image.new('RGBA',(int(w),int(h)),(0,0,0,0))
def paste(c,im,x,y): c.alpha_composite(im,(int(round(x)),int(round(y))))

def ball(d,col,hl=True):
    """glossy sphere RGBA diameter d"""
    S=4; n=int(d*S); yy,xx=np.mgrid[0:n,0:n].astype(float); c=(n-1)/2
    r=np.hypot(xx-c,yy-c)/(n/2); m=(r<=1)
    lx,ly=-0.35,-0.4; dist=np.hypot((xx-c)/(n/2)-lx,(yy-c)/(n/2)-ly)
    sh=np.clip(1.28-dist*0.62,0.5,1.0)
    rgb=np.zeros((n,n,4)); 
    for k in range(3): rgb[...,k]=np.clip(col[k]*sh+ (255-col[k])*np.clip(1-dist*2.6,0,1)**2*0.9,0,255)
    rgb[...,3]=m*255
    im=Image.fromarray(rgb.astype('uint8'),'RGBA').resize((int(d),int(d)),Image.LANCZOS)
    return im

def shadow_under(c,x0,x1,yb,k=1.0,alpha=95,h=16):
    """soft contact shadow on canvas c (RGBA) along bottom y=yb"""
    sh=Image.new('L',c.size,0); d=ImageDraw.Draw(sh)
    d.ellipse((x0-6*k,yb-h*k*0.45,x1+6*k+10*k,yb+h*k*0.7),fill=alpha)
    sh=sh.filter(ImageFilter.GaussianBlur(7*k))
    return sh

def grid_group(icon,n,per,uw,uh,gx=3,gy=2,tint=None):
    """rows of `per`, filled left to right, bottom row first (row 0 at bottom)"""
    rows=math.ceil(n/per); cols=min(n,per)
    W=cols*uw+(cols-1)*gx; H=rows*uh+(rows-1)*gy
    c=canvas(W,H); base=fitwh(ic(icon),uw,uh)
    k=0
    for r in range(rows):
        for q in range(per):
            if k>=n: break
            paste(c,base,q*(uw+gx),H-uh-r*(uh+gy)); k+=1
    return c

def tint_img(im,col,alpha,ymin=0.0):
    a=np.asarray(im).astype(float); m=a[...,3]/255.0
    H=a.shape[0]; ys=np.arange(H)[:,None]/H; sel=(ys>=ymin)
    for k in range(3): a[...,k]=np.where(sel,a[...,k]*(1-alpha*m)+col[k]*alpha*m,a[...,k])
    return Image.fromarray(a.astype('uint8'),'RGBA')

def _dot(c,b,x,y,dd):
    pad=int(dd*0.5); sc=Image.new('L',(b.width+2*pad,b.height+2*pad),0)
    ImageDraw.Draw(sc).ellipse((pad,pad,pad+b.width,pad+b.height),fill=80); sc=sc.filter(ImageFilter.GaussianBlur(dd*0.09))
    sh=Image.new('RGBA',sc.size,(30,20,10,255)); sh.putalpha(sc)
    c.alpha_composite(sh,(int(round(x-dd/2-pad+dd*0.07)),int(round(y-dd/2-pad+dd*0.10))))
    c.alpha_composite(b,(int(round(x-dd/2)),int(round(y-dd/2))))
def dots_on(c,box,rows_list,pitch,dd,col,center=True):
    x0,y0,x1,y1=box; nr=len(rows_list); b=ball(dd,col)
    cx=(x0+x1)/2; cy=(y0+y1)/2; th=(nr-1)*pitch
    for i,cnt in enumerate(rows_list):
        y=cy-th/2+i*pitch
        for j in range(cnt):
            _dot(c,b,cx-(cnt-1)*pitch/2+j*pitch,y,dd)


CORAL=(255,140,60); TEAL=(30,175,200); INDIGO=(60,50,106); GOLD=(254,209,97)

def rows_of_five(n,per=5):
    r=[]; 
    while n>0: r.append(min(per,n)); n-=per
    return r

def dot_block(n,dd,pitch,col=CORAL):
    """n dots in neat rows of five, filled left-to-right, top row first; last partial row left-aligned (centred if single row)"""
    rows=rows_of_five(n); nr=len(rows); cols=min(5,n)
    m=int(dd*0.12); W=int((cols-1)*pitch+dd+8)+2*m; H=int((nr-1)*pitch+dd+8)+2*m; c=canvas(W,H); b=ball(dd,col)
    for i,cnt in enumerate(rows):
        x0=(W-((cnt-1)*pitch))/2 if nr==1 else (W-((cols-1)*pitch))/2
        for j in range(cnt): _dot(c,b,x0+j*pitch,dd/2+4+m+i*pitch,dd)
    return c

def tri_dots(n,dd,pitch,col=CORAL):
    k=1
    while k*(k+1)//2<n: k+=1
    m=int(dd*0.12); W=int((k-1)*pitch+dd+8)+2*m; H=int((k-1)*pitch*0.93+dd+8)+2*m; c=canvas(W,H); b=ball(dd,col)
    for i in range(k):
        for j in range(i+1):
            _dot(c,b,W/2+(j-i/2)*pitch,dd/2+4+m+i*pitch*0.93,dd)
    return c

def beam_dial(angle,D,fill=1.0):
    """round brass dial with a searchlight (lamp + glowing beam) pointing at compass angle (0=N, 90=E, clockwise)"""
    S=3; W=int(D*S); im=Image.new('RGBA',(W,W),(0,0,0,0)); R=W/2*0.98; cx=cy=W/2
    yy,xx=np.mgrid[0:W,0:W].astype(float)
    def disc(r,c1,c2):
        m=Image.new('L',(W,W),0); ImageDraw.Draw(m).ellipse((cx-r,cy-r,cx+r,cy+r),fill=255)
        t=np.clip(((xx-cx)*0.7+(yy-cy)*0.7)/(2*r)+0.5,0,1)[...,None]
        a=np.array(c1)*(1-t)+np.array(c2)*t; a=np.concatenate([a,np.full(t.shape,255.)],-1)
        d=Image.fromarray(a.astype('uint8'),'RGBA'); d.putalpha(m); return d
    im.alpha_composite(disc(R,(255,215,120),(150,100,40)))
    im.alpha_composite(disc(R*0.88,(140,95,45),(240,190,95)))
    # dark face with soft vertical gradient
    r3=R*0.80; m=Image.new('L',(W,W),0); ImageDraw.Draw(m).ellipse((cx-r3,cy-r3,cx+r3,cy+r3),fill=255)
    rr=np.hypot(xx-cx,yy-cy)/r3; fc=np.stack([42+30*(1-rr**2),48+34*(1-rr**2),92+40*(1-rr**2),np.full(rr.shape,255.)],-1)
    face=Image.fromarray(np.clip(fc,0,255).astype('uint8'),'RGBA'); face.putalpha(m); im.alpha_composite(face)
    # beam: wedge from centre outward, glowing yellow
    a=math.radians(angle); ux,uy=math.sin(a),-math.cos(a); px,py=-uy,ux
    L=r3*0.93; wd=r3*0.66
    beam=Image.new('L',(W,W),0); bd=ImageDraw.Draw(beam)
    bd.polygon([(cx,cy),(cx+ux*L+px*wd,cy+uy*L+py*wd),(cx+ux*L-px*wd,cy+uy*L-py*wd)],fill=255)
    bm=np.asarray(beam).astype(float)/255
    dist=np.clip(((xx-cx)*ux+(yy-cy)*uy)/L,0,1)
    al=bm*(1.0-0.35*dist)
    col=np.stack([255*np.ones_like(al),(236-30*dist)*np.ones_like(al),(120-20*dist)*np.ones_like(al),al*255],-1)
    bi=Image.fromarray(col.astype('uint8'),'RGBA').filter(ImageFilter.GaussianBlur(S*1.2)); bi.putalpha(ImageChops.multiply(bi.getchannel('A'),m)); im.alpha_composite(bi)
    # lamp housing
    lr=r3*0.27
    d=ImageDraw.Draw(im)
    hs=Image.new('L',(W,W),0); ImageDraw.Draw(hs).ellipse((cx-lr,cy-lr,cx+lr,cy+lr),fill=140); hs=hs.filter(ImageFilter.GaussianBlur(S*3))
    blk=Image.new('RGBA',(W,W),(0,0,10,255)); blk.putalpha(ImageChops.offset(hs,int(S*2),int(S*3))); im.alpha_composite(blk)
    im.alpha_composite(disc(lr,(200,205,220),(70,78,110)))
    im.alpha_composite(disc(lr*0.62,(255,255,210),(255,200,60)))
    # lens leans toward beam direction
    ex,ey=cx+ux*lr*0.35,cy+uy*lr*0.35
    d=ImageDraw.Draw(im); d.ellipse((ex-lr*0.28,ey-lr*0.28,ex+lr*0.28,ey+lr*0.28),fill=(255,255,235,255))
    return im.resize((int(D),int(D)),Image.LANCZOS)

def pennant_card(angle,shade,n,W):
    card=fitw(ic('card'),W); Wd,Hd=card.size; c=canvas(Wd,Hd); paste(c,card,0,0)
    S=4; B=Image.new('RGBA',(Wd*S,Hd*S),(0,0,0,0)); d=ImageDraw.Draw(B)
    cx,cy=Wd*0.5*S,Hd*0.40*S; L=0.30*Wd*S; wd=0.13*Wd*S
    a=math.radians(angle); ux,uy=math.sin(a),-math.cos(a); px,py=-uy,ux
    # pennant: base edge centred at (c - u*L*0.55), tip at (c + u*L*0.95)
    bx,by=cx-ux*L*0.55,cy-uy*L*0.55; tx,ty=cx+ux*L*0.95,cy+uy*L*0.95
    tri=[(bx+px*wd,by+py*wd),(bx-px*wd,by-py*wd),(tx,ty)]
    m=Image.new('L',B.size,0); ImageDraw.Draw(m).polygon(tri,fill=255)
    fill=Image.new('RGBA',B.size,(0,0,0,0)); fd=ImageDraw.Draw(fill)
    if shade=='filled': fd.polygon(tri,fill=INDIGO+(255,))
    elif shade=='empty': fd.polygon(tri,fill=(250,248,240,255))
    else:
        fd.polygon(tri,fill=(250,248,240,255))
        nb=7
        for k in range(nb):
            if k%2==0:
                t0=k/nb; t1=(k+1)/nb
                p0=(bx-ux*5*S+ux*(L*1.5)*t0,by-uy*5*S+uy*(L*1.5)*t0)
                p1=(bx-ux*5*S+ux*(L*1.5)*t1,by-uy*5*S+uy*(L*1.5)*t1)
                q=[(p0[0]+px*wd*2,p0[1]+py*wd*2),(p0[0]-px*wd*2,p0[1]-py*wd*2),(p1[0]-px*wd*2,p1[1]-py*wd*2),(p1[0]+px*wd*2,p1[1]+py*wd*2)]
                fd.polygon(q,fill=INDIGO+(255,))
    fill.putalpha(ImageChops.multiply(fill.getchannel('A'),m))
    sh=Image.new('RGBA',B.size,(30,20,10,0)); sm=m.filter(ImageFilter.GaussianBlur(3*S)).point(lambda v:int(v*0.35))
    sh.putalpha(ImageChops.offset(sm,int(3*S),int(4*S))); B.alpha_composite(sh); B.alpha_composite(fill)
    d=ImageDraw.Draw(B); d.polygon(tri,outline=INDIGO+(255,),width=int(0.012*Wd*S))
    # pole knob at base
    kr=0.032*Wd*S; d.ellipse((bx-kr,by-kr,bx+kr,by+kr),fill=GOLD+(255,),outline=(150,110,20,255),width=int(0.004*Wd*S))
    c.alpha_composite(B.resize((Wd,Hd),Image.LANCZOS))
    # dots in rows of five under the flag
    dd=0.115*W; p=0.15*W
    rows=rows_of_five(n); b=ball(dd,CORAL); y0=0.745*Hd if len(rows)==1 else 0.70*Hd
    for i,cnt in enumerate(rows):
        x0=Wd/2-(((cnt-1)*p)/2 if len(rows)==1 else (4*p)/2)
        for j in range(cnt): _dot(c,b,x0+j*p,y0+i*p*0.95,dd)
    return c

def card_pair(top,bot,W):
    card=fitw(ic('card'),W); Wd,Hd=card.size; gap=int(0.05*W)
    c=canvas(Wd,Hd*2+gap)
    for k,n in enumerate((top,bot)):
        t=canvas(Wd,Hd); paste(t,card,0,0)
        db=dot_block(n,0.125*W,0.165*W)
        paste(t,db,(Wd-db.width)/2,(Hd-db.height)/2+0.01*Hd)
        paste(c,t,0,k*(Hd+gap))
    return c

# ---------- Grade 10 additions ----------
def _grad_img(n,c1,c2,mask,axis='diag'):
    yy,xx=np.mgrid[0:n,0:n].astype(float)
    t=np.clip((xx*0.5+yy*0.9)/(n*1.4),0,1)[...,None] if axis=='diag' else np.clip(yy/n,0,1)[...,None]
    a=np.array(c1)*(1-t)+np.array(c2)*t
    a=np.concatenate([a,np.full(t.shape,255.)],-1)
    im=Image.fromarray(a.astype('uint8'),'RGBA'); im.putalpha(mask); return im

def tile_icon(d=200,col1=(70,205,215),col2=(10,120,150)):
    S=3; n=d*S; m=Image.new('L',(n,n),0); r=int(n*0.16)
    ImageDraw.Draw(m).rounded_rectangle((0,0,n-1,n-1),radius=r,fill=255)
    base=_grad_img(n,tuple(int(v*0.55) for v in col2),tuple(int(v*0.75) for v in col2),m)
    pad=int(n*0.07); m2=Image.new('L',(n,n),0)
    ImageDraw.Draw(m2).rounded_rectangle((pad,pad,n-1-pad,n-1-pad),radius=int(r*0.8),fill=255)
    top=_grad_img(n,col1,col2,m2); base.alpha_composite(top)
    hl=Image.new('RGBA',(n,n),(0,0,0,0)); ImageDraw.Draw(hl).rounded_rectangle((pad*1.6,pad*1.6,n*0.72,n*0.36),radius=int(r*0.5),fill=(255,255,255,70))
    hl=hl.filter(ImageFilter.GaussianBlur(n*0.02)); hl.putalpha(ImageChops.multiply(hl.getchannel('A'),m2)); base.alpha_composite(hl)
    return base.resize((d,d),Image.LANCZOS)

def log_icon(w=300,h=150):
    S=3; W,H=w*S,h*S; im=Image.new('RGBA',(W,H),(0,0,0,0))
    yy,xx=np.mgrid[0:H,0:W].astype(float)
    body=Image.new('L',(W,H),0); ImageDraw.Draw(body).rounded_rectangle((int(H*0.28),0,W-1,H-1),radius=int(H*0.1),fill=255)
    t=np.abs((yy/H-0.42))*2; sh=np.clip(1.15-t*0.75,0.45,1.15)[...,None]
    base=np.array([150,92,48])*sh
    # bark streaks
    rng=np.random.RandomState(4); streak=np.zeros((H,))
    for _ in range(14): y=rng.randint(0,H); streak[max(0,y-2*S):y+2*S]=-22
    base=base+streak[:,None,None]
    a=np.concatenate([np.clip(base,0,255),np.full((H,W,1),255.)],-1)
    b=Image.fromarray(a.astype('uint8'),'RGBA'); b.putalpha(body); im.alpha_composite(b)
    d=ImageDraw.Draw(im)
    ew=int(H*0.56)
    d.ellipse((0,0,ew,H-1),fill=(110,66,30,255))
    d.ellipse((ew*0.06,H*0.05,ew*0.94,H*0.95),fill=(232,184,120,255))
    for k,(rr,c) in enumerate([(0.78,(200,146,84)),(0.55,(222,170,104)),(0.32,(196,140,78))]):
        cx,cy=ew/2,H/2; rx,ry=ew/2*rr,H/2*rr*0.97
        d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),outline=c+(255,),width=int(2.2*S))
    d.ellipse((ew/2-H*0.04,H/2-H*0.04,ew/2+H*0.04,H/2+H*0.04),fill=(150,98,50,255))
    return im.resize((w,h),Image.LANCZOS)

def star_icon(d=200,col=(255,205,60)):
    S=3; n=d*S; pts=[]
    for i in range(10):
        r=(n/2*0.96) if i%2==0 else (n/2*0.42); a=math.radians(-90+i*36); pts.append((n/2+r*math.cos(a),n/2*1.04+r*math.sin(a)))
    m=Image.new('L',(n,n),0); ImageDraw.Draw(m).polygon(pts,fill=255)
    m=m.filter(ImageFilter.GaussianBlur(S*1.5)).point(lambda v:255 if v>110 else 0).filter(ImageFilter.GaussianBlur(S*0.8))
    out=_grad_img(n,(255,236,140),(235,150,20),m)
    # inner lighter star
    pts2=[(n/2+(p[0]-n/2)*0.72,n/2*1.04+(p[1]-n/2*1.04)*0.72) for p in pts]
    m2=Image.new('L',(n,n),0); ImageDraw.Draw(m2).polygon(pts2,fill=255); m2=m2.filter(ImageFilter.GaussianBlur(S*3))
    hi=_grad_img(n,(255,248,190),(255,190,50),ImageChops.multiply(m2,m)); out.alpha_composite(hi)
    ol=Image.new('RGBA',(n,n),(0,0,0,0)); ImageDraw.Draw(ol).polygon(pts,outline=(190,110,10,255),width=S*2)
    ol.putalpha(ImageChops.multiply(ol.getchannel('A'),m.point(lambda v:255 if v>20 else 0))); out.alpha_composite(ol)
    return out.resize((d,d),Image.LANCZOS)

def bead_icon(d=200): return ball(d,(30,170,190))
_c['tile']=tile_icon(); _c['log']=log_icon(); _c['star']=star_icon(); _c['bead']=bead_icon(300)

def glyph_block(n,glyph,dd,pitch,per=5):
    rows=rows_of_five(n,per); nr=len(rows); cols=min(per,n)
    m=int(dd*0.12); W=int((cols-1)*pitch+dd+8)+2*m; H=int((nr-1)*pitch+dd+8)+2*m; c=canvas(W,H); b=fitw(glyph,dd)
    for i,cnt in enumerate(rows):
        x0=(W-((cnt-1)*pitch))/2 if nr==1 else (W-((cols-1)*pitch))/2
        for j in range(cnt):
            x=x0+j*pitch; y=dd/2+4+m+i*pitch
            pad=int(dd*0.4); sc=Image.new('L',(b.width+2*pad,b.height+2*pad),0)
            sc.paste(b.getchannel('A').point(lambda v:int(v*0.32)),(pad,pad)); sc=sc.filter(ImageFilter.GaussianBlur(dd*0.07))
            sh=Image.new('RGBA',sc.size,(30,20,10,255)); sh.putalpha(sc)
            c.alpha_composite(sh,(int(round(x-dd/2-pad+dd*0.06)),int(round(y-dd/2-pad+dd*0.09))))
            c.alpha_composite(b,(int(round(x-dd/2)),int(round(y-dd/2))))
    return c

def rocket_img(h=400,shade='filled'):
    """rocket pointing UP, RGBA, size (0.62h x h)"""
    S=3; H=h*S; W=int(H*0.80); im=Image.new('RGBA',(W,H),(0,0,0,0)); cx=W/2
    # flame
    fl=Image.new('RGBA',(W,H),(0,0,0,0)); fd=ImageDraw.Draw(fl)
    fd.polygon([(cx-W*0.12,H*0.80),(cx+W*0.12,H*0.80),(cx,H*0.99)],fill=(255,140,30,255))
    fd.polygon([(cx-W*0.06,H*0.80),(cx+W*0.06,H*0.80),(cx,H*0.92)],fill=(255,225,90,255)); im.alpha_composite(fl)
    # fins
    d=ImageDraw.Draw(im)
    fin=(255,120,60,255); fo=(150,60,20,255)
    for sgn in (-1,1):
        pts=[(cx+sgn*W*0.18,H*0.50),(cx+sgn*W*0.48,H*0.80),(cx+sgn*W*0.18,H*0.76)]
        d.polygon(pts,fill=fin,outline=fo,width=S*2)
    # body
    body=[]
    for i in range(0,101):
        t=i/100; y=H*0.04+t*(H*0.74-H*0.04)
        # ogive profile
        w=W*0.20*(math.sin(min(1,t*1.9)*math.pi/2)**0.8) if t<0.52 else W*0.20
        body.append((cx+w,y))
    pts=body+[(cx+W*0.2,H*0.80),(cx-W*0.2,H*0.80)]+[(2*cx-x,y) for x,y in reversed(body)]
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(pts,fill=255)
    f=Image.new('RGBA',(W,H),(0,0,0,0)); fd=ImageDraw.Draw(f)
    if shade=='filled': fd.rectangle((0,0,W,H),fill=INDIGO+(255,))
    else:
        fd.rectangle((0,0,W,H),fill=(250,248,240,255))
        if shade=='striped':
            k=0; y=H*0.04
            while y<H*0.82:
                if k%2==0: fd.rectangle((0,y,W,y+H*0.085),fill=INDIGO+(255,))
                y+=H*0.085; k+=1
    f.putalpha(ImageChops.multiply(f.getchannel('A'),m)); im.alpha_composite(f)
    d=ImageDraw.Draw(im); d.polygon(pts,outline=INDIGO+(255,),width=int(S*3.2))
    # gold band at tail
    d.rectangle((cx-W*0.2,H*0.74,cx+W*0.2,H*0.80),fill=GOLD+(255,),outline=(150,110,20,255),width=S)
    # gloss
    gl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(gl).ellipse((cx-W*0.15,H*0.22,cx-W*0.07,H*0.52),fill=(255,255,255,70))
    gl=gl.filter(ImageFilter.GaussianBlur(S*3)); gl.putalpha(ImageChops.multiply(gl.getchannel('A'),m)); im.alpha_composite(gl)
    return im.resize((int(W/S),h),Image.LANCZOS)

_ROCK={}
def rocket_card(angle,shade,n,W):
    card=fitw(ic('card'),W); Wd,Hd=card.size; c=canvas(Wd,Hd); paste(c,card,0,0)
    key=(shade,)
    if key not in _ROCK: _ROCK[key]=rocket_img(500,shade)
    r=_ROCK[key]; rk=fith(r,0.43*Wd)
    rot={'up':0,'left':90,'down':180,'right':270}[angle]
    rr=rk.rotate(rot,expand=True,resample=Image.BICUBIC)
    cy=0.29*Hd
    sh=Image.new('L',rr.size,0); sh.paste(rr.getchannel('A').point(lambda v:int(v*0.3)),(0,0))
    pad=12; sh2=Image.new('L',(rr.width+2*pad,rr.height+2*pad),0); sh2.paste(sh,(pad,pad)); sh2=sh2.filter(ImageFilter.GaussianBlur(4))
    blk=Image.new('RGBA',sh2.size,(30,20,10,255)); blk.putalpha(sh2)
    c.alpha_composite(blk,(int(Wd/2-rr.width/2-pad+4),int(cy-rr.height/2-pad+5)))
    c.alpha_composite(rr,(int(Wd/2-rr.width/2),int(cy-rr.height/2)))
    dd=0.075*Wd; p=0.10*Wd
    db=dot_block(n,dd,p,CORAL)
    ytop=0.52*Hd; band=0.88*Hd-ytop
    paste(c,db,(Wd-db.width)/2,ytop+(band-db.height)/2)
    return c

def star_pair(top,bot,W):
    card=fitw(ic('card'),W); Wd,Hd=card.size; gap=int(0.05*W)
    c=canvas(Wd,Hd*2+gap)
    for k,n in enumerate((top,bot)):
        t=canvas(Wd,Hd); paste(t,card,0,0)
        db=glyph_block(n,ic('star'),0.135*W,0.155*W)
        paste(t,db,(Wd-db.width)/2,(Hd-db.height)/2+0.01*Hd)
        paste(c,t,0,k*(Hd+gap))
    return c
