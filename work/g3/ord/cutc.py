import sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
def bbox(a,bg):
    chroma=a.max(2)-a.min(2)
    m1=chroma>50; m1=ndi.binary_opening(m1,iterations=2); m1=ndi.binary_closing(m1,iterations=20); m1=ndi.binary_fill_holes(m1)
    lab,n=ndi.label(m1); s=ndi.sum(m1,lab,range(1,n+1)); m1=lab==(1+int(np.argmax(s)))
    yy,xx=np.where(m1); box=np.zeros_like(m1); box[:yy.max()+1,xx.min():xx.max()+1]=True
    m0=np.abs(a-bg).sum(2)>30; m0=ndi.binary_closing(m0,iterations=4); m0=ndi.binary_fill_holes(m0)
    m=m1|(m0&box&ndi.binary_dilation(m1,iterations=90)); m=ndi.binary_opening(m,iterations=3)
    ys,xs=np.where(m); return xs.min(),ys.min(),xs.max()+1,ys.max()+1
def cut(grid,out,q,letters='abcd',target=640):
    im=Image.open(grid).convert('RGB'); h=im.size[0]//2; T=[]
    for i,L in enumerate(letters):
        r,c=divmod(i,2); t=im.crop((c*h+6,r*h+6,(c+1)*h-6,(r+1)*h-6)); a=np.asarray(t).astype(float)
        edge=np.concatenate([a[:15].reshape(-1,3),a[:,:15].reshape(-1,3),a[-15:].reshape(-1,3),a[:,-15:].reshape(-1,3)])
        bg=np.median(edge,axis=0); x0,y0,x1,y1=bbox(a,bg)
        obj=np.zeros(a.shape[:2],bool); obj[max(0,y0-25):y1+90,max(0,x0-25):x1+25]=True
        idx=ndi.distance_transform_edt(obj,return_distances=False,return_indices=True); filled=a[idx[0],idx[1]]
        est=np.stack([ndi.gaussian_filter(filled[...,c],50) for c in range(3)],2)
        a2=np.clip(a*np.clip(242/est,0.9,1.1),0,255); t2=Image.fromarray(a2.astype('uint8')); T.append((L,t2,(x0,y0,x1,y1)))
    k=target/max(max(b[2]-b[0],(b[3]-b[1])*1.3) for _,_,b in T)
    for L,t2,(x0,y0,x1,y1) in T:
        s=t2.resize((int(t2.width*k),int(t2.height*k)),Image.LANCZOS)
        cx,cy=(x0+x1)/2*k,(y0+y1)/2*k
        mk=Image.new('L',s.size,0); mk.paste(255,(int(x0*k-60),int(y0*k-60),int(x1*k+60),int(y1*k+100))); mk=mk.filter(ImageFilter.GaussianBlur(30))
        cv=Image.new('RGB',(1024,1024),(242,242,242)); cv.paste(s,(int(512-cx),int(512-cy)),mk)
        cv.save(f'{out}/{q}-{L}.webp','WEBP',quality=92); print(q,L,int((x1-x0)*k),int((y1-y0)*k))
if __name__=='__main__': cut(sys.argv[1],sys.argv[2],sys.argv[3])
