import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
def cut(grid,q,letters,out='/home/user/kun-learner-profile/output/grade 2/ORD'):
    im=Image.open(grid).convert('RGB'); h=im.size[0]//2
    for i,L in enumerate(letters):
        r,c=divmod(i,2); t=im.crop((c*h+8,r*h+8,(c+1)*h-8,(r+1)*h-8)); a=np.asarray(t).astype(int)
        dark=(a.sum(2)<480)   # asphalt
        cols=np.where(dark.sum(0)>t.height*0.55)[0]; x0,x1=cols.min()-6,cols.max()+6
        x0=max(0,x0); x1=min(t.width,x1)
        trk=t.crop((x0,0,x1,t.height)); s=900/trk.height; trk=trk.resize((int(trk.width*s),900),Image.LANCZOS)
        m=Image.new('L',trk.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,trk.width-1,trk.height-1),radius=30,fill=255)
        cv=Image.new('RGB',(1024,1024),(242,242,242)); x=(1024-trk.width)//2; y=62
        sh=Image.new('L',cv.size,0); sh.paste(m,(x+10,y+14)); sh=sh.filter(ImageFilter.GaussianBlur(14)).point(lambda v:int(v*.35))
        cv.paste((40,30,20),(0,0),sh); cv.paste(trk,(x,y),m)
        cv.save(f'{out}/{q}-{L}.webp','WEBP',quality=92); print(q,L,trk.size)
cut(sys.argv[1],sys.argv[2],'abc')
