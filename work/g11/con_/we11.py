import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g11/con_')
from s11 import *
cv=two('g9con_WEbg.png',250)
na=nut(84,(170,180,205)); nb=nut(84,(232,172,50))
yt,yb=285,400; pit=100; xs=[130+i*pit for i in range(9)]
d=ImageDraw.Draw(cv)
def dots(xs,y,r=9):
    for x in xs: d.ellipse((x-r,y-r,x+r,y+r),fill=(60,50,106),outline=(254,213,97),width=3)
for off in (0,OFF):
    for x in xs: put(cv,na,x,yt+off+0,sa=100)
for x in xs: put(cv,nb,x,yb,sa=100)
# after: bottom row gathered into a pile (4,3,2 pyramid)
cx=1150; base=yb+OFF; lay=[(4,0),(3,1),(2,2)]
for n,l in lay:
    for i in range(n):
        x=cx+(i-(n-1)/2)*80; put(cv,nb,x,base-l*30+0,sh=(l==0),sa=100)
dots(xs,yt+34); dots(xs,yb+34); dots(xs,OFF+yt+34)
dots([cx-88+i*22 for i in range(9)],base+34,r=7)
arrow(cv,xs[0],yt-na.height+4,h=60)
# gold-framed scale inset
sc_=tow(SCALE,235); bw,bh=250,225; x1,y1=1380,OFF+110
fr=Image.new('L',cv.size,0); ImageDraw.Draw(fr).rounded_rectangle((x1-10,y1-10,x1+bw+10,y1+bh+10),34,fill=255)
glow(cv,(x1,y1,x1+bw,y1+bh),rad=10,blur=16,rr=34); cv.paste((255,190,30),(0,0),fr)
card_=Image.new('RGB',(bw,bh),(246,244,238)); m=Image.new('L',(bw,bh),0); ImageDraw.Draw(m).rounded_rectangle((0,0,bw-1,bh-1),26,fill=255)
cv.paste(card_,(x1,y1),m); cv.paste(sc_,(x1+(bw-sc_.width)//2,y1+(bh-sc_.height)//2),sc_)
divider(cv)
cv.save(SCR+'WE.png'); cv.save(R+'output/grade 11/WE/G11-CON-WE.webp','WEBP',quality=92)
