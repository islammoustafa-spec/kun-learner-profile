import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g10/cls')
from build import *
import colorsys
FONT='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
INDIGO=(60,50,106)
# ---------- triangles in code (bevelled 3D) ----------
PAL=[(224,60,60),(245,140,30),(250,200,40),(70,170,80),(30,160,160),(60,110,210),(140,80,190)]
def tri_sprite(pts,col,S=3):
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; pad=30
    W=int(max(xs)-min(xs))+2*pad; H=int(max(ys)-min(ys))+2*pad
    pp=[((x-min(xs)+pad)*S,(y-min(ys)+pad)*S) for x,y in pts]
    m=Image.new('L',(W*S,H*S),0); ImageDraw.Draw(m).polygon(pp,fill=255)
    m=m.resize((W,H),Image.LANCZOS); a=np.asarray(m).astype(float)/255
    inside=a>0.5; d=ndi.distance_transform_edt(inside)
    h=np.minimum(d,16)/16.0; h=ndi.gaussian_filter(h,2.0)
    gy,gx=np.gradient(h); nz=1.0; n=np.sqrt(gx**2*60+gy**2*60+nz**2)
    nx,ny,nzz=-gx*7.7/n,-gy*7.7/n,nz/n
    L=np.array([-0.5,-0.6,0.62]); L/=np.linalg.norm(L)
    dif=np.clip(nx*L[0]+ny*L[1]+nzz*L[2],0,1)
    R=2*(nx*L[0]+ny*L[1]+nzz*L[2])*nzz-L[2]; spec=np.clip(R,0,1)**30*0.55
    c=np.array(col,float)/255
    sh=0.55+0.6*dif
    rgb=np.clip(c[None,None,:]*sh[...,None]+spec[...,None],0,1)
    out=np.dstack([rgb*255,a*255]).astype('uint8'); return Image.fromarray(out,'RGBA')
def make_shapes():
    cols={'sq':(245,140,30),'rh':(30,160,160),'pg':(140,80,190),'rc':(60,110,210)}
    tri_sprite([(0,0),(230,0),(230,230),(0,230)],cols['sq']).save(IC+'sq.png')
    for k,(w,h) in enumerate([(380,210),(330,170),(420,250)]): tri_sprite([(0,0),(w,0),(w,h),(0,h)],cols['rc']).save(IC+f'rc{k}.png')
    R=[[(160,0),(320,110),(160,220),(0,110)],[(130,0),(300,150),(170,300),(0,150)],[(180,0),(360,100),(180,200),(0,100)]]
    for k,p in enumerate(R): tri_sprite(p,cols['rh']).save(IC+f'rh{k}.png')
    P=[[(100,0),(420,0),(320,210),(0,210)],[(0,0),(300,0),(400,220),(100,220)]]
    for k,p in enumerate(P): tri_sprite(p,cols['pg']).save(IC+f'pg{k}.png')
T={'sq':[('sq',0)],'rc':[('rc0',0),('rc1',0),('rc2',0)],'oq':[('rh0',0),('pg1',0)],'other':[('maple',0),('birch',0)],'mam':[('fox',0),('rabbit',0)],'vert':[('frog',0),('owl',0),('lizard',0)]}
def variants(t): return T.get(t,[(t,0)])
ROT={'sq':8,'rc':8,'oq':8,'tiger':6,'lion':6,'oak':40,'other':40,'penguin':6,'seagull':8,'cactus':4,'aloe':4,'bat':10,'mam':6,'vert':20,'canoe':8,'kayak':8,'lemon':30,'orange':40,'banana':25,'foal':6,'bighorse':6,'trumpet':20,'flute':25,'pigeon':6,'parrot':6}
def sprite(t,k,size,rng,rot=None):
    n,dg=variants(t)[k%len(variants(t))]; im=icon(n)
    if dg: im=hue(im,dg)
    w,h=im.size; s=size/np.sqrt(w*h)
    if max(w,h)*s>1.2*size: s=1.2*size/max(w,h)
    im=im.resize((max(1,int(w*s)),max(1,int(h*s))),Image.LANCZOS)
    if rng.random()<0.5 and t not in ('sq','rc','oq','vert','other'): im=im.transpose(Image.FLIP_LEFT_RIGHT)
    a=rot if rot is not None else rng.uniform(-ROT.get(t,8),ROT.get(t,8))
    if a: im=im.rotate(a,expand=True,resample=Image.BICUBIC)
    return im
FG={10:(5,2),14:(5,3),12:(4,3),8:(4,2),6:(3,2),9:(3,3)}
def grid_(N,force=None):
    return force or FG.get(N) or grid_for(N)
JIT=.06
def make(spec,cw,ch,seed,S,force=None):
    """spec: list of (types,count,scale,group)"""
    rng=random.Random(seed); N=sum(s[1] for s in spec); c,r=grid_(N,force)
    cells=[(i,j) for i in range(c) for j in range(r)]; rng.shuffle(cells); cells=cells[:N]
    cwc,chc=cw/c,ch/r
    pos=[((i+.5)*cwc+rng.uniform(-JIT,JIT)*cwc,(j+.5)*chc+rng.uniform(-JIT,JIT)*chc) for i,j in cells]
    seq=[]
    for gi,(types,cnt,sc,g) in enumerate(spec):
        for q in range(cnt): seq.append((g,types[q%len(types)],sc,q))
    rng.shuffle(seq); items=[]
    for (g,t,sc,q),(x,y) in zip(seq,pos):
        items.append(dict(g=g,t=t,sp=sprite(t,q,S*sc,rng),x=x,y=y))
    return items
SPEC={
261:([(['tiger'],6,1,0),(['lion'],3,1,1)],None),
262:([(['oak'],6,1,0),(['other'],4,1,1)],None),
263:([(['penguin'],6,1,0),(['seagull'],2,1,1)],None),
264:([(['sq'],4,1,0),(['rc'],3,1,1),(['oq'],2,1,2)],None),
265:([(['cactus'],8,1,0),(['aloe'],2,1,1)],None),
266:([(['bat'],5,.8,0),(['mam'],2,1.1,1),(['vert'],3,1,2)],None),
267:([(['canoe'],7,.85,0),(['kayak'],7,.85,1)],None),
268:([(['lemon'],4,1,0),(['orange'],3,1,1),(['banana'],2,1,2)],None),
269:([(['foal'],6,.8,0),(['bighorse'],6,1,1)],None),
270:([(['trumpet'],4,1,0),(['flute'],2,1,1)],None)}
KEY={261:'A all:gold|B 0|C 1|D same',262:'A 0|B 1|C same|D all:gold',263:'A same|B q|C 0:gold|D all:gold',
264:'A same|B all:gold|C 0|D 0,1:thin',265:'A 0:gold|B all:gold|C same|D q',266:'A all:gold|B 0,1:thin|C same|D 0:gold',
267:'A 1|B same|C all:gold|D 0',268:'A same|B all:gold|C 0|D 0,1:thin',269:'A 0:gold|B all:gold|C same|D q',270:'A 0|B 1|C same|D all:gold'}
def zoom_bg(path,q,hfrac=0.90,top=0.045,maxw=0.84):
    raw=Image.open(path).convert('RGB'); bg=raw.resize((1672,941),Image.LANCZOS)
    quad,m=detect_quad(bg,q); xs=[p[0] for p in quad]; ys=[p[1] for p in quad]
    cw,chh=max(xs)-min(xs),max(ys)-min(ys)
    z=min(hfrac*941/chh,maxw*1672/cw); ww,wh=1672/z,941/z
    cx=(min(xs)+max(xs))/2; x0=cx-ww/2; y0=min(ys)-top*wh
    x0=min(max(x0,0),1672-ww); y0=min(max(y0,0),941-wh)
    k=raw.size[0]/1672
    out=raw.resize((1672,941),Image.LANCZOS,box=(x0*k,y0*k,(x0+ww)*k,(y0+wh)*k))
    quad=[((x-x0)*z,(y-y0)*z) for x,y in quad]
    print(q,'zoom',round(z,2),'card',[tuple(int(v) for v in p) for p in (quad[0],quad[2])],'upscale vs raw',round(z/k,2)); return out,quad
def scene_geom(q):
    bg,quad=zoom_bg(rawpath(q),q); inner=inset_quad(quad,0.04)
    p=[np.array(x) for x in inner]; w_=(np.linalg.norm(p[1]-p[0])+np.linalg.norm(p[2]-p[3]))/2; h_=(np.linalg.norm(p[3]-p[0])+np.linalg.norm(p[2]-p[1]))/2
    W_=int(w_); H_=int(h_); return bg,quad,inner,(W_,H_)
def S_for(q,size,N,force):
    c,r=grid_(N,force); return min(0.9*min(size[0]/c,size[1]/r),215)
def items_for(q):
    spec,force=SPEC[q]; bg,quad,inner,size=scene_geom(q); N=sum(s[1] for s in spec)
    S=S_for(q,size,N,force)
    def ok(its,sh=0.8):
        bs=[(i['x']-i['sp'].width*sh/2,i['y']-i['sp'].height*sh/2,i['x']+i['sp'].width*sh/2,i['y']+i['sp'].height*sh/2) for i in its]
        if any(b[0]<4 or b[1]<4 or b[2]>size[0]-4 or b[3]>size[1]-4 for b in [(i['x']-i['sp'].width/2,i['y']-i['sp'].height/2,i['x']+i['sp'].width/2,i['y']+i['sp'].height/2) for i in its]): return False
        for a in range(len(bs)):
            for b in range(a+1,len(bs)):
                A,B=bs[a],bs[b]
                if A[0]<B[2] and B[0]<A[2] and A[1]<B[3] and B[1]<A[3]: return False
        # mixed: no row/column of 4+ items of one group
        return True
    best=None
    for sd in range(q,q+1200):
        if sd>q and (sd-q)%200==0 and best is None: S*=0.94; print(q,'shrink S',S)
        its=make(spec,size[0],size[1],sd,S,force)
        if not ok(its): continue
        # mixing: count adjacent same-group neighbours (distance<1.3 cell)
        c_,r_=grid_(N,force); cw=size[0]/c_
        same=sum(1 for a in range(N) for b in range(a+1,N) if its[a]['g']==its[b]['g'] and ((its[a]['x']-its[b]['x'])**2+(its[a]['y']-its[b]['y'])**2)**.5<1.3*cw)
        rows={}
        for it in its: rows.setdefault(int(it['y']/(size[1]/r_)),[]).append(it['g'])
        mono=sum(1 for v in rows.values() if len(v)>=3 and len(set(v))==1)
        same+=6*mono
        if best is None or same<best[0]: best=(same,its,sd)
        if same<=N//3 and sd>q+20: break
    print(q,'seed',best[2],'same-adj',best[0]); return best[1],size
