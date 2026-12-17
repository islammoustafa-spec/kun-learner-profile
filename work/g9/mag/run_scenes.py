import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g9/mag')
from compose import *
import os
os.chdir(R)
for n in range(10):
    q='q%d'%(111+n); print(q,scene(q,'output/grade 9/MAG/%s.webp'%q))
print('WE',scene('WE','output/grade 9/WE/G9-MAG-WE.webp',gold=1))
