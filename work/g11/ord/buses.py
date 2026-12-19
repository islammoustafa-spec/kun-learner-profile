import math, numpy as np
from PIL import Image, ImageDraw, ImageFilter
COL={'square':(40,110,220),'round':(140,60,200),'star':(225,35,40),'triangle':(250,125,25),'diamond':(40,170,70),'hexagon':(235,70,150)}
S=3; CW,CH=900,430
def grad(size,top,bot):
    w,h=size; a=np.linspace(0,1,h)[:,None,None]; t=np.array(top)[None,None,:]; b=np.array(bot)[None,None,:]
    return Image.fromarray((np.repeat(t*(1-a)+b*a,w,1)).astype('uint8'),'RGB')
def rr(d,box,r,fill,**k): d.rounded_rectangle([v*S for v in box],r*S,fill=fill,**k)
def shape(d,name,cx,cy,r,fill):
    cx,cy,r=cx*S,cy*S,r*S
    if name=='round': d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=fill)
    elif name=='square': d.rounded_rectangle((cx-r*.85,cy-r*.85,cx+r*.85,cy+r*.85),r*.15,fill=fill)
    elif name=='diamond': d.polygon([(cx,cy-r*1.1),(cx+r*.8,cy),(cx,cy+r*1.1),(cx-r*.8,cy)],fill=fill)
    elif name=='triangle': d.polygon([(cx,cy-r*1.05),(cx+r*1.0,cy+r*.8),(cx-r*1.0,cy+r*.8)],fill=fill)
    elif name=='hexagon': d.polygon([(cx+r*math.cos(math.radians(a)),cy+r*math.sin(math.radians(a))) for a in range(0,360,60)],fill=fill)
    elif name=='star':
        p=[]
        for i in range(10):
            a=math.radians(-90+i*36); rr_=r*1.1 if i%2==0 else r*.48; p.append((cx+rr_*math.cos(a),cy+rr_*math.sin(a)))
        d.polygon(p,fill=fill)
def bus(name):
    c=COL[name]; dark=tuple(int(v*.72) for v in c); lt=tuple(min(255,int(v*1.25+30)) for v in c)
    big=Image.new('RGBA',(CW*S,CH*S),(0,0,0,0))
    # body with gradient
    mask=Image.new('L',big.size,0); md=ImageDraw.Draw(mask); md.rounded_rectangle((20*S,55*S,880*S,340*S),70*S,fill=255)
    body=grad(big.size,(255,255,255),(205,212,225)).convert('RGBA'); big.paste(body,(0,0),mask)
    d=ImageDraw.Draw(big)
    # coloured lower stripe (clipped)
    st=Image.new('RGBA',big.size,(0,0,0,0)); sd=ImageDraw.Draw(st); sd.rectangle((0,282*S,CW*S,345*S),fill=c+(255,))
    sd.rectangle((0,282*S,CW*S,292*S),fill=lt+(255,)); big.paste(st,(0,0),Image.composite(mask,Image.new('L',big.size,0),st.split()[3]))
    # roof band + AC pod
    rb=Image.new('RGBA',big.size,(0,0,0,0)); rd=ImageDraw.Draw(rb); rd.rectangle((0,55*S,CW*S,80*S),fill=c+(255,)); big.paste(rb,(0,0),Image.composite(mask,Image.new('L',big.size,0),rb.split()[3]))
    rr(d,(260,38,640,62),12,(235,238,245,255)); rr(d,(290,38,610,48),5,(255,255,255,255))
    # windows
    for i in range(5):
        x=70+i*128; win=grad((120*S,85*S),(140,205,245),(70,140,205)).convert('RGBA'); m=Image.new('L',win.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,120*S-1,85*S-1),16*S,fill=255); big.paste(win,(x*S,92*S),m)
        gl=Image.new('RGBA',big.size,(0,0,0,0)); ImageDraw.Draw(gl).polygon([((x+14)*S,95*S),((x+44)*S,95*S),((x+22)*S,170*S),((x+0)*S,170*S)],fill=(255,255,255,90)); big=Image.alpha_composite(big,gl); d=ImageDraw.Draw(big)
    # windscreen / door at front
    win=grad((90*S,150*S),(140,205,245),(60,125,195)).convert('RGBA'); m=Image.new('L',win.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,90*S-1,150*S-1),22*S,fill=255); big.paste(win,(765*S,92*S),m)
    # door seam
    d.line((725*S,90*S,725*S,285*S),fill=(150,160,180,255),width=3*S)
    # badge: big disc
    cx,cy=400,215
    d.ellipse(((cx-74)*S,(cy-74+6)*S,(cx+74)*S,(cy+74+6)*S),fill=(0,0,0,50))
    d.ellipse(((cx-72)*S,(cy-72)*S,(cx+72)*S,(cy+72)*S),fill=(255,255,255,255))
    d.ellipse(((cx-64)*S,(cy-64)*S,(cx+64)*S,(cy+64)*S),fill=c+(255,))
    d.pieslice(((cx-64)*S,(cy-64)*S,(cx+64)*S,(cy+64)*S),180,360,fill=lt+(255,)) if False else None
    shape(d,name,cx,cy+2,38,(255,255,255,255))
    # lights, bumpers
    rr(d,(850,215,884,255),12,(255,232,120,255)); rr(d,(22,215,44,250),8,(230,60,50,255))
    rr(d,(16,318,884,346),12,(70,72,85,255))
    # wheels
    for wx in (210,690):
        d.ellipse(((wx-72)*S,(330-72+8)*S,(wx+72)*S,(330+72+8)*S),fill=(35,36,45,255)) if False else None
        d.pieslice(((wx-66)*S,258*S,(wx+66)*S,390*S),180,360,fill=(40,42,55,255)) if False else None
        d.ellipse(((wx-58)*S,(335-58+25)*S,(wx+58)*S,(335+58+25)*S),fill=(28,28,34,255))
        d.ellipse(((wx-34)*S,(360-34)*S,(wx+34)*S,(360+34)*S),fill=(190,195,205,255))
        d.ellipse(((wx-22)*S,(360-22)*S,(wx+22)*S,(360+22)*S),fill=(120,125,140,255))
        d.ellipse(((wx-9)*S,(360-9)*S,(wx+9)*S,(360+9)*S),fill=(235,238,245,255))
    # glossy top highlight
    hl=Image.new('RGBA',big.size,(0,0,0,0)); hd=ImageDraw.Draw(hl); hd.rounded_rectangle((60*S,62*S,830*S,74*S),6*S,fill=(255,255,255,140))
    big=Image.alpha_composite(big,hl)
    out=big.resize((CW,CH),Image.LANCZOS)
    a=np.asarray(out)[...,3]; ys,xs=np.where(a>10); out=out.crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1))
    return out
if __name__=='__main__':
    for n in COL: bus(n).save(f'work/g11/ord/buses/{n}_cut.png')
    ims=[Image.open(f'work/g11/ord/buses/{n}_cut.png') for n in COL]
    c=Image.new('RGB',(900*2,430*3),(120,120,130))
    for i,m in enumerate(ims): c.paste(m,((i%2)*900,(i//2)*430),m)
    c.save('/tmp/claude-0/s/365946204365/scratchpad/buses.png')
