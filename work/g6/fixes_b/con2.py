import sys,shutil; sys.path.insert(0,'/home/user/kun-learner-profile/work/g6/con')
from scenes import *
OLD='/home/user/kun-learner-profile/work/g6/fixes_b/old/'
def backup(path):
    d=OLD+'CON__'+os.path.basename(path)
    if not os.path.exists(d): shutil.copy(path,d)
PH=467; A=150; SURF=230
def bg2(name,a,b):
    img=load(name); t=a-A; s=SURF/(b-a); out=Image.new('RGB',(W,H),(60,50,106))
    for k,y0 in enumerate((0,473)):
        top=img.crop((0,y0+t,W,y0+a)); mid=img.crop((0,y0+a,W,y0+b)).resize((W,SURF),Image.LANCZOS); bot=img.crop((0,y0+b,W,y0+PH))
        st=Image.new('RGB',(W,top.height+SURF+bot.height)); st.paste(top,(0,0)); st.paste(mid,(0,top.height)); st.paste(bot,(0,top.height+SURF))
        out.paste(st.crop((0,0,W,PH+(1 if k else 0))),(0,y0))
    return out
Y0=(0,473); YB_BACK=236; YB_FRONT=366
def row(cv,o,xs,yb,panel,sa=95):
    for x in xs: put(cv,o,x,yb+Y0[panel],sa=sa)
def pebbles():
    cv=bg2('g6con_003empty.png',302,376)
    gr=cell('gridD_nobg.png',0); br=cell('gridD_nobg.png',1)
    pw=84; g=sc(gr,pw/gr.width); b=sc(br,pw/br.width); pitch=92
    xs=rowx(15,pitch,cx=836)
    for p in (0,1): row(cv,g,xs,YB_BACK,p)
    row(cv,b,xs,YB_FRONT,0)
    ph=b.height*0.82; sp=pw*0.95; pcx=836
    for r,n in enumerate([6,5,4]):
        for x in rowx(n,sp,cx=pcx): put(cv,b,x,YB_FRONT+Y0[1]-r*ph,sa=70)
    arrow(cv,xs[0],YB_BACK-g.height+8); divider(cv); return cv
def keys():
    cv=bg2('g6con_008empty.png',247,326)
    kg=cell('gridE_nobg.png',0); ks=cell('gridE_nobg.png',1); kh=112
    g=sc(kg,kh/kg.height); s=sc(ks,kh/ks.height)
    top=rowx(12,114)
    row(cv,g,top,YB_BACK,0); row(cv,s,top,YB_FRONT,0)
    row(cv,g,rowx(14,g.width*1.12),YB_BACK,1); row(cv,s,top,YB_FRONT,1)
    arrow(cv,top[0],YB_BACK-kh+8); divider(cv); return cv
def acorns():
    cv=bg2('g6con_app1empty.png',268,376)
    a1=cell('gridE_nobg.png',2); ah=112; a=sc(a1,ah/a1.height)
    arr=np.asarray(a).astype(float); t=arr.copy(); t[...,0]*=1.12; t[...,1]*=1.3; t[...,2]*=0.85
    a2=Image.fromarray(np.clip(t,0,255).astype('uint8'),'RGBA')
    row_=rowx(10,118); wide=rowx(10,148)
    row(cv,a,row_,YB_BACK,0); row(cv,a2,row_,YB_FRONT,0)
    row(cv,a,wide,YB_BACK,1); row(cv,a2,row_,YB_FRONT,1)
    arrow(cv,row_[0],YB_BACK-ah+8); divider(cv); return cv
# ---- tiles
def xs(n,pitch): t=(n-1)*pitch; return [512-t/2+i*pitch for i in range(n)]
def centred(objs,sa=45):
    top=min(y-o.height for o,x,y in objs); bot=max(y for o,x,y in objs); sh=512-(top+bot)/2
    return tile([(o,x,y+sh) for o,x,y in objs],sstrength=sa)
def lines(ic,ns,pitch,gap,sa=45):
    objs=[]
    for i,n in enumerate(ns):
        for x in xs(n,pitch): objs.append((ic,x,i*gap+ic.height))
    return centred(objs,sa)
def tiles():
    gr=cell('gridD_nobg.png',0); br=cell('gridD_nobg.png',1); pw=132; g=sc(gr,pw/gr.width); b=sc(br,pw/br.width)
    out={'q243-d':lines(g,[5,5,5],pw*1.05,g.height*1.5)}
    pw=118; b=sc(br,pw/br.width); ph=b.height*0.82; objs=[]
    for r,n in enumerate([6,5,4]):
        for x in xs(n,pw*0.95): objs.append((b,x,(2-r)*ph+b.height))
    out['q243-a']=centred(sorted(objs,key=lambda o:o[2]))
    kg=cell('gridE_nobg.png',0); ks=cell('gridE_nobg.png',1); kh=180; g=sc(kg,kh/kg.height); s_=sc(ks,kh/ks.height)
    out['q248-b']=lines(g,[7,7],98,kh*1.15); out['q248-c']=lines(s_,[6,6],98,kh*1.15)
    a1=cell('gridE_nobg.png',2); ah=160; a=sc(a1,ah/a1.height)
    arr=np.asarray(a).astype(float); t=arr.copy(); t[...,0]*=1.12; t[...,1]*=1.3; t[...,2]*=0.85
    a2=Image.fromarray(np.clip(t,0,255).astype('uint8'),'RGBA')
    out['q250-a']=lines(a,[5,5],158,ah*1.1); out['q250-b']=lines(a2,[5,5],a.width*1.1,ah*1.1)
    return out
if __name__=='__main__':
    for n,f in (('q243',pebbles),('q248',keys),('q250',acorns)):
        p=OUT+n+'.webp'; backup(p); f().save(p,'WEBP',quality=90)
    for n,im in tiles().items():
        p=OUT+n+'.webp'; backup(p); im.save(p,'WEBP',quality=92)
