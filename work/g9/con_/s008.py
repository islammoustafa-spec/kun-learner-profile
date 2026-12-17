import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g9/con_')
from lib import *
def spoon(): return goldspoon(toh(cell('g9con_gridS_nobg.png',0),132))
def packets(h=128):
    return toh(cell('g9con_gridS_nobg.png',2),h), toh(cell('g9con_gridS_nobg.png',3),h)
def rowput(cv,ic,n,x0,pitch,yb,**k):
    for i in range(n): put(cv,ic,x0+ic.width/2+i*pitch,yb,**k)
def s008():
    cv=two_panel('g9con_008bg.png',y0=290)
    sp=spoon(); x0=90; yt,yb=285,432
    for off,after in ((0,False),(OFF,True)):
        if not after:
            rowput(cv,sp,18,x0,72,yt,sa=70); rowput(cv,sp,18,x0,72,yb,sa=70)
        else:
            rowput(cv,sp,19,x0,72,yt,sa=70); rowput(cv,sp,17,x0,90,yb,sa=70)
    # fix offsets for lower panel handled by put y; shift via OFF below
    return cv
def s008b():
    cv=two_panel('g9con_008bg.png',y0=290)
    sp=spoon(); x0=100; yt,yb=285,432
    for off,after in ((0,False),(OFF,True)):
        if not after:
            rowput(cv,sp,18,x0,72,yt+off,sa=70); rowput(cv,sp,18,x0,72,yb+off,sa=70)
        else:
            rowput(cv,sp,19,x0,72,yt+off,sa=70); rowput(cv,sp,17,x0,90,yb+off,sa=70)
    arrow(cv,x0+sp.width/2,yt-sp.height+10)
    divider(cv); return cv
def sapp1():
    cv=two_panel('g9con_app1bgc.png',y0=290)
    g,b=packets(); x0=100; yt,yb=285,432
    for off,after in ((0,False),(OFF,True)):
        rowput(cv,g,11,x0,(138 if after else 108),yt+off,sa=80)
        rowput(cv,b,11,x0,108,yb+off,sa=80)
    arrow(cv,x0+g.width/2,yt-g.height+10)
    divider(cv); return cv
if __name__=='__main__':
    c=s008b(); c.save(SCR+'sc008.png'); c.save(OUT+'q248.webp','WEBP',quality=92)
    c=sapp1(); c.save(SCR+'sc250.png'); c.save(OUT+'q250.webp','WEBP',quality=92)
