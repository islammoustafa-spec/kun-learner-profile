import glob,shutil,os,numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
os.makedirs('work/g3/odd_old2',exist_ok=True)
for p in sorted(glob.glob('output/grade 3/ODD/q*-?.webp')):
    im=Image.open(p).convert('RGB'); a=np.asarray(im).astype(float)
    r,g,b=a[...,0],a[...,1],a[...,2]; lum=a.mean(2)
    tan=(g/np.maximum(r,1)>0.62)&(r-b>=8)&(r-b<=55)&(lum>95)&(lum<182)&(r>=g)&(g>=b)
    bgl=(np.abs(a-242).sum(2)<=10)
    # grow from background through tan pixels
    seed=ndi.binary_dilation(bgl,iterations=3)&tan
    lab,n=ndi.label(tan)
    ids=np.unique(lab[seed]); ids=ids[ids>0]
    t=np.isin(lab,ids)
    t=ndi.binary_opening(t,iterations=2)
    if t.sum()<200: continue
    t=ndi.binary_dilation(t,iterations=2)&(lum>90)
    shutil.copy(p,'work/g3/odd_old2/'+os.path.basename(p))
    al=Image.fromarray((t*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))
    A=np.asarray(al).astype(float)[...,None]/255
    o=a*(1-A)+242*A
    Image.fromarray(o.astype('uint8')).save(p,'WEBP',quality=92)
    print(p,int(t.sum()))
