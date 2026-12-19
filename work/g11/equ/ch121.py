import sys,json; sys.path.insert(0,'/home/user/kun-learner-profile/work/g10/equ')
from fc2 import *
from s10 import GEO,R
bg='g9equ_bal121'
im=Image.open(R+bg+'.png').convert('RGB'); F=ridge(im); out=[]
for g in GEO[bg]:
    tot,hx,hy,rs=find_chains(F,g)
    out.append(dict(hub=(hx,hy),rings=[(float(r[0]),float(r[1]),float(s)) for r,s in rs]))
json.dump({bg:out},open('/home/user/kun-learner-profile/work/g11/equ/chains121.json','w')); print(out)
