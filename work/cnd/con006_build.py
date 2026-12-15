import numpy as np
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
im = Image.open('work/raw/cong006c.png').convert('RGB'); h = im.size[0]//2
t = im.crop((h+8, 8, 2*h-8, h-8)); a = np.asarray(t).astype(float)
bg = np.median(a[:40].reshape(-1,3), axis=0)
d = np.abs(a-bg).sum(2); sat = np.abs(a[...,0]-a[...,1])+np.abs(a[...,1]-a[...,2])
v=a.mean(2); m = ((d>60)|(sat>45)) & ~((v<175)&(sat<40)); m = ndi.binary_opening(m, iterations=2); m = ndi.binary_fill_holes(m)
lab, n = ndi.label(m); sizes = ndi.sum(m, lab, range(1,n+1))
idx = [int(np.argsort(sizes)[-3])]; print(n, sorted(sizes)[-10:])
items=[]
for i in idx:
    mm = lab==i+1; ys,xs = np.where(mm); x0,x1,y0,y1 = xs.min(),xs.max()+1,ys.min(),ys.max()+1
    al = Image.fromarray((mm*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.0))
    o = t.copy(); o.putalpha(al); items.append((x0, o.crop((x0,y0,x1,y1))))
from PIL import ImageOps
base=items[0][1]; shells=[base if k%2==0 else ImageOps.mirror(base) for k in range(9)]
sc = 0.9
shells=[s.resize((int(s.width*sc), int(s.height*sc)), Image.LANCZOS) for s in shells]
W = shells[0].width; print('shell w', [s.size for s in shells][:3])
def row(step, name):
    total = step*8 + W; cv = Image.new('RGB',(1024,1024),(242,242,242)); x = (1024-total)//2; y = 480
    sh = Image.new('L',(1024,1024),0); dr = ImageDraw.Draw(sh)
    for k,s in enumerate(shells):
        cx = x+k*step+s.width//2; dr.ellipse((cx-int(s.width*.45), y+s.height-14, cx+int(s.width*.45), y+s.height+8), fill=80)
    sh = sh.filter(ImageFilter.GaussianBlur(7)); cv.paste((150,150,150),(0,0),sh)
    for k,s in enumerate(shells):
        cv.paste(s,(x+k*step, y+(max(q.height for q in shells)-s.height)),s)
    cv.save(f'output/grade 2/CON/q168-{name}.webp','WEBP',quality=92); print(name,total)
row(int(W*0.92),"a"); row(int(W*1.4),"b")
