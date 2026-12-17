import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g9/mag')
from zones import *
R='/home/user/kun-learner-profile/'
def scene(q,bg,out,gold=None):
    im=Image.open(R+'work/raw/'+bg).convert('RGBA').resize((1672,941),Image.LANCZOS)
    sp=SPECS[q]; sizes=[zsize(s) for s in sp]
    gap=60; availw=1672-80-gap*(len(sp)-1); availh=705
    sc=min(availw/sum(w for w,h in sizes), availh/max(h for w,h in sizes),1.7)
    zs=[spec_zone(s,sc)[0] for s in sp]
    tw=sum(z.width for z in zs)+gap*(len(zs)-1); x=(1672-tw)//2
    base=915
    for i,z in enumerate(zs):
        y=base-z.height
        # soften surface: slight lighter slab under zone
        with_shadow(im,z,(x,y),blur=18,off=(0,14),alpha=130)
        if gold==i:
            glow(im,z,(x,y),30); im.alpha_composite(z,(x,y))
        x+=z.width+gap
    im.convert('RGB').save(R+out,'WEBP',quality=90)
    return im
def tile(q,which,out,glowit=True):
    sp=SPECS[q]; S=1024; fill=0.64
    sizes_all=[zsize(s) for s in sp]
    sc_set=min(min(S*fill/w,S*fill/h) for w,h in sizes_all)
    if which=='D':
        gap=40
        sc=min(sc_set,(S*0.86-gap*2)/sum(w for w,h in sizes_all))
        zs=[spec_zone(s,sc)[0] for s in sp]; tw=sum(z.width for z in zs)+gap*2
    else:
        idx=[s[0] for s in sp].index(which); gap=0
        zs=[spec_zone(sp[idx],sc_set)[0]]; tw=zs[0].width
    cv=Image.new('RGBA',(S,S),(242,242,242,255))
    x=(S-tw)//2; H=max(z.height for z in zs); yb=(S+H)//2
    for z in zs:
        y=yb-z.height if which=='D' else (S-z.height)//2
        if which!='D' and glowit: glow(cv,z,(x,y),30)
        with_shadow(cv,z,(x,y),blur=16,off=(0,12),alpha=70)
        x+=z.width+gap
    cv.convert('RGB').save(R+out,'WEBP',quality=92)
