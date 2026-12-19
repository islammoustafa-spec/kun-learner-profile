import numpy as np, math
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
N=512
def _draw(name,fg,ac):
    im=Image.new('RGBA',(N,N),(0,0,0,0)); d=ImageDraw.Draw(im)
    c=N//2
    if name=='clock':
        d.ellipse((60,60,452,452),outline=fg,width=34)
        d.line([(c,c),(c,130)],fill=fg,width=30); d.line([(c,c),(340,c+60)],fill=fg,width=30)
        d.ellipse((c-26,c-26,c+26,c+26),fill=ac)
        for a in range(0,360,90):
            x=c+math.sin(math.radians(a))*165; y=c-math.cos(math.radians(a))*165
            d.ellipse((x-12,y-12,x+12,y+12),fill=fg)
    elif name=='ruler':
        d.rounded_rectangle((30,110,482,400),radius=34,fill=fg)
        for i in range(9):
            x=70+i*46; h=80 if i%2==0 else 48
            d.rectangle((x-8,110,x+8,110+h+20),fill=ac)
    elif name=='road':
        d.polygon([(190,70),(322,70),(470,442),(42,442)],fill=fg)
        for y0,y1,w0,w1 in [(110,170,7,9),(230,310,11,15),(360,430,17,22)]:
            d.polygon([(256-w0,y0),(256+w0,y0),(256+w1,y1),(256-w1,y1)],fill=ac)
    elif name=='spoon':
        d.line([(120,420),(300,230)],fill=fg,width=46)
        d.ellipse((250,60,450,260),fill=fg)
        d.pieslice((275,80,425,230),180,360,fill=ac)
        d.polygon([(290,160),(350,100),(410,160)],fill=ac)
    elif name=='drop':
        d.polygon([(c,30),(120,290),(392,290)],fill=fg)
        d.ellipse((96,170,416,470),fill=fg)
        d.ellipse((165,290,215,370),fill=ac)
    elif name=='tray':
        d.polygon([(40,300),(472,300),(420,440),(92,440)],fill=fg)
        for x in (130,256,382):
            d.line([(x,300),(x,170)],fill=ac,width=22)
            d.ellipse((x-62,120,x+4,180),fill=ac); d.ellipse((x-4,100,x+62,160),fill=ac)
    elif name=='rows':
        for r in range(3):
            for k in range(3):
                x=110+k*146; y=110+r*146
                d.ellipse((x-50,y-50,x+50,y+50),fill=fg if r!=1 else ac)
    elif name=='weight':
        d.polygon([(90,460),(422,460),(380,200),(132,200)],fill=fg)
        d.arc((170,40,342,260),180,360,fill=fg,width=36)
        d.rectangle((c-26,330,c+26,400),fill=ac)
    elif name=='tunnel':
        d.rectangle((60,200,452,450),fill=fg); d.pieslice((60,60,452,340),180,360,fill=fg)
        d.rectangle((140,260,372,450),fill=ac); d.pieslice((140,160,372,360),180,360,fill=ac)
        d.polygon([(220,450),(292,450),(330,320),(182,320)],fill=fg)
    elif name=='dam':
        d.polygon([(70,80),(442,80),(480,330),(32,330)],fill=fg)
        for y in (150,230):
            d.line([(90,y),(422,y)],fill=ac,width=14)
        for x in range(40,480,110):
            d.arc((x,360,x+110,440),200,340,fill=fg,width=22)
    elif name=='jar':
        d.rounded_rectangle((100,150,412,460),radius=70,fill=fg)
        d.rounded_rectangle((130,70,382,170),radius=26,fill=ac)
        d.ellipse((190,260,322,380),fill=ac)
    elif name=='barrel':
        d.rounded_rectangle((90,50,422,462),radius=70,fill=fg)
        for y in (150,360): d.rectangle((90,y,422,y+34),fill=ac)
        d.ellipse((200,235,312,325),fill=ac)
    elif name=='tree':
        d.rectangle((c-28,300,c+28,462),fill=fg)
        d.ellipse((90,40,422,370),fill=fg)
        d.ellipse((190,110,260,180),fill=ac); d.ellipse((290,200,350,260),fill=ac); d.ellipse((150,230,210,290),fill=ac)
    elif name=='cloth':
        d.rounded_rectangle((40,120,360,400),radius=40,fill=fg)
        d.ellipse((290,120,470,400),fill=ac,outline=fg,width=26)
        d.ellipse((350,215,410,305),fill=fg)
        for y in (190,260,330): d.line([(70,y),(330,y)],fill=ac,width=14)
    elif name=='lemon':
        d.ellipse((50,120,462,392),fill=fg)
        d.polygon([(20,256),(80,205),(80,307)],fill=fg); d.polygon([(492,256),(432,205),(432,307)],fill=fg)
        d.arc((120,170,392,342),200,340,fill=ac,width=22)
        d.ellipse((330,170,380,215),fill=ac)
    elif name=='wall':
        d.rounded_rectangle((40,70,472,442),radius=36,fill=fg)
        for y in (190,310):
            d.line([(40,y),(472,y)],fill=ac,width=16)
        for y,xs in ((70,(190,330)),(190,(120,260,400)),(310,(190,330))):
            for x in xs: d.line([(x,y+8),(x,y+112)],fill=ac,width=16)
    elif name=='poster':
        d.rounded_rectangle((90,40,422,472),radius=30,fill=fg)
        d.ellipse((190,90,320,220),fill=ac)
        for y in (280,340,400): d.line([(140,y),(372,y)],fill=ac,width=18)
    elif name=='bale':
        d.rounded_rectangle((50,150,462,420),radius=60,fill=fg)
        for x in (180,332): d.line([(x,150),(x,420)],fill=ac,width=18)
        d.ellipse((70,80,200,190),fill=ac); d.ellipse((190,60,330,170),fill=ac); d.ellipse((320,85,450,190),fill=ac)
    elif name=='battery':
        d.rounded_rectangle((50,130,430,400),radius=44,fill=fg); d.rectangle((430,210,470,320),fill=fg)
        for x in (90,190,290): d.rounded_rectangle((x,170,x+80,360),radius=14,fill=ac)
    elif name=='box':
        d.polygon([(256,60),(450,150),(256,240),(62,150)],fill=ac)
        d.polygon([(62,170),(246,260),(246,460),(62,370)],fill=fg); d.polygon([(450,170),(266,260),(266,460),(450,370)],fill=fg)
    elif name=='bucket':
        d.polygon([(90,180),(422,180),(370,450),(142,450)],fill=fg)
        d.arc((100,30,412,330),180,360,fill=fg,width=26)
        d.rectangle((120,230,392,300),fill=ac)
    return im
def badge(name,col,S):
    """3D glossy rounded badge with pictogram. col 0 yellow, 1 indigo. returns RGBA SxS"""
    n=S; m=Image.new('L',(n,n),0); ImageDraw.Draw(m).rounded_rectangle((0,0,n-1,n-1),radius=int(n*.22),fill=255)
    m=np.array(m)/255.
    dist=ndi.distance_transform_edt(m>.5); B=n*.12
    t=np.clip(dist/B,0,1); height=ndi.gaussian_filter(np.sin(t*np.pi/2)*B,n*.035)
    gy,gx=np.gradient(height); nl=np.sqrt(gx**2+gy**2+1)
    nx,ny,nz=-gx/nl,-gy/nl,1/nl
    L=np.array([-.5,-.7,.6]); L/=np.linalg.norm(L)
    sh=np.clip(nx*L[0]+ny*L[1]+nz*L[2],0,1)
    spec=np.clip(sh,0,1)**25
    if col==0: base=np.array([255,214,110.]); fg=(70,52,120,255); ac=(255,250,230,255)
    else: base=np.array([112,102,190.]); fg=(255,255,255,255); ac=(254,209,97,255)
    out=np.zeros((n,n,4))
    for k in range(3): out[...,k]=np.clip(base[k]*(.62+.55*sh)+255*spec*.5,0,255)
    out[...,3]=m*255
    img=Image.fromarray(out.astype('uint8'),'RGBA')
    ic=_draw(name,fg,ac); isz=int(n*.76)
    ic=ic.resize((isz,isz),Image.LANCZOS)
    sh_=Image.new('RGBA',ic.size,(0,0,0,0)); a=ic.split()[3].point(lambda v:int(v*.35))
    blk=Image.new('RGBA',ic.size,(20,10,50,255)); blk.putalpha(a)
    blk=blk.filter(ImageFilter.GaussianBlur(n*.006))
    o=(n-isz)//2
    img.alpha_composite(blk,(o+int(n*.035),o+int(n*.02))); img.alpha_composite(ic,(o,o))
    return img
if __name__=='__main__':
    names='clock ruler road spoon drop tray rows weight tunnel dam jar barrel tree cloth bucket'.split()
    W=Image.new('RGBA',(5*300,6*300),(240,240,240,255))
    for i,nm in enumerate(names):
        for c in (0,1):
            b=badge(nm,c,280); W.alpha_composite(b,((i%5)*300+10,((i//5)*2+c)*300+10))
    W.convert('RGB').save('/tmp/claude-0/s/365946204365/scratchpad/icons.png')
