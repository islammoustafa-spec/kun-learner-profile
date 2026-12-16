import numpy as np, os
from PIL import Image, ImageFilter, ImageDraw
from scipy import ndimage as ndi
S=1672/1024
bg=Image.open('work/raw/g6ord_WEbg.png').convert('RGB').resize((1672,941),Image.LANCZOS).convert('RGBA')
def raft(n,w):
    o=Image.open(f'work/g6/ord/rafts/{n}_cut.png').convert('RGBA'); k=w/o.width; return o.resize((w,int(o.height*k)),Image.LANCZOS)
def shadow(canvas,x,base,w,a=90):
    sh=Image.new('L',canvas.size,0); ImageDraw.Draw(sh).ellipse((x-w*.5,base-w*.07,x+w*.5,base+w*.08),fill=a)
    sh=sh.filter(ImageFilter.GaussianBlur(w*.04)); canvas.paste((10,40,70,255),(0,0),sh)
# rafts in order from flag: round (far), square, triangle (near)
spec=[('round',430,380,100),('square',620,445,135),('triangle',470,565,215)]
placed={}
for n,xp,bp,wp in spec:
    w=int(wp*S); x=int(xp*S); base=int(bp*S); o=raft(n,w); shadow(bg,x,base-int(o.height*.02),w)
    pos=(x-w//2,base-o.height); 
    if n=='triangle':
        a=np.asarray(o)[...,3]>40; big=ndi.binary_dilation(a,iterations=22)
        pad=40; gl=Image.new('L',(o.width+2*pad,o.height+2*pad),0); gl.paste(Image.fromarray((big*255).astype('uint8')),(pad,pad))
        gl=gl.filter(ImageFilter.GaussianBlur(14)); 
        ring=Image.new('L',gl.size,0); ring.paste(Image.fromarray(((big&~ndi.binary_dilation(a,iterations=8))*255).astype('uint8')).filter(ImageFilter.GaussianBlur(2)),(pad,pad))
        bg.paste((255,190,30,255),(pos[0]-pad,pos[1]-pad),gl.point(lambda v:int(v*.75)))
        bg.paste((255,205,60,255),(pos[0]-pad,pos[1]-pad),ring)
    bg.alpha_composite(o,pos); placed[n]=(pos,o.size)
# clue cards
def card(x,y,ahead,behind,W=330,H=410):
    sh=Image.new('L',bg.size,0); ImageDraw.Draw(sh).rounded_rectangle((x+6,y+12,x+W+6,y+H+12),34,fill=110); sh=sh.filter(ImageFilter.GaussianBlur(14)); bg.paste((20,20,40,255),(0,0),sh)
    d=ImageDraw.Draw(bg); d.rounded_rectangle((x,y,x+W,y+H),34,fill=(255,255,255,255),outline=(60,50,106,255),width=6)
    a=raft(ahead,175); b=raft(behind,175)
    bg.alpha_composite(a,(x+(W-175)//2,y+22)); bg.alpha_composite(b,(x+(W-175)//2,y+H-22-b.height))
    cx=x+W//2; ym=y+22+a.height+ (H-44-a.height-b.height)//2
    d.polygon([(cx,ym-28),(cx-34,ym+4),(cx-14,ym+4),(cx-14,ym+28),(cx+14,ym+28),(cx+14,ym+4),(cx+34,ym+4)],fill=(60,50,106,255))
card(40,40,'round','square'); card(1672-40-330,40,'square','triangle')
bg.convert('RGB').save('output/grade 6/WE/G6-ORD-WE.webp','WEBP',quality=90)
