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
def pot(d,sz,rot=0):
    """top-view seedling pot, d px (supersampled) -> RGBA"""
    S=int(d*1.25); im=Image.new('RGBA',(S,S),(0,0,0,0)); c=S/2; r=d/2
    dr=ImageDraw.Draw(im)
    sh=Image.new('L',(S,S),0); ImageDraw.Draw(sh).ellipse([c-r,c-r+d*.07,c+r,c+r+d*.07],fill=140); sh=sh.filter(ImageFilter.GaussianBlur(d*.05))
    im.paste((25,15,8,255),(0,0),sh)
    dr.ellipse([c-r,c-r,c+r,c+r],fill=(196,150,118,255))
    dr.ellipse([c-r*.96,c-r*.96,c+r*.96,c+r*.96],fill=(232,196,166,255))
    dr.ellipse([c-r*.74,c-r*.74,c+r*.74,c+r*.74],fill=(176,140,108,255))
    dr.ellipse([c-r*.70,c-r*.66,c+r*.70,c+r*.74],fill=(146,118,92,255))
    # sprout: 3 leaves
    g1=(110,176,112,255); g2=(150,200,128,255); g3=(84,140,92,255)
    def leaf(ang,L,W,col):
        lay=Image.new('RGBA',(S,S),(0,0,0,0)); ld=ImageDraw.Draw(lay)
        ld.ellipse([c-W/2,c-L,c+W/2,c],fill=col)
        ld.ellipse([c-W*.18,c-L*.92,c+W*.18,c-L*.18],fill=tuple(min(255,v+40) for v in col[:3])+(255,))
        return lay.rotate(ang,center=(c,c),resample=Image.BICUBIC)
    for ang,L,W,col in [(-58,r*.78,r*.36,g3),(58,r*.78,r*.36,g3),(0,r*.84,r*.40,g1),(-24,r*.66,r*.32,g2),(26,r*.66,r*.32,g2)]:
        im.alpha_composite(leaf(ang,L,W,col))
    dr.ellipse([c-r*.07,c-r*.07,c+r*.07,c+r*.07],fill=(84,140,92,255))
    hl=Image.new('L',(S,S),0); ImageDraw.Draw(hl).arc([c-r*.9,c-r*.9,c+r*.9,c+r*.9],200,260,fill=150,width=max(2,int(d*.05)))
    im.paste((255,230,200,255),(0,0),hl.filter(ImageFilter.GaussianBlur(1)))
    return im
_POT={}
def getpot(d):
    if d not in _POT: _POT[d]=pot(d,0)
    return _POT[d]
def zone(shape,rows,cols,cw=44,ch=56,scale=1.0,gx=7):
    w,h=dims(rows,cols,cw,ch,gx); W,H=w*SS,h*SS
    r=int(26*SS); T=int(10*SS)
    full=Image.new('RGBA',(W,H+T),(0,0,0,0))
    base=rr_mask((W,H+T),(0,T,W,H+T-1),r); full.paste((60,110,100,255),(0,0),base)
    top=rr_mask((W,H+T),(0,0,W,H-1),r)
    g=vgrad(W,H+T,(236,246,242),(196,224,216)).convert('RGBA'); full.paste(g,(0,0),top)
    hl=top.copy(); inner=rr_mask((W,H+T),(int(4*SS),int(4*SS),W-int(4*SS),H-int(4*SS)),r-int(4*SS))
    edge=ImageChops.subtract(hl,inner); full.paste((255,255,255,255),(0,0),ImageChops.multiply(edge,Image.new('L',(W,H+T),200)))
    d=ImageDraw.Draw(full)
    pq=plaque(shape,int(HH*SS*0.82)); full.alpha_composite(pq,(int(W/2-pq.width/2),int((HH*SS-pq.height)/2+M*SS*0.2)))
    # soil bed
    bx0=int(M*SS*.7); bx1=W-bx0; by0=int((HH-6)*SS); by1=H-int(M*SS*.7)
    d.rounded_rectangle([bx0,by0,bx1,by1],int(14*SS),fill=(214,192,160,255),outline=(184,160,128,255),width=SS*2)
    d.rounded_rectangle([bx0+SS*3,by0+SS*3,bx1-SS*3,by1-SS*3],int(12*SS),fill=(238,224,198,255))
    dp=int(min(cw,ch)*SS*0.92)
    P=getpot(dp)
    for rr in range(rows):
        for cc in range(cols):
            x0=(M+gx+cc*(cw+gx))*SS+(cw*SS-dp)//2; y0=(HH+G+rr*(ch+G))*SS+(ch*SS-dp)//2
            full.alpha_composite(P,(x0-(P.width-dp)//2,y0-(P.height-dp)//2))
    return full.resize((max(1,int(w*scale)),max(1,int((h+T/SS)*scale))),Image.LANCZOS)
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
SPECS={
 'q111':[('circle',9,8),('square',7,9),('triangle',8,8)],
 'q112':[('circle',6,7),('square',6,9),('triangle',6,8)],
 'q113':[('circle',8,7),('square',6,7),('triangle',9,7)],
 'q114':[('circle',9,9),('square',8,9),('triangle',8,10)],
 'q115':[('circle',6,8,1,1,24),('square',6,10),('triangle',6,9)],
 'q116':[('circle',7,9,1.4,1.5),('square',9,9),('triangle',8,9)],
 'q117':[('circle',6,7),('square',6,10),('triangle',6,9,1,1,20)],
 'q118':[('circle',8,8),('square',7,9),('triangle',6,10)],
 'q119':[('circle',5,10),('square',7,8),('triangle',9,6)],
 'q120':[('circle',4,6),('square',4,8),('triangle',4,7)],
 'WE':[('circle',5,7,1,1,18),('square',5,8)],
}
def _p(sp):
    return sp[0],sp[1],sp[2],(sp[3] if len(sp)>3 else 1),(sp[4] if len(sp)>4 else 1),(sp[5] if len(sp)>5 else 7)
def spec_zone(sp,scale,ch0=56):
    s,r,c,cm,hm,gx=_p(sp)
    return zone(s,r,c,int(44*cm),int(ch0*hm),scale,gx),(r,c,cm,hm)
def zsize(sp,ch0=56):
    s,r,c,cm,hm,gx=_p(sp)
    w,h=dims(r,c,int(44*cm),int(ch0*hm),gx); return w,h+10
