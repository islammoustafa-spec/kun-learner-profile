# code-drawn car park zones (Grade 9 MAG)
from PIL import Image, ImageDraw, ImageFilter, ImageChops
import math
SS=3
COL={'circle':(232,84,70),'square':(46,128,214),'triangle':(254,209,97)}
G=7; M=12; HH=100
def dims(rows,cols,cw,ch,gx=7):
    w=cols*(cw+gx)+gx+2*M; h=HH+rows*(ch+G)+G+M
    return w,h
def vgrad(w,h,c1,c2):
    im=Image.new('RGB',(w,h)); d=ImageDraw.Draw(im)
    for y in range(h):
        t=y/max(1,h-1); d.line([(0,y),(w,y)],fill=tuple(int(c1[i]+(c2[i]-c1[i])*t) for i in range(3)))
    return im
def rr_mask(size,box,r):
    m=Image.new('L',size,0); ImageDraw.Draw(m).rounded_rectangle(box,r,fill=255); return m
def plaque(shape,sz):
    """glossy shape sized sz px (already supersampled) -> RGBA"""
    W=int(sz*1.3); im=Image.new('RGBA',(W,W),(0,0,0,0)); c=W/2
    base=COL[shape]; dark=tuple(int(v*0.62) for v in base); light=tuple(min(255,int(v*1.25+25)) for v in base)
    def shp(d,inset,fill):
        s=sz/2-inset
        if shape=='circle': d.ellipse([c-s,c-s,c+s,c+s],fill=fill)
        elif shape=='square': d.rounded_rectangle([c-s,c-s,c+s,c+s],int(s*.22),fill=fill)
        else:
            R=s*1.12; pts=[(c,c-R*0.95),(c+R*0.98,c+R*0.62),(c-R*0.98,c+R*0.62)]
            d.polygon(pts,fill=fill)
    # shadow
    sh=Image.new('L',(W,W),0); shp(ImageDraw.Draw(sh),0,150); sh=sh.filter(ImageFilter.GaussianBlur(sz*.05))
    im.paste((20,20,40,255),(int(sz*.03),int(sz*.06)),sh)
    d=ImageDraw.Draw(im); shp(d,0,dark+(255,))
    # body gradient
    body=Image.new('RGBA',(W,W),(0,0,0,0)); shp(ImageDraw.Draw(body),sz*.07,(255,255,255,255))
    g=vgrad(W,W,light,base).convert('RGBA'); g.putalpha(body.split()[3]); im.alpha_composite(g)
    # gloss
    gl=Image.new('L',(W,W),0); gd=ImageDraw.Draw(gl)
    gd.ellipse([c-sz*.32,c-sz*.40,c+sz*.1,c-sz*.12],fill=150)
    gl=ImageChops.multiply(gl,body.split()[3]).filter(ImageFilter.GaussianBlur(sz*.03))
    im.paste((255,255,255,255),(0,0),gl)
    return im
def zone(shape,rows,cols,cw=44,ch=56,scale=1.0,gx=7):
    """returns RGBA (with shadow margin handled by caller), pad only; size = dims*scale"""
    w,h=dims(rows,cols,cw,ch,gx); W,H=w*SS,h*SS
    pad=Image.new('RGBA',(W,H),(0,0,0,0))
    r=int(26*SS)
    # side thickness (3D)
    T=int(10*SS)
    full=Image.new('RGBA',(W,H+T),(0,0,0,0))
    base=rr_mask((W,H+T),(0,T,W,H+T-1),r); full.paste((38,42,58,255),(0,0),base)
    top=rr_mask((W,H+T),(0,0,W,H-1),r)
    g=vgrad(W,H+T,(86,94,116),(62,68,88)).convert('RGBA'); full.paste(g,(0,0),top)
    # inner bevel highlight
    hl=top.copy(); inner=rr_mask((W,H+T),(int(3*SS),int(3*SS),W-int(3*SS),H-int(3*SS)),r-int(3*SS))
    edge=ImageChops.subtract(hl,inner); full.paste((150,160,185,255),(0,0),ImageChops.multiply(edge,Image.new('L',(W,H+T),120)))
    d=ImageDraw.Draw(full)
    # header plaque
    pq=plaque(shape,int(HH*SS*0.82)); full.alpha_composite(pq,(int(W/2-pq.width/2),int((HH*SS-pq.height)/2+M*SS*0.2)))
    # bays
    for rr in range(rows):
        for cc in range(cols):
            x0=(M+gx+cc*(cw+gx))*SS; y0=(HH+G+rr*(ch+G))*SS
            x1=x0+cw*SS; y1=y0+ch*SS; rad=int(min(cw,ch)*SS*.18)
            d.rounded_rectangle([x0,y0+SS*2,x1,y1+SS*2],rad,fill=(30,33,46,255))
            d.rounded_rectangle([x0,y0,x1,y1],rad,fill=(112,121,146,255),outline=(255,255,255,255),width=max(2,int(2.6*SS)))
            d.rounded_rectangle([x0+3*SS,y0+3*SS,x1-3*SS,y0+(y1-y0)*.45],rad,fill=(124,134,160,255))
            d.rounded_rectangle([x0+3*SS,y0+3*SS,x1-3*SS,y1-3*SS],rad,outline=(104,113,138,255),width=SS)
            d.rounded_rectangle([x0,y0,x1,y1],rad,outline=(255,255,255,255),width=max(2,int(2.6*SS)))
    out=full.resize((max(1,int(w*scale)),max(1,int((h+T/SS)*scale))),Image.LANCZOS)
    return out
def with_shadow(canvas,im,xy,blur=14,off=(0,10),alpha=110):
    sh=Image.new('L',canvas.size,0); a=im.split()[3].point(lambda v:alpha if v>100 else 0)
    sh.paste(a,(xy[0]+off[0],xy[1]+off[1])); sh=sh.filter(ImageFilter.GaussianBlur(blur))
    canvas.paste((20,20,30,255),(0,0),sh) if canvas.mode=='RGBA' else canvas.paste((20,20,30),(0,0),sh)
    canvas.alpha_composite(im,xy) if canvas.mode=='RGBA' else canvas.paste(im,xy,im)
def glow(canvas,im,xy,r=40):
    g=Image.new('L',canvas.size,0); a=im.split()[3].point(lambda v:255 if v>100 else 0)
    g.paste(a,xy); g=g.filter(ImageFilter.MaxFilter(1+2*(r//3))).filter(ImageFilter.GaussianBlur(r*.6))
    layer=Image.new('RGBA',canvas.size,(255,190,30,0)); layer.putalpha(g.point(lambda v:int(v*.95)))
    canvas.alpha_composite(layer)
SPECS={ # (shape,rows,cols,cwmul,chmul,gx)
 'q111':[('circle',8,9),('square',6,8),('triangle',7,8)],
 'q112':[('circle',8,6),('square',8,9),('triangle',8,7)],
 'q113':[('circle',7,6),('square',6,6),('triangle',9,6)],
 'q114':[('circle',10,8),('square',9,8),('triangle',7,10)],
 'q115':[('circle',5,8,1,1,21),('square',5,10),('triangle',5,9)],
 'q116':[('circle',7,8,1.25,1.5),('square',9,8),('triangle',8,8)],
 'q117':[('circle',7,6),('square',7,9),('triangle',7,8,1,1,16)],
 'q118':[('circle',10,7),('square',8,8),('triangle',7,9)],
 'q119':[('circle',6,10),('square',8,9),('triangle',9,7)],
 'q120':[('circle',3,8),('square',3,10),('triangle',3,9)],
 'WE':[('circle',4,9,1,1,18),('square',4,10)],
}
def _p(sp):
    return sp[0],sp[1],sp[2],(sp[3] if len(sp)>3 else 1),(sp[4] if len(sp)>4 else 1),(sp[5] if len(sp)>5 else 7)
def spec_zone(sp,scale,ch0=56):
    s,r,c,cm,hm,gx=_p(sp)
    return zone(s,r,c,int(44*cm),int(ch0*hm),scale,gx),(r,c,cm,hm)
def zsize(sp,ch0=56):
    s,r,c,cm,hm,gx=_p(sp)
    w,h=dims(r,c,int(44*cm),int(ch0*hm),gx); return w,h+10
