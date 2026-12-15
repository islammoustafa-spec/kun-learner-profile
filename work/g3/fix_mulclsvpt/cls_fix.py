import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g3/cls')
from answers import *
import math
M=36; LW=13
def pack(items,c,gapf=0.10):
    n=len(items)
    if n==0: return []
    cw=max(i['sp'].width for i in items); ch=max(i['sp'].height for i in items)
    cw=int(cw*(1+gapf)); ch=int(ch*(1+gapf))
    rows=math.ceil(n/c); cols=math.ceil(n/rows)
    out=[]; idx=0
    for r in range(rows):
        cnt=min(cols,n-idx) if r<rows-1 else n-idx
        # balance: last row may be shorter, centre it
        for j in range(cnt):
            it=dict(items[idx]); it['x']=(j-(cnt-1)/2)*cw; it['y']=(r-(rows-1)/2)*ch; out.append(it); idx+=1
    return out
def order(items,r):
    its=sorted(items,key=lambda i:i['y']); n=len(its); per=math.ceil(n/r); res=[]
    for k in range(0,n,per): res+=sorted(its[k:k+per],key=lambda i:i['x'])
    return res
def tile(sel_items,gold,k,c):
    P=pack(sel_items,c); S=(3000,2400)
    for it in P: it['x']+=S[0]/2; it['y']+=S[1]/2
    lay=render_with_shadow(P,S)
    if gold:
        al=np.asarray(render(P,S).split()[3])>20; gl=hull_line(al,M,LW); lay.alpha_composite(gl)
    bb=lay.split()[3].point(lambda x:255 if x>3 else 0).getbbox(); lay=lay.crop(bb)
    return lay
def do(q):
    items,size=items_for(q); N=len(items)
    FIX={241:2,242:3,243:3,244:3,245:3,246:3,247:4,248:3,249:4,250:3}
    best=None
    for cc in ([FIX[q]] if FIX.get(q) else range(2,min(N,6)+1)) if False else [FIX[q]]:
        pass
    for cc in [FIX[q]] if q in FIX else range(2,min(N,6)+1):
        rr=math.ceil(N/cc); its=order(items,rr); fl=tile(its,True,1,cc); kk=min(630/fl.width,590/fl.height)
        if best is None or kk>best[0]: best=(kk,cc,its,fl)
    k,c,items,full=best; print(q,N,c,'k',round(k,3),full.size)
    for part in KEY[q].split('|'):
        L,v=part.split()
        if v=='same': t=scale_tile()
        else:
            lay=full if v=='all' else tile([i for i in items if i['g']==int(v)],False,1,c)
            kk=k
            if v!='all':
                m=max(lay.width,lay.height)*k
                if m<330: kk=k*min(2.2,330/m)
            lay=lay.resize((max(1,int(lay.width*kk)),max(1,int(lay.height*kk))),Image.LANCZOS)
            t=Image.new('RGB',(1024,1024),(242,242,242)); t.paste(lay,((1024-lay.width)//2,(1024-lay.height)//2),lay)
        t.save(OUT+f'CLS/q{q}-{L.lower()}.webp','WEBP',quality=92)
    return k
if __name__=='__main__':
    for q in map(int,sys.argv[1:]): do(q)
