import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g9/con_')
from lib import *
def build():
    cv=two_panel('g9con_004bg.png',y0=150)
    col=(235,70,100)
    L=1300; d=70; t=10
    strip=plane(rect(L,d),col,t=t,rnd=3)
    pc=plane(rect(L//4,d),col,t=t,rnd=1.2)
    x0=836-L/2; yt=330; yb=430
    for off,after in ((0,False),(OFF,True)):
        put(cv,strip,836,yt+off,sa=100)
        if not after: put(cv,strip,836,yb+off,sa=100)
        else:
            for i in range(4): put(cv,pc,x0+pc.width/2+i*pc.width,yb+off,sa=100)
    arrow(cv,x0+60,yt-strip.height+20)
    divider(cv); return cv
if __name__=='__main__':
    cv=build(); cv.save(SCR+'sc004.png'); cv.save(OUT+'q244.webp','WEBP',quality=92)
