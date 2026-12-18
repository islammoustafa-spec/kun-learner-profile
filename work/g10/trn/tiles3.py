"""Generic TRN tile builder. python3 -I work/g10/trn/tiles3.py kind [kind...]; writes work/g10/trn/tiles/<kind>-<col>.png and output q files."""
import sys,re,json,os,numpy as np
from PIL import Image,ImageFilter,ImageDraw
from scipy import ndimage as ndi
COL=['red','blue','green','yellow','black','white']
FILL=float(os.environ.get('FILL','0.86'))
def extract(kind):
    im=Image.open(f'work/raw/g10trn_g{kind}_nb.png').convert('RGBA'); W,H=im.size
    raw=Image.open(f'work/raw/g10trn_g{kind}.png').convert('RGB'); assert raw.size==im.size
    cw,ch=W//3,H//2; out={}
    for i,c in enumerate(COL):
        r,cc=divmod(i,3); box=(cc*cw+10,r*ch+10,(cc+1)*cw-10,(r+1)*ch-10); t=im.crop(box); arr=np.asarray(t).copy(); rawt=np.asarray(raw.crop(box))
        a=arr[...,3]>100; a=ndi.binary_opening(a,iterations=1)
        lab,n=ndi.label(ndi.binary_dilation(a,iterations=12)); sz=ndi.sum(a,lab,range(1,n+1)); k=1+int(np.argmax(sz))
        m=a&(lab==k); ys,xs=np.where(m); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        mm=m[y0:y1,x0:x1]; sub=arr[y0:y1,x0:x1].copy(); rsub=rawt[y0:y1,x0:x1]; solid=sub[...,3]>=230
        core=ndi.binary_fill_holes(ndi.binary_closing(mm,iterations=3))
        repl=core&~solid
        idx=ndi.distance_transform_edt(~solid,return_distances=False,return_indices=True)
        sub[repl,:3]=rsub[repl]
        sub[...,3]=np.asarray(Image.fromarray(np.where(core,255,0).astype('uint8')).filter(ImageFilter.GaussianBlur(1.0)))
        out[c]=Image.fromarray(sub)
    return out
def outline(o,px,col):
    a=o.split()[3]; pad=px+4
    big=Image.new('L',(o.width+2*pad,o.height+2*pad),0); big.paste(a,(pad,pad))
    d=big.filter(ImageFilter.MaxFilter(2*px+1)).filter(ImageFilter.GaussianBlur(1.0))
    res=Image.new('RGBA',big.size,col+(0,)); res.putalpha(d)
    full=Image.new('RGBA',big.size,(0,0,0,0)); full.paste(o,(pad,pad)); res.alpha_composite(full); return res
def compose(objs,size=1024):
    s=min(size*FILL/max(o.size) for o in objs.values()); res={}
    for c,o in objs.items():
        o=o.resize((max(1,round(o.width*s)),max(1,round(o.height*s))),Image.LANCZOS)
        if c=='white': o=outline(o,3,(105,115,135))
        cv=Image.new('RGB',(size,size),(242,242,242)); ox=(size-o.width)//2; oy=(size-o.height)//2
        al=o.split()[3]; sh=Image.new('L',(size,size),0); sh.paste(al.point(lambda v:v*0.28),(ox+int(o.width*0.02),oy+int(size*0.012)))
        sh=sh.filter(ImageFilter.GaussianBlur(10)); cv.paste((120,120,125),(0,0),sh)
        cv.paste(o,(ox,oy),o); res[c]=(cv,o.size)
    return res,s
if __name__=='__main__':
    d=json.load(open('work/sheet10.json'))['items']; kinds=sys.argv[1:]
    for k in kinds:
        res,s=compose(extract(k)); os.makedirs('work/g10/trn/tiles',exist_ok=True)
        for c,(cv,sz) in res.items(): cv.save(f'work/g10/trn/tiles/{k}-{c}.png')
        print(k,'zoom',round(s,3),{c:v[1] for c,v in res.items()})
    for n in list(range(1,10))+['APP1']:
        it=d.get(f'G10-TRN-{n:03d}' if n!='APP1' else 'G10-TRN-APP1'); q=int(it['Question picture'][1:-5])
        for L in 'ABCD':
            m=re.match(r'The (\w+) (\w+)',it[f'{L} answer text (English)']); c,k=m.group(1),m.group(2)
            if k in kinds: Image.open(f'work/g10/trn/tiles/{k}-{c}.png').save(f'output/grade 10/TRN/q{q}-{L.lower()}.webp','WEBP',quality=92)
