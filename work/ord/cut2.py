import sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
def cut2(grid,outdir,q,letters):
    im=Image.open(grid).convert('RGB'); W,H=im.size; h=W//2
    for i,L in enumerate(letters):
        r,c=divmod(i,2)
        t=im.crop((c*h+8,r*h+8,(c+1)*h-8,(r+1)*h-8)); a=np.asarray(t).astype(float)
        bg=np.median(np.concatenate([a[:15].reshape(-1,3),a[:,:15].reshape(-1,3)]),axis=0)
        m=np.abs(a-bg).sum(2)>150
        m=ndi.binary_opening(m,iterations=2); m=ndi.binary_closing(m,iterations=6); m=ndi.binary_fill_holes(m)
        lab,n=ndi.label(m); sz=ndi.sum(m,lab,range(1,n+1)); keep=[k+1 for k,s in enumerate(sz) if s>0.1*sz.max()]
        m=np.isin(lab,keep)
        ys,xs=np.where(m); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        al=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))
        obj=t.copy(); obj.putalpha(al); obj=obj.crop((x0,y0,x1,y1))
        s=min(1.6,860/max(obj.size)); obj=obj.resize((int(obj.width*s),int(obj.height*s)),Image.LANCZOS)
        cv=Image.new('RGB',(1024,1024),(242,242,242)); ox=(1024-obj.width)//2; oy=(1024-obj.height)//2
        sh=Image.new('L',(1024,1024),0); ImageDraw.Draw(sh).rectangle((ox+6,oy+10,ox+obj.width+6,oy+obj.height+10),fill=60); sh=sh.filter(ImageFilter.GaussianBlur(12))
        cv.paste((150,150,150),(0,0),sh); cv.paste(obj,(ox,oy),obj)
        cv.save(f'{outdir}/{q}-{L}.webp','WEBP',quality=92); print(L,obj.size)
if __name__=='__main__': cut2(*sys.argv[1:5])
