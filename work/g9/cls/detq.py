import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g9/cls')
from build import *
S='/tmp/claude-0/s/365946204365/scratchpad/'
for q in [261,262,263,264,265,266,267,268,269,270]:
    bg=Image.open(f'/home/user/kun-learner-profile/work/raw/g9cls_b{q}.png').convert('RGB').resize((1672,941),Image.LANCZOS)
    try: quad,m=detect_quad(bg,q)
    except Exception as e: print(q,'ERR',e); continue
    d=ImageDraw.Draw(bg); d.polygon([tuple(p) for p in quad],outline=(255,0,0),width=4)
    print(q,[tuple(int(v) for v in p) for p in quad]); bg.resize((557,314)).save(S+f'dq{q}.png')
