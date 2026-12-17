import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g9/equ')
from scenes3 import *
SP='/tmp/claude-0/s/365946204365/scratchpad/'
SC={ # q: (bg,nl,nr,jar,wl,wr,only_w_right)
 122:('g9equ_bal122',9,0,True,0.95,2.0,True),
 123:('g9equ_bal123',12,0,True,0.95,2.0,True),
 124:('g9equ_bal004b',8,3,False,0.9,1.4,False),
 125:('g9equ_bal005',11,5,False,0.9,1.4,False),
 126:('g9equ_bal006',14,6,False,0.9,1.4,False),
 127:('g9equ_bal007',13,7,False,0.9,1.4,False),
 128:('g9equ_bal008',20,9,False,0.9,1.4,False),
 129:('g9equ_bal009',17,12,False,0.9,1.4,False),
 130:('g9equ_bal130',4,2,False,0.9,1.4,False),
}
def run(qs):
    for q in qs:
        bg,nl,nr,jar,wl,wr,ow=SC[q]
        im,info=scene(q,bg,nl,nr,jar,wl,wr,only_weight_right=ow)
        print(q,{k:(round(v,1) if not isinstance(v,tuple) else tuple(round(x) for x in v)) for k,v in info.items()})
        im.resize((1672,941),Image.LANCZOS).save(SP+'n%d.png'%q)
        yield q,im
if __name__=='__main__':
    qs=[int(a) for a in sys.argv[1:]] or list(SC)
    for q,im in run(qs): pass
