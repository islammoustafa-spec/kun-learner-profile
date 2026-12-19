import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g11/con_')
from v2 import *
def sc_(n): one(SCALE,n,w=900)
def qm_(n): one(QM,n,h=800)
def tilt(th,l,r,w=900): return tow(scale_rig(th,left=l,right=r),w)
# 241
cup=toh(CUPW,230); 
sc_('q241-a'); qm_('q241-d'); one(toh(JUG,760),'q241-c'); group(grid(cup,[4,4],cup.width+34,cup.height+20),'q241-b')
# 242
wb=tow(WAXB,150); wp=tow(WAXP,150)
one(tilt(-10,(wb,0,4),(wp,0,4)),'q242-a'); one(tilt(10,(wb,0,4),(wp,0,4)),'q242-b'); qm_('q242-c'); sc_('q242-d')
# 243
d=60; cy_=disc(d,CY,k=0.62,t=9)
row=Image.new('RGBA',(15*61+cy_.width,cy_.height),(0,0,0,0))
for i in range(16): row.alpha_composite(cy_,(i*61,0))
n=16; rx,ry=240,135; ring=Image.new('RGBA',(2*rx+d+20,2*ry+d+30),(0,0,0,0))
pts=[(ring.width/2+rx*math.cos(2*math.pi*i/n+math.pi/2),ring.height/2+ry*math.sin(2*math.pi*i/n+math.pi/2)) for i in range(n)]
for x,y in sorted(pts,key=lambda p:p[1]): ring.alpha_composite(cy_,(int(x-cy_.width/2),int(y-cy_.height/2)))
ring=ring.crop(ring.getchannel('A').getbbox())
one(row,'q243-a'); qm_('q243-b'); sc_('q243-c'); one(ring,'q243-d')
# 244
ch=chain(straight_pts(7,72),k=0.8); wc=chain(wavy_pts(7,72,48,250),k=0.8); z=900/ch.width
qm_('q244-a'); sc_('q244-b'); one(sc(ch,z),'q244-c'); one(sc(wc,z),'q244-d')
# 245
def pair(l,r,h=600):
    l=toh(l,h); r=toh(r,h); return [(l,0,0),(r,l.width+40,0)]
sc_('q245-a'); group(pair(BLO_L,BHI_P),'q245-b'); group(pair(BHI_L,BLO_P),'q245-c'); qm_('q245-d')
# 246
one(tow(BOWL,900),'q246-a'); sc_('q246-b'); qm_('q246-c'); one(toh(BOT,780),'q246-d',glow=True)
# 247
s=300; sq=cloth(rect(s,s),FAB,seed=1,gingham=34); bt=big_tri(s); z=880/bt.width
one(sc(sq,z),'q247-a'); qm_('q247-b'); sc_('q247-c'); one(sc(bt,z),'q247-d')
# 248
tg=tile3d(150,TG,t=14); tc=tile3d(150,TC,t=14); pxs=tg.width+16; pys=tg.height+14
group(grid(tg,[5,5,5,3],pxs,pys),'q248-b',glow=True); group(grid(tc,[5,5,5],pxs,pys),'q248-c'); qm_('q248-a'); sc_('q248-d')
# 249
jg=tow(JARS,150); jr=tow(JARR,150)
qm_('q249-d'); sc_('q249-a'); one(tilt(10,(jg,0,4),(jr,0,4)),'q249-b'); one(tilt(-10,(jg,0,4),(jr,0,4)),'q249-c')
# APP1
cg=solar2(160,SB,t=14); cb=solar2(160,SG,t=14); px=cg.width+16; py=cg.height+14
group(grid(cg,[5,5,1],px,py),'q250-a'); group(grid(cb,[5,5,1],px,py),'q250-b'); qm_('q250-c'); sc_('q250-d')
print(SIZES)
