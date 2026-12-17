import sys; sys.path.insert(0,'work/g9/vpt')
from build import *
def row(specs,gap=50,yb=0):
    ims=[sc(O[n],s) if not isinstance(n,Image.Image) else sc(n,s) for n,s in specs]
    tot=sum(i.width for i in ims)+gap*(len(ims)-1); x=-tot/2; out=[]
    for i in ims: out.append((i,x+i.width/2,yb)); x+=i.width+gap
    return out
def put(n,s,cx,yb,flip=False):
    i=sc(O[n],s); 
    if flip: i=mirror(i)
    return (i,cx,yb)
def q371():
    S={'drone':520,'radio':400,'kit':400}
    r=lambda *n: row([(k,S[k]) for k in n],gap=28)
    D=[put('radio',340,-290,-110),put('kit',340,290,-110),put('drone',560,0,0)]
    finish({'a':r('kit','radio','drone'),'b':r('drone','radio','kit'),'c':r('radio','drone','kit'),'d':D},'q371',fill=0.93)
def q372():
    S={'trophy':440,'pot':400,'duck':380}
    r=lambda *n: row([(k,S[k]) for k in n],gap=30)
    col=lambda f,m,b,sx=0: [put(b,S[b]*0.84,330,-250),put(m,S[m]*0.92,0,-125),put(f,S[f],-330,0)]
    # B: trophy front, pot behind, duck back ; D: duck front, pot behind, trophy back
    # C: duck front, pot & trophy side by side behind
    C=[put('pot',S['pot']*0.85,-260,-230),put('trophy',S['trophy']*0.85,260,-230),put('duck',S['duck'],0,0)]
    finish({'a':r('trophy','pot','duck'),'b':col('trophy','pot','duck',120),'c':C,'d':col('duck','pot','trophy',0)},'q372',fill=0.93)
def q373():
    S=600
    t=lambda n: [put(n,S*(0.77 if n in('tp_starL','tp_starR') else 1),0,0)]
    finish({'a':t('tp_starL'),'b':t('tp_back'),'c':t('tp_starR'),'d':t('tp_front')},'q373',fill=0.9)
def quad4(fl,fr,bl,br,S,dx=300,up=345,back=0.82,bdx=170):
    return [put(bl,S[bl]*back,-bdx,-up),put(br,S[br]*back,bdx,-up),put(fl,S[fl],-dx,0),put(fr,S[fr],dx,0)]
def q374():
    S={'pine':400,'robot':380,'chess':400,'clock':340}
    q=lambda *a: quad4(*a,S)
    # A: robot L-front, clock R-front, pine L-back, chess R-back
    finish({'a':q('robot','clock','pine','chess'),'b':q('chess','pine','clock','robot'),'c':q('pine','robot','chess','clock'),'d':q('pine','chess','robot','clock')},'q374',fill=0.9)
def q376():
    S={'apple':340,'calc':400,'stapler':420,'speaker':360}
    q=lambda *a: quad4(*a,S)
    finish({'a':q('apple','calc','stapler','speaker'),'b':q('stapler','speaker','apple','calc'),'c':q('calc','apple','speaker','stapler'),'d':q('speaker','stapler','calc','apple')},'q376',fill=0.9)
def q375():
    W=640; P=300; B=300
    base=[put('ward',W,0,-60)]
    A=base+[put('pot',P,0,50)]
    Bq=base+[put('ball',B,0,50)]
    C=base+[put('ball',B,0,-90),put('pot',P,0,50)]   # ball shows above the pot, in front of the wardrobe
    D=base+[put('ball',B,-170,50),put('pot',P,170,50)]
    finish({'a':A,'b':Bq,'c':C,'d':D},'q375',fill=0.9)
def q380():
    S=620
    j=lambda n,f=False:[put(n,S,0,0,f)]
    finish({'a':j('jug_front'),'b':j('jug_back',True),'c':j('jug_front',True),'d':j('jug_back')},'q380',fill=0.9)
if __name__=='__main__':
    for n in sys.argv[1:]: globals()['q'+n]()
