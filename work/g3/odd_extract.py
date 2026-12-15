"""Credit-free: ODD answer tiles -> object alone on flat #F2F2F2 (cards removed)."""
import sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
FILL=0.58
SPECIAL_SAT=False
def interior(a):
    r,g,b=a[...,0],a[...,1],a[...,2]
    ind=(b>r+8)&(r<120)&(g<120)&(b<170)   # dark indigo
    lab,n=ndi.label(ind)
    if n==0: return None
    sz=ndi.sum(ind,lab,range(1,n+1)); big=lab==(1+int(np.argmax(sz)))
    inner=ndi.binary_fill_holes(ndi.binary_closing(big,iterations=3))&~ndi.binary_dilation(big,iterations=6)
    return inner
def extract(path,fallback=None):
    im=Image.open(path).convert('RGB'); a=np.asarray(im).astype(float)
    inn=interior(a)
    if inn is not None: inn=ndi.binary_erosion(inn,iterations=10)
    if inn is None or inn.sum()<20000: inn=fallback
    vals=a[inn]
    # card colour = median of border-adjacent interior pixels
    ringm=inn&~ndi.binary_erosion(inn,iterations=30)
    px=a[ringm] if ringm.sum()>2000 else a[inn]; q=(px//12).astype(int); key=q[:,0]*10000+q[:,1]*100+q[:,2]
    vals_,cnt=np.unique(key,return_counts=True); k=vals_[np.argmax(cnt)]
    card=px[key==k].mean(axis=0)
    d=np.abs(a-card).sum(2)
    ratio=a/np.maximum(card,1)
    lum=ratio.mean(2); spread=ratio.max(2)-ratio.min(2)
    shadow=(lum>0.72)&(lum<0.985)&(spread<0.05)
    m=(d>80)&inn&~shadow
    if SPECIAL_SAT: m=((a.max(2)-a.min(2))>110)&inn
    m=ndi.binary_opening(m,iterations=2); m=ndi.binary_closing(m,iterations=4); m=ndi.binary_fill_holes(m)
    lab,n=ndi.label(m)
    if n==0: return None
    sz=ndi.sum(m,lab,range(1,n+1)); keep=[i+1 for i,s in enumerate(sz) if s>0.02*sz.max()]
    m=np.isin(lab,keep)
    ys,xs=np.where(m); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
    al=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.0))
    o=im.copy(); o.putalpha(al); return o.crop((x0,y0,x1,y1))
def run(q,out_dir,src_dir):
    ins=[]
    for l in 'abcd':
        a=np.asarray(Image.open(f'{src_dir}/q{q}-{l}.webp').convert('RGB')).astype(float)
        i=interior(a); 
        if i is not None: i=ndi.binary_erosion(i,iterations=10)
        ins.append(i if i is not None and i.sum()>20000 else None)
    good=[i for i in ins if i is not None]; fb=good[0] if good else None
    objs=[extract(f'{src_dir}/q{q}-{l}.webp',fb) for l in 'abcd']
    mx=max(max(o.size) for o in objs if o); s=1024*FILL/mx
    for l,o in zip('abcd',objs):
        o=o.resize((max(1,int(o.width*s)),max(1,int(o.height*s))),Image.LANCZOS)
        cv=Image.new('RGB',(1024,1024),(242,242,242)); ox=(1024-o.width)//2; oy=(1024-o.height)//2
        sh=Image.new('L',(1024,1024),0); d=ImageDraw.Draw(sh)
        d.ellipse((ox+o.width*0.12,oy+o.height-o.height*0.03,ox+o.width*0.88,oy+o.height+o.height*0.06),fill=55)
        sh=sh.filter(ImageFilter.GaussianBlur(14)); cv.paste((150,150,150),(0,0),sh); cv.paste(o,(ox,oy),o)
        cv.save(f'{out_dir}/q{q}-{l}.webp','WEBP',quality=92)
if __name__=='__main__':
    import os
    src='/home/user/kun-learner-profile/output/grade 3/ODD'; out='/tmp/oddnew'; os.makedirs(out,exist_ok=True)
    for q in range(21,31):
        SPECIAL_SAT=(q==30)
        run(q,out,src)
