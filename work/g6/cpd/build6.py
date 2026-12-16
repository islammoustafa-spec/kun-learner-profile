import sys, json, math
sys.path.insert(0,'/home/user/kun-learner-profile/work/cpd'); sys.path.insert(0,'/home/user/kun-learner-profile/work/g6/cpd')
import build as B
from build import *
from shapes import *
OUT=f'{ROOT}/output/grade 6/CPD'; WEOUT=f'{ROOT}/output/grade 6/WE'
S6=json.load(open(f'{ROOT}/work/sheet6.json'))
# kind -> (colour, pattern)
STY={'P':(OR,'diag'),'V':(GR,'dots'),'L':(PK,'hbar'),'I':(PU,'none'),'U':(TE,'check'),'T':(YE,'vbar'),'N':((200,120,70),'dots'),'Y':((90,150,230),'diag'),
 'l':(PK,'hbar'),'t':(YE,'vbar'),'z':(GR,'diag'),'o':(OR,'dots'),'i':(PU,'none'),'sq':(OR,'vbar'),'tri':(PK,'diag'),'etri':(PK,'diag'),'rc':(GR,'hbar'),'hex':(TE,'check'),'big':(PU,'diag')}
def pattern_mask(w,h,u,kind):
    yy,xx=np.mgrid[0:h,0:w].astype(float); s=u*0.34
    if kind=='diag': m=((xx+yy)/s)%1.0<0.38
    elif kind=='dots': m=(((xx%(s*1.2))-s*0.6)**2+((yy%(s*1.2))-s*0.6)**2)<(s*0.2)**2
    elif kind=='hbar': m=(yy/s)%1.0<0.38
    elif kind=='vbar': m=(xx/s)%1.0<0.38
    elif kind=='check': m=(((xx//(s*0.6)).astype(int)+(yy//(s*0.6)).astype(int))%2)==0
    else: m=np.zeros((h,w),bool)
    return m
def put2(canvas,p,u,ox,oy,sa=0.22):
    u=float(u);ox=float(ox);oy=float(oy)
    x0,y0,x1,y1=bbox(p); mg=int(u*0.6)+4
    w=int((x1-x0)*u)+2*mg+2; h=int((y1-y0)*u)+2*mg+2
    fx=ox-int(ox); fy=oy-int(oy)
    im=render(p,u,w,h,mg+fx,mg+fy); X=int(ox)-mg; Y=int(oy)-mg
    pat=p.get('pat','none')
    if pat!='none':
        a=np.asarray(im).astype(float); m=pattern_mask(w,h,u,pat)
        al=ndi.binary_erosion(a[...,3]>200,iterations=max(2,int(u*0.12)))
        mm=(m&al)
        a[...,:3][mm]=a[...,:3][mm]*0.78
        a[...,:3][mm]=np.minimum(a[...,:3][mm]+10,255)
        im=Image.fromarray(a.astype('uint8'),'RGBA')
    a=im.split()[3]; sh=Image.new('L',(w,h),0); sh.paste(a,(int(u*0.04),int(u*0.09)))
    sh=sh.filter(ImageFilter.GaussianBlur(u*0.07))
    canvas.paste((50,40,90),(X,Y),sh.point(lambda v:int(v*sa)))
    canvas.paste(im,(X,Y),im)
SH={'P':P,'V':V,'L':LL,'I':I5,'U':U,'T':T5,'N':N,'Y':Y,'l':L4,'t':T4,'z':Z4,'o':O4,'i':I2}
def polyomino(kind,r=0):
    c=SH[kind]
    for _ in range(r%4): c=rot(c)
    col,pat=STY[kind]; d=cells(c,col); d['pat']=pat; return d
def rotpoly(pts,r):
    for _ in range(r%4): pts=[(-y,x) for x,y in pts]
    mx=min(x for x,y in pts);my=min(y for x,y in pts); return [(x-mx,y-my) for x,y in pts]
def shape(kind,r=0):
    col,pat=STY[kind]
    if kind=='sq': d=cells([(0,0)],col)
    elif kind=='rc': d=dict(polys=[rotpoly([(0,0),(1,0),(1,0.5),(0,0.5)],r)],col=col)
    elif kind=='tri': d=dict(polys=[rotpoly([(0,0),(1,0),(0,1)],r)],col=col)
    elif kind=='etri': d=dict(polys=[rotpoly([(0,0),(1,0),(0.5,math.sqrt(3)/2)],r) if r==0 else [(0,0),(1,0),(0.5,math.sqrt(3)/2)][::1]],col=col); 
    elif kind=='hex': d=dict(polys=[[(1+math.cos(math.radians(a)),math.sqrt(3)/2+math.sin(math.radians(a))*1) for a in range(0,360,60)]],col=col)
    elif kind=='big': d=dict(polys=[rotpoly([(0,0),(3,0),(1.5,1.5*math.sqrt(3))],r)],col=col)
    d['pat']=pat; return d
def pc(k):
    kind,r=(k if isinstance(k,tuple) else (k,0))
    return shape(kind,r) if kind in('sq','rc','tri','etri','hex','big') else polyomino(kind,r)
def rects(w,h): return cells([(i,j) for i in range(w) for j in range(h)],BLUE)
def tgt(c): return cells(c,BLUE)
ST=3**0.5
STAR=dict(polys=[[ (2+ (ST if k%2==0 else 1)*math.cos(math.radians(30+30*k)) , 2+(ST if k%2==0 else 1)*math.sin(math.radians(30+30*k))) for k in range(12)]],col=BLUE)
PARA=dict(polys=[[(0,1),(1,0),(3,0),(2,1)]],col=BLUE)
# options: lists of piece keys (kind or (kind,rotation))
O={
'G6-CPD-001':('001',tgt([(i,j) for i in range(5) for j in range(2)]),[[('P',1),('P',3)],[('P',1)],[('P',0),('L',1)],[('P',0),('T',1)]]),
'G6-CPD-002':('002',tgt([(i,j) for i in range(3) for j in range(3)]),[[('P',1),('t',0)],[('V',1),('l',0)],[('P',1),('o',0)],[('P',1),('l',1)]]),
'G6-CPD-003':('003',PARA,[['sq',('rc',0),('rc',0)],['sq','sq',('tri',0),('tri',0)],['sq',('tri',1),('tri',3)],['sq',('tri',1)]]),
'G6-CPD-004':('004',tgt([(i,j) for i in range(5) for j in range(3)]),[[('N',0),('Y',1),('L',1)],[('V',1),('P',3),('L',1)],[('U',0),('P',1),('L',1)],[('V',1),('P',3)]]),
'G6-CPD-005':('005',tgt([(i,j) for i in range(4) for j in range(4)]),[[('z',0),('z',1),('l',0),('l',1)],[('l',0),('l',1),('t',0),('t',1)],[('z',0),('z',1),('l',0)],[('z',0),('z',1),('l',0),('t',0)]]),
'G6-CPD-006':('006',STAR,[[('hex',0)]+[('etri',0)]*5,[('hex',0)]+[('etri',0)]*5+['sq'],[('big',0),('big',2)],[('hex',0)]+[('etri',0)]*6]),
'G6-CPD-007':('007',tgt([(i,j) for i in range(5) for j in range(4)]),[[('Y',0),('Y',2),('L',1),('L',3)],[('V',1),('P',3),('L',1)],[('V',1),('P',3),('L',1),('I',1)],[('U',0),('P',3),('L',1),('I',1)]]),
'G6-CPD-008':('008',tgt([(i,j) for i in range(5) for j in range(5)]),[[('P',0),('P',2),('L',0),('L',2),('U',0)],[('P',0),('P',2),('L',0),('L',2),('I',1)],[('V',0),('V',2),('P',0),('P',2),('I',1)],[('P',0),('P',2),('L',0),('L',2)]]),
'G6-CPD-009':('009',tgt([(i,j) for i in range(6) for j in range(4)]),[[('l',0),('l',1),('l',2),('l',3),('o',0),('o',0)],[('l',0),('l',1),('l',2),('l',3),('o',0)],[('l',0),('l',1),('l',2),('l',3),('o',0),('t',0)],[('t',0),('t',2),('z',0),('z',1),('o',0),('o',0)]]),
'G6-CPD-APP1':('APP1',tgt([(i,0) for i in range(4)]),[[('i',1)],[('i',1),('tri',0)],[('i',1),('i',1),'sq'],[('i',1),('i',1)]]),
}
def box_of(bg):
    a=np.asarray(Image.open(f'{ROOT}/work/raw/g6cpd-{bg}.png').convert('RGB').resize((1672,941))).astype(int)
    m=(a.min(2)>195)&((a.max(2)-a.min(2))<40); m=ndi.binary_opening(m,iterations=5)
    lab,n=ndi.label(m); sizes=ndi.sum(m,lab,range(1,n+1)); m=lab==(1+int(np.argmax(sizes)))
    m=ndi.binary_fill_holes(m); m=ndi.binary_erosion(m,iterations=20)
    ys,xs=np.where(m); return xs.min(),ys.min(),xs.max(),ys.max()
def base6(bg): return Image.open(f'{ROOT}/work/raw/g6cpd-{bg}.png').convert('RGB').resize((1672,941),Image.LANCZOS).convert('RGBA')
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
            put2(c,p,u,x,y+(h-hh)*u/2); x+=(w+gap)*u
        y+=(h+gap)*u
    return c.convert('RGB')
def make_answers(i,maxw=None):
    bg,tg,opts=O[i]; gap=0.5
    q=S6['items'][i]['Question picture'].replace('.webp','')
    allp=[[pc(k) for k in o] for o in opts]
    best=None
    for mw in [x/2 for x in range(8,30)]:
        if mw<max(bbox(p)[2]-bbox(p)[0] for ps in allp for p in ps): continue
        lays=[layout(ps,gap,mw) for ps in allp]
        W=max(max(l[2]) for l in lays); H=max(l[3] for l in lays)
        u=min(0.70*1024/W,0.70*1024/H,240)
        if best is None or u>best[0]+1e-6: best=(u,lays,W,H)
    u,lays,W,H=best
    for L,l in zip('abcd',lays): draw_tile(*l,u,gap).save(f'{OUT}/{q}-{L}.webp','WEBP',quality=92)
    return q,round(u),round(W,1),round(H,1)
def make_scene(i):
    bg,tg,_=O[i]; c=base6(bg); box=box_of(bg)
    x0,y0,x1,y1=box; bx0,by0,bx1,by1=bbox(tg); w,h=bx1-bx0,by1-by0
    u=min(0.62*(x1-x0)/w,0.62*(y1-y0)/h,230)
    put2(c,tg,u,(x0+x1)/2-w*u/2,(y0+y1)/2-h*u/2,sa=0.25)
    q=S6['items'][i]['Question picture'].replace('.webp','')
    c.convert('RGB').save(f'{OUT}/{q}.webp','WEBP',quality=90); return q,box,round(u)
def make_we():
    c=base6('WE'); x0,y0,x1,y1=box_of('WE'); cx=float((x0+x1)/2); h=float(y1-y0); y0=float(y0)
    u=min(0.10*h,100.); sq=lambda:rects(2,2); bar=lambda:pc(('i',1))
    ty=y0+h*0.08
    put2(c,sq(),u,cx-u,ty,sa=0.25)
    my=ty+2*u+h*0.07
    put2(c,bar(),u,cx-2*u-0.5*u,my); put2(c,bar(),u,cx+0.5*u,my)
    by=my+u+h*0.08
    fx0,fx1=cx-u-0.4*u,cx+u+0.4*u; fy0,fy1=by-0.4*u,by+2*u+0.4*u
    gl=Image.new('RGBA',c.size,(0,0,0,0)); d=ImageDraw.Draw(gl)
    d.rounded_rectangle((fx0,fy0,fx1,fy1),radius=int(u*0.25),fill=(255,190,30,80))
    c.alpha_composite(gl.filter(ImageFilter.GaussianBlur(u*0.15)))
    d=ImageDraw.Draw(c); d.rounded_rectangle((fx0,fy0,fx1,fy1),radius=int(u*0.25),outline=(255,190,30),width=max(5,int(u*0.07)))
    put2(c,bar(),u,cx-u,by); put2(c,bar(),u,cx-u,by+u)
    c.convert('RGB').save(f'{WEOUT}/G6-CPD-WE.webp','WEBP',quality=90)
if __name__=='__main__':
    args=sys.argv[1:]
    for i in O:
        if args and i not in args: continue
        print(make_scene(i), make_answers(i))
    if not args or 'WE' in args: make_we()
