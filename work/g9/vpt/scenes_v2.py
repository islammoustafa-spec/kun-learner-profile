import sys, numpy as np
from PIL import Image, ImageFilter
R='work/raw/'; OUT='output/grade 9/VPT/'
OW,OH=1672,941
def frame(src,bbox,mx=0.04,mt=0.03,out=None,shift=(0,0),padb=0):
    im=Image.open(R+src).convert('RGB')
    if padb:
        a=np.asarray(im); a=np.pad(a,((0,padb),(0,0),(0,0)),mode='reflect'); pim=Image.fromarray(a)
        bl=pim.filter(ImageFilter.GaussianBlur(5)); mk=Image.new('L',pim.size,0); mk.paste(255,(0,0,im.width,im.height-12))
        mk=mk.filter(ImageFilter.GaussianBlur(4)); im=Image.composite(pim,bl,mk)
    W,H=im.size
    x0,y0,x1,y1=bbox; bw,bh=x1-x0,y1-y0
    cw=max(bw/(1-2*mx), (bh/(1-mt-mx))*16/9); ch=cw*9/16
    # position: bbox centred horizontally, vertical so that top margin mt
    cx=(x0+x1)/2+shift[0]; left=cx-cw/2
    top=y0-mt*ch+shift[1]
    box=[left,top,left+cw,top+ch]
    # shift inside if possible
    dx=0
    if box[0]<0: dx=-box[0]
    if box[2]+dx>W: dx=W-box[2]
    box[0]+=dx;box[2]+=dx
    dy=0
    if box[1]<0: dy=-box[1]
    if box[3]+dy>H: dy=H-box[3]
    box[1]+=dy;box[3]+=dy
    l,t,r,b=[int(round(v)) for v in box]
    pl,pt,pr,pb=max(0,-l),max(0,-t),max(0,r-W),max(0,b-H)
    if pl or pt or pr or pb:
        a=np.asarray(im); a=np.pad(a,((pt,pb),(pl,pr),(0,0)),mode='reflect')
        pim=Image.fromarray(a); bl=pim.filter(ImageFilter.GaussianBlur(6))
        m=Image.new('L',pim.size,0); m.paste(255,(pl,pt,pl+W,pt+H)); m=m.filter(ImageFilter.GaussianBlur(3))
        # keep original sharp, padded area blurred
        mk=Image.new('L',pim.size,0); mk.paste(255,(pl,pt,pl+W,pt+H))
        pim=Image.composite(pim,bl,mk); im=pim; l+=pl;r+=pl;t+=pt;b+=pt
        print('padded',pl,pt,pr,pb)
    c=im.crop((l,t,r,b)).resize((OW,OH),Image.LANCZOS)
    s=OW/(r-l)
    print(out,'crop',r-l,'x',b-t,'scale->',round(s,3),'table-ish bbox w%',round(100*bw/(r-l)))
    if out: c.save(out,'WEBP',quality=92)
    return c,(l,t,r,b)
if __name__=='__main__':
    P={
     'q371':('g9vpt371_x2.png',(525,195,2195,1495)),
     'q372':('g9vpt372_x.png',(680,408,2130,1240)),
     'q373':('g9vpt373_v2b.png',(100,205,2450,1360)),
     'q374':('g9vpt374_v2cx.png',(258,197,2134,1490)),
     'q375':('g9vpt375_v2fxx.png',(430,53,2243,1380)),
     'q376':('g9vpt376_v2b.png',(174,51,2387,1395)),
     'q377':('g9vpt377_xs.png',(320,229,2390,1440)),
     'q378':('g9vpt378_xs.png',(515,194,2332,1450)),
     'q379':('g9vpt379_xs.png',(179,86,2337,1425)),
     'q380':('g9vpt380_v2a.png',(113,84,2442,1305)),
    }
    for k in (sys.argv[1:] or P):
        s,b=P[k]; frame(s,b,padb=80 if k=='q379' else 0,out=OUT+k+'.webp')
