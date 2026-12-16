import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g6/con')
from lib import *
st=cell('gridC_nobg.png',0); ro=cell('gridC_nobg.png',1)
k=700/st.width
for o,n in ((st,'q244-c'),(ro,'q244-d')):
    s=sc(o,k); save(tile([(s,512,520+s.height/2)]),n)
sh=cell('gridC_nobg.png',2); lu=cell('gridC_nobg.png',3)
k=min(620/sh.width,600/sh.height)
for o,n in ((sh,'q245-b'),(lu,'q245-c')):
    s=sc(o,k); save(tile([(s,512,520+s.height/2)]),n)
sn=cell('gridD_nobg.png',3); ba=cell('gridD_nobg.png',2)
k=min(620/sn.width,600/sn.height)
for o,n in ((sn,'q249-b'),(ba,'q249-c')):
    s=sc(o,k); save(tile([(s,512,520+s.height/2)]),n)
