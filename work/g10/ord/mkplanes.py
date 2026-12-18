import numpy as np
from PIL import Image, ImageFilter, ImageDraw
im=Image.open('work/raw/g10ord_master_nobg.png').convert('RGBA'); W,H=im.size
names=['square','round','star','triangle','diamond','hexagon']
objs={}
for i,n in enumerate(names):
    r,c=divmod(i,3); t=im.crop((c*W//3+20,r*H//2+20,(c+1)*W//3-20,(r+1)*H//2-20)); a=np.asarray(t)[...,3]
    ys,xs=np.where(a>20); t=t.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1)); objs[n]=t; print(n,t.size)
k=640/max(o.width for o in objs.values())
for n,o in objs.items():
    o=o.resize((int(o.width*k),int(o.height*k)),Image.LANCZOS); o.save(f'work/g10/ord/planes/{n}_cut.png')
    # tile 1024: width ~80%
    s=820/o.width; o2=o.resize((820,int(o.height*s)),Image.LANCZOS)
    cv=Image.new('RGB',(1024,1024),(242,242,242)); ox=(1024-o2.width)//2; oy=(1024-o2.height)//2-10
    sh=Image.new('L',(1024,1024),0); ImageDraw.Draw(sh).ellipse((ox+o2.width*.2,oy+o2.height*.9,ox+o2.width*.85,oy+o2.height*1.04),fill=45)
    sh=sh.filter(ImageFilter.GaussianBlur(18)); cv.paste((150,150,160),(0,0),sh); cv.paste(o2,(ox,oy),o2)
    cv.save(f'work/g10/ord/planes/{n}.png'); print(n,o2.size)
