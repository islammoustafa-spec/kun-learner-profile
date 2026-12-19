import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g11/mag')
from compose import *
import os
os.chdir(R)
only=sys.argv[1:]
for n in range(10):
    q='q%d'%(111+n)
    if only and q not in only: continue
    print(q,scene(q,'output/grade 11/MAG/%s.webp'%q))
if not only or 'WE' in only: print('WE',scene('WE','output/grade 11/WE/G11-MAG-WE.webp',gold=1))
