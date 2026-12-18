import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g10/con_')
from h import *
cv=two('g9con_WEbg.png',250)
wa=washer(104,col=(175,180,195),t=12); wb=washer(104,col=(230,170,50),t=12)
yt,yb=285,405; x0=110; pit=150
d=ImageDraw.Draw(cv)
def dots(xs,y,r=9):
    for x in xs: d.ellipse((x-r,y-r,x+r,y+r),fill=(60,50,106),outline=(254,213,97),width=3)
xs=[x0+wa.width/2+i*pit for i in range(10)]
for off in (0,OFF):
    for x in xs: put(cv,wb,x,yb+off,sa=100)
for x in xs: put(cv,wa,x,yt,sa=100)
# after: top row stacked into tower (left-centre), bottom row unchanged
step=17; tx=836
for i in range(10): put(cv,wa,tx,OFF+yt+10-i*step+ (0),sh=(i==0),sa=100)
dots(xs,yb+24); dots(xs,OFF+yb+24); dots(xs,yt+24)
# dots under tower: 10 dots in a row under tower? place small row below tower
dots([tx-45+j*10 for j in range(10)],OFF+yt+30,r=4) if False else None
dots(xs[:0],0)
arrow(cv,xs[0],yt-wa.height+4,h=60)
# tower dots: 10 dots in two rows of 5 right of tower
for j in range(10): 
    dx=tx+110+(j%5)*30; dy=OFF+yt-40+(j//5)*30
    d.ellipse((dx-9,dy-9,dx+9,dy+9),fill=(60,50,106),outline=(254,213,97),width=3)
sc_=tow(SCALE,235); bw,bh=280,240; x1,y1=1340,OFF+25
glow(cv,(x1,y1,x1+bw,y1+bh),rad=10,blur=16,rr=34)
fr=Image.new('L',cv.size,0); ImageDraw.Draw(fr).rounded_rectangle((x1-10,y1-10,x1+bw+10,y1+bh+10),34,fill=255)
cv.paste((255,190,30),(0,0),fr)
card_=Image.new('RGB',(bw,bh),(246,244,238)); m=Image.new('L',(bw,bh),0); ImageDraw.Draw(m).rounded_rectangle((0,0,bw-1,bh-1),26,fill=255)
cv.paste(card_,(x1,y1),m); cv.paste(sc_,(x1+(bw-sc_.width)//2,y1+(bh-sc_.height)//2),sc_)
divider(cv)
cv.save(SCR+'WE.png'); cv.save(R+'output/grade 10/WE/G10-CON-WE.webp','WEBP',quality=92)
