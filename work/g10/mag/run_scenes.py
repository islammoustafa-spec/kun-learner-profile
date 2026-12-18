import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g10/mag')
from compose import *
import os
os.chdir(R); os.makedirs('output/grade 10/MAG',exist_ok=True); os.makedirs('output/grade 10/WE',exist_ok=True)
for n in range(10):
    q='q%d'%(111+n); print(q,scene(q,'output/grade 10/MAG/%s.webp'%q))
print('WE',scene('WE','output/grade 10/WE/G10-MAG-WE.webp',gold=1))
