import json, sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
ROOT='/home/user/kun-learner-profile'; OUT=f'{ROOT}/output/grade 2/CPD'
S=json.load(open(f'{ROOT}/work/sheet.json'))
SS=3
BLUE=(130,196,255); OR=(255,146,56); GR=(72,190,112); PK=(238,86,118); PU=(150,104,224); YE=(254,209,97); TE=(40,182,196)
# ---------- piece specs: dict(polys=[[(x,y)..]], circ=d or None, col)
def cells(cs,col): return dict(polys=[[(x,y),(x+1,y),(x+1,y+1),(x,y+1)] for x,y in cs],col=col)
def rect(w,h,col): return cells([(i,j) for i in range(w) for j in range(h)],col)
def tri(pts,col): return dict(polys=[pts],col=col)
def circ(d,col): return dict(polys=[],circ=d,col=col)
def bbox(p):
    if p.get('circ'): return 0,0,p['circ'],p['circ']
    xs=[x for q in p['polys'] for x,y in q]; ys=[y for q in p['polys'] for x,y in q]
    return min(xs),min(ys),max(xs),max(ys)
def mask_of(p,u,W,H,ox,oy):
    m=Image.new('L',(W*SS,H*SS),0); d=ImageDraw.Draw(m)
    if p.get('circ'):
        r=p['circ']*u/2; d.ellipse(((ox-0)*SS,(oy)*SS,(ox+2*r)*SS,(oy+2*r)*SS),fill=255)
    else:
        x0,y0,_,_=bbox(p)
        for q in p['polys']: d.polygon([((ox+(x-x0)*u)*SS,(oy+(y-y0)*u)*SS) for x,y in q],fill=255)
    return m
def render(p,u,W,H,ox,oy):
    """returns RGBA layer WxH (final res) and alpha"""
    m=np.asarray(mask_of(p,u,W,H,ox,oy)).astype(float)/255
    m=ndi.gaussian_filter(m,u*SS*0.06); m=(m>0.5).astype(float)
    # shrink slightly so adjacent pieces show a seam
    d=ndi.distance_transform_edt(m)
    bw=u*SS*0.11
    bev=np.clip(d/bw,0,1)
    col=np.array(p['col'],float)
    yy=np.arange(m.shape[0])[:,None]*np.ones((1,m.shape[1]))
    ys=np.where(m>0)[0]; 
    t=np.clip((yy-ys.min())/max(1,ys.max()-ys.min()),0,1)
    base=col[None,None,:]*(1.10-0.22*t[...,None])
    sh=int(max(2,u*SS*0.05))
    tl=m*(1-np.roll(np.roll(m,sh,0),sh,1)); br=m*(1-np.roll(np.roll(m,-sh,0),-sh,1))
    tl=ndi.gaussian_filter(tl,sh*0.5); br=ndi.gaussian_filter(br,sh*0.5)
    out=base*(0.80+0.20*bev[...,None])
    out=out+(255-out)*0.45*np.clip(tl,0,1)[...,None]
    out=out*(1-0.30*np.clip(br,0,1)[...,None])
    rgba=np.dstack([np.clip(out,0,255),m*255]).astype('uint8')
    im=Image.fromarray(rgba,'RGBA').resize((W,H),Image.LANCZOS)
    return im
def put(canvas,p,u,ox,oy,shadow=True,sa=0.30):
    u=float(u);ox=float(ox);oy=float(oy)
    x0,y0,x1,y1=bbox(p); mg=int(u*0.6)+4
    w=int((x1-x0)*u)+2*mg+2; h=int((y1-y0)*u)+2*mg+2
    fx=ox-int(ox); fy=oy-int(oy)
    im=render(p,u,w,h,mg+fx,mg+fy); X=int(ox)-mg; Y=int(oy)-mg
    if shadow:
        a=im.split()[3]; sh=Image.new('L',(w,h),0); sh.paste(a,(int(u*0.04),int(u*0.09)))
        sh=sh.filter(ImageFilter.GaussianBlur(u*0.07))
        canvas.paste((50,40,90),(X,Y),sh.point(lambda v:int(v*sa)))
    canvas.paste(im,(X,Y),im)
def put_outline(canvas,p,u,ox,oy,col=(80,110,170),w=2):
    pass
# ---------- tile of answer
def tile(pieces,u=175,gap=0.6,maxw=5.3):
    rows=[];cur=[];cw=0
    for p in pieces:
        x0,y0,x1,y1=bbox(p); w=x1-x0
        if cur and cw+gap+w>maxw: rows.append(cur);cur=[];cw=0
        cur.append(p); cw+=(gap if len(cur)>1 else 0)+w
    rows.append(cur)
    heights=[max(bbox(p)[3]-bbox(p)[1] for p in r) for r in rows]
    tot=sum(heights)+gap*(len(rows)-1)
    c=Image.new('RGB',(1024,1024),(242,242,242)); c=c.convert('RGBA')
    y=(1024-tot*u)/2
    for r,h in zip(rows,heights):
        ws=[bbox(p)[2]-bbox(p)[0] for p in r]; tw=sum(ws)+gap*(len(r)-1)
        x=(1024-tw*u)/2
        for p,w in zip(r,ws):
            hh=bbox(p)[3]-bbox(p)[1]
            put(c,p,u,x,y+(h-hh)*u/2); x+=(w+gap)*u
        y+=(h+gap)*u
    return c.convert('RGB')
# ---------- shapes
def rot180(cs):
    mx=max(x for x,y in cs); my=max(y for x,y in cs); return [(mx-x,my-y) for x,y in cs]
L1=[(0,0),(1,0),(0,1)]
LA=[(0,0),(0,1),(1,1)]
def tgt_cells(c): return dict(polys=[[(x,y),(x+1,y),(x+1,y+1),(x,y+1)] for x,y in c],col=BLUE)
TARGET={
 'sq2':tgt_cells([(i,j) for i in range(2) for j in range(2)]),
 'bar3':tgt_cells([(i,0) for i in range(3)]),
 'house':dict(polys=[[(0,1),(2,1),(2,3),(0,3)],[(0,1),(2,1),(1,0)]],col=BLUE),
 'L3':tgt_cells([(0,0),(0,1),(0,2),(1,2)]),
 'T4':tgt_cells([(0,0),(1,0),(2,0),(1,1)]),
 'r32':tgt_cells([(i,j) for i in range(3) for j in range(2)]),
 'r42':tgt_cells([(i,j) for i in range(4) for j in range(2)]),
 'step6':tgt_cells([(0,0),(1,0),(2,0),(0,1),(1,1),(0,2)]),
}
T2=lambda c:tri([(0,0),(2,0),(0,2)],c)      # right triangle legs 2
T2b=lambda c:tri([(2,2),(0,2),(2,0)],c)     # turned 180
T1=lambda c:tri([(0,1),(1,1),(1,0)],c)       # half small square
ROOF=lambda c:tri([(0,1),(2,1),(1,0)],c)
ITEMS={
'G2-CPD-001':('build','sq2',[rect(2,1,OR),rect(2,1,GR)],[rect(2,1,OR)],[rect(1,1,PK),rect(1,1,PU)]),
'G2-CPD-002':('museum','bar3',[rect(1,1,OR),rect(1,1,GR)],[rect(1,1,OR),rect(1,1,GR),T1(PK)],[rect(1,1,OR),rect(1,1,GR),rect(1,1,PU)]),
'G2-CPD-003':('space','house',[rect(2,2,OR)],[rect(2,2,OR),ROOF(PK)],[rect(2,2,OR),circ(2,PU)]),
'G2-CPD-004':('rocket','L3',[rect(2,1,GR),rect(1,1,OR)],[rect(3,1,GR)],[rect(1,1,OR),rect(1,1,PU)]),
'G2-CPD-005':('build','sq2',[T1(PK),T1(PU),rect(1,1,OR)],[T2(GR),rect(2,1,OR)],[T2(GR),T2b(PK)]),
'G2-CPD-006':('museum','T4',[rect(2,1,OR),rect(2,1,GR)],[rect(3,1,GR),rect(1,1,OR)],[rect(2,1,GR),rect(1,1,OR)]),
'G2-CPD-007':('space','r32',[cells(L1,OR),cells(rot180(L1),GR)],[cells(L1,OR),rect(3,1,GR)],[cells(L1,OR),cells(rot180(L1),GR),rect(1,1,PU)]),
'G2-CPD-008':('rocket','r42',[rect(2,1,PK),rect(2,1,PU),cells(L1,OR),cells(LA,GR)],[rect(2,1,PK),rect(2,1,PU),cells(L1,OR)],[rect(2,1,PK),rect(2,1,PU),cells(L1,OR),cells(rot180(L1),GR)]),
'G2-CPD-009':('build','step6',[rect(3,1,OR),cells(L1,GR),rect(1,1,PU)],[rect(3,1,OR),rect(2,1,GR),rect(1,1,PU)],[rect(3,1,OR),rect(2,1,GR),rect(2,1,PK)]),
'G2-CPD-APP1':('museum','sq2',[rect(2,1,OR),rect(2,1,GR)],[T1(PK),T1(PU)],[rect(2,1,OR)]),
}
# ---------- scene
def board_box(bg):
    a=np.asarray(Image.open(f'{ROOT}/work/raw/cpd-{bg}.png').convert('RGB').resize((1672,941))).astype(int)
    m=(a.min(2)>200)&((a.max(2)-a.min(2))<30); m=ndi.binary_opening(m,iterations=4)
    lab,n=ndi.label(m); sizes=ndi.sum(m,lab,range(1,n+1)); m=lab==(1+int(np.argmax(sizes)))
    m=ndi.binary_fill_holes(m); m=ndi.binary_erosion(m,iterations=20)
    ys,xs=np.where(m); return xs.min(),ys.min(),xs.max(),ys.max()
def base(bg): return Image.open(f'{ROOT}/work/raw/cpd-{bg}.png').convert('RGB').resize((1672,941),Image.LANCZOS).convert('RGBA')
def target_on(c,p,box,u=None,cx=None,cy=None):
    x0,y0,x1,y1=box; bx0,by0,bx1,by1=bbox(p); w,h=bx1-bx0,by1-by0
    if u is None: u=min(0.70*(x1-x0)/w,0.66*(y1-y0)/h,250)
    cx=cx if cx is not None else (x0+x1)/2; cy=cy if cy is not None else (y0+y1)/2
    put(c,p,u,cx-w*u/2,cy-h*u/2,sa=0.25); return u
def make_scene(i):
    bg,tk,A,B,C=ITEMS[i]; c=base(bg); box=board_box(bg); target_on(c,TARGET[tk],box)
    q=S['items'][i]['Question picture'].replace('.webp','')
    c.convert('RGB').save(f'{OUT}/{q}.webp','WEBP',quality=90); return q
def make_answers(i):
    bg,tk,A,B,C=ITEMS[i]; q=S['items'][i]['Question picture'].replace('.webp','')
    for L,ps in zip('abc',(A,B,C)): tile(ps).save(f'{OUT}/{q}-{L}.webp','WEBP',quality=92)
def make_we():
    c=base('museum'); x0,y0,x1,y1=board_box('museum'); cx=(x0+x1)/2; h=y1-y0
    cx=float(cx);h=float(h);y0=float(y0)
    u=min(0.13*h,110)
    sq=TARGET['sq2']; ra=rect(2,1,OR); rb=rect(2,1,GR)
    ty=y0+h*0.04
    put(c,sq,u,cx-u,ty,sa=0.25)
    my=ty+2*u+h*0.06
    put(c,ra,u,cx-2.6*u-0.0,my+0.0); put(c,rb,u,cx+0.6*u,my)
    by=my+u+h*0.08
    # gold glow frame
    gl=Image.new('RGBA',c.size,(0,0,0,0)); d=ImageDraw.Draw(gl)
    d.rounded_rectangle((cx-u-u*0.3,by-u*0.3,cx+u+u*0.3,by+2*u+u*0.3),radius=int(u*0.25),fill=(255,190,30,70))
    glb=gl.filter(ImageFilter.GaussianBlur(u*0.15)); c.alpha_composite(glb)
    d=ImageDraw.Draw(c); d.rounded_rectangle((cx-u-u*0.3,by-u*0.3,cx+u+u*0.3,by+2*u+u*0.3),radius=int(u*0.25),outline=(255,190,30),width=max(5,int(u*0.07)))
    put(c,rect(2,1,OR),u,cx-u,by); put(c,rect(2,1,GR),u,cx-u,by+u)
    c.convert('RGB').save(f'{OUT}/G2-CPD-WE.webp','WEBP',quality=90)
if __name__=='__main__':
    for i in S['families']['CPD']:
        if len(sys.argv)>1 and i not in sys.argv[1:]: continue
        print(make_scene(i)); make_answers(i)
    if len(sys.argv)==1 or 'WE' in sys.argv: make_we()
