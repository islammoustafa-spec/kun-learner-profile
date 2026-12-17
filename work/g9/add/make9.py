import sys;sys.path.insert(0,'work/g9/add')
from draw import *
im=load('work/raw/g9add/009.png');sb=screen_bbox(im);print(sb)
sb=(sb[0]-22,sb[1],sb[2]+22,sb[3]);rowcards(im,sb,cw=112,ch=146);save(im,'output/grade 9/ADD/q109.webp')
