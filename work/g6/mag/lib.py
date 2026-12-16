import numpy as np, math
from PIL import Image, ImageDraw, ImageFilter
S=3
INDIGO=(60,50,106); YEL=(254,213,97)
BADGE={'circle':((254,213,97),(214,150,20)),'square':((40,200,184),(10,110,110)),'triangle':((255,128,50),(170,60,10))}

def _shape_mask(shape,size,S_):
    m=Image.new('L',(size*S_,size*S_),0); d=ImageDraw.Draw(m); n=size*S_; p=n*0.06
    if shape=='circle': d.ellipse((p,p,n-p,n-p),fill=255)
    elif shape=='square': d.rounded_rectangle((p*1.4,p*1.4,n-p*1.4,n-p*1.4),n*0.12,fill=255)
    else:
        d.polygon([(n/2,p*0.8),(n-p*0.6,n-p*1.6),(p*0.6,n-p*1.6)],fill=255)
        m=m.filter(ImageFilter.GaussianBlur(n*0.035)); m=m.point(lambda v:255 if v>128 else 0)
    return m

def badge(shape,size):
    """glossy 3D badge RGBA size x size (final px)"""
    n=size*S; base,dark=BADGE[shape]
    m=_shape_mask(shape,size,S); ma=np.asarray(m).astype(float)/255
    yy,xx=np.mgrid[0:n,0:n].astype(float); u=(xx-n/2)/(n/2); v=(yy-n/2)/(n/2)
    dif=np.clip(1-(u*0.45+v*0.55+0.5)*0.55,0,1)
    col=np.array(dark)[None,None,:]+(np.array(base)-np.array(dark))[None,None,:]*(0.35+0.65*dif[...,None])
    # inner bevel: erode mask for lighter face
    inner=np.asarray(m.filter(ImageFilter.MinFilter(int(n*0.09)//2*2+1)).filter(ImageFilter.GaussianBlur(n*0.02))).astype(float)/255
    col=col*(0.72+0.28*inner[...,None])
    hl=np.exp(-(((u+0.3)/0.35)**2+((v+0.35)/0.18)**2))*0.55*inner
    col=col+hl[...,None]*(255-col)
    out=np.dstack([col.clip(0,255),ma*255]).astype('uint8')
    return Image.fromarray(out,'RGBA').resize((size,size),Image.LANCZOS)

def crate(w,h):
    """top-down 3D crate RGBA w x h final px (plus nothing else)"""
    W,H=int(w*S),int(h*S); im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    r=min(W,H)*0.12
    d.rounded_rectangle((0,0,W-1,H-1),r,fill=(150,90,35,255))           # dark rim / side
    b=min(W,H)*0.07
    d.rounded_rectangle((b*0.5,b*0.4,W-1-b*1.4,H-1-b*1.6),r*0.9,fill=(226,168,92,255))
    c=min(W,H)*0.17
    d.rounded_rectangle((b*1.6,b*1.4,W-1-b*2.5,H-1-b*2.6),r*0.7,fill=(240,190,115,255))
    # tape
    tw=W*0.16; cx=(W-b)/2
    d.rectangle((cx-tw/2,b*0.5,cx+tw/2,H-1-b*1.6),fill=(250,232,170,255))
    d.rectangle((b*0.5,(H-b)/2-tw*0.4,W-1-b*1.4,(H-b)/2+tw*0.4),fill=(250,232,170,255)) if False else None
    d.rounded_rectangle((0,0,W-1,H-1),r,outline=(110,62,22,255),width=max(2,int(S*0.8)))
    # glossy corner light
    hl=Image.new('L',(W,H),0); ImageDraw.Draw(hl).polygon([(b,b),(W*0.55,b),(b,H*0.55)],fill=70)
    hl=hl.filter(ImageFilter.GaussianBlur(S*1.5)); a=np.asarray(im).astype(float); h_=np.asarray(hl)[...,None]/255
    a[...,:3]=a[...,:3]+(255-a[...,:3])*h_*0.5
    return Image.fromarray(a.clip(0,255).astype('uint8'),'RGBA').resize((int(w),int(h)),Image.LANCZOS)

def panel(pw,ph,rows,cols,dx,dy,cw,ch,shape=None,bz=None,border=True,gold=False,pad=40):
    """RGBA of a section: slab + grid + crates + badge. returns (img, (ox,oy)) where panel top-left is at (ox,oy)=pad"""
    W,H=int(pw+2*pad),int(ph+2*pad+14)
    big=Image.new('RGBA',(W*S,H*S),(0,0,0,0))
    sh=Image.new('L',(W*S,H*S),0); ds=ImageDraw.Draw(sh)
    X0,Y0,X1,Y1=pad*S,pad*S,(pad+pw)*S,(pad+ph)*S
    ds.rounded_rectangle((X0+6*S,Y0+18*S,X1+6*S,Y1+20*S),26*S,fill=150)
    sh=sh.filter(ImageFilter.GaussianBlur(10*S))
    big.paste(Image.new('RGBA',big.size,(30,20,10,255)),(0,0),sh)
    d=ImageDraw.Draw(big)
    th=12*S
    bc=(190,140,30,255) if not gold else (220,140,0,255)
    d.rounded_rectangle((X0,Y0+th,X1,Y1+th),24*S,fill=(25,20,55,255))      # slab side
    d.rounded_rectangle((X0,Y0,X1,Y1),24*S,fill=(*YEL,255) if border else (*INDIGO,255))
    bw=7*S
    # gradient top
    g=np.zeros((int(Y1-Y0),int(X1-X0),3)); t=np.linspace(0,1,g.shape[0])[:,None]
    g[...]=(np.array([78,68,140])[None,None,:]*(1-t[...,None])+np.array([52,42,100])[None,None,:]*t[...,None])
    gi=Image.fromarray(g.astype('uint8'),'RGB'); gm=Image.new('L',gi.size,0)
    ImageDraw.Draw(gm).rounded_rectangle((bw,bw,gi.width-1-bw,gi.height-1-bw),18*S,fill=255)
    big.paste(gi,(int(X0),int(Y0)),gm)
    # inner top bevel line
    d.rounded_rectangle((X0+bw,Y0+bw,X1-bw,Y1-bw),18*S,outline=(110,100,175,255),width=2*S)
    m=0.05*pw; bz=bz if bz is not None else 0
    ax,ay=pad+m,pad+m+bz; aw,ah=pw-2*m,ph-2*m-bz
    gw,gh=cols*dx,rows*dy; gx,gy=ax+(aw-gw)/2,ay+(ah-gh)/2
    # grid lines
    L=(150,140,215,255)
    for i in range(cols+1): d.line((int((gx+i*dx)*S),int(gy*S),int((gx+i*dx)*S),int((gy+gh)*S)),fill=L,width=int(1.6*S))
    for j in range(rows+1): d.line((int(gx*S),int((gy+j*dy)*S),int((gx+gw)*S),int((gy+j*dy)*S)),fill=L,width=int(1.6*S))
    big=big.resize((W,H),Image.LANCZOS)
    # crates with shadows
    cr=crate(cw,ch); shl=Image.new('L',(W,H),0); sd=ImageDraw.Draw(shl)
    for j in range(rows):
        for i in range(cols):
            x=gx+i*dx+(dx-cw)/2; y=gy+j*dy+(dy-ch)/2
            sd.rounded_rectangle((x+2,y+3.5,x+cw+2.5,y+ch+3.5),cw*0.12,fill=170)
    shl=shl.filter(ImageFilter.GaussianBlur(1.6))
    big.paste(Image.new('RGBA',(W,H),(10,5,30,255)),(0,0),shl)
    for j in range(rows):
        for i in range(cols):
            x=gx+i*dx+(dx-cw)/2; y=gy+j*dy+(dy-ch)/2
            big.alpha_composite(cr,(int(round(x)),int(round(y))))
    if shape:
        bs=int(min(pw*0.2,bz*0.95 if bz else 60)); b=badge(shape,bs)
        sh2=Image.new('L',(W,H),0); sh2.paste(b.split()[3],(int(pad+pw/2-bs/2+3),int(pad+m*0.5+5)))
        sh2=sh2.filter(ImageFilter.GaussianBlur(4)).point(lambda v:v*0.6)
        big.paste(Image.new('RGBA',(W,H),(10,5,30,255)),(0,0),sh2)
        big.alpha_composite(b,(int(pad+pw/2-bs/2),int(pad+m*0.5)))
    return big

def glow(img,color=(255,190,30),rad=34,strength=0.9,grow=14):
    a=img.split()[3].filter(ImageFilter.MaxFilter(grow*2+1)).filter(ImageFilter.GaussianBlur(rad))
    a=a.point(lambda v:int(min(255,v*strength*1.6)))
    out=Image.new('RGBA',img.size,color+(0,)); out.putalpha(a)
    out.alpha_composite(img); return out

def scene_layout(secs,floor):
    """secs=[(shape,rows,cols,mode)x3]; floor bbox; returns list of dict panel params"""
    fx0,fy0,fx1,fy1=floor; fw=fx1-fx0; fh=fy1-fy0
    gap=0.012*fw; pw=(fw-4*gap)/3; ph=min(fh*0.9,pw*1.08)
    py=fy0+(fh-ph)/2; m=0.05*pw; bz=0.20*pw
    aw,ah=pw-2*m,ph-2*m-bz
    mr=max(s[1] for s in secs); mc=max(s[2] for s in secs)
    p=min(aw/mc,ah/mr)
    out=[]
    for k,(shape,r,c,mode) in enumerate(secs):
        dx=dy=p; cw=ch=p*0.80
        if mode=='wide': dx=aw/c; 
        if mode=='big': dx=aw/c; dy=ah/r; cw=dx*0.80; ch=dy*0.80
        px=fx0+gap+k*(pw+gap)
        out.append(dict(x=px,y=py,pw=pw,ph=ph,rows=r,cols=c,dx=dx,dy=dy,cw=cw,ch=ch,shape=shape,bz=bz))
    return out

def render(p,**kw):
    return panel(p['pw'],p['ph'],p['rows'],p['cols'],p['dx'],p['dy'],p['cw'],p['ch'],p['shape'],p['bz'],**kw)
