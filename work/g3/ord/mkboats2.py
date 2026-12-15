import numpy as np, statistics
from PIL import Image, ImageFilter, ImageDraw
src={'star':('b1',0,0),'square':('b1',0,1),'triangle':('b1',1,0),'round':('b1',1,1),'diamond':('b2',0,0)}
objs={}
for n,(f,r,c) in src.items():
    im=Image.open(f'work/raw/ord2_{f}_nobg.png').convert('RGBA'); h=im.size[0]//2
    t=im.crop((c*h,r*h,(c+1)*h,(r+1)*h)); a=np.asarray(t)[...,3]
    ys,xs=np.where(a>20); t=t.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1)); objs[n]=t; print(n,t.size)
k=580/statistics.mean(o.width for o in objs.values())
for n,o in objs.items():
    o=o.resize((int(o.width*k),int(o.height*k)),Image.LANCZOS)
    cv=Image.new('RGB',(1024,1024),(242,242,242)); ox=(1024-o.width)//2; oy=(1024-o.height)//2
    sh=Image.new('L',(1024,1024),0); ImageDraw.Draw(sh).ellipse((ox+o.width*.1,oy+o.height-o.height*.07,ox+o.width*.9,oy+o.height+o.height*.05),fill=55)
    sh=sh.filter(ImageFilter.GaussianBlur(16)); cv.paste((150,150,160),(0,0),sh); cv.paste(o,(ox,oy),o)
    cv.save(f'work/g3/ord/boats/{n}.png'); o.save(f'work/g3/ord/boats/{n}_cut.png'); print(n,o.size)
c=Image.new('RGB',(1536,1024),(255,255,255))
for i,n in enumerate(objs): c.paste(Image.open(f'work/g3/ord/boats/{n}.png').resize((512,512)),((i%3)*512,(i//3)*512))
c.save('/tmp/claude-0/s/365946204365/scratchpad/bt.png')
