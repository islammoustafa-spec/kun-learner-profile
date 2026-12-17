from math import *
RB=lambda p:(p[1]-.5,p[0]+.5)   # fold along y=x+.5
def item(n):
    # n: 1..9 -> ids 001..009, 10 -> APP1, 0 -> WE
    if n==0:
        return dict(F=[(0,0),(0,1),(1,1)],folds=[RD],holes=[circ(.27,.62,.09)],col=BLU,dash=[((0,0),(1,1))],wrong=[RX(.5)])
    if n==1:
        F=[(0,0),(.5,0),(.5,1),(0,1)]
        half=[(.5,.52),(.38,.52),(.38,.72),(.5,.72)]   # half-square on the fold
        return dict(F=F,folds=[RX(.5)],holes=[heart(.2,.3,.11),half],col=LAV,dash=[((.5,0),(.5,1))],wrong=[RY(.5)])
    if n==2:
        return dict(F=[(0,0),(0,1),(1,1)],folds=[RD],holes=[star(.3,.55,.11)],col=BLU,dash=[((0,0),(1,1))],wrong=[RX(.5)])
    if n==3:
        qc=clip_half(clip_half(circ(.5,.5,.17),'x',.5,'<'),'y',.5,'>')
        return dict(F=Fq,folds=[RX(.5),RY(.5)],holes=[qc,star(.17,.68,.09)],col=PNK,dash=[((.5,.5),(.5,1)),((0,.5),(.5,.5))],wrong='tr')
    if n==4:
        return dict(F=[(0,0),(0,1),(.5,.5)],folds=[RD,RA],holes=[sq(.10,.60,.06),circ(.19,.5,.055)],col=YEL,dash=[((0,0),(.5,.5)),((.5,.5),(0,1))],wrong='hv')
    if n==5:
        return dict(F=[(0,.5),(.25,.5),(.25,1),(0,1)],folds=[RX(.5),RY(.5),RX(.25)],holes=[circ(.075,.72,.05)],col=ORA,dash=[((.25,.5),(.25,1)),((0,.5),(.25,.5))],wrong='T')
    if n==6:
        return dict(F=[(0,.5),(.5,.5),(0,1)],folds=[RX(.5),RY(.5),RA],holes=[heart(.17,.68,.075)],col=PNK,dash=[((0,.5),(.5,.5)),((.5,.5),(0,1))],wrong='diag4')
    if n==7:
        return dict(F=[(0,.75),(.25,.75),(.25,1),(0,1)],folds=[RX(.5),RY(.5),RX(.25),RY(.75)],holes=[sq(.08,.86,.04)],col=GRN,dash=[((.25,.75),(.25,1)),((0,.75),(.25,.75))],wrong='T')
    if n==8:
        return dict(F=[(0,.75),(.25,.75),(.25,1),(0,1)],folds=[RX(.5),RY(.5),RX(.25),RY(.75)],holes=[tri(.07,.82,.04),star(.17,.925,.05)],col=TEA,dash=[((.25,.75),(.25,1)),((0,.75),(.25,.75))],wrong='T')
    if n==9:
        return dict(F=[(0,.5),(.25,.75),(0,1)],folds=[RX(.5),RY(.5),RA,RB],holes=[circ(.075,.75,.045)],col=LAV,dash=[((0,.5),(.25,.75)),((.25,.75),(0,1))],wrong='w9')
    if n==10:
        return dict(F=[(0,0),(.5,0),(.5,1),(0,1)],folds=[RX(.5)],holes=[diamond(.22,.5,.09)],col=ORA,dash=[((.5,0),(.5,1))],wrong=[RY(.5)])
