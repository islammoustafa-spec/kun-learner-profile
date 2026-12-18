import sys;sys.path.insert(0,'work/g10/add')
from draw import *
def grow_row(im,sb,start=True,fill_last=False):
    x0,y0,x1,y1=sb;sw=x1-x0
    n=5;fr=(0.35,0.6,0.85,1.1);cw=int(sw*0.88/(n+sum(fr)+64/ (sw*0.88/ (n+sum(fr)) if False else 1)*0));
    cw=int((sw*0.9-64)/(n+sum(fr)));ch=int(cw*1.3)
    arrw=[int(cw*f) for f in fr]
    tot=n*cw+sum(arrw)+64
    xs=x0+(sw-tot)/2;cy=(y0+y1)//2+(24 if start else 0)
    boxes=[];x=xs
    for i in range(n):
        b=(int(x),cy-ch//2,int(x)+cw,cy+ch//2);boxes.append(b);x+=cw
        card(im,b,dashed=(i==n-1 and not fill_last))
        if i<n-1:
            arrow_right(im,int(x)+8,int(x)+8+arrw[i],cy,w=int(ch*0.2));x+=arrw[i]+16
    if start:start_arrow(im,(boxes[0][0]+boxes[0][2])//2,boxes[0][1]-8)
    return boxes
def plain_row(im,sb,start=True,fill_last=False):
    x0,y0,x1,y1=sb;sw=x1-x0
    n=5;cw=int((sw*0.9-64)/(n+4*0.7));ch=int(cw*1.3);aw=int(cw*0.7)
    tot=n*cw+4*(aw+16);xs=x0+(sw-tot)/2;cy=(y0+y1)//2+(24 if start else 0)
    boxes=[];x=xs
    for i in range(n):
        b=(int(x),cy-ch//2,int(x)+cw,cy+ch//2);boxes.append(b);x+=cw
        card(im,b,dashed=(i==n-1 and not fill_last))
        if i<n-1: arrow_right(im,int(x)+8,int(x)+8+aw,cy,w=int(ch*0.2));x+=aw+16
    if start:start_arrow(im,(boxes[0][0]+boxes[0][2])//2,boxes[0][1]-8)
    return boxes
k=sys.argv[1]
im=load('work/raw/g10add/%s.png'%k)
sb=screen_bbox(im);print(k,sb)
if k=='008': grow_row(im,sb)
elif k=='009': plain_row(im,sb)
elif k=='WE':
    out=lanes(im,sb,3,last_dashed=False,start=True)
    tb,bb=out[2]
    box=(tb[0]-26,tb[1]-22,bb[2]+26,bb[3]+22)
    g=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(g)
    d.rounded_rectangle(box,radius=34,outline=GOLD+(255,),width=11)
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)));im.alpha_composite(g)
else: lanes(im,sb,3,True,True)
if k=='WE': save(im,'output/grade 10/WE/G10-ADD-WE.webp')
else: save(im,'output/grade 10/ADD/q%d.webp'%({'APP1':110}.get(k) or 100+int(k)))
