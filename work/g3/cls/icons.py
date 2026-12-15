import numpy as np, os
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
R='/home/user/kun-learner-profile/work/raw/cls/'
OUT='/home/user/kun-learner-profile/work/g3/cls/icons/'
os.makedirs(OUT,exist_ok=True)
names={1:['teddy','car','shirt','hat'],2:['carrot','potato','chair','table'],3:['pencil','ruler','cup','plate'],4:['pillow','sandal','boot','button'],5:['lemon','orange','scale','apple'],6:['banana','pencil2','cup2','button2']}
for g,ns in names.items():
    im=Image.open(R+f'ic{g}.png').convert('RGB'); h=im.size[0]//2
    for i,n in enumerate(ns):
        r,c=divmod(i,2)
        t=im.crop((c*h,r*h,(c+1)*h,(r+1)*h)); a=np.asarray(t).astype(float)
        H,W=a.shape[:2]; yy,xx=np.mgrid[0:H,0:W]
        bm=np.zeros((H,W),bool); bm[:30]=bm[-30:]=True; bm[:,:30]=bm[:,-30:]=True
        A=np.stack([xx[bm],yy[bm],np.ones(bm.sum())],1); bg=np.zeros_like(a)
        for k in range(3):
            co=np.linalg.lstsq(A,a[...,k][bm],rcond=None)[0]; bg[...,k]=co[0]*xx+co[1]*yy+co[2]
        d=ndi.gaussian_filter(np.abs(a-bg).sum(2),1.2)
        m=d>{'plate':16,'chair':55,'table':55,'shirt':30}.get(n,22)
        if n in('chair','table','scale'):
            sat=a.max(2)-a.min(2); m=m&((sat>40)|(a.mean(2)<110)); m=ndi.binary_opening(m,iterations=1)
            lab,k=ndi.label(ndi.binary_dilation(m,iterations=5)); s=ndi.sum(m,lab,range(1,k+1)); m=m&np.isin(lab,[j+1 for j in range(k) if s[j]>0.04*s.max()])
        else:
            m=ndi.binary_opening(m,iterations=2); m=ndi.binary_closing(m,iterations=3); m=ndi.binary_fill_holes(m)
        lab,k=ndi.label(m); s=ndi.sum(m,lab,range(1,k+1)); keep=[j+1 for j in range(k) if s[j]>0.03*s.max()]
        m=np.isin(lab,keep)
        al=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))
        o=t.convert('RGBA'); o.putalpha(al); o=o.crop(o.getbbox()); o.save(OUT+n+'.png'); print(n,o.size)
