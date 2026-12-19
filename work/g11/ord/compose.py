import sys, random, numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0,'work/g11/ord')
W,H=1672,941
SOL={'001':'square hexagon triangle diamond round','002':'hexagon star square diamond round','003':'round diamond square hexagon star triangle',
'004':'triangle star square hexagon round diamond','005':'triangle star square round hexagon diamond','006':'hexagon star round diamond triangle square',
'007':'triangle star hexagon square round diamond','008':'triangle round hexagon square diamond star','009':'diamond triangle round square star hexagon','APP1':'diamond star round'}
def scene_order(k):
    sol=SOL[k].split(); items=sol+(['hexagon'] if k=='APP1' else [])
    r=random.Random(k)
    while True:
        o=items[:]; r.shuffle(o)
        if k=='APP1' or (o!=sol and o!=sol[::-1]): return o
BG={'001':'g10ordbg2_006','002':'g10ordbg2_007','003':'g10ordbg2_008','004':'g10ordbg2_009','005':'g10ordbg2_APP1','006':'g11ordbg_006','007':'g10ordbg2_001','008':'g10ordbg2_002','009':'g10ordbg2_003','APP1':'g10ordbg2_004','WE':'g10ordbg2_WE'}
_c={}
def bus(n,w):
    if n not in _c: _c[n]=Image.open(f'work/g11/ord/buses/{n}_cut.png').convert('RGBA')
    o=_c[n]; return o.resize((w,int(o.height*w/o.width)),Image.LANCZOS)
def shadow(bg,x,base,w):
    sh=Image.new('L',bg.size,0); ImageDraw.Draw(sh).ellipse((x-w*.47,base-w*.035,x+w*.47,base+w*.05),fill=120)
    sh=sh.filter(ImageFilter.GaussianBlur(w*.025)); bg.paste((25,25,35,255),(0,0),sh)
def put(bg,n,x,base,w):  # x = centre; base = wheel bottom
    o=bus(n,w); shadow(bg,x,base-2,w); bg.alpha_composite(o,(int(x-w/2),int(base-o.height)))
def station(bg,cx=836,base=398,w=340):
    S=3; cv=Image.new('RGBA',(w*S,150*S),(0,0,0,0)); d=ImageDraw.Draw(cv)
    def rr(b,r,f): d.rounded_rectangle([v*S for v in b],r*S,fill=f)
    # pad
    rr((10,128,w-10,146),8,(200,200,210,255))
    # posts
    for x in (50,w-62): rr((x,50,x+12,134),4,(235,238,245,255))
    # roof
    rr((0,22,w,58),12,(60,50,106,255)); rr((0,22,w,32),10,(100,90,160,255)); rr((0,52,w,60),4,(254,209,97,255))
    # bolt emblem
    cx2=w//2; d.ellipse(((cx2-26)*S,(10)*S,(cx2+26)*S,(62)*S),fill=(254,209,97,255))
    d.polygon([((cx2+4)*S,14*S),((cx2-12)*S,40*S),((cx2-1)*S,40*S),((cx2-6)*S,58*S),((cx2+13)*S,32*S),((cx2+1)*S,32*S)],fill=(60,50,106,255))
    # chargers
    for x in (w//2-95,w//2+60):
        rr((x,66,x+34,132),8,(245,247,252,255)); rr((x+5,74,x+29,90),4,(60,50,106,255)); d.ellipse(((x+12)*S,98*S,(x+22)*S,108*S),fill=(60,210,90,255))
        d.line(((x+34)*S,100*S,(x+48)*S,112*S),fill=(40,40,50,255),width=4*S); rr((x+44,108,x+54,122),3,(40,40,50,255))
    o=cv.resize((w,150),Image.LANCZOS)
    sh=Image.new('L',bg.size,0); ImageDraw.Draw(sh).ellipse((cx-w*.5,base-12,cx+w*.5,base+10),fill=110); sh=sh.filter(ImageFilter.GaussianBlur(8)); bg.paste((25,25,35,255),(0,0),sh)
    bg.alpha_composite(o,(cx-w//2,base-146))
def load(k): return Image.open(f'work/raw/{BG[k]}.png').convert('RGB').resize((W,H),Image.LANCZOS).convert('RGBA')
def layout(n):
    if n==3: return [(836,720,470)] if False else None
def build(k):
    bg=load(k); o=scene_order(k); n=len(o); station(bg)
    if n==3: w=440; pos=[(W//2+(i-1)*(w+50),760,w) for i in range(3)]
    elif n==4: w=420; pos=[(W//2+(-1 if i%2==0 else 1)*(w//2+30),(600 if i<2 else 800),w) for i in range(4)]
    else:
        w=400; g=50; pos=[]
        for r,(cnt,base) in enumerate([(3,610),(n-3,800)]):
            for i in range(cnt): pos.append((W//2+(i-(cnt-1)/2)*(w+g),base,w))
    for nm,(x,b,w_) in zip(o,pos): put(bg,nm,x,b,w_)
    return bg.convert('RGB'),o
if __name__=='__main__':
    for i,k in enumerate(SOL):
        im,o=build(k); q=81+i; im.save(f'output/grade 11/ORD/q{q}.webp','WEBP',quality=90); print(k,q,o)
