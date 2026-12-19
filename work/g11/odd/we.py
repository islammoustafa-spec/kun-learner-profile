import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g11/odd')
from lib11 import *
rc=rects('g10odd_blank23')
base=Image.open(R+'g10odd_blank23.png').convert('RGBA')
objs=[cube3d(230),cylinder3d(240,330),cone3d(270,330),sqflat(280)]
objs[3]=sqflat(280)
im=fill_cards(base,objs,rc,0.88,0.88)
# gold frame around card 4 (outer card ~ rect expanded)
x0,y0,x1,y1=rc[3]; e=40
glow=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(glow)
d.rounded_rectangle((x0-e,y0-e,x1+e,y1+e),radius=40,outline=(255,190,30,255),width=14)
g2=glow.filter(ImageFilter.GaussianBlur(16)); im.alpha_composite(g2)
im.alpha_composite(glow)
d2=ImageDraw.Draw(im); d2.rounded_rectangle((x0-e+4,y0-e+4,x1+e-3,y1+e-3),radius=36,outline=(255,230,140,255),width=3)
im.convert('RGB').save(R+'g11odd_WE.png')
