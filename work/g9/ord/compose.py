import sys, numpy as np
sys.path.insert(0,'work/g9/ord')
from PIL import Image, ImageDraw, ImageFilter
import gen
W,H=1672,941
def buoy(col,h):
    S=4; w=int(h*.5); cw,ch=w*S,h*S
    im=Image.new('RGBA',(cw,ch),(0,0,0,0)); d=ImageDraw.Draw(im)
    base={'r':(214,32,36),'g':(34,170,70)}[col]; dk=tuple(int(c*.6) for c in base); lt=tuple(min(255,int(c*1.3)+40) for c in base)
    # body: tapered cylinder with rounded top
    d.polygon([(cw*.12,ch*.86),(cw*.88,ch*.86),(cw*.70,ch*.30),(cw*.30,ch*.30)],fill=base)
    d.polygon([(cw*.55,ch*.86),(cw*.88,ch*.86),(cw*.70,ch*.30),(cw*.58,ch*.30)],fill=dk)
    d.polygon([(cw*.22,ch*.80),(cw*.30,ch*.80),(cw*.38,ch*.34),(cw*.34,ch*.34)],fill=lt)
    d.ellipse((cw*.28,ch*.82,cw*.72,ch*.92),fill=dk)  # float ring below
    d.rectangle((cw*.20,ch*.60,cw*.80,ch*.66),fill=(250,250,250))
    d.rounded_rectangle((cw*.30,ch*.22,cw*.70,ch*.36),cw*.08,fill=base)
    d.rectangle((cw*.47,ch*.08,cw*.53,ch*.24),fill=(70,70,80))
    d.ellipse((cw*.38,ch*.0,cw*.62,ch*.14),fill=(255,230,120))
    return im.resize((w,h),Image.LANCZOS)
def ship(n,w):
    o=Image.open(f'work/g9/ord/ships/{n}_cut.png').convert('RGBA'); return o.resize((w,int(o.height*w/o.width)),Image.LANCZOS)
def put_shadow(bg,cx,base,w):
    sh=Image.new('L',bg.size,0); ImageDraw.Draw(sh).ellipse((cx-w*.46,base-w*.05,cx+w*.46,base+w*.07),fill=95)
    sh=sh.filter(ImageFilter.GaussianBlur(w*.035)); bg.paste((8,35,65,255),(0,0),sh)
def reflect(bg,o,x,y):
    r=o.transpose(Image.FLIP_TOP_BOTTOM); a=np.asarray(r).copy(); h=a.shape[0]
    fade=np.linspace(0.30,0,h)[:,None]; a[...,3]=(a[...,3]*fade).astype('uint8')
    r=Image.fromarray(a).filter(ImageFilter.GaussianBlur(3)); bg.alpha_composite(r,(x,y))
def lines(bg,cx=836,y0=250,ylast=700,hwlast=800):
    ts=[0.03,0.07,0.12,0.19,0.28,0.40,0.55,0.75,1.0]
    k=(hwlast-30)/(ylast-y0)
    for t in ts:  # far to near
        y=y0+(ylast-y0)*t; hw=30+(y-y0)*k; h=int(14+t*76)
        for col,x in (('r',cx-hw),('g',cx+hw)):
            b=buoy(col,h); bx=int(x-b.width/2); by=int(y-h*.88)
            sh=Image.new('L',bg.size,0); ImageDraw.Draw(sh).ellipse((x-b.width*.6,y-h*.04,x+b.width*.6,y+h*.09),fill=90)
            sh=sh.filter(ImageFilter.GaussianBlur(max(1,h*.03))); bg.paste((8,35,65,255),(0,0),sh)
            reflect(bg,b.crop((0,0,b.width,int(h*.9))),bx,int(y-h*.04)) if h>30 else None
            bg.alpha_composite(b,(bx,by))
CFG={4:(380,20),5:(310,15),6:(256,12)}
BASE=928
def ships(bg,names,base=BASE):
    n=len(names); w,gap=CFG[n]
    tot=n*w+(n-1)*gap; x0=(W-tot)//2; xs=[]
    for i,nm in enumerate(names):
        o=ship(nm,w); x=x0+i*(w+gap); y=base-o.height
        put_shadow(bg,x+w//2,base-6,w); reflect(bg,o.crop((0,int(o.height*.55),o.width,o.height)),x,base-8); bg.alpha_composite(o,(x,y)); xs.append((x,x+w,y,base))
    return xs
def top_of(n):
    w,_=CFG[n]; o=ship('square',w); return BASE-o.height
if __name__=='__main__':
    k=sys.argv[1]; src=sys.argv[2]
    bg=Image.open(src).convert('RGB').resize((W,H),Image.LANCZOS).convert('RGBA')
    n=len(gen.SET[k][1]); lines(bg,ylast=top_of(n)-6); xs=ships(bg,gen.SET[k][1])
    q=81+list(gen.SET).index(k)
    bg.convert('RGB').save(f'output/grade 9/ORD/q{q}.webp','WEBP',quality=90); print(k,q,xs[0][0],xs[-1][1],xs[0][2])
