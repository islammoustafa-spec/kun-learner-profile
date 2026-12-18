import sys,json; sys.path.insert(0,'/home/user/kun-learner-profile/work/g10/equ')
from fc2 import *
from s10 import GEO,R
out={}
for bg in ['g9equ_bal122','g9equ_bal123','g9equ_bal004b','g9equ_bal005','g9equ_bal006','g9equ_bal007','g9equ_bal008','g9equ_bal009','g9equ_bal130','g10equ_bal130']:
    im=Image.open(R+bg+'.png').convert('RGB'); F=ridge(im); out[bg]=[]
    for g in GEO[bg]:
        tot,hx,hy,rs=find_chains(F,g)
        out[bg].append(dict(hub=(hx,hy),rings=[(float(r[0]),float(r[1]),float(s)) for r,s in rs]))
    print(bg,out[bg],flush=True)
    json.dump(out,open('chains.json','w'))
