import sys, os
from items import *
OUT='/home/user/kun-learner-profile/output/grade 9/'
RAW='/home/user/kun-learner-profile/work/raw/'
SP='/tmp/claude-0/s/365946204365/scratchpad/'
os.makedirs(OUT+'ANA',exist_ok=True); os.makedirs(OUT+'WE',exist_ok=True)
K=1672/800
def W4(tl,tr,bl,br,w,h): return [(tl[0],tl[1],w,h),(tr[0],tr[1],w,h),(bl[0],bl[1],w,h),(br[0],br[1],w,h)]
WIN={
41:W4((325,145),(467,145),(325,313),(467,313),112,98),
39:W4((306,128),(490,128),(306,337),(490,337),136,128),
40:W4((322,153),(475,153),(322,322),(475,322),118,115),
33:W4((307,151),(494,151),(307,319),(494,319),126,120),
34:W4((316,135),(480,135),(316,312),(480,312),116,113),
35:W4((325,125),(477,125),(325,308),(477,308),120,120),
36:W4((324,145),(475,145),(324,321),(475,321),126,114),
37:W4((308,130),(491,130),(308,307),(491,307),130,120),
38:W4((337,164),(461,164),(337,312),(461,312),100,97),
}
RAWF={q:f'g9ana_e{q}.png' for q in (33,34,35,36,37,38,39,40,41)}
def base(q): return Image.open(RAW+RAWF[q]).convert('RGB').resize((1672,941),Image.LANCZOS)
def glow(bg,cx,cy,w,h):
    lay=Image.new('RGBA',bg.size,(0,0,0,0)); d=ImageDraw.Draw(lay)
    box=[cx-w/2-6,cy-h/2-6,cx+w/2+6,cy+h/2+6]
    d.rounded_rectangle(box,24,outline=(255,190,30,255),width=9)
    g=lay.filter(ImageFilter.GaussianBlur(14)); bg.paste(g,(0,0),g); bg.paste(g,(0,0),g)
    d.rounded_rectangle(box,24,outline=(255,205,60,255),width=7)
    bg.paste(lay,(0,0),lay)
def scene(q,groups,fill=0.82,we=None,indep=False,fills=None,win=None):
    bg=base(q); W=win or WIN[q]
    gl=list(groups)+([we] if we else [])
    fs=fills or [fill]*len(gl)
    sc0=min(min(W[i][2]*K*fs[i]/g['w'],W[i][3]*K*fs[i]/g['h']) for i,g in enumerate(gl))
    for i,g in enumerate(gl):
        cx,cy,w,h=W[i]
        sc=min(w*K*fs[i]/g['w'],h*K*fs[i]/g['h']) if indep else sc0
        place(bg,g,cx*K,cy*K,sc,blur=None,op=0.28,shift=(3,5))
    if we:
        cx,cy,w,h=W[3]; glow(bg,cx*K,cy*K,w*K,h*K)
    return bg
def tile(groups,path,fill=0.62,wide=None):
    mx=max(max(g['w'],g['h']) for g in groups); sc=fill*1024/mx
    t=[]
    for i,g in enumerate(groups):
        T=Image.new('RGB',(1024,1024),(242,242,242))
        place(T,g,512,512,sc,blur=22,op=0.18,shift=(1,3),shcol=(120,120,120))
        T.save(OUT+f'ANA/{path}-{"abcd"[i]}.webp','WEBP',quality=92); t.append(T)
    return t
def save(im,p): im.convert('RGB').save(p,'WEBP',quality=90)
def sheet(tiles,p):
    Wd=Image.new('RGB',(4*300,300))
    for i,t in enumerate(tiles): Wd.paste(t.resize((300,300)),(i*300,0))
    Wd.save(p)
def overlay(q):
    bg=base(q); d=ImageDraw.Draw(bg)
    for cx,cy,w,h in WIN[q]: d.rectangle([(cx-w/2)*K,(cy-h/2)*K,(cx+w/2)*K,(cy+h/2)*K],outline=(255,0,0),width=3)
    bg.resize((836,470)).save(SP+f'ov{q}.png')
