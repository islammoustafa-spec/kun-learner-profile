import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g6/con')
from lib import *
S=1024; T=int(S*0.55)
# 001: tank, trough. common zoom: largest dimension -> 560
tank=cell('gridA_nobg.png',0); trough=cell('gridA_nobg.png',1)
k=620/max(max(tank.size),max(trough.size))
# make largest 620 wide (trough widest)
k=min(620/trough.width, 580/tank.height)
save(single(sc(tank,k),10**4,mode='w') if False else tile([(sc(tank,k),512,520+sc(tank,k).height/2)]),'q241-b')
save(tile([(sc(trough,k),512,520+sc(trough,k).height/2)]),'q241-c')
# 006: beaker, dish
bk=cell('gridA_nobg.png',2); dish=cell('gridA_nobg.png',3)
k=min(620/dish.width, 580/bk.height)
save(tile([(sc(bk,k),512,520+sc(bk,k).height/2)]),'q246-a')
save(tile([(sc(dish,k),512,520+sc(dish,k).height/2)]),'q246-d')
# 002 whole bar, 007 sack/tube
bar=cell('gridB_nobg.png',0); pc=cell('gridB_nobg.png',1)
sack=cell('gridB_nobg.png',2); tube=cell('gridB_nobg.png',3)
k=min(620/bar.width,1)  # bar 620 wide
save(tile([(sc(bar,k),512,520+sc(bar,k).height/2)]),'q242-d')
# four pieces row: piece scaled so that bar:piece ratio from grid is kept
kp=k*1.0
p=sc(pc,kp); gap=int(p.width*0.35); n=4; tot=n*p.width+(n-1)*gap
x0=512-tot/2; objs=[(p,x0+p.width/2+i*(p.width+gap),520+p.height/2) for i in range(n)]
save(tile(objs),'q242-a')
k=min(560/sack.height,620/sack.width); 
# keep sack vs tube relative sizes from grid
k2=min(580/tube.height,k)
save(tile([(sc(sack,k2),512,520+sc(sack,k2).height/2)]),'q247-a')
save(tile([(sc(tube,k2),512,520+sc(tube,k2).height/2)]),'q247-d')
