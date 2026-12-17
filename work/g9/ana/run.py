import sys
from build import *
TEAL='#18A999'; WOOD='#C98B4A'; METAL='#9FB0C6'
def q33():
    save(scene(33,[one(sq1(400,TEAL),400),one(tri1(520,TEAL),520),one(sq4(400,TEAL),400)],fill=0.92),OUT+'ANA/q33.webp')
    g=[one(sq4(400,TEAL),400),one(tri3(520,TEAL),520),one(tri4(520,TEAL),520),one(tri1(520,TEAL),520)]
    sheet(tile(g,'q33',fill=0.60),SP+'a33.png')
def q34():
    L=lambda r:one(f_L(420,r),420); F=lambda r:one(f_flag(420,r),420)
    save(scene(34,[L(0),F(0),L(180)],fill=0.90),OUT+'ANA/q34.webp')
    sheet(tile([F(90),F(180),F(0),L(180)],'q34',fill=0.60),SP+'a34.png')
BIG=230; SM=135
def moon(S):
    R=S/2; f=Flat(N_(S+60)); f.ell(0,0,R,R,'#7E6BD6')
    f.d.ellipse([f.c+(R*0.45-R*0.78)*SS,f.c+(-R*0.05-R*0.78)*SS,f.c+(R*0.45+R*0.78)*SS,f.c+(-R*0.05+R*0.78)*SS],fill=(0,0,0,0))
    f.rot(-25); return icon(f,0.10)
def mk35(k,S):
    if k=='tri': return shp('tri',S,'#E0702A')
    if k=='ci': return shp('ci',S,'#1FA67A')
    if k=='st': return f_star(N_(S+60),S/2)
    if k=='mo': return moon(S)
def mix(bk,nb,sk,ns):
    rows={1:[1],2:[2],3:[3],4:[2,2],6:[3,3],8:[4,4]}[nb]; items=[]; gap=16; y=0
    for r in rows:
        for j in range(r): items.append((mk35(bk,BIG),(j-(r-1)/2)*(BIG+gap),y,BIG))
        y+=BIG+gap
    y+=(SM-BIG)/2+BIG/2-BIG/2+10
    for j in range(ns): items.append((mk35(sk,SM),(j-(ns-1)/2)*(SM+gap),y+SM/2-BIG/2+BIG/2-BIG/2,SM))
    return grp(items)
def q35():
    save(scene(35,[mix('tri',3,'ci',2),mix('st',4,'mo',4),mix('tri',6,'ci',1)],fill=0.92),OUT+'ANA/q35.webp')
    sheet(tile([mix('st',8,'mo',2),mix('st',8,'mo',4),mix('st',4,'mo',2),mix('tri',6,'ci',1)],'q35',fill=0.66),SP+'a35.png')
SC=300
def pair(a,b,gap=50):
    return grp([(a,-(SC+gap)/2,0,SC),(b,(SC+gap)/2,0,SC)])
SQ=lambda h:shp('sq',SC,'#2F6FD6',h); CI=lambda h:shp('ci',SC,'#1FA67A',h,ring=0.55)
ST=lambda h:shp('star',SC,'#FFC21A',h,ring=0.52); HX=lambda h:shp('hex',SC,'#8A4FD6',h,ring=0.58)
def q36():
    SQ=lambda h:shp('sq',SC,'#2F6FD6',h,ring=0.6); CI=lambda h:shp('ci',SC,'#1FA67A',h,ring=0.6)
    save(scene(36,[pair(SQ(0),CI(1)),pair(ST(0),HX(1)),pair(CI(0),SQ(1))],fill=0.92),OUT+'ANA/q36.webp')
    sheet(tile([pair(HX(1),ST(0)),pair(ST(1),HX(0)),pair(ST(0),HX(1)),pair(HX(0),ST(1))],'q36',fill=0.70),SP+'a36.png')
def q37():
    d=lambda *r:dotsrows(list(r),100,16)
    save(scene(37,[d(3),d(5),d(3,3,3)],fill=0.90),OUT+'ANA/q37.webp')
    sheet(tile([d(5,5),d(3,3,3),d(5,5,5),d(5,3,3)],'q37',fill=0.64),SP+'a37.png')
def poly(kind,big,filled,n):
    S=300 if big else 195
    r=17 if big else 17
    sp=30
    dots={2:[(-sp,0),(sp,0)],3:[(-sp,0),(0,0),(sp,0)],4:[(-sp/2*1.2,-sp/2*1.2),(sp/2*1.2,-sp/2*1.2),(-sp/2*1.2,sp/2*1.2),(sp/2*1.2,sp/2*1.2)]}[n]
    col='#E0702A' if kind=='pen' else '#D6456B'
    return one(shp(kind,S,col,hollow=not filled,dots=dots,dotcol='#FFFFFF' if filled else col,dotr=r),S)
def q38():
    save(scene(38,[poly('pen',0,0,2),poly('hex',0,0,3),poly('pen',1,1,2)],fill=0.90),OUT+'ANA/q38.webp')
    sheet(tile([poly('hex',0,0,3),poly('hex',1,1,3),poly('hex',1,1,4),poly('hex',1,0,3)],'q38',fill=0.62),SP+'a38.png')
R39=300
def q39():
    P=lambda k,p,r=R39:one(pattern(k,p,r),2*r if p=='full' else (r if p=='TL' else 2*r))
    def Pq(k,p): 
        ic=pattern(k,p,R39); bb=bbox_crop(ic).size; return one(ic,max(bb))
    save(scene(39,[Pq('snow','TL'),Pq('win','TL'),Pq('snow','full')],fill=0.86,indep=True),OUT+'ANA/q39.webp')
    sheet(tile([Pq('win','full'),Pq('win','T'),Pq('snow','full'),Pq('win','TL')],'q39',fill=0.64),SP+'a39.png')
def q41(): qWE()
def q40():
    save(scene(40,[one(disc1(420,WOOD,True),420),one(tri1(520,WOOD,True),520),one(disc4(420,WOOD,gap=16,wood=True),420)],fill=0.94),OUT+'ANA/q40.webp')
    sheet(tile([one(tri1(520,WOOD,True),520),one(disc4(420,WOOD,16,True),420),one(tri2(520,WOOD,16,True),520),one(tri4(520,WOOD,16,True),520)],'q40',fill=0.60),SP+'a40.png')
def qWE():
    M='#9AAEC8'
    g=[one(sq1(400,M),400),one(disc1(440,M),440),one(sq4(400,M),400)]
    we=one(disc4(440,M,16),440)
    im=scene(41,g,fill=0.9,we=we)
    save(im,OUT+'WE/G9-ANA-WE.webp')
if __name__=='__main__':
    for a in sys.argv[1:]: globals()['q'+a]()
