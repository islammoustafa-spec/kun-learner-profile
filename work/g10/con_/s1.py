import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g10/con_')
from h import *
def sv(cv,name): cv.save(SCR+name+'.png'); cv.save(OUT+name+'.webp','WEBP',quality=92)
def s241():
    cv=two('g9con_WEbg.png',250)
    bk=toh(X(0),250); pot=toh(X(1),118)
    yb=400
    for off,after in ((0,False),(OFF,True)):
        put(cv,bk,520,yb+off+0)
        if not after: put(cv,bk,1150,yb+off)
        else:
            for i in range(6): put(cv,pot,790+i*150,yb+off-10)
    arrow(cv,520,yb-bk.height+10,h=62); divider(cv); sv(cv,'q241'); return bk,pot
def s246():
    cv=two('g10con_006bg.png',420)
    jar=toh(X(2),250); bowl=tow(X(3),390)
    yb=420
    for off,after in ((0,False),(OFF,True)):
        put(cv,jar,520,yb+off)
        if not after: put(cv,jar,1150,yb+off)
        else: put(cv,bowl,1150,yb+off-8)
    arrow(cv,520,yb-jar.height+10,h=62); divider(cv); sv(cv,'q246'); return jar,bowl
def s243():
    cv=two('g9con_003bg.png',330)
    sh=tow(SHELL,98); n=14; pitch=108; xs=rowx(n,pitch,836)
    top_y=190; bot_y=345
    for off,after in ((0,False),(OFF,True)):
        for x in xs: put(cv,sh,x,top_y+(off if True else 0)+(0 if not after else -45),sa=90)
        if not after:
            for x in xs: put(cv,sh,x,bot_y+off,sa=90)
        else:
            by=OFF+455; step=14
            for i in range(n): put(cv,sh,836,by-i*step,sh=(i==0),sa=90)
    arrow(cv,xs[0],top_y-sh.height+8,h=60); divider(cv); sv(cv,'q243'); return sh
if __name__=='__main__':
    for w in sys.argv[1:]: print(w,globals()['s'+w]())
