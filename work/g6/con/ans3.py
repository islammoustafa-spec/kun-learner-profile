import sys, shutil, numpy as np; sys.path.insert(0,'/home/user/kun-learner-profile/work/g6/con')
from lib import *
def rowtile(ic,xs,y=520,sa=45):
    objs=[(ic,x,y+ic.height/2) for x in xs]; return tile(objs,sstrength=sa)
def xs(n,pitch): t=(n-1)*pitch; return [512-t/2+i*pitch for i in range(n)]
def lines(ic,ns,pitch,gap,cy=520,sa=45):
    objs=[]; L=len(ns); toth=ic.height+(L-1)*gap; top=cy-toth/2
    for i,n in enumerate(ns):
        for x in xs(n,pitch): objs.append((ic,x,top+i*gap+ic.height))
    return tile(objs,sstrength=sa)
gr=cell('gridD_nobg.png',0); br=cell('gridD_nobg.png',1)
pw=112; g=sc(gr,pw/gr.width); b=sc(br,pw/br.width)
save(lines(g,[8,7],pw*1.06,g.height*1.25),'q243-d')
ph=b.height*0.8; objs=[]
base=520+(ph*4+b.height)/2-b.height
for r,n in enumerate([5,4,3,2,1]):
    for x in xs(n,pw*0.98): objs.append((b,x,base+b.height-r*ph))
objs=sorted(objs,key=lambda o:o[2])
save(tile(objs,sstrength=45),'q243-a')
kg=cell('gridE_nobg.png',0); ks=cell('gridE_nobg.png',1)
kh=190; g=sc(kg,kh/kg.height); s_=sc(ks,kh/ks.height)
save(lines(g,[7,7],g.width*1.12,kh*1.2),'q248-b')
save(lines(s_,[6,6],150,kh*1.2),'q248-c')
a1=cell('gridE_nobg.png',2); ah=205; a=sc(a1,ah/a1.height)
arr=np.asarray(a).astype(float); t=arr.copy(); t[...,0]*=1.12; t[...,1]*=1.3; t[...,2]*=0.85
a2=Image.fromarray(np.clip(t,0,255).astype('uint8'),'RGBA')
save(lines(a,[5,5],190,ah*1.12),'q250-a')
save(lines(a2,[5,5],a.width*1.12,ah*1.12),'q250-b')
# symbols
G3='/home/user/kun-learner-profile/output/grade 3/CON/'
SYM={'scale':'q221-a','qmark':'q221-d'}
def sym(n,k): shutil.copy(G3+SYM[k]+'.webp',OUT+n+'.webp'); print(n,k)
for n,k in [('q241-a','scale'),('q241-d','qmark'),('q242-b','scale'),('q242-c','qmark'),('q243-b','qmark'),('q243-c','scale'),
 ('q244-a','qmark'),('q244-b','scale'),('q245-a','scale'),('q245-d','qmark'),('q246-b','scale'),('q246-c','qmark'),
 ('q247-b','qmark'),('q247-c','scale'),('q248-a','qmark'),('q248-d','scale'),('q249-a','scale'),('q249-d','qmark'),
 ('q250-c','qmark'),('q250-d','scale')]: sym(n,k)
