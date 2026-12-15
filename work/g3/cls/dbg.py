import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g3/cls')
from build import *
names=['b%d'%q for q in range(241,251)]+['bwe']
c=Image.new('RGB',(1672,941*2//1)); 
tiles=[]
for n in names:
    bg=Image.open(RAW+n+'.png').convert('RGB').resize((1672,941)); quad,m=detect_quad(bg,int(n[1:]) if n[1:].isdigit() else None)
    d=ImageDraw.Draw(bg); d.polygon([tuple(p) for p in quad],outline=(255,0,255),width=5); print(n,[tuple(int(v) for v in p) for p in quad])
    tiles.append(bg.resize((418,235)))
c=Image.new('RGB',(418*4,235*3))
for i,t in enumerate(tiles): c.paste(t,((i%4)*418,(i//4)*235))
c.save('/tmp/claude-0/s/365946204365/scratchpad/dbg.jpg')
