import math, numpy as np, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageChops
ROOT='/home/user/kun-learner-profile'; OUT=f'{ROOT}/output/grade 2/FLD'; RAW=f'{ROOT}/work/raw'
SS=2
BG={'museum':('fld_museum.png',.82,(254,209,97)),'farm':('fld_farm.png',.80,(120,205,130)),
    'hut':('fld_hut.png',.84,(110,175,240)),'desert':('fld_desert.png',.845,(245,160,195))}
RED=(205,30,40)
def circle(cx,cy,r,n=72): return [(cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n)) for i in range(n)]
def square(cx,cy,r): return [(cx-r,cy-r),(cx+r,cy-r),(cx+r,cy+r),(cx-r,cy+r)]
def tri(cx,cy,r): return [(cx,cy-r),(cx+r*1.0,cy+r*.8),(cx-r*1.0,cy+r*.8)]
def star(cx,cy,r):
    p=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5; rr=r if i%2==0 else r*.45
        p.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    return p
def starR(cx,cy,r):
    p=[]
    for i in range(10):
        a=i*math.pi/5; rr=r if i%2==0 else r*.45
        p.append((cx+rr*math.cos(a),cy+rr*math.sin(a)))
    return p
def heart(cx,cy,r,n=120):
    p=[]
    for i in range(n):
        t=2*math.pi*i/n
        x=16*math.sin(t)**3; y=-(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))
        p.append((cx+x/17*r,cy+y/17*r+0.0))
    return p
SH={'circle':circle,'square':square,'tri':tri,'star':star,'starR':starR,'heart':heart}
# item spec: fold, list of (shape,cx,cy,r,clip) ; clip=None or fold-edge clip
ITEMS={
 1:('v','museum',[('circle',.27,.5,.09)]),
 2:('h','farm',[('circle',.3,.72,.08),('circle',.68,.82,.08)]),
 3:('v','hut',[('circle',.25,.28,.08),('tri',.27,.7,.11)]),
 4:('h','desert',[('square',.42,.62,.06)]),
 5:('v','museum',[('heart',.5,.5,.2)]),
 6:('h','farm',[('starR',.5,.5,.22)]),
 7:('v','hut',[('circle',.5,.3,.14),('circle',.25,.72,.08)]),
 8:('vh','desert',[('circle',.25,.75,.075)]),
 9:('vh','museum',[('tri',.15,.84,.1)]),
 10:('v','farm',[('star',.26,.5,.13)]),
}
def region(fold):  # folded region in unit coords x0,y0,x1,y1
    return {'v':(0,0,.5,1),'h':(0,.5,1,1),'vh':(0,.5,.5,1)}[fold]
def hole_mask(spec,S):
    fold,_,shapes=spec; W=S*SS
    m=Image.new('L',(W,W),0); d=ImageDraw.Draw(m)
    for k,cx,cy,r in shapes:
        d.polygon([(x*W,y*W) for x,y in SH[k](cx,cy,r)],fill=255)
    x0,y0,x1,y1=region(fold); clip=Image.new('L',(W,W),0)
    ImageDraw.Draw(clip).rectangle((x0*W,y0*W,x1*W-1,y1*W-1),fill=255)
    return ImageChops.multiply(m,clip)
def flipLR(m): return m.transpose(Image.FLIP_LEFT_RIGHT)
def flipUD(m): return m.transpose(Image.FLIP_TOP_BOTTOM)
def lighter(c,f): return tuple(max(0,min(255,int(v*f))) for v in c)
def sheet(alpha,col,edges,fold_edges,dash_edges,W,H):
    """alpha: L mask (supersampled) of paper incl. holes. returns RGBA (supersampled)."""
    a=np.asarray(alpha).astype(float)/255
    yy,xx=np.mgrid[0:H,0:W]
    base=np.zeros((H,W,3))
    g=1.06-0.12*((xx/W)*.4+(yy/H)*.6)
    for i in range(3): base[...,i]=col[i]*g
    # edge band darker (thickness) via erosion
    er=alpha.filter(ImageFilter.MinFilter(2*5*SS//2*2+1))
    e=np.asarray(er).astype(float)/255
    band=(a-e).clip(0,1)
    base*= (1-0.2*band)[...,None]
    # fold edge highlight gradient
    for ed in fold_edges:
        dist={'right':W-1-xx,'left':xx,'top':yy,'bottom':H-1-yy}[ed]
        t=np.clip(dist/(34*SS),0,1)
        f=1.0+0.10*(1-t)-0.0
        base*=f[...,None]
        line=(dist<3*SS)
        base[line]*=0.82
    img=np.clip(base,0,255).astype('uint8')
    im=Image.fromarray(img,'RGB').convert('RGBA'); im.putalpha(alpha)
    d=ImageDraw.Draw(im)
    for ed in dash_edges:
        inset=12*SS; dash,gap=18*SS,12*SS; w=7*SS
        if ed in('right','left'):
            x=(W-inset) if ed=='right' else inset; y=14*SS
            while y<H-14*SS:
                d.line((x,y,x,min(y+dash,H-14*SS)),fill=RED+(255,),width=w); y+=dash+gap
        else:
            y=inset if ed=='top' else H-inset; x=14*SS
            while x<W-14*SS:
                d.line((x,y,min(x+dash,W-14*SS),y),fill=RED+(255,),width=w); x+=dash+gap
    return im
def folded_img(spec,S,dash=True):
    fold,sc,_=spec; col=BG[sc][2]; Hm=hole_mask(spec,S); W=S*SS
    x0,y0,x1,y1=region(fold); box=(int(x0*W),int(y0*W),int(x1*W),int(y1*W))
    holes=Hm.crop(box); w,h=holes.size
    alpha=ImageChops.invert(holes)
    fe={'v':['right'],'h':['top'],'vh':['right','top']}[fold]
    im=sheet(alpha,col,None,fe,fe if dash else [],w,h)
    return im
def opened_img(spec,S,which='full',flip_choice=None):
    fold,sc,_=spec; col=BG[sc][2]; F=hole_mask(spec,S); W=S*SS
    if fold=='v': full=ImageChops.lighter(F,flipLR(F)); part=F
    elif fold=='h': full=ImageChops.lighter(F,flipUD(F)); part=F
    else:
        LR=ImageChops.lighter(F,flipLR(F)); full=ImageChops.lighter(LR,flipUD(LR)); part=F
    if which=='full': H=full
    elif which=='one': H=part
    elif which=='two': H=ImageChops.lighter(F,flipLR(F))
    alpha=ImageChops.invert(H)
    im=sheet(alpha,col,None,[],[],W,W)
    # faint crease lines
    lay=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(lay); cl=(90,60,0,50)
    if fold in('v','vh'): d.line((W//2,0,W//2,W),fill=cl,width=2*SS)
    if fold in('h','vh'): d.line((0,W//2,W,W//2),fill=cl,width=2*SS)
    out=Image.alpha_composite(im,lay); out.putalpha(alpha)
    return out
def down(im): return im.resize((im.width//SS,im.height//SS),Image.LANCZOS)
def put(canvas,im,x,y,shadow='stand'):
    """paste RGBA im with top-left x,y on RGB canvas, with soft shadow."""
    al=im.getchannel('A'); w,h=im.size
    sh=Image.new('L',canvas.size,0); sh.paste(al,(x+18,y+10))
    sh=sh.filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.38))
    canvas.paste((40,30,20),(0,0),sh)
    if shadow=='stand':
        c=Image.new('L',canvas.size,0); ImageDraw.Draw(c).ellipse((x-6,y+h-14,x+w+40,y+h+22),fill=120)
        c=c.filter(ImageFilter.GaussianBlur(10)); canvas.paste((40,30,20),(0,0),c)
    canvas.paste(im,(x,y),im)
def backdrop(sc):
    return Image.open(f'{RAW}/{BG[sc][0]}').convert('RGB').resize((1672,941),Image.LANCZOS)
def scene(n,path):
    spec=ITEMS[n]; sc=spec[1]; S=560 if spec[0]=='vh' else 480
    if spec[0]=='vh': S=600
    cv=backdrop(sc); im=down(folded_img(spec,S))
    base=int(941*BG[sc][1]); x=(1672-im.width)//2; y=base-im.height
    put(cv,im,x,y); cv.save(path,'WEBP',quality=90)
def answer_tile(im,path):
    cv=Image.new('RGB',(1024,1024),(242,242,242))
    x=(1024-im.width)//2; y=(1024-im.height)//2
    put(cv,im,x,y,shadow=None); cv.save(path,'WEBP',quality=92)
def arrow(cv,x,y,w=120,h=90):
    d=Image.new('RGBA',cv.size,(0,0,0,0)); dr=ImageDraw.Draw(d)
    pts=[(x,y+h*.3),(x+w*.55,y+h*.3),(x+w*.55,y),(x+w,y+h*.5),(x+w*.55,y+h),(x+w*.55,y+h*.7),(x,y+h*.7)]
    dr.polygon(pts,fill=(254,209,97,255),outline=(60,50,106,255))
    sh=Image.new('L',cv.size,0); ImageDraw.Draw(sh).polygon([(a+6,b+10) for a,b in pts],fill=140)
    sh=sh.filter(ImageFilter.GaussianBlur(6)); cv.paste((40,30,20),(0,0),sh); cv.paste(d,(0,0),d)
def we(path):
    spec=ITEMS[1]; S=400; cv=backdrop('museum'); base=int(941*BG['museum'][1])
    f=down(folded_img(spec,S)); o=down(opened_img(spec,S,'full'))
    # gold frame/glow
    ox=1672//2+130; oy=base-o.height
    glow=Image.new('RGBA',cv.size,(0,0,0,0)); gd=ImageDraw.Draw(glow)
    gd.rounded_rectangle((ox-26,oy-26,ox+o.width+26,oy+o.height+26),radius=30,fill=(255,190,30,170))
    glow=glow.filter(ImageFilter.GaussianBlur(22)); cv.paste(glow,(0,0),glow)
    fr=Image.new('RGBA',cv.size,(0,0,0,0)); fd=ImageDraw.Draw(fr)
    fd.rounded_rectangle((ox-16,oy-16,ox+o.width+16,oy+o.height+16),radius=22,outline=(255,190,30,255),width=10)
    put(cv,f,1672//2-130-f.width-60,base-f.height)
    put(cv,o,ox,oy); cv.paste(fr,(0,0),fr)
    arrow(cv,1672//2-70,base-o.height//2-45)
    cv.save(path,'WEBP',quality=90)
def answers(n):
    spec=ITEMS[n]; fold=spec[0]; S=800; qn=296+n if n<10 else 306
    full=down(opened_img(spec,S,'full')); one=down(opened_img(spec,S,'one'))
    fol=down(folded_img(spec,S))
    two=down(opened_img(spec,S,'two'))
    return full,one,fol,two
LET={1:'AFB',2:'BFC',3:'FBC',4:'AFB',5:'OFC',6:'FBO',7:'AOF',8:'OTF',9:'TFO',10:'AOF'}
# letters per slot A,B,C: F=full(open, correct) ... defined below explicitly
ANS={1:'F1U',2:'1UF',3:'UF1',4:'F1U',5:'1UF',6:'UF1',7:'F1U',8:'12F',9:'2F1',10:'F1U'}
# codes: F=full opened(correct) 1=one part only U=unopened(folded) 2=two marks
def build(n):
    full,one,fol,two=answers(n); fold=ITEMS[n][0]
    def fl(im):
        if n%2==0: return im.transpose(Image.FLIP_TOP_BOTTOM if fold=='h' else Image.FLIP_LEFT_RIGHT)
        return im
    d={'F':full,'1':fl(one),'U':fol,'2':fl(two) if fold!='vh' else two.transpose(Image.FLIP_TOP_BOTTOM) if n%2==0 else two}
    return d
def make_all():
    os.makedirs(OUT,exist_ok=True)
    for n in range(1,11):
        q=296+n
        scene(n,f'{OUT}/q{q}.webp'); d=build(n)
        for L,c in zip('abc',ANS[n]): answer_tile(d[c],f'{OUT}/q{q}-{L}.webp')
    we(f'{OUT}/G2-FLD-WE.webp')
if __name__=='__main__': make_all()
