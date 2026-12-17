import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g6/cls')
from PIL import ImageFont
from lib6 import *
OD=OUT+'CLS/'; os.makedirs(OD,exist_ok=True); os.makedirs(OUT+'WE',exist_ok=True)
def scene_for(q,save=True):
    bg,quad,inner,size=scene_geom(q); items,size=items_for(q)
    lay=render_with_shadow(items,size)
    if q==264:
        full=Image.new('RGBA',bg.size,(0,0,0,0)); full.alpha_composite(lay,(336,190)); out=bg.convert('RGBA'); out.alpha_composite(full); out=out.convert('RGB')
    else: out=warp_onto(bg,lay,inner)
    if save: out.save(OD+f'q{q}.webp','WEBP',quality=90)
    return out
# ---------- answers ----------
F=0.95; TARGET=870; PAD=100
def compact(items,size,fx=1.0):
    cx=np.mean([i['x'] for i in items]); cy=np.mean([i['y'] for i in items]); out=[]
    for it in items:
        d=dict(it); d['x']=size[0]/2+(it['x']-cx)*F*fx; d['y']=size[1]/2+(it['y']-cy)*F; out.append(d)
    return out
def balance_tile():
    s=icon('scale'); w=640; s=s.resize((w,int(s.height*w/s.width)),Image.LANCZOS)
    big=Image.new('RGBA',(w+100,s.height+100),(0,0,0,0)); big.alpha_composite(s,(50,50)); l=shadow(big); l.alpha_composite(big)
    bb=l.split()[3].point(lambda x:255 if x>3 else 0).getbbox(); l=l.crop(bb); c=Image.new('RGB',(1024,1024),(242,242,242)); c.paste(l,((1024-l.width)//2,(1024-l.height)//2),l); return c
def qmark_tile():
    S=3; W=560; card=Image.new('RGBA',(W*S,W*S),(0,0,0,0)); d=ImageDraw.Draw(card)
    d.rounded_rectangle((0,0,W*S-1,W*S-1),radius=70*S,fill=INDIGO+(255,))
    # bevel: lighter top-left rim, inner panel
    m=Image.new('L',card.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,W*S-1,W*S-1),radius=70*S,fill=255)
    dd=ndi.distance_transform_edt(np.asarray(m)>0); h=np.minimum(dd,22*S)/(22*S); h=ndi.gaussian_filter(h,6)
    gy,gx=np.gradient(h); n=np.sqrt(gx**2*4000+gy**2*4000+1); L=np.array([-.5,-.6,.62]); L/=np.linalg.norm(L)
    dif=np.clip((-gx*63/n)*L[0]+(-gy*63/n)*L[1]+(1/n)*L[2],0,1)
    base=np.array(INDIGO,float)/255; rgb=np.clip(base[None,None,:]*(0.6+0.75*dif[...,None]),0,1)
    card=Image.fromarray(np.dstack([rgb*255,np.asarray(m)]).astype('uint8'),'RGBA')
    f=ImageFont.truetype(FONT,430*S); tl=Image.new('L',card.size,0); dr=ImageDraw.Draw(tl)
    bb=dr.textbbox((0,0),'?',font=f); dr.text(((W*S-(bb[2]-bb[0]))//2-bb[0],(W*S-(bb[3]-bb[1]))//2-bb[1]),'?',font=f,fill=255)
    tl=tl.filter(ImageFilter.GaussianBlur(1))
    sh=tl.filter(ImageFilter.GaussianBlur(5*S)).point(lambda x:int(x*.5)); card.paste((20,15,50),(5*S,7*S),sh)
    glyph=Image.new('RGBA',card.size,(254,209,97,0)); glyph.putalpha(tl)
    # glyph shading (gold gradient)
    gr=np.linspace(1.0,0.78,card.size[1])[:,None,None]*np.array([254,209,97],float)[None,None,:]
    g2=Image.fromarray(np.broadcast_to(gr,(card.size[1],card.size[0],3)).astype('uint8'),'RGB').convert('RGBA'); g2.putalpha(tl)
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
def answers_for(q):
    items,size=items_for(q); items=[dict(i,sp=i['sp'].resize((int(i['sp'].width*1.05),int(i['sp'].height*1.05)),Image.LANCZOS)) for i in items]; spec,force=SPEC[q]; c_,r_=grid_(sum(x[1] for x in spec),force); fx=min(1.0,(size[1]/r_)/(size[0]/c_)); size=(size[0]+400,size[1]+400); its=compact(items,size,fx)
    al=np.asarray(render(its,size).split()[3])>20; gl=hull_line(al,44,16); bb=gl.split()[3].getbbox()
    k=min(TARGET/max(bb[2]-bb[0],bb[3]-bb[1]),1.3); print(q,'k',round(k,3),bb)
    for part in KEY[q].split('|'):
        L,v=part.split()
        if v=='same': t=balance_tile()
        elif v=='q': t=qmark_tile()
        else:
            gs,_,line=v.partition(':'); sel=its if gs=='all' else [i for i in its if str(i['g']) in gs.split(',')]
            t=tile_of(sel,its,size,k,line or None)
        t.save(OD+f'q{q}-{L.lower()}.webp','WEBP',quality=92)
if __name__=='__main__':
    what=sys.argv[1]
    for q in map(int,sys.argv[2:]):
        if what=='scene': scene_for(q)
        else: answers_for(q)
