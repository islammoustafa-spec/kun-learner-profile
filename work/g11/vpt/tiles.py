import sys; sys.path.insert(0,"/home/user/kun-learner-profile/work/g11/vpt")
from comp import O, mirror
from PIL import Image, ImageFilter, ImageDraw
import numpy as np
OUT='/home/user/kun-learner-profile/output/grade 11/VPT/'
HH={'fan':440,'router':300,'speaker':450,'monitor':380,'lamp':500,'globe':440,'shelf':760,'oil_front':360,'oil_back':360,'mon_front':440,'mon_back':440,'mon_side':440}
def sz(n,k=1.0,flip=False):
    o=O[n]; h=HH[n]*k; f=h/o.height; i=o.resize((max(1,round(o.width*f)),round(h)),Image.LANCZOS)
    return mirror(i) if flip else i
def layout(items):
    Wc=3600;Hc=3600; cv=Image.new('RGBA',(Wc,Hc),(0,0,0,0)); sh=Image.new('L',(Wc,Hc),0); d=ImageDraw.Draw(sh)
    for im,cx,yb in items:
        x0=int(cx-im.width/2)+Wc//2; y1=int(yb)+Hc//2; w=im.width
        d.ellipse((x0+w*0.04,y1-w*0.05,x0+w*0.96,y1+w*0.06),fill=70)
    sh=sh.filter(ImageFilter.GaussianBlur(12))
    for im,cx,yb in items: cv.alpha_composite(im,(int(cx-im.width/2)+Wc//2,int(yb-im.height)+Hc//2))
    a=np.array(cv.split()[3]); s=np.array(sh); ys,xs=np.where((a>0)|(s>8))
    return cv,sh,(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
def finish(sets,name,fill=0.88,T=1024):
    res={L:layout(it) for L,it in sets.items()}
    mw=max(b[2]-b[0] for _,_,b in res.values()); mh=max(b[3]-b[1] for _,_,b in res.values()); z=min(T*fill/mw,T*fill/mh)
    for L,(cv,sh,bb) in res.items():
        cvc=cv.crop(bb); shc=sh.crop(bb); nw,nh=round(cvc.width*z),round(cvc.height*z)
        cvc=cvc.resize((nw,nh),Image.LANCZOS); shc=shc.resize((nw,nh),Image.LANCZOS)
        out=Image.new('RGB',(T,T),(242,242,242)); ox,oy=(T-nw)//2,(T-nh)//2
        out.paste((110,110,110),(ox,oy),shc.point(lambda v:int(v*0.8))); out.paste(cvc,(ox,oy),cvc)
        out.save(f'{OUT}{name}-{L}.webp','WEBP',quality=92); print(name,L,(nw,nh),round(z,3))
def row(names,gap=40,k=None):
    ims=[sz(n,(k or {}).get(n,1.0)) for n in names]; tot=sum(i.width for i in ims)+gap*(len(ims)-1); x=-tot/2; out=[]
    for i in ims: out.append((i,x+i.width/2,0)); x+=i.width+gap
    return out
def put(n,cx,yb,k=1.0,flip=False): return (sz(n,k,flip),cx,yb)
def col(f,m,b): return [put(b,260,-300,0.82),put(m,0,-150,0.9),put(f,-260,0)]
def quad4(fl,fr,bl,br,dx=300,up=330,back=0.8,bdx=170): return [put(bl,-bdx,-up,back),put(br,bdx,-up,back),put(fl,-dx,0),put(fr,dx,0)]
def q371(): finish({'a':row(['speaker','router','fan']),'b':row(['fan','router','speaker']),'c':row(['router','speaker','fan']),
    'd':[put('router',-300,-120,0.85),put('speaker',300,-120,0.85),put('fan',0,0,1.05)]},'q371',0.9)
def q372(): finish({'a':row(['lamp','globe','monitor']),'b':col('lamp','globe','monitor'),
    'c':[put('lamp',-260,-230,0.85),put('globe',260,-230,0.85),put('monitor',0,0,1.1)],'d':col('monitor','globe','lamp')},'q372',0.9)
def q373():
    t=lambda n,f=False:[put(n,0,0,1.0,f)]
    finish({'a':t('mon_side'),'b':t('mon_back'),'c':t('mon_side',True),'d':t('mon_front')},'q373',0.9)
def q374(): finish({'a':quad4('router','monitor','fan','speaker'),'b':quad4('speaker','fan','monitor','router'),'c':quad4('fan','router','speaker','monitor'),'d':quad4('fan','speaker','router','monitor')},'q374',0.9)
def q375():
    base=[put('shelf',0,-60,1.0)]
    finish({'a':base+[put('speaker',0,50,0.8)],'b':[put('fan',-400,0,0.85),put('shelf',0,0),put('speaker',400,0,0.85)],
      'c':base+[put('fan',0,50,0.8)],'d':base+[put('speaker',-190,50,0.8),put('fan',190,50,0.8)]},'q375',0.9)
def q376(): finish({'a':quad4('fan','router','speaker','monitor'),'b':quad4('router','fan','monitor','speaker'),'c':quad4('speaker','fan','monitor','router'),'d':quad4('monitor','speaker','router','fan')},'q376',0.9)
def q380():
    t=lambda n,f=False:[put(n,0,0,1.5,f)]
    finish({'a':t('oil_front'),'b':t('oil_back',True),'c':t('oil_front',True),'d':t('oil_back')},'q380',0.9)
if __name__=='__main__':
    for n in sys.argv[1:]: globals()['q'+n]()
