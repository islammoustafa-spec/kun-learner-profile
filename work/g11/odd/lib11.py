import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g11/odd')
from shapes import *
from pie import pie
from cards import rects, clean, R
import os
O='/home/user/kun-learner-profile/output/grade 11/'
SP='/tmp/claude-0/s/365946204365/scratchpad/'
IND=(60,50,106); OR=(240,140,30)
# ---------- AI grid objects
def grid_objs(png,pre=None):
    im=Image.open(png).convert('RGBA')
    if pre: im=pre(im)
    h=im.size[0]//2; out=[]
    for i in range(4):
        r,c=divmod(i,2); t=im.crop((c*h,r*h,(c+1)*h,(r+1)*h))
        a=np.asarray(t)[...,3]; m=a>128
        lab,n=ndi.label(ndi.binary_dilation(m,iterations=6)); sz=ndi.sum(m,lab,range(1,n+1))
        keep=[k+1 for k,s in enumerate(sz) if s>=0.03*sz.max()]
        m2=np.isin(lab,keep); al=np.where(m2,a,0).astype('uint8')
        t=t.copy(); t.putalpha(Image.fromarray(al))
        ys,xs=np.where(al>40); out.append(t.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1)))
    return out
def cloud_pre(im):
    c=Image.open('/home/user/kun-learner-profile/work/g11/odd/cloud_cut.png').convert('RGBA')
    im=im.copy(); q=Image.new('RGBA',(1024,1024),(0,0,0,0)); q.alpha_composite(c); im.paste(q,(1024,0)); return im
# ---------- code shapes
def _grad_mask(N,mask,colfn):
    yy,xx=np.mgrid[0:N[1],0:N[0]]
    col=colfn(xx/N[0],yy/N[1]); im=Image.fromarray(np.clip(col,0,255).astype('uint8')).convert('RGBA'); im.putalpha(mask); return im
def solid3d(w,h,S,draw_parts):
    N=(w*S,h*S); canvas=Image.new('RGBA',N,(0,0,0,0))
    for mask,colfn in draw_parts(N,S):
        canvas.alpha_composite(_grad_mask(N,mask,colfn))
    return canvas.resize((w,h),Image.LANCZOS)
def poly_mask(N,pts):
    m=Image.new('L',N,0); ImageDraw.Draw(m).polygon(pts,fill=255); return m.filter(ImageFilter.GaussianBlur(1.2))
def ell_mask(N,box):
    m=Image.new('L',N,0); ImageDraw.Draw(m).ellipse(box,fill=255); return m.filter(ImageFilter.GaussianBlur(1.2))
def vg(c0,c1):  # vertical gradient
    return lambda x,y:(np.array(c0,float)*(1-y)[...,None]+np.array(c1,float)*y[...,None])
def hg(c):  # cylinder-like horizontal shading
    c=np.array(c,float)
    def f(x,y):
        s=0.55+0.75*np.exp(-((x-0.35)/0.28)**2)-0.0*x
        s=np.clip(s,0,1.25); return c[None,None,:]*s[...,None]+(np.exp(-((x-0.30)/0.06)**2)*70)[...,None]
    return f
def cube3d(s,c=(60,170,80)):
    S=3; d=int(s*0.3); W=s+d; H=s+d
    def parts(N,S):
        s_,d_=s*S,d*S
        top=[(0,d_),(d_,0),(s_+d_,0),(s_,d_)]
        front=[(0,d_),(s_,d_),(s_,s_+d_),(0,s_+d_)]
        right=[(s_,d_),(s_+d_,0),(s_+d_,s_),(s_,s_+d_)]
        k=np.array(c,float)
        return [(poly_mask(N,front),vg(k*1.0,k*0.85)),(poly_mask(N,top),vg(np.minimum(k*1.35+30,255),np.minimum(k*1.2+20,255))),(poly_mask(N,right),vg(k*0.7,k*0.55))]
    im=solid3d(W,H,S,parts)
    # edge highlights
    S2=3; big=im.resize((W*S2,H*S2),Image.LANCZOS); dr=ImageDraw.Draw(big)
    s_,d_=s*S2,d*S2
    for a,b in [((0,d_),(s_,d_)),((s_,d_),(s_+d_,0)),((s_,d_),(s_,s_+d_))]: dr.line([a,b],fill=(255,255,255,120),width=S2*2)
    return big.resize((W,H),Image.LANCZOS)
def cylinder3d(w,h,c=(40,120,220)):
    S=3; e=int(w*0.26)
    def parts(N,S):
        W_,H_=w*S,h*S; E=e*S
        body=Image.new('L',N,0); dr=ImageDraw.Draw(body); dr.rectangle((0,E//2,W_-1,H_-E//2),fill=255); dr.ellipse((0,H_-E,W_-1,H_-1),fill=255)
        top=ell_mask(N,(0,0,W_-1,E))
        k=np.array(c,float)
        return [(body.filter(ImageFilter.GaussianBlur(1.2)),hg(c)),(top,lambda x,y:np.broadcast_to(np.minimum(k*1.3+35,255),x.shape+(3,)).copy()*(0.95+0.1*x[...,None]))]
    return solid3d(w,h,S,parts)
def cone3d(w,h,c=(240,130,30)):
    S=3; e=int(w*0.26)
    def parts(N,S):
        W_,H_=w*S,h*S; E=e*S
        m=Image.new('L',N,0); dr=ImageDraw.Draw(m); dr.polygon([(W_//2,0),(W_,H_-E//2),(0,H_-E//2)],fill=255); dr.ellipse((0,H_-E,W_-1,H_-1),fill=255)
        return [(m.filter(ImageFilter.GaussianBlur(1.2)),hg(c))]
    return solid3d(w,h,S,parts)
def sphere3d(d,c=(225,50,55)): return shaded_disc(d,c)
def sqflat(s,c=(140,60,190)): return bevel_poly([(0,0),(s,0),(s,s),(0,s)],c)
def regpoly(n,R,c,rot=-90):
    pts=[(R+R*math.cos(math.radians(rot+360*i/n)),R+R*math.sin(math.radians(rot+360*i/n))) for i in range(n)]
    return bevel_poly(pts,c)
def kite(w,h,c): return bevel_poly([(w/2,0),(w,h*0.36),(w/2,h),(0,h*0.36)],c)
def tiles(rows,cols,t,gap,c=(40,120,220)):
    W=cols*t+(cols-1)*gap; H=rows*t+(rows-1)*gap
    im=Image.new('RGBA',(W+24,H+24),(0,0,0,0)); tl=square(t,c)  # square() pads 12
    for r in range(rows):
        for k in range(cols): im.alpha_composite(tl,(k*(t+gap),r*(t+gap)))
    return im
def cells(w,h,nx,ny,k,S=3,lwu=3):
    N=(w*S,h*S); im=Image.new('RGBA',N,(250,248,240,255)); d=ImageDraw.Draw(im)
    cw=w*S/nx; ch=h*S/ny; i=0
    for r in range(ny):
        for c in range(nx):
            if i<k: d.rectangle((c*cw,r*ch,(c+1)*cw,(r+1)*ch),fill=OR+(255,))
            i+=1
    lw=S*lwu
    for c in range(nx+1): d.line([(c*cw,0),(c*cw,h*S)],fill=IND,width=lw)
    for r in range(ny+1): d.line([(0,r*ch),(w*S,r*ch)],fill=IND,width=lw)
    d.rectangle((0,0,w*S-1,h*S-1),outline=IND,width=S*6)
    arr=np.asarray(im).astype(float)
    yy=np.linspace(0,1,h*S)[:,None]; xx=np.linspace(0,1,w*S)[None,:]
    arr[...,:3]*=(1.08-0.2*(0.5*yy+0.5*xx))[...,None]
    im=Image.fromarray(np.clip(arr,0,255).astype('uint8'))
    m=Image.new('L',N,0); ImageDraw.Draw(m).rounded_rectangle((0,0,w*S-1,h*S-1),radius=S*6,fill=255); im.putalpha(m)
    return im.resize((w,h),Image.LANCZOS)
def graph(side,kind,S=3):
    N=side*S; im=Image.new('RGBA',(N,N),(255,255,255,255)); d=ImageDraw.Draw(im); u=N/5
    for i in range(6):
        d.line([(i*u,0),(i*u,N)],fill=(170,175,205),width=S*2); d.line([(0,i*u),(N,i*u)],fill=(170,175,205),width=S*2)
    d.line([(S*4,0),(S*4,N)],fill=IND,width=S*8); d.line([(0,N-S*4),(N,N-S*4)],fill=IND,width=S*8)
    P=lambda gx,gy:(gx*u*0.96+S*4,N-gy*u*0.96-S*4)
    spec={'curve':(0.4,4.5,lambda t:t**2),'steep':(0.3,4.7,lambda t:(np.exp(4*t)-1)/(np.exp(4)-1)),'gentle':(1.2,3.3,lambda t:t**2),'line':(0.5,4.4,lambda t:t)}[kind]
    y0,y1,f=spec
    pts=[(0.3+4.4*t,y0+(y1-y0)*f(t)) for t in np.linspace(0,1,100)]
    pp=[P(*p) for p in pts]
    sh=Image.new('RGBA',(N,N),(0,0,0,0)); ImageDraw.Draw(sh).line([(a+S*3,b+S*5) for a,b in pp],fill=(0,0,0,90),width=S*13,joint='curve')
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(S*3))); d=ImageDraw.Draw(im)
    d.line(pp,fill=(205,100,10),width=S*14,joint='curve'); d.line(pp,fill=(240,140,30),width=S*10,joint='curve')
    d.line([(a-S,b-S*2) for a,b in pp],fill=(255,190,90),width=S*3,joint='curve')
    for p in (pp[0],pp[-1]):
        r=S*7; d.ellipse((p[0]-r,p[1]-r,p[0]+r,p[1]+r),fill=(240,140,30))
    mask=Image.new('L',(N,N),0); ImageDraw.Draw(mask).rounded_rectangle((0,0,N-1,N-1),radius=S*8,fill=255); im.putalpha(mask)
    return im.resize((side,side),Image.LANCZOS)
# ---------- placement
def scale_set(objs,boxw,boxh,boost=0.55):
    """common scale so the set fits box; tiny objects boosted so min(maxdim)>=boost*largest"""
    s=min(min(boxw/o.width,boxh/o.height) for o in objs)
    md=max(max(o.size) for o in objs)
    res=[]
    for o in objs:
        k=s
        if max(o.size)*s<boost*md*s: k=s*boost*md/max(o.size)
        k=min(k,min(boxw/o.width,boxh/o.height))
        res.append(o.resize((max(1,round(o.width*k)),max(1,round(o.height*k))),Image.LANCZOS))
    return res
def fit_each(objs,bw,bh):
    return [o.resize((max(1,round(o.width*min(bw/o.width,bh/o.height))),max(1,round(o.height*min(bw/o.width,bh/o.height)))),Image.LANCZOS) for o in objs]
def fill_cards(base,objs,rc,fw=0.72,fh=0.62,dy=0.0,sh=(6,10,9,100),each=False):
    im=base.copy()
    iw=min(r[2]-r[0] for r in rc)-44; ih=min(r[3]-r[1] for r in rc)-44
    sc=fit_each(objs,iw*fw,ih*fh) if each else scale_set(objs,iw*fw,ih*fh)
    for o,r in zip(sc,rc):
        cx=(r[0]+r[2])//2; cy=(r[1]+r[3])//2+int(dy*(r[3]-r[1]))
        shadow_paste(im,o,(cx-o.width//2,cy-o.height//2),off=sh[:2],blur=sh[2],alpha=sh[3])
    return im
def save_scene(im,q,fam_dir='ODD'):
    p=SP+f'scene_{q}.png'; im.convert('RGB').save(p)
    raw=R+f'g11odd_{q}.png'; im.convert('RGB').save(raw)
    os.makedirs(O+fam_dir,exist_ok=True)
    os.system(f'cd /home/user/kun-learner-profile && GRADE=11 python3 -I work/tools.py scene work/raw/g11odd_{q}.png "output/grade 11/{fam_dir}/{q}.webp"')
def tiles_out(objs,q,letters,fill=0.6,each=False):
    mx=max(max(o.size) for o in objs); s=fill*1024/mx
    for L,o in zip(letters,objs):
        if each: o=fit_each([o],fill*1024,fill*1024)[0]
        else: o=o.resize((max(1,round(o.width*s)),max(1,round(o.height*s))),Image.LANCZOS)
        tile(o,O+f'ODD/{q}-{L}.webp')
