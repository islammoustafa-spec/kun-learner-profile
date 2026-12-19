import sys
from PIL import Image, ImageDraw
f,out=sys.argv[1],sys.argv[2]
im=Image.open(f).convert('RGB').resize((1672,941),Image.LANCZOS)
d=ImageDraw.Draw(im)
for x in range(0,1672,100):
    d.line((x,0,x,941),fill=(255,255,255),width=1); d.text((x+2,2),str(x),fill=(255,255,0))
for y in range(0,941,100):
    d.line((0,y,1672,y),fill=(255,255,255),width=1); d.text((2,y+2),str(y),fill=(255,255,0))
im.save(out)
