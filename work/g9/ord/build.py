import json,subprocess,os,re
from PIL import Image
os.environ['GRADE']='9'
out='output/grade 9/ORD'
ids=json.load(open('work/sheet9.json'))['families']['ORD']
for i,id_ in enumerate(ids):
    txt=subprocess.run(['python3','-I','work/tools.py','item',id_],capture_output=True,text=True,env=os.environ).stdout
    key=re.search(r'key (\w)',txt).group(1); q=81+i; ans=''
    for L in 'ABCD':
        b=re.search(rf'^{L} \[.*?\] text: The (\w+)-badge ship',txt,re.M).group(1)
        Image.open(f'work/g9/ord/ships/{b}.png').save(f'{out}/q{q}-{L.lower()}.webp','WEBP',quality=92); ans+=f'{L}={b} '
    print(id_,q,'key',key,ans)
