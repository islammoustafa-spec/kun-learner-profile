from PIL import Image, ImageDraw, ImageFilter
im=Image.open('/home/user/kun-learner-profile/work/raw/g9inf_we_fHDh7I5CDY.png').convert('RGB').resize((1672,941),Image.LANCZOS)
W,H=im.size
# shrink into gold frame with margin
base=Image.new('RGB',(W,H),(255,246,214))
sc=0.92; pic=im.resize((int(W*sc),int(H*sc)),Image.LANCZOS); ox,oy=(W-pic.width)//2,(H-pic.height)//2
glow=Image.new('RGBA',(W,H),(0,0,0,0)); g=ImageDraw.Draw(glow)
g.rounded_rectangle((ox-14,oy-14,ox+pic.width+14,oy+pic.height+14),30,outline=(255,190,30,255),width=26)
gb=glow.filter(ImageFilter.GaussianBlur(18)); base.paste(gb,(0,0),gb)
m=Image.new('L',pic.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0)+pic.size,22,fill=255)
base.paste(pic,(ox,oy),m)
d=ImageDraw.Draw(base)
d.rounded_rectangle((ox-12,oy-12,ox+pic.width+12,oy+pic.height+12),28,outline=(255,190,30),width=14)
# tick badge
cx,cy,r=ox+pic.width-150,oy+150,105
sh=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(sh).ellipse((cx-r+8,cy-r+14,cx+r+8,cy+r+14),fill=(0,0,0,110)); sh=sh.filter(ImageFilter.GaussianBlur(10)); base.paste(sh,(0,0),sh)
d=ImageDraw.Draw(base)
d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(255,255,255),outline=(255,190,30),width=10)
d.ellipse((cx-r+16,cy-r+16,cx+r-16,cy+r-16),fill=(46,170,80))
d.line([(cx-48,cy+2),(cx-12,cy+40),(cx+52,cy-38)],fill=(255,255,255),width=26,joint='curve')
for p in [(cx-48,cy+2),(cx-12,cy+40),(cx+52,cy-38)]: d.ellipse((p[0]-13,p[1]-13,p[0]+13,p[1]+13),fill=(255,255,255))
import os
os.makedirs('/home/user/kun-learner-profile/output/grade 9/WE',exist_ok=True)
base.save('/home/user/kun-learner-profile/output/grade 9/WE/G9-INF-WE.webp','WEBP',quality=92)
