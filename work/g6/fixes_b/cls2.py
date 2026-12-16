import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g6/cls')
from make6 import *
import shutil
OLD='/home/user/kun-learner-profile/work/g6/fixes_b/old/'
def backup(path):
    d=OLD+os.path.relpath(path,'/home/user/kun-learner-profile/output/grade 6/').replace('/','__')
    if not os.path.exists(d): shutil.copy(path,d)
def prep(t,k,rng):
    n,dg=variants(t)[k%len(variants(t))]; im=icon(n)
    if dg: im=hue(im,dg)
    im=im.crop(im.split()[3].point(lambda v:255 if v>8 else 0).getbbox())
    w,h=im.size; s=1.0/np.sqrt(w*h)*300; im=im.resize((int(w*s),int(h*s)),Image.LANCZOS)
    if rng.random()<0.5 and not t.startswith('tri'): im=im.transpose(Image.FLIP_LEFT_RIGHT)
    a=rng.uniform(-ROT.get(t,8),ROT.get(t,8))*0.6
    if a: im=im.rotate(a,expand=True,resample=Image.BICUBIC)
    return im
def make2(spec,c,r,cw,ch,seed,fill=0.9,jit=0.03):
    rng=random.Random(seed); N=sum(s[1] for s in spec)
    cells=[(i,j) for i in range(c) for j in range(r)]; rng.shuffle(cells); cells=cells[:N]
    seq=[]
    for types,cnt,sc,g in spec:
        for q in range(cnt): seq.append((g,types[q%len(types)],q))
    rng.shuffle(seq); items=[]
    for (g,t,q),(i,j) in zip(seq,cells):
        im=prep(t,q,rng); s=min(fill*cw/im.width,fill*ch/im.height)
        items.append(dict(g=g,t=t,raw=im,fit=s,x=(i+.5)*cw+rng.uniform(-jit,jit)*cw,y=(j+.5)*ch+rng.uniform(-jit,jit)*ch))
    mins={}
    for it in items: mins[it['t']]=min(mins.get(it['t'],9),it['fit'])
    # types of the same family-in-group share a scale: use min over the whole group
    gm={}
    for it in items: gm[it['g']]=min(gm.get(it['g'],9),mins[it['t']])
    for it in items:
        s=gm[it['g']]; it['sp']=it['raw'].resize((max(1,int(it['raw'].width*s)),max(1,int(it['raw'].height*s))),Image.LANCZOS)
    return items
TILE={261:(3,3,1.1),262:(4,3,1.0),263:(3,3,1.25),264:(3,3,1.1),265:(4,3,0.9),266:(3,4,1.5),267:(4,4,1.0),268:(3,3,1.2),269:(3,4,1.6),270:(3,2,1.0)}
def tile_items(q):
    spec,_=SPEC[q]; c,r,asp=TILE[q]; cw=300*asp; ch=300
    return make2(spec,c,r,cw,ch,q), (int(c*cw),int(r*ch))
def answers2(q):
    items,size=tile_items(q); PADX=200
    sz=(size[0]+2*PADX,size[1]+2*PADX)
    its=[dict(i,x=i['x']+PADX,y=i['y']+PADX) for i in items]
    al=np.asarray(render(its,sz).split()[3])>20; gl=hull_line(al,44,16); bb=gl.split()[3].getbbox()
    k=TARGET_/max(bb[2]-bb[0],bb[3]-bb[1]); print(q,'k',round(k,3),bb)
    for part in KEY[q].split('|'):
        L,v=part.split()
        if v in('same','q'): continue
        gs,_,line=v.partition(':'); sel=its if gs=='all' else [i for i in its if str(i['g']) in gs.split(',')]
        t=tile_of(sel,its,sz,k,line or None); p=OD+f'q{q}-{L.lower()}.webp'; backup(p); t.save(p,'WEBP',quality=92)
TARGET_=870
def scene2(q):
    bg,quad,inner,size=scene_geom(q); spec,force=SPEC[q]; N=sum(s[1] for s in spec); c,r=grid_(N,force)
    items=make2(spec,c,r,size[0]/c,size[1]/r,q,fill=0.88)
    lay=render_with_shadow(items,size); out=warp_onto(bg,lay,inner)
    p=OD+f'q{q}.webp'; backup(p); out.save(p,'WEBP',quality=90)
if __name__=='__main__':
    for q in map(int,sys.argv[2:]):
        (answers2 if sys.argv[1]=='ans' else scene2)(q)
