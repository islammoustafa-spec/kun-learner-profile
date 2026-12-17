import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g9/cls')
from lib9 import *
from make9 import thin_line
bg=Image.open(RAW+'bwe.png').convert('RGB').resize((1672,941),Image.LANCZOS)
quad,m=detect_quad(bg,261); inner=inset_quad(quad,0.04)
p=[np.array(x) for x in inner]; w_=(np.linalg.norm(p[1]-p[0])+np.linalg.norm(p[2]-p[3]))/2; h_=(np.linalg.norm(p[3]-p[0])+np.linalg.norm(p[2]-p[1]))/2
W_=1200; H_=int(1200*h_/w_); rng=random.Random(11); S=205
items=[]
for k,(x,y,r) in enumerate([(.17,.28,-20),(.37,.30,15),(.20,.70,10),(.40,.72,-25),(.58,.50,5)]):
    items.append(dict(g=0,t='nail',sp=sprite('nail',0,S*0.95,rng,rot=r),x=x*W_,y=y*H_))
for k,(x,y,r) in enumerate([(.80,.25,5),(.82,.52,-6),(.78,.80,8)]):
    items.append(dict(g=1,t='coil',sp=sprite('coil',0,S*1.05,rng,rot=r),x=x*W_,y=y*H_))
lay=render_with_shadow(items,(W_,H_))
al=np.asarray(render(items,(W_,H_)).split()[3])>20
lay.alpha_composite(hull_line(al,50,16))
ap=np.asarray(render([i for i in items if i['g']==0],(W_,H_)).split()[3])>20
lay.alpha_composite(thin_line(ap,34,6))
out=warp_onto(bg,lay,inner).convert('RGBA')
poly=Image.new('L',bg.size,0); ImageDraw.Draw(poly).polygon([tuple(q) for q in [(quad[0][0]+16,quad[0][1]+22),(quad[1][0]-16,quad[1][1]+22),(quad[2][0]-16,quad[2][1]-22),(quad[3][0]+16,quad[3][1]-22)]],fill=255)
d=ndi.distance_transform_edt(np.asarray(poly)==0)
glow=np.exp(-(d/22.0)**2)*0.75*(np.asarray(poly)==0); ring=np.clip(7-d+0.5,0,1)*(np.asarray(poly)==0)
g=Image.new('RGBA',bg.size,GOLD+(0,)); g.putalpha(Image.fromarray((np.clip(glow+ring,0,1)*255).astype('uint8'))); out.alpha_composite(g)
out.convert('RGB').save(OUT+'WE/G9-CLS-WE.webp','WEBP',quality=90)
