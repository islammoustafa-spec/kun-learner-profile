import sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
def body(a):
    chroma=a.max(2)-a.min(2)
    m1=chroma>50; m1=ndi.binary_opening(m1,iterations=2); m1=ndi.binary_closing(m1,iterations=20); m1=ndi.binary_fill_holes(m1)
    lab,n=ndi.label(m1); s=ndi.sum(m1,lab,range(1,n+1)); return lab==(1+int(np.argmax(s)))
def estbg(a,m):
    yy,xx=np.where(m); obj=np.zeros(m.shape,bool); obj[max(0,yy.min()-60):yy.max()+90,max(0,xx.min()-30):xx.max()+30]=True
    idx=ndi.distance_transform_edt(obj,return_distances=False,return_indices=True); f=a[idx[0],idx[1]]
    return np.stack([ndi.gaussian_filter(f[...,c],50) for c in range(3)],2)
def bbox(a,est,m1):
    d=np.abs(a-est).sum(2)>28; d=ndi.binary_closing(d,iterations=4); d=ndi.binary_fill_holes(d)
    yy,xx=np.where(m1); box=np.zeros_like(m1); box[max(0,yy.min()-130):yy.max()+1,xx.min():xx.max()+1]=True
    m=m1|(d&box&ndi.binary_dilation(m1,iterations=150)); m=ndi.binary_opening(m,iterations=3)
    m=ndi.binary_fill_holes(m); ys,xs=np.where(m); return (xs.min(),ys.min(),xs.max()+1,ys.max()+1),m
def cut(grid,out,q,letters='abcd',target=640):
    im=Image.open(grid).convert('RGB'); h=im.size[0]//2; T=[]
    for i,L in enumerate(letters):
        r,c=divmod(i,2); t=im.crop((c*h+6,r*h+6,(c+1)*h-6,(r+1)*h-6)); a=np.asarray(t).astype(float)
        edge=np.concatenate([a[:15].reshape(-1,3),a[:,:15].reshape(-1,3),a[-15:].reshape(-1,3),a[:,-15:].reshape(-1,3)])
        m1=body(a); est=estbg(a,m1); (x0,y0,x1,y1),mm=bbox(a,est,m1)
        a2=np.clip(a*np.clip(242/est,0.9,1.1),0,255); t2=Image.fromarray(a2.astype('uint8'))
        T.append((L,t2,(x0,y0,x1,y1),mm))
    k=target/max(max(b[2]-b[0],(b[3]-b[1])*1.3) for _,_,b,_ in T)
    for L,t2,(x0,y0,x1,y1),mm in T:
        al=Image.fromarray((ndi.binary_erosion(mm,iterations=1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.3))
        o=t2.copy(); o.putalpha(al); o=o.crop((x0,y0,x1,y1)); o=o.resize((int(o.width*k),int(o.height*k)),Image.LANCZOS)
        cv=Image.new('RGB',(1024,1024),(242,242,242)); ox=(1024-o.width)//2; oy=(1024-o.height)//2
        sh=Image.new('L',(1024,1024),0); ImageDraw.Draw(sh).ellipse((ox+o.width*.08,oy+o.height-o.height*.07,ox+o.width*.92,oy+o.height+o.height*.05),fill=70)
        sh=sh.filter(ImageFilter.GaussianBlur(14)); cv.paste((140,140,150),(0,0),sh); cv.paste(o,(ox,oy),o)
        cv.save(f'{out}/{q}-{L}.webp','WEBP',quality=92); print(q,L,o.size)
if __name__=='__main__': cut(sys.argv[1],sys.argv[2],sys.argv[3])
