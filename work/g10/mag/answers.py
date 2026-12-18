import sys,subprocess,re,os
sys.path.insert(0,'/home/user/kun-learner-profile/work/g10/mag')
from compose import *
os.chdir(R)
for n,i in enumerate(['001','002','003','004','005','006','007','008','009','APP1']):
    q='q%d'%(111+n)
    env=dict(os.environ,GRADE='10')
    out=subprocess.run(['python3','-I','work/tools.py','item','G10-MAG-'+i],capture_output=True,text=True,env=env).stdout
    for L,l in zip('ABCD','abcd'):
        t=re.search(r'^%s \[.*?\] text: (.*?) \| desc'%L,out,re.M).group(1)
        w='D' if t.startswith('All') else re.search(r'The (\w+) zone',t).group(1)
        tile(q,w,'output/grade 10/MAG/%s-%s.webp'%(q,l),glowit=True)
    print(q,i,re.search(r'key (\w)',out).group(1))
