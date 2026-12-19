import sys
sys.path.insert(0,'/home/user/kun-learner-profile/work/g11/cnd')
from build import *
spec=[(I['thermo'],'down',I['heater']),(lib.cross(I['heater']),'up',None)]
bg,orig,rects=scene(100,spec)
keep_arrow(orig,bg,rects[0])
x0,y0,x1,y1=rects[1]; W=x1-x0; H=y1-y0; cx=(x0+x1)//2
bw=int(min(W*0.7,H*0.31)); cy=int(y0+H*0.775)
fr=(cx-bw//2-8,cy-bw//2-8,cx+bw//2+8,cy+bw//2+8)
g=Image.new('RGBA',bg.size,(0,0,0,0)); d=ImageDraw.Draw(g)
d.rounded_rectangle(fr,radius=int(bw*0.2),outline=(255,190,30,255),width=9)
glow=g.filter(ImageFilter.GaussianBlur(16)); bg.alpha_composite(glow); bg.alpha_composite(g)
o=lib.fit(lib.cross(I['thermo']),int(bw*0.8),int(bw*0.8)); lib.shadow_paste(bg,o,cx,cy,blur=7,op=100,dy=6)
import os; os.makedirs('/home/user/kun-learner-profile/output/grade 11/WE',exist_ok=True)
bg.convert('RGB').save('/home/user/kun-learner-profile/output/grade 11/WE/G11-CND-WE.webp','WEBP',quality=92)
