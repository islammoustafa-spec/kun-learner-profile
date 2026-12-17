import numpy as np, math
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
R='/home/user/kun-learner-profile/'
DATA={211:(2,6,4,12,10),212:(3,15,6,30,8),213:(4,10,8,20,12),214:(5,8,10,16,25),215:(6,9,8,12,14),
216:(3,7,6,14,15),217:(4,6,10,15,18),218:(8,12,14,21,22),219:(6,15,10,25,16),220:(2,7,4,14,8),
 0:(3,4,6,8,9)}   # 0 = worked example, answer 12
ANS={0:12}
SS=2
HMAX=760; CWMIN=290; DOT=0.84
def rr_mask(w,h,r):
    im=Image.new('L',(w,h),0); ImageDraw.Draw(im).rounded_rectangle([0,0,w-1,h-1],radius=r,fill=255); return np.array(im)/255.
def sphere(d,col):
    n=int(d*4); y,x=np.mgrid[:n,:n]; c=(n-1)/2; r=n/2-2
    dx=(x-c)/r; dy=(y-c)/r; rr=dx*dx+dy*dy; z=np.sqrt(np.clip(1-rr,0,1))
    L=np.array([-0.45,-0.55,0.70]); L/=np.linalg.norm(L)
    dif=np.clip(dx*L[0]+dy*L[1]+z*L[2],0,1)
    H=np.array([L[0],L[1],L[2]+1]); H/=np.linalg.norm(H)
    spec=np.clip(dx*H[0]+dy*H[1]+z*H[2],0,1)**60
    rim=np.clip(1-z,0,1)**2*0.25
    base=np.array(col,float); img=np.zeros((n,n,4))
    for k in range(3):
        img[...,k]=np.clip(base[k]*(0.40+0.75*dif)+255*spec*0.9+base[k]*rim*0.3,0,255)
    # bounce light from lower right
    bl=np.clip(dx*0.5+dy*0.6,0,1)*(1-z)*0.5
    for k in range(3): img[...,k]=np.clip(img[...,k]+base[k]*bl*0.5,0,255)
    img[...,3]=np.clip((1-np.sqrt(rr))*r/1.5,0,1)*255
    return Image.fromarray(img.astype('uint8'),'RGBA').resize((int(d),int(d)),Image.LANCZOS)
def layout(n,p,cx,cy,rows):
    # rows of five, left-aligned block centred in cell (cx,cy)
    nr=math.ceil(n/5); w=min(5,n)*p; h=nr*p
    x0=cx-w/2+p/2; y0=cy-h/2+p/2
    return [(x0+(i%5)*p, y0+(i//5)*p) for i in range(n)]
def build(q,ans=False):
    F,T=26,7; M=F+T
    cw=330; rowh=232; p=rowh
    Wb=2*cw+2*M; Hb=3*rowh+2*M
    return dict(p=p,rowh=rowh,cw=cw,Wb=Wb,Hb=Hb,M=M,F=F,T=T)
def render_board(q,ans=False):
    g=build(q,ans); s=SS
    Wb,Hb,F,T,M,p,rowh,cw=[g[k] for k in('Wb','Hb','F','T','M','p','rowh','cw')]
    W=int(round(Wb*s)); H=int(round(Hb*s))
    # --- body with bevel
    rad=int(46*s)
    m=rr_mask(W,H,rad)
    dist=ndi.distance_transform_edt(m>0.5)
    B=F*s
    t=np.clip(dist/B,0,1)                       # 0 edge -> 1 inside bevel
    prof=np.sin(t*np.pi/2)                       # rounded profile
    height=prof*B
    height=ndi.gaussian_filter(height,2*s)
    gy,gx=np.gradient(height)
    nz=1.0; nx=-gx; ny=-gy; nl=np.sqrt(nx**2+ny**2+nz**2); nx/=nl;ny/=nl;nz/=nl
    L=np.array([-0.5,-0.7,0.6]); L/=np.linalg.norm(L)
    sh=np.clip(nx*L[0]+ny*L[1]+nz*L[2],0,1)
    base=np.array([246,246,250.])
    body=np.zeros((H,W,4))
    for k in range(3): body[...,k]=np.clip(base[k]*(0.80+0.26*sh),0,255)
    # slight indigo tint on bevel shadow side
    shade=1-sh; body[...,0]-=shade*8; body[...,1]-=shade*9; body[...,2]+=0
    # outer thin edge line
    edge=np.clip(1-dist/(2.2*s),0,1)
    for k,c in enumerate((165,160,205)): body[...,k]=body[...,k]*(1-edge*0.6)+c*edge*0.6
    body[...,3]=m*255
    body=np.clip(body,0,255)
    # --- indigo trim band (groove) + face
    fx0,fy0=int(F*s),int(F*s); fw,fh=int((Wb-2*F)*s),int((Hb-2*F)*s)
    trimmask=np.zeros((H,W)); tm=rr_mask(fw,fh,int(30*s)); trimmask[fy0:fy0+fh,fx0:fx0+fw]=tm
    inner=np.zeros((H,W)); iw,ih=int((Wb-2*M)*s),int((Hb-2*M)*s)
    inner[int(M*s):int(M*s)+ih,int(M*s):int(M*s)+iw]=rr_mask(iw,ih,int(22*s))
    trim=np.clip(trimmask-inner,0,1)
    ind=np.array([60,50,106.])
    # trim shading (slight gradient)
    yy=np.linspace(0,1,H)[:,None]
    for k in range(3):
        body[...,k]=body[...,k]*(1-trim)+ (ind[k]*(0.85+0.3*(1-yy)))*trim
    # face
    face=inner
    fcol=np.zeros((H,W,3)); 
    gr=np.linspace(0,1,H)[:,None]
    for k,c in enumerate((255,255,253)): fcol[...,k]=c-gr*6
    # inner shadow at top/left of recess
    sd=ndi.distance_transform_edt(face>0.5)
    inshadow=np.clip(1-sd/(7*s),0,1)*0.10
    sh2=ndi.shift(inshadow,(5*s,5*s),order=1)  # shadow falls from top-left edge
    for k in range(3): fcol[...,k]=fcol[...,k]*(1-sh2*1.0)
    for k in range(3): body[...,k]=body[...,k]*(1-face)+fcol[...,k]*face
    img=Image.fromarray(body.astype('uint8'),'RGBA')
    d=ImageDraw.Draw(img)
    M_=M*s
    x0=M_; y0=M_
    line=(150,142,196,255); lw=int(4*s)
    d.line([(x0+cw*s,y0+8*s),(x0+cw*s,y0+3*rowh*s-8*s)],fill=line,width=lw)
    for r in (1,2):
        d.line([(x0+8*s,y0+r*rowh*s),(x0+2*cw*s-8*s,y0+r*rowh*s)],fill=line,width=lw)
    import icons
    pairs=PAIRS[q]
    BS=int(rowh*0.74*s)
    items=[]
    for r in range(3):
        for c in range(2):
            if r==2 and c==1 and not ans: continue
            name=pairs[r][c]
            bd=icons.badge(name,c,BS)
            cx=x0+(c*cw+cw/2)*s; cy=y0+(r*rowh+rowh/2)*s
            items.append((bd,int(cx-BS/2),int(cy-BS/2)))
    shl=Image.new('RGBA',img.size,(0,0,0,0)); sd_=ImageDraw.Draw(shl)
    for bd,X,Y in items:
        sd_.rounded_rectangle((X+4*s,Y+9*s,X+BS+4*s,Y+BS+9*s),radius=int(BS*0.22),fill=(40,30,80,95))
    shl=shl.filter(ImageFilter.GaussianBlur(5*s))
    img=Image.alpha_composite(img,shl)
    for bd,X,Y in items: img.alpha_composite(bd,(X,Y))
    a3=ans
    d=ImageDraw.Draw(img)
    cell3=(x0/s+(0 if ans else cw), y0/s+2*rowh, x0/s+2*cw, y0/s+3*rowh)
    if not a3:
        ins=14
        bx=[(cell3[0]+ins)*s,(cell3[1]+ins)*s,(cell3[2]-ins)*s,(cell3[3]-ins)*s]
        dash=img.copy(); dd=ImageDraw.Draw(img)
        dashrect(dd,bx,(60,50,106,255),int(7*s),int(30*s),int(18*s))
    else:
        g_=Image.new('RGBA',img.size,(0,0,0,0)); gd=ImageDraw.Draw(g_)
        ins=5
        bx=[(cell3[0]+ins)*s,(cell3[1]+ins)*s,(cell3[2]-ins)*s,(cell3[3]-ins)*s]
        gd.rounded_rectangle(bx,radius=int(16*s),outline=(255,190,30,255),width=int(9*s))
        glow=g_.filter(ImageFilter.GaussianBlur(9*s)); 
        img=Image.alpha_composite(img,glow); img=Image.alpha_composite(img,g_)
    g['img']=img
    return g
def dashrect(dd,b,col,wid,dash,gap):
    x0,y0,x1,y1=b
    pts=[(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)]
    for (ax,ay),(bx,by) in zip(pts,pts[1:]):
        Lg=math.dist((ax,ay),(bx,by)); n=max(1,round(Lg/(dash+gap)))
        per=Lg/n; dl=per*dash/(dash+gap)
        for i in range(n):
            t0=i*per+(per-dl)/2; t1=t0+dl
            dd.line([(ax+(bx-ax)*t0/Lg,ay+(by-ay)*t0/Lg),(ax+(bx-ax)*t1/Lg,ay+(by-ay)*t1/Lg)],fill=col,width=wid)
            for t in (t0,t1):
                px=ax+(bx-ax)*t/Lg; py=ay+(by-ay)*t/Lg
                dd.ellipse((px-wid/2,py-wid/2,px+wid/2,py+wid/2),fill=col)
def wood(w,h):
    x=np.linspace(0,1,w)[None,:]; sh=0.62+0.5*np.sin(x*np.pi)**0.8
    a=np.zeros((h,w,4)); base=(176,112,58)
    for k in range(3): a[...,k]=np.clip(base[k]*sh,0,255)
    a[...,3]=255; return Image.fromarray(a.astype('uint8'),'RGBA')
PAIRS={}
def _p(q,l1,r1,l2,r2,l3,r3): PAIRS[q]=[(l1,r1),(l2,r2),(l3,r3)]
_p(211,'clock','road','clock','road','clock','road')
_p(212,'spoon','drop','spoon','drop','spoon','drop')
_p(213,'tray','rows','tray','rows','tray','rows')
_p(214,'ruler','weight','ruler','weight','ruler','weight')
_p(215,'ruler','tunnel','ruler','tunnel','ruler','tunnel')
_p(216,'clock','jar','clock','jar','clock','jar')
_p(217,'ruler','dam','ruler','dam','ruler','dam')
_p(218,'clock','barrel','clock','barrel','clock','barrel')
_p(219,'rows','tree','rows','tree','rows','tree')
_p(220,'clock','cloth','clock','cloth','clock','cloth')
_p(0,'clock','bucket','clock','bucket','clock','bucket')
LEGH=70
def compose(q,ans,bgpath,out,cx=0.70,ground=0.935,tint=None):
    bg=Image.open(bgpath).convert('RGBA').resize((1672,941),Image.LANCZOS)
    g=render_board(q,ans); s=SS
    board=g['img']; Wb,Hb=g['Wb'],g['Hb']
    gy=int(941*ground); legh=LEGH
    bx=int(min(1672*cx-Wb/2,1672-60-Wb)); by=gy-legh-int(Hb)
    sc=Image.new('RGBA',(1672*s,941*s),(0,0,0,0)); 
    sh=Image.new('RGBA',(1672*s,941*s),(0,0,0,0)); sd=ImageDraw.Draw(sh)
    # legs
    legw=46; lx=[bx+Wb*0.20,bx+Wb*0.80]
    for l in lx:
        w=wood(int(legw*s),int((legh+60)*s))
        sc.alpha_composite(w,(int((l-legw/2)*s),int((gy-legh-60)*s)))
        # feet
        ft=wood(int(78*s),int(16*s)); sc.alpha_composite(ft,(int((l-39)*s),int((gy-14)*s)))
        sd.ellipse(((l-52)*s,(gy-10)*s,(l+80)*s,(gy+16)*s),fill=(30,25,60,110))
    # board drop shadow on ground and soft
    sd.ellipse(((bx+30)*s,(gy-22)*s,(bx+Wb+90)*s,(gy+20)*s),fill=(30,25,60,70))
    sh=sh.filter(ImageFilter.GaussianBlur(9*s))
    # board shadow cast to the right (soft drop) 
    bsh=Image.new('RGBA',sc.size,(0,0,0,0)); bm=board.split()[3].point(lambda v:int(v*0.30))
    bl=Image.new('RGBA',board.size,(30,25,60,255)); bl.putalpha(bm)
    bsh.alpha_composite(bl,(int((bx+14)*s),int((by+12)*s))); bsh=bsh.filter(ImageFilter.GaussianBlur(14*s))
    sc2=Image.alpha_composite(sh,bsh)
    sc2=Image.alpha_composite(sc2,sc)
    sc2.alpha_composite(board,(int(bx*s),int(by*s)))
    layer=sc2.resize((1672,941),Image.LANCZOS)
    res=Image.alpha_composite(bg,layer).convert('RGB')
    res.save(out,'WEBP',quality=92); return res
if __name__=='__main__':
    import sys
    q=int(sys.argv[1]); compose(q,q==0,sys.argv[2],sys.argv[3])
