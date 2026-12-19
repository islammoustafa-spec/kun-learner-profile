import json,subprocess,os,re
from PIL import Image,ImageDraw,ImageFilter
os.environ['GRADE']='11'
ids=json.load(open('work/sheet11.json'))['families']['ORD']
def tile(n):
    o=Image.open(f'work/g11/ord/buses/{n}_cut.png').convert('RGBA'); w=820; o=o.resize((w,int(o.height*w/o.width)),Image.LANCZOS)
    cv=Image.new('RGB',(1024,1024),(242,242,242)); ox=(1024-w)//2; oy=(1024-o.height)//2-14
    sh=Image.new('L',(1024,1024),0); ImageDraw.Draw(sh).ellipse((ox+60,oy+o.height-16,ox+w-60,oy+o.height+22),fill=50); sh=sh.filter(ImageFilter.GaussianBlur(16)); cv.paste((150,150,160),(0,0),sh)
    cv.paste(o,(ox,oy),o); return cv
for i,id_ in enumerate(ids):
    txt=subprocess.run(['python3','-I','work/tools.py','item',id_],capture_output=True,text=True,env=os.environ).stdout
    key=re.search(r'key (\w)',txt).group(1); q=81+i; s=''
    for L in 'ABCD':
        b=re.search(rf'^{L} \[.*?\] text: The (\w+)-badge bus',txt,re.M).group(1)
        tile(b).save(f'output/grade 11/ORD/q{q}-{L.lower()}.webp','WEBP',quality=92); s+=f'{L}={b} '
    print(id_,q,'key',key,s)
