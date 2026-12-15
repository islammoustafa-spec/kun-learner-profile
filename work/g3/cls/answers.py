import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g3/cls')
from scene import *
KEY={241:'A all|B 0|C 1|D same',242:'A 0|B 1|C same|D all',243:'A 0|B same|C all|D 1',244:'A same|B all|C 0|D 1',
245:'A all|B 0|C 1|D same',246:'A 0|B 1|C same|D all',247:'A 1|B same|C all|D 0',248:'A same|B all|C 0|D 1',
249:'A all|B 0|C 1|D same',250:'A 0|B 1|C same|D all'}
F=0.88; TARGET=640; PAD=80
def compact(items,size):
    cx=np.mean([i['x'] for i in items]); cy=np.mean([i['y'] for i in items]); out=[]
    for it in items:
        d=dict(it); d['x']=size[0]/2+(it['x']-cx)*F; d['y']=size[1]/2+(it['y']-cy)*F; out.append(d)
    return out
def tile_of(sel,items,size,k,gold):
    lay=render_with_shadow(sel,size)
    if gold:
        al=np.asarray(render(items,size).split()[3])>20; gl=hull_line(al,44,16); lay.alpha_composite(gl)
    bb=lay.split()[3].point(lambda x:255 if x>3 else 0).getbbox(); lay=lay.crop(bb)
    if not gold:
        m=max(lay.size); k=min(max(k,min(1.8*k,330/m)),560/m)
    lay=lay.resize((max(1,int(lay.width*k)),max(1,int(lay.height*k))),Image.LANCZOS)
    c=Image.new('RGB',(1024,1024),(242,242,242)); c.paste(lay,((1024-lay.width)//2,(1024-lay.height)//2),lay); return c
def scale_tile():
    s=icon('scale'); w=620; s=s.resize((w,int(s.height*w/s.width)),Image.LANCZOS)
    big=Image.new('RGBA',(w+100,s.height+100),(0,0,0,0)); big.alpha_composite(s,(50,50)); l=shadow(big); l.alpha_composite(big)
    bb=l.split()[3].point(lambda x:255 if x>3 else 0).getbbox(); l=l.crop(bb); c=Image.new('RGB',(1024,1024),(242,242,242)); c.paste(l,((1024-l.width)//2,(1024-l.height)//2),l); return c
def do(q):
    items,size=items_for(q); size=(size[0]+400,size[1]+400); its=compact(items,size)
    # global k from 'all' extent incl gold line
    al=np.asarray(render(its,size).split()[3])>20; gl=hull_line(al,44,16); bb=gl.split()[3].getbbox()
    k=TARGET/max(bb[2]-bb[0],bb[3]-bb[1]); print(q,'k',round(k,3),bb)
    os.makedirs(OUT+'CLS',exist_ok=True)
    for part in KEY[q].split('|'):
        L,v=part.split(); 
        if v=='same': t=scale_tile()
        elif v=='all': t=tile_of(its,its,size,k,True)
        else: t=tile_of([i for i in its if i['g']==int(v)],its,size,k,False)
        t.save(OUT+f'CLS/q{q}-{L.lower()}.webp','WEBP',quality=92)
if __name__=='__main__':
    for q in map(int,sys.argv[1:]): do(q)
