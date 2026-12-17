import sys;sys.path.insert(0,'work/g9/add')
from draw import *
im=load('work/raw/g9add/008.png');sb=screen_bbox(im);print(sb)
loop(im,sb);save(im,'output/grade 9/ADD/q108.webp')
