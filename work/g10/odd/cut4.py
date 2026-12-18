import sys,os,numpy as np
from PIL import Image,ImageFilter,ImageDraw
from scipy import ndimage as ndi
def run(png,outdir,q,fill=0.55,order='abcd',mult=None):
    mult=mult or {}
    im=Image.open(png).convert('RGBA'); W=im.size[0]; h=W//2; objs=[]
    for i,L in enumerate(order):
        r,c=divmod(i,2); t=im.crop((c*h,r*h,(c+1)*h,(r+1)*h))
        a=np.asarray(t)[...,3]; m=a>128
        lab,n=ndi.label(ndi.binary_dilation(m,iterations=6)); sz=ndi.sum(m,lab,range(1,n+1))
        keep=[k+1 for k,s in enumerate(sz) if s>=0.03*sz.max()]
        m2=np.isin(lab,keep)
        al=np.where(m2,a,0).astype('uint8'); t=t.copy(); t.putalpha(Image.fromarray(al))
        ys,xs=np.where(al>128); box=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
        # trim edge touch
        if box[0]<=2 or box[1]<=2 or box[2]>=h-2 or box[3]>=h-2: print('WARN edge touch',L)
        o=t.crop(box); objs.append((L,o))
        mm=mult.get(L,1.0)
        if mm!=1.0: o=o.resize((round(o.width*mm),round(o.height*mm)),Image.LANCZOS); objs[-1]=(L,o); print(q,L,o.size)
    mx=max(max(o.size) for _,o in objs); s=fill*1024/mx
    objs.sort(key=lambda x:x[0])
    os.makedirs(outdir,exist_ok=True)
    for L,o in objs:
        o=o.resize((max(1,round(o.width*s)),max(1,round(o.height*s))),Image.LANCZOS)
        cv=Image.new('RGB',(1024,1024),(242,242,242)); ox=(1024-o.width)//2; oy=(1024-o.height)//2
        sh=Image.new('L',(1024,1024),0); w=int(o.width*.7)
        ImageDraw.Draw(sh).ellipse((512-w//2,oy+o.height-8,512+w//2,oy+o.height+16),fill=55)
        sh=sh.filter(ImageFilter.GaussianBlur(14)); cv.paste((150,150,150),(0,0),sh); cv.paste(o,(ox,oy),o)
        cv.save(f'{outdir}/{q}-{L}.webp','WEBP',quality=92)
    s_=Image.new('RGB',(1600,400))
    for i,(L,_) in enumerate(objs): s_.paste(Image.open(f'{outdir}/{q}-{L}.webp').resize((400,400)),(i*400,0))
    s_.save(f'/tmp/claude-0/s/365946204365/scratchpad/g10n{q}.png')
if __name__=='__main__':
    import json
    run(sys.argv[1],sys.argv[2],sys.argv[3],order=sys.argv[4] if len(sys.argv)>4 else 'abcd',mult=json.loads(sys.argv[5]) if len(sys.argv)>5 else None)
