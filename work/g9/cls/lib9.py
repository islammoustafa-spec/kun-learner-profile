import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g9/cls')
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
def make_tris():
    rng=random.Random(5)
    cols=PAL[:]; rng.shuffle(cols)
    for i in range(7):
        a,b=[(300,200),(280,230),(320,190),(260,260),(300,240),(340,210),(270,200)][i]
        pts=[(0,0),(a,0),(0,b)]
        k=[0,1,2,3,0,2,1][i]
        for _ in range(k): pts=[(-y,x) for x,y in pts]   # rotate 90
        if i in(4,5): pts=[(-x,y) for x,y in pts]
        tri_sprite(pts,cols[i]).save(IC+f'triR{i}.png')
    O=[[(0,294),(340,294),(170,0)],[(0,330),(200,330),(150,0)],[(0,130),(360,130),(170,0)]]  # equilateral, tall acute scalene, flat obtuse
    oc=[PAL[5],PAL[0],PAL[3]]
    for i,p in enumerate(O):
        tri_sprite(p,oc[i]).save(IC+f'triO{i}.png')
# ---------- sprite catalogue ----------
T={'car':[('car',0),('car',200),('car',100)],'moto':[('moto',0),('moto',140),('moto',-100)],
 'shirt':[('shirt',0),('shirt',120),('shirt',-120),('shirt',40)],'book':[('book',0),('book',150)],
 'tulip':[('tulip',0),('tulip',35),('tulip',-30),('tulip',0),('tulip',20)],
 'triR':[(f'triR{i}',0) for i in range(7)],'triO':[(f'triO{i}',0) for i in range(3)]}
def variants(t): return T.get(t,[(t,0)])
ROT={'triR':12,'triO':12,'car':10,'moto':10,'shirt':12,'book':14,'tulip':35,'daisy':35,'hammer':40,'wrench':40,'trowel':40,'mallet':40,'rake':40,'spatula':40,'wtrowel':40,'socks':10,'scarf':10,'hat':10}
def sprite(t,k,size,rng,rot=None):
    n,dg=variants(t)[k%len(variants(t))]; im=icon(n)
    if dg: im=hue(im,dg)
    w,h=im.size; s=size/np.sqrt(w*h)
    if max(w,h)*s>1.2*size: s=1.2*size/max(w,h)
    im=im.resize((max(1,int(w*s)),max(1,int(h*s))),Image.LANCZOS)
    if rng.random()<0.5 and not t.startswith('tri'): im=im.transpose(Image.FLIP_LEFT_RIGHT)
    a=rot if rot is not None else rng.uniform(-ROT.get(t,8),ROT.get(t,8))
    if a: im=im.rotate(a,expand=True,resample=Image.BICUBIC)
    return im
FG={10:(4,3),14:(5,3),12:(4,3),8:(4,2),6:(3,2),9:(3,3)}
def grid_(N,force=None):
    return force or FG.get(N) or grid_for(N)
def make(spec,cw,ch,seed,S,force=None):
    """spec: list of (types,count,scale,group)"""
    rng=random.Random(seed); N=sum(s[1] for s in spec); c,r=grid_(N,force)
    cells=[(i,j) for i in range(c) for j in range(r)]; rng.shuffle(cells); cells=cells[:N]
    cwc,chc=cw/c,ch/r
    pos=[((i+.5)*cwc+rng.uniform(-.06,.06)*cwc,(j+.5)*chc+rng.uniform(-.06,.06)*chc) for i,j in cells]
    seq=[]
    for gi,(types,cnt,sc,g) in enumerate(spec):
        for q in range(cnt): seq.append((g,types[q%len(types)],sc,q))
    rng.shuffle(seq); items=[]
    for (g,t,sc,q),(x,y) in zip(seq,pos):
        items.append(dict(g=g,t=t,sp=sprite(t,q,S*sc,rng),x=x,y=y))
    return items
SPEC={
261:([(['car'],6,1,0),(['moto'],3,1,1)],None),
262:([(['triR'],7,1,0),(['triO'],3,1,1)],None),
263:([(['eagle'],6,1,0),(['owl'],2,1,1)],None),
264:([(['shirt'],4,1,0),(['socks','scarf','hat'],3,1,1),(['book'],2,1,2)],(5,2)),
265:([(['tulip'],8,1,0),(['daisy'],2,1,1)],None),
266:([(['whale'],5,1,0),(['dolphin','seal'],2,1,1),(['crab','octopus','starfish'],3,1,2)],None),
267:([(['hammer','wrench','trowel'],7,1,0),(['mallet','rake','spatula','wtrowel'],7,1,1)],None),
268:([(['lion'],5,1,0),(['tiger','leopard'],2,1,1),(['elephant','bear'],2,1,2)],None),
269:([(['trout','perch'],6,1,0),(['clown','tang'],6,1,1)],None),
270:([(['violin'],4,1,0),(['guitar'],2,1,1)],None)}
# answers: letter -> (groups shown, line)  line: None/'gold'/'thin' ; 'same' / 'q'
KEY={261:'A all:gold|B 0|C 1|D same',262:'A 0|B 1|C same|D all:gold',263:'A same|B q|C 0:gold|D all:gold',
264:'A same|B all:gold|C 0|D 0,1:thin',265:'A 0:gold|B all:gold|C same|D q',266:'A all:gold|B 0,1:thin|C same|D 0:gold',
267:'A 1|B same|C all:gold|D 0',268:'A same|B all:gold|C 0|D 0,1:thin',269:'A 0:gold|B all:gold|C same|D q',270:'A 0|B 1|C same|D all:gold'}
def scene_geom(q):
    bg=Image.open(RAW+f'b{q}.png').convert('RGB').resize((1672,941),Image.LANCZOS)
    if q==264: return bg,None,None,(1000,400)
    quad,m=detect_quad(bg,q); inner=inset_quad(quad,0.06)
    p=[np.array(x) for x in inner]; w_=(np.linalg.norm(p[1]-p[0])+np.linalg.norm(p[2]-p[3]))/2; h_=(np.linalg.norm(p[3]-p[0])+np.linalg.norm(p[2]-p[1]))/2
    W_=1200; H_=int(1200*h_/w_); return bg,quad,inner,(W_,H_)
def S_for(q,size,N,force):
    c,r=grid_(N,force); return min(0.8*min(size[0]/c,size[1]/r),240)
def items_for(q):
    spec,force=SPEC[q]; bg,quad,inner,size=scene_geom(q); N=sum(s[1] for s in spec)
    S=S_for(q,size,N,force)*(0.95 if q in(262,) else 1.0)
    return make(spec,size[0],size[1],q,S,force),size
