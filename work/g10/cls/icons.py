import numpy as np, os
from PIL import Image, ImageFilter
R='/home/user/kun-learner-profile/work/raw/g10cls_'
OUT='/home/user/kun-learner-profile/work/g10/cls/icons/'
names={1:['tiger','lion','oak','maple'],2:['birch','penguin','cactus','aloe'],3:['bat','fox','rabbit','fish'],4:['canoe','kayak','lemon','orange'],5:['banana','foal','bighorse','trumpet'],6:['flute','pigeon','parrot','guitar']}
for g,ns in names.items():
    im=Image.open(R+f'ic{g}_nb.png').convert('RGBA'); h=im.size[0]//2
    for i,n in enumerate(ns):
        r,c=divmod(i,2); t=im.crop((c*h,r*h,(c+1)*h,(r+1)*h))
        a=np.asarray(t.split()[3]); m=a>40
        from scipy import ndimage as ndi
        lab,k=ndi.label(ndi.binary_dilation(m,iterations=6)); s=ndi.sum(m,lab,range(1,k+1))
        keep=np.isin(lab,[j+1 for j in range(k) if s[j]>0.05*s.max()])&(a>0)
        al=Image.fromarray((np.where(keep,a,0)).astype('uint8'))
        t.putalpha(al); t=t.crop(t.getbbox()); t.save(OUT+n+'.png'); print(n,t.size)
