import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g11/con_')
from h import *
import random, math
# ---------- recolour helpers
def swap_rb(o):
    a=np.asarray(o).copy(); a[...,[0,2]]=a[...,[2,0]]; return Image.fromarray(a,'RGBA')
def hue_pink_to_clay(o,col=(190,110,60)):
    """recolour pink/salmon pixels (soap) to clay brown, keep glass"""
    a=np.asarray(o).astype(float); r,g,b,al=a[...,0],a[...,1],a[...,2],a[...,3]
    m=(r>g+25)&(r>b+10)&(al>0)
    m[:425]=False
    l=(0.3*r+0.59*g+0.11*b)/180
    for i,c in enumerate(col): a[...,i]=np.where(m,np.clip(c*(0.45+0.55*l),0,255),a[...,i])
    return Image.fromarray(a.astype('uint8'),'RGBA')
# ---------- primitive: glass jar with sealed lid and wool
def wool(w,h,base,rust,seed=1):
    rnd=random.Random(seed); ss=3
    im=Image.new('RGBA',(w*ss,h*ss),(0,0,0,0)); d=ImageDraw.Draw(im)
    cx,cy=w*ss/2,h*ss/2
    # base blob
    d.ellipse((cx-w*ss*0.46,cy-h*ss*0.46,cx+w*ss*0.46,cy+h*ss*0.46),fill=tuple(int(c*0.85) for c in base)+(255,))
    for i in range(520):
        ang=rnd.uniform(0,6.28); r=rnd.uniform(0,0.46)**0.8
        x=cx+math.cos(ang)*r*w*ss*1.0; y=cy+math.sin(ang)*r*h*ss*1.0
        L=rnd.uniform(0.08,0.22)*w*ss; a2=rnd.uniform(0,6.28)
        sh=rnd.uniform(0.55,1.25)
        col=tuple(min(255,int(c*sh)) for c in base)
        d.line((x,y,x+math.cos(a2)*L,y+math.sin(a2)*L),fill=col+(255,),width=ss*2)
    return im.resize((w,h),Image.LANCZOS)
def jar(h=240,rustc=False,seed=3,ss=3):
    w=int(h*0.62); S=ss
    W_,H_=w*S,h*S
    im=Image.new('RGBA',(W_,H_),(0,0,0,0)); d=ImageDraw.Draw(im)
    lid_h=int(H_*0.13); body_top=lid_h-2*S; neck=int(W_*0.06)
    # body glass
    d.rounded_rectangle((0,body_top+int(H_*0.05),W_-1,H_-1),int(W_*0.16),fill=(215,232,240,255))
    d.rounded_rectangle((int(W_*0.05),body_top,W_-1-int(W_*0.05),body_top+int(H_*0.12)),int(W_*0.05),fill=(215,232,240,255))
    inner=(int(W_*0.05),body_top+int(H_*0.12),W_-1-int(W_*0.05),H_-1-int(W_*0.05))
    im2=im.resize((w,h),Image.LANCZOS)
    # wool inside
    base=(150,95,55) if rustc else (200,205,215)
    ww=int(w*0.80); wh=int(h*0.52)
    wl=wool(ww,wh,base,rustc,seed)
    if rustc:
        # rusty: add orange speckle
        a=np.asarray(wl).astype(float); rnd=np.random.RandomState(seed)
        n=rnd.rand(*a.shape[:2]); a[...,0]*=1.0+0.55*(n>0.6); a[...,1]*=1.0+0.1*(n>0.6)
        wl=Image.fromarray(np.clip(a,0,255).astype('uint8'),'RGBA')
    im2.paste(wl,((w-ww)//2,h-wh-int(h*0.045)),wl)
    # glass sheen overlay: left highlight and right shade
    g=Image.new('RGBA',(w,h),(0,0,0,0)); gd=ImageDraw.Draw(g)
    gd.rounded_rectangle((int(w*0.10),int(h*0.20),int(w*0.18),int(h*0.88)),5,fill=(255,255,255,170))
    gd.rounded_rectangle((int(w*0.82),int(h*0.24),int(w*0.88),int(h*0.84)),4,fill=(255,255,255,90))
    gd.rounded_rectangle((0,int(h*0.17),w-1,h-1),int(w*0.16),outline=(120,160,180,255),width=2)
    g=g.filter(ImageFilter.GaussianBlur(0.6))
    body_mask=Image.new('L',(w,h),0); ImageDraw.Draw(body_mask).rounded_rectangle((0,int(h*0.11),w-1,h-1),int(w*0.16),fill=255)
    # body tint (glass) behind wool already; mix
    base_glass=Image.new('RGBA',(w,h),(0,0,0,0)); bg=ImageDraw.Draw(base_glass)
    bg.rounded_rectangle((0,int(h*0.11),w-1,h-1),int(w*0.16),fill=(205,225,235,255))
    out=base_glass.copy()
    out.alpha_composite(Image.composite(im2,Image.new('RGBA',(w,h)),Image.new('L',(w,h),255)).crop((0,0,w,h)),(0,0)) if False else None
    out=Image.alpha_composite(base_glass,im2.crop((0,0,w,h)) if False else Image.new('RGBA',(w,h)))
    out.paste(wl,((w-ww)//2,h-wh-int(h*0.045)),wl)
    out.alpha_composite(g)
    # metal lid
    lh=int(h*0.14); ld=ImageDraw.Draw(out)
    lid=Image.new('RGBA',(w,lh),(0,0,0,0)); 
    yy=np.linspace(0,1,lh)[:,None]; 
    arr=np.zeros((lh,w,3)); 
    for c,(l,dk) in enumerate(((235,120),(225,125),(205,135))): arr[...,c]=l*(1-yy)*0.7+dk*yy*0.7+ (np.abs(np.linspace(-1,1,w))[None,:]**2)*-30+60
    lidim=Image.fromarray(np.clip(arr,0,255).astype('uint8'),'RGB').convert('RGBA')
    lm=Image.new('L',(w,lh),0); ImageDraw.Draw(lm).rounded_rectangle((int(w*0.02),0,w-1-int(w*0.02),lh-1),int(lh*0.3),fill=255)
    out.paste(lidim,(0,0),lm)
    ld.line((int(w*0.04),int(lh*0.35),w-int(w*0.04),int(lh*0.35)),fill=(255,255,255,170),width=2)
    ld.rounded_rectangle((int(w*0.02),0,w-1-int(w*0.02),lh-1),int(lh*0.3),outline=(90,95,110,255),width=2)
    return out
def bottle(h=250,juice=(245,150,20),level=0.78,ss=3,cap=(40,70,170)):
    w=int(h*0.36); S=ss; W_,H_=w*S,h*S
    mask=Image.new('L',(W_,H_),0); md=ImageDraw.Draw(mask)
    neck_w=int(W_*0.34); body_top=int(H_*0.30)
    md.rounded_rectangle(((W_-neck_w)//2,int(H_*0.09),(W_+neck_w)//2,body_top+int(H_*0.05)),int(neck_w*0.25),fill=255)
    md.rounded_rectangle((0,body_top-int(H_*0.02),W_-1,H_-1),int(W_*0.28),fill=255)
    # shoulder smoothing
    md.polygon([((W_-neck_w)//2,int(H_*0.2)),((W_+neck_w)//2,int(H_*0.2)),(W_-int(W_*0.08),body_top+int(H_*0.04)),(int(W_*0.08),body_top+int(H_*0.04))],fill=255)
    mask=mask.filter(ImageFilter.GaussianBlur(3)).point(lambda v:255 if v>110 else 0).filter(ImageFilter.GaussianBlur(1.2))
    a=np.asarray(mask).astype(float)/255
    yy,xx=np.mgrid[0:H_,0:W_]; xn=(xx/W_-0.5)*2
    top_j=int(H_*(1-level*0.70)) if False else int(body_top+(H_-body_top)*(1-level)+H_*0.02)
    img=np.zeros((H_,W_,4)); inj=yy>=top_j
    shade=0.62+0.55*(1-np.abs(xn)**1.8)
    for i,c in enumerate(juice): img[...,i]=np.where(inj,c*shade,0)
    glass=(208,228,238)
    for i,c in enumerate(glass): img[...,i]=np.where(inj,img[...,i],c*(0.8+0.2*(1-np.abs(xn))))
    # meniscus
    men=(np.abs(yy-top_j)<4*S)
    for i,c in enumerate((255,230,150)): img[...,i]=np.where(men,c,img[...,i])
    img[...,3]=a*255
    im=Image.fromarray(np.clip(img,0,255).astype('uint8'),'RGBA')
    # glass alpha: empty part translucent
    al=np.asarray(im.getchannel('A')).astype(float); al=np.where(inj,al,al*0.55); im.putalpha(Image.fromarray(al.astype('uint8')))
    d=ImageDraw.Draw(im)
    d.rounded_rectangle((int(W_*0.14),int(H_*0.40),int(W_*0.24),int(H_*0.90)),int(W_*0.04),fill=(255,255,255,175))
    d.rounded_rectangle((int(W_*0.78),int(H_*0.45),int(W_*0.84),int(H_*0.85)),int(W_*0.03),fill=(255,255,255,90))
    # cap
    cw=int(neck_w*1.18); ch=int(H_*0.085); cx0=(W_-cw)//2
    d.rounded_rectangle((cx0,int(H_*0.03),cx0+cw,int(H_*0.03)+ch),int(ch*0.35),fill=cap+(255,),outline=tuple(int(c*0.55) for c in cap)+(255,),width=S)
    d.rounded_rectangle((cx0+S*3,int(H_*0.03)+S*2,cx0+int(cw*0.4),int(H_*0.03)+ch//2),S*2,fill=tuple(min(255,c+70) for c in cap)+(255,))
    return im.resize((w,h),Image.LANCZOS)
def bowl(w=300,juice=(245,150,20),fill=0.55,ss=3):
    S=ss; W_=w*S; Hh=int(W_*0.55)
    im=Image.new('RGBA',(W_,Hh),(0,0,0,0)); d=ImageDraw.Draw(im)
    rim_h=int(W_*0.26)  # ellipse height of rim
    # body: lower half-ellipse
    body_h=int(W_*0.34)
    body_h=int(W_*0.30)
    bd=Image.new('L',(W_,Hh),0); ImageDraw.Draw(bd).pieslice((int(W_*0.03),rim_h//2-body_h,int(W_*0.97),rim_h//2+body_h),0,180,fill=255)
    bd=bd.filter(ImageFilter.GaussianBlur(1))
    yy=np.linspace(0,1,Hh)[:,None]; xx=np.linspace(-1,1,W_)[None,:]
    sh=(0.80+0.25*(1-xx**2))*(1-0.22*yy)
    arr=np.zeros((Hh,W_,4)); 
    for i,c in enumerate((246,244,240)): arr[...,i]=c*sh
    arr[...,3]=np.asarray(bd)
    im=Image.fromarray(np.clip(arr,0,255).astype('uint8'),'RGBA'); d=ImageDraw.Draw(im)
    # rim ellipse outer
    d.ellipse((0,0,W_-1,rim_h),fill=(250,248,244,255),outline=(205,200,195,255),width=S)
    ix=int(W_*0.035); iy=int(rim_h*0.12)
    d.ellipse((ix,iy,W_-1-ix,rim_h-iy),fill=(215,210,205,255))
    jx=int(W_*0.13); 
    d.ellipse((jx,int(rim_h*0.42),W_-1-jx,rim_h-int(rim_h*0.08)),fill=tuple(int(c*0.8) for c in juice)+(255,))
    d.ellipse((jx+S*3,int(rim_h*0.45)+S*2,W_-1-jx-S*3,rim_h-int(rim_h*0.15)),fill=juice+(255,))
    d.ellipse((int(W_*0.22),int(rim_h*0.52),int(W_*0.44),int(rim_h*0.62)),fill=(255,225,140,255))
    # foot
    ft=Image.new('RGBA',(W_,Hh+S*8),(0,0,0,0)); ft.alpha_composite(im,(0,0))
    ImageDraw.Draw(ft).ellipse((int(W_*0.34),int(rim_h/2+body_h*0.93),int(W_*0.66),int(rim_h/2+body_h*0.93)+S*10),fill=(200,196,190,255))
    bb=ft.getchannel('A').getbbox(); ft=ft.crop(bb)
    return ft.resize((ft.width//S,ft.height//S),Image.LANCZOS)
def poly_circle(r,n=48): return [(r+r*math.cos(2*math.pi*i/n),r+r*math.sin(2*math.pi*i/n)) for i in range(n)]
def poly_hex(r): return [(r+r*math.cos(math.radians(60*i+30)),r+r*math.sin(math.radians(60*i+30))) for i in range(6)]
def counter(d,col,k=0.6,t=9):
    return plane(poly_circle(d/2),col,k=k,t=t,rnd=1.5)
def nut(d,col,k=0.62,t=14):
    o=plane(poly_hex(d/2),col,k=k,t=t,rnd=1.5)
    w,h=o.size; topH=h-t
    dr=ImageDraw.Draw(o); rx,ry=w*0.22,topH*0.24
    dr.ellipse((w/2-rx,topH/2-ry,w/2+rx,topH/2+ry),fill=tuple(int(c*0.35) for c in col)+(255,),outline=tuple(min(255,c+50) for c in col)+(255,),width=2)
    dr.ellipse((w/2-rx+2,topH/2-ry+2,w/2+rx-2,topH/2+ry-4),fill=(60,50,50,255))
    return o
def solar(w,d,col=(25,60,150),k=0.7,t=10,cols=3,rows=3):
    o=plane(rect(w,d),(200,205,215),k=k,t=t,rnd=3)
    W2,H2=o.size; topH=H2-t; dr=ImageDraw.Draw(o)
    pad=max(3,int(w*0.06))
    dr.rounded_rectangle((pad,pad*0.8,W2-pad,topH-pad*0.8),3,fill=col+(255,))
    lt=tuple(min(255,c+90) for c in col)
    for i in range(1,cols): x=pad+(W2-2*pad)*i/cols; dr.line((x,pad*0.8,x,topH-pad*0.8),fill=lt+(255,),width=1)
    for j in range(1,rows): y=pad*0.8+(topH-1.6*pad)*j/rows; dr.line((pad,y,W2-pad,y),fill=lt+(255,),width=1)
    dr.polygon([(pad,pad*0.8),(W2*0.55,pad*0.8),(pad+ (W2-2*pad)*0.12,topH-pad*0.8),(pad,topH-pad*0.8)],fill=None)
    # sheen
    sh=Image.new('RGBA',o.size,(0,0,0,0)); ImageDraw.Draw(sh).polygon([(pad,pad*0.8),(W2*0.5,pad*0.8),(W2*0.25,topH-pad*0.8),(pad,topH-pad*0.8)],fill=(255,255,255,40))
    o.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    return o
def wax_block(w,d,h,col=(160,115,215),k=0.7):
    return plane(rect(w,d),col,k=k,t=h,rnd=3,gloss=0.35)
def blob_poly(rx,ry,seed=2,n=40,wob=0.08):
    rnd=random.Random(seed); ph=[rnd.uniform(0,6.28) for _ in range(3)]
    pts=[]
    for i in range(n):
        a=2*math.pi*i/n; r=1+wob*(math.sin(3*a+ph[0])+0.6*math.sin(5*a+ph[1]))
        pts.append((rx+rx*r*math.cos(a)*0.93,ry+ry*r*math.sin(a)*0.93))
    return pts
# ---------- chain from g10
GOLD=(230,175,40)
def link_img(lw,lh,th,flat,col=GOLD,ss=4):
    w,h=lw*ss,lh*ss
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    dark=tuple(int(c*0.55) for c in col); lt=tuple(min(255,int(c*1.2+40)) for c in col)
    if flat:
        d.rounded_rectangle((0,0,w-1,h-1),h//2,outline=dark+(255,),width=th*ss)
        d.rounded_rectangle((2*ss,1*ss,w-1-2*ss,h-1-ss),h//2,outline=col+(255,),width=int(th*ss*0.7))
        d.arc((ss*3,ss*2,w*0.6,h*0.8),190,270,fill=lt+(255,),width=ss*2)
    else:
        t2=max(3,th)*ss
        d.rounded_rectangle((ss*3,h//2-t2//2,w-ss*3,h//2+t2//2),t2//2,fill=dark+(255,))
        d.rounded_rectangle((ss*3,h//2-t2//2,w-ss*3,h//2),t2//2,fill=col+(255,))
        d.line((ss*8,h//2-t2//2+ss,w-ss*8,h//2-t2//2+ss),fill=lt+(255,),width=ss)
    return im.resize((lw,lh),Image.LANCZOS)
def straight_chain(n,pitch,lw,lh,th,col=GOLD):
    L=(n-1)*pitch+lw
    cv=Image.new('RGBA',(L,lh),(0,0,0,0))
    fl=link_img(lw,lh,th,True,col); ed=link_img(lw,lh,th,False,col)
    for i in range(n): cv.alpha_composite(fl if i%2==0 else ed,(i*pitch,0))
    return cv
def rot_paste(cv,im,cx,cy,ang):
    r=im.rotate(-ang,expand=True,resample=Image.BICUBIC); cv.alpha_composite(r,(int(cx-r.width/2),int(cy-r.height/2)))
def wavy_chain(n,pitch,lw,lh,th,amp,wl,col=GOLD):
    """links placed along y=amp*sin(2pi x/wl), arc length spacing = pitch"""
    # sample path
    xs=np.linspace(0,wl*20,200000); ys=amp*np.sin(2*np.pi*xs/wl)
    s=np.concatenate([[0],np.cumsum(np.hypot(np.diff(xs),np.diff(ys)))])
    fl=link_img(lw,lh,th,True,col); ed=link_img(lw,lh,th,False,col)
    pts=[]
    for i in range(n):
        si=i*pitch; j=np.searchsorted(s,si); j=min(j,len(xs)-2)
        ang=math.degrees(math.atan2(ys[j+1]-ys[j],xs[j+1]-xs[j])); pts.append((xs[j],ys[j],ang))
    W_=int(max(p[0] for p in pts)+lw*2); Hh=int(2*amp+lw*2+10)
    cv=Image.new('RGBA',(W_,Hh),(0,0,0,0))
    for i,(x,y,a) in enumerate(pts): rot_paste(cv,fl if i%2==0 else ed,x+lw/2,y+amp+lw,a)
    return cv.crop(cv.getchannel('A').getbbox()), pts[-1][0]
# ---------- tilting scale
PIV=(395,97); CUT=112
def scale_rig(theta,left=None,right=None,k=1.0,lo=(138,426),ro=(655,426)):
    """returns RGBA scale tilted by theta degrees (positive = right pan DOWN). left/right: (img,dx,dy) objects: bottom-centre at pan point, placed inside hanging group."""
    S0=SCALE; w,h=S0.size
    pad=90; base=Image.new('RGBA',(w+2*pad,h+2*pad+80),(0,0,0,0))
    src=Image.new('RGBA',base.size,(0,0,0,0)); src.paste(S0,(pad,pad))
    cx,cy=PIV[0]+pad,PIV[1]+pad; cut=CUT+pad
    # masks
    a=np.asarray(src)[...,3]; Hh,Ww=a.shape
    yy,xx=np.mgrid[0:Hh,0:Ww]
    xo=xx-pad
    mid=(xo>=165)&(xo<=625)
    beam=(((yy<cut)&~mid)|((yy<150+pad)&mid&(np.abs(xx-cx)>=55)))
    block=(yy<cut+26)&(np.abs(xx-cx)<55)
    rot_m=(beam|block)
    hang_l=(yy<495+pad)&(xo<340)&~rot_m
    hang_r=(yy<495+pad)&(xo>450)&~rot_m
    arr=np.asarray(src).copy()
    def part(m):
        p=arr.copy(); p[~m]=0; return Image.fromarray(p,'RGBA')
    static=arr.copy(); static[rot_m|hang_l|hang_r]=0; static=Image.fromarray(static,'RGBA')
    out=static.copy()
    th=math.radians(theta)
    def disp(px,py):
        vx,vy=px-cx,py-cy
        nx=vx*math.cos(th)-vy*math.sin(th); ny=vx*math.sin(th)+vy*math.cos(th)
        return nx-vx,ny-vy
    # hanging groups (with objects), translate
    for side,m,pt,obj,pan in (('l',hang_l,(138+pad,112+pad),left,lo),('r',hang_r,(655+pad,112+pad),right,ro)):
        g=part(m)
        if obj is not None:
            o,ox,oy=obj; px,py=pan[0]+pad+ox,pan[1]+pad+oy
            # contact shadow
            sh=Image.new('L',g.size,0); ImageDraw.Draw(sh).ellipse((px-o.width*0.42,py-7,px+o.width*0.42,py+9),fill=110)
            sh=sh.filter(ImageFilter.GaussianBlur(5)); g.paste((60,40,10),(0,0),sh)
            g.alpha_composite(o,(int(px-o.width/2),int(py-o.height)))
        dx,dy=disp(*pt)
        out.alpha_composite(g,(int(round(dx)),int(round(dy)))) if (dx>=0 and dy>=0) else out.alpha_composite(Image.new('RGBA',out.size,(0,0,0,0)),(0,0))
        if not (dx>=0 and dy>=0):
            tmp=Image.new('RGBA',out.size,(0,0,0,0)); tmp.paste(g,(int(round(dx)),int(round(dy)))); out=Image.alpha_composite(out,tmp)
    rp=part(rot_m).rotate(-theta,center=(cx,cy),resample=Image.BICUBIC)
    out=Image.alpha_composite(out,rp)
    return out.crop(out.getchannel('A').getbbox())
