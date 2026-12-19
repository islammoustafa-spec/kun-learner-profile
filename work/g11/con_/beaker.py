import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g11/con_')
from obj import *
CLAY=(176,92,52)
def _cell(i): return gcell('g9con_gridC_nobg.png',i)
Y0,Y1=232,330
def tint_water(o,top=282,alpha=55,col=(150,205,235)):
    a=np.asarray(o).astype(float); h,w=a.shape[:2]
    xs=np.arange(w); 
    m=np.zeros((h,w)); m[top:,int(w*0.14):int(w*0.97)]=1
    m=np.asarray(Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(3))).astype(float)/255
    al=a[...,3]/255
    k=(alpha/255)*m
    out=a.copy()
    for i in range(3): out[...,i]=a[...,i]*(1-k)+col[i]*k
    out[...,3]=np.where(a[...,3]>20,np.maximum(a[...,3],255*k*0.9),a[...,3])
    return Image.fromarray(np.clip(out,0,255).astype('uint8'),'RGBA')
def raise_water(o,dy):
    if dy==0: return tint_water(o)
    base=o.copy(); orig=o.copy()
    fm=Image.new('L',(o.width,Y1-Y0),255); fd=ImageDraw.Draw(fm)
    for i in range(14): fd.line((0,i,o.width,i),fill=int(255*i/14)); fd.line((0,Y1-Y0-1-i,o.width,Y1-Y0-1-i),fill=int(255*i/14))
    base.paste(orig.crop((0,Y0+98,o.width,Y1+98)),(0,Y0),fm)
    lens=orig.crop((0,Y0,o.width,Y1)); 
    # lens only the thin surface band; blend onto base at higher position
    lm=fm.copy(); lm=Image.composite(lm,Image.new('L',lm.size,0),lens.getchannel('A'))
    base.paste(lens,(0,Y0-dy),lm)
    return tint_water(base,top=282-dy)
def lump(): return hue_pink_to_clay(_cell(2),CLAY)
def pieces(seed=4):
    o=hue_pink_to_clay(_cell(3),CLAY); d=ImageDraw.Draw(o); rnd=random.Random(seed)
    spots=[(120,630),(210,650),(470,640),(520,605),(80,600),(430,520)]
    ss=1
    for (x,y) in spots[:5]:
        w=rnd.randint(60,80); h=rnd.randint(34,44)
        b=Image.new('RGBA',(w,h+8),(0,0,0,0)); bd=ImageDraw.Draw(b)
        bd.rounded_rectangle((0,8,w-1,h+7),8,fill=tuple(int(c*0.62) for c in CLAY)+(255,))
        bd.rounded_rectangle((0,0,w-1,h-1),8,fill=tuple(min(255,int(c*1.12)) for c in CLAY)+(255,))
        bd.rounded_rectangle((5,3,w*0.55,9),3,fill=(240,170,130,255))
        o.alpha_composite(b,(x-w//2,min(y,o.height-h-12)-h//2+8))
    return o
