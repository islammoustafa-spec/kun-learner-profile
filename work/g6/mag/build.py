import sys; sys.path.insert(0,'work/g6/mag')
import numpy as np, subprocess, os
from scipy import ndimage as ndi
from PIL import Image
import lib
SH=['circle','square','triangle']
# (rows,cols,mode) per shape order circle,square,triangle ; q number
ITEMS={'001':(111,[(8,10,''),(6,10,''),(8,8,'')]),'002':(112,[(8,8,''),(8,10,''),(8,7,'')]),
'003':(113,[(8,9,''),(6,9,''),(9,9,'')]),'004':(114,[(7,8,''),(9,10,''),(8,9,'')]),
'005':(115,[(9,7,'wide'),(9,9,''),(9,8,'')]),'006':(116,[(7,10,'big'),(9,10,''),(8,10,'')]),
'007':(117,[(8,8,''),(8,10,''),(8,9,'wide')]),'008':(118,[(10,8,''),(9,9,''),(7,10,'')]),
'009':(119,[(9,9,''),(10,8,'wide'),(8,10,'')]),'APP1':(120,[(6,8,''),(6,9,''),(6,7,'')])}
FLOOR={'004':(240,100,1500,810)}
def floor_bbox(im):
    a=np.asarray(im.convert("RGB")).astype(float); mx=a.max(2); mn=a.min(2); sat=(mx-mn)/(mx+1)
    m=(sat<0.14)&(mx>120)&(mx<245)
    m=ndi.binary_opening(m,iterations=5); lab,n=ndi.label(m)
    sz=ndi.sum(m,lab,range(1,n+1)); i=np.argmax(sz)+1; sl=ndi.find_objects(lab)[i-1]
    sub=lab[sl]==i; cols=np.where(sub.mean(0)>0.6)[0]; rows=np.where(sub.mean(1)>0.6)[0]
    return (sl[1].start+cols[0]+12,sl[0].start+rows[0]+12,sl[1].start+cols[-1]-12,sl[0].start+rows[-1]-12)
def layout(k,im):
    q,spec=ITEMS[k]; fb=FLOOR.get(k,(225,125,1440,815))
    secs=[(SH[i],)+spec[i] for i in range(3)]
    return fb,lib.scene_layout(secs,fb)
def make_scene(k):
    im=Image.open(f'work/raw/g6mag{k}.png').convert('RGBA'); sc=1672/im.width
    im=im.resize((1672,int(im.height*sc)),Image.LANCZOS)
    fb,ps=layout(k,im)
    for p in ps:
        r=lib.render(p); im.alpha_composite(r,(int(p['x']-40),int(p['y']-40)))
    return im.convert('RGB')
def tile(img,size_frac_h=0.55):
    pass
if __name__=='__main__':
    for k in sys.argv[1:]:
        im=make_scene(k); out=f'work/raw/g6mag{k}-built.png'; im.save(out)
        q=ITEMS[k][0]
        subprocess.run(['python3','-I','work/tools.py','scene',out,f'output/grade 6/MAG/q{q}.webp'],env={'GRADE':'6','PATH':'/usr/bin:/usr/local/bin'},check=True)
        print(k,'ok')
