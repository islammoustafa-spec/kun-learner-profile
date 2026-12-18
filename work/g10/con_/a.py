import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g10/con_')
from h import *
from s2 import straight_chain, wound_chain, PUR
def sc_(n): one(SCALE,n,w=900)
def qm_(n): one(QM,n,h=800)
# 241
Z=2.2
bk=toh(X(0),round(250*Z)); pot=toh(X(1),round(118*Z))
sc_('q241-a'); qm_('q241-d'); one(bk,'q241-c')
group(grid(pot,[3,3],pot.width+14,pot.height+10),'q241-b')
# 242
one(tow(T(0),900),'q242-a'); one(tow(T(1),900),'q242-b'); qm_('q242-c'); sc_('q242-d')
# 243
sh=tow(SHELL,172)
group(grid(sh,[5,5,4],sh.width+8,sh.height+8),'q243-a')
pile=Image.new('RGBA',(sh.width,13*34+sh.height),(0,0,0,0))
for i in range(14): pile.alpha_composite(sh,(0,pile.height-sh.height-i*34))
group([(pile,0,0)],'q243-d',pile=True)
qm_('q243-b'); sc_('q243-c')
# 244
Z=940/1468
N=40; pitch=36; lw,lh,th=48,30,7
ch=straight_chain(N,pitch,lw,lh,th); wc=wound_chain(N,pitch,lw,lh,th,R=54,turn_pitch=44,stick_len=300)
# render at higher res for tiles: redo chains at scale 2 for crispness
def scaled(o,z): return o.resize((round(o.width*z),round(o.height*z)),Image.LANCZOS)
qm_('q244-a'); sc_('q244-b'); N2=22; p2=40; lw2,lh2,th2=54,34,8
ch2=straight_chain(N2,p2,lw2,lh2,th2); wc2=wound_chain(N2,p2,lw2,lh2,th2,R=44,turn_pitch=34,stick_len=230)
one(ch2,'q244-c'); one(wc2,'q244-d')
# 245
sc_('q245-a'); one(tow(Zc(1),900),'q245-b'); one(tow(Zc(0),900),'q245-c'); qm_('q245-d')
# 246
Z=1.95
jar=toh(X(2),round(250*Z)); bowl=tow(X(3),round(390*Z))
one(bowl,'q246-a'); sc_('q246-b'); qm_('q246-c'); one(jar,'q246-d')
# 247
rw,rd=280,200; Zq=0.79
rect_=card(round(rw*Zq),round(rd*Zq),PUR,k=0.7,t=12,pat=False,rad=14)
sw=round(rw*Zq); sd=round(rd/4*Zq)
strips=[(card(sw,sd,PUR,k=0.7,t=12,pat=False,rad=4),i*(sw+6),0) for i in range(4)]
one(rect_,'q247-a'); qm_('q247-b'); sc_('q247-c'); group(strips,'q247-d')
# 248
bl=marble(138,(60,110,230)); og=marble(138,(255,140,30))
group(grid(og,[6,6,6],146,150),'q248-b',glow=True)
group(grid(bl,[6,6,2],146,150),'q248-c')
qm_('q248-a'); sc_('q248-d')
# 249
qm_('q249-d'); sc_('q249-a'); one(tow(T(2),900),'q249-b'); one(tow(T(3),900),'q249-c')
# APP1
g=card(190,230,(40,160,90),k=0.7,t=14); b=card(190,230,(50,110,220),k=0.7,t=14)
group(grid(g,[4,4,4],g.width+16,g.height+12),'q250-a'); group(grid(b,[4,4,4],g.width+16,g.height+12),'q250-b')
qm_('q250-c'); sc_('q250-d')
print(SIZES)
