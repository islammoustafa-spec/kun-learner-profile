import numpy as np, os
from PIL import Image, ImageFilter, ImageDraw
im=Image.open('work/raw/g9ord_master_nobg.png').convert('RGBA'); W,H=im.size
names=['square','round','star','triangle','diamond','hexagon']
objs={}
for i,n in enumerate(names):
    r,c=divmod(i,3); t=im.crop((c*W//3,r*H//2,(c+1)*W//3,(r+1)*H//2)); a=np.asarray(t)[...,3]
    ys,xs=np.where(a>20); t=t.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1)); objs[n]=t; print(n,t.size)
k=640/max(o.width for o in objs.values())
for n,o in objs.items():
    o=o.resize((int(o.width*k),int(o.height*k)),Image.LANCZOS); o.save(f'work/g9/ord/ships/{n}_cut.png')
    cv=Image.new('RGB',(1024,1024),(242,242,242)); ox=(1024-o.width)//2; oy=(1024-o.height)//2
    sh=Image.new('L',(1024,1024),0); ImageDraw.Draw(sh).ellipse((ox+o.width*.12,oy+o.height-o.height*.09,ox+o.width*.92,oy+o.height+o.height*.05),fill=50)
    sh=sh.filter(ImageFilter.GaussianBlur(16)); cv.paste((150,150,160),(0,0),sh); cv.paste(o,(ox,oy),o)
    cv.save(f'work/g9/ord/ships/{n}.png'); print(n,o.size)
