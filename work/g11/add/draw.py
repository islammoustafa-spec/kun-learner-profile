import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
W,H=1672,941
INDIGO=(60,50,106); YEL=(254,213,97); GOLD=(255,190,30)

def load(raw):
    return Image.open(raw).convert('RGBA').resize((W,H),Image.LANCZOS)

def screen_bbox(im):
    a=np.array(im.convert('RGB')).astype(int)
    r,g,b=a[...,0],a[...,1],a[...,2]
    m=(g>200)&(g>r+10)&(g>b+5)&(r>150)&(b>150)
    from scipy import ndimage as ndi
    m=ndi.binary_opening(m,iterations=3)
    lab,n=ndi.label(m)
    sizes=ndi.sum(m,lab,range(1,n+1));m=lab==(1+int(np.argmax(sizes)))
    ys,xs=np.where(m)
    # robust: use percentiles
    x0,x1=np.percentile(xs,[0.5,99.5]);y0,y1=np.percentile(ys,[0.5,99.5])
    return int(x0),int(y0),int(x1),int(y1)

def shadow_layer(draw_fn,blur=8,off=(0,7),alpha=90):
    s=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(s);draw_fn(d,(0,0,0,alpha))
    s=s.filter(ImageFilter.GaussianBlur(blur))
    o=Image.new('RGBA',(W,H),(0,0,0,0));o.alpha_composite(s,off);return o

def card(im,box,dashed=False,gold=False):
    x0,y0,x1,y1=box
    if dashed:
        d=ImageDraw.Draw(im);r=22
        # bold dashed outline
        import math
        def dash_rect(col,wd):
            seg=26;gap=16
            pts=[(x0,y0,x1,y0),(x1,y0,x1,y1),(x1,y1,x0,y1),(x0,y1,x0,y0)]
            for ax,ay,bx,by in pts:
                L=math.hypot(bx-ax,by-ay);ux,uy=(bx-ax)/L,(by-ay)/L;t=0
                while t<L:
                    e=min(t+seg,L);d.line([(ax+ux*t,ay+uy*t),(ax+ux*e,ay+uy*e)],fill=col,width=wd);t=e+gap
        fill=Image.new('RGBA',(W,H),(0,0,0,0));ImageDraw.Draw(fill).rounded_rectangle(box,radius=r,fill=(255,255,255,70))
        im.alpha_composite(fill)
        dash_rect((255,255,255,255),9)
        return
    sh=shadow_layer(lambda d,c:d.rounded_rectangle(box,radius=22,fill=c))
    im.alpha_composite(sh)
    l=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(l)
    d.rounded_rectangle(box,radius=22,fill=(214,218,230,255))            # bevel base
    d.rounded_rectangle((x0+3,y0+3,x1-3,y1-8),radius=20,fill=(255,255,255,255))
    d.rounded_rectangle((x0+10,y0+10,x1-10,y0+(y1-y0)//2),radius=14,fill=(255,255,255,255))
    d.rounded_rectangle((x0+3,y0+3,x1-3,y1-8),radius=20,outline=(190,196,214,255),width=3)
    im.alpha_composite(l)

def arrow_down(im,cx,y0,y1,w=46,col=INDIGO):
    hw=w*1.15; hl=w*1.0
    def poly(d,c):
        d.polygon([(cx-w/2,y0),(cx+w/2,y0),(cx+w/2,y1-hl),(cx+hw,y1-hl),(cx,y1),(cx-hw,y1-hl),(cx-w/2,y1-hl)],fill=c)
    im.alpha_composite(shadow_layer(poly,6,(0,5),90))
    l=Image.new('RGBA',(W,H),(0,0,0,0));poly(ImageDraw.Draw(l),col+(255,));im.alpha_composite(l)
    # highlight
    l=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(l)
    d.rectangle((cx-w/2+6,y0+4,cx-w/2+14,y1-hl-4),fill=(255,255,255,70));im.alpha_composite(l)

def arrow_right(im,x0,x1,cy,w=40,col=INDIGO):
    hw=w*1.15;hl=w*1.0
    def poly(d,c):
        d.polygon([(x0,cy-w/2),(x1-hl,cy-w/2),(x1-hl,cy-hw),(x1,cy),(x1-hl,cy+hw),(x1-hl,cy+w/2),(x0,cy+w/2)],fill=c)
    im.alpha_composite(shadow_layer(poly,6,(0,5),90))
    l=Image.new('RGBA',(W,H),(0,0,0,0));poly(ImageDraw.Draw(l),col+(255,));im.alpha_composite(l)

def start_arrow(im,cx,ybottom):
    # glowing yellow 3D arrow pointing down, ends at ybottom
    w=34;hl=42;hw=44;y0=ybottom-110
    g=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(g)
    d.ellipse((cx-60,y0-10,cx+60,ybottom-14),fill=(255,230,120,150));g=g.filter(ImageFilter.GaussianBlur(24));im.alpha_composite(g)
    def poly(d,c,o=0):
        d.polygon([(cx-w/2,y0),(cx+w/2,y0),(cx+w/2,ybottom-hl),(cx+hw,ybottom-hl),(cx,ybottom),(cx-hw,ybottom-hl),(cx-w/2,ybottom-hl)],fill=c)
    im.alpha_composite(shadow_layer(poly,3,(6,0),70))
    l=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(l);poly(d,(255,200,30,255))
    d.polygon([(cx-w/2+5,y0+4),(cx-2,y0+4),(cx-2,ybottom-hl-2),(cx-hw+8,ybottom-hl-2),(cx-4,ybottom-14)],fill=(255,236,140,255))
    im.alpha_composite(l)

def lanes(im,sb,n=3,last_dashed=True,start=True,gold_last=False,cardw=None,cardh=None):
    x0,y0,x1,y1=sb;sw=x1-x0;sh=y1-y0
    lw=sw/n
    ch=cardh or min(int(sh*0.31),160); cw=cardw or min(int(lw*0.70),int(ch*1.55))
    gap=int((sh-2*ch)*0.5)  # arrow space
    top=y0+int((sh-2*ch-gap)/2)+(40 if start else 0)//2
    out=[]
    for i in range(n):
        cx=int(x0+lw*(i+.5))
        tb=(cx-cw//2,top,cx+cw//2,top+ch)
        bb=(cx-cw//2,top+ch+gap,cx+cw//2,top+2*ch+gap)
        card(im,tb)
        arrow_down(im,cx,top+ch+10,top+ch+gap-10,w=int(ch*0.3))
        card(im,bb,dashed=(last_dashed and i==n-1))
        out.append((tb,bb))
    if start:
        tb=out[0][0];start_arrow(im,(tb[0]+tb[2])//2,tb[1]-8)
    return out

def save(im,out):
    im.convert('RGB').save(out,'WEBP',quality=90)

def curved_back(im,xr,xl,ytop,ybot,w=30,col=YEL):
    import math
    r=60
    pts=[(xr,ytop)]
    pts+= [(xr,ybot-r)]
    for i in range(0,31):
        t=math.pi/2*i/30; pts.append((xr-r+r*math.cos(t),ybot-r+r*math.sin(t)))
    for i in range(0,31):
        t=math.pi/2+math.pi/2*i/30; pts.append((xl+r+r*math.cos(t),ybot-r+r*math.sin(t)))
    pts.append((xl,ytop+40))
    def f(d,c):
        for (x1,y1),(x2,y2) in zip(pts,pts[1:]):
            d.line([(x1,y1),(x2,y2)],fill=c,width=w)
        for x,y in pts: d.ellipse((x-w/2,y-w/2,x+w/2,y+w/2),fill=c)
        hl=50;hw=42
        d.polygon([(xl,ytop),(xl-hw,ytop+hl),(xl+hw,ytop+hl)],fill=c)
    im.alpha_composite(shadow_layer(f,5,(0,5),90))
    l=Image.new('RGBA',(W,H),(0,0,0,0));f(ImageDraw.Draw(l),(255,190,30,255));im.alpha_composite(l)

def loop(im,sb,start=True):
    x0,y0,x1,y1=sb;sw=x1-x0;sh=y1-y0
    ch=min(int(sh*0.36),165);cw=int(ch*1.5)
    cy=y0+int(sh*0.38)+(20 if start else 0)
    lx=int(x0+sw*0.2);rx=int(x1-sw*0.2)
    lb=(lx-cw//2,cy-ch//2,lx+cw//2,cy+ch//2);rb=(rx-cw//2,cy-ch//2,rx+cw//2,cy+ch//2)
    card(im,lb);card(im,rb)
    arrow_right(im,lb[2]+24,rb[0]-24,cy,w=int(ch*0.3))
    curved_back(im,rx,lx,cy+ch//2+8,y1-int(sh*0.08),w=int(ch*0.2))
    if start: start_arrow(im,lx,lb[1]-8)
    return lb,rb

def rowcards(im,sb,n=5,cw=118,ch=150,start=False,fill_all=False):
    x0,y0,x1,y1=sb;sw=x1-x0
    gap=(sw-n*cw)/(n-1+1.0)  # margins = half gap
    xs=[x0+gap/2+i*(cw+gap) for i in range(n)]
    cy=(y0+y1)//2+(20 if start else 0)
    boxes=[]
    for i,x in enumerate(xs):
        b=(int(x),cy-ch//2,int(x)+cw,cy+ch//2);boxes.append(b)
        card(im,b,dashed=(i==n-1 and not fill_all))
        if i<n-1:
            ax0=b[2]+8;ax1=xs[i+1]-8
            arrow_right(im,ax0,ax1,cy,w=int(ch*0.15))
    return boxes
