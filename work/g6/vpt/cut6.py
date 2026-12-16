import sys, numpy as np
from PIL import Image, ImageFilter, ImageDraw
def tiles(png):
    im=Image.open(png).convert('RGBA'); h=im.width//2; out=[]
    for i in range(4):
        r,c=divmod(i,2); t=im.crop((c*h,r*h,(c+1)*h,(r+1)*h))
        a=np.array(t.split()[3]); a[a<40]=0
        # drop tiny specks
        from scipy import ndimage as ndi
        lab,n=ndi.label(a>0)
        if n>1:
            sz=ndi.sum(a>0,lab,range(1,n+1)); keep=[k+1 for k,s in enumerate(sz) if s>0.02*sz.max()]
            a=a*np.isin(lab,keep)
        t.putalpha(Image.fromarray(a.astype('uint8')))
        ys,xs=np.where(a>0); out.append(t.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1)))
    return out
def build(png, outdir, q, T=620, mult=(1,1,1,1), mirror=(0,0,0,0), objs=None, ground=True):
    objs=objs or tiles(png)
    objs=[o.transpose(Image.FLIP_LEFT_RIGHT) if m else o for o,m in zip(objs,mirror)]
    base=T/max(max(o.size) for o in objs)
    for L,o,mu in zip('abcd',objs,mult):
        f=base*mu; o2=o.resize((max(1,int(o.width*f)),max(1,int(o.height*f))),Image.LANCZOS)
        c=Image.new('RGB',(1024,1024),(242,242,242)); ox,oy=(1024-o2.width)//2,(1024-o2.height)//2
        sh=Image.new('L',(1024,1024),0); d=ImageDraw.Draw(sh)
        d.ellipse((ox+o2.width*0.08,oy+o2.height-14,ox+o2.width*0.92,oy+o2.height+18),fill=60)
        sh=sh.filter(ImageFilter.GaussianBlur(14)); c.paste((120,120,120),(0,0),sh)
        c.paste(o2,(ox,oy),o2); c.save(f'{outdir}/{q}-{L}.webp','WEBP',quality=92); print(q,L,o.size,'->',o2.size)
if __name__=='__main__':
    build(sys.argv[1],'output/grade 6/VPT',sys.argv[2],T=int(sys.argv[3]) if len(sys.argv)>3 else 620)
