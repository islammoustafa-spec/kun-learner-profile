import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g9/equ')
import scenes3 as s3
from scenes3 import *
OUT='/home/user/kun-learner-profile/output/grade 10/EQU/'
boulder,capsule,cyl,carton=icons(R+'g10equ_icons_nobg.png')
s3.drum=carton; s3.jerry=cyl   # scene() picks these
GEO['g10equ_bal130']=[(698,1163,408,84),(1877,1163,420,84)]
for k,v in GEO.items(): s3.GEO[k]=v
def bgimg(bg):
    return R+bg+'.png'
# q: (bg,nl,nr,cyl?,wl,wr,only_w_right)
SC={122:('g9equ_bal122',11,0,True,0.9,2.0,True),   # G10-002 mountain pass -> reuse bal123 below
}
SC={
 122:('g9equ_bal123',11,0,True,0.9,2.0,True),
 123:('g9equ_bal004b',15,0,True,0.9,2.0,True),
 124:('g9equ_bal005',9,4,False,0.9,1.6,False),
 125:('g9equ_bal006',13,6,False,0.9,1.6,False),
 126:('g9equ_bal007',16,7,False,0.9,1.6,False),
 127:('g9equ_bal008',15,8,False,0.9,1.6,False),
 128:('g9equ_bal009',22,10,False,0.9,1.6,False),
 129:('g9equ_bal130',19,13,False,0.9,1.6,False),
 130:('g10equ_bal130',6,3,False,0.9,1.6,False),
}
def scene001():
    bg='g9equ_bal122'; gl,gr=GEO[bg]
    im=Image.open(R+bg+'.png').convert('RGB'); base=im.copy()
    fl=2*halfchord(gl,gl[1]+F*gl[3]); fr=2*halfchord(gr,gr[1]+F*gr[3])
    def w(ic,h): return ic.width*h/ic.height
    Hs={'b1':330,'b2':250,'b3':350,'cap':340}   # 2750, 1625, 3100 boulders, capsule
    sL=(w(boulder,Hs['b1'])+w(boulder,Hs['b2']))*1.06
    sR=(w(boulder,Hs['b3'])+w(capsule,Hs['cap']))*1.06
    s=min(fl/sL,fr/sR,1.0)
    pl,_=group(im,gl,[(boulder,Hs['b1']*s),(boulder,Hs['b2']*s)],fl)
    pr,_=group(im,gr,[(boulder,Hs['b3']*s),(capsule,Hs['cap']*s)],fr)
    draw(im,pl); draw(im,pr)
    for g in (gl,gr): restore_rim(im,base,g)
    return im,dict(s=s)
def scene2(bg,nl,nr,jar,wl,wr,ow,cols,cap=260):
    gl,gr=GEO[bg]; main=cyl if jar else carton
    im=Image.open(R+bg+'.png').convert('RGB'); base=im.copy()
    units=max(min(cols,nl)+wl+0.08,(min(cols,nr)+wr+0.08) if not ow else wr)
    dw=fit_dw((gl,gr),units,cap=cap)
    pl,l0,l1=stack(im,gl,main,nl,dw,[(weight,dw*wl)],cols=cols)
    pr,r0,r1=stack(im,gr,main,0 if ow else nr,dw,[(weight,dw*wr)],cols=cols)
    draw(im,pl); draw(im,pr)
    for g in (gl,gr): restore_rim(im,base,g)
    return im,dict(dw=round(dw),cols=cols)
def build(qs):
    for q in qs:
        if q==121: im,info=scene001()
        else:
            bg,nl,nr,jar,wl,wr,ow=SC[q]
            s3.R=R
            cols=6 if jar else min(5,-(-nl//3)); im,info=scene2(bg,nl,nr,jar,wl,wr,ow,cols)
        print(q,info)
        save(im,OUT+'q%d.webp'%q)
        im.resize((1672,941),Image.LANCZOS).save('/tmp/claude-0/s/365946204365/scratchpad/g10_%d.png'%q)
if __name__=='__main__':
    build([int(a) for a in sys.argv[1:]] or [121]+list(SC))
