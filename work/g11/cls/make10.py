import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g11/cls')
from PIL import ImageFont
from lib10 import *
OD=OUT+'CLS/'; os.makedirs(OD,exist_ok=True); os.makedirs(OUT+'WE',exist_ok=True)
def scene_for(q,save=True):
    bg,quad,inner,size=scene_geom(q); items,size=items_for(q)
    lay=render_with_shadow(items,size)
    out=warp_onto(bg,lay,inner)
    if save: out.save(OD+f'q{q}.webp','WEBP',quality=90)
    return out
# ---------- answers ----------
F=1.0; TARGET=900; PAD=100; ASF=0.9
def compact(items,size,fx=1.0):
    cx=np.mean([i['x'] for i in items]); cy=np.mean([i['y'] for i in items]); out=[]
    for it in items:
        d=dict(it); d['x']=size[0]/2+(it['x']-cx)*F*fx; d['y']=size[1]/2+(it['y']-cy)*F; out.append(d)
    return out
def balance_tile():
    s=icon('scale'); w=800; s=s.resize((w,int(s.height*w/s.width)),Image.LANCZOS)
    big=Image.new('RGBA',(w+100,s.height+100),(0,0,0,0)); big.alpha_composite(s,(50,50)); l=shadow(big); l.alpha_composite(big)
    bb=l.split()[3].point(lambda x:255 if x>3 else 0).getbbox(); l=l.crop(bb); c=Image.new('RGB',(1024,1024),(242,242,242)); c.paste(l,((1024-l.width)//2,(1024-l.height)//2),l); return c
def qmark_tile():
    S=3; W=700; card=Image.new('RGBA',(W*S,W*S),(0,0,0,0)); d=ImageDraw.Draw(card)
    d.rounded_rectangle((0,0,W*S-1,W*S-1),radius=70*S,fill=(250,190,40,255))
    # bevel: lighter top-left rim, inner panel
    m=Image.new('L',card.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,W*S-1,W*S-1),radius=70*S,fill=255)
    dd=ndi.distance_transform_edt(np.asarray(m)>0); h=np.minimum(dd,22*S)/(22*S); h=ndi.gaussian_filter(h,6)
    gy,gx=np.gradient(h); n=np.sqrt(gx**2*4000+gy**2*4000+1); L=np.array([-.5,-.6,.62]); L/=np.linalg.norm(L)
    dif=np.clip((-gx*63/n)*L[0]+(-gy*63/n)*L[1]+(1/n)*L[2],0,1)
    base=np.array((250,190,40),float)/255; rgb=np.clip(base[None,None,:]*(0.62+0.62*dif[...,None])+0.12*np.clip(dif[...,None]-0.85,0,1)*3,0,1)
    card=Image.fromarray(np.dstack([rgb*255,np.asarray(m)]).astype('uint8'),'RGBA')
    f=ImageFont.truetype(FONT,430*S); tl=Image.new('L',card.size,0); dr=ImageDraw.Draw(tl)
    bb=dr.textbbox((0,0),'?',font=f); dr.text(((W*S-(bb[2]-bb[0]))//2-bb[0],(W*S-(bb[3]-bb[1]))//2-bb[1]),'?',font=f,fill=255)
    tl=tl.filter(ImageFilter.GaussianBlur(1))
    sh=tl.filter(ImageFilter.GaussianBlur(5*S)).point(lambda x:int(x*.5)); card.paste((120,70,0),(5*S,7*S),sh)
    glyph=Image.new('RGBA',card.size,(60,50,106,0)); glyph.putalpha(tl)
    # glyph shading (gold gradient)
    gr=np.linspace(1.15,0.85,card.size[1])[:,None,None]*np.array([60,50,106],float)[None,None,:]
    g2=Image.fromarray(np.clip(np.broadcast_to(gr,(card.size[1],card.size[0],3)),0,255).astype('uint8'),'RGB').convert('RGBA'); g2.putalpha(tl)
    card.alpha_composite(g2); card=card.resize((W,W),Image.LANCZOS)
    big=Image.new('RGBA',(W+100,W+100),(0,0,0,0)); big.alpha_composite(card,(50,50)); l=shadow(big); l.alpha_composite(big)
    bb=l.split()[3].point(lambda x:255 if x>3 else 0).getbbox(); l=l.crop(bb); c=Image.new('RGB',(1024,1024),(242,242,242)); c.paste(l,((1024-l.width)//2,(1024-l.height)//2),l); return c
def thin_line(mask,margin,width):
    from scipy.spatial import ConvexHull
    ys,xs=np.where(mask[::3,::3]); pts=np.stack([xs*3,ys*3],1); hv=pts[ConvexHull(pts).vertices]
    poly=Image.new('L',mask.shape[::-1],0); ImageDraw.Draw(poly).polygon([tuple(p) for p in hv],fill=255)
    d=ndi.distance_transform_edt(np.asarray(poly)==0); a=np.clip(width/2-np.abs(d-margin)+0.5,0,1)
    out=np.zeros(mask.shape+(4,),np.uint8); out[...,:3]=INDIGO; out[...,3]=(a*255).astype('uint8'); return Image.fromarray(out,'RGBA')
def tile_of(sel,its,size,k,line):
    lay=render_with_shadow(sel,size)
    if line:
        al=np.asarray(render(sel,size).split()[3])>20
        gl=hull_line(al,44,16) if line=='gold' else thin_line(al,40,6); lay.alpha_composite(gl)
    bb=lay.split()[3].point(lambda x:255 if x>3 else 0).getbbox(); lay=lay.crop(bb)
    lay=lay.resize((max(1,int(lay.width*k)),max(1,int(lay.height*k))),Image.LANCZOS)
    assert max(lay.size)<=960,lay.size
    c=Image.new('RGB',(1024,1024),(242,242,242)); c.paste(lay,((1024-lay.width)//2,(1024-lay.height)//2),lay); return c
ANSG={261:(4,3),262:(4,3),263:(3,3),264:(3,3),265:(4,3),266:(4,3),267:(5,3),268:(3,3),269:(3,4),270:(3,2)}
def ans_items(q,cell=250):
    import lib10; lib10.JIT=.035
    spec,_=SPEC[q]; spec=[(a,b,min(c_,1.0),d) for a,b,c_,d in spec]; N=sum(s[1] for s in spec); c,r=ANSG[q]; W,H=c*cell,r*cell; best=None
    for sd in range(q*7,q*7+300):
        its=make(spec,W,H,sd,cell*ASF,(c,r))
        bs=[(i['x']-i['sp'].width*.43,i['y']-i['sp'].height*.43,i['x']+i['sp'].width*.43,i['y']+i['sp'].height*.43) for i in its]
        if any(A[0]<B[2] and B[0]<A[2] and A[1]<B[3] and B[1]<A[3] for x,A in enumerate(bs) for B in bs[x+1:]): continue
        rows={}
        for it in its: rows.setdefault(int(it['y']/cell),[]).append(it['g'])
        mono=sum(1 for v in rows.values() if len(v)>=3 and len(set(v))==1)
        sc=mono*6+sum(1 for a_ in range(N) for b_ in range(a_+1,N) if its[a_]['g']==its[b_]['g'] and ((its[a_]['x']-its[b_]['x'])**2+(its[a_]['y']-its[b_]['y'])**2)**.5<1.3*cell)
        if best is None or sc<best[0]: best=(sc,its)
        if sc<=N//3 and sd>q*7+15: break
    return best[1],(W,H)
def pack(sprs,avail,kmax=None,seed=0,full=False):
    """sprs: list of dict(g,sp). grid pack to fill avail x avail. returns items(x,y,sp scaled), k"""
    N=len(sprs); mw=max(s['sp'].width for s in sprs)*1.05; mh=max(s['sp'].height for s in sprs)*1.05
    best=None
    for c in range(1,7):
        for r in range(1,7):
            if c*r<N or c*r>N+max(2,N//3): continue
            k=min(avail/(c*mw),avail/(r*mh))
            if best is None or k>best[0]*1.0001: best=(k,c,r)
    k,c,r=best
    if kmax: k=min(k,kmax)
    cw,ch=mw*k,mh*k; rng=random.Random(seed); bs=None
    for t in range(400 if full else 60):
        cells=[(i,j) for i in range(c) for j in range(r)]; rng.shuffle(cells); cells=cells[:N]; order=list(range(N)); rng.shuffle(order)
        sc=0
        for a in range(N):
            for b in range(a+1,N):
                if sprs[order[a]]['g']==sprs[order[b]]['g'] and abs(cells[a][0]-cells[b][0])+abs(cells[a][1]-cells[b][1])==1: sc+=1
        if bs is None or sc<bs[0]: bs=(sc,cells,order)
        if sc==0: break
    _,cells,order=bs; its=[]
    for (i,j),o in zip(cells,order):
        sp=sprs[o]['sp']; sp=sp.resize((max(1,int(sp.width*k)),max(1,int(sp.height*k))),Image.LANCZOS)
        its.append(dict(g=sprs[o]['g'],sp=sp,x=(i+.5)*cw+rng.uniform(-.03,.03)*cw,y=(j+.5)*ch+rng.uniform(-.03,.03)*ch))
    xs=[(it['x']-it['sp'].width/2,it['x']+it['sp'].width/2) for it in its]; ys=[(it['y']-it['sp'].height/2,it['y']+it['sp'].height/2) for it in its]
    ox=512-(min(a for a,b in xs)+max(b for a,b in xs))/2; oy=512-(min(a for a,b in ys)+max(b for a,b in ys))/2
    for it in its: it['x']+=ox; it['y']+=oy
    return its,k
def base_sprites(q,seed):
    spec,_=SPEC[q]; rng=random.Random(seed); out=[]
    for types,cnt,sc,g in spec:
        for n in range(cnt): out.append(dict(g=g,sp=sprite(types[n%len(types)],n,400*min(sc,1.0),rng)))
    return out
def answers_for(q):
    base=base_sprites(q,q*13); N=len(base)
    _,kfull=pack(base,880,seed=q,full=True)
    for part in KEY[q].split('|'):
        L,v=part.split()
        if v=='same': t=balance_tile()
        elif v=='q': t=qmark_tile()
        else:
            gs,_,line=v.partition(':'); sel=base if gs=='all' else [b for b in base if str(b['g']) in gs.split(',')]
            av=880 if line else 900
            its,k=pack(sel,av,kmax=kfull*1.7,seed=q*3+len(L),full=(gs=='all'))
            lay=render_with_shadow(its,(1024,1024))
            if line:
                al=np.asarray(render(its,(1024,1024)).split()[3])>20
                lay.alpha_composite(hull_line(al,26,12) if line=='gold' else thin_line(al,24,6))
            t=Image.new('RGB',(1024,1024),(242,242,242)); t.paste(lay,(0,0),lay)
            sz=[min(i['sp'].size) for i in its]; print(q,L,'N',len(its),'k',round(k,2),'minobj',min(max(i['sp'].size) for i in its))
        t.save(OD+f'q{q}-{L.lower()}.webp','WEBP',quality=92)
if __name__=='__main__':
    what=sys.argv[1]
    for q in map(int,sys.argv[2:]):
        if what=='scene': scene_for(q)
        else: answers_for(q)
