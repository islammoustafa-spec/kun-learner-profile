import sys;sys.path.insert(0,'work/g9/add')
from draw import *
im=load('work/raw/g9add/WE.png');sb=screen_bbox(im);print(sb)
out=lanes(im,sb,3,last_dashed=False,start=True)
tb,bb=out[2]
box=(tb[0]-26,tb[1]-22,bb[2]+26,bb[3]+22)
g=Image.new('RGBA',(W,H),(0,0,0,0));d=ImageDraw.Draw(g)
d.rounded_rectangle(box,radius=34,outline=GOLD+(255,),width=11)
im.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)));im.alpha_composite(g)
save(im,'output/grade 9/WE/G9-ADD-WE.webp')
