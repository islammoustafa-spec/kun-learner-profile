# v2: big objects, two-tier shelf layout when one line cannot hold them. Run from repo root.
import sys, math
sys.path.insert(0,'work/g11/ser')
from scene import G,SPEC,dashed,glow_frame,yellow_arrow,BASE,BG,OUT
from lib import *
_E={1:566,2:584,3:545,4:564,5:580,6:540,7:524,8:570,9:572,10:560}
BE={1:_E[3],2:_E[4],3:_E[5],4:_E[6],5:_E[7],6:_E[8],7:_E[9],8:_E[10],9:597,10:_E[1]}   # bench back edge in the 1672x941 bg
U0={1:70,2:44,3:200,4:46,5:64,6:120,7:235,8:46,9:200,10:56}
GK={3:.2,7:.2,9:.2,6:.3}
DEFGK=.3
GK[9]=.1
BASE[1]=.795
THREE=set()
MARG={9:40}
TARGET={3:200,7:230,9:200,6:100}   # one line if unit >= this
def dashed2(c,box,r,w,dash,gap):
    x0,y0,x1,y1=box; S=2; lay=Image.new('RGBA',(c.width*S,c.height*S),(0,0,0,0))
    pts=[]
    def line(ax,ay,bx,by):
        n=max(1,int(math.hypot(bx-ax,by-ay))); return [(ax+(bx-ax)*k/n,ay+(by-ay)*k/n) for k in range(n)]
    def arc(cx,cy,a0):
        n=max(8,int(math.pi/2*r)); return [(cx+r*math.cos(math.radians(a0+k*90/n)),cy+r*math.sin(math.radians(a0+k*90/n))) for k in range(n)]
    pts+=line(x0+r,y0,x1-r,y0)+arc(x1-r,y0+r,-90)+line(x1,y0+r,x1,y1-r)+arc(x1-r,y1-r,0)+line(x1-r,y1,x0+r,y1)+arc(x0+r,y1-r,90)+line(x0,y1-r,x0,y0+r)+arc(x0+r,y0+r,180)
    segs=[];seg=[];per=dash+gap
    for i,p in enumerate(pts):
        if i%per<dash: seg.append(p)
        else:
            if len(seg)>1: segs.append(seg)
            seg=[]
    if len(seg)>1: segs.append(seg)
    shl=Image.new('RGBA',lay.size,(0,0,0,0)); sd=ImageDraw.Draw(shl)
    rr=w*S/2
    for sg in segs:
        for x,y in sg[::2]: sd.ellipse((x*S+3-rr,y*S+4-rr,x*S+3+rr,y*S+4+rr),fill=(40,25,10,150))
    lay.alpha_composite(shl.filter(ImageFilter.GaussianBlur(3)))
    d=ImageDraw.Draw(lay)
    for sg in segs:
        for x,y in sg[::2]: d.ellipse((x*S-rr,y*S-rr,x*S+rr,y*S+rr),fill=(255,255,255,255))
    c.alpha_composite(lay.resize(c.size,Image.LANCZOS))
WE_SPEC=dict(g=[2,4,6,8],a=[10,0,0,0],key='a')
def plan(q,sp):
    kg=sp['a']['abcd'.index(sp['key'])]
    g0=[G(q,p,1.0) for p in sp['g']]+[G(q,kg,1.0)]
    N=len(g0); gk=GK.get(q,DEFGK); u0=U0[q]; M=30
    base1=int(BASE[q]*941)
    best=None
    opts=[None]+list(range(1,N))
    if q in THREE: opts=[(a,b) for a in range(1,N) for b in range(a+1,N)]
    for split in opts:
        if split is None: lines=[list(range(N))]
        elif isinstance(split,tuple): lines=[list(range(split[0])),list(range(split[0],split[1])),list(range(split[1],N))]
        else: lines=[list(range(split)),list(range(split,N))]
        sw=min(((1672-2*(M if split is not None else MARG.get(q,58)))/(sum(g0[i].width for i in L)+(len(L)-1)*gk*u0)) for L in lines)
        # height bound
        s=sw
        while s>0.3:
            h=[max(g0[i].height for i in L)*s for L in lines]
            hf=g0[0].height*s+140
            if len(lines)==1: ok = base1-max(h[0],hf)>=12
            elif len(lines)==2: ok = (871-h[1]-80)-max(h[0],hf)>=12
            else: ok = (871-h[2]-80-h[1]-80)-max(h[0],hf)>=12
            if ok: break
            s-=0.01
        cand=(s,lines)
        if split is None: single=cand
        if best is None or s>best[0]+1e-6: best=cand
    if q in THREE: return best,g0
    tgt=TARGET.get(q,10**9)
    if single[0]*u0>=tgt and q in TARGET: return single,g0
    # prefer single if within 4% of best
    if single[0]>=best[0]*0.96: return single,g0
    return best,g0

def vremap(bg,be,be2):
    if be2==be: return bg
    W,H=bg.size
    top=bg.crop((0,0,W,be)).resize((W,be2),Image.LANCZOS)
    bot=bg.crop((0,be,W,H))
    out=Image.new('RGBA',(W,H)); out.paste(top,(0,0)); out.paste(bot,(0,be2)); return out

def scene2(q,we=False,out=None,sp=None):
    sp=sp or SPEC[q]
    (s,lines),_=plan(q,sp)
    kg=sp['a']['abcd'.index(sp['key'])]
    items=[G(q,p,s) for p in sp['g']]; ans=G(q,kg,s); allg=items+[ans]; N=len(allg)
    u=U0[q]*s; gap=GK.get(q,DEFGK)*u
    bg=Image.open(BG%q).convert('RGBA').resize((1672,941),Image.LANCZOS)
    be=BE[q]; delta=int(BASE[q]*941)-be
    two=len(lines)>=2
    if two:
        base_last=871; be2=base_last-delta
        bg=vremap(bg,be,be2)
        hs_=[max(allg[i].height for i in L) for L in lines]
        bases=[0]*len(lines); bases[-1]=base_last
        for k in range(len(lines)-2,-1,-1): bases[k]=bases[k+1]-hs_[k+1]-80
        hs=min(delta+40,130); strip=bg.crop((0,be2,1672,be2+delta+40)).resize((1672,hs),Image.LANCZOS)
        d1=int(delta*hs/(delta+40))
        for k in range(len(lines)-1):
            y0=bases[k]-d1
            shd=Image.new('L',bg.size,0); ImageDraw.Draw(shd).rectangle((0,y0+hs-4,1672,y0+hs+10),fill=150); shd=shd.filter(ImageFilter.GaussianBlur(12))
            blk=Image.new('RGBA',bg.size,(40,22,8,255)); blk.putalpha(shd); bg.alpha_composite(blk)
            bg.alpha_composite(strip,(0,y0))
    else:
        bases=[int(BASE[q]*941)]
    pos={}; basey={}
    for L,b in zip(lines,bases):
        tot=sum(allg[i].width for i in L)+gap*(len(L)-1)
        # left-align lines to a common left margin? centre each line
        x=(1672-tot)/2 if len(lines)==1 else 30
        for i in L: pos[i]=x; basey[i]=b; x+=allg[i].width+gap
    shl=Image.new('L',bg.size,0); sd=ImageDraw.Draw(shl)
    for i,g in enumerate(allg):
        if i==N-1 and not we: continue
        b=basey[i]; sd.ellipse((pos[i]-4,b-0.09*u,pos[i]+g.width+0.25*u,b+0.14*u),fill=120)
    shl=shl.filter(ImageFilter.GaussianBlur(max(6,0.09*u))); blk=Image.new('RGBA',bg.size,(45,25,10,255)); blk.putalpha(shl); bg.alpha_composite(blk)
    a=ans; pad=int(min(0.14*u,0.45*gap)); b=basey[N-1]; x0=pos[N-1]
    box=(x0-pad,b-a.height-pad,x0+a.width+pad,b+pad)
    if we: glow_frame(bg,box)
    else: dashed2(bg,box,r=int(0.2*u),w=max(7,int(0.06*u)),dash=max(22,int(0.17*u)),gap=max(16,int(0.11*u)))
    for i,g in enumerate(allg):
        if i==N-1 and not we: continue
        paste(bg,g,pos[i],basey[i]-g.height+(4 if q!=3 else 0))
    f=items[0]; ar=yellow_arrow(int(min(90,max(70,0.6*u)))); ax=(pos[0]+(0.5*u if q in(1,2,4,6,8,10) and f.width>1.6*u else f.width/2))-ar.width/2; ay=basey[0]-f.height-ar.height+30
    paste(bg,ar,ax,ay)
    im=bg.convert('RGB'); im.save(out or OUT+f'q{q}.webp','WEBP',quality=92)
    return dict(q=q,s=round(s,3),unit=round(u),lines=lines,gap=round(gap),bases=bases,sizes=[(g.width,g.height) for g in allg])

TILE=680
def tiles2(q):
    sp=SPEC[q]
    if q==6:
        import scene as _s
        _s.G=lambda q_,p,s_=1.0: _s.bar_img(p,360*s_,24*s_,2*s_)
        globals()['G']=_s.G
    gs=[G(q,p,1.0) for p in sp['a']]
    s=TILE/max(max(g.width,g.height) for g in gs)
    for L,p in zip('abcd',sp['a']):
        g=G(q,p,s); W=H=1024
        cv=Image.new('RGBA',(W,H),(242,242,242,255))
        x=(W-g.width)//2; y=(H-g.height)//2
        sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).ellipse((x+g.width*0.04,y+g.height-18,x+g.width*0.96,y+g.height+26),fill=70)
        sh=sh.filter(ImageFilter.GaussianBlur(16)); blk=Image.new('RGBA',(W,H),(110,110,110,255)); blk.putalpha(sh); cv.alpha_composite(blk)
        al=g.getchannel('A').point(lambda v:int(v*0.22)); ds=Image.new('L',(W,H),0); ds.paste(al,(x+int(10*s/1.5),y+int(14*s/1.5))); ds=ds.filter(ImageFilter.GaussianBlur(14))
        b2=Image.new('RGBA',(W,H),(90,90,90,255)); b2.putalpha(ds); cv.alpha_composite(b2)
        paste(cv,g,x,y); cv.convert('RGB').save(OUT+f'q{q}-{L}.webp','WEBP',quality=92)
    return round(s,2),[(g.width,g.height) for g in [G(q,p,s) for p in sp['a']]]

if __name__=='__main__':
    qs=[int(a) for a in sys.argv[2:]] or range(1,11); mode=sys.argv[1]
    for q in qs:
        if mode=='scene': print(scene2(q))
        elif mode=='tiles': print(q,tiles2(q))
    if mode=='we': print(scene2(8,True,'output/grade 11/WE/G11-SER-WE.webp',sp=WE_SPEC))
