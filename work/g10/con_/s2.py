import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g10/con_')
from h import *
def sv(cv,name): cv.save(SCR+name+'.png'); cv.save(OUT+name+'.webp','WEBP',quality=92)
# ---------- chain
GOLD=(230,175,40); SILV=(200,205,215)
def link_img(lw,lh,th,flat,col=GOLD,ss=4):
    """one chain link: flat=ring seen face-on, else thin edge-on"""
    w,h=lw*ss,lh*ss
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im)
    dark=tuple(int(c*0.55) for c in col); lt=tuple(min(255,int(c*1.2+40)) for c in col)
    if flat:
        d.rounded_rectangle((0,0,w-1,h-1),h//2,outline=dark+(255,),width=th*ss)
        d.rounded_rectangle((2*ss,1*ss,w-1-2*ss,h-1-ss),h//2,outline=col+(255,),width=int(th*ss*0.7))
        d.arc((ss*3,ss*2,w*0.6,h*0.8),190,270,fill=lt+(255,),width=ss*2)
    else:
        t2=max(3,th)*ss
        d.rounded_rectangle((ss*3,h//2-t2//2,w-ss*3,h//2+t2//2),t2//2,fill=dark+(255,))
        d.rounded_rectangle((ss*3,h//2-t2//2,w-ss*3,h//2),t2//2,fill=col+(255,))
        d.line((ss*8,h//2-t2//2+ss,w-ss*8,h//2-t2//2+ss),fill=lt+(255,),width=ss)
    return im.resize((lw,lh),Image.LANCZOS)
def straight_chain(n,pitch,lw,lh,th,col=GOLD):
    L=(n-1)*pitch+lw
    cv=Image.new('RGBA',(L,lh),(0,0,0,0))
    fl=link_img(lw,lh,th,True,col); ed=link_img(lw,lh,th,False,col)
    for i in range(n):
        x=i*pitch; cv.alpha_composite(fl if i%2==0 else ed,(x,0))
    return cv
def rot_paste(cv,im,cx,cy,ang):
    r=im.rotate(-ang,expand=True,resample=Image.BICUBIC); cv.alpha_composite(r,(int(cx-r.width/2),int(cy-r.height/2)))
def wound_chain(n,pitch,lw,lh,th,R=48,turn_pitch=None,stick_len=330,col=GOLD):
    """horizontal stick, chain of n links wound around it"""
    turn_pitch=turn_pitch or lw*0.95
    k=0.34  # vertical squash of the helix (viewed slightly from above)
    pad=60; Wd=stick_len+2*pad; Hd=int(2*R+lh*2+60)
    ss=1
    back=Image.new('RGBA',(Wd,Hd),(0,0,0,0)); front=Image.new('RGBA',(Wd,Hd),(0,0,0,0))
    cy=Hd/2; stick_r=R-7
    fl=link_img(lw,lh,th,True,col); ed=link_img(lw,lh,th,False,col)
    # helix: arc length per radian
    total=n*pitch; s=0; i=0
    x0=pad+(stick_len-(total/(2*math.pi*R))*turn_pitch)/2
    th0=0.0
    def pos(a):
        x=x0+turn_pitch*a/(2*math.pi); y=cy+R*math.cos(a)*1.0; z=math.sin(a)
        return x,y,z
    da=pitch/R  # radians per link (approx)
    for i in range(n):
        a=th0+i*da+da/2; x,y,z=pos(a); xa,ya,_=pos(a+0.02); xb,yb,_=pos(a-0.02)
        ang=math.degrees(math.atan2(ya-yb,xa-xb))
        tgt=front if z>0 else back
        rot_paste(tgt,fl if i%2==0 else ed,x,y,ang)
    # stick
    st=Image.new('RGBA',(Wd,Hd),(0,0,0,0)); d=ImageDraw.Draw(st)
    sr=stick_r; 
    base=(150,95,50)
    for j in range(int(2*sr)):
        t=j/(2*sr); sh=0.55+0.6*math.sin(t*math.pi)**0.7
        col2=tuple(min(255,int(c*sh)) for c in base)
        d.line((pad*0.5,cy-sr+j,Wd-pad*0.5,cy-sr+j),fill=col2+(255,))
    d.ellipse((Wd-pad*0.5-sr*0.35,cy-sr,Wd-pad*0.5+sr*0.35,cy+sr),fill=(190,130,75,255))
    d.ellipse((pad*0.5-sr*0.35,cy-sr,pad*0.5+sr*0.35,cy+sr),fill=(130,80,40,255))
    out=Image.alpha_composite(Image.alpha_composite(back,st),front)
    return out.crop(out.getchannel('A').getbbox())
# ---------- q244
def s244():
    cv=two('g9con_004bg.png',150)
    N=40; pitch=36; lw,lh,th=48,30,7
    ch=straight_chain(N,pitch,lw,lh,th)
    wc=wound_chain(N,pitch,lw,lh,th,R=54,turn_pitch=44,stick_len=300)
    yt,yb=225,410
    xL=(W-ch.width)//2
    for off,after in ((0,False),(OFF,True)):
        put(cv,ch,W/2,yt+off+ch.height//2,sa=90)
        if not after: put(cv,ch,W/2,yb+off+ch.height//2,sa=90)
        else: put(cv,wc,W/2,yb+off+22,sa=90)
    arrow(cv,xL+lw/2,yt+8,h=60); divider(cv); sv(cv,'q244'); print(ch.size,wc.size); return ch,wc
# ---------- q247
PUR=(140,70,200)
def s247():
    cv=two('g9con_007bg.png',330)
    rw,rd=280,200; k=0.7
    rect_=card(rw,rd,PUR,k=k,t=12,pat=False)
    sw=rw; sd=rd/4
    strip=card(sw,int(sd),PUR,k=k,t=12,pat=False,rad=3)
    yb=430
    for off,after in ((0,False),(OFF,True)):
        put(cv,rect_,260,yb+off,sa=100)
        if not after: put(cv,rect_,1150,yb+off,sa=100)
        else:
            # four strips laid end to end as one long band
            cols=[(140,70,200)]*4
            for i in range(4): put(cv,strip,1030+(i-1.5)*(sw+4),yb+off,sa=100)
    arrow(cv,260,yb-rect_.height+8,h=62); divider(cv); sv(cv,'q247'); return rect_,strip
def s248():
    cv=two('g9con_008bg.png',540)
    d=72; bl=marble(d,(60,110,230)); og=marble(d,(255,140,30))
    yt,yb=270,430
    x0=70
    for off,after in ((0,False),(OFF,True)):
        pit=98
        if not after:
            for i in range(16): put(cv,bl,x0+i*pit+d/2,yt+off,sa=110); put(cv,og,x0+i*pit+d/2,yb+off,sa=110)
        else:
            for i in range(14): put(cv,bl,x0+i*pit+d/2,yt+off,sa=110)
            for i in range(18): put(cv,og,x0+i*(d+2)+d/2,yb+off,sa=110)
    arrow(cv,x0+d/2,yt-d+4,h=56); divider(cv); sv(cv,'q248'); return bl,og
def sAPP():
    cv=two('g9con_app1bgc.png',440,patch=[(2280,960,280,200,-560),(100,1080,400,120,520)])
    cw,cd=84,104
    g=card(cw,cd,(40,160,90),k=0.7,t=10); b=card(cw,cd,(50,110,220),k=0.7,t=10)
    x0=70; yt,yb=270,445
    for off,after in ((0,False),(OFF,True)):
        pt=108 if not after else 130
        for i in range(12): put(cv,g,x0+cw/2+i*pt,yt+off,sa=100)
        for i in range(12): put(cv,b,x0+cw/2+i*108,yb+off,sa=100)
    arrow(cv,x0+cw/2,yt-g.height+8,h=58); divider(cv); sv(cv,'q250'); return g,b
if __name__=='__main__':
    for w in sys.argv[1:]: print(w,globals()[w]())
