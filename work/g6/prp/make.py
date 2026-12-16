import numpy as np, math, sys
from PIL import Image, ImageDraw, ImageFilter
R='/home/user/kun-learner-profile/'
S=3.2
DATA={211:(2,6,4,12,10),212:(3,15,6,30,8),213:(4,10,8,20,12),214:(5,8,10,16,25),215:(6,9,8,12,14),
216:(3,7,6,14,15),217:(4,6,10,15,18),218:(8,12,14,21,22),219:(6,15,10,25,16),220:(2,7,4,14,8)}
ANS={211:30,212:40,213:30,214:40,215:21,216:35,217:27,218:33,219:40,220:28}
Q={211:[(418,52),(724,48),(722,360),(414,362)],212:[(448,52),(724,48),(724,380),(448,376)],
213:[(437,57),(660,50),(654,360),(408,332)],214:[(392,72),(708,62),(708,345),(392,350)],
215:[(462,52),(735,50),(720,365),(456,334)],216:[(490,50),(735,46),(725,350),(485,345)],
217:[(445,58),(733,55),(730,368),(440,362)],218:[(472,50),(730,48),(722,378),(466,355)],
219:[(442,75),(720,70),(710,382),(436,370)],220:[(406,80),(730,70),(728,368),(400,362)]}
def sphere(d,col):
    n=d*4; y,x=np.mgrid[:n,:n]; c=n/2; r=n/2-2
    dx=(x-c)/r; dy=(y-c)/r; rr=dx*dx+dy*dy; m=rr<=1
    z=np.sqrt(np.clip(1-rr,0,1)); lx,ly,lz=-0.4,-0.5,0.77
    dif=np.clip(dx*lx+dy*ly+z*lz,0,1); spec=np.clip(dif,0,1)**30
    base=np.array(col,float)
    img=np.zeros((n,n,4)); 
    for k in range(3): img[...,k]=np.clip(base[k]*(0.45+0.65*dif)+255*spec*0.7,0,255)
    edge=np.clip((1-np.sqrt(rr))*r/2,0,1)
    img[...,3]=m*edge*255
    return Image.fromarray(img.astype('uint8'),'RGBA').resize((d,d),Image.LANCZOS)
def pad(n): return math.ceil(n/5)
def layout(n,p,x0,x1,ytop,ybot,col):
    out=[]
    rows=pad(n); 
    # grid of rows of five, centred in cell
    w=min(5,n)*p; h=rows*p
    cx=(x0+x1)/2-w/2; cy=(ytop+ybot)/2-h/2
    for i in range(n):
        r,c=divmod(i,5); out.append((cx+c*p, cy+r*p))
    return out
def card(q,ans=None):
    a1,b1,a2,b2,x=DATA[q]
    W=1000
    pts=Q[q]; w=(math.dist(pts[0],pts[1])+math.dist(pts[3],pts[2]))/2; h=(math.dist(pts[0],pts[3])+math.dist(pts[1],pts[2]))/2
    H=int(W*h/w); sc=2
    L=Image.new('RGBA',(W*sc,H*sc),(0,0,0,0)); dr=ImageDraw.Draw(L)
    m=int(W*.12); top=int(H*.09); bot=H-int(H*.09)
    need=[max(pad(a1),pad(b1),2),max(pad(a2),pad(b2),2),max(pad(x),2)]
    if ans: need[2]=max(need[2],pad(ans))
    cw=(W-2*m)/2
    p=min((bot-top-30)/sum(need)*0.96, cw/5.8, 120)
    rowh=[nn*p+10 for nn in need]; tot=sum(rowh); scale=(bot-top)/tot; rowh=[r*scale for r in rowh]
    ys=[top]; 
    for r in rowh: ys.append(ys[-1]+r)
    mid=W/2
    line=(120,110,160,200)
    dr.line([(mid*sc,top*sc),(mid*sc,bot*sc)],fill=line,width=8)
    for y in ys: dr.line([(m*sc,y*sc),((W-m)*sc,y*sc)],fill=line,width=8)
    d=int(p*0.78)
    yel=(254,196,40); ind=(70,60,140)
    sy=sphere(d*sc,yel); si=sphere(d*sc,ind)
    shadow=Image.new('RGBA',L.size,(0,0,0,0))
    def put(pos,sp):
        for (px,py) in pos:
            X=int((px+(p-d)/2)*sc); Y=int((py+(p-d)/2)*sc)
            sd=Image.new('RGBA',(d*sc,d*sc),(0,0,0,0)); ImageDraw.Draw(sd).ellipse((0,0,d*sc,d*sc),fill=(40,30,70,70))
            shadow.paste(sd,(X+int(5*sc/2),Y+int(7*sc/2)),sd)
            L.alpha_composite(sp,(X,Y))
    cells=[(a1,0,0),(b1,1,0),(a2,0,1),(b2,1,1),(x,0,2)]
    allpos=[]
    for n,c,r in cells:
        x0=m+c*cw if c==0 else mid; x1=mid if c==0 else W-m
        allpos.append((layout(n,p,x0,x1,ys[r],ys[r+1],None),sy if c==0 else si))
    # shadows first
    shl=Image.new('RGBA',L.size,(0,0,0,0)); 
    for pos,sp in allpos:
        for (px,py) in pos:
            X=int((px+(p-d)/2)*sc); Y=int((py+(p-d)/2)*sc)
            ImageDraw.Draw(shl).ellipse((X+8,Y+14,X+d*sc+8,Y+d*sc+14),fill=(40,30,70,80))
    shl=shl.filter(ImageFilter.GaussianBlur(7)); 
    base=Image.new('RGBA',L.size,(0,0,0,0)); base.alpha_composite(L); L2=Image.alpha_composite(shl,Image.new('RGBA',L.size,(0,0,0,0)))
    L2.alpha_composite(L)  # lines + (no dots yet)
    for pos,sp in allpos:
        for (px,py) in pos:
            X=int((px+(p-d)/2)*sc); Y=int((py+(p-d)/2)*sc); L2.alpha_composite(sp,(X,Y))
    # empty box / answer box in row 3 right
    bx0=mid+cw*0.12; bx1=W-m-cw*0.12; by0=ys[2]+rowh[2]*0.12; by1=ys[3]-rowh[2]*0.12
    dr2=ImageDraw.Draw(L2)
    if ans is None:
        # dashed rounded box
        def dashed(box,col,wid,dash=34,gap=22):
            x0,y0,x1,y1=[v*sc for v in box]
            pts=[(x0,y0),(x1,y0),(x1,y1),(x0,y1),(x0,y0)]
            for (ax,ay),(bx,by) in zip(pts,pts[1:]):
                Lg=math.dist((ax,ay),(bx,by)); t=0
                while t<Lg:
                    t2=min(t+dash*sc,Lg)
                    dr2.line([(ax+(bx-ax)*t/Lg,ay+(by-ay)*t/Lg),(ax+(bx-ax)*t2/Lg,ay+(by-ay)*t2/Lg)],fill=col,width=wid)
                    t=t2+gap*sc
        dashed((bx0,by0,bx1,by1),(60,50,106,255),int(10*sc/2))
    else:
        pos=layout(ans,p,mid,W-m,ys[2],ys[3],None)
        for (px,py) in pos:
            X=int((px+(p-d)/2)*sc); Y=int((py+(p-d)/2)*sc); L2.alpha_composite(si,(X,Y))
        xs=[px for px,py in pos]; ys_=[py for px,py in pos]; pd=(p-d)/2; g=p*0.3
        bx0=min(xs)+pd-g; bx1=max(xs)+pd+d+g; by0=min(ys_)+pd-g; by1=max(ys_)+pd+d+g
        # gold glow frame
        glow=Image.new('RGBA',L.size,(0,0,0,0)); gd=ImageDraw.Draw(glow)
        gd.rounded_rectangle([bx0*sc,by0*sc,bx1*sc,by1*sc],radius=30*sc,outline=(255,190,30,255),width=22*sc//2)
        gb=glow.filter(ImageFilter.GaussianBlur(14*sc//2)); L2=Image.alpha_composite(L2,gb); L2=Image.alpha_composite(L2,glow)
    return L2.resize((W,H),Image.LANCZOS)
def coeffs(src,dst):
    A=[];B=[]
    for (x,y),(u,v) in zip(dst,src):
        A.append([x,y,1,0,0,0,-u*x,-u*y]);A.append([0,0,0,x,y,1,-v*x,-v*y]);B+= [u,v]
    return np.linalg.solve(np.array(A,float),np.array(B,float)).tolist()
def compose(q,ans=None,out=None,raw=None):
    bg=Image.open(R+f'work/raw/{raw or "prp%d.png"%q}').convert('RGBA'); bw,bh=bg.size; f=bw/800
    c=card(q,ans); W,H=c.size
    dst=[(x*f,y*f) for x,y in Q[q]]
    src=[(0,0),(W,0),(W,H),(0,H)]
    layer=c.transform(bg.size,Image.PERSPECTIVE,coeffs(src,dst),Image.BICUBIC)
    res=Image.alpha_composite(bg,layer).convert('RGB').resize((1672,941),Image.LANCZOS)
    res.save(out,'WEBP',quality=90)
if __name__=='__main__':
    for q in range(211,221):
        compose(q,None,R+f'output/grade 6/PRP/q{q}.webp')
