import math, numpy as np, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageChops
ROOT='/home/user/kun-learner-profile'; OUT=f'{ROOT}/output/grade 10/FLD'; WEDIR=f'{ROOT}/output/grade 10/WE'; RAW=f'{ROOT}/work/raw'
SS=2
RED=(205,30,40)
LAV=(160,140,235); BLU=(105,170,240); PNK=(245,150,190); YEL=(254,209,97); ORA=(255,150,80); GRN=(110,200,150); TEA=(80,190,200)
# ---- vector shapes (polygons in unit coords) ----
def circ(cx,cy,r,n=96): return [(cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n)) for i in range(n)]
def sq(cx,cy,r): return [(cx-r,cy-r),(cx+r,cy-r),(cx+r,cy+r),(cx-r,cy+r)]
def tri(cx,cy,r): return [(cx,cy-r),(cx+r,cy+r*.8),(cx-r,cy+r*.8)]
def diamond(cx,cy,r): return [(cx,cy-r*1.25),(cx+r,cy),(cx,cy+r*1.25),(cx-r,cy)]
def star(cx,cy,r):
    return [(cx+(r if i%2==0 else r*.45)*math.cos(-math.pi/2+i*math.pi/5),cy+(r if i%2==0 else r*.45)*math.sin(-math.pi/2+i*math.pi/5)) for i in range(10)]
def heart(cx,cy,r,n=140):
    p=[]
    for i in range(n):
        t=2*math.pi*i/n
        p.append((cx+16*math.sin(t)**3/17*r, cy-(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17*r))
    return p
def clip_half(poly,axis,val,keep):  # Sutherland-Hodgman against axis half-plane; axis 'x'/'y'; keep '>'/'<'
    def inside(p):
        v=p[0] if axis=='x' else p[1]
        return v>=val-1e-12 if keep=='>' else v<=val+1e-12
    out=[]
    for i in range(len(poly)):
        a,b=poly[i],poly[(i+1)%len(poly)]
        ia,ib=inside(a),inside(b)
        if ia: out.append(a)
        if ia!=ib:
            if axis=='x': t=(val-a[0])/(b[0]-a[0]); out.append((val,a[1]+t*(b[1]-a[1])))
            else: t=(val-a[1])/(b[1]-a[1]); out.append((a[0]+t*(b[0]-a[0]),val))
    return out
def clip_line(poly,f):  # keep f(p)>=0 for linear f
    out=[]
    for i in range(len(poly)):
        a,b=poly[i],poly[(i+1)%len(poly)]
        fa,fb=f(a),f(b)
        if fa>=0: out.append(a)
        if (fa>=0)!=(fb>=0):
            t=fa/(fa-fb); out.append((a[0]+t*(b[0]-a[0]),a[1]+t*(b[1]-a[1])))
    return out
# reflections
RX=lambda a:(lambda p:(2*a-p[0],p[1]))
RY=lambda b:(lambda p:(p[0],2*b-p[1]))
RD=lambda p:(p[1],p[0])              # x=y
RA=lambda p:(1-p[1],1-p[0])          # x+y=1
def refl(polys,fn): return [[fn(p) for p in poly] for poly in polys]
# ---- items: folds (sequence of reflection fns, in fold order), region F (polygon), holes (polys inside F) ----
Fq=[(0,.5),(.5,.5),(.5,1),(0,1)]
RB=lambda p:(p[1]-.5,p[0]+.5)   # fold along y=x+.5
RB=lambda p:(p[1]-.5,p[0]+.5)
Fq=[(0,.5),(.5,.5),(.5,1),(0,1)]
def arrow(cx,cy,L=.12,hw=.032,sw=.011):
    x0=cx-L/2; hb=cx+L*0.05
    return [(x0,cy-sw),(hb,cy-sw),(hb,cy-hw),(cx+L/2,cy),(hb,cy+hw),(hb,cy+sw)] and [(x0,cy-sw),(hb,cy-sw),(hb,cy-hw),(cx+L/2,cy),(hb,cy+hw),(hb,cy+sw),(x0,cy+sw)]
def unfold(polys,folds):
    S=list(polys)
    for f in reversed(folds): S=S+refl(S,f)
    return S
def cen(p): return (sum(a for a,b in p)/len(p),sum(b for a,b in p)/len(p))
def item(n):
    # n 0=WE 1..9, 10=APP1
    if n==0:
        return dict(F=[(0,0),(0,1),(1,1)],folds=[RD],holes=[star(.3,.62,.12)],col=BLU,dash=[((0,0),(1,1))],creases=[(0,0,1,1)])
    if n==1:
        qs=clip_line([(.7+(.15 if i%2==0 else .15*.45)*math.cos(math.pi/4+i*math.pi/5),.7+(.15 if i%2==0 else .15*.45)*math.sin(math.pi/4+i*math.pi/5)) for i in range(10)],lambda p:p[1]-p[0])
        return dict(F=[(0,0),(0,1),(1,1)],folds=[RD],holes=[heart(.22,.6,.11),qs],col=LAV,dash=[((0,0),(1,1))],
            creases=[(0,0,1,1)],wrong=lambda H,fo:H+refl(H,RX(.5)))
    if n==2:
        return dict(F=Fq,folds=[RX(.5),RY(.5)],holes=[star(.15,.8,.09)],col=BLU,dash=[((.5,.5),(.5,1)),((0,.5),(.5,.5))],
            creases=[(.5,0,.5,1),(0,.5,1,.5)],wrong=lambda H,fo:unfold(H,[RY(.65),RX(.5)]))
    if n==3:
        qc=clip_line(clip_line(circ(.5,.5,.17),lambda p:p[1]-p[0]),lambda p:1-p[0]-p[1])
        return dict(F=[(0,0),(0,1),(.5,.5)],folds=[RD,RA],holes=[qc,circ(.15,.44,.055)],col=PNK,dash=[((0,0),(.5,.5)),((.5,.5),(0,1))],
            creases=[(0,0,1,1),(0,1,1,0)],wrong=lambda H,fo:unfold(H,[RX(.5),RY(.5)]),rot=True)
    if n==4:
        return dict(F=[(0,.5),(.25,.5),(.25,1),(0,1)],folds=[RX(.5),RY(.5),RX(.25)],holes=[tri(.07,.64,.05),heart(.14,.86,.065)],col=YEL,
            dash=[((.25,.5),(.25,1)),((0,.5),(.25,.5))],creases=[(.5,0,.5,1),(0,.5,1,.5),(.25,0,.25,1),(.75,0,.75,1)],
            wrong=lambda H,fo:unfold(H,[RX(.5),RY(.5),RD]),few=lambda H,fo:unfold(H,fo[:-1]))
    if n==5:
        qc=clip_line(clip_line(circ(.5,.5,.16),lambda p:p[1]-.5),lambda p:1-p[0]-p[1])
        return dict(F=[(0,.5),(.5,.5),(0,1)],folds=[RX(.5),RY(.5),RA],holes=[sq(.12,.66,.05),qc],col=ORA,
            dash=[((0,.5),(.5,.5)),((.5,.5),(0,1))],creases=[(.5,0,.5,1),(0,.5,1,.5),(0,0,1,1),(0,1,1,0)],
            wrong=lambda H,fo:unfold(H,[RX(.5),RY(.5),RX(.25)]),few=lambda H,fo:unfold(H,fo[:-1]))
    if n==6:
        return dict(F=[(0,.75),(.25,.75),(.25,1),(0,1)],folds=[RX(.5),RY(.5),RX(.25),RY(.75)],holes=[heart(.125,.875,.075)],col=PNK,
            dash=[((.25,.75),(.25,1)),((0,.75),(.25,.75))],creases=[(.5,0,.5,1),(0,.5,1,.5),(.25,0,.25,1),(.75,0,.75,1),(0,.25,1,.25),(0,.75,1,.75)],
            wrong=lambda H,fo:[[(x+.25*i,y-.25*j) for x,y in q] for i in range(4) for j in range(4) for q in H],few=lambda H,fo:unfold(H,fo[:-1]))
    if n==7:
        return dict(F=[(0,.75),(.25,.75),(.25,1),(0,1)],folds=[RX(.5),RY(.5),RX(.25),RY(.75)],holes=[star(.085,.85,.055),sq(.185,.935,.03)],col=GRN,
            dash=[((.25,.75),(.25,1)),((0,.75),(.25,.75))],creases=[(.5,0,.5,1),(0,.5,1,.5),(.25,0,.25,1),(.75,0,.75,1),(0,.25,1,.25),(0,.75,1,.75)],
            wrong=lambda H,fo:[[(x+.25*i,y-.25*j) for x,y in q] for i in range(4) for j in range(4) for q in H],few=lambda H,fo:unfold(H,fo[:-1]))
    D8=[(0,.5),(.25,.75),(0,1)]
    c89=[(.5,0,.5,1),(0,.5,1,.5),(0,0,1,1),(0,1,1,0),(0,.5,.5,1),(.5,0,1,.5),(0,.5,.5,0),(.5,1,1,.5)]
    if n==8:
        return dict(F=D8,folds=[RX(.5),RY(.5),RA,RB],holes=[tri(.09,.75,.05)],col=TEA,
            dash=[((0,.5),(.25,.75)),((.25,.75),(0,1))],creases=c89,
            wrong=lambda H,fo:unfold(H,[RX(.5),RY(.5),RD,RX(.25)]),few=lambda H,fo:unfold(H,fo[:-1]))
    if n==9:
        hc=clip_line(circ(.1,.6,.045),lambda p:p[1]-p[0]-.5)
        return dict(F=D8,folds=[RX(.5),RY(.5),RA,RB],holes=[arrow(.085,.75),hc],col=LAV,
            dash=[((0,.5),(.25,.75)),((.25,.75),(0,1))],creases=c89,
            wrong=lambda H,fo:unfold(H,[RX(.5),RY(.5),RD,RX(.25)]),few=lambda H,fo:unfold(H,fo[:-1]),same=True)
    if n==10:
        return dict(F=[(0,0),(.5,0),(.5,1),(0,1)],folds=[RX(.5)],holes=[circ(.17,.3,.05),circ(.3,.68,.05)],col=ORA,dash=[((.5,0),(.5,1))],
            creases=[(.5,0,.5,1)],wrong=lambda H,fo:H+refl(H,RY(.5)))
def opened_polys(n,kind):
    it=item(n); H=it['holes']; fo=it['folds']
    if kind=='full': return unfold(H,fo)
    if kind=='one': return H
    if kind=='two': return H+refl(H,fo[-1])
    if kind=='few': return it['few'](H,fo)
    if kind=='wrong': return it['wrong'](H,fo)
    if kind=='same':   # arrows all same direction at the correct places
        A=H[0]; ac=cen(A); out=[]
        for p in unfold([A],fo): c=cen(p); out.append([(x-ac[0]+c[0],y-ac[1]+c[1]) for x,y in A])
        return out+unfold([H[1]],fo)
def mask_of(polys,W):
    m=Image.new('L',(W,W),0); d=ImageDraw.Draw(m)
    for p in polys:
        if len(p)>=3: d.polygon([(x*W,y*W) for x,y in p],fill=255)
    return m
def paper(alpha,col,dash=None,crease=None,T=8):
    W,H=alpha.size; pad=(T+4)*SS
    A=Image.new('L',(W+2*pad,H+2*pad),0); A.paste(alpha,(pad,pad)); a=np.asarray(A).astype(float)/255
    Wp,Hp=A.size; yy,xx=np.mgrid[0:Hp,0:Wp]
    g=1.07-0.14*(((xx-pad)/W)*.45+((yy-pad)/H)*.55)
    face=np.zeros((Hp,Wp,3))
    for i in range(3): face[...,i]=col[i]*g
    sh=lambda m,dx,dy:np.asarray(ImageChops.offset(m,dx,dy)).astype(float)/255
    b=3*SS
    hl=(a-sh(A,b,b)).clip(0,1); sd=(a-sh(A,-b,-b)).clip(0,1)
    bl=lambda x:np.asarray(Image.fromarray((x*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2*SS))).astype(float)/255
    hl=bl(hl); sd=bl(sd)
    face=face*(1-0.28*sd)[...,None]; face=face+(255-face)*(0.45*hl)[...,None]
    sheen=np.clip(1-np.abs(((xx-pad)/W)*1.0+((yy-pad)/H)*0.6-0.35)/0.18,0,1)*0.10
    face=face+(255-face)*sheen[...,None]; face=np.clip(face,0,255).astype('uint8')
    out=Image.new('RGBA',A.size,(0,0,0,0)); side=Image.new('RGBA',A.size,tuple(int(v*.62) for v in col)+(255,))
    for k in range(T*SS,0,-1): out.paste(side,(0,0),ImageChops.offset(A,int(k*.8),k))
    out.paste(Image.fromarray(face,'RGB').convert('RGBA'),(0,0),A)
    d=ImageDraw.Draw(out)
    for (x0,y0,x1,y1) in (crease or []):
        d.line((x0+pad,y0+pad,x1+pad,y1+pad),fill=tuple(int(v*.78) for v in col)+(160,),width=2*SS)
        d.line((x0+pad+2*SS,y0+pad+2*SS,x1+pad+2*SS,y1+pad+2*SS),fill=(255,255,255,90),width=SS)
    for (x0,y0,x1,y1) in (dash or []):
        L=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/L,(y1-y0)/L; t=0; dl,gp=18*SS,12*SS
        while t<L:
            e=min(t+dl,L); d.line((x0+ux*t+pad,y0+uy*t+pad,x0+ux*e+pad,y0+uy*e+pad),fill=RED+(255,),width=7*SS); t+=dl+gp
    return out
def down(im): return im.resize((im.width//SS,im.height//SS),Image.LANCZOS)
def bbox_unit(poly):
    xs=[p[0] for p in poly]; ys=[p[1] for p in poly]; return min(xs),min(ys),max(xs),max(ys)
def folded(n,S):
    W=S*SS; it=item(n); F=it['F']
    alpha=ImageChops.multiply(mask_of([F],W),ImageChops.invert(mask_of(it['holes'],W)))
    x0,y0,x1,y1=bbox_unit(F); box=(int(x0*W),int(y0*W),int(x1*W),int(y1*W)); alpha=alpha.crop(box)
    cx=sum(p[0] for p in F)/len(F); cy=sum(p[1] for p in F)/len(F)
    dash=[]
    for (a,b) in it['dash']:
        ins=0.025
        def mv(p):
            dx,dy=cx-p[0],cy-p[1]; L=math.hypot(dx,dy) or 1
            return p
        # shift segment towards centroid, perpendicular
        vx,vy=b[0]-a[0],b[1]-a[1]; L=math.hypot(vx,vy); nx,ny=-vy/L,vx/L
        mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2
        if (cx-mx)*nx+(cy-my)*ny<0: nx,ny=-nx,-ny
        sh=lambda p,t:(p[0]+nx*ins+(vx/L)*t*0.03,p[1]+ny*ins+(vy/L)*t*0.03)
        p0=sh(a,1); p1=sh(b,-1)
        dash.append(((p0[0]*W-box[0],p0[1]*W-box[1],p1[0]*W-box[0],p1[1]*W-box[1])))
    if it.get('rot'):  # rotate so apex points up
        w=alpha.size[0]; alpha=alpha.rotate(90,expand=True)
        dash=[(y0_,w-x0_,y1_,w-x1_) for (x0_,y0_,x1_,y1_) in dash]
    return paper(alpha,it['col'],dash=dash)

def opened(n,S,kind='full'):
    W=S*SS; it=item(n); polys=opened_polys(n,kind)
    alpha=ImageChops.invert(mask_of(polys,W))
    cr=[(a*W,b*W,c*W,d*W) for a,b,c,d in it['creases']]
    return paper(alpha,it['col'],crease=cr)
def put(cv,im,x,y,contact=True):
    w,h=im.size
    if contact:
        c=Image.new('L',cv.size,0); ImageDraw.Draw(c).ellipse((x-4,y+h-16,x+w+50,y+h+14),fill=130)
        c=c.filter(ImageFilter.GaussianBlur(9)); cv.paste((40,30,20),(0,0),c)
    cv.paste(im,(x,y),im)
BG={0:'008',1:'009',2:'APP1',3:'polar',4:'001',5:'002',6:'003',7:'004',8:'005',9:'006',10:'007'}
def backdrop(k):
    p=f'{RAW}/g10fld_polar.png' if k=='polar' else f'{RAW}/g9fld_{k}.png'
    return Image.open(p).convert('RGB').resize((1672,941),Image.LANCZOS)
BASEYk={'001':.84-.06,'002':.83-.05,'003':.77,'004':.76,'005':.80,'006':.81,'007':.80,'008':.80,'009':.81,'APP1':.78,'polar':.78}
BASEYk={'001':.78,'002':.83,'003':.77,'004':.84,'005':.80,'006':.77,'007':.76,'008':.80,'009':.81,'APP1':.78,'polar':.78}
HF={1:1,2:.5,3:1,4:.5,5:.5,6:.25,7:.25,8:.5,9:.5,10:1}
TARGET={1:500,2:420,3:700,4:520,5:430,6:420,7:420,8:520,9:520,10:500}
def scene(n,path):
    S=int(TARGET[n]/HF[n]); im=down(folded(n,S)); cv=backdrop(BG[n])
    put(cv,im,int(.5*1672-im.width/2),int(BASEYk[BG[n]]*941-im.height)); cv.save(path,'WEBP',quality=90); print(n,im.size); return cv
LAYOUT={1:'F1WU',2:'1W2F',3:'W2F1',4:'4F1W',5:'F1W4',6:'1WaF',7:'WaF1',8:'aF1W',9:'FSaW',10:'1WUF'}
def obj(n,c,S=560):
    if c=='U': return folded(n,S)
    k={'F':'full','1':'one','W':'wrong','2':'two','4':'few','a':'few','S':'same'}[c]
    return opened(n,S,k)
def tile(im,path,scale=1.0):
    cv=Image.new('RGB',(1024,1024),(242,242,242)); im=im.crop(im.getbbox())
    im=im.resize((int(im.width*scale),int(im.height*scale)),Image.LANCZOS)
    x=(1024-im.width)//2; y=(1024-im.height)//2
    sh=Image.new('L',cv.size,0); sh.paste(im.getchannel('A'),(x+10,y+16)); sh=sh.filter(ImageFilter.GaussianBlur(20)).point(lambda v:int(v*.22)); cv.paste((60,60,60),(0,0),sh)
    cv.paste(im,(x,y),im); cv.save(path,'WEBP',quality=92)
SQ=760
def answers(n,OUTD,qn):
    for L,c in zip('abcd',LAYOUT[n]): tile(down(obj(n,c,SQ)),f'{OUTD}/q{qn}-{L}.webp')
def we(path):
    cv=backdrop('008'); f=down(folded(0,440)); o=down(opened(0,440,'full'))
    base=int(.80*941); gap=150
    tot=f.width+gap+o.width; fx=(1672-tot)//2; ox=fx+f.width+gap
    fy=base-f.height; oy=base-o.height
    glow=Image.new('RGBA',cv.size,(0,0,0,0)); ImageDraw.Draw(glow).rounded_rectangle((ox-30,oy-30,ox+o.width+30,oy+o.height+30),radius=30,fill=(255,190,30,170))
    glow=glow.filter(ImageFilter.GaussianBlur(22)); cv.paste(glow,(0,0),glow)
    fr=Image.new('RGBA',cv.size,(0,0,0,0)); ImageDraw.Draw(fr).rounded_rectangle((ox-20,oy-20,ox+o.width+20,oy+o.height+20),radius=22,outline=(255,190,30,255),width=10)
    put(cv,f,fx,fy); put(cv,o,ox,oy); cv.paste(fr,(0,0),fr)
    cv.save(path,'WEBP',quality=90)
def main():
    os.makedirs(OUT,exist_ok=True); os.makedirs(WEDIR,exist_ok=True)
    if sys.argv[1:]==['we']: we(f'{WEDIR}/G10-FLD-WE.webp'); return
    sel=[int(a) for a in sys.argv[1:]] or list(range(1,11))
    for n in sel:
        qn=350+n; scene(n,f'{OUT}/q{qn}.webp'); answers(n,OUT,qn)
if __name__=='__main__': main()
