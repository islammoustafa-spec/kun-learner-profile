import sys, build
from build import *
from items10 import *
SP='/tmp/claude-0/s/365946204365/scratchpad/'
build.SP=SP
RAWD={33:'g10ana_e33.png',34:'g10ana_e34.png',35:'g10ana_e35.png',36:'g9ana_e34.png',37:'g9ana_e35.png',38:'g9ana_e36.png',39:'g9ana_e37.png',40:'g9ana_e38.png',41:'g9ana_e41.png'}
build.RAWF.update(RAWD)
W9=dict(build.WIN)
build.WIN[35]=W9[33];build.WIN[36]=W9[34];build.WIN[37]=W9[35];build.WIN[38]=W9[36];build.WIN[39]=W9[37];build.WIN[40]=W9[38];build.WIN[41]=W9[41]
import json,os
if os.path.exists('win_new.json'):
    for k,v in json.load(open('win_new.json')).items(): build.WIN[int(k)]=[tuple(x) for x in v]
tile_=build.tile
def tile(groups,q,fill=0.6): return tile_(groups,q,fill=fill)
TEAL='#18A999'
def q33():
    R=lambda: one(grid_cut(1,1,440,300,0,TEAL,0),440)
    rect=lambda n,m,g: one(grid_cut(n,m,440,300,0,TEAL,g),440)
    para=lambda n,m,g: one(grid_cut(n,m,400,300,130,TEAL,g),530)
    save(scene(33,[rect(1,1,0),para(1,1,0),rect(3,3,14)],fill=1.0),OUT+'ANA/q33.webp')
    # lane: rect whole -> rect 3x3 ; para whole -> ?
    sheet(tile([rect(3,3,14),para(2,2,14),para(3,3,14),para(1,1,0)],'q33',fill=0.80),SP+'a33.png')
def q33_():
    pass
def q34():
    A=lambda r:one(f_arrow(N_(520),400,260,'#2FB54A',r),400); K=lambda r:one(f_key(N_(520),400,r),400)
    save(scene(34,[A(0),K(-90),A(45)],fill=0.90),OUT+'ANA/q34.webp')
    sheet(tile([K(-135),K(-45),K(-90),A(45)],'q34',fill=0.80),SP+'a34.png')
SM=88; BG=200
def mk(k,S):
    if k=='sq': return shp('sq',S,'#2F6FD6')
    if k=='dot': return dotball(S,'#1FA67A')
    if k=='st': return f_star(N_(S+60),S/2)
    if k=='mo':
        R=S/2; f=Flat(N_(S+60)); f.ell(0,0,R,R,'#7E6BD6')
        f.d.ellipse([f.c+(R*0.45-R*0.78)*SS,f.c+(-R*0.05-R*0.78)*SS,f.c+(R*0.45+R*0.78)*SS,f.c+(-R*0.05+R*0.78)*SS],fill=(0,0,0,0))
        f.rot(-25); return icon(f,0.10)
def mix(bk,nb,sk,rows):
    brows={2:[2],4:[2,2]}[nb]; items=[]; gap=14; y=0
    for r in brows:
        for j in range(r): items.append((mk(bk,BG),(j-(r-1)/2)*(BG+gap),y,BG))
        y+=BG+gap
    y=y-BG/2+SM/2+gap+8
    for r in rows:
        for j in range(r): items.append((mk(sk,SM),(j-(r-1)/2)*(SM+gap),y,SM))
        y+=SM+gap
    return grp(items)
def q35():
    save(scene(35,[mix('sq',2,'dot',[5]),mix('st',2,'mo',[5,2]),mix('sq',4,'dot',[3])],fill=0.92),OUT+'ANA/q35.webp')
    sheet(tile([mix('st',4,'mo',[5]),mix('st',4,'mo',[5,2]),mix('st',2,'mo',[5]),mix('sq',4,'dot',[3])],'q35',fill=0.80),SP+'a35.png')
def q36():
    N=nest6
    save(scene(36,[N('ci','tri',0,1),N('hex','star',0,1),N('tri','ci',0,1)],fill=0.92),OUT+'ANA/q36.webp')
    sheet(tile([N('star','hex',1,0),N('hex','star',1,0),N('hex','star',0,1),N('star','hex',0,1)],'q36',fill=0.80),SP+'a36.png')
def q37():
    d=lambda *r:dotsrows(list(r),100,16)
    ex=grp(dotsrows([3,3,3],100,16)['items']+[(dotball(100),0,116+116+40,100)])
    save(scene(37,[d(2,2),d(3,3,3),d(3,3,3)],fill=0.76),OUT+'ANA/q37.webp')
    sheet(tile([ex,d(3,3,3),d(4,4,4,4),d(4,4,4)],'q37',fill=0.80),SP+'a37.png')
def q38():
    O='#E0702A'
    sm=lambda k,rows: with_dots(shape8(k,190 if k=='tri' else 210,O,striped=True),rows,dd=50)
    bg=lambda k,st,hl,dn,rows: with_dots(shape8(k,300 if k=='tri' else 330,O,striped=st,hollow=hl,down=dn),rows,dd=50)
    save(scene(38,[sm('tri',[4]),sm('ar',[5,3]),bg('tri',0,1,1,[2])],fill=0.92),OUT+'ANA/q38.webp')
    sheet(tile([sm('ar',[5,3]),bg('ar',0,1,1,[4]),bg('ar',0,1,0,[4]),bg('ar',1,0,1,[4])],'q38',fill=0.80),SP+'a38.png')
R39=300
def q39():
    P=lambda k,p: one(pat(k,p,R39),bm(pat(k,p,R39)))
    save(scene(39,[P('star','W8'),P('win','W8'),P('star','full')],fill=0.84,indep=True),OUT+'ANA/q39.webp')
    sheet(tile([P('win','full'),P('win','TL'),P('star','full'),P('win','W8')],'q39',fill=0.88),SP+'a39.png')
def hexp(S,col,k,gap=16):
    R=S/2; h=R*math.sqrt(3)/2*1.0
    P=regpoly(6,R,0)
    if k==1: return one(shp('hex',S,col),S)
    if k==2:
        top=[(R,0),(R/2,-h),(-R/2,-h),(-R,0)]; bot=[(R,0),(R/2,h),(-R/2,h),(-R,0)]
        return one(pieces_shift(int(S*1.5),[top,bot],[(0,-gap/2),(0,gap/2)],col),S)
    t=lambda sx,sy:[(0,0),(sx*R,0),(sx*R/2,sy*h),(0,sy*h)]
    Q=[[(0,0),(0,-h),(-R/2,-h),(-R,0)],[(0,0),(0,-h),(R/2,-h),(R,0)],[(0,0),(0,h),(-R/2,h),(-R,0)],[(0,0),(0,h),(R/2,h),(R,0)]]
    return one(pieces_shift(int(S*1.5),Q,[(-gap/2,-gap/2),(gap/2,-gap/2),(-gap/2,gap/2),(gap/2,gap/2)],col),S)
M='#8FA5C4'
def q40():
    D=lambda k:one(disc1(440,M) if k==1 else disc4(440,M,16),440)
    save(scene(40,[D(1),hexp(440,M,1),D(4)] ,fill=0.86),OUT+'ANA/q40.webp')
    sheet(tile([hexp(440,M,1),D(4),hexp(440,M,2),hexp(440,M,4)],'q40',fill=0.80),SP+'a40.png')
def qWE():
    G='#7FC8E8'
    g=[one(sq1(400,G),400),one(disc1(440,G),440),one(sq4(400,G),400)]
    we=one(disc4(440,G,16),440)
    save(scene(41,g,fill=0.82,we=we),OUT+'WE/G10-ANA-WE.webp')
if __name__=='__main__':
    for a in sys.argv[1:]:
        if a.startswith('ov'): overlay(int(a[2:]))
        else: globals()['q'+a]()
