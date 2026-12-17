import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g9/equ')
from comp import *
OUT='/home/user/kun-learner-profile/output/grade 9/EQU/'
S=2.56
drum,weight,jerry,chest=icons(R+'g9equ_icons1_nobg.png')
# id: (q, bg, cxL, cxR, base_y, dw, nL, nR, side)
D={
 4:('q124','g9equ_bal004b.png',(248,748,442,66),3,8,False),
}
CFG={ # q: bg, cxL, cxR, base, dw, nL, nR, sideL, sideR  (coords in 1000px scale)
 124:('g9equ_bal004b',248,748,443,64,8,3,False,False),
 125:('g9equ_bal005',243,757,425,66,11,5,False,False),
 126:('g9equ_bal006',260,740,436,64,14,6,False,False),
 127:('g9equ_bal007',258,738,455,64,13,7,False,False),
 128:('g9equ_bal008',248,752,450,58,20,9,True,False),
 129:('g9equ_bal009',270,732,447,62,17,12,False,False),
}
CFG[130]=('g9equ_bal130',248,755,470,64,4,2,False,False)
JC={122:('g9equ_bal122',263,740,468,70,9,0),}
def renderJ(q):
    bg,cl,cr,by,dw,nl,nr=JC[q]
    im=Image.open(R+bg+'.png').convert('RGB'); dwp=dw*S
    pan(im,cl*S,by*S,jerry,nl,[(weight,dwp*0.95)],dwp)
    pan(im,cr*S,by*S,jerry,nr,[(weight,dwp*1.9)],dwp)
    return im
def render(q,out=None,tag=''):
    bg,cl,cr,by,dw,nl,nr,sl,sr=CFG[q]
    im=Image.open(R+bg+'.png').convert('RGB')
    dwp=dw*S
    ws=dwp*0.95; wb=dwp*1.45
    pan(im,cl*S,by*S,drum,nl,[(weight,ws)],dwp,side=sl)
    pan(im,cr*S,by*S,drum,nr,[(weight,wb)],dwp,side=sr)
    return im
if __name__=='__main__':
    for q in map(int,sys.argv[1:]):
        im=render(q); im.resize((1672,941),Image.LANCZOS).save(f'/tmp/claude-0/s/365946204365/scratchpad/s{q}.png')

def renderS():
    im=Image.open(R+'g9equ_bal121.png').convert('RGB')
    camel,falcon,oryx,sack=icons(R+'g9equ_icons2_nobg.png')
    def put(ic,w,x,y):
        ic=sized(ic,w*S); shadow(im,x*S,y*S,w*S,120)
        im.paste(ic,(int(x*S-ic.width/2),int(y*S-ic.height)),ic)
    by=488
    put(camel,150,257-62,by); put(falcon,95,257+105,by+6)
    put(oryx,130,745-70,by); put(chest,120,745+88,by+4)
    return im
def render3():
    bg='g9equ_bal123'; im=Image.open(R+bg+'.png').convert('RGB'); dwp=70*S
    pan(im,253*S,468*S,jerry,12,[(weight,dwp*0.95)],dwp)
    pan(im,745*S,468*S,jerry,0,[(weight,dwp*2.0)],dwp)
    return im
