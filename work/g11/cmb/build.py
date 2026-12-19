import sys,os;sys.path.insert(0,'work/g11/cmb')
from lap import *
import draw
T='/tmp/claude-0/s/365946204365/scratchpad/c11/';os.makedirs(T,exist_ok=True)
# G11 id -> (raw, board bbox)
M={'q221':('g9cmb227',(680,200,1440,770)),'q222':('g9cmb228',(720,170,1490,755)),'q223':('g9cmb229',(720,165,1450,725)),
'q224':('g9cmb230',(740,115,1520,800)),'q225':('g10cmb224',(690,150,1490,705)),'q226':('g9cmb221',(770,165,1500,780)),
'q227':('g9cmb222',(770,218,1520,785)),'q228':('g9cmb223',(710,185,1510,785)),'q229':('g9cmb224',(740,215,1430,755)),
'q230':('g9cmb225',(810,135,1540,790)),'WE':('g9cmbWE',(720,165,1450,725))}
def bg(name):
    im=Image.open(f'work/raw/{M[name][0]}.png').convert('RGBA').resize((W,H),Image.LANCZOS)
    bb=lockbox_bbox(im);boardx=M[name][1][0]
    bb=(bb[0],bb[1],bb[2],bb[3]+6)
    laptop(im,bb,boardx,{'q221':90,'WE':120}.get(name,50));p=T+name+'_bg.png';im.convert('RGB').save(p);return p
for n in sys.argv[1:]:
    p=bg(n);bx=M[n][1]
    if n=='WE':
        draw.we(p,'output/grade 11/WE/G11-CMB-WE.webp',bx)
        continue
    bxx=bx;x0,y0,x1,y1=bxx
    CH=min(130,(y1-y0-110)//4 - 0);CH=min(130,((y1-y0)-80-110)//4) if False else min(130,(y1-y0-110)//4)
    os.environ['CH']=str(CH);os.environ['CW']=str(min(260,CH*2))
    draw.question(p,T+n+'.png',bxx)
    Image.open(T+n+'.png').convert('RGB').resize((1672,941)).save(f'output/grade 11/CMB/{n}.webp',quality=90)
