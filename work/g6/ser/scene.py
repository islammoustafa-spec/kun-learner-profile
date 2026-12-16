import sys, math
sys.path.insert(0,'work/g6/ser')
from lib import *
BG='work/raw/g6ser_bg%d.png'
BASE={1:.665,2:.70,3:.70,4:.715,5:.70,6:.71,7:.66,8:.745,9:.745,10:.735}
OUT='output/grade 6/SER/'
# group builders: s = scale (1 = scene)
def G(q,p,s=1.0):
    if q==1: return grid_group('stone',p,5,46*s,41*s,3*s,2*s)
    if q==2: return jar_marbles(p,172*s)
    if q==3: return gauge(p,200*s)
    if q==4: return dotcard(p[0],p[1],270*s)
    if q==5: return badge(p[0],p[1],205*s)
    if q==6: return grid_group('tile',p,5,44*s,44*s,4*s,4*s)
    if q==7: return arrow_card(p[0],p[1],235*s)
    if q==8: return grid_group('crate',p,5,40*s,40*s,3*s,3*s)
    if q==9: return shelf_unit(p[0],p[1],s*1.0)
    if q==10: return grid_group('brick',p,5,48*s,24*s,3*s,3*s)
SPEC={
1:dict(g=[1,5,9,13],a=[17,16,13,18],key='a'),
2:dict(g=[1,3,6,10],a=[14,10,20,15],key='d'),
3:dict(g=[0,135,270,45],a=[45,225,180,0],key='c'),
4:dict(g=[(1,2),(2,3),(3,4)],a=[(3,6),(4,5),(4,4),(3,4)],key='b'),
5:dict(g=[('circle',1),('square',3),('triangle',5),('circle',7),('square',9)],a=[('triangle',11),('triangle',10),('circle',11),('square',11)],key='a'),
6:dict(g=[1,3,6,8,16],a=[17,16,20,18],key='d'),
7:dict(g=[('up',6),('left',5),('down',4),('right',3)],a=[('right',2),('down',2),('up',2),('up',3)],key='c'),
8:dict(g=[1,1,2,3,5,8],a=[8,13,11,16],key='b'),
9:dict(g=[(1,20),(2,17),(4,14),(8,11)],a=[(16,8),(10,8),(16,11),(16,14)],key='a'),
10:dict(g=[3,7,11,15],a=[18,15,20,19],key='d'),
}
SPEC[7]['key']='c'
KEYS={}
def keygroup(q): return SPEC[q]['a']['abcd'.index(SPEC[q]['key'])]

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
    N1=len(g1); s=min((1672-(56 if q==8 else 120)-(24 if q==8 else 48)*(N1-1))/sum(g.width for g in g1), (base-(108 if q==9 else 150))/max(g.height for g in g1), 1.7)
    items=[G(q,p,s) for p in sp['g']]
    ans=G(q,kg,s)
    allg=items+[ans]
    N=len(allg); margin=(28 if q==8 else 60); cellw=(1672-2*margin)/N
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
    elif mode=='we': scene(q,True,'output/grade 6/WE/tmp_q%d.webp'%q)

    elif mode=='wefinal':
        scene(8,True,'output/grade 6/WE/G6-SER-WE.webp',sp=dict(g=[2,4,6,8],a=[10,0,0,0],key='a'))
