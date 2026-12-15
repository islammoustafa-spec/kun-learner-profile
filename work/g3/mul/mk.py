import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
# lanes: per id [(in,out),(in,out),(in,None)]
L={'001':[(1,2),(3,6),(4,None)],'002':[(2,4),(5,10),(3,None)],'003':[(4,8),(1,2),(6,None)],
'004':[(1,3),(4,12),(2,None)],'005':[(2,6),(4,12),(5,None)],'006':[(7,14),(9,18),(8,None)],
'007':[(1,4),(2,8),(3,None)],'008':[(3,9),(5,15),(4,None)],'009':[(2,8),(3,12),(5,None)],
'APP1':[(5,10),(2,4),(7,None)],'WE':[(3,6),(4,8),(6,12)]}
def cards(im,want=5):
    for th in (185,170,155,140,125):
        r=cards1(im,th)
        if len(r)>=want: return r
    return r
def cards1(im,th):
    a=np.asarray(im).astype(int)
    m=(a.min(2)>th)&((a.max(2)-a.min(2))<40)
    m=ndi.binary_opening(m,iterations=3)
    lab,n=ndi.label(m)
    out=[]
    for i,sl in enumerate(ndi.find_objects(lab),1):
        h=sl[0].stop-sl[0].start; w=sl[1].stop-sl[1].start
        area=(lab[sl]==i).sum()
        if w>180 and h>80 and sl[0].start>120 and sl[1].start>400 and sl[0].stop<1300 and area/(w*h)>0.6 and w<900: out.append((sl[1].start,sl[0].start,sl[1].stop,sl[0].stop))
    return out
def draw(k,src,dst,gold=False,dbg=False):
    im=Image.open(src).convert('RGB')
    cs=cards(im,6 if k=='WE' else 5)
    if dbg: print(k,len(cs),cs)
    W,H=im.size
    lay=Image.new('RGBA',im.size,(0,0,0,0)); sh=Image.new('RGBA',im.size,(0,0,0,0))
    d=ImageDraw.Draw(lay); ds=ImageDraw.Draw(sh)
    # assign: sort by lane (x centre), then y
    cs=sorted(cs,key=lambda c:(c[0]+c[2])/2)
    lanes=[]
    # cluster by x
    xs=[(c[0]+c[2])/2 for c in cs]
    groups=[[],[],[]]
    for c in cs:
        x=(c[0]+c[2])/2; g=min(2,int(x/(W/3)))
        groups[g].append(c)
    boxes={}
    for g in range(3):
        gs=sorted(groups[g],key=lambda c:c[1])
        boxes[g]=gs
    PITCH=[1e9]
    for g,(a,b) in enumerate(L[k]):
        for (n,rows,bx) in [(a,1,boxes[g][0])]+([(b,b//a,boxes[g][1])] if b else []):
            x0,y0,x1,y1=bx; per=n//rows
            PITCH[0]=min(PITCH[0],(x1-x0)*0.8/per,(y1-y0)*0.8/rows)
    PITCH[0]=min(PITCH[0],110)
    def dots(box,n,rows):
        x0,y0,x1,y1=box; cw=x1-x0; ch=y1-y0
        per=n//rows
        pitch=PITCH[0]
        r=pitch*0.36
        cx=(x0+x1)/2; cy=(y0+y1)/2
        for j in range(rows):
            for i in range(per):
                x=cx+(i-(per-1)/2)*pitch; y=cy+(j-(rows-1)/2)*pitch
                ds.ellipse([x-r+r*.15,y-r+r*.3,x+r+r*.15,y+r+r*.3],fill=(40,30,70,120))
                d.ellipse([x-r,y-r,x+r,y+r],fill=(255,150,20,255),outline=(200,95,0,255),width=max(2,int(r*.1)))
                d.ellipse([x-r*.6,y-r*.7,x-r*.05,y-r*.2],fill=(255,215,120,255))
    for g,(a,b) in enumerate(L[k]):
        t=boxes[g][0]; dots(t,a,1)
        if b is not None:
            if len(boxes[g])<2: print('MISSING bottom card',g); continue
            dots(boxes[g][1],b,b//a)
    sh=sh.filter(ImageFilter.GaussianBlur(4))
    out=im.convert('RGBA'); out.alpha_composite(sh); out.alpha_composite(lay)
    if gold:
        c3=[boxes[2][0],boxes[2][1]]
        gx0=min(c[0] for c in c3)-70; gx1=max(c[2] for c in c3)+70
        gy0=min(c[1] for c in c3)-110; gy1=max(c[3] for c in c3)+110
        g=Image.new('RGBA',im.size,(0,0,0,0)); gd=ImageDraw.Draw(g)
        gd.rounded_rectangle([gx0,gy0,gx1,gy1],radius=40,outline=(255,190,30,255),width=14)
        out.alpha_composite(g.filter(ImageFilter.GaussianBlur(18))); out.alpha_composite(g)
    out.convert('RGB').save(dst)
if __name__=='__main__':
    k=sys.argv[1]; draw(k,f'work/raw/g3mul/{k}.png',f'work/raw/g3mul/{k}_done.png',gold=(k=='WE'),dbg=True)
