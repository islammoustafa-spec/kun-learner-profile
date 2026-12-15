import sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
def cut(grid,out,q,letters='abcd',target=660):
    im=Image.open(grid).convert('RGB'); h=im.size[0]//2; objs=[]
    for i,L in enumerate(letters):
        r,c=divmod(i,2); t=im.crop((c*h+10,r*h+10,(c+1)*h-10,(r+1)*h-10)); a=np.asarray(t).astype(int)
        chroma=a.max(2)-a.min(2); bg=np.median(np.concatenate([a[:20].reshape(-1,3),a[:,:20].reshape(-1,3)]),axis=0)
        m0=np.abs(a-bg).sum(2)>45; m1=chroma>50
        m1=ndi.binary_opening(m1,iterations=2); m1=ndi.binary_closing(m1,iterations=20); m1=ndi.binary_fill_holes(m1)
        yy,xx=np.where(m1); box=np.zeros_like(m1); box[:yy.max()+1,xx.min():xx.max()+1]=True
        m0=np.abs(a-bg).sum(2)>30; m0=ndi.binary_closing(m0,iterations=4); m0=ndi.binary_fill_holes(m0)
        m=m1|(m0&box&ndi.binary_dilation(m1,iterations=90)); m=ndi.binary_opening(m,iterations=3); m=ndi.binary_fill_holes(m)
        from scipy.spatial import ConvexHull
        pts=np.argwhere(m)[:,::-1]; hv=pts[ConvexHull(pts).vertices]
        mi=Image.new('L',m.shape[::-1],0); ImageDraw.Draw(mi).polygon([tuple(map(int,v)) for v in hv],fill=255); m=np.asarray(mi)>0; ring=ndi.binary_dilation(m,iterations=60)&~ndi.binary_dilation(m,iterations=15)&~m0; g=242/np.median(a[ring].reshape(-1,3),axis=0); a2=np.clip(a*g,0,255).astype('uint8'); t=Image.fromarray(a2)
        lab,n=ndi.label(m); s=ndi.sum(m,lab,range(1,n+1)); m=lab==(1+int(np.argmax(s)))
        ys,xs=np.where(m); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        al=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))
        o=t.copy(); o.putalpha(al); objs.append(o.crop((x0,y0,x1,y1)))
    k=target/max(o.width for o in objs)
    k=min(k,target/max(o.height for o in objs)*1.15)
    for L,o in zip(letters,objs):
        o=o.resize((int(o.width*k),int(o.height*k)),Image.LANCZOS)
        cv=Image.new('RGB',(1024,1024),(242,242,242)); ox=(1024-o.width)//2; oy=(1024-o.height)//2
        sh=Image.new('L',(1024,1024),0); ImageDraw.Draw(sh).ellipse((ox+o.width*.1,oy+o.height-o.height*.06,ox+o.width*.92,oy+o.height+o.height*.06),fill=80)
        sh=sh.filter(ImageFilter.GaussianBlur(14)); cv.paste((140,140,150),(0,0),sh); cv.paste(o,(ox,oy),o)
        cv.save(f'{out}/{q}-{L}.webp','WEBP',quality=92); print(q,L,o.size)
if __name__=='__main__': cut(sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4] if len(sys.argv)>4 else 'abcd')
