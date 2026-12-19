from items import *
def bm(ic): return max(bbox_crop(ic).size)
def one2(ic,size=None): return one(ic,size or bm(ic))
# ---------- explicit-shift pieces
def pieces_shift(N,polys,shifts,col,bev=0.05,rot=0):
    f=Flat(N)
    for p,(sx,sy) in zip(polys,shifts): f.poly([(x+sx,y+sy) for x,y in p],col)
    if rot: f.rot(rot)
    return icon(f,bev)
def grid_cut(nr,nc,W,H,sh,col,gap):
    """quad: rect W x H, top edge shifted right by sh/2, bottom left by sh/2 (parallelogram if sh!=0); cut nr x nc"""
    def M(x,y): return (x - sh*y/H, y)
    P=[];S=[]
    for i in range(nr):
        for j in range(nc):
            x0=-W/2+j*W/nc; x1=x0+W/nc; y0=-H/2+i*H/nr; y1=y0+H/nr
            P.append([M(x0,y0),M(x1,y0),M(x1,y1),M(x0,y1)]); S.append(((j-(nc-1)/2)*gap,(i-(nr-1)/2)*gap))
    return pieces_shift(int((W+abs(sh)+gap*nc)*1.3+40),P,S,col)
# ---------- shapes
COL=dict(ci='#1FA67A',tri='#E0702A',star='#FFC21A',hex='#8A4FD6')
def cyo(kind,S):
    if kind=='tri': return -(S/math.sqrt(3))/4
    if kind=='star': return -0.095*(S/2*1.05)
    return 0
def nest(big,small,bigfill,smallfill,BS,ss):
    ic=shp(big,BS,COL[big],hollow=not bigfill,ring=0.80)
    ib=shp(small,ss,COL[small],hollow=not smallfill,ring=0.62)
    return grp([(ic,0,0,bm(ic)),(ib,0,-cyo(big,BS)+cyo(small,ss),bm(ib))])
BIGS=dict(ci=300,tri=430,hex=320,star=360)
def nest6(big,small,bf,sf): return nest(big,small,bf,sf,BIGS[big],125 if small!='tri' else 140)
# ---------- flat helper
def hollowize(f,th):
    a=np.asarray(f.im).copy(); m=a[...,3]>127
    d=ndi.distance_transform_edt(m); a[...,3]=np.where(d>th*SS,0,a[...,3]); f.im=Image.fromarray(a,'RGBA'); f.d=ImageDraw.Draw(f.im)
def stripe(f,L,col,nb=4,vert_extent=None):
    """horizontal dark bands across f (in f coords), band period over height L centred"""
    m=Image.new('L',f.im.size,0); md=ImageDraw.Draw(m)
    for k in range(nb):
        y0=-L/2+L*(0.12+k*2/ (2*nb) *1.0)
        md.rectangle([0,f.c+y0*SS,f.im.size[0],f.c+(y0+L*0.09)*SS],fill=255)
    al=f.im.getchannel('A'); mm=Image.fromarray((np.asarray(m)&np.asarray(al)).astype('uint8'))
    f.im.paste(Image.new('RGBA',f.im.size,hexc(col)+(255,)),(0,0),mm)
def shape8(kind,S,col,striped=False,hollow=False,down=False,th=None):
    f=Flat(int(S*1.4+40))
    if kind=='tri': pts=tri_pts(S); L=S*0.87
    else: pts=arrow_pts(S*1.1,S*0.78); L=S*1.1
    f.poly(pts,col)
    if striped: stripe(f,L,'#8E3E0C' if True else col,nb=4)
    if hollow: hollowize(f,S*0.085)
    if down: f.rot(180)
    return icon(f,0.06)
def with_dots(shape,rows,dd=46,gap=12,sgap=40):
    bb=bbox_crop(shape).size; s=bm(shape); h=bb[1]
    items=[(shape,0,0,s)]
    y=h/2+sgap+dd/2
    for r in rows:
        for j in range(r): items.append((dotball(dd,'#2F6FD6'),(j-(r-1)/2)*(dd+gap),y,dd))
        y+=dd+gap
    return grp(items)
# ---------- 009
def star8_flat(R):
    f=Flat(N_(2*R+60))
    outer=[((R if i%2==0 else R*0.55)*math.cos(math.radians(-90+22.5*i)),(R if i%2==0 else R*0.55)*math.sin(math.radians(-90+22.5*i))) for i in range(16)]
    f.poly(outer,'#F2B01E')
    inner=[((R*0.62 if i%2==0 else R*0.30)*math.cos(math.radians(-67.5+22.5*i)),(R*0.62 if i%2==0 else R*0.30)*math.sin(math.radians(-67.5+22.5*i))) for i in range(16)]
    f.poly(inner,'#E0502A'); f.ell(0,0,R*0.17,R*0.17,'#FFE08A')
    return f
def clipw(f,a0,a1,R):
    n=f.im.size[0]; m=Image.new('L',(n,n),0)
    pts=[(0,0)]+[(2*R*math.cos(math.radians(a)),2*R*math.sin(math.radians(a))) for a in np.linspace(a0,a1,30)]
    ImageDraw.Draw(m).polygon(f.P(pts),fill=255)
    a=np.asarray(f.im).copy(); a[...,3]=(a[...,3].astype(int)*np.asarray(m)//255).astype('uint8'); f.im=Image.fromarray(a,'RGBA'); f.d=ImageDraw.Draw(f.im)
def dashes(ic,R,p,q,w):
    im=ic.copy(); d=ImageDraw.Draw(im); N=im.size[0]; c=N/2; col=(60,50,106,255)
    L=math.hypot(q[0]-p[0],q[1]-p[1]); n=max(2,int(L/(R*0.12)))
    for i in range(0,n,2):
        a=i/n; b=min(1,(i+1)/n)
        d.line([(c+p[0]+(q[0]-p[0])*a,c+p[1]+(q[1]-p[1])*a),(c+p[0]+(q[0]-p[0])*b,c+p[1]+(q[1]-p[1])*b)],fill=col,width=w)
    return im
def window2_flat(R):
    f=window_flat(R)
    for sx in (-1,1):
        for sy in (-1,1):
            cx,cy=sx*R*0.5,sy*R*0.5; r=R*0.40
            f.poly([(cx,cy-r),(cx+r,cy),(cx,cy+r),(cx-r,cy)],'#3FA7E0')
    f.ell(0,0,R*0.11,R*0.11,'#FFC21A')
    return f
def pat(kind,part,R):
    f=(star8_flat if kind=='star' else window2_flat)(R)
    if part=='TL': clipq(f,'TL')
    elif part=='W8': clipw(f,-90,-45,R)
    ic=icon(f,0.045); w=max(4,int(R*0.04))
    ext=R*1.0 if kind=='star' else R*0.96*1.0
    if part=='TL': ic=dashes(dashes(ic,R,(0,-R*1.0),(0,0),w),R,(-R*1.0,0),(0,0),w)
    if part=='W8':
        e=ext if kind=='star' else R*0.96*math.sqrt(2)
        ic=dashes(ic,R,(0,-R*0.97),(0,0),w); ic=dashes(ic,R,(e*math.cos(math.radians(-45))*0.97,e*math.sin(math.radians(-45))*0.97),(0,0),w)
    return ic
