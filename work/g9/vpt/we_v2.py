from PIL import Image, ImageDraw, ImageFilter
R='work/raw/'
sc=Image.open(R+'g9vpt_we_v2a.png').convert('RGB').resize((1672,941),Image.LANCZOS)
bk=Image.open(R+'g9vpt_we_back.png').convert('RGB')
S=560; x0,y0=1085,45; b=16; rad=34
# crop the pot panel a bit tighter to enlarge the pot
bk=bk.crop((60,60,bk.width-60,bk.height-60)).resize((S-2*b,S-2*b),Image.LANCZOS)
m=Image.new('L',bk.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,bk.width-1,bk.height-1),rad-b//2,fill=255)
# soft shadow
sh=Image.new('L',sc.size,0); ImageDraw.Draw(sh).rounded_rectangle((x0+6,y0+14,x0+S+6,y0+S+14),rad,fill=110)
sh=sh.filter(ImageFilter.GaussianBlur(14)); sc.paste((40,30,10),(0,0),sh)
d=ImageDraw.Draw(sc)
d.rounded_rectangle((x0,y0,x0+S,y0+S),rad,fill=(255,190,30))
sc.paste(bk,(x0+b,y0+b),m)
sc.save('output/grade 9/WE/G9-VPT-WE.webp','WEBP',quality=92)
sc.save('/tmp/claude-0/s/365946204365/scratchpad/we_new.png')
