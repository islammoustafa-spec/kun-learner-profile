from lib import *
import functools
G=lambda f: functools.lru_cache(None)(f)
OR='#F28A1E'
def N_(sz): return int(sz*1.3)
# --- group = dict(items=[(icon,dx,dy,size)], w,h) units ~ tile px
def grp(items):
    xs=[];ys=[]
    for ic,dx,dy,s in items:
        bb=bbox_crop(ic).size; k=s/max(bb); w,h=bb[0]*k,bb[1]*k
        xs+= [dx-w/2,dx+w/2]; ys+=[dy-h/2,dy+h/2]
    cx=(min(xs)+max(xs))/2; cy=(min(ys)+max(ys))/2
    items=[(ic,dx-cx,dy-cy,s) for ic,dx,dy,s in items]
    return dict(items=items,w=max(xs)-min(xs),h=max(ys)-min(ys))
def place(bg,g,cx,cy,scale,**kw):
    for ic,dx,dy,s in g['items']:
        paste_icon(bg,ic,cx+dx*scale,cy+dy*scale,size=s*scale,**kw)
def one(ic,s): return grp([(ic,0,0,s)])
# ----- q33
R33=250
def hexw(): return one(f_poly_whole(N_(560),6,R33,OR),2*R33)
def octw(): return one(f_poly_whole(N_(560),8,R33,OR,math.radians(22.5)),2*R33*math.cos(math.radians(22.5)))
def hexcut(): return one(icon(f_cut_poly(N_(560),6,R33,[(i*60,i*60+60) for i in range(6)],OR,0,0.07),0.045),2*R33)
def octcut(k):
    if k==8: P=[(22.5+45*i,67.5+45*i) for i in range(8)]
    elif k==6: P=[(-90+60*i,-30+60*i) for i in range(6)]
    else: P=[(-90,90),(90,270)]
    return one(icon(f_cut_poly(N_(560),8,R33,P,OR,math.radians(22.5),0.07 if k!=2 else 0.08),0.045),2*R33*math.cos(math.radians(22.5)))
# ----- q34
def arrowG(rot): return one(f_arrow(N_(700),520,360,rot=rot),600)
def keyG(rot): return one(f_key(N_(700),640,rot=rot),640)
# ----- q35
BIG=520; SM=300
def sq(big,dots):
    S=BIG if big else SM; r=S*0.075
    if dots==3: d=[(-S*0.25,0),(0,0),(S*0.25,0)]
    elif dots==9: d=dotgrid(3,3,S*0.25)
    return one(f_square(N_(S+40),S,'#2F6FD6',d,dotr=r),S)
def circ(big,dots):
    S=BIG if big else SM; r=S*0.075; R=S/2
    d={2:[(-R*0.3,-R*0.3),(R*0.3,R*0.3)],4:dotgrid(2,2,S*0.3),6:dotgrid(2,3,S*0.25)}[dots]
    return one(f_disc(N_(S+40),R,'#1FA67A',d,dotr=r),S)
# ----- q36
LIGHT='#A9CBF2'; DARK='#2F3FA0'
def half(shape,dirn,sh):
    f=Flat(N_(600)); 
    if shape=='tri': pts=[(-170,-190),(-170,190),(200,0)]
    else: pts=[(x,y) for x,y in [(-210,0)]] ; 
    if shape=='arrow':
        pts=[(p[1]*-1*-1,p[0]) for p in arrow_pts(420,340)]  # rotate up->right: (x,y)->(-y,x)
        pts=[(-y,x) for x,y in arrow_pts(420,340)]
    f.poly(pts,LIGHT)
    m=Image.new('L',f.im.size,0); md=ImageDraw.Draw(m)
    y0,y1=(-400,0) if sh=='T' else (0,400)
    md.polygon(f.P([(-400,y0),(400,y0),(400,y1),(-400,y1)]),fill=255)
    al=f.im.getchannel('A'); mm=Image.fromarray((np.asarray(m)&np.asarray(al)).astype('uint8'))
    f.im.paste(Image.new('RGBA',f.im.size,hexc(DARK)+(255,)),(0,0),mm)
    if dirn=='L': f.im=f.im.transpose(Image.FLIP_LEFT_RIGHT)
    return one(icon(f,0.05),380)
# ----- q37
def mk37(kind,sz):
    if kind=='sq': return f_square(N_(sz+40),sz,'#2F6FD6')
    if kind=='ci': return f_disc(N_(sz+40),sz/2,'#1FA67A')
    if kind=='st': return f_star(N_(sz+60),sz/2*1.0)
    if kind=='mo': return f_moon(N_(sz+60),sz/2*1.0)
BG_=230; SG_=115
def mix(bk,nb,sk,ns):
    rows={1:[1],2:[2],3:[2,1],4:[2,2]}[nb]; items=[]; gap=30
    y=0
    for r in rows:
        for j in range(r):
            items.append((mk37(bk,BG_),(j-(r-1)/2)*(BG_+gap),y,BG_))
        y+=BG_+gap
    y+=10
    for j in range(ns):
        items.append((mk37(sk,SG_),(j-(ns-1)/2)*(SG_+gap),y+(SG_-BG_)/2+ 0,SG_))
    return grp(items)
# ----- q38
def arrows(n,L,rot,stripes):
    W=L*0.7; gap=L*0.25
    return grp([(f_arrow(N_(int(L*1.4)),L,W,rot=rot,stripes='#17782E' if stripes else None),(j-(n-1)/2)*(W+gap),0,L*1.0) for j in range(n)]) if False else grp([(f_arrow(N_(int(L*1.4)),L,W,rot=rot,stripes='#17782E' if stripes else None),(j-(n-1)/2)*(W+gap),0,L) for j in range(n)])
def fishes(n,L,rot,stripes):
    W=L*0.62
    return grp([(f_fish(N_(int(L*1.3)),L,rot=rot,stripes='#0B4F8A' if stripes else None),(j-(n-1)/2)*(W+L*0.12),0,L) for j in range(n)])
# ----- q39
U=90;GP=14
def rowsG(n,rows,kind):
    per=n//rows; items=[]
    for r in range(rows):
        for j in range(per):
            ic=f_star(N_(U+40),U/2*1.05) if kind=='st' else f_disc(N_(U+40),U/2,'#2F6FD6')
            items.append((ic,(j-(per-1)/2)*(U+GP),(r-(rows-1)/2)*(U+GP),U))
    return grp(items)
