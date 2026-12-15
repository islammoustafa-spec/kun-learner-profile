from PIL import Image, ImageFilter
import numpy as np
from scipy import ndimage as ndi
P='output/grade 3/VPT/'
import shutil,os
os.makedirs('work/g3/fix_mulclsvpt/vptbak',exist_ok=True)
for n in ('q333-a','q333-c'):
    if not os.path.exists(f'work/g3/fix_mulclsvpt/vptbak/{n}.webp'): shutil.copy(P+n+'.webp','work/g3/fix_mulclsvpt/vptbak/'+n+'.webp')
a=Image.open('work/g3/fix_mulclsvpt/vptbak/q333-a.webp').convert('RGB'); d=Image.open(P+'q333-d.webp').convert('RGB')
SEAM_A=466; X0,X1=235,664; F=0.46; FAR=0.92
# d strip
da=np.asarray(d).astype(int); sat=da.max(2)-da.min(2)
m=ndi.binary_fill_holes(ndi.binary_opening(sat>55,iterations=2))
ys,xs=np.where(m[:,X0:X1]); y0,y1=ys.min(),ys.max()+1
strip=d.crop((X0,y0-6,X1,y1+6)); sm=Image.fromarray((m[y0-6:y1+6,X0:X1]*255).astype('uint8')).filter(ImageFilter.GaussianBlur(0.8))
sw,sh=strip.size
tw=int(sw*F); th=int(sh*1.02)
# perspective: left (far) edge shorter
def persp(im,mode):
    W,H=im.size; dy=(1-FAR)/2*H
    # output quad -> source: we map output rect to source (inverse): use QUAD on output size
    return im.transform((tw,th),Image.QUAD,(0,-0,0,0,0,0,0,0)) if False else None
def squeeze(im,resample):
    # resize then apply vertical taper: far(left) edge scaled FAR
    r=im.resize((tw,th),resample); arr=np.asarray(r); out=np.zeros_like(arr)
    for x in range(tw):
        s=FAR+(1-FAR)*x/(tw-1); h=max(2,int(th*s)); col=Image.fromarray(arr[:,x:x+1]).resize((1,h),resample)
        o=(th-h)//2; out[o:o+h,x:x+1]=np.asarray(col)
    return Image.fromarray(out)
st=squeeze(strip,Image.LANCZOS); smk=squeeze(sm.convert('L'),Image.LANCZOS)
res=a.copy()
# erase old left strip (cols < SEAM_A) of a's object -> bg grey (keep shadow rows below)
ra=np.asarray(res).astype(int); sata=ra.max(2)-ra.min(2)
ma=sata>40; ya,xa=np.where(ma); ya0,ya1=ya.min(),ya.max()
arr=np.asarray(res).copy()
reg=(slice(ya0-25,ya1+40),slice(330,SEAM_A-1))
arr[reg]=242
res=Image.fromarray(arr)
# vertical align: bottoms equal to a's object bottom
top=ya0+(ya1-ya0+1-th)//2+0
res.paste(st,(SEAM_A-tw,top),smk)
# recentre by object bbox
ra=np.asarray(res).astype(int); sat2=ra.max(2)-ra.min(2); ys,xs=np.where(sat2>40)
cx=(xs.min()+xs.max())//2; cy=(ys.min()+ys.max())//2
c=Image.new('RGB',(1024,1024),(242,242,242)); c.paste(res,(512-cx,512-cy)); 
c.save('work/g3/fix_mulclsvpt/v/a333_new.png')
c.save(P+'q333-a.webp','WEBP',quality=92)
c.transpose(Image.FLIP_LEFT_RIGHT).save(P+'q333-c.webp','WEBP',quality=92)
