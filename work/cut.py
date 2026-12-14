import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
def cut(grid,out,names):
    im=Image.open(grid).convert('RGB'); W,H=im.size; h=W//2
    for i,nm in enumerate(names):
        r,c=divmod(i,2)
        t=im.crop((c*h+8,r*h+8,(c+1)*h-8,(r+1)*h-8)); a=np.asarray(t).astype(float)
        bg=np.median(np.concatenate([a[:20].reshape(-1,3),a[:,:20].reshape(-1,3)]),axis=0)
        d=np.abs(a-bg).sum(2); m=d>45
        m=ndi.binary_opening(m,iterations=2); m=ndi.binary_fill_holes(m)
        lab,n=ndi.label(m); sizes=ndi.sum(m,lab,range(1,n+1)); k=1+int(np.argmax(sizes)); m=lab==k
        # drop thin shadow: keep rows/cols where object is dense -> trim by erosion-then-dilate
        cs=m.sum(0); rs=m.sum(1)
        cols=np.where(cs>0.5*cs.max())[0]; m2=m[:,cols.min():cols.max()+1]; rs=m2.sum(1); rows=np.where(rs>0.3*m2.shape[1])[0]
        box=np.zeros_like(m); box[rows.min():rows.max()+1, cols.min():cols.max()+1]=True
        m=m&box; m=ndi.binary_opening(m,iterations=4); m=ndi.binary_fill_holes(m)
        ys,xs=np.where(m); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        alpha=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.5))
        obj=t.copy(); obj.putalpha(alpha); obj=obj.crop((x0,y0,x1,y1))
        canvas=Image.new('RGB',(1024,1024),(242,242,242))
        # soft contact shadow
        sh=Image.new('L',(1024,1024),0); ox=(1024-obj.width)//2; oy=(1024-obj.height)//2
        shadow=Image.new('L',(obj.width,28),0)
        from PIL import ImageDraw
        ImageDraw.Draw(shadow).ellipse((0,0,obj.width,28),fill=70)
        sh.paste(shadow,(ox,oy+obj.height-14)); sh=sh.filter(ImageFilter.GaussianBlur(10))
        canvas.paste((150,150,150),(0,0),sh)
        canvas.paste(obj,(ox,oy),obj)
        canvas.save(f'{out}/{nm}.webp','WEBP',quality=92); print(nm,obj.size)
cut('work/raw/g1.png','output/grade 2/SER',['q1-a','q1-b','q1-c'])
cut('work/raw/g2.png','output/grade 2/SER',['q2-a','q2-b','q2-c'])
