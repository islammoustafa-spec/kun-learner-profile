import sys;sys.path.insert(0,'work/g11/add')
from props import *
import numpy as np
PR=Image.open('work/raw/g11add_props_rm.png').convert('RGBA')
a=np.asarray(PR)[...,3]>40
cols=np.where(a.any(0))[0]
# split at the biggest horizontal gap
gaps=np.diff(cols);gi=int(np.argmax(gaps));sx=(cols[gi]+cols[gi+1])//2
def _crop(im):
    b=im.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox();return im.crop(b)
WIN=_crop(PR.crop((0,0,sx,PR.height)));TANK=_crop(PR.crop((sx,0,PR.width,PR.height)))
def place(o,cx,base,w):
    o=o.resize((w,int(o.height*w/o.width)),Image.LANCZOS);y=base-o.height
    contact_shadow(im,cx,base-6,int(w*0.9),34);im.alpha_composite(o,(int(cx-w/2),y))

M={'008':'g9add/001','009':'g9add/002'}
def zoomed(k,z,cxfrac):
    im=load('work/raw/%s.png'%M[k]);sb=screen_bbox(im)
    # device centre = screen centre; 008/009 devices centred
    dcx=(sb[0]+sb[2])/2; cw=W/z; ch=H/z
    x0=dcx-cw*cxfrac; x0=min(max(0,x0),W-cw)
    y0=min(H-ch,max(0,(H-ch)*0.55))
    return im.crop((int(x0),int(y0),int(x0+cw),int(y0+ch))).resize((W,H),Image.LANCZOS)
def arrow_left(im,x0,x1,cy,w):
    # mirrored right arrow: draw on temp then flip region
    t=Image.new('RGBA',(W,H),(0,0,0,0));arrow_right(t,W-x1,W-x0,cy,w=w)
    im.alpha_composite(t.transpose(Image.FLIP_LEFT_RIGHT))
def row(im,sb,cw,ch,gaps):
    x0,y0,x1,y1=sb;sw=x1-x0;sh=y1-y0
    vg=int(gaps[2])
    totw=3*cw+gaps[0]+gaps[1]+32;xs=x0+(sw-totw)/2
    toth=2*ch+vg+30;ty=y0+(sh-toth)/2+50
    c1=(int(xs),ty);c2=(int(xs+cw+gaps[0]+16),ty);c3=(int(xs+2*cw+gaps[0]+gaps[1]+32),ty)
    B=lambda c:(int(c[0]),int(c[1]),int(c[0])+cw,int(c[1])+ch)
    top=[B(c1),B(c2),B(c3)]
    bot=[(c3[0],ty+ch+vg),(c2[0],ty+ch+vg)]
    for b in top: card(im,b)
    card(im,B(bot[0]))
    card(im,B(bot[1]),dashed=True)
    cy=int(ty+ch/2);aw=int(ch*0.2)
    arrow_right(im,top[0][2]+8,top[1][0]-8,cy,w=aw)
    arrow_right(im,top[1][2]+8,top[2][0]-8,cy,w=aw)
    arrow_down(im,top[2][0]+cw//2,top[2][3]+6,top[2][3]+vg-6,w=int(ch*0.22))
    cy2=int(ty+ch+vg+ch/2)
    b4=B(bot[0]);b5=B(bot[1])
    arrow_left(im,b5[2]+8,b4[0]-8,cy2,aw)
    start_arrow(im,(top[0][0]+top[0][2])//2,top[0][1]-6)
k=sys.argv[1]
z=1.12 if k=='008' else 1.0
fr=0.40 if k=='008' else 0.36
im=zoomed(k,z,fr);sb=screen_bbox(im);print(sb,im.size)
cw=int(sys.argv[2]) if len(sys.argv)>2 else 150
ch=int(sys.argv[3]) if len(sys.argv)>3 else 135
row(im,sb,cw,ch,[75,125,66])
if k=='008': place(WIN,int(sb[2]+(W-sb[2])*0.5+10),850,380)
else: place(TANK,1462,885,390)
save(im,'work/g11/add/t%s.webp'%k);save(im,'output/grade 11/ADD/q%d.webp'%(100+int(k)))
