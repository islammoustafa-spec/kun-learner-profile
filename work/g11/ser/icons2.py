import sys
sys.path.insert(0,'work/g11/ser')
from lib import *
from lib import _dot, _grad_img
import numpy as np

def _shade_mask(m,c1,c2,lx=-0.35,ly=-0.5,vig=0.0):
    W,H=m.size; yy,xx=np.mgrid[0:H,0:W].astype(float)
    t=np.clip(((xx/W-0.5)*0.5+(yy/H-0.5)*0.9)+0.5,0,1)[...,None]
    a=np.array(c1,float)*(1-t)+np.array(c2,float)*t
    a=np.concatenate([a,np.full((H,W,1),255.)],-1)
    im=Image.fromarray(np.clip(a,0,255).astype('uint8'),'RGBA'); im.putalpha(m); return im

def sandbag_icon(w=300,h=190):
    S=3; W,H=w*S,h*S
    yy,xx=np.mgrid[0:H,0:W].astype(float)
    # body: squarish bag, bulging
    u=(xx-W/2)/(W/2*0.97); v=(yy-H*0.62)/(H*0.37)
    body=((np.abs(u)**3.2+np.abs(v)**3.0)<=1)
    # neck: gathered top, flaring out into a frill
    ny=(yy-H*0.04)/(H*0.30); nx=(xx-W/2)/(W*0.13)
    neck=(ny>=0)&(ny<=1)&(np.abs(nx)<=1.0+0.9*(1-ny)**3+0.1*ny)
    m=(body|neck).astype(float)
    mask=Image.fromarray((m*255).astype('uint8'),'L').filter(ImageFilter.GaussianBlur(S*1.2))
    d=np.clip(1.0-(u**2*0.35+(v+0.45)**2*0.7),0.0,1.0)
    base=np.array([214,182,124]); sh=(0.70+0.45*d)[...,None]
    col=np.clip(base*sh,0,255)
    wv=((np.sin(xx/(S*1.6))*np.sin(yy/(S*1.6)))*6)[...,None]; col=np.clip(col+wv,0,255)
    a=np.concatenate([col,np.full((H,W,1),255.)],-1)
    im=Image.fromarray(a.astype('uint8'),'RGBA'); im.putalpha(mask)
    dr=ImageDraw.Draw(im)
    # rope tie around the neck
    ty=int(H*0.30)
    for k in range(3):
        dr.arc((W*0.30,ty-H*0.03+k*S*5,W*0.70,ty+H*0.07+k*S*5),0,180,fill=(120,80,40,255),width=S*4)
    dr.ellipse((W*0.47,ty+H*0.02,W*0.53,ty+H*0.12),fill=(120,80,40,255))
    # seams and wrinkles on the body
    dr.line([(W*0.12,H*0.62),(W*0.88,H*0.62)],fill=(150,112,64,160),width=S*2)
    for x0 in (0.25,0.5,0.75):
        dr.line([(W*x0,H*0.40),(W*(x0+0.02),H*0.55)],fill=(150,110,60,110),width=S*2)
    ol=mask.filter(ImageFilter.MaxFilter(S*2+1)); edge=ImageChops.subtract(ol,mask)
    ed=Image.new('RGBA',(W,H),(110,78,40,255)); ed.putalpha(edge.point(lambda v:min(255,v*2)))
    out=Image.new('RGBA',(W,H),(0,0,0,0)); out.alpha_composite(ed); out.alpha_composite(im)
    return out.resize((w,h),Image.LANCZOS)

def brick_icon(w=300,h=140):
    S=3; W,H=w*S,h*S
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).rounded_rectangle((0,0,W-1,H-1),radius=int(H*0.12),fill=255)
    base=_shade_mask(m,(176,70,45),(120,40,28))
    # top bevel highlight
    hl=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(hl)
    d.rounded_rectangle((W*0.03,H*0.06,W*0.97,H*0.34),radius=int(H*0.1),fill=(255,190,150,90))
    hl=hl.filter(ImageFilter.GaussianBlur(S*3)); hl.putalpha(ImageChops.multiply(hl.getchannel('A'),m)); base.alpha_composite(hl)
    # speckle
    rng=np.random.RandomState(5); a=np.asarray(base).astype(float)
    n=rng.randn(H,W)*7; 
    for k in range(3): a[...,k]=np.clip(a[...,k]+n,0,255)
    base=Image.fromarray(a.astype('uint8'),'RGBA')
    # bottom shade
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).rounded_rectangle((0,H*0.78,W,H),radius=int(H*0.1),fill=(60,15,10,110)); sh=sh.filter(ImageFilter.GaussianBlur(S*3)); sh.putalpha(ImageChops.multiply(sh.getchannel('A'),m)); base.alpha_composite(sh)
    ImageDraw.Draw(base).rounded_rectangle((S,S,W-1-S,H-1-S),radius=int(H*0.12),outline=(80,25,15,255),width=S*3)
    return base.resize((w,h),Image.LANCZOS)

def bucket_icon(w=300,h=300,col1=(255,160,50),col2=(215,95,20)):
    S=3; W,H=w*S,h*S; im=Image.new('RGBA',(W,H),(0,0,0,0)); cx=W/2
    ty=H*0.24; by=H*0.97; tw=W*0.46; bw=W*0.33
    # handle
    hd=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(hd)
    d.arc((cx-tw*0.95,H*0.02,cx+tw*0.95,H*0.78),180,360,fill=(120,125,140,255),width=S*7)
    im.alpha_composite(hd)
    # body
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon([(cx-tw,ty),(cx+tw,ty),(cx+bw,by-H*0.03),(cx-bw,by-H*0.03)],fill=255)
    ImageDraw.Draw(m).ellipse((cx-bw,by-H*0.07,cx+bw,by+H*0.01),fill=255)
    yy,xx=np.mgrid[0:H,0:W].astype(float)
    t=np.clip((xx-(cx-tw))/(2*tw),0,1)
    sh=(0.62+0.55*np.sin(np.clip(t*1.15+0.05,0,1)*math.pi*0.9+0.0))
    sh=np.clip(sh,0.55,1.2)[...,None]
    c=np.array(col1)*sh*0.55+np.array(col2)*(2-sh)*0.0+np.array(col2)*0.0
    c=np.array(col1)[None,None,:]*(sh)+0
    c=np.clip(c,0,255)
    a=np.concatenate([c,np.full((H,W,1),255.)],-1); body=Image.fromarray(a.astype('uint8'),'RGBA'); body.putalpha(m)
    im.alpha_composite(body)
    d=ImageDraw.Draw(im)
    # band ribs
    for yf in (0.5,0.72):
        y=H*yf; k=(y-ty)/(by-ty); half=tw+(bw-tw)*k
        d.line([(cx-half,y),(cx+half,y)],fill=(170,70,10,170),width=S*3)
    # top ellipse rim
    d.ellipse((cx-tw,ty-H*0.05,cx+tw,ty+H*0.05),fill=(80,40,10,255))
    d.ellipse((cx-tw*0.93,ty-H*0.035,cx+tw*0.93,ty+H*0.04),fill=(60,28,8,255))
    d.arc((cx-tw,ty-H*0.05,cx+tw,ty+H*0.05),0,360,fill=(255,215,150,255),width=S*3)
    # glint
    gl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(gl).polygon([(cx-tw*0.78,ty+H*0.05),(cx-tw*0.55,ty+H*0.05),(cx-bw*0.55,by-H*0.1),(cx-bw*0.8,by-H*0.1)],fill=(255,255,255,70))
    gl=gl.filter(ImageFilter.GaussianBlur(S*4)); gl.putalpha(ImageChops.multiply(gl.getchannel('A'),m)); im.alpha_composite(gl)
    d=ImageDraw.Draw(im); d.polygon([(cx-tw,ty),(cx-bw,by-H*0.03)],outline=None)
    return im.resize((w,h),Image.LANCZOS)

def bar_img(n,uw,uh,gap=3):
    """bar of n unit blocks, stacked, bottom aligned"""
    W=int(uw); H=int(n*uh+(n-1)*gap)
    c=canvas(W,H); b=_BLK(uw,uh)
    for i in range(n): paste(c,b,0,H-uh-i*(uh+gap))
    return c
_BC={}
def _BLK(uw,uh):
    k=(int(uw),int(uh))
    if k in _BC: return _BC[k]
    S=3; W,H=int(uw*S),int(uh*S)
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).rounded_rectangle((0,0,W-1,H-1),radius=int(H*0.2),fill=255)
    base=_shade_mask(m,(255,200,70),(225,130,20))
    hl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(hl).rounded_rectangle((W*0.06,H*0.1,W*0.94,H*0.42),radius=int(H*0.15),fill=(255,255,220,110))
    hl=hl.filter(ImageFilter.GaussianBlur(S*1.5)); hl.putalpha(ImageChops.multiply(hl.getchannel('A'),m)); base.alpha_composite(hl)
    ImageDraw.Draw(base).rounded_rectangle((S,S,W-1-S,H-1-S),radius=int(H*0.2),outline=(150,80,10,255),width=S*2)
    _BC[k]=base.resize(k,Image.LANCZOS); return _BC[k]

def jar_group(n,dd,pitch,col=(30,170,190)):
    rows=rows_of_five(n); nr=len(rows); cols=min(5,n)
    pad=dd*0.34
    iw=(cols-1)*pitch+dd; ih=(nr-1)*pitch+dd
    W=int(iw+2*pad); lidh=int(dd*0.34); neck=int(dd*0.22); H=int(ih+2*pad+lidh+neck)
    S=3; J=Image.new('RGBA',(W*S,H*S),(0,0,0,0)); d=ImageDraw.Draw(J)
    body=(0,(lidh+neck)*S,W*S-1,H*S-1)
    d.rounded_rectangle(body,radius=int(pad*S*0.9),fill=(215,235,240,85),outline=(250,255,255,230),width=S*3)
    # neck narrower
    nw=int(W*0.80)
    d.rectangle((((W-nw)//2)*S,lidh*S,((W+nw)//2)*S,(lidh+neck+pad*0.5)*S),fill=(215,235,240,85),outline=(250,255,255,230),width=S*3)
    # lid
    d.rounded_rectangle((((W-nw)//2-int(dd*0.05))*S,0,((W+nw)//2+int(dd*0.05))*S,lidh*S+S*3),radius=S*6,fill=(200,50,60,255),outline=(120,20,30,255),width=S*3)
    J=J.resize((W,H),Image.LANCZOS)
    c=canvas(W,H)
    # back glass
    c.alpha_composite(J)
    b=ball(dd,col)
    for i,cnt in enumerate(rows):
        x0=(W-((cnt-1)*pitch))/2 if nr==1 else (W-((cols-1)*pitch))/2
        for j in range(cnt):
            _dot(c,b,x0+j*pitch,lidh+neck+pad+dd/2+i*pitch,dd)
    # glass highlight
    hl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(hl).rounded_rectangle((W*0.02,(lidh+neck)+pad*0.6,W*0.045,H-pad*0.8),radius=int(W*0.03),fill=(255,255,255,120))
    hl=hl.filter(ImageFilter.GaussianBlur(2)); c.alpha_composite(hl)
    return c

def arrow_img(h=500,shade='filled'):
    """arrow pointing UP, RGBA"""
    S=3; H=h*S; W=int(H*0.78); cx=W/2
    pts=[(cx,0),(W*0.98,H*0.46),(cx+W*0.26,H*0.46),(cx+W*0.26,H*0.99),(cx-W*0.26,H*0.99),(cx-W*0.26,H*0.46),(W*0.02,H*0.46)]
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).polygon(pts,fill=255)
    f=Image.new('RGBA',(W,H),(0,0,0,0)); fd=ImageDraw.Draw(f)
    if shade=='filled': fd.rectangle((0,0,W,H),fill=INDIGO+(255,))
    else:
        fd.rectangle((0,0,W,H),fill=(250,248,240,255))
        if shade=='striped':
            y=0;k=0
            while y<H:
                if k%2==0: fd.rectangle((0,y,W,y+H*0.085),fill=INDIGO+(255,))
                y+=H*0.085;k+=1
        elif shade=='dotted':
            r=H*0.05
            for iy in range(8):
                for ix in range(7):
                    x=W*0.08+ix*W*0.15+(W*0.075 if iy%2 else 0); y=H*0.07+iy*H*0.125
                    fd.ellipse((x-r,y-r,x+r,y+r),fill=INDIGO+(255,))
    f.putalpha(ImageChops.multiply(f.getchannel('A'),m))
    im=Image.new('RGBA',(W,H),(0,0,0,0)); im.alpha_composite(f)
    ImageDraw.Draw(im).polygon(pts,outline=INDIGO+(255,),width=int(S*8))
    gl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(gl).polygon([(cx-W*0.2,H*0.52),(cx-W*0.12,H*0.52),(cx-W*0.12,H*0.9),(cx-W*0.2,H*0.9)],fill=(255,255,255,60))
    gl=gl.filter(ImageFilter.GaussianBlur(S*3)); gl.putalpha(ImageChops.multiply(gl.getchannel('A'),m)); im.alpha_composite(gl)
    return im.resize((W//S,h),Image.LANCZOS)

_AR={}
def arrow_card(angle,shade,n,W):
    card=fitw(ic('card'),W); Wd,Hd=card.size; c=canvas(Wd,Hd); paste(c,card,0,0)
    if shade not in _AR: _AR[shade]=arrow_img(500,shade)
    r=fith(_AR[shade],0.38*Wd)
    rr=r.rotate(-angle,expand=True,resample=Image.BICUBIC)
    cy=0.30*Hd
    sh=Image.new('L',(rr.width+24,rr.height+24),0); sh.paste(rr.getchannel('A').point(lambda v:int(v*0.3)),(12,12)); sh=sh.filter(ImageFilter.GaussianBlur(4))
    blk=Image.new('RGBA',sh.size,(30,20,10,255)); blk.putalpha(sh)
    c.alpha_composite(blk,(int(Wd/2-rr.width/2-12+4),int(cy-rr.height/2-12+5)))
    c.alpha_composite(rr,(int(Wd/2-rr.width/2),int(cy-rr.height/2)))
    dd=0.075*Wd; p=0.10*Wd
    db=dot_block(n,dd,p,CORAL)
    ytop=0.52*Hd; band=0.90*Hd-ytop
    paste(c,db,(Wd-db.width)/2,ytop+(band-db.height)/2)
    return c

def sheet(items,path,bg=(150,170,190)):
    W=sum(i.width+10 for i in items); H=max(i.height for i in items)
    c=Image.new('RGBA',(W,H),bg+(255,)); x=0
    for i in items: c.alpha_composite(i,(x,0)); x+=i.width+10
    c.convert('RGB').save(path)
