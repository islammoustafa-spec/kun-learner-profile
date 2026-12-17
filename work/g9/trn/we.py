from PIL import Image, ImageDraw, ImageFilter
import math
W,H=1672,941; S=2
bg=Image.open('output/grade 9/TRN/q260.webp').convert('RGB').filter(ImageFilter.GaussianBlur(30))
bg=Image.blend(bg,Image.new('RGB',bg.size,(255,244,220)),0.5)
cv=bg.convert('RGBA')
def card(x,y,w,h):
    sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).rounded_rectangle((x+6,y+14,x+w+6,y+h+14),36,fill=110); sh=sh.filter(ImageFilter.GaussianBlur(14)); cv.paste((40,30,70,255),(0,0),sh)
    ImageDraw.Draw(cv).rounded_rectangle((x,y,x+w,y+h),36,fill=(255,252,244,255),outline=(60,50,106,255),width=8)
def plank(kind,w,t):
    """glossy slab, long side horizontal, thickness t (px). returns RGBA."""
    w2,t2=w*S,t*S; r=min(t2//3,24*S)
    base={'yellow':(250,200,40),'black':(30,30,36),'white':(250,250,250)}[kind]
    im=Image.new('RGBA',(w2,t2),base+(255,)); d=ImageDraw.Draw(im)
    if kind=='yellow':
        s=max(8*S,t2//4); 
        for i in range(0,w2//s+1):
            for j in range(0,t2//s+2):
                if (i+j)%2==0: d.rectangle((i*s,j*s,(i+1)*s,(j+1)*s),fill=(255,236,150,255))
    elif kind=='black':
        a=max(10*S,t2//4); pts=[]
        for i in range(0,w2//a+2): pts.append((i*a,t2*0.3 if i%2==0 else t2*0.7))
        d.line(pts,fill=(255,255,255,255),width=max(3,t2//12))
    else:
        pts=[(x,t2/2+math.sin(x/(t2*0.45))*t2*0.22) for x in range(0,w2,3)]
        for dy in (-t2*0.2,t2*0.2):
            d.line([(x,y+dy) for x,y in pts],fill=(120,190,235,255),width=max(3,t2//14))
    # gloss: vertical shading
    sh=Image.new('RGBA',(w2,t2),(0,0,0,0)); sd=ImageDraw.Draw(sh)
    for y in range(t2):
        f=y/t2; a=int(90*max(0,f-0.55)/0.45) ; sd.line((0,y,w2,y),fill=(0,0,0,a))
        b=int(110*max(0,0.3-f)/0.3); sd.line((0,y,w2,y),fill=(255,255,255,b)) if b else None
    im.alpha_composite(sh)
    m=Image.new('L',(w2,t2),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w2-1,t2-1),r,fill=255); im.putalpha(m)
    ol=Image.new('RGBA',(w2,t2),(0,0,0,0)); ImageDraw.Draw(ol).rounded_rectangle((0,0,w2-1,t2-1),r,outline=(60,60,80,140),width=4); im.alpha_composite(ol)
    return im.resize((w,t),Image.LANCZOS)
def put(o,x,y):
    sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).ellipse((x+o.width*.04,y+o.height-6,x+o.width*.96,y+o.height+14),fill=90); sh=sh.filter(ImageFilter.GaussianBlur(7)); cv.paste((60,40,20,255),(0,0),sh)
    cv.alpha_composite(o,(x,y))
def arrow(x,y,s=44):  # yellow glossy arrow pointing down at (x, y+..)
    pts=[(x-s*.35,y),(x+s*.35,y),(x+s*.35,y+s*.6),(x+s*.75,y+s*.6),(x,y+s*1.3),(x-s*.75,y+s*.6),(x-s*.35,y+s*.6)]
    g=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g).polygon(pts,fill=(255,200,40,255)); cv.alpha_composite(g.filter(ImageFilter.GaussianBlur(12)))
    L=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(L).polygon(pts,fill=(254,213,97,255),outline=(214,150,20,255)); cv.alpha_composite(L)
T={'yellow':96,'black':62,'white':40}; PW=400
def pair(x,y,top,bot):
    card(x,y,700,330)
    px=x+150
    put(plank(top,PW,T[top]),px,y+85)
    put(plank(bot,PW,T[bot]),px,y+225)
    arrow(px+60,y+20,44)   # marks the thicker (top) plank
    # arrow points down; rotate feel: place left of plank
pair(100,40,'yellow','black'); pair(870,40,'black','white')
# bottom: ordered planks thickest first
by=450
sh=Image.new('L',(W,H),0)
fx,fy,fw,fh=SW=(476,by,720,420)
card(fx,fy,fw,fh)
y=by+40
for n in ['yellow','black','white']:
    o=plank(n,520,T[n]); x=fx+100
    if n=='yellow':
        g=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(g).rounded_rectangle((x-18,y-18,x+520+18,y+T[n]+18),30,outline=(255,190,30,255),width=10); cv.alpha_composite(g.filter(ImageFilter.GaussianBlur(5)))
        ImageDraw.Draw(cv).rounded_rectangle((x-18,y-18,x+520+18,y+T[n]+18),30,outline=(255,190,30,255),width=8)
    put(o,x,y); y+=T[n]+55
cv.convert('RGB').save('output/grade 9/WE/G9-TRN-WE.webp','WEBP',quality=90)
