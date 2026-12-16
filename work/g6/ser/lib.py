import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops
IC='work/g6/ser/icons/'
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
    sh=np.clip(1.15-dist*0.75,0.25,1.0)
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

def jar_marbles(n,jw):
    jar=fitw(ic('jar'),jw); W,H=jar.size
    c=canvas(W,H); paste(c,jar,0,0)
    ix0,ix1=0.09*W,0.91*W; d=(ix1-ix0)/5.0
    mb=fitw(ic('marble'),d*0.97); rows=math.ceil(n/5)
    yb=0.955*H
    for k in range(n):
        r,q=divmod(k,5); cols=min(5,n-r*5) if False else 5
        x=ix0+q*d+d*0.015; y=yb-(r+1)*d*0.97
        paste(c,mb,x,y)
    glass=jar.copy(); al=glass.getchannel('A').point(lambda v:int(v*0.38)); glass.putalpha(al)
    # re-lay glass front over marbles only below the lid
    g2=glass.copy(); 
    mask=Image.new('L',(W,H),0); ImageDraw.Draw(mask).rectangle((0,int(0.26*H),W,H),fill=255)
    g2.putalpha(ImageChops.multiply(g2.getchannel('A'),mask)); c.alpha_composite(g2)
    return c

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

def dotcard(r,cn,W):
    card=fitw(ic('card'),W); Wd,Hd=card.size
    c=canvas(Wd,Hd); paste(c,card,0,0)
    p=0.13*W; dd=0.105*W
    dots_on(c,(0.10*Wd,0.10*Hd,0.90*Wd,0.90*Hd),[cn]*r,p,dd,(232,72,58))
    return c

def badge(shape,n,W):
    im=fitw(ic(shape),W); Wd,Hd=im.size; c=canvas(Wd,Hd); paste(c,im,0,0)
    p=0.15*W; dd=0.125*W; col=(255,252,235)
    R={'circle':{1:[1],7:[2,3,2],11:[3,5,3]},'square':{3:[3],9:[3,3,3],11:[3,5,3]}}
    if shape in R: dots_on(c,(0.12*Wd,0.12*Hd,0.88*Wd,0.88*Hd),R[shape][n],p,dd,col)
    else:
        rows={5:[2,3],10:[1,2,3,4],11:[1,2,3,5]}[n]; nr=len(rows)
        b=ball(dd,col); sp=0.165*Hd; cy=(0.58 if nr==2 else 0.60)*Hd
        for i,cnt in enumerate(rows):
            y=cy+(i-(nr-1)/2)*sp
            for j in range(cnt): _dot(c,b,Wd/2+(j-(cnt-1)/2)*p,y,dd)
    return c

def arrow_card(direction,n,W):
    card=fitw(ic('card'),W); Wd,Hd=card.size; c=canvas(Wd,Hd); paste(c,card,0,0)
    ar=ic('arrow'); ar=ar.rotate({'up':0,'left':90,'down':180,'right':270}[direction],expand=True,resample=Image.BICUBIC)
    box=0.46*Hd; s=box/max(ar.size); ar=ar.resize((round(ar.width*s),round(ar.height*s)),Image.LANCZOS)
    # shadow of arrow
    sh=Image.new('RGBA',ar.size,(0,0,0,0)); sh.putalpha(ar.getchannel('A').point(lambda v:int(v*0.25)).filter(ImageFilter.GaussianBlur(3)))
    cx,cy=Wd/2,0.40*Hd
    c.alpha_composite(sh,(int(cx-ar.width/2+3),int(cy-ar.height/2+4))); c.alpha_composite(ar,(int(cx-ar.width/2),int(cy-ar.height/2)))
    p=0.125*W; dd=0.095*W
    dots_on(c,(0.10*Wd,0.70*Hd,0.90*Wd,0.88*Hd),[n],p,dd,(60,50,106))
    return c

def gauge(angle,D):
    S=4; W=int(D*S); H=int(D*1.2*S); im=Image.new('RGBA',(W,H),(0,0,0,0)); R=W/2*0.98; cx=W/2; cy=W/2
    yy,xx=np.mgrid[0:H,0:W].astype(float)
    # foot
    foot=Image.new('L',(W,H),0); fd=ImageDraw.Draw(foot)
    fd.polygon([(cx-0.30*W,H*0.96),(cx+0.30*W,H*0.96),(cx+0.20*W,cy+R*0.80),(cx-0.20*W,cy+R*0.80)],fill=255)
    fd.rounded_rectangle((cx-0.34*W,H*0.93,cx+0.34*W,H*0.995),radius=int(0.03*W),fill=255)
    t=np.clip((xx-(cx-0.34*W))/(0.68*W),0,1)
    brass=np.stack([np.clip(250-90*t,0,255),np.clip(205-85*t,0,255),np.clip(110-70*t,0,255),np.full(t.shape,255.)],-1)
    fl=Image.fromarray(brass.astype('uint8'),'RGBA'); fl.putalpha(foot); im.alpha_composite(fl)
    # ring
    ring=Image.new('L',(W,H),0); ImageDraw.Draw(ring).ellipse((cx-R,cy-R,cx+R,cy+R),fill=255)
    t=np.clip(((xx-cx)*0.7+(yy-cy)*0.7)/(2*R)+0.5,0,1)
    brass=np.stack([255-100*t,215-95*t,120-80*t,np.full(t.shape,255.)],-1)
    rg=Image.fromarray(np.clip(brass,0,255).astype('uint8'),'RGBA'); rg.putalpha(ring); im.alpha_composite(rg)
    # inner bezel
    r2=R*0.86; ring2=Image.new('L',(W,H),0); ImageDraw.Draw(ring2).ellipse((cx-r2,cy-r2,cx+r2,cy+r2),fill=255)
    t2=np.clip(((xx-cx)*-0.7+(yy-cy)*-0.7)/(2*r2)+0.5,0,1)
    b2=np.stack([235-90*t2,190-85*t2,95-70*t2,np.full(t2.shape,255.)],-1)
    r2i=Image.fromarray(np.clip(b2,0,255).astype('uint8'),'RGBA'); r2i.putalpha(ring2); im.alpha_composite(r2i)
    # face
    r3=R*0.78; face=Image.new('L',(W,H),0); ImageDraw.Draw(face).ellipse((cx-r3,cy-r3,cx+r3,cy+r3),fill=255)
    rr=np.hypot(xx-cx,yy-cy)/r3; fc=np.stack([255-25*rr**2,246-30*rr**2,215-45*rr**2,np.full(rr.shape,255.)],-1)
    fi=Image.fromarray(np.clip(fc,0,255).astype('uint8'),'RGBA'); fi.putalpha(face); im.alpha_composite(fi)
    d=ImageDraw.Draw(im)
    for k in range(8):
        a=math.radians(k*45); 
        if k==0: continue
        rr0,rr1=(0.60,0.72) if k%2==0 else (0.64,0.72)
        w=int(0.028*W) if k%2==0 else int(0.018*W)
        d.line((cx+r3*rr0*math.sin(a),cy-r3*rr0*math.cos(a),cx+r3*rr1*math.sin(a),cy-r3*rr1*math.cos(a)),fill=(110,80,40,255),width=w)
    # north marker: indigo triangle at top
    d.polygon([(cx,cy-r3*0.90),(cx-0.045*W,cy-r3*0.66),(cx+0.045*W,cy-r3*0.66)],fill=(60,50,106,255))
    # needle
    a=math.radians(angle); ux,uy=math.sin(a),-math.cos(a); px,py=-uy,ux
    tip=r3*0.76; tail=r3*0.52; hw=r3*0.19
    P=lambda l,s:(cx+ux*l+px*s,cy+uy*l+py*s)
    shd=Image.new('L',(W,H),0); sd=ImageDraw.Draw(shd)
    sd.polygon([P(tip,0),P(0,hw),P(-tail,0),P(0,-hw)],fill=130); shd=shd.filter(ImageFilter.GaussianBlur(0.012*W))
    shd=ImageChops.offset(shd,int(0.012*W),int(0.018*W))
    blk=Image.new('RGBA',(W,H),(60,40,10,255)); blk.putalpha(shd); im.alpha_composite(blk)
    d=ImageDraw.Draw(im)
    d.polygon([P(tip,0),P(0,hw),P(0,0)],fill=(236,62,48,255)); d.polygon([P(tip,0),P(0,-hw),P(0,0)],fill=(190,35,30,255))
    d.polygon([P(-tail,0),P(0,hw),P(0,0)],fill=(245,240,230,255)); d.polygon([P(-tail,0),P(0,-hw),P(0,0)],fill=(200,195,185,255))
    d.polygon([P(tip,0),P(0,hw),P(-tail,0),P(0,-hw)],outline=(90,40,30,255),width=max(1,int(0.006*W)))
    pr=0.045*W; d.ellipse((cx-pr,cy-pr,cx+pr,cy+pr),fill=(235,190,70,255),outline=(120,80,20,255),width=int(0.007*W))
    d.ellipse((cx-pr*0.5,cy-pr*0.6,cx-pr*0.1,cy-pr*0.2),fill=(255,250,220,255))
    # glass highlight
    hl=Image.new('RGBA',(W,H),(0,0,0,0)); hd=ImageDraw.Draw(hl)
    hd.pieslice((cx-r3*0.95,cy-r3*0.95,cx+r3*0.95,cy+r3*0.95),200,255,fill=(255,255,255,70))
    mk=Image.new('L',(W,H),0); ImageDraw.Draw(mk).ellipse((cx-r3,cy-r3,cx+r3,cy+r3),fill=255)
    hl.putalpha(ImageChops.multiply(hl.getchannel('A'),mk)); im.alpha_composite(hl)
    return im.resize((int(D),int(D*1.2)),Image.LANCZOS)

def wood(w,h,base=(176,112,62),seed=1):
    rng=np.random.RandomState(seed); n=rng.rand(h,1)*np.ones((1,w)); n=np.asarray(Image.fromarray((n*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))).astype(float)/255
    n2=np.asarray(Image.fromarray((rng.rand(h,w)*255).astype('uint8')).resize((max(2,w//30),h)).resize((w,h),Image.BICUBIC)).astype(float)/255
    v=0.88+0.18*n+0.12*n2
    return np.stack([base[0]*v,base[1]*v,base[2]*v],-1).clip(0,255)

def shelf_unit(top,bot,s=1.0):
    jw=34*s; jh=jw*663/423; gap=2*s
    cw=5*jw+4*gap; ch=4*jh+3*gap
    pad=12*s; wall=10*s
    W=cw+2*pad+2*wall; H=2*ch+2*pad*2+3*wall
    W,H=int(W),int(H); c=canvas(W+8,H+8)
    wd=wood(W,H); bevel=Image.fromarray(np.dstack([wd,np.full((H,W),255.)]).astype('uint8'),'RGBA')
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).rounded_rectangle((0,0,W-1,H-1),radius=int(8*s),fill=255); bevel.putalpha(m)
    paste(c,bevel,0,0)
    d=ImageDraw.Draw(c)
    jar=tint_img(fitw(ic('jar'),jw),(255,176,30),0.62,0.27)
    comp=[]
    for k,cnt in enumerate((top,bot)):
        x0=int(wall); y0=int(wall+k*(ch+2*pad+wall)); x1=int(W-wall); y1=int(y0+ch+2*pad)
        # recessed back
        back=np.zeros((y1-y0,x1-x0,4)); yy=np.linspace(0,1,y1-y0)[:,None]
        back[...,0]=236-60*yy**2; back[...,1]=214-70*yy**2; back[...,2]=168-70*yy**2; back[...,3]=255
        bi=Image.fromarray(back.astype('uint8'),'RGBA')
        # inner top shadow
        sh=Image.new('L',bi.size,0); ImageDraw.Draw(sh).rectangle((0,0,bi.width,int(10*s)),fill=110); sh=sh.filter(ImageFilter.GaussianBlur(5*s))
        blk=Image.new('RGBA',bi.size,(60,30,10,255)); blk.putalpha(sh); bi.alpha_composite(blk)
        paste(c,bi,x0,y0)
        # shelf board at the bottom of compartment
        for r in range(math.ceil(cnt/5)):
            for q in range(5):
                if r*5+q>=cnt: break
                x=x0+pad+q*(jw+gap); y=y1-pad-jh-r*(jh+gap)
                jsh=Image.new('L',jar.size,0); jsh.paste(jar.getchannel('A').point(lambda v:int(v*0.35)),(0,0)); jsh=jsh.filter(ImageFilter.GaussianBlur(2*s))
                b=Image.new('RGBA',jar.size,(50,25,5,255)); b.putalpha(jsh); c.alpha_composite(b,(int(x+2*s),int(y+2*s)))
                paste(c,jar,x,y)
    return c.crop(c.getbbox())

def shadow_img(size,k=1.0):
    pass
