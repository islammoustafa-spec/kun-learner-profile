import numpy as np, json
from PIL import Image, ImageDraw
# approximate card rects (from visual inspection of G9 scenes)
AP={91:[(377,99,807,820),(870,100,1308,818)],
92:[(416,155,812,820),(865,155,1277,820)],
93:[(443,130,809,848),(863,130,1243,849)],
94:[(391,116,799,810),(865,116,1277,810)],
95:[(365,102,814,843),(856,105,1301,843)],
96:[(288,157,552,796),(571,157,826,796),(849,157,1104,796),(1123,157,1380,796)],
97:[(172,119,488,834),(515,119,818,834),(849,119,1154,834),(1180,119,1497,834)],
98:[(352,147,657,799),(683,147,985,799),(1015,147,1308,799)],
99:[(299,150,628,814),(663,150,1005,814),(1038,150,1384,814)],
100:[(340,115,810,847),(866,112,1331,847)]}
def navy(a): return (a.max(2)<80)&(a[...,2]>=a[...,0]+3)
def refine(q):
    im=Image.open(f'output/grade 9/CND/q{q}.webp').convert('RGB'); a=np.asarray(im).astype(int); n=navy(a)
    out=[]
    for x0,y0,x1,y1 in AP[q]:
        cy0,cy1=y0+60,y1-60; cx0,cx1=x0+60,x1-60
        def edge(vals,rng,step):
            for i in rng:
                if vals(i)>0.75: return i
        fx=lambda x: n[cy0:cy1,x].mean()
        fy=lambda y: n[y,cx0:cx1].mean()
        X0=edge(fx,range(x0-40,x0+60),1); X1=edge(fx,range(x1+40,x1-60,-1),1)+1
        Y0=edge(fy,range(y0-40,y0+60),1); Y1=edge(fy,range(y1+40,y1-60,-1),1)+1
        out.append((X0,Y0,X1,Y1))
    return out
if __name__=='__main__':
    R={q:refine(q) for q in AP}; json.dump(R,open('work/g11/cnd/cards.json','w')); print(R)
    tiles=[]
    for q in range(91,101):
        im=Image.open(f'output/grade 9/CND/q{q}.webp').convert('RGB'); d=ImageDraw.Draw(im)
        for b in R[q]: d.rectangle(b,outline=(255,0,0),width=3)
        tiles.append(im.resize((836,470)))
    M=Image.new('RGB',(1672,470*5))
    for i,t in enumerate(tiles): M.paste(t,((i%2)*836,(i//2)*470))
    M.save('/tmp/claude-0/s/365946204365/scratchpad/det3.png')
