"""v2: re-compose TRN answer tiles. Run from repo root: python3 -I work/g9/trn/tiles2.py
Objects extracted from raw nb grids, made opaque, one common zoom per set (long side ~FILL of tile), white objects get outline."""
import sys, json, os, numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
COL=['red','blue','green','yellow','black','white']
FILL=0.86
def extract(kind):
    im=Image.open(f'work/raw/g9trn_g{kind}_nb.png').convert('RGBA'); W,H=im.size; cw,ch=W//3,H//2; out={}
    for i,c in enumerate(COL):
        r,cc=divmod(i,3); t=im.crop((cc*cw+10,r*ch+10,(cc+1)*cw-10,(r+1)*ch-10)); arr=np.asarray(t).copy()
        a=arr[...,3]>100; a=ndi.binary_opening(a,iterations=1)
        lab,n=ndi.label(ndi.binary_dilation(a,iterations=12)); sz=ndi.sum(a,lab,range(1,n+1)); k=1+int(np.argmax(sz))
        m=a&(lab==k)
        # make opaque: close holes inside pickets/pattern (vertical closing keeps gaps between pickets)
        ys,xs=np.where(m); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        mm=m[y0:y1,x0:x1]
        sub=arr[y0:y1,x0:x1].copy(); A=sub[...,3]
        solid=A>=230
        core=mm.copy()
        holes=ndi.binary_fill_holes(core)&~core
        lab2,n2=ndi.label(holes); sz2=ndi.sum(holes,lab2,range(1,n2+1)) if n2 else []
        dofill=(kind=='fence' or c=='white')
        for j,sz_ in enumerate(sz2,1):
            if not dofill: break
            if sz_<(900 if kind=='fence' else 2500): core|=(lab2==j)
        interior=ndi.binary_erosion(core,iterations=3)
        repl=interior&~solid if dofill else np.zeros_like(interior)
        FILLC={'red':(255,255,255),'blue':(255,255,255),'black':(255,255,255),'white':(255,255,255),'yellow':(252,226,110)}
        if c in FILLC and kind in ('fence','road','river','track','trail','wall','ladder','mast','building','stone') and c!='green':
            sub[repl,:3]=FILLC[c]
        else:
            idx=ndi.distance_transform_edt(~solid,return_distances=False,return_indices=True)
            nn=sub[...,:3][idx[0],idx[1]]; sub[repl,:3]=nn[repl]
        al=np.where(core,255,0).astype('uint8')
        edge=Image.fromarray(al).filter(ImageFilter.GaussianBlur(1.0))
        sub[...,3]=np.asarray(edge)
        out[c]=Image.fromarray(sub)
    if kind=='fence': fix_white_fence(out)
    return out
def fix_white_fence(objs):
    g=objs['green']; w=objs['white']; W,H=w.size
    g=g.resize((W,H),Image.LANCZOS); ga=np.asarray(g).astype(float)
    lum=ga[...,:3].mean(2)/max(1,np.percentile(ga[...,:3].mean(2)[ga[...,3]>250],70))
    shade=np.clip(lum*0.92,0.55,1.0)
    mask=ga[...,3]>128
    # picket column ranges from upper rows (above first rail)
    top=mask[int(H*0.05):int(H*0.2)].any(0); lab,n=ndi.label(top)
    img=np.zeros((H,W,3)); base=np.array([250,250,252.])
    img[:]=base*shade[...,None]
    dr=Image.fromarray(np.zeros((H,W),'uint8')); d=ImageDraw.Draw(dr)
    import math
    for i in range(1,n+1):
        xs=np.where(lab==i)[0]; x0,x1=xs.min(),xs.max(); cx=(x0+x1)/2; wd=x1-x0
        pts=[(cx+math.sin(y/(H*0.075)+i)*wd*0.18,y) for y in range(0,H,3)]
        d.line(pts,fill=255,width=max(4,int(wd*0.14)))
    wave=np.asarray(dr.filter(ImageFilter.GaussianBlur(1.2))).astype(float)/255
    wave=wave*np.asarray(Image.fromarray(((lab_mask:=np.zeros((H,W)))+1).astype('uint8')))*0+wave
    # restrict wave to picket columns (not rails visible between pickets)
    colmask=np.zeros(W,bool)
    for i in range(1,n+1): colmask[lab==i]=True
    wave=wave*colmask[None,:]
    blue=np.array([105,180,235.])*shade[...,None]
    img=img*(1-wave[...,None])+blue*wave[...,None]
    out=np.dstack([img,ga[...,3]]).astype('uint8'); objs['white']=Image.fromarray(out)
def outline(o,px,col):
    a=o.split()[3]; pad=px+4
    big=Image.new('L',(o.width+2*pad,o.height+2*pad),0); big.paste(a,(pad,pad))
    d=big.filter(ImageFilter.MaxFilter(2*px+1)).filter(ImageFilter.GaussianBlur(1.0))
    res=Image.new('RGBA',big.size,col+(0,)); res.putalpha(d)
    full=Image.new('RGBA',big.size,(0,0,0,0)); full.paste(o,(pad,pad)); res.alpha_composite(full); return res
def compose(objs,size=1024):
    s=min(size*FILL/max(o.size) for o in objs.values())
    res={}
    for c,o in objs.items():
        o=o.resize((max(1,round(o.width*s)),max(1,round(o.height*s))),Image.LANCZOS)
        if c=='white': o=outline(o,3,(105,115,135))
        cv=Image.new('RGB',(size,size),(242,242,242)); ox=(size-o.width)//2; oy=(size-o.height)//2
        # soft contact shadow from alpha silhouette, offset down
        al=o.split()[3]; sh=Image.new('L',(size,size),0); sh.paste(al.point(lambda v:v*0.28),(ox+int(o.width*0.02),oy+int(size*0.012)))
        sh=sh.filter(ImageFilter.GaussianBlur(10)); cv.paste((120,120,125),(0,0),sh)
        if c=='white':
            sh2=Image.new('L',(size,size),0); sh2.paste(al.point(lambda v:v*0.35),(ox,oy+6)); sh2=sh2.filter(ImageFilter.GaussianBlur(5)); cv.paste((110,115,130),(0,0),sh2)
        cv.paste(o,(ox,oy),o); res[c]=(cv,o.size)
    return res,s
if __name__=='__main__':
    d=json.load(open('work/sheet9.json'))['items']
    kinds=sys.argv[1:] or ['building','road','fence','river','track','mast','wall','ladder','trail','stone']
    for k in kinds:
        res,s=compose(extract(k))
        os.makedirs('work/g9/trn/tiles',exist_ok=True)
        for c,(cv,sz) in res.items(): cv.save(f'work/g9/trn/tiles/{k}-{c}.png')
        print(k,'zoom',round(s,3),{c:v[1] for c,v in res.items()})
    for i in range(1,10) if False else []: pass
    # write answers
    import re
    for n in range(1,11):
        it=d.get(f'G9-TRN-{n:03d}')
        if not it: continue
        q=int(it['Question picture'][1:-5])
        for L in 'ABCD':
            m=re.match(r'The (\w+) (\w+)',it[f'{L} answer text (English)']); c,k=m.group(1),m.group(2)
            if k in kinds:
                Image.open(f'work/g9/trn/tiles/{k}-{c}.png').save(f'output/grade 9/TRN/q{q}-{L.lower()}.webp','WEBP',quality=92)
