import numpy as np, os
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
R='work/raw/'
def objs(grid,CL=3):
    im=Image.open(R+f'trng_{grid}.png').convert('RGB'); h=im.width//2; out=[]
    for i in range(4):
        r,c=divmod(i,2); t=im.crop((c*h+10,r*h+10,(c+1)*h-10,(r+1)*h-10)); a=np.asarray(t).astype(float)
        bg=np.median(np.concatenate([a[:20].reshape(-1,3),a[-20:].reshape(-1,3),a[:,:20].reshape(-1,3),a[:,-20:].reshape(-1,3)]),axis=0)
        mx=a.max(2); mn=a.min(2); sat=(mx-mn)/(mx+1)
        m=(sat>0.30)
        m=ndi.binary_closing(m,iterations=CL); m=ndi.binary_opening(m,iterations=1)
        d=ndi.binary_dilation(m,iterations=15); lab,n=ndi.label(d); sz=ndi.sum(d,lab,range(1,n+1))
        m=m&(lab==1+int(np.argmax(sz))); m=ndi.binary_fill_holes(ndi.binary_closing(m,iterations=4))
        ys,xs=np.where(m); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1
        al=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))
        o=t.copy(); o.putalpha(al); out.append(o.crop((x0,y0,x1,y1)))
    return out
def tile(o,s):
    o=o.resize((max(1,int(o.width*s)),max(1,int(o.height*s))),Image.LANCZOS)
    cv=Image.new('RGB',(1024,1024),(242,242,242)); ox=(1024-o.width)//2; oy=(1024-o.height)//2
    sh=Image.new('L',(1024,1024),0); ImageDraw.Draw(sh).ellipse((ox+o.width*.1,oy+o.height-int(o.height*.03)-6,ox+o.width*.9,oy+o.height+int(o.height*.03)+6),fill=45)
    sh=sh.filter(ImageFilter.GaussianBlur(14)); cv.paste((150,150,150),(0,0),sh); cv.paste(o,(ox,oy),o); return cv
# grid -> names in TL,TR,BL,BR order
G={'S1':['scarf-red','scarf-green','scarf-yellow','scarf-blue'],
 'C1':['cup1-yellow','cup1-blue','cup1-red','cup1-green'],
 'C2':['cup2-blue','cup2-yellow','cup2-green','cup2-red'],
 'L1':['lace1-green','lace1-red','lace1-yellow','lace1-blue'],
 'L2':['lace2-blue','lace2-green','lace2-yellow','lace2-red'],
 'B1':['box-green','box-yellow','box-blue','box-red']}
os.makedirs('work/g3/trn/tiles',exist_ok=True)
for g,names in G.items():
    ob=objs(g,5 if g[0]=="L" else 9); s=560/max(max(o.size) for o in ob)
    # shoelaces are wide: allow 600 of width
    for n,o in zip(names,ob): tile(o,s).save(f'work/g3/trn/tiles/{n}.png'); print(n,o.size,round(s,2))
