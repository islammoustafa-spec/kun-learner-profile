import sys; sys.path.insert(0,'work/g9/odd')
from pie import *
from q29draw import board
O='output/grade 9/ODD/'
def tile(obj,out,shadow_w=None):
    cv=Image.new('RGBA',(1024,1024),(242,242,242,255))
    x=(1024-obj.width)//2; y=(1024-obj.height)//2
    # soft contact shadow
    sh=Image.new('L',(1024,1024),0); w=int(obj.width*.7)
    ImageDraw.Draw(sh).ellipse((512-w//2,y+obj.height-6,512+w//2,y+obj.height+22),fill=55)
    sh=sh.filter(ImageFilter.GaussianBlur(14)); cv.paste((150,150,150,255),(0,0),sh)
    cv.alpha_composite(obj,(x,y)); cv.convert('RGB').save(out,'WEBP',quality=92)
# q23 dots
D=64; step=80
def dots(rows):
    W=(max(rows)-1)*step+D; H=step+D
    im=Image.new('RGBA',(W,H),(0,0,0,0)); dd=shaded_disc(D,(70,60,130))
    for r,c in enumerate(rows):
        for k in range(c):
            im.alpha_composite(dd,(int((W-((c-1)*step+D))/2+k*step),r*step))
    return im
for L,rows in zip('abcd',[[7,7],[6,5],[4,4],[9,9]]): tile(dots(rows),O+f'q23-{L}.webp')
# q28 pies
for L,(n,k) in zip('abcd',[(8,3),(2,1),(4,2),(8,4)]): tile(pie(560,n,k),O+f'q28-{L}.webp')
# q29 boards
for L,l in zip('abcd',[(0,1),(0,2),(0,0.5),(2,1)]): tile(board(560,l),O+f'q29-{L}.webp')
s=Image.new('RGB',(1600,1200))
for j,q in enumerate(['q23','q28','q29']):
    for i,L in enumerate('abcd'): s.paste(Image.open(O+f'{q}-{L}.webp').resize((400,400)),(i*400,j*400))
s.save('/tmp/claude-0/s/365946204365/scratchpad/codeans.png')
