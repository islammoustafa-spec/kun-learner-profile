import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g9/con_')
from lib import *
def build():
    cv=two_panel('g9con_003bg.png',y0=200)
    TEAL=(30,170,190); ORG=(245,130,40)
    fw,fd,ft=84,60,16
    top=plane(rect(fw,fd),TEAL,t=ft); bot=plane(rect(fw,fd),ORG,t=ft,edge_dark=0.8)
    pitch=92; xs=rowx(15,pitch,cx=90+(14*pitch)/2+fw/2)
    y_top=300; y_bot=410  # base y per panel
    for off,pile in ((0,False),(OFF,True)):
        for x in xs: put(cv,top,x,y_top+off)
        if not pile:
            for x in xs: put(cv,bot,x,y_bot+off)
        else:
            px=1535; yb=y_bot+off+4
            for i in range(15):
                put(cv,bot,px,yb-i*ft,sh=(i==0))
            d=ImageDraw.Draw(cv)
            for i in range(1,15):
                y=yb-i*ft-ft+1
                d.line((px-fw/2+4,y,px+fw/2-4,y),fill=(255,205,150),width=2)
    arrow(cv,xs[0],y_top-top.height+6)
    divider(cv); return cv
if __name__=='__main__':
    cv=build(); cv.save(SCR+'sc003.png'); cv.save(OUT+'q243.webp','WEBP',quality=92)
