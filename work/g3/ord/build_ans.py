import json,subprocess,os,re
from PIL import Image
os.environ['GRADE']='3'
out='output/grade 3/ORD'; os.makedirs(out,exist_ok=True)
ids=json.load(open('work/sheet3.json'))['families']['ORD']
for i,id_ in enumerate(ids):
    txt=subprocess.run(['python3','-I','work/tools.py','item',id_],capture_output=True,text=True,env=os.environ).stdout
    key=re.search(r'key (\w)',txt).group(1)
    q=81+i; ans=''
    for L in 'ABCD':
        m=re.search(rf'^{L} \[.*?\] text: The (\w+)-badge boat',txt,re.M); b=m.group(1)
        Image.open(f'work/g3/ord/boats/{b}.png').save(f'{out}/q{q}-{L.lower()}.webp','WEBP',quality=92); ans+=f'{L}={b} '
    print(id_,q,'key',key,ans)
