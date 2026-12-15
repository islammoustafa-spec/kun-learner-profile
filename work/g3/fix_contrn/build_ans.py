import sys, random, json
sys.path.insert(0,'/home/user/kun-learner-profile/work/g3/fix_contrn')
from build import *
G={1:'g3con_ic1.png',2:'g3con_ic2.png',3:'g3con_ic3.png',4:'g3con_ic4.png',5:'g3con_ic5.png',6:'g3con_ic6.png'}
SPAN=910; P=1.03
sheet=json.load(open(R+'work/sheet3.json'))
def sym(kind):
    ob=objsize(G[4],2 if kind=='scale' else 3)
    k=(560/ob[1]) if kind=='qmark' else (620/ob[0])
    cv,_=single_glass(G[4],2 if kind=='scale' else 3,k,cy=500 if kind=='qmark' else 520); return cv
def spoon_rot(o,a): return o.rotate(a,expand=True,resample=Image.BICUBIC)
def trim(o):
    bb=o.getchannel('A').point(lambda v:255 if v>10 else 0).getbbox(); return o.crop(bb)
def pile_beads(ic,N,cx=512,cy=520):
    cv=canvas(); w,h=ic.size
    rows=[3,2,3] if N==8 else [4,4,3]
    pos=[]; dy=h*0.78
    for ri,n in enumerate(rows):
        for k in range(n): pos.append((cx+(k-(n-1)/2)*w*0.97, cy-dy+ri*dy*0.95, ri))
    for x,y,ri in pos: shadow(cv,x-w/2,y+h/2,w,60,hh=int(h*.1))
    for x,y,ri in sorted(pos,key=lambda p:p[2]): paste(cv,ic,x-w/2,y-h/2)
    return cv
def pile_spoons(ic,N,seed=3,cx=512,cy=520):
    import pickle
    sp=pickle.load(open('/tmp/claude-0/s/365946204365/scratchpad/sp2.pkl','rb'))[3]
    cv=canvas(); random.seed(5); S=0.33
    rows=[3,3,3,2]; items=[]
    for ri,n in enumerate(rows):
        for j in range(n):
            o=sp.resize((int(sp.width*S),int(sp.height*S)),Image.LANCZOS)
            if (j+ri)%2: o=o.transpose(Image.FLIP_LEFT_RIGHT)
            o=o.rotate(random.uniform(-12,12),expand=True,resample=Image.BICUBIC)
            x=cx+(j-(n-1)/2)*(o.width*1.1)+random.uniform(-10,10)+(ri%2)*24-12; y=cy+(ri-1.5)*(o.height*1.3)
            items.append((x,y,o))
    for x,y,o in items: shadow(cv,x-o.width/2,y+o.height*0.35,o.width*0.9,30,hh=10)
    for x,y,o in items: paste(cv,o,x-o.width/2,y-o.height/2)
    return cv
def tiles_rows(spec):
    N=spec['N']; k=min(spec.get('k',1.0),1.28)
    ed=80 if spec.get('rot') is not None else False; top=icon(G[spec['g']],spec['top'],edge=ed); bot=icon(G[spec['g']],spec['bot'],edge=ed)
    if spec.get('rot'): top=trim(spoon_rot(top,spec['rot'])); bot=trim(spoon_rot(bot,spec['rot']))
    lc=SPAN/k; w=lc/(1+P*(N-1))
    top=scaled(top,w/top.width); bot=scaled(bot,top.width/bot.width)
    out={}
    def mk(ic,mode):
        pitch=ic.width*P
        if mode=='compact': return row(ic,N,pitch)
        if mode=='spread': return row(ic,N,(SPAN-ic.width)/(N-1))
        if mode=='pile_beads': return pile_beads(ic,N)
        if mode=='pile_spoons': return pile_spoons(ic,N)
    out['top']=mk(top,spec['topmode']); out['bottom']=mk(bot,spec['botmode'])
    return out
SPEC={
 'G3-CON-001':dict(N=6,g=1,top=0,bot=1,k=1.5,topmode='compact',botmode='spread'),
 'G3-CON-002':dict(N=8,g=1,top=2,bot=3,k=1.5,topmode='spread',botmode='compact'),
 'G3-CON-003':dict(N=9,g=2,top=0,bot=1,k=1.7,topmode='compact',botmode='spread'),
 'G3-CON-004':dict(N=10,g=2,top=2,bot=3,k=1.4,topmode='spread',botmode='compact'),
 'G3-CON-005':dict(N=8,g=3,top=0,bot=1,k=1.0,topmode='compact',botmode='pile_beads'),
 'G3-CON-006':dict(N=11,g=3,top=2,bot=3,k=1.0,rot=40,topmode='pile_spoons',botmode='compact'),
 'G3-CON-APP1':dict(N=7,g=4,top=0,bot=1,k=1.5,topmode='spread',botmode='compact'),
}
def liquid(item):
    if item=='G3-CON-007':
        bw,bh=objsize(G[5],1); cw,ch=objsize(G[5],0)
        kb=700/bh; kc=(700/1.8)/ch
        return {'cup':single_glass(G[5],0,kc,cy=560)[0],'bottle':single_glass(G[5],1,kb,cy=520)[0]}
    if item=='G3-CON-008':
        pw,ph=objsize(G[5],2); tw,th=objsize(G[5],3)
        kt=800/tw; kp=(800/1.8)/pw
        return {'jug':single_glass(G[5],2,kp,cy=520)[0],'tray':single_glass(G[5],3,kt,cy=540)[0]}
    if item=='G3-CON-009':
        bw,bh=objsize(G[6],0); pw,ph=objsize(G[6],1)
        kp=760/pw; kb=(760/1.8)/bw
        return {'ball':single_glass(G[6],0,kb,cy=540)[0],'pancake':single_glass(G[6],1,kp,cy=540)[0]}
def key_of(text):
    t=text.lower()
    if 'same' in t: return 'scale'
    if 'cannot' in t: return 'qmark'
    if 'top row' in t: return 'top'
    if 'bottom row' in t: return 'bottom'
    if 'tall bottle' in t: return 'bottle'
    if 'wide tray' in t: return 'tray'
    if 'cup' in t: return 'cup'
    if 'jug' in t: return 'jug'
    if 'flat pancake' in t: return 'pancake'
    if 'ball' in t: return 'ball'
    raise Exception(t)
if __name__=='__main__':
    ids=sys.argv[1:] or sheet['families']['CON']
    for i in ids:
        d=sheet['items'][i]; q=d['Question picture'].replace('.webp','')
        pics=tiles_rows(SPEC[i]) if i in SPEC else liquid(i)
        pics['scale']=sym('scale'); pics['qmark']=sym('qmark')
        for L in 'ABCD':
            kk=key_of(d[f'{L} answer text (English)']); save(pics[kk],f'{q}-{L.lower()}')
