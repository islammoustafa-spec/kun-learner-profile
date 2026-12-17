import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g9/con_')
from lib import *
cv=two_panel('g9con_WEbg.png',y0=250)
TEAL=(30,170,190); ORG=(245,130,40)
tw,td,tt=96,80,14
a=plane(rect(tw,td),TEAL,t=tt); b=plane(rect(tw,td),ORG,t=tt)
x0=70; yt,yb=290,415
def dots(xs,y,r=8):
    d=ImageDraw.Draw(cv)
    for x in xs: d.ellipse((x-r,y-r,x+r,y+r),fill=(60,50,106),outline=(254,213,97),width=3)
for off,after in ((0,False),(OFF,True)):
    xa=[x0+tw/2+i*110 for i in range(9)]
    xb=[x0+tw/2+i*(140 if after else 110) for i in range(9)]
    for x in xa: put(cv,a,x,yt+off)
    for x in xb: put(cv,b,x,yb+off)
    if after: dots(xa,yt+off+24); dots(xb,yb+off+24)
arrow(cv,x0+tw/2,yt-a.height+8)
# scale inset (after panel, right), gold frame
sc_=cell('g9con_gridC_nobg.png',0); sc_=tow(sc_,250)
bw,bh=300,270; x1,y1=1330,OFF+95
glow(cv,(x1,y1,x1+bw,y1+bh),rad=10,blur=16,rr=34)
fr=Image.new('L',cv.size,0); ImageDraw.Draw(fr).rounded_rectangle((x1-10,y1-10,x1+bw+10,y1+bh+10),34,fill=255)
cv.paste((255,190,30),(0,0),fr)
card=Image.new('RGB',(bw,bh),(246,244,238)); m=Image.new('L',(bw,bh),0); ImageDraw.Draw(m).rounded_rectangle((0,0,bw-1,bh-1),26,fill=255)
cv.paste(card,(x1,y1),m)
cv.paste(sc_,(x1+(bw-sc_.width)//2,y1+(bh-sc_.height)//2),sc_)
divider(cv)
cv.save(SCR+'scWE.png'); cv.save(R+'output/grade 9/WE/G9-CON-WE.webp','WEBP',quality=92)
