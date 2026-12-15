import numpy as np, random, pickle
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
R='/home/user/kun-learner-profile/'
sp=pickle.load(open('/tmp/claude-0/s/365946204365/scratchpad/sp2.pkl','rb'))
im=Image.open(R+'work/raw/g3fix_q226_src.png').convert('RGB'); a=np.asarray(im).astype(float)
X0,X1,Y0,Y1,EDGE=455,1205,626,753,642
out=a.copy(); rng=np.random.RandomState(4)
for x in range(X0,X1):
    out[Y0:EDGE,x]=a[Y0-2,x]   # background strip
for y in range(EDGE,Y1):
    L=a[y,418:452].mean(0); Rr=a[y,1208:1240].mean(0)
    for x in range(X0,X1):
        t=(x-X0)/(X1-X0); out[y,x]=L*(1-t)+Rr*t
nz=ndi.gaussian_filter(rng.randn(Y1-EDGE,X1-X0),(1,25))*6
out[EDGE:Y1,X0:X1]+=nz[...,None]
for y in range(742,757):
    for x in range(748,802):
        Lc=a[y,418:452].mean(0); Rc=a[y,1208:1240].mean(0); tt=(x-455)/750; out[y,x]=Lc*(1-tt)+Rc*tt
w=np.zeros(a.shape[:2]); w[Y0:Y1,X0:X1]=1; w[742:757,748:802]=1; w=ndi.gaussian_filter(w,3)
base=Image.fromarray(np.clip(a*(1-w[...,None])+out*w[...,None],0,255).astype('uint8'))
random.seed(11)
S=0.2; base_sp=sp[3]
rows=[(664,4),(701,4),(735,3)]
items=[]
k=0
for yc,n in rows:
    pitch=185; x0=830-(n-1)*pitch/2 + random.uniform(-25,25)
    for j in range(n):
        o=base_sp.resize((int(base_sp.width*S),int(base_sp.height*S)),Image.LANCZOS)
        if (j+k)%2: o=o.transpose(Image.FLIP_LEFT_RIGHT)
        o=o.rotate(random.uniform(-14,14),expand=True,resample=Image.BICUBIC)
        items.append((x0+j*pitch+random.uniform(-8,8),yc+random.uniform(-3,3),o)); k+=1
sh=Image.new('L',base.size,0); ds=ImageDraw.Draw(sh)
for x,y,o in items: ds.ellipse((x-o.width*.42+4,y+o.height*.05,x+o.width*.42+4,y+o.height*.5),fill=45)
sh=sh.filter(ImageFilter.GaussianBlur(3)); base.paste((80,45,25),(0,0),sh)
for x,y,o in items: base.paste(o,(int(x-o.width/2),int(y-o.height/2)),o)
print(len(items))
base.save(R+'work/raw/g3fix_q226_comp.png'); base.crop((380,560,1300,800)).resize((1840,480)).save('/tmp/claude-0/s/365946204365/scratchpad/pilecrop.png')
