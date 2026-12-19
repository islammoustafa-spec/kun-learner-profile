import sys, math
sys.path.insert(0,'work/g11/ser')
from lib import *
from icons2 import *
BGMAP={1:'g9ser_bg3',2:'g9ser_bg4',3:'g9ser_bg5',4:'g9ser_bg6',5:'g9ser_bg7',6:'g9ser_bg8',7:'g9ser_bg9',8:'g9ser_bg10',9:'g10ser_bg6',10:'g9ser_bg1'}
class _B:
    def __mod__(self,q): return 'work/raw/%s.png'%BGMAP[q]
BG=_B()
_B9={1:.69,2:.725,3:.72,4:.74,5:.74,6:.725,7:.72,8:.715,9:.74,10:.725}
BASE={1:_B9[3],2:_B9[4],3:_B9[5],4:_B9[6],5:_B9[7],6:_B9[8],7:_B9[9],8:_B9[10],9:.725,10:_B9[1]}
OUT='output/grade 11/SER/'
def tri(n):
    k=1
    while k*(k+1)//2<n: k+=1
    return k*(k+1)//2==n
def G(q,p,s=1.0):
    if q==1: return grid_group('sandbag',p,5,70*s,56*s,3*s,-6*s)
    if q==2: return grid_group('solar',p,5,44*s,48*s,2*s,2*s)
    if q==3: return beam_dial(p,200*s)
    if q==4: return jar_group(p,46*s,52*s)
    if q==5: return grid_group('brick',p,5,64*s,30*s,3*s,3*s)
    if q==6: return bar_img(p,120*s,25*s,3*s)
    if q==7: return arrow_card(p[0],p[1],p[2],235*s)
    if q==8: return grid_group('crate',p,5,46*s,46*s,2*s,2*s)
    if q==9: return card_pair(p[0],p[1],200*s)
    if q==10: return grid_group('bucket',p,5,56*s,56*s,3*s,2*s)
from lib import _c
_c['sandbag']=sandbag_icon(); _c['brick']=brick_icon(); _c['bucket']=bucket_icon(260,260)
SPEC={
1:dict(g=[3,5,7,9],a=[11,10,9,18],key='a'),
2:dict(g=[1,2,4,8],a=[10,8,12,16],key='d'),
3:dict(g=[0,135,90,225,180],a=[180,0,315,135],key='c'),
4:dict(g=[1,20,3,17,5,14],a=[11,7,6,14],key='b'),
5:dict(g=[1,2,4,7,11],a=[16,15,11,17],key='a'),
6:dict(g=[1,2,3,6,7,14],a=[16,14,28,15],key='d'),
7:dict(g=[(0,'filled',2),(45,'striped',5),(90,'dotted',8),(135,'empty',11),(180,'filled',14)],a=[(270,'striped',17),(225,'striped',16),(225,'striped',17),(225,'filled',17)],key='c'),
8:dict(g=[3,4,6,10],a=[14,18,16,10],key='b'),
9:dict(g=[(2,16),(5,8),(8,4),(11,2)],a=[(14,1),(14,2),(13,1),(14,4)],key='a'),
10:dict(g=[3,6,9,12],a=[14,12,24,15],key='d'),
}
def yellow_arrow(h):
    a=ic('arrow').rotate(180,expand=True); a=fith(a,h)
    hsv=a.convert('RGB').convert('HSV'); H,S,V=hsv.split()
    H=H.point(lambda v:int(v*0.0+ 36)); S=S.point(lambda v:int(min(255,v*0.95))); V=V.point(lambda v:min(255,int(v*1.08)))
    rgb=Image.merge('HSV',(H,S,V)).convert('RGB'); rgb.putalpha(a.getchannel('A'))
    glow=Image.new('RGBA',(a.width+80,a.height+80),(0,0,0,0)); gl=Image.new('RGBA',a.size,(255,220,60,255)); gl.putalpha(a.getchannel('A'))
    glow.alpha_composite(gl,(40,40)); glow=glow.filter(ImageFilter.GaussianBlur(14))
    ga=glow.getchannel('A').point(lambda v:min(255,int(v*1.6))); glow.putalpha(ga)
    glow.alpha_composite(rgb,(40,40)); return glow

def dashed(c,box,r=26,w=7,dash=28,gap=18):
    x0,y0,x1,y1=box; S=2
    lay=Image.new('RGBA',(c.width*S,c.height*S),(0,0,0,0)); d=ImageDraw.Draw(lay)
    pts=[]
    def line(ax,ay,bx,by):
        n=max(1,int(math.hypot(bx-ax,by-ay))); return [(ax+(bx-ax)*k/n,ay+(by-ay)*k/n) for k in range(n)]
    def arc(cx,cy,a0): return [(cx+r*math.cos(math.radians(a0+k*90/30)),cy+r*math.sin(math.radians(a0+k*90/30))) for k in range(30)]
    pts+=line(x0+r,y0,x1-r,y0)+arc(x1-r,y0+r,-90)+line(x1,y0+r,x1,y1-r)+arc(x1-r,y1-r,0)+line(x1-r,y1,x0+r,y1)+arc(x0+r,y1-r,90)+line(x0,y1-r,x0,y0+r)+arc(x0+r,y0+r,180)
    seg=[];pos=0;per=dash+gap;segs=[]
    for p in pts:
        if pos%per<dash: seg.append(p)
        else:
            if len(seg)>1: segs.append(seg)
            seg=[]
        pos+=1
    if len(seg)>1: segs.append(seg)
    shl=Image.new('RGBA',lay.size,(0,0,0,0)); sd=ImageDraw.Draw(shl)
    for sg in segs:
        sd.line([(x*S+3,y*S+4) for x,y in sg],fill=(40,25,10,150),width=w*S,joint='curve')
    shl=shl.filter(ImageFilter.GaussianBlur(3))
    lay.alpha_composite(shl)
    d=ImageDraw.Draw(lay)
    for sg in segs: d.line([(x*S,y*S) for x,y in sg],fill=(255,255,255,255),width=w*S,joint='curve')
    c.alpha_composite(lay.resize(c.size,Image.LANCZOS))

def glow_frame(c,box,col=(255,190,30)):
    x0,y0,x1,y1=box; lay=Image.new('RGBA',c.size,(0,0,0,0)); d=ImageDraw.Draw(lay)
    d.rounded_rectangle((x0,y0,x1,y1),radius=30,outline=col+(255,),width=9)
    gl=Image.new('RGBA',c.size,(0,0,0,0)); gd=ImageDraw.Draw(gl)
    gd.rounded_rectangle((x0,y0,x1,y1),radius=30,outline=col+(255,),width=26)
    gl=gl.filter(ImageFilter.GaussianBlur(16)); gl.putalpha(gl.getchannel('A').point(lambda v:int(v*0.85)))
    c.alpha_composite(gl); c.alpha_composite(lay)

def scene(q,we=False,out=None,sp=None):
    sp=sp or SPEC[q]; bg=Image.open(BG%q).convert('RGBA').resize((1672,941),Image.LANCZOS)
    base=int(BASE[q]*941)
    kg=sp['a'][ 'abcd'.index(sp['key'])]
    g1=[G(q,p) for p in sp['g']]+[G(q,kg)]
    N1=len(g1); s=min((1672-(56 if N1>=6 else 120)-(24 if N1>=6 else 48)*(N1-1))/sum(g.width for g in g1), (base-(108 if q==9 else 150))/max(g.height for g in g1), 1.7)
    items=[G(q,p,s) for p in sp['g']]
    ans=G(q,kg,s)
    allg=items+[ans]
    N=len(allg); margin=(28 if N>=6 else 60); cellw=(1672-2*margin)/N
    # use widths: distribute by max widths
    ws=[g.width for g in allg]; tot=sum(ws); gap=(1672-2*margin-tot)/(N-1) if N>1 else 0
    gap=min(gap,80)
    total=tot+gap*(N-1); x=(1672-total)/2
    pos=[]
    for g in allg: pos.append(x); x+=g.width+gap
    # shadows
    shl=Image.new('L',bg.size,0); sd=ImageDraw.Draw(shl)
    for i,(g,x0) in enumerate(zip(allg,pos)):
        if i==N-1 and not we: continue
        cx=x0+g.width/2; w=g.width
        sd.ellipse((x0-4,base-8,x0+w+22,base+13),fill=120)
    shl=shl.filter(ImageFilter.GaussianBlur(9))
    blk=Image.new('RGBA',bg.size,(45,25,10,255)); blk.putalpha(shl); bg.alpha_composite(blk)
    # slot
    a=allg[-1]; x0=pos[-1]; pad=14
    box=(x0-pad,base-a.height-pad+4,x0+a.width+pad,base+pad-2)
    if we: glow_frame(bg,box)
    else: dashed(bg,box)
    for i,(g,x0) in enumerate(zip(allg,pos)):
        if i==N-1 and not we: continue
        paste(bg,g,x0,base-g.height+ (4 if q!=3 else 0))
    # arrow above first
    f=items[0]; ar=yellow_arrow(70); ax=pos[0]+f.width/2-ar.width/2; ay=base-f.height-ar.height+22
    paste(bg,ar,ax,ay)
    im=bg.convert('RGB'); im.save(out or OUT+f'q{q}.webp','WEBP',quality=92); return im

def tiles(q):
    sp=SPEC[q]; gs=[G(q,p,1.0) for p in sp['a']]
    s=(800 if q==9 else 563)/max(max(g.width,g.height) for g in gs)
    for L,p in zip('abcd',sp['a']):
        g=G(q,p,s); W=H=1024
        cv=Image.new('RGBA',(W,H),(242,242,242,255))
        x=(W-g.width)//2; y=(H-g.height)//2
        sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).ellipse((x+g.width*0.04,y+g.height-18,x+g.width*0.96,y+g.height+26),fill=70)
        sh=sh.filter(ImageFilter.GaussianBlur(16)); blk=Image.new('RGBA',(W,H),(110,110,110,255)); blk.putalpha(sh); cv.alpha_composite(blk)
        # soft drop shadow of shape
        al=g.getchannel('A').point(lambda v:int(v*0.22)); ds=Image.new('L',(W,H),0); ds.paste(al,(x+int(10*s/1.5),y+int(14*s/1.5))); ds=ds.filter(ImageFilter.GaussianBlur(14))
        b2=Image.new('RGBA',(W,H),(90,90,90,255)); b2.putalpha(ds); cv.alpha_composite(b2)
        paste(cv,g,x,y); cv.convert('RGB').save(OUT+f'q{q}-{L}.webp','WEBP',quality=92)
    return s

if __name__=='__main__':
    q=int(sys.argv[1]); mode=sys.argv[2] if len(sys.argv)>2 else 'scene'
    if mode=='scene': scene(q)
    elif mode=='tiles': print(tiles(q))
    elif mode=='we': scene(1,True,'output/grade 11/WE/G11-SER-WE.webp',sp=dict(g=[4,7,10,13],a=[16,0,0,0],key='a'))
