import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
D='output/grade 3/SER/'
objs=[]
for l in 'abcd':
    im=Image.open(f'{D}q8-{l}.webp').convert('RGB'); a=np.asarray(im).astype(float)
    sat=a.max(2)-a.min(2); m=(sat>70)&(a[...,0]>a[...,1]+40)
    m=ndi.binary_closing(m,iterations=2); m=ndi.binary_dilation(m,iterations=2)
    ys,xs=np.where(m); 
    al=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1))
    o=im.copy(); o.putalpha(al); objs.append((l,o.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))))
# common scale: max extent -> 55% of 1024
mx=max(max(o.size) for _,o in objs); s=0.55*1024/mx
for l,o in objs:
    Image.open(f'{D}q8-{l}.webp').save(f'work/g3/ser_old/q8-{l}.webp')
    o=o.resize((round(o.width*s),round(o.height*s)),Image.LANCZOS)
    c=Image.new('RGB',(1024,1024),(242,242,242))
    x=(1024-o.width)//2;y=(1024-o.height)//2
    sh=Image.new('L',(1024,1024),0); sh.paste(o.split()[3].point(lambda v:int(v*0.25)),(x+6,y+14))
    sh=sh.filter(ImageFilter.GaussianBlur(14))
    c.paste(Image.new('RGB',(1024,1024),(120,120,120)),mask=sh.point(lambda v:int(v*0.6)))
    c.paste(o,(x,y),o); c.save(f'{D}q8-{l}.webp','WEBP',quality=92)
