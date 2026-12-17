import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
IC='work/g9/ser/icons/'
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
