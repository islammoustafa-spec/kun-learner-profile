import sys; sys.path.insert(0,"/home/user/kun-learner-profile/work/g10/odd")
from shapes import *
RAW='/home/user/kun-learner-profile/work/raw/'; O='/home/user/kun-learner-profile/output/grade 10/ODD/'
im=Image.open(RAW+'g10odd_blank24.png').convert('RGBA')
ctr=[(255,386),(509,386),(769,386),(1021,386)]
u=235
for (cx,cy),s in zip(ctr,shapes24(u)):
    shadow_paste(im,s,(cx*2-s.width//2,cy*2-s.height//2),off=(6,10),blur=9,alpha=110)
im.convert('RGB').save(RAW+'g10odd_q24.png')
# answers A trapezoid B square C rectangle D rhombus, common zoom: same u
sh=shapes24(540)
for L,i in zip('abcd',[3,0,1,2]): tile(sh[i],O+f'q24-{L}.webp')
