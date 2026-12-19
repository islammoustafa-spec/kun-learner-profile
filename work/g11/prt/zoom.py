import sys
from PIL import Image,ImageDraw
f,x0,y0,x1,y1,out=sys.argv[1],*map(int,sys.argv[2:6]),sys.argv[6]
im=Image.open(f).convert('RGB').crop((x0,y0,x1,y1))
s=1400/(x1-x0);im=im.resize((1400,int((y1-y0)*s)))
d=ImageDraw.Draw(im)
st=20 if (x1-x0)<500 else 50
for x in range((x0//st+1)*st,x1,st):
    d.line([((x-x0)*s,0),((x-x0)*s,im.height)],fill=(255,0,255),width=1);d.text(((x-x0)*s+2,2),str(x),fill=(255,0,255))
for y in range((y0//st+1)*st,y1,st):
    d.line([(0,(y-y0)*s),(1400,(y-y0)*s)],fill=(0,160,255),width=1);d.text((2,(y-y0)*s+2),str(y),fill=(0,160,255))
im.save(out,quality=88)
