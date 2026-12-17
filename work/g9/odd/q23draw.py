import sys; sys.path.insert(0,'work/g9/odd')
from lib import *
im=Image.open('work/raw/g9odd_blank23.png').convert('RGBA')
boxes=[tuple(int(v*2.5) for v in b) for b in [(55,125,270,462),(288,125,498,462),(518,125,727,462),(742,125,955,462)]]
layouts=[[4,4],[9,9],[7,7],[6,5]]
# uniform dot size: limited by 9 columns
x0,y0,x1,y1=boxes[0]; cw=(x1-x0)*1.0
step=int(cw*0.088); D=int(step*0.8)
for b,rows in zip(boxes,layouts):
    cx=(b[0]+b[2])/2; cy=(b[1]+b[3])/2-10
    ys=[cy-step*0.62,cy+step*0.62]
    for r,cnt in enumerate(rows):
        for k in range(cnt):
            x=cx+(k-(cnt-1)/2)*step-D/2; y=ys[r]-D/2
            shadow_paste(im,shaded_disc(D,(70,60,130)),(int(x),int(y)),off=(3,5),blur=4,alpha=110)
im.convert('RGB').save('work/raw/g9odd_q23.png')
