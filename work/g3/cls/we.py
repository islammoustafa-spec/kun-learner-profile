import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g3/cls')
from scene import *
bg=Image.open(RAW+'bwe.png').convert('RGB').resize((1672,941),Image.LANCZOS)
quad,m=detect_quad(bg,None); inner=inset_quad(quad,0.05)
p=[np.array(x) for x in inner]; w_=(np.linalg.norm(p[1]-p[0])+np.linalg.norm(p[2]-p[3]))/2; h_=(np.linalg.norm(p[3]-p[0])+np.linalg.norm(p[2]-p[1]))/2
W_=1200; H_=int(1200*h_/w_); rng=random.Random(7); S=200
items=[]
for k,(x,y) in enumerate([(.22,.30),(.42,.30),(.22,.70),(.42,.70)]):
    items.append(dict(g=0,t='apple',sp=sprite('apple',0,S,rng,rot=rng.uniform(-10,10)),x=x*W_,y=y*H_))
for k,(x,y) in enumerate([(.72,.32),(.72,.70)]):
    items.append(dict(g=1,t='banana',sp=sprite('banana',0,S*1.05,rng,rot=[-15,12][k]),x=x*W_,y=y*H_))
lay=render_with_shadow(items,(W_,H_))
al=np.asarray(render(items,(W_,H_)).split()[3])>20
lay.alpha_composite(hull_line(al,50,16))
ap=np.asarray(render([i for i in items if i['g']==0],(W_,H_)).split()[3])>20
lay.alpha_composite(hull_line(ap,30,5,col=(60,50,106)))
out=warp_onto(bg,lay,inner).convert('RGBA')
# gold glow + frame around card
poly=Image.new('L',bg.size,0); ImageDraw.Draw(poly).polygon([tuple(q) for q in quad],fill=255)
d=ndi.distance_transform_edt(np.asarray(poly)==0)
glow=np.exp(-(d/22.0)**2)*0.75*(np.asarray(poly)==0)
ring=np.clip(7-d+0.5,0,1)*(np.asarray(poly)==0)
g=Image.new('RGBA',bg.size,GOLD+(0,)); g.putalpha(Image.fromarray((np.clip(glow+ring,0,1)*255).astype('uint8')))
out.alpha_composite(g)
os.makedirs(OUT+'WE',exist_ok=True)
out.convert('RGB').save(OUT+'WE/G3-CLS-WE.webp','WEBP',quality=90)
