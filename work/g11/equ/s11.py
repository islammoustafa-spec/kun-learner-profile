import sys,json,random; sys.path.insert(0,'/home/user/kun-learner-profile/work/g10/equ')
import s10
from s10 import *
OUT='/home/user/kun-learner-profile/output/grade 11/EQU/'
SP='/tmp/claude-0/s/365946204365/scratchpad/'
s10.CH.update(json.load(open('/home/user/kun-learner-profile/work/g11/equ/chains121.json')))
def sackic(): return sack
def log_icon(L,D,seed=1,tone=1.0):
    """side view of a lying log, end cap on the left; returns RGBA"""
    random.seed(seed); S=3; e=int(D*0.30)
    W=int((L+e)*S); H=int(D*S)
    body=Image.new('RGBA',(W,H),(0,0,0,0)); a=np.zeros((H,W),np.float32)
    yy,xx=np.mgrid[0:H,0:W]
    # silhouette: rectangle from x=e*S/2 .. W-e*S/2 plus ellipse caps at both ends
    ex=e*S/2
    m=((xx>=ex)&(xx<=W-ex))|(((xx-ex)/ex)**2+((yy-H/2)/(H/2))**2<=1)|(((xx-(W-ex))/ex)**2+((yy-H/2)/(H/2))**2<=1)
    t=(yy/H)  # 0 top .. 1 bottom
    shade=0.22+1.05*np.sin(np.pi*np.clip(t*0.96+0.02,0,1))**1.3
    shade=shade*(1.0+0.25*np.exp(-((t-0.25)/0.09)**2))
    r=np.array([118,74,42],np.float32)*tone
    img=np.zeros((H,W,4),np.float32)
    for c in range(3): img[:,:,c]=r[c]*shade
    # bark streaks along the log
    for _ in range(int(L/6)):
        y=random.randint(0,H-1); x0=random.randint(0,W); ln=random.randint(int(40*S),int(200*S)); th=random.randint(2,5)
        v=random.choice([0.7,0.8,1.15,1.25])
        img[y:y+th,x0:x0+ln,:3]*=v
    img[:,:,:3]=ndi.gaussian_filter(img[:,:,:3],(0.8,2.5,0))
    # knots
    for _ in range(max(1,int(L/220))):
        kx=random.randint(int(ex*2),int(W-ex*2)); ky=random.randint(int(H*0.3),int(H*0.75)); kr=int(D*S*0.06)
        d=((xx-kx)/(kr*1.4))**2+((yy-ky)/kr)**2
        img[:,:,:3]*=np.where(d<1,0.55+0.4*d,1)[:,:,None]
    img[:,:,3]=m*255
    im=Image.fromarray(np.clip(img,0,255).astype('uint8'),'RGBA')
    # end cap (left) : tan ellipse with rings
    cap=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(cap)
    d.ellipse((0,0,2*ex,H-1),fill=(116,74,40,255))
    for i,(f,col) in enumerate([(0.92,(222,180,118)),(0.72,(206,160,98)),(0.52,(222,180,118)),(0.34,(200,150,90)),(0.18,(214,168,108))]):
        d.ellipse((ex*(1-f),H/2*(1-f),ex*(1+f),H/2*(1+f)),fill=col+(255,))
    d.ellipse((ex*0.93,H/2-D*S*0.03,ex*1.07,H/2+D*S*0.03),fill=(150,100,55,255))
    im.alpha_composite(cap)
    im=im.resize((W//S,H//S),Image.LANCZOS)
    return im
def put_group(im,g,items,gap=14):
    pass
def scene001():
    bg='g9equ_bal006'; gl,gr=GEO[bg]
    im=Image.open(R+bg+'.png').convert('RGB'); base=im.copy()
    fl=2*halfchord(gl,gl[1]+s3.F*gl[3]); fr=2*halfchord(gr,gr[1]+s3.F*gr[3])
    by=[gl[1]+s3.F*gl[3],gr[1]+s3.F*gr[3]]
    # sizes by mass: lengths/diameters
    scale=1.5
    def mk(L,D,seed): return log_icon(L*scale,D*scale,seed)
    for it in range(30):
        l1=mk(520,175,1); l2=mk(400,145,2); l3=mk(500,190,3)
        cw=l3.height*1.75
        if l1.width<=fl*0.95 and l3.width+cw*1.08<=fr*0.97 and l1.width<=fl*0.92: break
        scale*=0.97
    cr_w=l3.height*1.75
    placed_l=[(l1,l1.width,gl[0],by[0],0),(l2,l2.width,gl[0]+8,by[0]-l1.height*0.80,1)]
    xr=gr[0]-(l3.width+cr_w*1.05)/2
    placed_r=[(l3,l3.width,xr+l3.width/2,by[1],0),(chest,cr_w,xr+l3.width+cr_w*0.05+cr_w/2,by[1],0)]
    draw2(im,placed_l); draw2(im,placed_r)
    finish(im,base,bg,(gl,gr),by)
    return im,dict(scale=scale)
# q: (bg,nl,nr,kind,wl,wr,only_w_right)   kind: 'tank' or 'sack'
SC={122:('g9equ_bal007',13,0,'tank',0.9,2.0,True),
    123:('g9equ_bal008',18,0,'tank',0.9,2.0,True),
    124:('g9equ_bal009',11,5,'sack',0.85,1.4,False),
    125:('g9equ_bal130',15,7,'sack',0.85,1.4,False),
    126:('g10equ_bal130',18,9,'sack',0.85,1.4,False),
    127:('g9equ_bal121',17,10,'sack',0.85,1.4,False),
    128:('g9equ_bal122',24,12,'sack',0.85,1.4,False),
    129:('g9equ_bal123',23,15,'sack',0.85,1.4,False),
    130:('g9equ_bal004b',5,3,'sack',0.85,1.4,False)}
COLS={122:5,123:6,124:4,125:5,126:5,127:5,128:6,129:6,130:3}
def scene(q,step,cap=260):
    bg,nl,nr,kind,wl,wr,ow=SC[q]; gl,gr=GEO[bg]; main=cyl if kind=='tank' else sack
    cols=COLS[q]
    im=Image.open(R+bg+'.png').convert('RGB'); base=im.copy()
    cr=lambda n:min(cols,n)
    units=max(cr(nl)+wl+0.08,(cr(nr)+wr+0.08) if not ow else wr)
    dw=fit_dw((gl,gr),units,cap=cap)
    pl,l0,l1=stack(im,gl,main,nl,dw,[(weight,dw*wl)],cols=cols,step=step)
    pr,r0,r1=stack(im,gr,main,0 if ow else nr,dw,[(weight,dw*wr)],cols=cols,step=step)
    draw2(im,pl); draw2(im,pr)
    finish(im,base,bg,(gl,gr),(gl[1]+s3.F*gl[3],gr[1]+s3.F*gr[3]))
    return im,dict(dw=round(dw),cols=cols)
def build(qs,step=None):
    for q in qs:
        if q==121: im,info=scene001()
        else:
            im,info=scene(q,step or (0.84 if SC[q][3]=='tank' else 0.80))
        print(q,info)
        save(im,OUT+'q%d.webp'%q)
        im.resize((1672,941),Image.LANCZOS).save(SP+'g11_%d.png'%q)
if __name__=='__main__':
    build([int(a) for a in sys.argv[1:]] or [121]+list(SC))
