import numpy as np, random, math, json, sys
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
def cards(a):
    f=a.astype(float); mn=f.min(2); sat=f.max(2)-mn
    m=(mn>190)&(sat<50)
    m=ndi.binary_opening(m,iterations=6); m=ndi.binary_closing(m,iterations=8); m=ndi.binary_fill_holes(m)
    lab,n=ndi.label(m)
    objs=ndi.find_objects(lab); sz=ndi.sum(m,lab,range(1,n+1))
    idx=np.argsort(sz)[::-1][:3]
    out=[]
    for i in idx:
        sl=objs[i]; y0,y1,x0,x1=sl[0].start,sl[0].stop,sl[1].start,sl[1].stop
        sub=(lab[sl]==i+1)
        # robust edges: rows/cols with >80% fill
        cols=np.where(sub.mean(0)>0.5)[0]; rows=np.where(sub.mean(1)>0.5)[0]
        out.append((x0+cols[0],x0+cols[-1],y0+rows[0],y0+rows[-1]))
    return sorted(out)
def badge_bottom(a,box):
    x0,x1,y0,y1=box; s=a[y0:y1,x0:x1].astype(float); sat=s.max(2)-s.min(2)
    ys=np.where((sat>110).sum(1)>3)[0]
    ys=ys[ys<(y1-y0)*0.6]
    return y0+ys.max() if len(ys) else y0+int((y1-y0)*.3)
def layout(n,style,w,h,rng):
    """positions in px relative to face box centre origin top-left; returns (pts,r)"""
    if style=='line':
        r=0.036*w; pitch=2.28*r; xs=[w/2+(i-(n-1)/2)*pitch for i in range(n)]
        return [(x,h/2) for x in xs],r
    if style in('big','spread'):
        r=0.105*w if style=='big' else 0.08*w
        dmin=2.45*r if style=='big' else 2.6*r
        for att in range(60):
            pts=[]
            for t in range(20000):
                x=rng.uniform(r,w-r); y=rng.uniform(r,h-r)
                if all((x-p[0])**2+(y-p[1])**2>=dmin**2 for p in pts): pts.append((x,y))
                if len(pts)==n: break
            if len(pts)==n: return pts,r
            if dmin<=2.12*r+1e-6 and att>40: raise SystemExit('layout fail')
            dmin=max(dmin*0.98,2.12*r)
    r=0.08*w; pitch=0.22*w
    cols=3 if n<=9 else 4
    rows=math.ceil(n/cols); pts=[]; k=n
    for rr in range(rows):
        c=min(cols,k); k-=c
        for cc in range(c):
            pts.append((w/2+(cc-(c-1)/2)*pitch, h/2+(rr-(rows-1)/2)*pitch*1.0))
    return pts,r
def draw(im,box,fy0,n,style,seed):
    global _st; _st=style
    x0,x1,y0,y1=map(int,box); w=x1-x0; 
    fx0=x0+0.10*w; fw=0.80*w; fy0=fy0+(0.05 if style=='big' else 0.10)*w; fy1=y1-0.08*w; fh=fy1-fy0
    rng=random.Random(seed); pts,r=layout(n,style,fw,fh,rng)
    S=3; W,H=im.size; pad=int(w*0.1)
    cx0,cy0=int(x0),int(y0); cw,ch=int(x1-x0),int(y1-y0)
    # layers
    sh=Image.new('L',(cw*S,ch*S),0); dl=np.zeros((ch*S,cw*S,3),float); al=np.zeros((ch*S,cw*S),float)
    from PIL import ImageDraw
    d=ImageDraw.Draw(sh)
    for (px,py) in pts:
        X=(fx0+px-cx0)*S; Y=(fy0+py-cy0)*S; R=r*S
        d.ellipse((X-R+R*.12,Y-R+R*.2,X+R+R*.12,Y+R+R*.2),fill=150)
    sh=sh.filter(ImageFilter.GaussianBlur(float(r*S*0.12))); shn=np.asarray(sh).astype(float)/255
    for (px,py) in pts:
        X=(fx0+px-cx0)*S; Y=(fy0+py-cy0)*S; R=r*S
        a0=max(int(Y-R-3),0);a1=min(int(Y+R+3),ch*S);b0=max(int(X-R-3),0);b1=min(int(X+R+3),cw*S)
        yy,xx=np.mgrid[a0:a1,b0:b1].astype(float)
        dist=np.hypot(xx-X,yy-Y); m=np.clip(R-dist,0,1.5)/1.5
        u=(xx-X)/R; v=(yy-Y)/R; z=np.sqrt(np.clip(1-u*u-v*v,0,1))
        L=np.array([-0.4,-0.55,0.73]); L/=np.linalg.norm(L)
        dif=np.clip(u*L[0]+v*L[1]+z*L[2],0,1)
        base=np.array([28,100,225.]); dark=np.array([12,40,140.])
        col=dark+(base-dark)*dif[...,None]**0.8
        spec=np.clip((dif-0.86)/0.14,0,1)**2*0.9
        rim=np.clip((u*0.4+v*0.5),0,1)*(1-z)*0.35
        col=col*(1+rim[...,None]*0.2)+spec[...,None]*(255-col)
        sel=m>0
        sub=dl[a0:a1,b0:b1]; sa=al[a0:a1,b0:b1]
        sub[sel]=col[sel]*m[sel][...,None]+sub[sel]*(1-m[sel][...,None]); sa[sel]=np.maximum(sa[sel],m[sel])
    reg=np.asarray(im.crop((cx0,cy0,cx0+cw,cy0+ch)).resize((cw*S,ch*S),Image.LANCZOS)).astype(float)
    # shadow: only on white card (multiply)
    reg=reg*(1-0.38*shn[...,None]*np.array([1,0.9,0.6])*0.9)
    reg=reg*(1-al[...,None])+dl
    out=Image.fromarray(reg.clip(0,255).astype('uint8')).resize((cw,ch),Image.LANCZOS)
    im.paste(out,(cx0,cy0))
OVR={'003':[(435,935,325,1126),(1023,1529,325,1126),(1617,2118,325,1126)],'004':[(273,856,246,1126),(977,1569,246,1126),(1685,2255,246,1126)]}
SPEC={'001':[(9,''),(3,''),(5,'')],'002':[(6,''),(8,''),(4,'')],'003':[(7,''),(5,''),(9,'')],
'004':[(10,''),(8,''),(6,'')],'005':[(11,''),(12,''),(10,'')],'006':[(9,''),(8,'big'),(7,'')],
'007':[(13,'spread'),(12,''),(14,'')],'008':[(15,''),(14,''),(13,'big')],'009':[(12,'line'),(13,''),(11,'')],
'APP1':[(4,''),(8,''),(2,'')]}
def make(k,spec=None,src=None,out=None,glow=None):
    im=Image.open(src or f'work/raw/mag{k}.png').convert('RGB'); a=np.asarray(im)
    bx=cards(a); bx=OVR.get(k,bx); assert len(bx)==3,bx
    for i,(box,(n,st)) in enumerate(zip(bx,spec or SPEC[k])):
        draw(im,box,badge_bottom(a,box),n,st,seed=sum(map(ord,k))%97+i)
    return im,bx
if __name__=='__main__':
    for k in sys.argv[1:]:
        im,bx=make(k); print(k,bx); im.save(f'/tmp/claude-0/s/365946204365/scratchpad/d{k}.png')
