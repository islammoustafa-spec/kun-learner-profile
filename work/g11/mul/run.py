import sys,subprocess
sys.path.insert(0,'work/g11/mul')
import draw
D={'201':(798,136,220,124,172),'202':(759,126,220,134,191),'203':(803,151,221,124,167),'204':(788,165,222,123,169),'205':(794,144,209,114,160),'206':(800,179,214,122,169),'207':(792,151,226,134,184),'208':(793,136,210,134,182),'209':(808,139,210,134,185),'210':(779,164,219,134,181)}
names={'201':'001','202':'002','203':'003','204':'004','205':'005','206':'006','207':'007','208':'008','209':'009','210':'APP1'}
for n,(sx,y,cw,ch,sp) in D.items():
    pad=sp-ch;y0=y-pad;y1=y0+3*ch+4*pad;cx=sx+(2*cw+172)//2
    box=(cx-100,y0,cx+100,y1)
    bg=f'work/raw/g10mul_{names[n]}.png'
    draw.build(bg,f'output/grade 11/MUL/q{n}.webp',box,False,cw,ch)
    print(n,box)
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
a=np.array(Image.open('output/grade 10/WE/G10-MUL-WE.webp').convert('RGB')).astype(int)
m=(abs(a[...,0]-255)<4)&(abs(a[...,1]-255)<4)&(abs(a[...,2]-254)<4)
m=ndi.binary_opening(m,iterations=3);l,k=ndi.label(m)
r=sorted([(s[1].start,s[0].start,s[1].stop-s[1].start,s[0].stop-s[0].start) for s in ndi.find_objects(l) if 100<s[1].stop-s[1].start<260 and 80<s[0].stop-s[0].start<220],key=lambda t:(t[1],t[0]))
print('WE',r)
