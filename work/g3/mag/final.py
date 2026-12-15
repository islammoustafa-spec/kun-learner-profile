import sys; sys.path.insert(0,'work/g3/mag')
import numpy as np, dots, subprocess
from PIL import Image, ImageDraw, ImageFilter
Q={'001':111,'002':112,'003':113,'004':114,'005':115,'006':116,'007':117,'008':118,'009':119,'APP1':120}
for k,q in Q.items():
    im,bx=dots.make(k); im.save(f'work/raw/mag{k}-dots.png')
    subprocess.run(['python3','-I','work/tools.py','scene',f'work/raw/mag{k}-dots.png',f'output/grade 3/MAG/q{q}.webp'],env={'GRADE':'3','PATH':'/usr/bin:/usr/local/bin'},check=True)
# WE
src='work/raw/mag-we.png'
im=Image.open(src).convert('RGB'); a=np.asarray(im); bx=[(409,907,444,1124),(1026,1532,444,1128),(1646,2157,444,1131)]
for box,n,sd in zip(bx,[5,3,7],[1,2,3]): dots.draw(im,box,600,n,'',sd)
x0,x1,y0,y1=[int(v) for v in bx[2]]; m=40
g=Image.new('L',im.size,0); d=ImageDraw.Draw(g); d.rounded_rectangle((x0-m,y0-m-70,x1+m,y1+m),40,fill=255)
glow=g.filter(ImageFilter.MaxFilter(1)).filter(ImageFilter.GaussianBlur(40))
before=np.asarray(im).astype(float); arr=before.copy(); ga=np.asarray(glow).astype(float)[...,None]/255*0.9
arr=arr*(1-ga)+np.array([255,190,30.])*ga
inm=np.asarray(g)[...,None]>0; arr=np.where(inm,before,arr); im=Image.fromarray(arr.astype('uint8')); d=ImageDraw.Draw(im)
d.rounded_rectangle((x0-m,y0-m-70,x1+m,y1+m),40,outline=(255,190,30),width=16)
# redraw card over glow interior: paste original card region with dots
subprocess.run(['python3','-I','work/tools.py','scene','work/raw/mag-we-dots.png','output/grade 3/WE/G3-MAG-WE.webp'],env={'GRADE':'3','PATH':'/usr/bin:/usr/local/bin'},check=True) if im.save('work/raw/mag-we-dots.png') is None else 0
