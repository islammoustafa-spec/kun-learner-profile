"""Credit-free: take an answer tile that has a card/plate behind a coloured object,
cut the object out by colour distance from the card colour and re-place it alone, centred by its bbox,
on flat #F2F2F2 with a very soft shadow. Same zoom across the 4 tiles of a question (scale from the largest object)."""
import sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
SATMIN=0
def obj_mask(im, bgcol, thr):
    a=np.asarray(im.convert('RGB')).astype(float)
    mx=a.max(2); mn=a.min(2); sat=(mx-mn)
    d=np.abs(a-np.array(bgcol,float)).sum(2)
    m=(d>thr)&(sat>SATMIN)
    m=ndi.binary_opening(m,iterations=2); m=ndi.binary_closing(np.pad(m,20),iterations=14)[20:-20,20:-20]; m=ndi.binary_fill_holes(m)
    lab,n=ndi.label(m)
    if n==0: return m
    sizes=ndi.sum(m,lab,range(1,n+1)); keep=[i+1 for i,s in enumerate(sizes) if s>0.04*sizes.max()]
    return np.isin(lab,keep)
def process(paths, outs, cardcol_fn, thr=70, inner=0.16, fill=0.55):
    objs=[]
    for p in paths:
        im=Image.open(p).convert('RGB'); W,H=im.size
        # restrict to the inside of the card (drop the card border): central window
        bgcol=cardcol_fn(im)
        a=np.asarray(im).astype(float)
        m=obj_mask(im,bgcol,thr)
        # cut away the card border/frame ring: keep only components not touching the outer ring band
        ring=np.zeros_like(m); b=int(W*inner); ring[:b]=ring[-b:]=True; ring[:,:b]=ring[:,-b:]=True
        lab,n=ndi.label(m)
        for i in range(1,n+1):
            comp=lab==i
            if (comp&ring).sum()>0.25*comp.sum(): m[comp]=False
        m=ndi.binary_fill_holes(m)
        ys,xs=np.where(m)
        if len(ys)==0: objs.append(None); continue
        y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        alpha=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))
        o=im.copy(); o.putalpha(alpha); objs.append(o.crop((x0,y0,x1,y1)))
    mx=max(max(o.size) for o in objs if o); s=1024*fill/mx
    for o,out in zip(objs,outs):
        if o is None: continue
        o=o.resize((max(1,int(o.width*s)),max(1,int(o.height*s))),Image.LANCZOS)
        cv=Image.new('RGB',(1024,1024),(242,242,242)); ox=(1024-o.width)//2; oy=(1024-o.height)//2
        sh=Image.new('L',(1024,1024),0); d=ImageDraw.Draw(sh); d.ellipse((ox+o.width*0.1,oy+o.height-o.height*0.04,ox+o.width*0.9,oy+o.height+o.height*0.05),fill=60)
        sh=sh.filter(ImageFilter.GaussianBlur(14)); cv.paste((150,150,150),(0,0),sh); cv.paste(o,(ox,oy),o)
        cv.save(out,'WEBP',quality=92)
def corner_col(im):
    a=np.asarray(im.convert('RGB')).astype(float); W,H=im.size
    # sample inside the card near the inner corners
    pts=[a[int(H*.2):int(H*.24),int(W*.2):int(W*.24)],a[int(H*.2):int(H*.24),int(W*.76):int(W*.8)],a[int(H*.76):int(H*.8),int(W*.2):int(W*.24)],a[int(H*.76):int(H*.8),int(W*.76):int(W*.8)]]
    return np.median(np.concatenate([p.reshape(-1,3) for p in pts]),axis=0)
if __name__=='__main__':
    fam,q=sys.argv[1],sys.argv[2]; globals()["SATMIN"]=int(sys.argv[3]) if len(sys.argv)>3 else 0
    SATMIN=int(sys.argv[3]) if len(sys.argv)>3 else 0
    D=f'/home/user/kun-learner-profile/output/grade 3/{fam}'
    ps=[f'{D}/{q}-{l}.webp' for l in 'abcd']
    process(ps,[f'/tmp/ex_{q}-{l}.webp' for l in 'abcd'],corner_col)
