import sys;sys.path.insert(0,'work/g9/add')
from draw import *
k=sys.argv[1]
im=load('work/raw/g9add/%s.png'%k)
sb=screen_bbox(im);print(k,sb)
lanes(im,sb,3,True,True)
save(im,'output/grade 9/ADD/q%d.webp'%({'APP1':110}.get(k) or 100+int(k)))
