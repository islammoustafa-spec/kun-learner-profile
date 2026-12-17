import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g6/con')
from lib import *
from scenes import load,put,arrow,divider,rowx,W,H
cv=load('g6con_WEempty.png')
ck=cell('gridE_nobg.png',3)
ck=ck.rotate(-24,expand=True,resample=Image.BICUBIC)
bb=ck.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox(); ck=ck.crop(bb)
cw=88; c=sc(ck,cw/ck.width); print(c.size)
def dots(cv,xs_,y,r=7):
    d=ImageDraw.Draw(cv)
    for x in xs_:
        d.ellipse((x-r,y-r,x+r,y+r),fill=(60,50,106),outline=(254,213,97),width=2)
OFF=474; pitch=108
xs=rowx(8,pitch,cx=836)
yb_back=290; yb_front=340
for x in xs: put(cv,c,x,yb_back)
for x in xs: put(cv,c,x,yb_front)
dots(cv,xs,yb_front+24)
arrow(cv,xs[0],yb_back-c.height+8)
# lower panel: tower 2x4 at left, front row of 8 in middle, scale inset right
rx=rowx(8,pitch,cx=760)
for x in rx: put(cv,c,x,yb_front+OFF)
dots(cv,rx,yb_front+OFF+24)
tcx=210; lh=c.height*0.86
for layer in range(4):
    for j in (-1,1):
        put(cv,c,tcx+j*(c.width/2+2),yb_front+OFF-layer*lh,shadow=(layer==0),sa=95)
dots(cv,[tcx-80+i*23 for i in range(8)],yb_front+OFF+24,r=7)
# scale inset
sc_im=Image.open(R+'output/grade 3/CON/q221-a.webp').convert('RGB').crop((230,240,820,770))
bw,bh=300,270
card=Image.new('RGB',(bw,bh),(246,244,238)); s=sc_im.resize((int(sc_im.width*0.47),int(sc_im.height*0.47)),Image.LANCZOS)
card.paste(s,((bw-s.width)//2,(bh-s.height)//2))
m=Image.new('L',(bw,bh),0); ImageDraw.Draw(m).rounded_rectangle((0,0,bw-1,bh-1),28,fill=255)
x0,y0=1500-bw//2-10,OFF+300-30+30
x0=1330; y0=OFF+110
gl=Image.new('L',cv.size,0); ImageDraw.Draw(gl).rounded_rectangle((x0-8,y0-8,x0+bw+8,y0+bh+8),34,fill=255)
gl=gl.filter(ImageFilter.GaussianBlur(16)); cv.paste((255,190,30),(0,0),gl)
fr=Image.new('L',cv.size,0); ImageDraw.Draw(fr).rounded_rectangle((x0-10,y0-10,x0+bw+10,y0+bh+10),36,fill=255)
cv.paste((255,190,30),(0,0),fr)
cv.paste(card,(x0,y0),m)
divider(cv)
cv.save('/tmp/claude-0/s/365946204365/scratchpad/sc_we.png')
cv.save(R+'output/grade 6/WE/G6-CON-WE.webp','WEBP',quality=92)
