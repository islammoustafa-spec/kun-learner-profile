import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g3/cls')
from build import *
SPEC={241:[('teddy',3,1),('car',2,1)],242:[('shirt',4,1),('hat',3,1)],243:[('carrot',5,1),('potato',2,1)],
244:[('chair',6,1),('table',2,1)],245:[('pencil',7,0.9),('ruler',1,0.8)],246:[('cup',6,1),('plate',3,1)],
247:[('pillow',8,1),('pillow',2,0.55)],248:[('sandal',9,0.78),('boot',1,0.9)],249:[('button',7,1),('button',7,0.55)],250:[('lemon',2,1),('orange',4,1)]}
def items_for(q):
    bg=Image.open(RAW+f'b{q}.png').convert('RGB').resize((1672,941),Image.LANCZOS)
    quad,m=detect_quad(bg,q); inner=inset_quad(quad,0.05)
    p=[np.array(x) for x in inner]; w_=(np.linalg.norm(p[1]-p[0])+np.linalg.norm(p[2]-p[3]))/2; h_=(np.linalg.norm(p[3]-p[0])+np.linalg.norm(p[2]-p[1]))/2
    W_=1200; H_=int(1200*h_/w_); return make_items(SPEC[q],W_,H_,q),(W_,H_)
def scene_for(q,save=True):
    bg=Image.open(RAW+f'b{q}.png').convert('RGB').resize((1672,941),Image.LANCZOS) if q!=0 else None
    quad,m=detect_quad(bg,q)
    inner=inset_quad(quad,0.05)
    # layer is in inner-area coordinates; layout inside it
    p=[np.array(x) for x in inner]; w_=(np.linalg.norm(p[1]-p[0])+np.linalg.norm(p[2]-p[3]))/2; h_=(np.linalg.norm(p[3]-p[0])+np.linalg.norm(p[2]-p[1]))/2
    W_=1200; H_=int(1200*h_/w_)
    items=make_items(SPEC[q],W_,H_,q)
    lay=render_with_shadow(items,(W_,H_))
    out=warp_onto(bg,lay,inner)
    if save: out.save(OUT+f'CLS/q{q}.webp','WEBP',quality=90)
    return out,quad
if __name__=='__main__':
    os.makedirs(OUT+'CLS',exist_ok=True)
    for q in map(int,sys.argv[1:]):
        o,quad=scene_for(q); print(q,[tuple(int(v) for v in p) for p in quad])
