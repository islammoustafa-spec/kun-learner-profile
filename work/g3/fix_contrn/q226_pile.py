import numpy as np, random, pickle
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
R='/home/user/kun-learner-profile/'
sp=pickle.load(open('/tmp/claude-0/s/365946204365/scratchpad/sp.pkl','rb'))
im=Image.open(R+'work/raw/g3fix_q226_src.png').convert('RGB'); a=np.asarray(im).astype(float)
X0,X1,Y0,Y1=455,1205,618,753
out=a.copy()
rng=np.random.RandomState(4)
for y in range(Y0,Y1):
    L=a[y,418:452].mean(0); Rr=a[y,1208:1240].mean(0)
    for x in range(X0,X1):
        t=(x-X0)/(X1-X0); out[y,x]=L*(1-t)+Rr*t
# grain noise
nz=ndi.gaussian_filter(rng.randn(Y1-Y0,X1-X0),(1,25))*6
out[Y0:Y1,X0:X1]+=nz[...,None]
# feather blend
w=np.zeros(a.shape[:2]); w[Y0:Y1,X0:X1]=1; w=ndi.gaussian_filter(w,4)
base=Image.fromarray(np.clip(a*(1-w[...,None])+out*w[...,None],0,255).astype('uint8'))
random.seed(7)
S=0.86
idx=[3,4,5,6,7,8,4,5,6,7,3]
angs=[75,-80,100,-70,85,-95,-85,80,-75,95,-90]
rows=[(650,[0,1,2,3,4,5]),(716,[6,7,8,9,10])]
pos=[]
for yc,ks in rows:
    n=len(ks); pitch=118; x0=830-(n-1)*pitch/2
    for j,k in enumerate(ks): pos.append((x0+j*pitch+random.uniform(-6,6),yc+random.uniform(-5,5),k))
sh=Image.new('L',base.size,0); ds=ImageDraw.Draw(sh)
items=[]
for x,y,k in pos:
    o=sp[idx[k]]; o=o.resize((int(o.width*S),int(o.height*S)),Image.LANCZOS).rotate(angs[k],expand=True,resample=Image.BICUBIC)
    items.append((x,y,o))
    ds.ellipse((x-o.width*.42+8,y+o.height*.18,x+o.width*.42+8,y+o.height*.5),fill=70)
sh=sh.filter(ImageFilter.GaussianBlur(5)); base.paste((70,40,20),(0,0),sh)
for x,y,o in items: base.paste(o,(int(x-o.width/2),int(y-o.height/2)),o)
base.save(R+'work/raw/g3fix_q226_comp.png'); base.crop((380,560,1300,800)).resize((1840,480)).save('/tmp/claude-0/s/365946204365/scratchpad/pilecrop.png')
