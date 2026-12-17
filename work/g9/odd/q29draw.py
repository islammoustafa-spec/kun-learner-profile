import sys; sys.path.insert(0,'work/g9/odd')
from lib import *
def board(side,line,S=3):
    """grid board RGBA; line=(y0,slope) in grid units (5 units)"""
    N=side*S; im=Image.new('RGBA',(N,N),(255,255,255,255)); d=ImageDraw.Draw(im)
    u=N/5
    for i in range(6):
        d.line([(i*u,0),(i*u,N)],fill=(170,175,205),width=S*2)
        d.line([(0,i*u),(N,i*u)],fill=(170,175,205),width=S*2)
    d.line([(S*4,0),(S*4,N)],fill=(60,50,106),width=S*8); d.line([(0,N-S*4),(N,N-S*4)],fill=(60,50,106),width=S*8)
    y0,m=line; pts=[]
    x=0; y=y0
    # line from (0,y0) up to the top or right edge
    xe=min(5,(5-y0)/m); ye=y0+m*xe
    P=lambda gx,gy:(gx*u*0.96+S*4,N-gy*u*0.96-S*4)
    a=P(0,y0); b=P(xe,ye)
    # shadow
    sh=Image.new('RGBA',(N,N),(0,0,0,0)); ImageDraw.Draw(sh).line([(a[0]+S*3,a[1]+S*5),(b[0]+S*3,b[1]+S*5)],fill=(0,0,0,90),width=S*13)
    sh=sh.filter(ImageFilter.GaussianBlur(S*3)); im.alpha_composite(sh)
    d=ImageDraw.Draw(im)
    d.line([a,b],fill=(205,100,10),width=S*14); d.line([a,b],fill=(240,140,30),width=S*10)
    d.line([(a[0]-S,a[1]-S*2),(b[0]-S,b[1]-S*2)],fill=(255,190,90),width=S*3)
    for p in (a,b):
        r=S*7; d.ellipse((p[0]-r,p[1]-r,p[0]+r,p[1]+r),fill=(240,140,30))
    mask=Image.new('L',(N,N),0); ImageDraw.Draw(mask).rounded_rectangle((0,0,N-1,N-1),radius=S*8,fill=255)
    im.putalpha(mask)
    return im.resize((side,side),Image.LANCZOS)
if __name__=='__main__':
    im=Image.open('work/raw/g9odd_blank29.png').convert('RGBA')
    boxes=[tuple(int(v*2.5) for v in b) for b in [(112,108,290,410),(322,108,497,410),(530,108,703,410),(738,108,912,410)]]
    lines=[(0,1),(0,2),(0,0.5),(2,1)]
    for b,l in zip(boxes,lines):
        side=int((b[2]-b[0])*0.72); cx=(b[0]+b[2])//2; cy=(b[1]+b[3])//2-8
        shadow_paste(im,board(side,l),(cx-side//2,cy-side//2),off=(4,7),blur=7,alpha=80)
    im.convert('RGB').save('work/raw/g9odd_q29.png')
