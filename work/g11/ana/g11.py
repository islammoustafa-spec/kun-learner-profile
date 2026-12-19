import sys, os, json, math
import build
from build import *
from items10 import *
SP='/tmp/claude-0/s/365946204365/scratchpad/ana11/'
pass
OUT=build.OUT
os.makedirs(OUT+'ANA',exist_ok=True); os.makedirs(OUT+'WE',exist_ok=True)
RAWF={31:'g11ana_tea_empty.png',32:'g10ana_e33.png',33:'g10ana_e34.png',34:'g10ana_e35.png',35:'g9ana_e34.png',36:'g9ana_e35.png',37:'g9ana_e36.png',38:'g9ana_e37.png',39:'g9ana_e38.png',40:'g9ana_e39.png',41:'g9ana_e41.png'}
W9=dict(build.WIN)  # keys 33..41 of the g10 final table order (see run10)
import run10  # applies g10 remap into build.WIN (35->... ) -- we rebuild explicitly below
WG={31:[(313,151,130,115),(490,151,130,115),(313,330,130,115),(490,330,130,115)],
 32:build.WIN[33],33:build.WIN[34],34:build.WIN[35],35:build.WIN[36],36:build.WIN[37],37:build.WIN[38],38:build.WIN[39],39:build.WIN[40],
 40:[(305,128,130,120),(485,128,130,120),(305,305,130,120),(485,305,130,120)],41:build.WIN[41]}
if os.path.exists('win11.json'):
    for k,v in json.load(open('win11.json')).items(): WG[int(k)]=[tuple(x) for x in v]
build.WIN.update(WG); build.SP=SP; build.RAWF.update(RAWF)
def dashbox(bg,q):
    cx,cy,w,h=build.WIN[q][3]; cx*=K;cy*=K;w*=K;h*=K
    d=ImageDraw.Draw(bg); x0,y0,x1,y1=cx-w*0.43,cy-h*0.43,cx+w*0.43,cy+h*0.43; r=w*0.12
    P=[]
    def arc(ccx,ccy,a0,a1): return [(ccx+r*math.cos(math.radians(a)),ccy+r*math.sin(math.radians(a))) for a in np.linspace(a0,a1,10)]
    P+=[(x0+r,y0),(x1-r,y0)]+arc(x1-r,y0+r,-90,0)+[(x1,y1-r)]+arc(x1-r,y1-r,0,90)+[(x0+r,y1)]+arc(x0+r,y1-r,90,180)+[(x0,y0+r)]+arc(x0+r,y0+r,180,270)
    P.append(P[0])
    acc=0; seglen=17
    for a,b in zip(P[:-1],P[1:]):
        L=math.hypot(b[0]-a[0],b[1]-a[1]); n=max(1,int(L/3))
        for t in range(n):
            if int((acc+L*t/n)//seglen)%2==0:
                p=(a[0]+(b[0]-a[0])*t/n,a[1]+(b[1]-a[1])*t/n); q2=(a[0]+(b[0]-a[0])*(t+1)/n,a[1]+(b[1]-a[1])*(t+1)/n)
                d.line([p,q2],fill=(255,255,255),width=6)
        acc+=L
if __name__=='__main__' and sys.argv[1]=='ov':
    for q in sorted(WG):
        build.overlay(q)

from icons11 import *
def o(ic): return one(ic,bm(ic))
def AN(n): return Image.open(f'an_{n}.png').convert('RGBA')
def dashed(bg,q): dashbox(bg,q)
def sv(bg,name): save(bg,OUT+'ANA/'+name+'.webp')
tl=tile
def q31():
    g=[o(anemometer(400)),o(barometer(400)),o(windspeed(400))]
    bg=scene(31,g,fill=0.84,indep=True); dashed(bg,31); sv(bg,'q31')
    sheet(tl([o(airpressure(400)),o(barometer(400)),o(windspeed(400)),o(rain(400))],'q31',fill=0.80),SP+'a31.png')
def q32():
    cub,lion,foal,horse,pony=[o(AN(n)) for n in ('cub','lion','foal','horse','pony')]
    save(scene(32,[cub,foal,lion],fill=0.90),OUT+'ANA/q32.webp')
    sheet(tl([foal,lion,pony,horse],'q32',fill=0.84),SP+'a32.png')
def q33():
    Q=lambda: o(sq1(300,TEAL)); C=lambda:o(cube1(260))
    save(scene(33,[Q(),C(),o(sq4(300,TEAL,16))],fill=0.90),OUT+'ANA/q33.webp')
    sheet(tl([o(sq4(300,TEAL,16)),o(cube_slices(260)),o(cube8(130)),C()],'q33',fill=0.78),SP+'a33.png')
def q34():
    F=lambda r:o(f_flag(400,r)); K=lambda r:o(f_key(N_(520),400,r))
    save(scene(34,[F(0),K(90),F(135)],fill=0.90),OUT+'ANA/q34.webp')
    sheet(tl([K(315),K(225),K(90),F(135)],'q34',fill=0.80),SP+'a34.png')
BG_,SM_=120,62
def mk(k,S):
    if k=='sq': return shp('sq',S,'#2F6FD6')
    if k=='ci': return shp('ci',S,'#1FA67A')
    if k=='st': return f_star(N_(S+60),S/2)
    if k=='mo':
        R=S/2; f=Flat(N_(S+60)); f.ell(0,0,R,R,'#7E6BD6')
        f.d.ellipse([f.c+(R*0.45-R*0.78)*SS,f.c+(-R*0.05-R*0.78)*SS,f.c+(R*0.45+R*0.78)*SS,f.c+(-R*0.05+R*0.78)*SS],fill=(0,0,0,0))
        f.rot(-25); return icon(f,0.10)
def mix(bk,brows,sk,srows,gap=10,sg=22):
    items=[]; y=0
    for r in brows:
        for j in range(r): items.append((mk(bk,BG_),(j-(r-1)/2)*(BG_+gap),y,BG_))
        y+=BG_+gap
    y=y-BG_/2+SM_/2+sg
    for r in srows:
        for j in range(r): items.append((mk(sk,SM_),(j-(r-1)/2)*(SM_+gap),y,SM_))
        y+=SM_+gap
    return grp(items)
def q35():
    save(scene(35,[mix('ci',[2],'sq',[5,4]),mix('st',[2,2],'mo',[5,5,2]),mix('ci',[5,1],'sq',[3])],fill=0.92),OUT+'ANA/q35.webp')
    sheet(tl([mix('st',[5,5,2],'mo',[4]),mix('st',[5,5,2],'mo',[5,5,2]),mix('st',[2,2],'mo',[4]),mix('ci',[5,1],'sq',[3])],'q35',fill=0.86),SP+'a35.png')
def r3(*s): return row3(list(s),S=210,gap=24)
def q36():
    a=r3(('sq','fill'),('tri','hollow'),('ci','stripe')); b=r3(('star','fill'),('hex','hollow'),('heart','stripe')); c=r3(('ci','stripe'),('sq','fill'),('tri','hollow'))
    save(scene(36,[a,b,c],fill=0.92),OUT+'ANA/q36.webp')
    sheet(tl([r3(('hex','hollow'),('heart','stripe'),('star','fill')),b,r3(('star','stripe'),('heart','fill'),('hex','hollow')),r3(('heart','stripe'),('star','fill'),('hex','hollow'))],'q36',fill=0.88),SP+'a36.png')
def q37():
    d=lambda *r:dotsrows(list(r),100,16)
    save(scene(37,[d(2),d(4),d(2,2)],fill=0.84),OUT+'ANA/q37.webp')
    sheet(tl([d(8),d(2,2),d(4,4,4,4),d(4,4)],'q37',fill=0.88),SP+'a37.png')
def q38():
    sm=lambda k,rows,rot: dots8(shape8(k,170 if k=='pen' else 190,False,True,rot),rows)
    bg=lambda k,st,hl,rot,rows: dots8(shape8(k,300 if k=='pen' else 330,st,hl,rot),rows)
    save(scene(38,[sm('pen',[3],0),sm('ar',[5],-90),bg('pen',1,0,180,[5,4])],fill=0.92),OUT+'ANA/q38.webp')
    sheet(tl([bg('ar',1,0,90,[5,5]),bg('ar',1,0,90,[5,5,5]),bg('ar',1,0,-90,[5,5,5]),bg('ar',0,1,90,[5,5,5])],'q38',fill=0.88),SP+'a38.png')
R39=300
def q39():
    P=lambda k,p: one(pattern6(k,p,R39),bm(pattern6(k,p,R39)))
    save(scene(39,[P('snow','wedge'),P('win','wedge'),P('snow','full')],fill=0.86,indep=True),OUT+'ANA/q39.webp')
    sheet(tl([P('win','full'),P('win','half'),P('snow','full'),P('win','wedge')],'q39',fill=0.88),SP+'a39.png')
def q40():
    save(scene(40,[o(cell_ci(400,1)),o(cell_sq(400,1)),o(cell_ci(400,4))],fill=0.90),OUT+'ANA/q40.webp')
    sheet(tl([o(cell_sq(400,1)),o(cell_ci(400,4)),o(cell_sq(400,2)),o(cell_sq(400,4))],'q40',fill=0.80),SP+'a40.png')
def qWE():
    g=[o(map_icon('rect',440,330)),o(map_icon('round',400,400)),o(map_icon('rect',440,330,True,20))]
    we=o(map_icon('round',400,400,True,20))
    save(scene(41,g,fill=0.86,we=we),OUT+'WE/G11-ANA-WE.webp')
if __name__=='__main__' and sys.argv[1]!='ov':
    for a in sys.argv[1:]: globals()['q'+a]()
