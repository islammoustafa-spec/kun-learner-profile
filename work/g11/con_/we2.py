import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g11/con_')
from v2 import *
cv=two('wind')
na=nut3d(92,(190,200,222)); nb=nut3d(92,(238,176,46))
n=9; pitch=112; x0=100; xs=[x0+i*pitch for i in range(n)]
yt,yb=212,425
d=ImageDraw.Draw(cv)
def dots(xs,y,r=9):
    for x in xs: d.ellipse((x-r,y-r,x+r,y+r),fill=(60,50,106),outline=(254,213,97),width=3)
for off in (0,OFF):
    for x in xs: put(cv,na,x,yt+off,sa=100)
for x in xs: put(cv,nb,x,yb,sa=100)
dots(xs,yt+27); dots(xs,yb+30); dots(xs,OFF+yt+27)
# pile 4,3,2 (rows front to back)
cx=x0+4*pitch; base=OFF+yb
for lay,(cnt,yo) in enumerate([(5,0),(4,-34),(3,-68)]):
    pass
rows=[(4,0),(3,-1),(2,-2)]
for i in (0,): pass
# pyramid: bottom 4, middle 3, top 2
for cnt,lv in ((4,0),(3,1),(2,2)):
    for i in range(cnt):
        x=cx+(i-(cnt-1)/2)*98; put(cv,nb,x,base-lv*44,sh=(lv==0),sa=100)
dots([cx+(i-4)*24 for i in range(9)],base+30,r=8)
arrow(cv,xs[0],yt-na.height+4,h=60)
sc_=tow(SCALE,250); bw,bh=290,255; x1,y1=1300,OFF+95
glow(cv,(x1,y1,x1+bw,y1+bh),rad=10,blur=16,rr=34)
fr=Image.new('L',cv.size,0); ImageDraw.Draw(fr).rounded_rectangle((x1-10,y1-10,x1+bw+10,y1+bh+10),34,fill=255)
cv.paste((255,190,30),(0,0),fr)
card_=Image.new('RGB',(bw,bh),(250,246,236)); m=Image.new('L',(bw,bh),0); ImageDraw.Draw(m).rounded_rectangle((0,0,bw-1,bh-1),26,fill=255)
cv.paste(card_,(x1,y1),m); cv.paste(sc_,(x1+(bw-sc_.width)//2,y1+(bh-sc_.height)//2),sc_)
divider(cv)
cv.save(SCR+'WE.png'); cv.save(R+'output/grade 11/WE/G11-CON-WE.webp','WEBP',quality=92)
