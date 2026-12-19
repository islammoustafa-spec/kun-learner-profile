import sys, numpy as np
from PIL import Image, ImageFilter
OUT='/home/user/kun-learner-profile/output/grade 10/ANA/'
def cut(png,q,letters='abcd',frac=0.58,over=None):
    im=Image.open(png).convert('RGBA'); W=im.size[0]; h=W//2
    objs=[]
    for i in range(4):
        r,c=divmod(i,2)
        t=im.crop((c*h,r*h,(c+1)*h,(r+1)*h))
        if over and i in over: t=over[i]
        al=np.asarray(t.getchannel('A')); al2=(al>40)
        # drop stray specks: keep bbox of significant
        bb=Image.fromarray((al2*255).astype('uint8')).filter(ImageFilter.MinFilter(5)).getbbox()
        objs.append(t.crop(bb))
    m=max(max(o.size) for o in objs); s=min(1.0,frac*1024/m) if m>frac*1024 else frac*1024/m*1.0
    s=frac*1024/m
    for L,o in zip(letters,objs):
        o=o.resize((max(1,round(o.width*s)),max(1,round(o.height*s))),Image.LANCZOS)
        T=Image.new('RGB',(1024,1024),(242,242,242))
        x=(1024-o.width)//2; y=(1024-o.height)//2
        al=o.getchannel('A'); w,hh=o.size
        # contact shadow: squashed blurred alpha below object
        sh=Image.new('L',(1024,1024),0)
        sm=al.resize((w,max(8,hh//5))).point(lambda v:int(v*0.35))
        sh.paste(sm,(x,y+hh-sm.height//2-6)); sh=sh.filter(ImageFilter.GaussianBlur(14))
        T.paste((130,130,130),(0,0),sh)
        T.paste(o,(x,y),o)
        T.save(OUT+f'{q}-{L}.webp','WEBP',quality=92)
if __name__=='__main__': cut(sys.argv[1],sys.argv[2],frac=float(sys.argv[3]) if len(sys.argv)>3 else 0.58)
