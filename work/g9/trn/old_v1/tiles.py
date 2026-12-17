import sys, numpy as np, os
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
COL=['red','blue','green','yellow','black','white']
def make(kind, frac=0.55):
    im=Image.open(f'work/raw/g9trn_g{kind}_nb.png').convert('RGBA'); W,H=im.size; cw,ch=W//3,H//2
    objs=[]
    for i,c in enumerate(COL):
        r,cc=divmod(i,3); t=im.crop((cc*cw+10,r*ch+10,(cc+1)*cw-10,(r+1)*ch-10))
        a=np.asarray(t)[...,3]>100; a=ndi.binary_opening(a,iterations=1)
        lab,n=ndi.label(ndi.binary_dilation(a,iterations=12)); sz=ndi.sum(a,lab,range(1,n+1)); k=1+int(np.argmax(sz))
        m=a&(lab==k); ys,xs=np.where(m); bb=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
        al=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(0.8))
        o=t.copy(); o.putalpha(al); objs.append(o.crop(bb))
    s=1024*frac/max(max(o.size) for o in objs)
    os.makedirs('work/g9/trn/tiles',exist_ok=True)
    for c,o in zip(COL,objs):
        o=o.resize((max(1,int(o.width*s)),max(1,int(o.height*s))),Image.LANCZOS)
        cv=Image.new('RGB',(1024,1024),(242,242,242)); ox=(1024-o.width)//2; oy=(1024-o.height)//2
        sh=Image.new('L',(1024,1024),0); ImageDraw.Draw(sh).ellipse((ox+o.width*.05,oy+o.height-o.height*.02-8,ox+o.width*.95,oy+o.height+o.height*.02+8),fill=55)
        sh=sh.filter(ImageFilter.GaussianBlur(14)); cv.paste((150,150,150),(0,0),sh); cv.paste(o,(ox,oy),o)
        cv.save(f'work/g9/trn/tiles/{kind}-{c}.png'); print(kind,c,o.size)
if __name__=='__main__':
    for k in sys.argv[1:]: make(k)
