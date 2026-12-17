from lib import *
import functools
def N_(sz): return int(sz*1.3)
def grp(items):
    xs=[];ys=[]
    for ic,dx,dy,s in items:
        bb=bbox_crop(ic).size; k=s/max(bb); w,h=bb[0]*k,bb[1]*k
        xs+=[dx-w/2,dx+w/2]; ys+=[dy-h/2,dy+h/2]
    cx=(min(xs)+max(xs))/2; cy=(min(ys)+max(ys))/2
    items=[(ic,dx-cx,dy-cy,s) for ic,dx,dy,s in items]
    return dict(items=items,w=max(xs)-min(xs),h=max(ys)-min(ys))
def place(bg,g,cx,cy,scale,**kw):
    for ic,dx,dy,s in g['items']:
        paste_icon(bg,ic,cx+dx*scale,cy+dy*scale,size=s*scale,**kw)
def one(ic,s): return grp([(ic,0,0,s)])
def clearpoly(f,pts):
    f.d.polygon(f.P(pts),fill=(0,0,0,0))
def grain(f,amp=0.10,seed=3):
    a=np.asarray(f.im).astype(float); H,W=a.shape[:2]
    rng=np.random.RandomState(seed)
    y=np.arange(H)[:,None]; x=np.arange(W)[None,:]
    n=ndi.gaussian_filter(rng.randn(H,W),(2*SS,60*SS)); n/=max(1e-6,np.abs(n).max())
    g=1+amp*np.sin(y/(9.0*SS)+n*6)*0.8+amp*n*0.6
    a[...,:3]=np.clip(a[...,:3]*g[...,None],0,255); f.im=Image.fromarray(a.astype('uint8'),'RGBA'); f.d=ImageDraw.Draw(f.im)
# ---------- generic shapes
def kpts(kind,S):
    if kind=='sq': return [(-S/2,-S/2),(S/2,-S/2),(S/2,S/2),(-S/2,S/2)]
    if kind=='ci': return regpoly(72,S/2)
    if kind=='tri': return regpoly(3,S/math.sqrt(3),-math.pi/2)
    if kind=='hex': return regpoly(6,S/2,0)
    if kind=='pen': return regpoly(5,S/1.902,-math.pi/2)
    if kind=='star': return star_pts(S/2*1.05)
def shp(kind,S,col,hollow=False,dots=None,dotcol='#FFFFFF',dotr=None,bev=0.07,ring=0.6):
    f=Flat(N_(S+30)); pts=kpts(kind,S); f.poly(pts,col)
    if hollow: clearpoly(f,[(x*ring,y*ring) for x,y in pts])
    if dots:
        dr=dotr or S*0.06
        for x,y in dots: f.ell(x,y,dr,dr,dotcol)
    return icon(f,bev)
def dotball(S,col='#2F6FD6'):
    f=Flat(N_(S+20)); f.ell(0,0,S/2,S/2,col); return icon(f,0.2)
def dotsrows(rows,S=100,gap=26,col='#2F6FD6'):
    its=[]
    for i,n in enumerate(rows):
        for j in range(n): its.append((dotball(S,col),(j-(n-1)/2)*(S+gap),(i-(len(rows)-1)/2)*(S+gap),S))
    return grp(its)
# ---------- cut pieces
def f_pieces(N,polys,col,gap,wood=False,bev=0.05,rot=0):
    f=Flat(N)
    for p in polys:
        cx=sum(x for x,y in p)/len(p); cy=sum(y for x,y in p)/len(p); d=math.hypot(cx,cy) or 1
        sx,sy=(cx/d*gap,cy/d*gap) if d>1e-6 else (0,0)
        f.poly([(x+sx,y+sy) for x,y in p],col)
    if wood: grain(f)
    if rot: f.rot(rot)
    return icon(f,bev)
def arcpts(R,a0,a1,n=24): return [(R*math.cos(math.radians(a)),R*math.sin(math.radians(a))) for a in np.linspace(a0,a1,n)]
def sq4(S,col,gap=16,wood=False):
    h=S/2; Q=[[(0,0),(h,0),(h,h),(0,h)],[(-h,0),(0,0),(0,h),(-h,h)],[(0,-h),(h,-h),(h,0),(0,0)],[(-h,-h),(0,-h),(0,0),(-h,0)]]
    return f_pieces(N_(S+80),Q,col,gap,wood)
def tri_pts(S):
    R=S/math.sqrt(3); return regpoly(3,R,-math.pi/2)
def tri4(S,col,gap=14,wood=False):
    A,B,C=tri_pts(S); m=lambda p,q:((p[0]+q[0])/2,(p[1]+q[1])/2)
    ab,bc,ca=m(A,B),m(B,C),m(C,A)
    return f_pieces(N_(S+80),[[A,ab,ca],[ab,B,bc],[ca,bc,C],[ab,bc,ca]],col,gap,wood)
def tri3(S,col,gap=14,wood=False):
    A,B,C=tri_pts(S); cen=(0,0)
    return f_pieces(N_(S+80),[[cen,A,B],[cen,B,C],[cen,C,A]],col,gap,wood)
def tri2(S,col,gap=14,wood=False):
    A,B,C=tri_pts(S); m=((B[0]+C[0])/2,(B[1]+C[1])/2)
    return f_pieces(N_(S+80),[[A,B,m],[A,m,C]],col,gap,wood)
def disc4(S,col,gap=14,wood=False):
    R=S/2; P=[[(0,0)]+arcpts(R,a,a+90) for a in (0,90,180,270)]
    return f_pieces(N_(S+80),P,col,gap,wood)
def disc1(S,col,wood=False):
    f=Flat(N_(S+40)); f.ell(0,0,S/2,S/2,col)
    if wood: grain(f)
    return icon(f,0.05)
def tri1(S,col,wood=False):
    f=Flat(N_(S+40)); f.poly(tri_pts(S),col)
    if wood: grain(f)
    return icon(f,0.05)
def sq1(S,col):
    f=Flat(N_(S+40)); f.rrect(0,0,S,S,S*0.04,col); return icon(f,0.05)
# ---------- L shape and flag
def f_L(S,rot=0,col='#2F6FD6'):
    u=S/3; pts=[(-u*1.0,-S/2),(0,-S/2),(0,S/2-u),(u*1.0,S/2-u),(u*1.0,S/2),(-u*1.0,S/2)]
    # L: vertical bar left, foot to the right
    pts=[(-u,-S/2),(0,-S/2),(0,u*0.0+S/2-u),(u,S/2-u),(u,S/2),(-u,S/2)]
    f=Flat(N_(int(S*1.5))); f.poly(pts,col); f.rot(rot); return icon(f,0.08)
def f_flag(S,rot=0,pole='#9AA3B2',cloth='#E0262B'):
    f=Flat(N_(int(S*1.6)))
    f.rrect(-S*0.22,0,S*0.075,S,S*0.03,pole)
    f.ell(-S*0.22,-S/2,S*0.07,S*0.07,'#FFC21A')
    f.poly([(-S*0.18,-S*0.46),(S*0.34,-S*0.30),(S*0.34,S*0.08),(-S*0.18,S*0.0)] if False else [(-S*0.18,-S*0.47),(S*0.42,-S*0.47),(S*0.42,S*0.03),(-S*0.18,S*0.03)],cloth)
    f.rot(rot); return icon(f,0.06)
# ---------- q39 patterns
def clipq(f,quad,keepfull=False):
    """clip flat im to a quadrant ('TL' = x<=0,y<=0 ; 'T' = y<=0 half)"""
    c=f.c; n=f.N*SS; m=Image.new('L',(n,n),0); d=ImageDraw.Draw(m)
    if quad=='TL': d.rectangle([0,0,c,c],fill=255)
    elif quad=='T': d.rectangle([0,0,n,c],fill=255)
    else: d.rectangle([0,0,n,n],fill=255)
    a=np.asarray(f.im).copy(); a[...,3]=(a[...,3].astype(int)*np.asarray(m)//255).astype('uint8')
    f.im=Image.fromarray(a,'RGBA'); f.d=ImageDraw.Draw(f.im)
def line(f,p,q,w,col):
    a=f.P([p,q]); f.d.line(a,fill=hexc(col)+(255,),width=int(w*SS))
    for x,y in a: f.d.ellipse([x-w*SS/2,y-w*SS/2,x+w*SS/2,y+w*SS/2],fill=hexc(col)+(255,))
def snow_flat(R,col='#2F8FE0'):
    f=Flat(N_(2*R+60)); w=R*0.075
    for k in range(8):
        a=math.radians(45*k); ux,uy=math.cos(a),math.sin(a); px,py=-uy,ux
        L=R
        line(f,(0,0),(ux*L,uy*L),w,col)
        for t,bl in ((0.45,0.30),(0.72,0.22)):
            bx,by=ux*L*t,uy*L*t
            for s in (1,-1):
                dx=ux*0.7+px*0.7*s; dy=uy*0.7+py*0.7*s
                line(f,(bx,by),(bx+dx*L*bl,by+dy*L*bl),w*0.85,col)
    f.ell(0,0,R*0.12,R*0.12,col)
    return f
def window_flat(R,frame='#8A5A2B',pane='#3FA7E0'):
    f=Flat(N_(2*R+60)); w=R*0.09
    h=R*0.96
    for p,q in (((-h,-h),(h,-h)),((h,-h),(h,h)),((h,h),(-h,h)),((-h,h),(-h,-h))): line(f,p,q,w,frame)
    line(f,(-h,0),(h,0),w,frame); line(f,(0,-h),(0,h),w,frame)
    for sx in (-1,1):
        for sy in (-1,1):
            cx,cy=sx*R*0.5,sy*R*0.5; r=R*0.26
            f.poly([(cx,cy-r),(cx+r,cy),(cx,cy+r),(cx-r,cy)],pane)
    f.ell(0,0,R*0.11,R*0.11,'#FFC21A')
    return f
def pattern(kind,part,R,fold=True):
    f=(snow_flat if kind=='snow' else window_flat)(R)
    if part=='TL': clipq(f,'TL')
    elif part=='T': clipq(f,'T')
    ic=icon(f,0.045)
    if part in('TL','T') and fold:
        # fold lines drawn after shading: dashed indigo lines on the cut edges
        im=ic.copy(); N=im.size[0]; c=N/2; d=ImageDraw.Draw(im); col=(60,50,106,255); w=max(4,int(R*0.04))
        def dash(p,q):
            L=math.hypot(q[0]-p[0],q[1]-p[1]); n=int(L/(R*0.12))
            for i in range(0,n,2):
                a=i/n; b=min(1,(i+1)/n)
                d.line([(p[0]+(q[0]-p[0])*a,p[1]+(q[1]-p[1])*a),(p[0]+(q[0]-p[0])*b,p[1]+(q[1]-p[1])*b)],fill=col,width=w)
        if part=='TL':
            dash((c,c-R*1.02),(c,c+R*0.0)); dash((c-R*1.02,c),(c+R*0.0,c))
        else:
            dash((c-R*1.02,c),(c+R*1.02,c))
        ic=im
    return ic
