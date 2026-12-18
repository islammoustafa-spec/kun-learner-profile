import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g10/con_')
from lib import *
import lib, math
def band2(png,y0,h=720,patch=None):
    im=Image.open(RAW+png).convert('RGB')
    if patch:
        for (x,y,w,hh,dx) in patch:
            src=im.crop((x+dx,y,x+dx+w,y+hh)); m=Image.new('L',(w,hh),0); ImageDraw.Draw(m).rectangle((12,12,w-12,hh-12),fill=255)
            im.paste(src,(x,y),m.filter(ImageFilter.GaussianBlur(8)))
    return im.crop((0,y0,2560,y0+h)).resize((W,PH),Image.LANCZOS)
def two(bg,y0,patch=None):
    cv=Image.new('RGB',(W,H),(60,50,106)); b=band2(bg,y0,patch=patch); cv.paste(b,(0,0)); cv.paste(b,(0,H-PH)); return cv
def gcell(grid,pos,thr=40,w=2048):
    im=Image.open(RAW+grid).convert('RGBA'); h=im.size[0]//2; r,c=divmod(pos,2)
    t=im.crop((c*h,r*h,(c+1)*h,(r+1)*h)); a=np.asarray(t)[...,3]; ys,xs=np.where(a>thr)
    return t.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
def X(i): return gcell('g10con_gridX_nobg.png',i)
def T(i): return gcell('g10con_gridT_nobg.png',i)
def Zc(i):
    return gcell('g10con_gridZ_nobg.png',i,thr=25)
SHELL=gcell('g10con_gridS_nobg.png',0)
C9=[gcell('g9con_gridC_nobg.png',i) for i in range(2)]
SCALE,QM=C9
def ell(cv,o,cx,yb,sa=75):
    w=o.width*0.62; hh=max(14,o.height*0.05)
    m=Image.new('L',cv.size,0); ImageDraw.Draw(m).ellipse((cx-w/2+10,yb-hh*0.6,cx+w/2+10,yb+hh*1.0),fill=sa)
    m=m.filter(ImageFilter.GaussianBlur(max(8,hh*0.6))); cv.paste((90,90,100),(0,0),m)
def glowbg(cv,objs,pad=60):
    x0=min(x-o.width/2 for o,x,y in objs); x1=max(x+o.width/2 for o,x,y in objs)
    y0=min(y-o.height for o,x,y in objs); y1=max(y for o,x,y in objs)
    m=Image.new('L',(1024,1024),0); ImageDraw.Draw(m).ellipse((x0-pad,y0-pad,x1+pad,y1+pad),fill=120)
    m=m.filter(ImageFilter.GaussianBlur(45)); cv.paste((255,205,60),(0,0),m)
SIZES={}
def group(items,name,glow=False,cy=512,pile=False,sa=55):
    objs=[(o,x+o.width/2,y+o.height) for o,x,y in centered(items,cy=cy)]
    x0=min(cx-o.width/2 for o,cx,yb in objs); x1=max(cx+o.width/2 for o,cx,yb in objs); y0=min(yb-o.height for o,cx,yb in objs); y1=max(yb for o,cx,yb in objs)
    SIZES[name]=(round(x1-x0),round(y1-y0))
    cv=Image.new('RGB',(1024,1024),BG)
    if glow: glowbg(cv,objs,pad=50)
    if pile: ell(cv,Image.new('RGBA',(int(x1-x0),int(objs[0][0].height*1.3))),(x0+x1)/2,y1-10,sa=70)
    else:
        for o,cx,yb in objs: ell(cv,o,cx,yb,sa=sa)
    for o,cx,yb in sorted(objs,key=lambda t:t[2]): cv.paste(o,(int(cx-o.width/2),int(yb-o.height)),o)
    save_tile(cv,name)
def one(o,name,w=None,h=None,**k):
    if h: o=toh(o,h)
    if w: o=tow(o,w)
    group([(o,0,0)],name,**k)
def grid(ic,rows,px,py): return [(ic,i*px,r*py) for r,n in enumerate(rows) for i in range(n)]
# --- flat card with pattern
def card(w,d,col,k=0.7,t=10,pat=True,rad=8,ss=3):
    W2,D2=w*ss,d*ss
    f=Image.new('RGBA',(W2,D2),(0,0,0,0)); dr=ImageDraw.Draw(f)
    dr.rounded_rectangle((0,0,W2-1,D2-1),rad*ss,fill=col+(255,))
    lt=tuple(min(255,int(c*1.25+30)) for c in col)
    dr.rounded_rectangle((8*ss,8*ss,W2-8*ss,D2-8*ss),rad*ss,outline=(255,213,97,255),width=3*ss)
    if pat:
        cx,cy=W2/2,D2/2; r=min(W2,D2)*0.22
        dr.polygon([(cx,cy-r),(cx+r*0.75,cy),(cx,cy+r),(cx-r*0.75,cy)],fill=(255,213,97,255))
        dr.polygon([(cx,cy-r*0.5),(cx+r*0.38,cy),(cx,cy+r*0.5),(cx-r*0.38,cy)],fill=lt+(255,))
    fs=f.resize((w*ss,int(d*k*ss)),Image.LANCZOS)
    a=fs.getchannel('A'); dark=tuple(int(c*0.55) for c in col)
    H2=fs.height+t*ss; cv=Image.new('RGBA',(w*ss,H2),(0,0,0,0))
    edge=Image.new('RGBA',(w*ss,H2),dark+(255,)); m=Image.new('L',(w*ss,H2),0); m.paste(a,(0,t*ss)); cv.paste(edge,(0,0),m)
    cv.paste(fs,(0,0),fs)
    gl=Image.new('L',cv.size,0); ImageDraw.Draw(gl).polygon([(0,0),(cv.width*0.6,0),(cv.width*0.25,fs.height),(0,fs.height)],fill=55)
    gl=ImageChops.multiply(gl.filter(ImageFilter.GaussianBlur(6*ss)),a.__class__.new('L',cv.size,0)) if False else gl.filter(ImageFilter.GaussianBlur(6*ss))
    mm=Image.new('L',cv.size,0); mm.paste(a,(0,0)); gl=ImageChops.multiply(gl,mm)
    cv.paste((255,255,255,255),(0,0),gl)
    return cv.resize((w,(H2)//ss),Image.LANCZOS)
def marble(d,col,ss=3):
    S=d*ss; yy,xx=np.mgrid[0:S,0:S]; cx=cy=S/2; r=S/2-1
    dist=np.sqrt((xx-cx)**2+(yy-cy)**2)/r; m=dist<=1
    nx=(xx-cx)/r; ny=(yy-cy)/r; nz=np.sqrt(np.clip(1-nx**2-ny**2,0,1))
    lx,ly,lz=-0.45,-0.55,0.7; n=np.sqrt(lx*lx+ly*ly+lz*lz); lx,ly,lz=lx/n,ly/n,lz/n
    dif=np.clip(nx*lx+ny*ly+nz*lz,0,1)
    spec=np.clip(nx*lx+ny*ly+nz*lz,0,1)**28
    rim=np.clip(1-nz,0,1)**2*0.35
    img=np.zeros((S,S,4),float)
    for i in range(3): img[...,i]=col[i]*(0.35+0.75*dif)+255*spec*0.9+rim*col[i]*0.3
    img[...,3]=m*255
    im=Image.fromarray(np.clip(img,0,255).astype('uint8'),'RGBA')
    a=im.getchannel('A').filter(ImageFilter.GaussianBlur(0.8)); im.putalpha(a)
    return im.resize((d,d),Image.LANCZOS)
def washer(w,col=(170,175,190),k=0.55,t=12,ss=3):
    S=w*ss; h=int(S*k); T=t*ss
    cv=Image.new('RGBA',(S,h+T),(0,0,0,0)); dr=ImageDraw.Draw(cv)
    dark=tuple(int(c*0.5) for c in col)
    for y in range(T,-1,-2): pass
    dr.ellipse((0,T,S-1,h+T-1),fill=dark+(255,)); dr.rectangle((0,h//2,S,h//2+T),fill=None)
    # side wall
    dr.rectangle((0,h//2,S-1,h//2+T),fill=dark+(255,))
    dr.ellipse((0,T,S-1,h+T-1),fill=dark+(255,))
    dr.ellipse((0,0,S-1,h-1),fill=tuple(min(255,c+40) for c in col)+(255,))
    dr.ellipse((S*0.03,h*0.03,S*0.97,h*0.97),fill=col+(255,))
    hole=(S*0.30,h*0.30,S*0.70,h*0.70)
    dr.ellipse(hole,fill=dark+(255,))
    dr.ellipse((hole[0]+S*0.02,hole[1]+h*0.05,hole[2]-S*0.02,hole[3]),fill=(70,70,80,255))
    dr.ellipse(hole,outline=tuple(min(255,c+60) for c in col)+(255,),width=ss)
    return cv.resize((w,(h+T)//ss),Image.LANCZOS)
