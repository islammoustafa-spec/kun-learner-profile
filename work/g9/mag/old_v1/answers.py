import sys,subprocess,re,os
sys.path.insert(0,'/home/user/kun-learner-profile/work/g9/mag')
from compose import *
os.environ['GRADE']='9'
for n,i in enumerate(['001','002','003','004','005','006','007','008','009','APP1']):
    q='q%d'%(111+n)
    out=subprocess.run(['python3','-I','work/tools.py','item','G9-MAG-'+i],capture_output=True,text=True,env=dict(os.environ)).stdout
    for L,l in zip('ABCD','abcd'):
        m=re.search(r'^%s \[.*?\] text: (.*?) \| desc'%L,out,re.M); t=m.group(1)
        w='D' if t.startswith('All') else re.search(r'The (\w+) zone',t).group(1)
        tile(q,w,'output/grade 9/MAG/%s-%s.webp'%(q,l),glowit=True)
        print(q,l,w)
