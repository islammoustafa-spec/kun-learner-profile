import sys; sys.path.insert(0,'work/g6/cnd')
from PIL import Image, ImageDraw, ImageFilter
import cutg6
def streaks(o):
    w,h=o.size; ex=int(w*0.55)
    c=Image.new('RGBA',(w+ex,h),(0,0,0,0))
    L=Image.new('RGBA',(w+ex,h),(0,0,0,0)); d=ImageDraw.Draw(L)
    for k,(yy,ln) in enumerate([(0.30,0.55),(0.48,0.75),(0.66,0.6),(0.82,0.4)]):
        y=int(h*yy); x1=w+int(ex*ln)+int(w*0.05); x0=w-int(w*0.05)
        d.rounded_rectangle((x0,y-7,x1,y+7),7,fill=(255,150,40,255))
    c=Image.alpha_composite(c,L); c.alpha_composite(o,(0,0)); return c
cutg6.cut('work/raw/g6cnd_g92.png','output/grade 6/CND','q92','abcd',580,post={3:streaks})
