import sys, numpy as np
from PIL import Image, ImageFilter
# usage: cutg6.py rgba_grid.png outdir q letters [Mpx]
def cut(grid,outdir,q,letters,M=580,post=None):
    im=Image.open(grid).convert('RGBA'); W,H=im.size; h=W//2; objs=[]
    for i in range(4):
        r,c=divmod(i,2); t=im.crop((c*h,r*h,(c+1)*h,(r+1)*h))
        a=np.asarray(t)[:,:,3]; a2=(a>128)
        ys,xs=np.where(a2)
        # drop faint halo: use alpha threshold; bbox
        o=t.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
        if post and i in post: o=post[i](o)
        objs.append(o)
    s=M/max(max(o.size) for o in objs)
    for L,o in zip(letters,objs):
        o2=o.resize((max(1,int(o.width*s)),max(1,int(o.height*s))),Image.LANCZOS)
        c=Image.new('RGB',(1024,1024),(242,242,242))
        x=(1024-o2.width)//2; y=(1024-o2.height)//2
        # soft contact shadow
        sh=Image.new('L',(1024,1024),0)
        w=int(o2.width*0.7); hh=max(10,int(o2.width*0.07))
        from PIL import ImageDraw
        d=ImageDraw.Draw(sh); cy=y+o2.height-int(hh*0.3)
        d.ellipse((512-w//2,cy-hh//2,512+w//2,cy+hh//2),fill=70)
        sh=sh.filter(ImageFilter.GaussianBlur(14))
        c=Image.composite(Image.new('RGB',(1024,1024),(150,150,155)),c,sh)
        c.paste(o2,(x,y),o2)
        c.save(f'{outdir}/{q}-{L}.webp','WEBP',quality=92); print(q,L,o.size,'->',o2.size)
if __name__=='__main__': cut(sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],*(int(x) for x in sys.argv[5:]))
