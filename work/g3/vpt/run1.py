import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g3/vpt')
from cut import build
R='/home/user/kun-learner-profile/work/raw/vpt3/'; O='/home/user/kun-learner-profile/output/grade 3/VPT'
import os; os.makedirs(O,exist_ok=True)
which=sys.argv[1]
if which=='002': build([('a',R+'g002.png',0,0,1),('b',R+'g002.png',1,0,1),('c',R+'g002.png',2,0,1),('d',R+'g002.png',3,0,1)],O,'q332')
if which=='003': build([('a',R+'g003.png',2,1,1),('b',R+'g003.png',1,0,1),('c',R+'g003.png',2,0,1),('d',R+'g003.png',3,0,1)],O,'q333')
if which=='004': build([('a',R+'g004.png',0,0,1),('b',R+'g004.png',1,0,1),('c',R+'g004.png',2,0,1),('d',R+'g004.png',3,0,1)],O,'q334')
if which=='005': build([('a',R+'g005.png',0,0,1),('b',R+'g005.png',1,0,1),('c',R+'g005.png',2,0,1),('d',R+'g005.png',3,0,1)],O,'q335')
if which=='006': build([('a',R+'g006.png',0,0,1),('b',R+'g006.png',1,0,1),('c',R+'g006.png',2,0,1),('d',R+'g006.png',3,0,1)],O,'q336')
if which=='007': build([('a',R+'g007.png',0,0,1),('b',R+'g007.png',1,0,1),('c',R+'g007.png',2,0,1),('d',R+'g007.png',3,0,1)],O,'q337')
if which=='009': build([('a',R+'g009.png',0,0,1),('b',R+'g009.png',1,0,1),('c',R+'g009.png',2,0,1),('d',R+'g009.png',3,0,1)],O,'q339')
if which=='APP1': build([('a',R+'gAPP1.png',0,0,1),('b',R+'gAPP1.png',1,0,1),('c',R+'gAPP1.png',2,0,1),('d',R+'gAPP1.png',3,0,1)],O,'q340')
