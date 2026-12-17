import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g9/con_')
from lib import *
K=0.7
def star(cv,cx,cy,s,col,t=10,gap=5,sa=100):
    h=s/2; g=h+gap
    tris=[ [(-h,0),(h,0),(0,-h)], [(-h,0),(h,0),(0,h)], [(0,-h),(0,h),(h,0)], [(0,-h),(0,h),(-h,0)] ]
    offs=[(0,-g),(0,g),(g,0),(-g,0)]
    objs=[]
    for tr,(ox,oy) in zip(tris,offs):
        poly=[(x+ox,y+oy) for x,y in tr]
        im=plane(poly,col,k=K,t=t,rnd=1.5)
        px=cx+min(p[0] for p in poly); py=cy+min(p[1] for p in poly)*K
        objs.append((im,px,py))
    return objs
def build():
    cv=two_panel('g9con_007bg.png',y0=330)
    col=(140,70,200); s=170
    sq=plane(rect(s,s),col,k=K,t=12,rnd=3)
    yb=440
    for off,after in ((0,False),(OFF,True)):
        put(cv,sq,500,yb+off,sa=100)
        if not after: put(cv,sq,1170,yb+off,sa=100)
        else:
            cx,cy=1170,yb+off-(s*K)/2-sq.height*0.0-40+ (0)  # centre of star in plane
            cy=yb+off-12-(s/2+5+s/2)*K
            objs=star(cv,cx,cy,s,col)
            # shadows first
            for im,px,py in objs: shadow_under(cv,im,px+im.width/2,py+im.height,sa=70)
            for im,px,py in objs: cv.paste(im,(int(px),int(py)),im)
    arrow(cv,500,yb-sq.height+10)
    divider(cv); return cv
if __name__=='__main__':
    cv=build(); cv.save(SCR+'sc007.png'); cv.save(OUT+'q247.webp','WEBP',quality=92)
