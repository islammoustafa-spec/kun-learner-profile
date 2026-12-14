import re, json, sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
ROOT='/home/user/kun-learner-profile'
S=json.load(open(f'{ROOT}/work/sheet.json'))
OUT=f'{ROOT}/output/grade 2/ANA'
IND=(60,50,106)

def grad_lamp(size, kind):
    """RGBA lamp image size x size, supersampled."""
    n=size; yy,xx=np.mgrid[0:n,0:n].astype(float); c=(n-1)/2
    img=np.zeros((n,n,4))
    if kind=='round':
        r=n*0.5; d=np.hypot(xx-c,yy-c)/r
        mask=(d<=1).astype(float)
        # sphere shading
        hx,hy=c-0.28*r,c-0.32*r
        dh=np.hypot(xx-hx,yy-hy)/r
        base=np.array([255,98,46.]); dark=np.array([190,45,20.]); light=np.array([255,190,140.])
        t=np.clip(dh/1.3,0,1)[...,None]
        col=light*(1-t)**2+base*(1-(1-t)**2)
        rim=np.clip((d-0.6)/0.4,0,1)[...,None]
        col=col*(1-0.6*rim)+dark*0.6*rim
    else:
        # rounded square
        half=n*0.5; rad=n*0.16
        qx=np.abs(xx-c)-(half-rad); qy=np.abs(yy-c)-(half-rad)
        dist=np.hypot(np.maximum(qx,0),np.maximum(qy,0))+np.minimum(np.maximum(qx,qy),0)-rad
        mask=(dist<=0).astype(float)
        inner=np.clip(-dist/(n*0.12),0,1)  # 0 at edge ->1 inside
        top=np.array([90,170,255.]); base=np.array([35,110,225.]); dark=np.array([20,65,160.])
        v=(yy/n)[...,None]
        col=top*(1-v)+base*v
        edge=(1-inner)[...,None]
        col=col*(1-0.55*edge*(v>0.5))+dark*0.55*edge*(v>0.5)
        hl=np.exp(-(((xx-c*0.7)/(n*0.35))**2+((yy-c*0.55)/(n*0.2))**2))[...,None]
        col=col*(1-0.35*hl)+255*0.35*hl
    img[...,:3]=np.clip(col,0,255); img[...,3]=mask*255
    return Image.fromarray(img.astype('uint8'),'RGBA')

def board(w,h,rpos,spos,ss=3):
    W,H=w*ss,h*ss
    im=Image.new('RGBA',(W,H),(0,0,0,0))
    rad=int(0.07*H)
    card=Image.new('RGBA',(W,H),(0,0,0,0)); a=np.zeros((H,W,4),dtype='uint8')
    g=np.linspace(255,226,H)[:,None]
    a[...,0]=g; a[...,1]=g; a[...,2]=np.minimum(255,g+6)[:, :]; a[...,3]=255
    card=Image.fromarray(a,'RGBA')
    m=Image.new('L',(W,H),0); ImageDraw.Draw(m).rounded_rectangle((0,0,W-1,H-1),rad,fill=255)
    im.paste(card,(0,0),m)
    d=ImageDraw.Draw(im)
    ins=int(0.04*H)
    d.rounded_rectangle((ins,ins,W-ins,H-ins),int(rad*0.7),outline=IND+(255,),width=max(2,int(0.012*H)))
    gx0,gy0,gx1,gy1=ins*2,ins*2,W-ins*2,H-ins*2
    cw=(gx1-gx0)/5; ch=(gy1-gy0)/3
    lc=(165,160,205,255); lw=max(2,int(0.008*H))
    for i in range(6):
        x=gx0+i*cw; d.line((x,gy0,x,gy1),fill=lc,width=lw)
    for j in range(4):
        y=gy0+j*ch; d.line((gx0,y,gx1,y),fill=lc,width=lw)
    ls=int(min(cw,ch)*0.72)
    for kind,pos in (('round',rpos),('square',spos)):
        if pos is None: continue
        col,row=pos; cx=gx0+(col-0.5)*cw; cy=gy0+(row-0.5)*ch
        lamp=grad_lamp(ls,kind)
        # shadow
        sh=Image.new('L',(W,H),0); sm=lamp.split()[3]
        sh.paste(sm,(int(cx-ls/2+ls*0.05),int(cy-ls/2+ls*0.08)))
        sh=sh.filter(ImageFilter.GaussianBlur(ls*0.05))
        im.paste((60,50,106,255),(0,0),sh.point(lambda v:int(v*0.35)))
        im.paste(lamp,(int(cx-ls/2),int(cy-ls/2)),lamp)
    return im.resize((w,h),Image.LANCZOS)

def with_shadow(canvas,b,x,y,blur=8,off=(3,6),alpha=110):
    sh=Image.new('L',canvas.size,0); sh.paste(b.split()[3],(x+off[0],y+off[1]))
    sh=sh.filter(ImageFilter.GaussianBlur(blur))
    canvas.paste((30,25,70),(0,0),sh.point(lambda v:int(v*alpha/255)))
    canvas.paste(b,(x,y),b)

def find_cards(im):
    a=np.asarray(im.convert('RGB')).astype(int); found=[]
    for thr in (195,205,215):
        m=(a.min(2)>thr)&((a.max(2)-a.min(2))<28); m=ndi.binary_opening(m,iterations=3)
        lab,n=ndi.label(m)
        for i,sl in enumerate(ndi.find_objects(lab),1):
            w=sl[1].stop-sl[1].start; h=sl[0].stop-sl[0].start; area=(lab[sl]==i).sum()
            if 120<w<340 and 80<h<230 and 1.25<w/h<1.9 and area>0.75*w*h and sl[1].start>250:
                c=(sl[1].start,sl[0].start,sl[1].stop,sl[0].stop)
                if not any(abs(c[0]-f[0])<30 and abs(c[1]-f[1])<30 for f in found): found.append(c)
    return found
def parse(i):
    d=S['items'][i]; sc=d['Picture description for the designer']
    P=r'round lamp at \((\d),(\d)\) and (?:the )?square lamp at \((\d),(\d)\)'
    tr=re.findall(P+r' becomes (?:round lamp at \((\d),(\d)\) and square lamp at \((\d),(\d)\)|an empty board)',sc)
    def pp(t): return ((int(t[0]),int(t[1])),(int(t[2]),int(t[3])))
    lanes=[]
    for t in tr:
        inp=pp(t[:4]); out=pp(t[4:]) if t[4] else None
        lanes.append((inp,out))
    opts={}
    for L in 'ABC':
        m=re.search(P,d[f'{L} picture description']); opts[L]=pp(m.groups())
    return d,lanes,opts

def build(i):
    d,lanes,opts=parse(i); q=d['Question picture'].replace('.webp','')
    # check logic
    (r3,s3),_=lanes[2]; mir=lambda p:(6-p[0],p[1])
    assert lanes[0][1]==(mir(lanes[0][0][0]),mir(lanes[0][0][1])), i
    assert lanes[1][1]==(mir(lanes[1][0][0]),mir(lanes[1][0][1])), i
    exp=(mir(r3),mir(s3)); assert opts[d['Correct']]==exp,(i,opts,exp)
    assert len(set(opts.values()))==3
    raw=Image.open(f'{ROOT}/work/raw/ana-{q}.png').convert('RGB').resize((1672,941),Image.LANCZOS)
    cards=find_cards(raw)
    if len(cards)==4:
        xs_=sorted(cards,key=lambda c:c[0]); tops=sorted([c for c in cards if c[1]<470],key=lambda c:c[0])
        if len(tops)==2:
            dx=tops[1][0]-tops[0][0]; t=tops[1]; cards.append((t[0]+dx,t[1],t[2]+dx,t[3]))
    assert len(cards)==5,(i,len(cards),cards)
    cards=sorted(cards,key=lambda c:(round((c[0]+c[2])/2/450),c[1]))
    # lanes: x-cluster
    xs=sorted(cards,key=lambda c:(c[0]+c[2])/2)
    lane=[[],[],[]]
    cs=[(c[0]+c[2])/2 for c in xs]
    # split by largest gaps
    order=sorted(range(5),key=lambda k:cs[k]); 
    g=[(cs[order[k+1]]-cs[order[k]],k) for k in range(4)]; cut=sorted(k for _,k in sorted(g)[-2:])
    groups=[order[:cut[0]+1],order[cut[0]+1:cut[1]+1],order[cut[1]+1:]]
    slots={}
    for li,gr in enumerate(groups):
        cc=sorted([xs[k] for k in gr],key=lambda c:c[1])
        slots[(li,'top')]=cc[0]
        if len(cc)>1: slots[(li,'bot')]=cc[1]
    img=raw.convert('RGBA'); pad=5
    for (li,pos),c in slots.items():
        inp,out=lanes[li]; pr=inp if pos=='top' else out
        x0,y0,x1,y1=c[0]-pad,c[1]-pad,c[2]+pad,c[3]+pad
        b=board(x1-x0,y1-y0,pr[0],pr[1])
        with_shadow(img,b,x0,y0)
    img.convert('RGB').resize((1672,941),Image.LANCZOS).save(f'{OUT}/{q}.webp','WEBP',quality=90)
    # answers
    for L in 'ABC':
        W,H=860,516; b=board(W,H,*opts[L])
        cv=Image.new('RGBA',(1024,1024),(242,242,242,255))
        with_shadow(cv,b,(1024-W)//2,(1024-H)//2-10,blur=14,off=(4,14),alpha=120)
        cv.convert('RGB').save(f'{OUT}/{q}-{L.lower()}.webp','WEBP',quality=92)
    print(i,q,'ok',d['Correct'],opts)
if __name__=='__main__':
    for i in sys.argv[1:]: build(i)
