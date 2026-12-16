import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g6/ana')
from items import *
import numpy as np
OUT='/home/user/kun-learner-profile/output/grade 6/ANA/'
bg=Image.open('/home/user/kun-learner-profile/work/raw/g6ana_f39.png').convert('RGB').resize((1672,941),Image.LANCZOS)
orig=bg.copy()
S=3
FR=(52,48,92); FRH=(88,82,136); CREAM=(243,226,200)
PW,PH=290,252
CX=[682,985]; TOP=194; BOT=536
def panel(bg,cx,y0,dashed=False):
    w,h=PW,PH; fw=16
    pad=30; W=(w+2*pad)*S; H=(h+2*pad)*S
    def rr(box,r,fill,im):
        ImageDraw.Draw(im).rounded_rectangle([b*S for b in box],r*S,fill=fill)
    # shadow under frame
    sh=Image.new('L',(W,H),0); rr((pad+2,pad+6,pad+w+2,pad+h+6),34,150,sh)
    sh=sh.filter(ImageFilter.GaussianBlur(9*S)).resize((w+2*pad,h+2*pad),Image.LANCZOS)
    x0=int(cx-w/2-pad); yy=int(y0-pad)
    bg.paste((20,15,40),(x0,yy),sh.point(lambda v:int(v*0.55)))
    L=Image.new('RGBA',(W,H),(0,0,0,0))
    rr((pad,pad,pad+w,pad+h),34,FR+(255,),L)
    # bevel highlight on top-left
    hl=Image.new('RGBA',(W,H),(0,0,0,0)); rr((pad,pad,pad+w,pad+h),34,FRH+(255,),hl)
    m=Image.new('L',(W,H),0); rr((pad+3,pad+4,pad+w,pad+h),34,255,m)
    # keep highlight only on rim
    L.alpha_composite(Image.composite(hl,Image.new('RGBA',(W,H),(0,0,0,0)),Image.eval(m,lambda v:255-v)))
    ib=(pad+fw,pad+fw,pad+w-fw,pad+h-fw)
    cm=Image.new('L',(W,H),0); rr(ib,20,255,cm)
    cream=Image.new('RGBA',(W,H),CREAM+(255,))
    # inner shadow: darkness from edges
    inv=Image.eval(cm,lambda v:255-v).filter(ImageFilter.GaussianBlur(10*S))
    # offset shadow downward-right slightly
    inv=inv.transform(inv.size,Image.AFFINE,(1,0,-3*S,0,1,-5*S))
    sh2=np.asarray(inv).astype(float)/255
    arr=np.asarray(cream).astype(float)
    arr[...,:3]=arr[...,:3]*(1-0.30*sh2[...,None])+np.array((120,95,95))*0.30*sh2[...,None]
    cream=Image.fromarray(arr.astype('uint8'),'RGBA')
    L.paste(cream,(0,0),cm)
    if dashed:
        d=ImageDraw.Draw(L); inset=18
        bx=[(pad+fw+inset)*S,(pad+fw+inset)*S,(pad+w-fw-inset)*S,(pad+h-fw-inset)*S]
        # dashed rounded rect: draw full outline on mask then cut dashes
        ol=Image.new('L',(W,H),0); ImageDraw.Draw(ol).rounded_rectangle(bx,22*S,outline=255,width=5*S)
        dm=Image.new('L',(W,H),0); dd=ImageDraw.Draw(dm)
        cxs,cys=W/2,H/2; per=0
        # dash pattern by angle-free approach: stripe along perimeter using path parameter
        x0b,y0b,x1b,y1b=bx; r=22*S
        pts=[]
        import math
        def seg(a,b,n): return [(a[0]+(b[0]-a[0])*t/n,a[1]+(b[1]-a[1])*t/n) for t in range(n)]
        pts=[]
        n=60
        def arc(cx_,cy_,a0):
            return [(cx_+r*math.cos(math.radians(a0+90*t/n)),cy_+r*math.sin(math.radians(a0+90*t/n))) for t in range(n)]
        pts+=seg((x0b+r,y0b),(x1b-r,y0b),200)+arc(x1b-r,y0b+r,-90)+seg((x1b,y0b+r),(x1b,y1b-r),200)+arc(x1b-r,y1b-r,0)
        pts+=seg((x1b-r,y1b),(x0b+r,y1b),200)+arc(x0b+r,y1b-r,90)+seg((x0b,y1b-r),(x0b,y0b+r),200)+arc(x0b+r,y0b+r,180)
        # cumulative length
        acc=0;prev=pts[0]; dash=16*S; gap=11*S
        for p in pts[1:]+[pts[0]]:
            acc+=math.hypot(p[0]-prev[0],p[1]-prev[1])
            if (acc%(dash+gap))<dash: dd.ellipse([p[0]-2.6*S,p[1]-2.6*S,p[0]+2.6*S,p[1]+2.6*S],fill=255)
            prev=p
        L.paste(Image.new('RGBA',(W,H),(255,255,255,255)),(0,0),dm)
    L=L.resize((w+2*pad,h+2*pad),Image.LANCZOS)
    bg.paste(L,(x0,yy),L)
for i,(cx,y0) in enumerate([(CX[0],TOP),(CX[1],TOP),(CX[0],BOT),(CX[1],BOT)]):
    panel(bg,cx,y0,dashed=(i==3))
# restore start arrow (yellow core only, feathered)
o=np.asarray(orig).astype(int)
core=((o[...,0]>200)&(o[...,1]>130)&(o[...,2]<120)).astype('uint8')*255
core[:,:600]=0; core[:,770:]=0; core[196:]=0
mk=Image.fromarray(core).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1.5))
bg.paste(orig,(0,0),mk)
def rowsG2(n,rows,kind):
    per=n//rows; items=[]
    s_,sp=(60,63) if kind=='st' else (66,72)
    for r in range(rows):
        for j in range(per):
            ic=f_star(N_(160),50) if kind=='st' else f_disc(N_(160),50,'#2F6FD6')
            items.append((ic,(j-(per-1)/2)*sp,(r-(rows-1)/2)*sp,s_))
    return grp(items)
def cen(g,cx,cy): place(bg,g,cx,cy,1.0,blur=None,op=0.28,shift=(3,5))
cen(rowsG2(3,1,'ci'),CX[0],TOP+PH/2); cen(rowsG2(4,1,'st'),CX[1],TOP+PH/2); cen(rowsG2(6,2,'ci'),CX[0],BOT+PH/2)
print(rowsG2(4,1,'st')['w'])
bg.convert('RGB').save(OUT+'q39.webp','WEBP',quality=90)
bg.save('/tmp/claude-0/s/365946204365/scratchpad/q39new.png')
