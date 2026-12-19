import sys, json
sys.path.insert(0,'/home/user/kun-learner-profile/work/g11/cnd')
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
import lib
from cards import AP
I=lib.load()
# thermostat for WE
t=lib.comps(lib.cell('g9cnd_g91rm.png',0,1,2),1500); I['thermo']=max(t,key=lambda o:o.height)
OUT='/home/user/kun-learner-profile/output/grade 11/CND/'
def dashed_box(w,h,r=None,sw=7):
    S=3; W,H=w*S,h*S; im=Image.new('L',(W,H),0); d=ImageDraw.Draw(im)
    r=(r or int(min(w,h)*0.2))*S; sw*=S
    # path along rounded rect: build points
    pts=[]
    def arc(cx,cy,a0):
        for k in range(0,91,6):
            a=np.radians(a0+k); pts.append((cx+(r-sw/2)*np.cos(a),cy+(r-sw/2)*np.sin(a)))
    o=sw/2
    arc(W-o-(r-sw/2)- (0),H-o-(r-sw/2),0) if False else None
    cx0,cy0=o+(r-sw/2),o+(r-sw/2); cx1,cy1=W-o-(r-sw/2),H-o-(r-sw/2)
    arc(cx1,cy0,-90); arc(cx1,cy1,0); arc(cx0,cy1,90); arc(cx0,cy0,180)
    pts.append(pts[0])
    P=np.array(pts); seg=np.hypot(*np.diff(P,axis=0).T); cum=np.concatenate([[0],np.cumsum(seg)])
    dash,gap=22*S,15*S; pos=0; total=cum[-1]
    while pos<total:
        e=min(pos+dash,total); idx=[i for i in range(len(P)) if pos<=cum[i]<=e]
        i0=np.searchsorted(cum,pos); 
        sub=[tuple(np.interp(pos,cum,P[:,k]) for k in (0,1))]+[tuple(P[i]) for i in idx]+[tuple(np.interp(e,cum,P[:,k]) for k in (0,1))]
        d.line(sub,fill=255,width=sw,joint='curve')
        for p in (sub[0],sub[-1]): d.ellipse((p[0]-sw/2,p[1]-sw/2,p[0]+sw/2,p[1]+sw/2),fill=255)
        pos+=dash+gap
    im=im.resize((w,h),Image.LANCZOS)
    out=Image.new('RGBA',(w,h),(60,50,106,0)); out.putalpha(im); return out
def repaint(bg,rc,keep_arrow_card=None):
    a=np.asarray(bg.convert('RGB')).astype(float)
    x0,y0,x1,y1=rc
    x0-=5;y0-=5;x1+=5;y1+=5
    # sample navy colour at card side margin
    col=np.median(a[y0+250:y1-150,x0+12:x0+26].reshape(-1,3),axis=0)
    colt=np.median(a[y0+25:y0+40,x0+60:x1-60].reshape(-1,3),axis=0) if False else col
    v=np.linspace(0,1,y1-y0)[:,None,None]
    top=np.array([252,246,230.]); bot=np.array([241,230,206.])
    fill=(top*(1-v)+bot*v)*np.ones((1,x1-x0,1))
    m=Image.new('L',(x1-x0,y1-y0),0); r=int((x1-x0)*0.11); ImageDraw.Draw(m).rounded_rectangle((3,3,x1-x0-4,y1-y0-4),radius=r,fill=255)
    m=m.filter(ImageFilter.GaussianBlur(1))
    tile=Image.fromarray(fill.astype('uint8'),'RGB')
    bg.paste(tile,(x0,y0),m)
    # remove navy remnants around the card edge
    P=16; ax0,ay0,ax1,ay1=max(0,x0-P),max(0,y0-P),min(a.shape[1],x1+P),min(a.shape[0],y1+P)
    sub=a[ay0:ay1,ax0:ax1]; nv=(sub.max(2)<85)&(sub[...,2]>=sub[...,0]+12)
    nv=ndi.binary_dilation(nv,iterations=2)
    ys,xs=np.mgrid[ay0:ay1,ax0:ax1]; vv=np.clip((ys-y0)/max(1,(y1-y0)),0,1)[...,None]
    cream=np.array([252,246,230.])*(1-vv)+np.array([241,230,206.])*vv
    alpha=Image.fromarray((nv*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))
    bg.paste(Image.fromarray(cream.astype('uint8'),'RGB'),(ax0,ay0),alpha)
def content_card(bg,rc,top,arrow_dir,bottom,first=False):
    x0,y0,x1,y1=rc; W=x1-x0; H=y1-y0; cx=(x0+x1)//2
    cv=bg  # RGBA
    def place(o,cyfrac,maxw,maxh):
        o=lib.fit(o,int(maxw),int(maxh)); lib.shadow_paste(cv,o,cx,y0+H*cyfrac,blur=9,op=110,dy=8)
    mw=W*0.86; mh=H*0.30
    if top is not None: place(top,0.255,mw,mh)
    ah=int(H*0.125); ar=lib.arrow(ah,arrow_dir,col=(60,50,106)); lib.shadow_paste(cv,ar,cx,y0+H*0.52,blur=4,op=60,dy=3)
    if bottom=='box':
        bw=int(min(W*0.64,H*0.27)); bh=int(bw*1.0)
        b=dashed_box(bw,bh); cv.alpha_composite(b,(cx-bw//2,int(y0+H*0.765-bh/2)))
    elif bottom is not None: place(bottom,0.775,mw,mh)
def keep_arrow(orig,new,rc):
    a=np.asarray(orig.convert('RGB')).astype(int)
    x0,y0,x1,y1=rc
    sub=a[y0-90:y0+230,x0-30:x0+(x1-x0)//2+80] if False else a[max(0,y0-90):y0+230,max(0,x0-60):x1+60]
    yel=(sub[...,0]>215)&(sub[...,1]>170)&(sub[...,2]<130)
    yel=ndi.binary_opening(yel,iterations=2)
    l,n=ndi.label(yel)
    if n==0: return
    sizes=ndi.sum(yel,l,range(1,n+1)); k=np.argmax(sizes)+1; m=ndi.binary_dilation(l==k,iterations=7)
    al=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(4))
    patch=orig.convert('RGBA').crop((max(0,x0-60),max(0,y0-90),max(0,x0-60)+sub.shape[1],max(0,y0-90)+sub.shape[0]))
    pa=np.asarray(patch).copy(); nvp=(pa[...,:3].max(2)<95)&(pa[...,2]>=pa[...,0]+8)
    nvp=ndi.binary_dilation(nvp,iterations=2); pa[nvp,:3]=(250,243,225); patch=Image.fromarray(pa,'RGBA')
    new.paste(patch,(max(0,x0-60),max(0,y0-90)),al)
def scene(q,spec,src=None,rcs=None,gold=None):
    orig=Image.open(f'/home/user/kun-learner-profile/output/grade 9/CND/q{src or q}.webp').convert('RGBA')
    bg=orig.copy(); rects=rcs or AP[q]
    for rc in rects: repaint(bg,rc)
    for rc,(t,d,b) in zip(rects,spec): content_card(bg,rc,t,d,b)
    return bg,orig,rects
def goldframe(bg,rc):
    x0,y0,x1,y1=rc; g=Image.new('RGBA',bg.size,(0,0,0,0)); d=ImageDraw.Draw(g)
    r=int((x1-x0)*0.11)
    d.rounded_rectangle((x0+10,y0+10,x1-10,y1-10),radius=r,outline=(255,190,30,255),width=10)
    glow=g.filter(ImageFilter.GaussianBlur(14)); bg.alpha_composite(glow); bg.alpha_composite(glow); bg.alpha_composite(g)
X=lambda k:lib.cross(I[k])
SC={
91:[(I['hygro'],'down',I['dehum']),(I['hygro'],'down','box')],
92:[(I['cupflame'],'down',I['ice']),(I['cupflame'],'down','box')],
93:[(I['scaleH'],'down',I['truck']),(I['scaleL'],'down','box')],
94:[(I['srvbad'],'down',I['snail']),(I['snail'],'up','box')],
95:[(I['salt'],'down',I['bulb']),(None,'up','box')],
96:[(I['unlock'],'down',I['bulb']),(I['bulb'],'down',I['camera']),(I['camera'],'down',I['docok']),(I['unlock'],'down','box')],
97:[(I['receipt'],'down',I['box']),(I['box'],'down',I['labelbox']),(I['labelbox'],'down',I['truck']),(None,'up','box')],
98:[(I['melt'],'down',I['rise']),(I['rise'],'down',I['dam']),(I['dam'],'up','box')],
99:[(I['cold'],'down',I['heater']),(I['heater'],'down',I['fan']),(None,'up','box')],
100:[(I['smoke'],'down',I['fan']),(None,'up','box')],
}
if __name__=='__main__':
    SC[95][1]=(X('bulb'),'up','box'); SC[97][3]=(X('truck'),'up','box'); SC[99][2]=(X('fan'),'up','box'); SC[100][1]=(X('fan'),'up','box')
    import os
    for q,spec in SC.items():
        bg,orig,rects=scene(q,spec)
        keep_arrow(orig,bg,rects[0])
        bg.convert('RGB').save(OUT+f'q{q}.webp','WEBP',quality=92); print(q)
