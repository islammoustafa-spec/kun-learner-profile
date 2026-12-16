import sys
from items import *
OUT='/home/user/kun-learner-profile/output/grade 6/'
RAW='/home/user/kun-learner-profile/work/raw/'
import os
os.makedirs(OUT+'ANA',exist_ok=True); os.makedirs(OUT+'WE',exist_ok=True)
K=1.672
WIN={ # preview px (1000 wide): cx,cy,w,h for TL,TR,BL,BR
33:[(408,165,147,144),(592,165,147,144),(408,397,147,144),(592,397,147,144)],
35:[(394,189,148,138),(604,189,148,138),(394,390,148,138),(604,395,148,138)],
36:[(410,191,126,123),(590,191,126,123),(410,392,126,123),(590,392,126,123)],
37:[(389,196,133,122),(607,196,133,122),(389,420,133,122),(607,420,133,122)],
38:[(402,182,140,129),(597,182,140,129),(402,372,140,129),(597,372,140,129)],
39:[(408,194,125,110),(588,194,125,110),(408,390,125,110),(588,390,125,110)],
}
RAWF={33:'g6ana_e33.png',35:'g6ana_e35.png',36:'g6ana_e36.png',37:'g6ana_f37.png',38:'g6ana_f38.png',39:'g6ana_f39.png'}
def base(q):
    return Image.open(RAW+RAWF[q]).convert('RGB').resize((1672,941),Image.LANCZOS)
def scene(q,groups,fill=0.82,we=None):
    """groups: [TL,TR,BL,(BR or None)] ; we= group in BR"""
    bg=base(q); W=WIN[q]
    gl=list(groups)+([we] if we else [])
    sc=min(min(W[i][2]*K*fill/g['w'],W[i][3]*K*fill/g['h']) for i,g in enumerate(gl))
    for i,g in enumerate(gl):
        cx,cy,w,h=W[i]; place(bg,g,cx*K,cy*K,sc,blur=None,op=0.28,shift=(3,5))
    if we:
        cx,cy,w,h=W[3]; glow(bg,cx*K,cy*K,w*K,h*K)
    return bg
def glow(bg,cx,cy,w,h):
    lay=Image.new('RGBA',bg.size,(0,0,0,0)); d=ImageDraw.Draw(lay)
    box=[cx-w/2-6,cy-h/2-6,cx+w/2+6,cy+h/2+6]
    d.rounded_rectangle(box,24,outline=(255,190,30,255),width=9)
    g=lay.filter(ImageFilter.GaussianBlur(14)); bg.paste(g,(0,0),g); bg.paste(g,(0,0),g)
    d.rounded_rectangle(box,24,outline=(255,205,60,255),width=7)
    bg.paste(lay,(0,0),lay)
def tile(groups,path,fill=0.62):
    sc=fill*1024/max(max(g['w'],g['h']) for g in groups)
    # prefer groups cropped to same zoom
    t=[]
    for i,g in enumerate(groups):
        T=Image.new('RGB',(1024,1024),(242,242,242))
        place(T,g,512,512,sc,blur=22,op=0.18,shift=(1,3),shcol=(120,120,120))
        T.save(OUT+f'ANA/{path}-{"abcd"[i]}.webp','WEBP',quality=92); t.append(T)
    return t
def save(im,p): im.convert('RGB').save(p,'WEBP',quality=90)
def sheet(tiles,p):
    W=Image.new('RGB',(4*300,300))
    for i,t in enumerate(tiles): W.paste(t.resize((300,300)),(i*300,0))
    W.save(p)
SP='/tmp/claude-0/s/365946204365/scratchpad/'
def q33():
    s=scene(33,[hexw(),hexcut(),octw()],we=octcut(8)) # placeholder WE not used
    return s

def run(qs):
    for q in qs:
        if q==33:
            save(scene(33,[hexw(),octw(),hexcut()]),OUT+'ANA/q33.webp')
            T=tile([octcut(6),octcut(2),octcut(8),octw()],'q33'); sheet(T,SP+'a33.png')
        if q==35:
            save(scene(35,[sq(1,3),circ(1,2),sq(0,9)]),OUT+'ANA/q35.webp')
            T=tile([circ(0,6),circ(1,6),circ(0,2),circ(0,4)],'q35'); sheet(T,SP+'a35.png')
        if q==36:
            save(scene(36,[half('arrow','R','T'),half('arrow','R','T'),half('arrow','L','B')],fill=0.90),OUT+'ANA/q36.webp')
            T=tile([half('arrow','L','T'),half('arrow','R','B'),half('arrow','R','T'),half('arrow','L','B')],'q36',fill=0.72); sheet(T,SP+'a36.png')
        if q==37:
            save(scene(37,[mix('sq',2,'ci',3),mix('st',4,'mo',1),mix('sq',3,'ci',2)],fill=0.92),OUT+'ANA/q37.webp')
            T=tile([mix('st',1,'mo',1),mix('st',4,'mo',1),mix('st',1,'mo',4),mix('mo',4,'st',1)],'q37'); sheet(T,SP+'a37.png')
        if q==38:
            save(scene(38,[arrows(1,360,-90,False),fishes(1,360,0,False),arrows(2,230,0,True)],fill=0.92),OUT+'ANA/q38.webp')
            T=tile([fishes(2,230,90,False),fishes(2,230,90,True),fishes(1,230,90,True),fishes(2,360,90,True)],'q38',fill=0.68); sheet(T,SP+'a38.png')
        if q==39:
            save(scene(39,[rowsG(3,1,'ci'),rowsG(4,1,'st'),rowsG(6,2,'ci')],fill=1.0),OUT+'ANA/q39.webp')
            T=tile([rowsG(8,2,'st'),rowsG(8,1,'st'),rowsG(4,2,'st'),rowsG(6,2,'st')],'q39',fill=0.98); sheet(T,SP+'a39.png')
if __name__=='__main__': run([int(a) for a in sys.argv[1:]])
def q34a():
    T=tile([keyG(225),keyG(135),keyG(0),arrowG(135)],'q34',fill=0.72); sheet(T,SP+'a34.png')
