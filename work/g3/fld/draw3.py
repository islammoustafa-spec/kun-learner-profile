import math, numpy as np, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageChops
ROOT='/home/user/kun-learner-profile'; OUT=f'{ROOT}/output/grade 3/FLD'; WEDIR=f'{ROOT}/output/grade 3/WE'; RAW=f'{ROOT}/work/raw'
SS=2
RED=(205,30,40)
LAV=(160,140,235); BLU=(105,170,240); PNK=(245,150,190); YEL=(254,209,97); ORA=(255,150,80)
# unit-square shapes: each returns list of polygons (or special)
def circ(cx,cy,r,n=96): return [(cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n)) for i in range(n)]
def P_square(cx,cy,r): return [(cx-r,cy-r),(cx+r,cy-r),(cx+r,cy+r),(cx-r,cy+r)]
def P_tri(cx,cy,r): return [(cx,cy-r),(cx+r,cy+r*.8),(cx-r,cy+r*.8)]
def P_diamond(cx,cy,r): return [(cx,cy-r*1.2),(cx+r,cy),(cx,cy+r*1.2),(cx-r,cy)]
def P_hdiam(cx,cy,r): return [(cx,cy-r*1.2),(cx,cy+r*1.2),(cx-r,cy)]   # left half, vertical edge on fold at x=cx
def P_star(cx,cy,r):
    p=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5; rr=r if i%2==0 else r*.45
        p.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    return p
def P_heart(cx,cy,r,n=140):
    p=[]
    for i in range(n):
        t=2*math.pi*i/n
        x=16*math.sin(t)**3; y=-(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))
        p.append((cx+x/17*r,cy+y/17*r))
    return p
def P_hcirc(cx,cy,r,n=60):  # lower half disc, flat edge on y=cy (fold at top)
    return [(cx+r*math.cos(math.pi*i/n),cy+r*math.sin(math.pi*i/n)) for i in range(n+1)]
SH={'square':P_square,'tri':P_tri,'diamond':P_diamond,'hdiam':P_hdiam,'star':P_star,'heart':P_heart,'hcirc':P_hcirc,'circle':circ}
def shape_mask(k,cx,cy,r,W):
    m=Image.new('L',(W,W),0); d=ImageDraw.Draw(m)
    if k=='moon':
        d.polygon([(x*W,y*W) for x,y in circ(cx,cy,r)],fill=255)
        d.polygon([(x*W,y*W) for x,y in circ(cx+r*.55,cy-r*.15,r*.82)],fill=0)
    elif k=='tri_base':  # triangle with base on fold (top y=cy), apex down
        pass
    else:
        d.polygon([(x*W,y*W) for x,y in SH[k](cx,cy,r)],fill=255)
    return m
# item spec: fold type, colour, scene key, shapes, wrong-kind
ITEMS={
 1:dict(f='v',col=LAV,bg='001',sh=[('heart',.26,.3,.1)]),
 2:dict(f='h',col=BLU,bg='002',sh=[('tri',.22,.66,.07),('tri',.38,.84,.07)]),
 3:dict(f='v',col=PNK,bg='003',sh=[('diamond',.18,.22,.085),('square',.36,.72,.07)]),
 4:dict(f='h',col=YEL,bg='004',sh=[('hdiam_t',.3,.5,.09)]),
 5:dict(f='v',col=ORA,bg='005',sh=[('hdiam',.5,.22,.16)]),
 6:dict(f='h',col=PNK,bg='006',sh=[('hcirc',.28,.5,.12),('star',.7,.78,.1)]),
 7:dict(f='d',col=LAV,bg='007',sh=[('square',.28,.47,.05)]),
 8:dict(f='vh',col=ORA,bg='008',sh=[('diamond',.25,.75,.09)],wrong=[('diamond',.5,.25,.09),('diamond',.25,.5,.09),('diamond',.5,.75,.09),('diamond',.75,.5,.09)]),
 9:dict(f='vh',col=BLU,bg='009',sh=[('square',.12,.76,.045)]),
 10:dict(f='v',col=BLU,bg='APP1',sh=[('moon',.27,.3,.12)]),
}
BASE={'001':(.5,.84),'002':(.5,.78),'003':(.5,.79),'004':(.55,.765),'005':(.5,.83),'006':(.5,.83),'007':(.47,.83),'008':(.5,.83),'009':(.5,.80),'APP1':(.52,.83)}
def masks_of(shapes,W):
    m=Image.new('L',(W,W),0)
    for k,cx,cy,r in shapes:
        if k=='hdiam_t':   # triangle whose base lies on the fold (y=cy), apex down; left-shifted
            mm=Image.new('L',(W,W),0); ImageDraw.Draw(mm).polygon([((cx-.17)*W,cy*W-1),((cx+.17)*W,cy*W-1),(cx*W,(cy+.2)*W)],fill=255)
            # extend slightly above fold line
            ImageDraw.Draw(mm).polygon([((cx-.17)*W,cy*W-4),((cx+.17)*W,cy*W-4),((cx+.17)*W,cy*W),((cx-.17)*W,cy*W)],fill=255)
        else: mm=shape_mask(k,cx,cy,r,W)
        m=ImageChops.lighter(m,mm)
    return m
def clipr(fold,W):
    c=Image.new('L',(W,W),0); d=ImageDraw.Draw(c)
    if fold=='v': d.rectangle((0,0,W//2-1,W),fill=255)
    elif fold=='h': d.rectangle((0,W//2,W,W),fill=255)
    elif fold=='vh': d.rectangle((0,W//2,W//2-1,W),fill=255)
    else: d.polygon([(0,0),(0,W),(W,W)],fill=255)
    return c
LR=lambda m:m.transpose(Image.FLIP_LEFT_RIGHT); UD=lambda m:m.transpose(Image.FLIP_TOP_BOTTOM)
TR=lambda m:m.transpose(Image.TRANSPOSE); AT=lambda m:m.transpose(Image.TRANSVERSE)
U=ImageChops.lighter
def holes(n,W,kind):
    it=ITEMS[n]; f=it['f']
    shapes=it['sh']
    if kind=='wrong' and 'wrong' in it: return masks_of(it['wrong'],W)
    F=ImageChops.multiply(masks_of(shapes,W),clipr(f,W))
    if kind=='one': return F
    if kind=='full':
        return {'v':lambda:U(F,LR(F)),'h':lambda:U(F,UD(F)),'d':lambda:U(F,TR(F)),'vh':lambda:U(U(F,LR(F)),UD(U(F,LR(F))))}[f]()
    if kind=='two': return U(F,LR(F))
    if kind=='wrong':
        if 'wrong' in it: return F
        return {'v':lambda:U(F,UD(F)),'h':lambda:U(F,LR(F)),'d':lambda:U(F,LR(F)),'vh':lambda:U(U(F,TR(F)),U(AT(F),UD(LR(F))))}[f]()
def shade(col,f): return tuple(max(0,min(255,int(v*f))) for v in col)
def paper(alpha,col,dash=None,crease=None,T=8):
    """alpha: L mask (SS) -> RGBA at SS with thickness, bevel, gloss. dash: list of (x0,y0,x1,y1) segments in SS px (red dashed). crease: list of segments."""
    W,H=alpha.size; pad=(T+4)*SS
    A=Image.new('L',(W+2*pad,H+2*pad),0); A.paste(alpha,(pad,pad)); a=np.asarray(A).astype(float)/255
    Wp,Hp=A.size
    yy,xx=np.mgrid[0:Hp,0:Wp]
    g=1.07-0.14*(((xx-pad)/W)*.45+((yy-pad)/H)*.55)
    face=np.zeros((Hp,Wp,3))
    for i in range(3): face[...,i]=col[i]*g
    # bevel: top-left edge light, bottom-right dark
    def shift(m,dx,dy):
        return np.asarray(ImageChops.offset(m,dx,dy)).astype(float)/255
    b=3*SS
    hl=(a-shift(A,b,b)).clip(0,1); sd=(a-shift(A,-b,-b)).clip(0,1)
    hl=np.asarray(Image.fromarray((hl*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2*SS))).astype(float)/255
    sd=np.asarray(Image.fromarray((sd*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2*SS))).astype(float)/255
    face=face*(1-0.28*sd)[...,None]; face=face+(255-face)*(0.45*hl)[...,None]
    # gloss sheen
    sheen=np.clip(1-np.abs(((xx-pad)/W)*1.0+((yy-pad)/H)*0.6-0.35)/0.18,0,1)*0.10
    face=face+(255-face)*sheen[...,None]
    face=np.clip(face,0,255).astype('uint8')
    out=Image.new('RGBA',A.size,(0,0,0,0))
    side=Image.new('RGBA',A.size,shade(col,.62)+(255,))
    for k in range(T*SS,0,-1):
        off=ImageChops.offset(A,int(k*.8),k)
        out.paste(side,(0,0),off)
    fi=Image.fromarray(face,'RGB').convert('RGBA'); out.paste(fi,(0,0),A)
    d=ImageDraw.Draw(out)
    for (x0,y0,x1,y1) in (crease or []):
        d.line((x0+pad,y0+pad,x1+pad,y1+pad),fill=shade(col,.78)+(160,),width=2*SS)
        d.line((x0+pad+2*SS,y0+pad+2*SS,x1+pad+2*SS,y1+pad+2*SS),fill=(255,255,255,90),width=1*SS)
    for (x0,y0,x1,y1) in (dash or []):
        L=math.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/L,(y1-y0)/L; t=0; dl,gp=18*SS,12*SS
        while t<L:
            e=min(t+dl,L); d.line((x0+ux*t+pad,y0+uy*t+pad,x0+ux*e+pad,y0+uy*e+pad),fill=RED+(255,),width=7*SS); t+=dl+gp
    return out
def down(im): return im.resize((im.width//SS,im.height//SS),Image.LANCZOS)
def folded(n,S):
    W=S*SS; it=ITEMS[n]; f=it['f']; H=holes(n,W,'one')
    # folded alpha
    if f=='d':
        shp=Image.new('L',(W,W),0); ImageDraw.Draw(shp).polygon([(0,0),(0,W),(W,W)],fill=255)
        alpha=ImageChops.multiply(shp,ImageChops.invert(H))
        ins=14*SS; dash=[(ins,ins*1.6,W-ins*1.6,W-ins)]
        # dashed line parallel to hypotenuse, just inside
        dash=[(ins*1.4,ins*0.5+ins*1.4*0,W-ins*0.5,W-ins*1.4)]
        return paper(alpha,it['col'],dash=[(10*SS,10*SS-0,W-10*SS-10*SS,W-10*SS-0)][0:0]+[(14*SS,4*SS,W-4*SS,W-14*SS)])
    box={'v':(0,0,W//2,W),'h':(0,W//2,W,W),'vh':(0,W//2,W//2,W)}[f]
    Hc=H.crop(box); alpha=ImageChops.invert(Hc); w,h=alpha.size; ins=11*SS
    dash=[]
    if f in('v','vh'): dash.append((w-ins,12*SS,w-ins,h-12*SS))
    if f in('h','vh'): dash.append((12*SS,ins,w-12*SS,ins))
    return paper(alpha,it['col'],dash=dash)
def opened(n,S,kind='full'):
    W=S*SS; it=ITEMS[n]; f=it['f']; H=holes(n,W,kind); alpha=ImageChops.invert(H)
    cr=[]
    if f in('v','vh'): cr.append((W//2,0,W//2,W))
    if f in('h','vh'): cr.append((0,W//2,W,W//2))
    if f=='d': cr.append((0,0,W,W))
    return paper(alpha,it['col'],crease=cr)
def fixflip(n,im,kind):  # keep 'one part' etc. as is
    return im
def put(cv,im,x,y,shadow=True,contact=False):
    al=im.getchannel('A'); w,h=im.size
    if shadow:
        sh=Image.new('L',cv.size,0); sh.paste(al,(x+14,y+12))
        sh=sh.filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.30))
        cv.paste((40,30,20),(0,0),sh)
    if contact:
        c=Image.new('L',cv.size,0); ImageDraw.Draw(c).ellipse((x-4,y+h-16,x+w+50,y+h+14),fill=130)
        c=c.filter(ImageFilter.GaussianBlur(9)); cv.paste((40,30,20),(0,0),c)
    cv.paste(im,(x,y),im)
def backdrop(k): return Image.open(f'{RAW}/g3fld_{k}.png').convert('RGB').resize((1672,941),Image.LANCZOS)
def scene(n,path):
    it=ITEMS[n]; bx,by=BASE[it['bg']]; S=620 if it['f']=='vh' else (520 if it['f']!='d' else 470)
    if it['f']=='vh': S=640
    im=down(folded(n,S)); cv=backdrop(it['bg'])
    x=int(bx*1672-im.width/2); y=int(by*941-im.height)
    put(cv,im,x,y,shadow=False,contact=True); cv.save(path,'WEBP',quality=90); return cv
def tile(im,path,Z=None):
    cv=Image.new('RGB',(1024,1024),(242,242,242))
    bb=im.getbbox(); im=im.crop(bb); x=(1024-im.width)//2; y=(1024-im.height)//2
    sh=Image.new('L',cv.size,0); sh.paste(im.getchannel('A'),(x+10,y+18))
    sh=sh.filter(ImageFilter.GaussianBlur(20)).point(lambda v:int(v*.22)); cv.paste((60,60,60),(0,0),sh)
    cv.paste(im,(x,y),im); cv.save(path,'WEBP',quality=92)
ANS={1:'AB'+'CD',}
# order of kinds per item: key letter and the others: F full, 1 one-part, W wrong, U unfolded; D/T/two variants
LAYOUT={1:('F','1','W','U'),2:('1','W','U','F'),3:('W','U','F','1'),4:('U','F','1','W'),5:('F','1','W','U'),
        6:('1','W','U','F'),7:('W','U','F','1'),8:('2','F','1','W'),9:('F','1','W','2'),10:('1','W','U','F')}
def obj(n,c,S=560):
    return {'F':lambda:opened(n,S,'full'),'1':lambda:opened(n,S,'one'),'W':lambda:opened(n,S,'wrong'),'2':lambda:opened(n,S,'two'),'U':lambda:folded(n,S)}[c]()
def answers(n,OUTD,qn):
    for L,c in zip('abcd',LAYOUT[n]): tile(down(obj(n,c)),f'{OUTD}/q{qn}-{L}.webp')
def we(path):
    # WE: v fold, one square hole at (.27,.5)
    ITEMS[0]=dict(f='v',col=YEL,bg='001',sh=[('square',.26,.4,.09)])
    cv=backdrop('001'); f=down(folded(0,280)); o=down(opened(0,300,'full'))
    ox=(1672-o.width)//2; oy=int(.86*941)-o.height; fx=(1672-f.width)//2; fy=oy-60-f.height
    glow=Image.new('RGBA',cv.size,(0,0,0,0)); gd=ImageDraw.Draw(glow)
    gd.rounded_rectangle((ox-30,oy-30,ox+o.width+30,oy+o.height+30),radius=30,fill=(255,190,30,170))
    glow=glow.filter(ImageFilter.GaussianBlur(22)); cv.paste(glow,(0,0),glow)
    fr=Image.new('RGBA',cv.size,(0,0,0,0)); ImageDraw.Draw(fr).rounded_rectangle((ox-20,oy-20,ox+o.width+20,oy+o.height+20),radius=22,outline=(255,190,30,255),width=10)
    put(cv,f,fx,fy); put(cv,o,ox,oy); cv.paste(fr,(0,0),fr)
    os.makedirs(WEDIR,exist_ok=True); cv.save(path,'WEBP',quality=90)
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    sel=[int(a) for a in sys.argv[1:]] or list(range(1,11))
    for n in sel:
        qn=310+n; scene(n,f'{OUT}/q{qn}.webp'); answers(n,OUT,qn)
    if not sys.argv[1:]: we(f'{WEDIR}/G3-FLD-WE.webp')
