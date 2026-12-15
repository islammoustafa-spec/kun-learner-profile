import sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
def cut(grid,out,q,target=640):
    im=Image.open(grid).convert('RGBA'); W=im.size[0]; h=W//2; O=[]
    for i in range(4):
        r,c=divmod(i,2); t=im.crop((c*h,r*h,(c+1)*h,(r+1)*h)); al=np.asarray(t)[...,3]>40
        lab,n=ndi.label(ndi.binary_closing(al,iterations=6)); s=ndi.sum(al,lab,range(1,n+1)); m=lab==(1+int(np.argmax(s)))
        ys,xs=np.where(m); bb=(xs.min(),ys.min(),xs.max()+1,ys.max()+1); O.append((t.crop(bb),m[bb[1]:bb[3],bb[0]:bb[2]]))
    k=target/max(max(o.width,o.height*1.25) for o,_ in O)
    for L,(o,m) in zip('abcd',O):
        o=o.resize((int(o.width*k),int(o.height*k)),Image.LANCZOS)
        cv=Image.new('RGB',(1024,1024),(242,242,242)); ox=(1024-o.width)//2; oy=(1024-o.height)//2
        sh=Image.new('L',(1024,1024),0); ImageDraw.Draw(sh).ellipse((ox+o.width*.08,oy+o.height-o.height*.07,ox+o.width*.92,oy+o.height+o.height*.05),fill=60)
        sh=sh.filter(ImageFilter.GaussianBlur(14)); cv.paste((140,140,150),(0,0),sh); cv.paste(o,(ox,oy),o)
        cv.save(f'{out}/{q}-{L}.webp','WEBP',quality=92); print(q,L,o.size)
if __name__=='__main__': cut(sys.argv[1],sys.argv[2],sys.argv[3])
