import sys; sys.path.insert(0,'work/g9/odd')
from pie import *
im=Image.open('work/raw/g9odd_blank28.png').convert('RGBA')
boxes=[tuple(int(v*2.5) for v in b) for b in [(60,128,275,428),(290,128,502,428),(524,128,735,428),(752,128,965,428)]]
spec=[(2,1),(4,2),(8,4),(8,3)]  # card1 half, 2/4, 4/8, 3/8 (odd one)
for b,(n,k) in zip(boxes,spec):
    cx=(b[0]+b[2])//2; cy=(b[1]+b[3])//2-10; d=int((b[2]-b[0])*0.62)
    shadow_paste(im,pie(d,n,k),(cx-d//2,cy-d//2),off=(6,10),blur=9,alpha=110)
im.convert('RGB').save('work/raw/g9odd_q28.png')
