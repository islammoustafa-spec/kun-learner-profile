from PIL import Image, ImageDraw, ImageFilter
im=Image.open('/home/user/kun-learner-profile/work/raw/g6prt/we.png').convert('RGB').resize((1672,941),Image.LANCZOS)
W,H=im.size
glow=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(glow)
d.rounded_rectangle((14,14,W-14,H-14),radius=30,outline=(255,190,30,255),width=26)
g=glow.filter(ImageFilter.GaussianBlur(18))
base=im.convert('RGBA'); base.alpha_composite(g)
fr=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(fr).rounded_rectangle((14,14,W-14,H-14),radius=30,outline=(255,190,30,255),width=12)
base.alpha_composite(fr)
base.convert('RGB').save('/home/user/kun-learner-profile/output/grade 6/WE/G6-PRT-WE.webp','WEBP',quality=90)
