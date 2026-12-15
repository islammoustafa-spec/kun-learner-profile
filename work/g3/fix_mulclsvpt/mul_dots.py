import sys
sys.path.insert(0,'work/g3/mul')
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import mk
# 005 / APP1: reuse original dot drawing on arrow-fixed raw
for k,q in (('005',205),('APP1',210)):
    mk.draw(k,f'work/g3/fix_mulclsvpt/raw/{k}.png',f'work/g3/fix_mulclsvpt/raw/{k}_done.png')
# 006 bigger dots, 2-row layouts
k='006'
im=Image.open('work/raw/g3mul/006.png').convert('RGB')
cs=mk.cards(im,5); W,H=im.size
groups=[[],[],[]]
for c in cs: groups[min(2,int(((c[0]+c[2])/2)/(W/3)))].append(c)
boxes=[sorted(g,key=lambda c:c[1]) for g in groups]
lay=Image.new('RGBA',im.size,(0,0,0,0)); sh=Image.new('RGBA',im.size,(0,0,0,0))
d=ImageDraw.Draw(lay); ds=ImageDraw.Draw(sh)
# row layouts (counts per row)
LAY={ (0,0):[4,3],(1,0):[5,4],(2,0):[4,4],(0,1):[7,7],(1,1):[6,6,6]}
card_w=min(b[0][2]-b[0][0] for b in boxes)
PITCH=min(card_w*0.9/ (max(max(v) for v in LAY.values())-1+1.0), 64)
print('card_w',card_w,'pitch',PITCH)
def dots(box,rows):
    x0,y0,x1,y1=box; cx=(x0+x1)/2; cy=(y0+y1)/2; r=PITCH*0.45
    n=len(rows)
    for j,per in enumerate(rows):
        for i in range(per):
            x=cx+(i-(per-1)/2)*PITCH; y=cy+(j-(n-1)/2)*PITCH
            ds.ellipse([x-r+r*.15,y-r+r*.3,x+r+r*.15,y+r+r*.3],fill=(40,30,70,130))
            d.ellipse([x-r,y-r,x+r,y+r],fill=(255,140,10,255),outline=(170,70,0,255),width=max(3,int(r*.14)))
            d.ellipse([x-r*.62,y-r*.72,x-r*.05,y-r*.2],fill=(255,215,120,255))
for g in range(3):
    dots(boxes[g][0],LAY[(g,0)])
    if g<2: dots(boxes[g][1],LAY[(g,1)])
sh=sh.filter(ImageFilter.GaussianBlur(4))
out=im.convert('RGBA'); out.alpha_composite(sh); out.alpha_composite(lay)
out.convert('RGB').save('work/g3/fix_mulclsvpt/raw/006_done.png')
