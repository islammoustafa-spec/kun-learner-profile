import sys,numpy as np
from PIL import Image,ImageFilter
from scipy import ndimage as ndi
def fitbg(a,excl):
    H,W,_=a.shape; ys,xs=np.mgrid[0:H,0:W]; x=xs/W-.5; y=ys/H-.5
    B=np.stack([np.ones_like(x),x,y,x*x,x*y,y*y],-1)
    ok=~excl; ok[::1,:]&=True
    idx=np.where(ok.ravel())[0][::7]
    A=B.reshape(-1,6)[idx]; bg=np.zeros_like(a)
    for c in range(3):
        co=np.linalg.lstsq(A,a[...,c].ravel()[idx],rcond=None)[0]; bg[...,c]=B@co
    return bg
def objmask(t,dbg=None):
    a=np.asarray(t).astype(float)
    # initial rough exclusion: far from border median
    med=np.median(np.concatenate([a[:16].reshape(-1,3),a[:,:16].reshape(-1,3),a[-16:].reshape(-1,3),a[:,-16:].reshape(-1,3)]),0)
    ex=np.abs(a-med).sum(2)>40; ex=ndi.binary_dilation(ex,iterations=25)
    bg=fitbg(a,ex)
    r=a/np.maximum(bg,1); L=r.mean(2); d=np.abs(r-L[...,None]).max(2)
    m=(d>0.07)|(L<0.50)
    m=ndi.binary_opening(m,iterations=1); m=ndi.binary_closing(m,iterations=3); m=ndi.binary_fill_holes(m)
    lab,n=ndi.label(m)
    if n==0: raise SystemExit('empty')
    sz=ndi.sum(m,lab,range(1,n+1)); keep=[i+1 for i,s in enumerate(sz) if s>=0.04*sz.max()]
    m=np.isin(lab,keep); m=ndi.binary_fill_holes(m)
    return m,bg
def run(grid,outdir,q,letters,fill=0.55):
    im=Image.open(grid).convert('RGB'); W=im.size[0]; h=W//2; objs=[]
    for i,L in enumerate(letters):
        r,c=divmod(i,2); t=im.crop((c*h+10,r*h+10,(c+1)*h-10,(r+1)*h-10))
        m,bg=objmask(t)
        ys,xs=np.where(m); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        # fringe: replace edge pixels by erosion
        me=ndi.binary_erosion(m,iterations=1)
        al=Image.fromarray((me*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.0))
        o=t.copy(); o.putalpha(al); objs.append((L,o.crop((x0,y0,x1,y1)))); print(q,L,x1-x0,y1-y0)
    mx=max(max(o.size) for _,o in objs); s=fill*1024/mx
    import os; os.makedirs(outdir,exist_ok=True)
    for L,o in objs:
        o=o.resize((max(1,round(o.width*s)),max(1,round(o.height*s))),Image.LANCZOS)
        cv=Image.new('RGB',(1024,1024),(242,242,242)); ox=(1024-o.width)//2; oy=(1024-o.height)//2
        sh=Image.new('L',(1024,1024),0); w=int(o.width*.8); 
        from PIL import ImageDraw
        ImageDraw.Draw(sh).ellipse((512-w//2,oy+o.height-10,512+w//2,oy+o.height+18),fill=60)
        sh=sh.filter(ImageFilter.GaussianBlur(14)); cv.paste((140,140,140),(0,0),sh); cv.paste(o,(ox,oy),o)
        cv.save(f'{outdir}/{q}-{L}.webp','WEBP',quality=92)
if __name__=='__main__': run(sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4])
