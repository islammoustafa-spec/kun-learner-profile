import sys; sys.path.insert(0,'.')
import board9
R='/home/user/kun-learner-profile/work/raw/'
O='/home/user/kun-learner-profile/output/grade 11/'
bg={211:'g10prp_219b.png',212:'g10prp_220.png',213:'g9prp215.png',214:'g10prp_211.png',215:'g10prp_212.png',216:'g10prp_213.png',217:'g10prp_214.png',218:'g10prp_215.png',219:'g10prp_216.png',220:'g10prp_217.png'}
import os
os.makedirs(O+'PRP',exist_ok=True); os.makedirs(O+'WE',exist_ok=True)
for q,f in bg.items(): board9.compose(q,False,R+f,O+f'PRP/q{q}.webp')
board9.compose(0,True,R+'g10prp_WE.png',O+'WE/G11-PRP-WE.webp')
