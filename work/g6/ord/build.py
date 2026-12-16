import json,subprocess,os,re,shutil
from PIL import Image
os.environ['GRADE']='6'
out='output/grade 6/ORD'; os.makedirs(out,exist_ok=True)
ids=json.load(open('work/sheet6.json'))['families']['ORD']
raw={'001':'001','002':'002','003':'003','004':'004','005':'005','006':'006','007':'007','008':'008','009':'009','APP1':'APP1'}
for i,id_ in enumerate(ids):
    txt=subprocess.run(['python3','-I','work/tools.py','item',id_],capture_output=True,text=True,env=os.environ).stdout
    key=re.search(r'key (\w)',txt).group(1); q=81+i; ans=''
    s=f'work/raw/g6ord_{id_.split("-")[-1]}.png'
    if os.path.exists(s): Image.open(s).convert('RGB').resize((1672,941),Image.LANCZOS).save(f'{out}/q{q}.webp','WEBP',quality=90)
    for L in 'ABCD':
        b=re.search(rf'^{L} \[.*?\] text: The (\w+)-badge raft',txt,re.M).group(1)
        Image.open(f'work/g6/ord/rafts/{b}.png').save(f'{out}/q{q}-{L.lower()}.webp','WEBP',quality=92); ans+=f'{L}={b} '
    print(id_,q,'key',key,ans)
