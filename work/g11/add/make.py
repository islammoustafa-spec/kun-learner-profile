import sys;sys.path.insert(0,'work/g11/add')
from draw import *
M={'001':'g9add/005','002':'g9add/006','003':'g9add/007','004':'g9add/008','005':'g10add/003','006':'g10add/004','007':'g10add/005','008':'g9add/001','009':'g9add/002','APP1':'g9add/003','WE':'g9add/WE'}
def row(im,sb,grow,start=True):
    x0,y0,x1,y1=sb;sw=x1-x0
    n=5;fr=(0.45,0.7,1.0,1.4) if grow else (0.5,)*4
    cw=int((sw*0.94-64)/(n+sum(fr)));ch=min(int(cw*1.45),int((y1-y0)*0.75));aw=[int(cw*f) for f in fr]
    tot=n*cw+sum(aw)+64;xs=x0+(sw-tot)/2;cy=(y0+y1)//2+(24 if start else 0)
    x=xs;bx=[]
    for i in range(n):
        b=(int(x),cy-ch//2,int(x)+cw,cy+ch//2);bx.append(b);x+=cw;card(im,b,dashed=(i==n-1))
        if i<n-1: arrow_right(im,int(x)+8,int(x)+8+aw[i],cy,w=int(ch*0.2));x+=aw[i]+16
    if start:start_arrow(im,(bx[0][0]+bx[0][2])//2,bx[0][1]-8)
k=sys.argv[1]
im=load('work/raw/%s.png'%M[k]);sb=screen_bbox(im);print(k,sb)
if k in('008','009'): row(im,sb,k=='008')
elif k=='WE':
    out=lanes(im,sb,3,last_dashed=False,start=True);tb,bb=out[2]
    box=(tb[0]-26,tb[1]-22,bb[2]+26,bb[3]+22)
    g=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(g).rounded_rectangle(box,radius=34,outline=GOLD+(255,),width=11)
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)));im.alpha_composite(g)
else: lanes(im,sb,3,True,True)
save(im,'output/grade 11/WE/G11-ADD-WE.webp' if k=='WE' else 'output/grade 11/ADD/q%d.webp'%({'APP1':110}.get(k) or 100+int(k)))
