import sys
from PIL import Image, ImageDraw, ImageFilter
W,H=1672,941
def rr_shadow(base,box,r,off=(8,12),blur=14,alpha=110):
    sh=Image.new('RGBA',base.size,(0,0,0,0));d=ImageDraw.Draw(sh)
    x0,y0,x1,y1=box;d.rounded_rectangle((x0+off[0],y0+off[1],x1+off[0],y1+off[1]),r,fill=(40,30,20,alpha))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
def card(base,box,fill=(255,255,255),edge=(205,210,225),dashed=False):
    x0,y0,x1,y1=box;r=22
    if dashed:
        d=ImageDraw.Draw(base);d.rounded_rectangle(box,r,fill=(255,255,255,70))
        import math
        # dashed outline
        def seg(p,q):
            L=math.dist(p,q);n=int(L//26)
            for i in range(0,n,2):
                a=i/n;b=min((i+1)/n,1)
                d.line((p[0]+(q[0]-p[0])*a,p[1]+(q[1]-p[1])*a,p[0]+(q[0]-p[0])*b,p[1]+(q[1]-p[1])*b),fill=(90,70,40),width=7)
        seg((x0+r,y0),(x1-r,y0));seg((x0+r,y1),(x1-r,y1));seg((x0,y0+r),(x0,y1-r));seg((x1,y0+r),(x1,y1-r))
        for (cx,cy,a) in ((x0,y0,180),(x1-2*r,y0,270),(x0,y1-2*r,90),(x1-2*r,y1-2*r,0)):
            d.arc((cx,cy,cx+2*r,cy+2*r),a,a+90,fill=(90,70,40),width=7)
        return
    rr_shadow(base,box,r)
    d=ImageDraw.Draw(base)
    d.rounded_rectangle(box,r,fill=edge)
    d.rounded_rectangle((x0+5,y0+5,x1-5,y1-8),r-4,fill=fill)
    # gloss
    d.rounded_rectangle((x0+14,y0+12,x1-14,y0+(y1-y0)//3),r-8,fill=(255,255,255))
    d.rounded_rectangle((x0+5,y0+(y1-y0)//2,x1-5,y1-8),r-4,fill=(238,242,250))
    d.rounded_rectangle((x0+5,y0+5,x1-5,y1-8),r-4,outline=(255,255,255),width=2)
def arrow(base,cx,cy,w=110,h=58,col=(60,50,106)):
    rr_shadow(base,(cx-w//2,cy-h//4,cx+w//2,cy+h//4),10,(5,7),6,90)
    d=ImageDraw.Draw(base)
    d.rounded_rectangle((cx-w//2,cy-h//6,cx+w//2-26,cy+h//6),8,fill=col)
    d.polygon([(cx+w//2-40,cy-h//2),(cx+w//2,cy),(cx+w//2-40,cy+h//2)],fill=col)
    d.line((cx-w//2+8,cy-h//12,cx+w//2-40,cy-h//12),fill=(110,100,170),width=4)
def down_arrow(base,cx,top,h=105,w=70,col=(254,213,60)):
    g=Image.new('RGBA',base.size,(0,0,0,0));d=ImageDraw.Draw(g)
    pts=[(cx-w//5,top),(cx+w//5,top),(cx+w//5,top+h*0.5),(cx+w//2,top+h*0.5),(cx,top+h),(cx-w//2,top+h*0.5),(cx-w//5,top+h*0.5)]
    d.polygon(pts,fill=(255,235,120,230))
    base.alpha_composite(g.filter(ImageFilter.GaussianBlur(22)))
    rr_shadow(base,(cx-w//2,top,cx+w//2,top+h),10,(6,10),8,80)
    d=ImageDraw.Draw(base)
    d.polygon(pts,fill=(255,196,30),outline=(200,140,10))
    ins=[(cx-w//5+7,top+8),(cx+w//5-7,top+8),(cx+w//5-7,top+h*0.5+4),(cx+w//2-12,top+h*0.5+4),(cx,top+h-16),(cx-w//2+12,top+h*0.5+4),(cx-w//5+7,top+h*0.5+4)]
    d.polygon(ins,fill=col)
    d.polygon([(cx-w//5+10,top+10),(cx-2,top+10),(cx-2,top+h*0.45),(cx-w//5+10,top+h*0.45)],fill=(255,245,170))
def step_box(base,box,col=(255,150,60)):
    x0,y0,x1,y1=box;rr_shadow(base,box,18)
    d=ImageDraw.Draw(base)
    d.rounded_rectangle(box,18,fill=(60,50,106))
    d.rounded_rectangle((x0+6,y0+6,x1-6,y1-10),14,fill=col)
    d.rounded_rectangle((x0+16,y0+14,x1-16,y0+(y1-y0)//3),10,fill=(255,200,140))
    # two little dots-free: a lamp
    cx=(x0+x1)//2;cy=(y0+y1)//2+4
    d.ellipse((cx-16,cy-16,cx+16,cy+16),fill=(255,244,190),outline=(60,50,106),width=5)
def glow_frame(base,box,col=(255,190,30)):
    x0,y0,x1,y1=box;g=Image.new('RGBA',base.size,(0,0,0,0));d=ImageDraw.Draw(g)
    d.rounded_rectangle((x0-12,y0-12,x1+12,y1+12),30,outline=col+(255,),width=16)
    base.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)))
    d=ImageDraw.Draw(base);d.rounded_rectangle((x0-10,y0-10,x1+10,y1+10),30,outline=col,width=10)

def question(raw,out,bx):
    """bx=(x0,y0,x1,y1) of empty board area; 2x2 pairs"""
    im=Image.open(raw).convert('RGBA').resize((W,H),Image.LANCZOS)
    x0,y0,x1,y1=bx;import os;cw,ch,aw,sp=int(os.environ.get('CW',250)),int(os.environ.get('CH',130)),110,12
    pairw=cw*2+aw+2*sp
    sx=x0+(x1-x0-pairw)//2
    top=y0+80;pitch=(y1-top-ch)//3
    for k in range(4):
        py=top+k*pitch
        arrow(im,sx+cw+sp+aw//2,py+ch//2,aw,56)
        bxx=sx+cw+aw+2*sp
        card(im,(sx,py,sx+cw,py+ch))
        card(im,(bxx,py,bxx+cw,py+ch),dashed=(k==3))
        if k==0: down_arrow(im,sx+cw//2,py-85,h=85,w=60)
    im.convert('RGB').save(out,quality=90)
def we(raw,out,bx):
    im=Image.open(raw).convert('RGBA').resize((W,H),Image.LANCZOS)
    x0,y0,x1,y1=bx;cw,ch=180,150;sw=150;aw=76
    rowW=cw*2+sw*2+aw*3
    sx=x0+(x1-x0-rowW)//2
    gy=(y1-y0-3*ch)//4
    for r in range(3):
        y=y0+gy+r*(ch+gy);x=sx
        card(im,(x,y,x+cw,y+ch));x+=cw
        arrow(im,x+aw//2,y+ch//2,aw-10,40);x+=aw
        step_box(im,(x,y,x+sw,y+ch),(70,190,120));x+=sw
        arrow(im,x+aw//2,y+ch//2,aw-10,40);x+=aw
        step_box(im,(x,y,x+sw,y+ch),(255,200,60));x+=sw
        arrow(im,x+aw//2,y+ch//2,aw-10,40);x+=aw
        if r==2: glow_frame(im,(x,y,x+cw,y+ch))
        card(im,(x,y,x+cw,y+ch))
    im.convert('RGB').save(out,quality=90)
if __name__=="__main__":
    m,raw,out=sys.argv[1:4];bx=tuple(map(int,sys.argv[4:8]))
    (question if m=='q' else we)(raw,out,bx)
