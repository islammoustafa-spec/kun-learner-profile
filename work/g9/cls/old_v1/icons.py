import numpy as np, os
from PIL import Image, ImageFilter
R='/home/user/kun-learner-profile/work/raw/g9cls_'
OUT='/home/user/kun-learner-profile/work/g9/cls/icons/'
names={1:['ant','beetle','hexnut','sqnut'],2:['croc','snake','seagull','pelican'],3:['camel','horse','goat','cow'],4:['lizard','frog','owl','solar'],5:['turbw','pen','pencil','nail'],6:['coil','cube','triprism','hexprism'],7:['sphere','cone','cuboid','turbine']}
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
