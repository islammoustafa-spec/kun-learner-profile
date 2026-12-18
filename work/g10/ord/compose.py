import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
W,H=1672,941
SET={'001':['square','round','hexagon','triangle','star'],
'002':['star','hexagon','diamond','triangle','square'],
'003':['diamond','hexagon','triangle','square','round','star'],
'004':['hexagon','star','square','diamond','round','triangle'],
'005':['triangle','star','round','hexagon','square','diamond'],
'006':['round','star','diamond','hexagon','triangle','square'],
'007':['star','triangle','round','square','diamond','hexagon'],
'008':['diamond','hexagon','round','star','triangle','square'],
'009':['round','triangle','star','square','hexagon','diamond'],
'APP1':['star','round','hexagon','diamond']}
CFG={4:(380,24),5:(300,18),6:(256,12)}
def plane(n,w):
    o=Image.open(f'work/g10/ord/planes/{n}_cut.png').convert('RGBA'); return o.resize((w,int(o.height*w/o.width)),Image.LANCZOS)
def shadow(bg,x,base,w):
    sh=Image.new('L',bg.size,0); ImageDraw.Draw(sh).ellipse((x-w*.40,base-w*.05,x+w*.40,base+w*.05),fill=110)
    sh=sh.filter(ImageFilter.GaussianBlur(w*.03)); bg.paste((40,40,50,255),(0,0),sh)
def row(bg,names,base=805):
    n=len(names); w,gap=CFG[n]; tot=n*w+(n-1)*gap; x0=(W-tot)//2
    for i,nm in enumerate(names):
        o=plane(nm,w); x=x0+i*(w+gap)
        shadow(bg,x+w*.5,base-o.height*.12,w); bg.alpha_composite(o,(x,base-o.height))
def load(src): return Image.open(src).convert('RGB').resize((W,H),Image.LANCZOS).convert('RGBA')
if __name__=='__main__':
    k=sys.argv[1]; src=sys.argv[2]; bg=load(src); row(bg,SET[k])
    q=81+list(SET).index(k)
    bg.convert('RGB').save(f'output/grade 10/ORD/q{q}.webp','WEBP',quality=90); print(k,q)
