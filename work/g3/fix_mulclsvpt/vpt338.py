from PIL import Image
import numpy as np, shutil, os
P='output/grade 3/VPT/'; B='work/g3/fix_mulclsvpt/vptbak/'
Z={'a':1.18,'b':1.18,'c':1.18,'d':1.18*1.35}
for L,z in Z.items():
    n=f'q338-{L}'
    if not os.path.exists(B+n+'.webp'): shutil.copy(P+n+'.webp',B+n+'.webp')
    im=Image.open(B+n+'.webp').convert('RGB'); a=np.asarray(im).astype(int)
    m=np.abs(a-242).max(2)>5; ys,xs=np.where(m)
    # object-only bbox for centring (strong pixels)
    ms=np.abs(a-242).max(2)>30; ys2,xs2=np.where(ms)
    box=(xs.min(),ys.min(),xs.max()+1,ys.max()+1); o=im.crop(box)
    cx=((xs2.min()+xs2.max())/2-box[0]); cy=((ys2.min()+ys2.max())/2-box[1])
    o=o.resize((int(o.width*z),int(o.height*z)),Image.LANCZOS); cx*=z; cy*=z
    c=Image.new('RGB',(1024,1024),(242,242,242)); c.paste(o,(int(512-cx),int(512-cy)))
    print(L,o.size); c.save(P+n+'.webp','WEBP',quality=92)
