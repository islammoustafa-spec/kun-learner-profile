import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g11/cls')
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
    c={'sq':(245,140,30),'rh':(30,160,160),'pg':(140,80,190),'rs':(60,110,210),'ri':(240,90,70)}
    tri_sprite([(0,0),(230,0),(230,230),(0,230)],c['sq']).save(IC+'sq.png')
    R=[[(160,0),(320,110),(160,220),(0,110)],[(130,0),(300,150),(170,300),(0,150)],[(180,0),(360,100),(180,200),(0,100)]]
    for k,p in enumerate(R): tri_sprite(p,c['rh']).save(IC+f'rh{k}.png')
    tri_sprite([(110,0),(310,0),(420,210),(0,210)],c['pg']).save(IC+'pg0.png')
    tri_sprite([(130,0),(260,110),(130,330),(0,110)],c['pg']).save(IC+'kite.png')
    tri_sprite([(0,0),(260,260),(0,260)],c['ri']).save(IC+'ri.png')
    for k,(w,h) in enumerate([(340,190),(290,170),(380,230)]): tri_sprite([(0,0),(w,h),(0,h)],c['rs']).save(IC+f'rs{k}.png')
    tri_sprite([(0,230),(150,0),(300,230)],c['pg']).save(IC+'ot0.png')
    tri_sprite([(60,170),(360,170),(0,0)],c['pg']).save(IC+'ot1.png')
T={'sq':[('sq',0)],'rh':[('rh0',0),('rh1',0),('rh2',0)],'tz':[('pg0',0)],'oq':[('pg0',0),('kite',0)],
 'ri':[('ri',0)],'rs':[('rs0',0),('rs1',0),('rs2',0)],'ot':[('ot0',0),('ot1',0)],
 'vert':[('frog',0),('lizard',0),('owl',0)],'hm':[('hammer',0),('hammer2',0)],'sw':[('saw',0),('saw2',0)]}
def variants(t): return T.get(t,[(t,0)])
ROT={'sq':8,'rh':8,'tz':8,'oq':8,'ri':8,'rs':8,'ot':8,'vert':20,'ebus':3,'dbus':3,'cedar':3,'olive':3,'shark':8,'fish':8,'tablet':6,'laptop':4,'nplane':8,'dplane':8,'hm':10,'sw':10,'owl':6,'parrot':6,'cow':6,'horse':6}
CAP={'shark':1.9,'fish':1.5,'vert':1.5,'ebus':1.3,'dbus':1.3,'nplane':1.4,'dplane':1.4,'parrot':1.4}
BOOST={'shark':1.0,'fish':1.0,'lizard':1.0}
def sprite(t,k,size,rng,rot=None):
    n,dg=variants(t)[k%len(variants(t))]; im=icon(n)
    if dg: im=hue(im,dg)
    w,h=im.size; s=size/np.sqrt(w*h)
    cap=CAP.get(t,1.2)
    if max(w,h)*s>cap*size: s=cap*size/max(w,h)
    im=im.resize((max(1,int(w*s)),max(1,int(h*s))),Image.LANCZOS)
    if rng.random()<0.5 and t not in ('sq','rh','tz','oq','ri','rs','ot','vert'): im=im.transpose(Image.FLIP_LEFT_RIGHT)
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
261:([(['ebus'],7,1,0),(['dbus'],3,1,1)],(4,3)),
262:([(['rh'],7,1.2,0),(['tz'],3,1.2,1)],(5,2)),
263:([(['owl'],6,1,0),(['parrot'],2,1,1)],(4,2)),
264:([(['sq'],4,1,0),(['rh'],3,1,1),(['oq'],2,1,2)],(3,3)),
265:([(['cedar'],8,1,0),(['olive'],2,1,1)],(5,2)),
266:([(['shark'],5,1,0),(['fish'],2,1.2,1),(['vert'],3,1.35,2)],(4,3)),
267:([(['tablet'],7,.85,0),(['laptop'],7,.88,1)],(5,3)),
268:([(['ri'],4,1,0),(['rs'],3,1,1),(['ot'],2,1,2)],(3,3)),
269:([(['nplane'],6,1,0),(['dplane'],6,1,1)],(4,3)),
270:([(['hm'],4,1,0),(['sw'],2,1,1)],(3,2))}
KEY={261:'A all:gold|B 0|C 1|D same',262:'A 0|B 1|C same|D all:gold',263:'A same|B q|C 0:gold|D all:gold',
264:'A same|B all:gold|C 0|D 0,1:thin',265:'A 0:gold|B all:gold|C same|D q',266:'A all:gold|B 0,1:thin|C same|D 0:gold',
267:'A 1|B same|C all:gold|D 0',268:'A same|B all:gold|C 0|D 0,1:thin',269:'A 0:gold|B all:gold|C same|D q',270:'A 0|B 1|C same|D all:gold'}
def zoom_bg(path,q,hfrac=0.965,top=0.02,maxw=0.93):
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
    bg,quad=zoom_bg(rawpath(q),q); inner=inset_quad(quad,0.022)
    p=[np.array(x) for x in inner]; w_=(np.linalg.norm(p[1]-p[0])+np.linalg.norm(p[2]-p[3]))/2; h_=(np.linalg.norm(p[3]-p[0])+np.linalg.norm(p[2]-p[1]))/2
    W_=int(w_); H_=int(h_); return bg,quad,inner,(W_,H_)
def S_for(q,size,N,force):
    c,r=grid_(N,force); return min(1.0*min(size[0]/c,size[1]/r),330)
def items_for(q):
    spec,force=SPEC[q]; bg,quad,inner,size=scene_geom(q); N=sum(s[1] for s in spec)
    S=S_for(q,size,N,force)
    def ok(its,sh=0.88):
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
        if sd>q and (sd-q)%60==0 and best is None: S*=0.95; print(q,'shrink S',S)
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
