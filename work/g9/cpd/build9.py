import sys, json, math
sys.path.insert(0,'/home/user/kun-learner-profile/work/cpd'); sys.path.insert(0,'/home/user/kun-learner-profile/work/g6/cpd')
import build6 as B6
from build6 import *   # put2, layout, draw_tile, bbox, cells, rotpoly, polyomino helpers, colours
import shapes as SHP
OUT=f'{ROOT}/output/grade 9/CPD'; WEOUT=f'{ROOT}/output/grade 9/WE'
S9=json.load(open(f'{ROOT}/work/sheet9.json'))
H=math.sqrt(3)/2
# ---- polyomino kinds
F5=[(1,0),(2,0),(0,1),(1,1),(1,2)]; X5=[(1,0),(0,1),(1,1),(2,1),(1,2)]; Z5=[(0,0),(1,0),(1,1),(1,2),(2,2)]
I4=[(0,i) for i in range(4)]; I3=[(0,i) for i in range(3)]; M1=[(0,0)]
CELLS={'I':SHP.I5,'N':SHP.N,'P':SHP.P,'U':SHP.U,'Y':SHP.Y,'Yf':SHP.flip(SHP.Y),'V':SHP.V,'L':SHP.LL,'F':F5,'X':X5,'Z':Z5,'l':SHP.L4,'t':SHP.T4,'o':SHP.O4,'j':I4,'i3':I3,'m':M1}
# colours: (colour, pattern); every kind differs in shape+pattern+colour
STY9={'I':(PU,'none'),'N':((200,120,70),'dots'),'P':(OR,'diag'),'U':(TE,'check'),'Y':((90,150,230),'diag'),'V':(GR,'dots'),'L':(PK,'hbar'),
 'Yf':((90,150,230),'diag'),'F':((120,200,60),'vbar'),'X':((230,90,60),'check'),'Z':((170,90,210),'hbar'),'l':(PK,'hbar'),'t':(YE,'vbar'),'o':(OR,'dots'),'j':(PU,'none'),'i3':(PU,'none'),'m':(OR,'vbar'),
 'tri':(PK,'diag'),'rh':(GR,'hbar'),'tz':(OR,'dots'),'bt':(PU,'diag'),'br':(TE,'check'),'sq':(YE,'vbar'),'rt':(PK,'diag')}
# ---- triangle lattice
def P_(i,j): return (i+j/2.0, j*H)
def utri(i,j): return [P_(i,j),P_(i+1,j),P_(i,j+1)]
def dtri(i,j): return [P_(i+1,j),P_(i,j+1),P_(i+1,j+1)]
def T(k,i,j): return utri(i,j) if k=='u' else dtri(i,j)
TRI={ # list of (type,i,j)
 'tri':[('u',0,0)],
 'rh':[('u',0,0),('d',0,0)],
 'tz':[('u',0,0),('d',0,0),('u',1,0)],
 'bt':[('u',0,0),('u',1,0),('u',0,1),('d',0,0)],
 'br':[(k,i,j) for i in range(2) for j in range(2) for k in 'ud'],
}
def cen(tri): xs=[p[0] for p in tri];ys=[p[1] for p in tri]; return (sum(xs)/3,sum(ys)/3)
def rotpt(p,k):
    a=math.radians(60*k); c,s=math.cos(a),math.sin(a); return (p[0]*c-p[1]*s,p[0]*s+p[1]*c)
def tri_piece(kind,r=0):
    ts=[T(k,i,j) for k,i,j in TRI[kind]]
    ts=[[rotpt(p,r) for p in t] for t in ts]
    mx=min(x for t in ts for x,y in t); my=min(y for t in ts for x,y in t)
    ts=[[(x-mx,y-my) for x,y in t] for t in ts]
    col,pat=STY9[kind]; return dict(polys=ts,col=col,pat=pat)
def sq_piece(): col,pat=STY9['sq']; return dict(polys=[[(0,0),(1,0),(1,1),(0,1)]],col=col,pat=pat)
def poly_piece(kind,r=0):
    c=CELLS[kind]
    for _ in range(r%4): c=SHP.rot(c)
    col,pat=STY9[kind]; d=cells(c,col); d['pat']=pat; return d
def pc(k):
    kind,r=(k if isinstance(k,tuple) else (k,0))
    if kind in TRI: return tri_piece(kind,r)
    if kind=='sq': return sq_piece()
    if kind=='rt': return dict(polys=[rotpoly([(0,0),(1,0),(0,1)],r)],col=STY9['rt'][0],pat='diag')
    return poly_piece(kind,r)
def rects(w,h): return cells([(i,j) for i in range(w) for j in range(h)],BLUE)
def hexa(n):  # regular hexagon side n (polygon), centre at (n,n*H)
    return dict(polys=[[(n+n*math.cos(math.radians(60*k)), n*H+n*math.sin(math.radians(60*k))) for k in range(6)]],col=BLUE)
def bigtri(n): return dict(polys=[[(0,n*H),(n,n*H),(n/2,0)]],col=BLUE)  # apex up, side n
# ---- verification of triangle sets
def kq(c): return (round(c[0]*6),round(c[1]/(H/3)))
def trikey(t): return kq(cen(t))
def tri_cover(target_tris,pieces,flip=False):
    tgt={trikey(t):t for t in target_tris}
    pcs=[]
    for kind in pieces:
        ts=[T(k,i,j) for k,i,j in TRI[kind]]; os=[]
        for f in ([0,1] if flip else [0]):
            for r in range(6):
                o=[[rotpt(((-p[0] if f else p[0]),p[1]),r) for p in t] for t in ts]; os.append([cen(t) for t in o])
        pcs.append(os)
    if sum(len(TRI[k]) for k in pieces)!=len(tgt): return False
    order=sorted(tgt,key=lambda k:(k[1],k[0]))
    def rec(used,filled):
        for k in order:
            if k not in filled: first=k;break
        else: return True
        for i,os in enumerate(pcs):
            if i in used: continue
            for o in os:
                for a in o:
                    dx=first[0]/6-a[0]; dy=first[1]*(H/3)-a[1]
                    ks=[kq((c[0]+dx,c[1]+dy)) for c in o]
                    if first in ks and all(k in tgt and k not in filled for k in ks):
                        if rec(used|{i},filled|set(ks)): return True
        return False
    return rec(frozenset(),frozenset())
def hex_tris(n):
    out=[]
    for i in range(-2*n,2*n):
        for j in range(-2*n,2*n):
            for k in 'ud':
                t=T(k,i,j); c=cen(t); cx,cy=c
                # inside regular hexagon side n centred at origin (flat top/bottom: vertices at angle 0,60..)
                x,y=cx,cy; ok=abs(y)<n*H-1e-6 and abs(x)*H+abs(y)*0.5<n*H-1e-6+0
                # hex with vertices (n,0): |y|<=nH and H|x|+|y|/2<=nH
                if abs(y)<=n*H and H*abs(x)+abs(y)*0.5<=n*H: out.append(t)
    return out
def big_tris(n):  # triangle side n
    return [T(k,i,j) for j in range(n) for i in range(n-j) for k in 'ud' if not(k=='d' and i+j>=n-1)]
# lattice hex centred at vertex P(a,b): shift by -centre
def hex_target(n):
    cx,cy=P_(0,0); ts=[]
    for i in range(-3*n,3*n):
        for j in range(-3*n,3*n):
            for k in 'ud':
                t=T(k,i,j); x,y=cen(t)
                if abs(y)<=n*H and H*abs(x)+abs(y)*0.5<=n*H: ts.append(t)
    return ts
# options (kind or (kind,rot))
R=lambda w,h:rects(w,h)
O={
'G9-CPD-001':('001',R(4,3),[['j','l',('l',2)],['t','l','l'],['l','l','l'],['j','l']]),
'G9-CPD-002':('002',R(5,3),[['I','N','V'],['L','N','U'],['N','V'],['L','N','V']]),
'G9-CPD-003':('003',hexa(1),[['rh','rh'],['tz','tz','tri'],['tz',('rh',1),('tri',1)],['tz','tri','tri']]),
'G9-CPD-004':('004',R(4,4),[['j','l','l'],['j','l','l','o'],['t','l','l','o'],['l','l','l','o']]),
'G9-CPD-005':('005',R(5,4),[['L','U','V','Y'],['F','U','V','Y'],['I','U','V','Y'],['L','U','V']]),
'G9-CPD-006':('006',bigtri(3),[['tz','tz','tri','tri'],['rh','rh','rh'],['tz','tz','tz','tri'],['tz',('tz',2),('tz',4)]]),
'G9-CPD-007':('007',R(5,5),[['P','L','P','P','Z'],['L','L','P','P'],['L','L','P','P','Z'],['F','L','P','P','Z']]),
'G9-CPD-008':('008',R(10,3),[['I','N','P','U','Yf'],['I','N','P','U','X','Yf'],['F','N','P','U','X','Yf'],['I','N','N','U','X','Yf']]),
'G9-CPD-009':('009',hexa(2),[['br',('br',2),('br',4)],['br','br','bt'],['br','br','br','tri'],['bt']*6+['sq','sq']]),
'G9-CPD-APP1':('APP1',cells([(0,0),(0,1),(0,2),(1,2)],BLUE),[['i3'],['i3','rt'],['i3','m','m'],['i3','m']]),
}
# ---------------- verification
def verify():
    SOL={'R':None}
    cellopts={'001':(4,3),'002':(5,3),'004':(4,4),'005':(5,4),'007':(5,5),'008':(10,3)}
    for i,(bg,tg,opts) in O.items():
        if bg in cellopts:
            w,h=cellopts[bg]
            for L,o in zip('abcd',opts):
                ps=[CELLS[k if isinstance(k,str) else k[0]] for k in o]
                r1=bool(SHP.solve(w,h,ps,False)) ; r2=bool(SHP.solve(w,h,ps,True))
                print(i,L,''.join(str(k) for k in o),'rot-only:',r1,'with flips:',r2)
        elif bg in('003','006','009'):
            tt={'003':hex_target(1),'006':big_tris(3),'009':hex_target(2)}[bg]
            for L,o in zip('abcd',opts):
                ks=[k for k in o if k in TRI]
                if len(ks)<len(o): print(i,L,o,'contains squares ->',False); continue
                print(i,L,o,'n=',sum(len(TRI[k]) for k in ks),'target',len(tt),'cover:',tri_cover(tt,ks))
        else:
            print(i,'APP1 manual')

def box_of(bg):
    a=np.asarray(Image.open(f'{ROOT}/work/raw/g9cpd-{bg}.png').convert('RGB').resize((1672,941))).astype(int)
    m=(a.min(2)>195)&((a.max(2)-a.min(2))<40); m=ndi.binary_opening(m,iterations=5)
    lab,n=ndi.label(m); sizes=ndi.sum(m,lab,range(1,n+1)); m=lab==(1+int(np.argmax(sizes)))
    m=ndi.binary_fill_holes(m); m=ndi.binary_erosion(m,iterations=20)
    ys,xs=np.where(m); return xs.min(),ys.min(),xs.max(),ys.max()
def base9(bg): return Image.open(f'{ROOT}/work/raw/g9cpd-{bg}.png').convert('RGB').resize((1672,941),Image.LANCZOS).convert('RGBA')
def assign(o,oi):
    out=[]
    for k,x in enumerate(o):
        if isinstance(x,tuple): out.append(x); continue
        if x in TRI: out.append((x,(k*2+oi)%6))
        elif x in('sq','m'): out.append(x)
        else: out.append((x,(k+oi)%4))
    return out
def make_answers(i):
    bg,tg,opts=O[i]; gap=0.5
    q=S9['items'][i]['Question picture'].replace('.webp','')
    allp=[[pc(k) for k in assign(o,oi)] for oi,o in enumerate(opts)]
    best=None
    for mw in [x/2 for x in range(8,40)]:
        if mw<max(bbox(p)[2]-bbox(p)[0] for ps in allp for p in ps): continue
        lays=[layout(ps,gap,mw) for ps in allp]
        W=max(max(l[2]) for l in lays); Hh=max(l[3] for l in lays)
        u=min(0.74*1024/W,0.74*1024/Hh,240)
        if best is None or u>best[0]+1e-6: best=(u,lays,W,Hh)
    u,lays,W,Hh=best
    for L,l in zip('abcd',lays): draw_tile(*l,u,gap).save(f'{OUT}/{q}-{L}.webp','WEBP',quality=92)
    return q,round(u),round(W,1),round(Hh,1)
def make_scene(i):
    bg,tg,_=O[i]; c=base9(bg); box=box_of(bg)
    x0,y0,x1,y1=box; bx0,by0,bx1,by1=bbox(tg); w,h=bx1-bx0,by1-by0
    u=min(0.76*(x1-x0)/w,0.70*(y1-y0)/h,230)
    put2(c,tg,u,(x0+x1)/2-w*u/2,(y0+y1)/2-h*u/2,sa=0.25)
    q=S9['items'][i]['Question picture'].replace('.webp','')
    c.convert('RGB').save(f'{OUT}/{q}.webp','WEBP',quality=90); return q,box,round(u)
def make_we():
    c=base9('WE'); x0,y0,x1,y1=box_of('WE'); cx=float((x0+x1)/2); h=float(y1-y0); y0=float(y0)
    u=min(h*0.115,100.); dom=lambda:pc(('i3',0)) if False else cells([(0,0),(0,1)],STY9['j'][0]) 
    def D(): d=cells([(0,0),(0,1)],PU); d['pat']='none'; return d
    # target 3 wide x 2 high
    ty=y0+h*0.07
    put2(c,rects(3,2),u,cx-1.5*u,ty,sa=0.25)
    my=ty+2*u+h*0.07
    gx=u*0.7
    for k in range(3): put2(c,D(),u,cx-(1.5*u+gx)+k*(u+gx),my)
    by=my+2*u+h*0.09
    fx0,fx1=cx-1.5*u-0.4*u,cx+1.5*u+0.4*u; fy0,fy1=by-0.4*u,by+2*u+0.4*u
    gl=Image.new('RGBA',c.size,(0,0,0,0)); d=ImageDraw.Draw(gl)
    d.rounded_rectangle((fx0,fy0,fx1,fy1),radius=int(u*0.25),fill=(255,190,30,80))
    c.alpha_composite(gl.filter(ImageFilter.GaussianBlur(u*0.15)))
    d=ImageDraw.Draw(c); d.rounded_rectangle((fx0,fy0,fx1,fy1),radius=int(u*0.25),outline=(255,190,30),width=max(5,int(u*0.07)))
    for k in range(3): put2(c,D(),u,cx-1.5*u+k*u,by)
    c.convert('RGB').save(f'{WEOUT}/G9-CPD-WE.webp','WEBP',quality=90); return box_of('WE'),round(u),(fy1,y1)
if __name__=='__main__':
    args=sys.argv[1:]
    if 'verify' in args: verify()
    else:
        for i in O:
            if args and i not in args: continue
            print(make_scene(i), make_answers(i))
        if not args or 'WE' in args: print(make_we())
