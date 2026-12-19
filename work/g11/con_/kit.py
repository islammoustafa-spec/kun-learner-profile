import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g11/con_')
from h import *
import math, random
from obj import scale_rig
SS=3
def lerp(a,b,t): return tuple(int(a[i]*(1-t)+b[i]*t) for i in range(3))
def finish(arr_rgb,alpha,ss):
    """arr float HxWx3 + alpha float -> RGBA downsampled"""
    im=np.dstack([np.clip(arr_rgb,0,255),np.clip(alpha,0,255)]).astype('uint8')
    im=Image.fromarray(im,'RGBA'); return im.resize((im.width//ss,im.height//ss),Image.LANCZOS)
def side_extrude(face,t,dark,ss):
    """face RGBA (ss-res); add vertical extrusion t px (final px) below in darker colour"""
    T=t*ss; a=face.getchannel('A'); W_,H_=face.size
    out=Image.new('RGBA',(W_,H_+T),(0,0,0,0))
    ed=Image.new('RGBA',(W_,H_+T),tuple(int(c) for c in dark)+(255,))
    m=Image.new('L',(W_,H_+T),0)
    for dy in range(0,T+1,2): m.paste(a,(0,dy),a) if False else m.paste(255,(0,dy),a)
    out.paste(ed,(0,0),m); out.alpha_composite(face,(0,0)); return out
def disc(d,col,k=0.62,t=11,ss=SS):
    S=d*ss; h=int(S*k); yy,xx=np.mgrid[0:h,0:S]
    cx=S/2; cy=h/2; nx=(xx-cx)/(S/2); ny=(yy-cy)/(h/2); r=np.sqrt(nx**2+ny**2)
    m=(r<=1).astype(float)
    # domed top
    nz=np.sqrt(np.clip(1-(r/1.0)**2*0.55,0,1))
    L=np.array([-0.4,-0.6,0.7]); L/=np.linalg.norm(L)
    dif=np.clip(nx*0.5*L[0]+ny*0.5*L[1]+nz*L[2],0,1)
    rim=(r>0.80)&(r<=1)
    base=np.zeros((h,S,3))
    for i in range(3): base[...,i]=col[i]*(0.55+0.6*dif)
    ring=np.exp(-((r-0.80)/0.05)**2)
    for i in range(3): base[...,i]+=ring*(255-col[i])*0.35
    spec=np.clip(dif,0,1)**18; base+=spec[...,None]*70
    # inner dish darker
    inner=(r<0.72)
    for i in range(3): base[...,i]*=np.where(inner,0.96,1.0)
    face=finish(base,m*255,1) if False else Image.fromarray(np.dstack([np.clip(base,0,255),m*255]).astype('uint8'),'RGBA')
    dark=lerp(col,(0,0,0),0.45)
    o=side_extrude(face,t,dark,ss)
    return o.resize((o.width//ss,o.height//ss),Image.LANCZOS)
def rrect_mask(W_,H_,rad,inset=0):
    m=Image.new('L',(W_,H_),0); ImageDraw.Draw(m).rounded_rectangle((inset,inset,W_-1-inset,H_-1-inset),rad,fill=255); return m
def tile3d(w,col,k=0.85,t=12,ss=SS,glyph=True):
    """glossy rounded square tile, front view slightly from above, with inset diamond"""
    S=w*ss; h=int(S*k); rad=int(S*0.14)
    base=Image.new('RGBA',(S,h),lerp(col,(255,255,255),0.25)+(255,) if False else tuple(int(c) for c in lerp(col,(255,255,255),0.18))+(255,))
    yy,xx=np.mgrid[0:h,0:S]
    g=np.zeros((h,S,3))
    for i in range(3): g[...,i]=col[i]*(1.12-0.45*yy/h)+30*(1-xx/S)*(1-yy/h)
    face=Image.fromarray(np.clip(g,0,255).astype('uint8'),'RGB').convert('RGBA'); face.putalpha(rrect_mask(S,h,rad))
    d=ImageDraw.Draw(face)
    # bevel rim highlight
    d.rounded_rectangle((ss*2,ss*2,S-1-ss*2,h-1-ss*2),rad,outline=tuple(min(255,int(c*1.0+90)) for c in col)+(255,),width=ss*3)
    ins=int(S*0.2)
    d.rounded_rectangle((ins,int(h*0.2),S-ins,h-int(h*0.2)),int(rad*0.6),fill=tuple(int(c*0.78) for c in col)+(255,),outline=tuple(min(255,int(c*1.2+40)) for c in col)+(255,),width=ss*2)
    if glyph:
        cx,cy=S/2,h/2; r=S*0.14
        d.polygon([(cx,cy-r*0.95),(cx+r,cy),(cx,cy+r*0.95),(cx-r,cy)],fill=(255,222,120,255))
    gl=Image.new('L',(S,h),0); ImageDraw.Draw(gl).polygon([(0,0),(S*0.7,0),(S*0.3,h*0.5),(0,h*0.5)],fill=60); gl=gl.filter(ImageFilter.GaussianBlur(ss*6))
    gl=ImageChops.multiply(gl,face.getchannel('A')); face.paste((255,255,255,255),(0,0),gl)
    o=side_extrude(face,t,lerp(col,(0,0,0),0.5),ss)
    return o.resize((o.width//ss,o.height//ss),Image.LANCZOS)
def solar2(w,col=(60,130,220),k=0.85,t=12,ss=SS,cols=3,rows=3):
    S=w*ss; Hh=int(S*1.12*k); rad=int(S*0.06)
    frame=(205,210,220)
    face=Image.new('RGBA',(S,Hh),(0,0,0,0)); d=ImageDraw.Draw(face)
    d.rounded_rectangle((0,0,S-1,Hh-1),rad,fill=frame+(255,))
    pad=int(S*0.07)
    yy,xx=np.mgrid[0:Hh-2*pad,0:S-2*pad]
    g=np.zeros(yy.shape+(3,))
    for i in range(3): g[...,i]=col[i]*(1.15-0.5*yy/yy.shape[0])+25*(1-xx/xx.shape[1])
    pan=Image.fromarray(np.clip(g,0,255).astype('uint8'),'RGB'); face.paste(pan,(pad,pad))
    d=ImageDraw.Draw(face); lt=tuple(min(255,c+110) for c in col)
    for i in range(1,cols): x=pad+(S-2*pad)*i/cols; d.line((x,pad,x,Hh-pad),fill=lt+(255,),width=ss*2)
    for j in range(1,rows): y=pad+(Hh-2*pad)*j/rows; d.line((pad,y,S-pad,y),fill=lt+(255,),width=ss*2)
    sh=Image.new('L',(S,Hh),0); ImageDraw.Draw(sh).polygon([(pad,pad),(S*0.62,pad),(S*0.25,Hh-pad),(pad,Hh-pad)],fill=70); sh=sh.filter(ImageFilter.GaussianBlur(ss*7))
    m=Image.new('L',(S,Hh),0); ImageDraw.Draw(m).rectangle((pad,pad,S-pad,Hh-pad),fill=255); sh=ImageChops.multiply(sh,m)
    face.paste((255,255,255,255),(0,0),sh)
    face.putalpha(rrect_mask(S,Hh,rad))
    o=side_extrude(face,t,(120,128,142),ss)
    return o.resize((o.width//ss,o.height//ss),Image.LANCZOS)
# ---------- chain (plan view, tube shading)
GOLD=(236,184,52)
def tube_shade(u,v,dist,r,col):
    nz=np.sqrt(np.clip(1-(dist/r)**2,0,1)); nx=u/r; ny=v/r
    L=np.array([-0.45,-0.55,0.7]); L/=np.linalg.norm(L)
    dif=np.clip(nx*L[0]+ny*L[1]+nz*L[2],0,1)
    spec=np.clip(dif,0,1)**22
    out=np.zeros(u.shape+(3,))
    for i in range(3): out[...,i]=col[i]*(0.30+0.85*dif)+spec*110
    return out
def link_tile(kind,a,b,r,col=GOLD,ss=SS):
    """kind 'ring': stadium ring half-length a, half-width b (centreline); 'bar': edge-on link as rod. returns RGBA in plan"""
    Wd=int((2*a+2*r+6)*ss); Hd=int((2*b+2*r+6)*ss)
    yy,xx=np.mgrid[0:Hd,0:Wd]; x=xx-Wd/2; y=yy-Hd/2
    R=r*ss
    if kind=='ring':
        seg=(a-b)*ss; q=np.clip(x,-seg,seg); dx=x-q; dy=y
        L=np.sqrt(dx**2+dy**2)+1e-6; dist=np.abs(L-b*ss)
        u=dx/L*(L-b*ss); v=dy/L*(L-b*ss)
    else:
        seg=(a-r)*ss*0+ (a)*ss*1.0; q=np.clip(x,-seg+R,seg-R); dx=x-q; dy=y
        dist=np.sqrt(dx**2+dy**2); u=dx; v=dy
    m=np.clip((R-dist)/1.5+0.5,0,1)
    rgb=tube_shade(u,v,dist,R,col)
    return Image.fromarray(np.dstack([np.clip(rgb,0,255),m*255]).astype('uint8'),'RGBA')
def chain(pts_angles,a=50,b=26,r=9,col=GOLD,ss=SS,k=0.8,t=0,alt0=0):
    """pts_angles: list of (x,y,angle_deg) in plan. returns squashed RGBA"""
    ring=link_tile('ring',a,b,r,col,ss); bar=link_tile('bar',a,b,r,col,ss)
    xs=[p[0] for p in pts_angles]; ys=[p[1] for p in pts_angles]
    pad=(a+b+r+10)
    x0,y0=min(xs)-pad,min(ys)-pad; Wd=int((max(xs)-x0+pad)*ss); Hd=int((max(ys)-y0+pad)*ss)
    cvr=Image.new('RGBA',(Wd,Hd),(0,0,0,0)); cvb=Image.new('RGBA',(Wd,Hd),(0,0,0,0))
    for i,(x,y,ang) in enumerate(pts_angles):
        src=ring if (i+alt0)%2==0 else bar; tgt=cvr if (i+alt0)%2==0 else cvb
        rot=src.rotate(-ang,expand=True,resample=Image.BICUBIC)
        # soft contact shadow baked below each link
        tgt.alpha_composite(rot,(int((x-x0)*ss-rot.width/2),int((y-y0)*ss-rot.height/2)))
    out=Image.alpha_composite(cvr,cvb)
    out=out.resize((int(Wd/ss),int(Hd*k/ss)),Image.LANCZOS)
    return out.crop(out.getchannel('A').getbbox())
def straight_pts(n,pitch): return [(i*pitch,0,0) for i in range(n)]
def wavy_pts(n,pitch,amp,wl):
    pts=[]; s=0; x=0; X=[0]; 
    path=[]; xx=0.0; step=0.25
    cum=[0.0]; px=[0.0]; py=[0.0]
    while cum[-1]<(n-1)*pitch+1:
        nx_=px[-1]+step; ny_=amp*math.sin(2*math.pi*nx_/wl)
        cum.append(cum[-1]+math.hypot(nx_-px[-1],ny_-py[-1])); px.append(nx_); py.append(ny_)
    cum=np.array(cum)
    for i in range(n):
        s=i*pitch; j=min(np.searchsorted(cum,s),len(cum)-2)
        x=px[j]; y=py[j]; ang=math.degrees(math.atan2(py[j+1]-py[j],px[j+1]-px[j]))
        pts.append((x,y,ang))
    return pts
# ---------- cloth
def cloth(poly,col,k=0.74,t=12,ss=SS,seed=1,stitch=True,gingham=None):
    xs=[p[0] for p in poly]; ys=[p[1] for p in poly]; pad=4
    x0,y0=min(xs)-pad,min(ys)-pad
    P=[((x-x0)*ss,(y-y0)*k*ss) for x,y in poly]
    Wd=int((max(xs)-x0+pad)*ss); Hd=int((max(ys)-y0+pad)*k*ss)
    m=Image.new('L',(Wd,Hd),0); ImageDraw.Draw(m).polygon(P,fill=255)
    m=m.filter(ImageFilter.GaussianBlur(ss*1.2)).point(lambda v:255 if v>128 else 0)
    yy,xx=np.mgrid[0:Hd,0:Wd]
    rnd=np.random.RandomState(seed); n=rnd.rand(Hd//ss+1,Wd//ss+1); n=np.kron(n,np.ones((ss,ss)))[:Hd,:Wd]
    weave=0.93+0.07*(np.sin(xx/ss*1.6)*np.sin(yy/ss*1.6))+0.03*n
    g=np.zeros((Hd,Wd,3))
    for i in range(3): g[...,i]=col[i]*(1.12-0.30*yy/Hd)*weave
    if gingham:
        px=(xx/ss+x0); py=(yy/ss/k+y0); P=gingham
        bx=((px//P)%2==0); by=((py//P)%2==0)
        f=np.where(bx&by,0.78,np.where(bx|by,0.90,1.10))
        g=g*f[...,None]+ (1-f[...,None])*0
    face=Image.fromarray(np.clip(g,0,255).astype('uint8'),'RGB').convert('RGBA'); face.putalpha(m)
    # inner edge shading (puffy rim)
    inner=m.filter(ImageFilter.MinFilter(2*ss*3+1)).filter(ImageFilter.GaussianBlur(ss*4))
    rim=ImageChops.subtract(m,inner); face.paste(lerp(col,(0,0,0),0.35)+(255,),(0,0),rim.point(lambda v:int(v*0.35)))
    if stitch:
        sm=m.filter(ImageFilter.MinFilter(2*ss*11+1)); edge=ImageChops.subtract(sm,sm.filter(ImageFilter.MinFilter(2*ss*1+1)))
        d=ImageDraw.Draw(face)
        # dashed stitch: sample edge pixels
        ea=np.asarray(edge); ys_,xs_=np.nonzero(ea>128)
        for i in range(0,len(xs_),ss*13):
            cx,cy=xs_[i],ys_[i]
            if (i//(ss*13))%1==0: d.ellipse((cx-ss*1.4,cy-ss*1.4,cx+ss*1.4,cy+ss*1.4),fill=(255,245,225,255))
    gl=Image.new('L',(Wd,Hd),0); ImageDraw.Draw(gl).polygon([(0,0),(Wd*0.6,0),(Wd*0.2,Hd),(0,Hd)],fill=45); gl=ImageChops.multiply(gl.filter(ImageFilter.GaussianBlur(ss*10)),m)
    face.paste((255,255,255,255),(0,0),gl)
    o=side_extrude(face,t,lerp(col,(0,0,0),0.5),ss)
    return o.resize((o.width//ss,o.height//ss),Image.LANCZOS)

def nut3d(d,col,k=0.66,t=18,ss=SS):
    S=d*ss; h=int(S*k); cx,cy=S/2,h/2
    hexp=[(cx+S/2*math.cos(math.radians(60*i)),cy+h/2*math.sin(math.radians(60*i))) for i in range(6)]
    m=Image.new('L',(S,h),0); ImageDraw.Draw(m).polygon(hexp,fill=255)
    yy,xx=np.mgrid[0:h,0:S]; g=np.zeros((h,S,3))
    for i in range(3): g[...,i]=col[i]*(1.15-0.4*yy/h)+25*(1-xx/S)
    face=Image.fromarray(np.clip(g,0,255).astype('uint8'),'RGB').convert('RGBA'); face.putalpha(m)
    dr=ImageDraw.Draw(face)
    dr.polygon(hexp,outline=tuple(min(255,c+70) for c in col)+(255,),width=ss*3)
    for a in range(6):
        dr.line((cx,cy,hexp[a][0]*0.62+cx*0.38,hexp[a][1]*0.62+cy*0.38),fill=tuple(int(c*0.8) for c in col)+(255,),width=ss) if False else None
    rx,ry=S*0.22,h*0.22
    dr.ellipse((cx-rx*1.25,cy-ry*1.25,cx+rx*1.25,cy+ry*1.25),fill=tuple(min(255,c+40) for c in col)+(255,))
    dr.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),fill=(55,50,60,255))
    dr.ellipse((cx-rx*0.85,cy-ry*0.7,cx+rx*0.85,cy+ry*1.0),fill=(30,28,34,255))
    gl=Image.new('L',(S,h),0); ImageDraw.Draw(gl).polygon([(0,0),(S*0.7,0),(S*0.3,h*0.55),(0,h*0.55)],fill=60); gl=ImageChops.multiply(gl.filter(ImageFilter.GaussianBlur(ss*6)),m)
    face.paste((255,255,255,255),(0,0),gl)
    o=side_extrude(face,t,lerp(col,(0,0,0),0.5),ss)
    return o.resize((o.width//ss,o.height//ss),Image.LANCZOS)
