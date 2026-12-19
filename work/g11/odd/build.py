import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g11/odd')
from lib11 import *
G=lambda n:R+n
def objs_ai(n,pre=None): return grid_objs(G(n),pre)
def sets():
    s={}
    s['q21']=objs_ai('g11odd_g21nb.png')
    s['q22']=[sphere3d(300),cylinder3d(240,330),cone3d(270,330),cube3d(230)]
    s['q23']=[tiles(2,2,100,14),tiles(3,3,100,14),tiles(4,4,100,14),tiles(3,4,100,14)]
    s['q24']=[bevel_poly([(0,0),(280,0),(280,280),(0,280)],(40,120,220)),bevel_poly([(135,0),(270,190),(135,380),(0,190)],(50,170,70)),kite(270,390,(140,60,190)),bevel_poly([(0,0),(400,0),(400,240),(0,240)],(240,140,30))]
    s['q25']=[bevel_poly([(0,0),(270,0),(270,270),(0,270)],(40,120,220)),regpoly(6,165,(50,170,70)),regpoly(3,190,(140,60,190)),regpoly(5,165,(240,140,30))]
    s['q26']=objs_ai('g11odd_g26nb.png')
    s['q27']=objs_ai('g11odd_g27nb.png',cloud_pre)
    s['q28']=[pie(300,2,1),cells(390,90,10,1,5),cells(300,300,10,10,50,lwu=2),cells(390,90,10,1,4)]
    s['q29']=[graph(350,k) for k in ['curve','steep','gentle','line']]
    s['q30']=objs_ai('g11odd_g30nb.png')
    return s
ANS={'q21':[0,1,2,3],'q22':[1,2,3,0],'q23':[2,3,0,1],'q24':[3,0,1,2],'q25':[0,1,2,3],'q26':[1,2,3,0],'q27':[2,3,0,1],'q28':[3,0,1,2],'q29':[0,1,2,3],'q30':[1,2,3,0]}
BASE={'q21':('g9odd_q27',1),'q22':('g10odd_q21',1),'q23':('g10odd_q22',1),'q24':('g10odd_blank23',0),'q25':('g10odd_blank24',0),'q26':('g10odd_q25',1),'q27':('g10odd_q26',1),'q28':('g10odd_q27',1),'q29':('g10odd_blank28',0),'q30':('g10odd_blank29',0)}
FILL={'q24':(0.88,0.88)}
EACH={'q21','q26','q27','q30'}
if __name__=='__main__':
    only=sys.argv[1:] or list(BASE)
    S=sets()
    for q in only:
        name,need=BASE[q]; rc=rects(name)
        base=Image.open(G(name+'.png')).convert('RGBA')
        if need: base=clean(base,rc,17)
        fw,fh=FILL.get(q,(0.8,0.7) if q in EACH else (0.92,0.8))
        im=fill_cards(base,S[q],rc,fw,fh,each=(q in EACH))
        save_scene(im,q)
        order=ANS[q]; objs=[S[q][i] for i in order]
        # answers: scale AI objs by common raw scale (already same relative scale)
        tiles_out(objs,q,'abcd',0.62,each=(q in EACH))
        print(q,'done')
