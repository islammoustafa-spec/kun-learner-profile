import numpy as np
from PIL import Image, ImageDraw, ImageFilter
im=Image.open('work/raw/g10prt_we.png').convert('RGB').resize((1672,941),Image.LANCZOS)
a=np.pad(np.array(im),((30,30),((53,53)),(0,0)),mode='edge')
im=Image.fromarray(a).filter(ImageFilter.GaussianBlur(0)).resize((1672,941),Image.LANCZOS).convert('RGBA')
s=1672/(1672+106)
# crate group box in original coords -> new coords
def tx(x): return (x+53)*s
def ty(y): return (y+30)*s*(941+60)/941*941/(941+60)*1.0
box=(tx(590),(380+30)*s*0+ (500+30)*941/1001*0+ (500+30)*(941/1001),tx(1660),(840+30)*(941/1001))
g=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(g).rounded_rectangle(box,30,outline=(255,190,30,255),width=22)
im=Image.alpha_composite(im,g.filter(ImageFilter.GaussianBlur(18)))
g2=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(g2).rounded_rectangle(box,30,outline=(255,190,30,255),width=10)
im=Image.alpha_composite(im,g2).convert('RGB')
im.save('output/grade 10/WE/G10-PRT-WE.webp','WEBP',quality=90)
im.resize((1000,562)).save('/tmp/claude-0/s/365946204365/scratchpad/pwe2.jpg')
print(box)
