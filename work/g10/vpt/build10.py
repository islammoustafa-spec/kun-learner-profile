import numpy as np, sys
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
R='work/raw/'; OUT='output/grade 10/VPT/'
def load(f,i):
    im=Image.open(R+f).convert('RGBA'); h=im.width//2; r,c=divmod(i,2)
    t=im.crop((c*h,r*h,(c+1)*h,(r+1)*h)); a=np.array(t.split()[3]); a[a<40]=0
    a=ndi.binary_opening(a>0,iterations=2)*a
    lab,n=ndi.label(a>0)
    if n>1:
        sz=ndi.sum(a>0,lab,range(1,n+1)); keep=[k+1 for k,s in enumerate(sz) if s>0.05*sz.max()]; a=a*np.isin(lab,keep)
    t.putalpha(Image.fromarray(a.astype('uint8'))); ys,xs=np.where(a>0)
    return t.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
O={}
for k,(f,i) in {'globe':('g10vpt_gridA_rb.png',0),'tape':('g10vpt_gridA_rb.png',1),'bottle':('g10vpt_gridA_rb.png',2),'train':('g10vpt_gridA_rb.png',3),
 'bowl':('g10vpt_gridB_rb.png',0),'mill':('g10vpt_gridB_rb.png',1),'banana':('g10vpt_gridB_rb.png',2),'bear':('g10vpt_gridB_rb.png',3),
 'skate':('g10vpt_gridC_rb.png',0),'bell':('g10vpt_gridC_rb.png',1),'drum':('g10vpt_gridC_rb.png',2),'fridge':('g10vpt_gridC_rb.png',3),
 'hat':('g10vpt_gridD_rb.png',0),'pumpkin':('g10vpt_gridD_rb.png',1),'tablet':('g10vpt_gridD_rb.png',2),'glue':('g10vpt_gridD_rb.png',3),
 'cap':('g10vpt_gridE_rb.png',0),'lb_front':('g10vpt_gridE_rb.png',1),'lb_backL':('g10vpt_gridE_rb.png',2),'lb_backR':('g10vpt_gridE_rb.png',3),
 'can_front':('g10vpt_gridW_rb.png',0),'can_back':('g10vpt_gridW_rb.png',1),'can_sideA':('g10vpt_gridW_rb.png',2),'can_sideC':('g10vpt_gridW_rb.png',3)}.items():
    O[k]=load(f,i)
def sc(o,s):
    f=s/max(o.size); return o.resize((max(1,round(o.width*f)),max(1,round(o.height*f))),Image.LANCZOS)
def scf(o,f): return o.resize((max(1,round(o.width*f)),max(1,round(o.height*f))),Image.LANCZOS)
def mirror(o): return o.transpose(Image.FLIP_LEFT_RIGHT)
def layout_tile(items):
    Wc=3600; Hc=3600
    cv=Image.new('RGBA',(Wc,Hc),(0,0,0,0)); sh=Image.new('L',(Wc,Hc),0); d=ImageDraw.Draw(sh)
    for im,cx,yb in items:
        x0=int(cx-im.width/2)+Wc//2; y1=int(yb)+Hc//2; w=im.width
        d.ellipse((x0+w*0.04,y1-w*0.05,x0+w*0.96,y1+w*0.06),fill=70)
    sh=sh.filter(ImageFilter.GaussianBlur(12))
    for im,cx,yb in items:
        cv.alpha_composite(im,(int(cx-im.width/2)+Wc//2,int(yb-im.height)+Hc//2))
    a=np.array(cv.split()[3]); s=np.array(sh)
    ys,xs=np.where((a>0)|(s>8)); bb=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
    return cv,sh,bb
def finish(sets,name,fill=0.88,T=1024):
    res={L:layout_tile(it) for L,it in sets.items()}
    mw=max(b[2]-b[0] for _,_,b in res.values()); mh=max(b[3]-b[1] for _,_,b in res.values())
    z=min(T*fill/mw,T*fill/mh)
    for L,(cv,sh,bb) in res.items():
        cvc=cv.crop(bb); shc=sh.crop(bb); nw,nh=round(cvc.width*z),round(cvc.height*z)
        cvc=cvc.resize((nw,nh),Image.LANCZOS); shc=shc.resize((nw,nh),Image.LANCZOS)
        out=Image.new('RGB',(T,T),(242,242,242)); ox,oy=(T-nw)//2,(T-nh)//2
        out.paste((110,110,110),(ox,oy),shc.point(lambda v:int(v*0.8)))
        out.paste(cvc,(ox,oy),cvc)
        out.save(f'{OUT}{name}-{L}.webp','WEBP',quality=92); print(name,L,(nw,nh),'zoom',round(z,3))
def row(specs,gap=40,yb=0):
    ims=[sc(O[n],s) for n,s in specs]; tot=sum(i.width for i in ims)+gap*(len(ims)-1); x=-tot/2; out=[]
    for i in ims: out.append((i,x+i.width/2,yb)); x+=i.width+gap
    return out
def put(n,s,cx,yb,flip=False):
    i=sc(O[n],s)
    if flip: i=mirror(i)
    return (i,cx,yb)
def quad4(fl,fr,bl,br,S,dx=300,up=345,back=0.82,bdx=170):
    return [put(bl,S[bl]*back,-bdx,-up),put(br,S[br]*back,bdx,-up),put(fl,S[fl],-dx,0),put(fr,S[fr],dx,0)]
def q371():
    S={'globe':440,'tape':400,'bottle':460}
    r=lambda *n: row([(k,S[k]) for k in n],gap=30)
    D=[put('tape',S['tape']*0.8,-300,-120),put('bottle',S['bottle']*0.8,300,-120),put('globe',S['globe']*1.1,0,0)]
    finish({'a':r('bottle','tape','globe'),'b':r('globe','tape','bottle'),'c':r('tape','globe','bottle'),'d':D},'q371',0.9)
def q372():
    S={'train':560,'bowl':440,'mill':460}
    r=lambda *n: row([(k,S[k]) for k in n],gap=30)
    col=lambda f,m,b: [put(b,S[b]*0.84,250,-300),put(m,S[m]*0.92,0,-150),put(f,S[f],-250,0)]
    C=[put('bowl',S['bowl']*0.85,-260,-230),put('mill',S['mill']*0.85,260,-230),put('train',S['train'],0,0)]
    finish({'a':r('train','bowl','mill'),'b':col('mill','bowl','train'),'c':C,'d':col('train','bowl','mill')},'q372',0.9)
def q373():
    f=700/max(O['can_front'].size)
    t=lambda n:[(scf(O[n],f),0,0)]
    finish({'a':t('can_sideA'),'b':t('can_back'),'c':t('can_sideC'),'d':t('can_front')},'q373',0.9)
def q374():
    S={'banana':440,'bear':400,'skate':420,'bell':360}
    q=lambda *a: quad4(*a,S)
    finish({'a':q('bell','skate','bear','banana'),'b':q('bear','bell','banana','skate'),'c':q('banana','bear','skate','bell'),'d':q('bell','bear','skate','banana')},'q374',0.9)
def q376():
    S={'pumpkin':360,'tablet':420,'glue':440,'cap':380}
    q=lambda *a: quad4(*a,S)
    finish({'a':q('pumpkin','tablet','glue','cap'),'b':q('tablet','pumpkin','cap','glue'),'c':q('tablet','cap','pumpkin','glue'),'d':q('cap','glue','tablet','pumpkin')},'q376',0.9)
def q375():
    F=720; P=330; H=380
    base=[put('fridge',F,0,-60)]
    A=base+[put('drum',P,0,50)]
    Bq=[put('drum',P,-380,0),put('fridge',F,0,0),put('hat',H,390,0)]
    C=base+[put('hat',H,0,50)]
    D=base+[put('drum',P,-170,50),put('hat',H,170,50)]
    finish({'a':A,'b':Bq,'c':C,'d':D},'q375',0.9)
def q380():
    f=700/max(O['lb_front'].size)
    t=lambda n,fl=False:[(mirror(scf(O[n],f)) if fl else scf(O[n],f),0,0)]
    finish({'a':t('lb_front'),'b':t('lb_backR'),'c':t('lb_front',True),'d':t('lb_backL')},'q380',0.9)
if __name__=='__main__':
    for n in sys.argv[1:]: globals()['q'+n]()
