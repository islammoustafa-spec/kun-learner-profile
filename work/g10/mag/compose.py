import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g10/mag')
from zones import *
R='/home/user/kun-learner-profile/'
BG={'q111':'g10mag001','q112':'g9mag111','q113':'g9mag112','q114':'g9mag113','q115':'g9mag114','q116':'g9mag115','q117':'g9mag116','q118':'g9mag117b','q119':'g9mag118','q120':'g9mag119','WE':'g9mag114'}
MX=0.04; GAP=40; ZOOM=1.12; CHMAX=80
def layout(q):
    sp=SPECS[q]; W,H=1672,941
    availw=W*(1-2*MX)-GAP*(len(sp)-1); availh=H*(1-2*MX)
    best=None
    for ch0 in range(56,CHMAX+1):
        sizes=[zsize(s,ch0) for s in sp]
        scw=availw/sum(w for w,h in sizes); sch=availh/max(h for w,h in sizes)
        sc=min(scw,sch)
        if best is None or sc>=best[1]-1e-9 and sch>=scw-1e-9 or (scw<=sch): best=(ch0,sc,sch>=scw)
        if sch<scw: break
    return best
def scene(q,out,gold=None):
    ch0,sc,_=layout(q)
    bg=Image.open(R+'work/raw/'+BG[q]+'.png').convert('RGBA')
    bw,bh=bg.size; cw_,chh=bw/ZOOM,bh/ZOOM
    im=bg.crop((int((bw-cw_)/2),0,int((bw+cw_)/2),int(chh))).resize((1672,941),Image.LANCZOS)
    sp=SPECS[q]
    zs=[spec_zone(s,sc,ch0)[0] for s in sp]
    tw=sum(z.width for z in zs)+GAP*(len(zs)-1); x=(1672-tw)//2
    base=int(941*(1-MX))
    for i,z in enumerate(zs):
        y=base-z.height
        with_shadow(im,z,(x,y),blur=18,off=(0,14),alpha=130)
        if gold==i:
            glow(im,z,(x,y),30); im.alpha_composite(z,(x,y))
        x+=z.width+GAP
    im.convert('RGB').save(R+out,'WEBP',quality=90)
    return ch0,sc,[ (z.width,z.height) for z in zs]
def tile(q,which,out,glowit=True):
    sp=SPECS[q]; S=1024; fill=0.85
    ch0=layout(q)[0]
    sizes_all=[zsize(s,ch0) for s in sp]
    sc_set=min(min(S*fill/w,S*fill/h) for w,h in sizes_all)
    if which=='D':
        gap=30
        sc=min(sc_set,(S*0.94-gap*2)/sum(w for w,h in sizes_all))
        zs=[spec_zone(s,sc,ch0)[0] for s in sp]; tw=sum(z.width for z in zs)+gap*2
    else:
        idx=[s[0] for s in sp].index(which); gap=0
        zs=[spec_zone(sp[idx],sc_set,ch0)[0]]; tw=zs[0].width
    cv=Image.new('RGBA',(S,S),(242,242,242,255))
    x=(S-tw)//2; H=max(z.height for z in zs); yb=(S+H)//2
    for z in zs:
        y=yb-z.height if which=='D' else (S-z.height)//2
        if which!='D' and glowit: glow(cv,z,(x,y),30)
        with_shadow(cv,z,(x,y),blur=16,off=(0,12),alpha=70)
        x+=z.width+gap
    cv.convert('RGB').save(R+out,'WEBP',quality=92)
    return sc_set
