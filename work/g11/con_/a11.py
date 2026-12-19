import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g11/con_')
from s11 import *
def sc_(n): one(SCALE,n,w=900)
def qm_(n): one(QM,n,h=800)
def tilt(th,l,r): return tow(scale_rig(th,left=l,right=r),900)
A=lambda i: gcell('g9con_gridA_nobg.png',i)
# 241
cup=toh(tint(swap_rb(A(1)),1.6,1.25,1.0),215); jug=toh(A(3),700)
sc_('q241-a'); qm_('q241-d'); one(jug,'q241-c')
group(grid(cup,[4,4],cup.width+30,cup.height+16),'q241-b')
# 242
blk,pud=wax_pair()
one(tilt(-10,(blk,0,6),(pud,0,6)),'q242-a'); one(tilt(10,(blk,0,6),(pud,0,6)),'q242-b'); qm_('q242-c'); sc_('q242-d')
# 243
d=100; ca=counter(d,CB,k=0.85,t=12); cb=counter(d,CY); pit=112
row=Image.new('RGBA',(pit*15+ca.width,ca.height),(0,0,0,0))
for i in range(16): row.alpha_composite(ca,(i*pit,0))
row=tow(row,900)
ring=Image.new('RGBA',(900,560),(0,0,0,0)); cx,cy,rx,ry=450,270,355,215
pts=[(cx+rx*math.cos(2*math.pi*i/16+math.pi/2),cy+ry*math.sin(2*math.pi*i/16+math.pi/2)) for i in range(16)]
cbb=tow(cb,150)
for x,y in sorted(pts,key=lambda p:p[1]): ring.alpha_composite(cbb,(int(x-cbb.width/2),int(y-cbb.height/2)))
ring=ring.crop(ring.getchannel('A').getbbox())
one(row,'q243-a'); qm_('q243-b'); sc_('q243-c'); one(ring,'q243-d')
# 244
N=12; p=76; lw,lh,th=100,62,13
ch=straight_chain(N,p,lw,lh,th); wc,ext=wavy_chain(N,p,lw,lh,th,amp=75,wl=330)
f=900/ch.width; print('chain',ch.size,wc.size)
qm_('q244-a'); sc_('q244-b'); one(tow(ch,900),'q244-c'); one(sc(wc,f),'q244-d')
# 245
L=toh(tint_water(lump()),500); P=toh(tint_water(pieces()),500)
Lh=toh(raise_water(lump(),70),500); Ph=toh(raise_water(pieces(),70),500)
def pair(l,r): return [(l,0,0),(r,l.width+30,0)]
sc_('q245-a'); group(pair(L,Ph),'q245-b'); group(pair(Lh,P),'q245-c'); qm_('q245-d')
# 246
bt=bottle(700); bw=bowl(900)
one(bw,'q246-a'); sc_('q246-b'); qm_('q246-c'); one(bt,'q246-d',glow=True)
# 247
s=250; sq=plane(rect(s,s),TEAL,k=0.7,t=10,rnd=3,gloss=0.3); bt_=tri_big(s); z=860/bt_.width
one(sc(sq,z),'q247-a'); qm_('q247-b'); sc_('q247-c'); one(sc(bt_,z),'q247-d')
# 248
cw,cd=66,80; g=card(cw,cd,(30,150,160),k=0.7,t=10); b=card(cw,cd,(140,90,205),k=0.7,t=10)
z=2.1; g2=sc(g,z); b2=sc(b,z)
group(grid(g2,[6,6,6],g2.width+14,g2.height+12),'q248-b',glow=True)
group(grid(b2,[5,5,5],b2.width+14,b2.height+12),'q248-c')
qm_('q248-a'); sc_('q248-d')
# 249
jg=jar(210,False,seed=3); jr=jar(210,True,seed=5)
qm_('q249-d'); sc_('q249-a'); one(tilt(10,(jg,0,4),(jr,0,4)),'q249-b'); one(tilt(-10,(jg,0,4),(jr,0,4)),'q249-c')
# APP1
cw,cd=84,104; g=solar(cw,cd,SOL1,k=0.7,t=10); b=solar(cw,cd,SOL2,k=0.7,t=10); z=2.3; g2=sc(g,z); b2=sc(b,z)
group(grid(g2,[4,4,3],g2.width+16,g2.height+14),'q250-a'); group(grid(b2,[4,4,3],g2.width+16,g2.height+14),'q250-b')
qm_('q250-c'); sc_('q250-d')
print(SIZES)
