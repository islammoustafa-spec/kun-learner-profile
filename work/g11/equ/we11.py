import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g9/equ')
from comp import *
from PIL import ImageChops
S=2.56
camel,falcon,oryx,sack=icons(R+'g9equ_icons2_nobg.png')
drum,weight,jerry,chest=icons(R+'g9equ_icons1_nobg.png')
opens=icons(R+'g9equ_opensack.png')[0]
def arrow_up(im,cx,y0,h,w):
    """glossy yellow up arrow, bottom at y0"""
    sc=3; W=int(w*sc); H=int(h*sc)
    a=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(a)
    hw=W//2; sh=int(H*0.45); sw=int(W*0.30)
    poly=[(hw,0),(W,sh),(hw+sw,sh),(hw+sw,H),(hw-sw,H),(hw-sw,sh),(0,sh)]
    d.polygon(poly,fill=(254,209,97,255))
    # gloss gradient
    g=Image.new('RGBA',(W,H),(0,0,0,0)); gd=ImageDraw.Draw(g)
    for y in range(H):
        t=y/H; gd.line((0,y,W,y),fill=(255,int(240-60*t),int(150-90*t),int(120*(1-t))))
    mask=a.split()[3]; a=Image.alpha_composite(a,Image.composite(g,Image.new('RGBA',(W,H),(0,0,0,0)),mask))
    d=ImageDraw.Draw(a); d.line(poly+[poly[0]],fill=(230,150,20,255),width=int(5*sc/2))
    a=a.resize((int(w),int(h)),Image.LANCZOS)
    glow=Image.new('L',im.size,0); gl=a.split()[3]; glow.paste(gl,(int(cx-w/2),int(y0-h)))
    glow=glow.filter(ImageFilter.GaussianBlur(14)); im.paste((255,200,40),(0,0),glow.point(lambda v:int(v*0.9)))
    im.paste(a,(int(cx-w/2),int(y0-h)),a)
def put(im,ic,w,x,y,op=120):
    ic=sized(ic,w); shadow(im,x,y,w,op); im.paste(ic,(int(x-ic.width/2),int(y-ic.height)),ic)
bg=Image.open(R+'g9equ_balWE.png').convert('RGB')
k=1.24; OX=30; OY=20+(k-1.15)*450
bg=bg.resize((int(2560*k),int(1440*k)),Image.LANCZOS).crop((int(OX*S),int(OY*S),int(OX*S)+2560,int(OY*S)+1440))
im=bg
# pan geometry measured on the empty background (bg coords) -> transformed like the bg
def T(g): cx,cy,aa,bb=g; return (cx*k-OX*S,cy*k-OY*S,aa*k,bb*k)
GL=T((438,1134,305,50)); GR=T((1412,1106,292,47))
import scenes3 as s3; sys.path.insert(0,"/home/user/kun-learner-profile/work/g10/equ"); import s10; s3.F=0.66
bwid=84*S
Wd={'sack':bwid,'ws':bwid*0.85,'wb':bwid*1.35}
def hh(ic,w): return ic.height*w/ic.width
fl=2*s3.halfchord(GL,GL[1]+s3.F*GL[3]); fr=2*s3.halfchord(GR,GR[1]+s3.F*GR[3])
need=4*Wd['sack']+Wd['ws']+0.12*Wd['sack']*2
sc_=min(1.0,fl/need,fr/(Wd['wb']*1.1))
print('WE scale',sc_)
bw=bwid*sc_
pl,eL=s3.group(im,GL,[(sack,hh(sack,bw)),(sack,hh(sack,bw)),(sack,hh(sack,bw)),(sack,hh(sack,bw)),(weight,hh(weight,bw*0.85))],fl,gap=0.12)
pr,eR=s3.group(im,GR,[(weight,hh(weight,bw*1.35))],fr)
base=im.copy()
s10.draw2(im,pl); s10.draw2(im,pr)
for g in (GL,GR): s3.restore_rim(im,base,g)
print('WE extents',eL,eR,'chords',GL[0]-fl/2,GL[0]+fl/2,GR[0]-fr/2,GR[0]+fr/2)
L=(GL[0],GL[1]); Rr=(GR[0],GR[1])
for (px,py) in (L,Rr):
    top=py-560
    for dx in (-0.55,0.55):
        put(im,sack,bw,px+dx*bw,top,op=0)
    arrow_up(im,px,py-390,80*S*0.8,64*S*0.8)
# gold frame with open sack
fx0,fy0,fx1,fy1=[v*S*1.0 for v in (812,215,985,425)]
fx0*=1672/1672
panel=Image.new('RGBA',im.size,(0,0,0,0)); pd=ImageDraw.Draw(panel)
glow=Image.new('L',im.size,0); ImageDraw.Draw(glow).rounded_rectangle((fx0,fy0,fx1,fy1),40,fill=255)
glow=glow.filter(ImageFilter.GaussianBlur(40)); im.paste((255,190,30),(0,0),glow.point(lambda v:int(v*0.8)))
pd.rounded_rectangle((fx0,fy0,fx1,fy1),40,fill=(255,247,225,235),outline=(255,190,30,255),width=22)
im=Image.alpha_composite(im.convert('RGBA'),panel).convert('RGB')
o=sized(opens,(fx1-fx0)*0.78); im.paste(o,(int((fx0+fx1)/2-o.width/2),int((fy0+fy1)/2-o.height/2+10)),o)
save(im,'/home/user/kun-learner-profile/output/grade 11/WE/G11-EQU-WE.webp')
im.resize((1672,941),Image.LANCZOS).save('/tmp/claude-0/s/365946204365/scratchpad/g11we.png')
