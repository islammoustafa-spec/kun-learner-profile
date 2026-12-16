import numpy as np
from PIL import Image, ImageDraw, ImageFilter
W,H=1672,941; S=2
bg=Image.open('output/grade 6/TRN/q260.webp').convert('RGB').filter(ImageFilter.GaussianBlur(30))
bg=Image.blend(bg,Image.new('RGB',bg.size,(255,244,220)),0.45)
im=Image.open('work/raw/g6trn_webox.png').convert('RGBA'); a=np.asarray(im)[...,3]>100
cw=im.width//3; box={}
for i,n in enumerate(['black','green','white']):
    t=im.crop((i*cw,0,(i+1)*cw,im.height)); bb=t.getchannel('A').point(lambda v:255 if v>100 else 0).getbbox(); box[n]=t.crop(bb)
def sz(o,h): return o.resize((int(o.width*h/o.height),h),Image.LANCZOS)
cv=bg.convert('RGBA')
def shadow(layer,x,y,w,h):
    sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).ellipse((x+w*.05,y+h-14,x+w*.95,y+h+14),fill=90); sh=sh.filter(ImageFilter.GaussianBlur(9)); layer.paste((60,40,20,255),(0,0),sh)
def card(x,y,w,h):
    sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle((x+6,y+14,x+w+6,y+h+14),36,fill=110); sh=sh.filter(ImageFilter.GaussianBlur(14)); cv.paste((40,30,70,255),(0,0),sh)
    d=ImageDraw.Draw(cv); d.rounded_rectangle((x,y,x+w,y+h),36,fill=(255,252,244,255),outline=(60,50,106,255),width=8)
def arrow(cx,top,size=46):
    # yellow glossy down arrow
    L=Image.new('RGBA',(W*1,H*1),(0,0,0,0)); d=ImageDraw.Draw(L)
    s=size; pts=[(cx-s*.35,top),(cx+s*.35,top),(cx+s*.35,top+s*.6),(cx+s*.75,top+s*.6),(cx,top+s*1.3),(cx-s*.75,top+s*.6),(cx-s*.35,top+s*.6)]
    g=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g).polygon(pts,fill=(255,200,40,255)); g=g.filter(ImageFilter.GaussianBlur(14))
    cv.alpha_composite(g)
    d.polygon(pts,fill=(254,213,97,255),outline=(214,150,20,255)); cv.alpha_composite(L)
bh=170
def pair(x,y,n1,n2):
    card(x,y,640,300)
    o1=sz(box[n1],bh); o2=sz(box[n2],bh); by=y+110
    p1=x+110; p2=x+640-110-o2.width
    for o,px in((o1,p1),(o2,p2)):
        L=Image.new('RGBA',(W,H),(0,0,0,0)); shadow(L,px,by,o.width,o.height); cv.alpha_composite(L); cv.alpha_composite(o,(px,by))
    arrow(p1+o1.width//2,y+22,40)
pair(150,50,'black','green'); pair(880,50,'green','white')
# bottom row
bw=230; y0=470
d=ImageDraw.Draw(cv)
cx=[W//2-420,W//2,W//2+420]
sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle((250,y0+bw-4,W-250,y0+bw+46),24,fill=110); sh=sh.filter(ImageFilter.GaussianBlur(10)); cv.paste((40,30,70,255),(0,0),sh)
d.rounded_rectangle((250,y0+bw-14,W-250,y0+bw+36),20,fill=(170,110,60,255),outline=(110,66,30,255),width=5)
for n,c in zip(['black','green','white'],cx):
    o=sz(box[n],bw); px=c-o.width//2
    if n=='black':
        g=Image.new('RGBA',(W,H),(0,0,0,0)); m=Image.new('L',(W,H),0); m.paste(o.getchannel('A'),(px,y0)); m=m.filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.GaussianBlur(16))
        g.paste((255,190,30,255),(0,0),m.point(lambda v:min(255,v*2))); cv.alpha_composite(g)
        fr=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(fr).rounded_rectangle((px-28,y0-28,px+o.width+28,y0+bw+30),30,outline=(255,190,30,255),width=9); cv.alpha_composite(fr)
    L=Image.new('RGBA',(W,H),(0,0,0,0)); shadow(L,px,y0,o.width,o.height); cv.alpha_composite(L); cv.alpha_composite(o,(px,y0))
cv.convert('RGB').save('output/grade 6/WE/G6-TRN-WE.webp','WEBP',quality=92)
