import sys, json
sys.path.insert(0,'/home/user/kun-learner-profile/work/cpd')
import build as B
from build import *
OUT='/home/user/kun-learner-profile/output/grade 3/CPD'; WEOUT='/home/user/kun-learner-profile/output/grade 3/WE'
S3=json.load(open(f'{ROOT}/work/sheet3.json'))
PAL=[OR,GR,PK,PU,TE,YE]
def box_of(bg):
    a=np.asarray(Image.open(f'{ROOT}/work/raw/g3cpd-{bg}.png').convert('RGB').resize((1672,941))).astype(int)
    m=(a.min(2)>195)&((a.max(2)-a.min(2))<40); m=ndi.binary_opening(m,iterations=5)
    lab,n=ndi.label(m); sizes=ndi.sum(m,lab,range(1,n+1)); m=lab==(1+int(np.argmax(sizes)))
    m=ndi.binary_fill_holes(m); m=ndi.binary_erosion(m,iterations=20)
    ys,xs=np.where(m); return xs.min(),ys.min(),xs.max(),ys.max()
def base3(bg): return Image.open(f'{ROOT}/work/raw/g3cpd-{bg}.png').convert('RGB').resize((1672,941),Image.LANCZOS).convert('RGBA')
def cs(c,col=BLUE): return tgt_cells(c)
def R(w,h): return [(i,j) for i in range(w) for j in range(h)]
L1=[(0,0),(1,0),(2,0),(0,1)]; L2=[(2,1),(1,1),(0,1),(2,0)]
T4=[(0,0),(1,0),(2,0),(1,1)]
def tri_(pts): return lambda c: tri(pts,c)
def pc(kind,c):
    if kind[0]=='r': return rect(kind[1],kind[2],c)
    if kind[0]=='c': return cells(kind[1],c)
    if kind[0]=='t': return tri(kind[1],c)
    if kind[0]=='o': return circ(kind[1],c)
    if kind[0]=='p': return dict(polys=[kind[1]],col=c)
def rr(w,h=1): return ('r',w,h)
SQ=rr(1); 
TRI1=('t',[(0,1),(1,1),(1,0)])  # half small square
TREE=dict(polys=[[(0,2.0),(3.2,2.0),(1.6,0)],[(1.1,2.0),(2.1,2.0),(2.1,2.9),(1.1,2.9)]],col=BLUE)
TRI3=('t',[(0,2.0),(3.2,2.0),(1.6,0)])
WIDE=('p',[(0,0),(3.2,0),(3.2,1),(0,1)])
TR_A=('t',[(0,2),(4,2),(0,0)]); TR_B=('t',[(4,0),(0,0),(4,2)])
# fix: two triangles sharing hypotenuse (4,0)-(0,2): T_a=(0,0),(4,0),(0,2); T_b=(4,2),(0,2),(4,0)
TR_A=('t',[(0,0),(4,0),(0,2)]); TR_B=('t',[(4,2),(0,2),(4,0)])
TRs=('t',[(0,1),(2,1),(0,0)])  # small triangle legs 2x1
ITEMS3={
'G3-CPD-001':('001',cs(R(1,2)),4.2,[[SQ,SQ],[SQ],[TRI1,TRI1],[rr(3)]]),
'G3-CPD-002':('002',cs([(1,0),(0,1),(1,1),(2,1),(1,2)]),3.6,[[rr(3),SQ],[rr(3),SQ,TRI1],[rr(5)],[rr(3),SQ,SQ]]),
'G3-CPD-003':('003',TREE,3.6,[[TRI3],[TRI3,WIDE],[TRI3,('p',[(0,0),(1.0,0),(1.0,0.9),(0,0.9)])],[TRI3,('o',1.2)]]),
'G3-CPD-004':('004',cs([(0,0),(0,1),(0,2),(1,2)]),3.6,[[rr(3),SQ,SQ],[rr(3),SQ],[rr(4)],[rr(3),rr(3)]]),
'G3-CPD-005':('005',cs(R(4,2)),5.8,[[TR_A,TR_B],[TR_A,TR_B,SQ],[TR_A,rr(1,2)],[TRs,TRs]]),
'G3-CPD-006':('006',cs([(0,0),(1,0),(2,0),(1,1),(1,2)]),3.6,[[rr(3),SQ],[rr(3),rr(3)],[rr(4),SQ],[rr(3),rr(1,2)]]),
'G3-CPD-007':('007',cs(R(4,2)),4.2,[[('c',T4),('c',T4)],[rr(3),rr(3)],[('c',L1),('c',L2)],[('c',L1),rr(4)]]),
'G3-CPD-008':('008',cs(R(4,4)),4.6,[[rr(4),rr(4),('c',L1),rr(5)],[rr(4),rr(4),('c',L1),('c',L2)],[rr(4),rr(4),('c',T4),('c',T4)],[rr(4),rr(4),('c',L1)]]),
'G3-CPD-009':('009',cs([(i,j) for j in range(4) for i in range(4-j)]),4.6,[[rr(4),rr(3),rr(2),SQ],[rr(4),rr(3),rr(3),SQ],[rr(4),rr(3),rr(2)],[rr(4),rr(2),rr(2),SQ]]),
'G3-CPD-APP1':('APP1',cs(R(4,1)),4.6,[[SQ,SQ,SQ],[TRI1]*4,[rr(3),rr(3)],[SQ,SQ,SQ,SQ]]),
}
def layout(pieces,gap,maxw):
    rows=[];cur=[];cw=0
    for p in pieces:
        x0,y0,x1,y1=bbox(p); w=x1-x0
        if cur and cw+gap+w>maxw+1e-6: rows.append(cur);cur=[];cw=0
        cur.append(p); cw+=(gap if len(cur)>1 else 0)+w
    rows.append(cur)
    hs=[max(bbox(p)[3]-bbox(p)[1] for p in r) for r in rows]
    ws=[sum(bbox(p)[2]-bbox(p)[0] for p in r)+gap*(len(r)-1) for r in rows]
    return rows,hs,ws,sum(hs)+gap*(len(rows)-1)
def draw_tile(rows,hs,ws,th,u,gap):
    c=Image.new('RGBA',(1024,1024),(242,242,242,255)); y=(1024-th*u)/2
    for r,h,tw in zip(rows,hs,ws):
        x=(1024-tw*u)/2
        for p in r:
            x0,y0,x1,y1=bbox(p); w=x1-x0; hh=y1-y0
            put(c,p,u,x,y+(h-hh)*u/2,sa=0.22); x+=(w+gap)*u
        y+=(h+gap)*u
    return c.convert('RGB')
def make_answers(i):
    bg,tg,maxw,opts=ITEMS3[i]; gap=0.55
    q=S3['items'][i]['Question picture'].replace('.webp','')
    lays=[]
    for o in opts:
        ps=[pc(k,PAL[n%len(PAL)]) for n,k in enumerate(o)]
        lays.append(layout(ps,gap,maxw))
    W=max(max(l[2]) for l in lays); H=max(l[3] for l in lays)
    u=min(0.62*1024/W,0.62*1024/H,230)
    for L,l in zip('abcd',lays): draw_tile(*l,u,gap).save(f'{OUT}/{q}-{L}.webp','WEBP',quality=92)
    return q,u
def make_scene(i):
    bg,tg,*_=ITEMS3[i]; c=base3(bg); box=box_of(bg)
    x0,y0,x1,y1=box; bx0,by0,bx1,by1=bbox(tg); w,h=bx1-bx0,by1-by0
    u=min(0.62*(x1-x0)/w,0.62*(y1-y0)/h,170)
    put(c,tg,u,(x0+x1)/2-w*u/2,(y0+y1)/2-h*u/2,sa=0.25)
    q=S3['items'][i]['Question picture'].replace('.webp','')
    c.convert('RGB').save(f'{OUT}/{q}.webp','WEBP',quality=90); return q,box,u
def make_we():
    c=base3('WE'); x0,y0,x1,y1=box_of('WE'); cx=float((x0+x1)/2); h=float(y1-y0); y0=float(y0)
    u=min(0.20*h,150.)
    bar=lambda:tgt_cells([(0,0),(1,0),(2,0)])
    ty=y0+h*0.07
    put(c,bar(),u,cx-1.5*u,ty,sa=0.25)
    my=ty+u+h*0.10
    for k,col in enumerate((OR,GR,PK)): put(c,rect(1,1,col),u,cx-1.5*u-0.7*u+k*(1.0*u+0.7*u)-0.0*u,my) if False else None
    for k,col in enumerate((OR,GR,PK)): put(c,rect(1,1,col),u,cx-(3*u+1.4*u)/2+k*1.7*u,my)
    by=my+u+h*0.10
    fx0,fx1=cx-1.5*u-0.4*u,cx+1.5*u+0.4*u; fy0,fy1=by-0.4*u,by+u+0.4*u
    gl=Image.new('RGBA',c.size,(0,0,0,0)); d=ImageDraw.Draw(gl)
    d.rounded_rectangle((fx0,fy0,fx1,fy1),radius=int(u*0.25),fill=(255,190,30,80))
    c.alpha_composite(gl.filter(ImageFilter.GaussianBlur(u*0.15)))
    d=ImageDraw.Draw(c); d.rounded_rectangle((fx0,fy0,fx1,fy1),radius=int(u*0.25),outline=(255,190,30),width=max(5,int(u*0.07)))
    for k,col in enumerate((OR,GR,PK)): put(c,rect(1,1,col),u,cx-1.5*u+k*u,by)
    c.convert('RGB').save(f'{WEOUT}/G3-CPD-WE.webp','WEBP',quality=90)
if __name__=='__main__':
    for i in S3['families']['CPD']:
        if len(sys.argv)>1 and i not in sys.argv[1:] : continue
        print(make_scene(i), make_answers(i))
    if len(sys.argv)==1 or 'WE' in sys.argv: make_we()
