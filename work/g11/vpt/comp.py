import numpy as np, sys, json
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
R='/home/user/kun-learner-profile/work/raw/'
def load(g,i):
    im=Image.open(R+f'g11vpt_grid{g}_rb.png').convert('RGBA'); h=im.width//2; r,c=divmod(i,2)
    t=im.crop((c*h,r*h,(c+1)*h,(r+1)*h)); a=np.array(t.split()[3]); a[a<40]=0
    a=ndi.binary_opening(a>0,iterations=2)*a
    lab,n=ndi.label(a>0)
    if n>1:
        sz=ndi.sum(a>0,lab,range(1,n+1)); keep=[k+1 for k,s in enumerate(sz) if s>0.05*sz.max()]; a=a*np.isin(lab,keep)
    t.putalpha(Image.fromarray(a.astype('uint8'))); ys,xs=np.where(a>0)
    return t.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
O={}
for k,(g,i) in {'fan':(1,0),'router':(1,1),'speaker':(1,2),'monitor':(1,3),'lamp':(2,0),'globe':(2,1),'shelf':(2,2),'oil_front':(2,3),
  'mon_front':(3,0),'mon_back':(3,1),'mon_side':(3,2),'oil_back':(3,3),'pit_front':(4,0),'pit_back':(4,1),'rover_back':(4,2),'rover_side':(4,3)}.items():
    O[k]=load(g,i)
# relative heights (multiples of base H); width follows aspect
HT={'fan':1.0,'router':0.85,'speaker':1.0,'monitor':0.95,'lamp':1.2,'globe':1.05,'shelf':1.75,'oil_front':0.85,'oil_back':0.85,
 'mon_front':1.05,'mon_back':1.05,'mon_side':1.05,'pit_front':0.85,'pit_back':0.85,'rover_back':0.8,'rover_side':0.8}
def mirror(o): return o.transpose(Image.FLIP_LEFT_RIGHT)
def sized(name,h,flip=False):
    o=O[name]; f=h/o.height; i=o.resize((max(1,round(o.width*f)),max(1,round(h))),Image.LANCZOS)
    return mirror(i) if flip else i
def quadpt(Q,u,v):
    FL,FR,BR,BL=[np.array(p,float) for p in Q]
    f=FL+u*(FR-FL); b=BL+u*(BR-BL); return f+v*(b-f)
def place(scene,Q,H,items,dbg=False):
    """items: (name,u,v[,flip][,scale]) drawn far-to-near. returns RGB image"""
    base=scene.convert('RGBA'); W,Hh=base.size
    items=sorted(items,key=lambda t:-t[2])
    sh=Image.new('L',(W,Hh),0); d=ImageDraw.Draw(sh); sp=[]
    for it in items:
        name,u,v=it[:3]; flip=it[3] if len(it)>3 else False; k=it[4] if len(it)>4 else 1.0
        x,y=quadpt(Q,u,v); h=H*HT[name]*(1-0.22*v)*k
        im=sized(name,h,flip); sp.append((im,x,y))
    for im,x,y in sp:
        w=im.width; d.ellipse((x-w*0.52,y-w*0.07,x+w*0.55,y+w*0.10),fill=120)
    sh=sh.filter(ImageFilter.GaussianBlur(7))
    dark=Image.new('RGBA',(W,Hh),(40,20,10,255)); base.paste(dark,(0,0),sh.point(lambda v:int(v*0.75)))
    for im,x,y in sp:
        base.alpha_composite(im,(int(x-im.width/2),int(y-im.height+im.height*0.04)))
    out=base.convert('RGB')
    if dbg:
        dd=ImageDraw.Draw(out); dd.polygon([tuple(p) for p in Q],outline=(0,255,255))
    return out
def S(n,suffix='_1'): return Image.open(R+f'g11vpt{n}{suffix}.png').convert('RGB').resize((1672,941),Image.LANCZOS)
