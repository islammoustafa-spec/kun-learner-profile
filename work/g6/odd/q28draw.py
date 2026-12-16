import numpy as np
from PIL import Image, ImageFilter
S=4; D=100; P=145
def dot(d):
    n=d*S; y,x=np.mgrid[0:n,0:n]; c=(n-1)/2; r=n/2
    dx=(x-c)/r; dy=(y-c)/r; rr=np.sqrt(dx**2+dy**2)
    m=(rr<=1).astype(float)
    z=np.sqrt(np.clip(1-rr**2,0,1))
    lx,ly,lz=-0.4,-0.5,0.77
    diff=np.clip(dx*lx+dy*ly+z*lz,0,1)
    base=np.array([60,50,106.0]); light=np.array([130,120,200.0])
    col=base[None,None,:]*(0.55+0.7*diff[...,None])
    spec=(np.clip(dx*lx+dy*ly+z*lz,0,1)**30)[...,None]*140
    col=np.clip(col+spec,0,255)
    a=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(S*0.6))
    im=Image.fromarray(col.astype('uint8')).convert('RGBA'); im.putalpha(a)
    return im.resize((d,d),Image.LANCZOS)
d=dot(D)
def tile(cols,rows,out):
    cv=Image.new('RGB',(1024,1024),(242,242,242))
    w=(cols-1)*P+D; h=(rows-1)*P+D; ox=(1024-w)//2; oy=(1024-h)//2
    sh=Image.new('L',(1024,1024),0)
    from PIL import ImageDraw
    sd=ImageDraw.Draw(sh)
    for i in range(cols):
        for j in range(rows):
            x=ox+i*P; y=oy+j*P
            sd.ellipse((x+8,y+D-22,x+D-8,y+D+14),fill=60)
    sh=sh.filter(ImageFilter.GaussianBlur(9))
    cv.paste((140,140,150),(0,0),sh)
    for i in range(cols):
        for j in range(rows):
            cv.paste(d,(ox+i*P,oy+j*P),d)
    cv.save(out,'WEBP',quality=92)
o='output/grade 6/ODD/'
tile(3,4,o+'q28-a.webp'); tile(2,2,o+'q28-b.webp'); tile(3,3,o+'q28-c.webp'); tile(4,4,o+'q28-d.webp')
s=Image.new('RGB',(1600,400))
for i,L in enumerate('abcd'): s.paste(Image.open(o+f'q28-{L}.webp').resize((400,400)),(i*400,0))
s.save('/tmp/claude-0/s/365946204365/scratchpad/g6nq28.png')
