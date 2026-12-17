"""v3: items rest INSIDE the pans. Pan rim ellipses measured from the empty backgrounds (GEO)."""
import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g9/equ')
from comp import *
import chain, math
OUT='/home/user/kun-learner-profile/output/grade 9/EQU/'
drum,weight,jerry,chest=icons(R+'g9equ_icons1_nobg.png')
camel,falcon,oryx,sack=icons(R+'g9equ_icons2_nobg.png')
# (cx,cy,a,b) of the RIM ellipse, 2560 px coordinates, measured on the background
GEO={
'g9equ_bal004b':[(635,1062,475,170),(1915,1062,475,170)],
'g9equ_bal005':[(623,1064,500,77),(1938,1064,500,77)],
'g9equ_bal006':[(667,1056,506,107),(1893,1056,504,107)],
'g9equ_bal007':[(663,1124,490,146),(1890,1124,487,146)],
'g9equ_bal008':[(637,1100,520,77),(1928,1100,525,77)],
'g9equ_bal009':[(688,1151,475,132),(1873,1151,473,132)],
'g9equ_bal121':[(659,1158,472,104),(1910,1158,467,104)],
'g9equ_bal122':[(673,1103,520,192),(1897,1103,523,192)],
'g9equ_bal123':[(650,1124,537,137),(1907,1124,533,137)],
'g9equ_bal130':[(637,1159,510,84),(1931,1159,515,84)],
}
F=0.42      # bottom row stands at cy+F*b  (inside the pan)
MARG=0.03  # margin from the rim, as fraction of a
def halfchord(g,y):
    cx,cy,a,b=g; t=(y-cy)/b; return a*math.sqrt(max(0,1-t*t))-MARG*a
def restore_rim(im,bg,g,m=12):
    cx,cy,a,b=g
    W,H=im.size; yy,xx=np.mgrid[0:H,0:W]
    t=np.clip((xx-cx)/(a+4),-1,1)
    yc=cy+b*np.sqrt(1-t**2)-m
    mask=((yy>yc)&(np.abs(xx-cx)<a+6)&(yy<cy+b+90)).astype('uint8')*255
    mk=Image.fromarray(mask).filter(ImageFilter.GaussianBlur(1.4))
    im.paste(bg,(0,0),mk)
def stack(im,g,main,n,dw,extras,cols=5,step=0.92,fx=F,spacing=1.0,gap=0.08):
    """main icon n times in rows of `cols` from the bottom; extras=[(icon,width)] stand on the pan floor
    right of the bottom row. Returns placed items (for checks)."""
    cx,cy,a,b=g; by=cy+fx*b
    nb=min(cols,n); h=sized(main,dw).height
    items=[]
    for i in range(nb): items.append((main,dw,i*dw*spacing))
    x=(nb-1)*dw*spacing+dw*spacing/2   # right edge of drums
    xs=[]
    for ic,w in extras:
        x+=gap*dw; items.append((ic,w,x+w/2)); x+=w
    # centre bottom group at pan centre
    left=-dw/2; right=x; off=cx-(left+right)/2
    placed=[(ic,w,off+px,by,0) for ic,w,px in items]
    drum_cx=off+((nb-1)*dw*spacing)/2
    rem=n-nb; r=1
    while rem>0:
        m=min(cols,rem); rem-=m
        for i in range(m):
            px=drum_cx+(i-(m-1)/2)*dw*spacing
            placed.append((main,dw,px,by-r*h*step,r))
        r+=1
    return placed,left+off,right+off
def draw(im,placed):
    for ic,w,x,y,r in sorted(placed,key=lambda p:p[4]):
        i2=sized(ic,w); shadow(im,x,y,w,110 if r==0 else 140)
        im.paste(i2,(int(x-i2.width/2),int(y-i2.height)),i2)
def fit_dw(gs,n_units,fx=F,cap=170):
    """largest drum width so a bottom row of n_units (in drum widths) fits in every pan"""
    best=cap
    for g in gs:
        hc=halfchord(g,g[1]+fx*g[3]); best=min(best,2*hc/n_units)
    return best
def scene(q,bg,nl,nr,jar=False,wl=0.95,wr=1.45,cap=170,only_weight_right=False):
    gl,gr=GEO[bg]; main=jerry if jar else drum
    im=Image.open(R+bg+'.png').convert('RGB'); base=im.copy()
    units=max(min(5,nl)+wl+0.08, (min(5,nr)+wr+0.08) if not only_weight_right else wr)
    dw=fit_dw((gl,gr),units+0.0,cap=cap)
    pl,l0,l1=stack(im,gl,main,nl,dw,[(weight,dw*wl)])
    if only_weight_right: pr,r0,r1=stack(im,gr,main,0,dw,[(weight,dw*wr)]) 
    else: pr,r0,r1=stack(im,gr,main,nr,dw,[(weight,dw*wr)])
    draw(im,pl); draw(im,pr)
    for g in (gl,gr):
        restore_rim(im,base,g)
    info=dict(dw=dw,L=(l0,l1,gl[0]-halfchord(gl,gl[1]+F*gl[3]),gl[0]+halfchord(gl,gl[1]+F*gl[3])),
              R=(r0,r1,gr[0]-halfchord(gr,gr[1]+F*gr[3]),gr[0]+halfchord(gr,gr[1]+F*gr[3])))
    return im,info

def group(im,g,ics,fitw,gap=0.04):
    """standing group on pan floor; ics=[(icon,base_height)] scaled together to fit width fitw"""
    cx,cy,a,b=g; by=cy+F*b
    ws=[ic.width*h/ic.height for ic,h in ics]
    tot=sum(ws)+gap*sum(ws)/len(ws)*(len(ws)-1); s=min(1.0,fitw/tot)
    ws=[w*s for w in ws]; gp=gap*sum(ws)/len(ws)*1
    tot=sum(ws)+gp*(len(ws)-1); x=cx-tot/2; placed=[]
    for (ic,h),w in zip(ics,ws):
        placed.append((ic,w,x+w/2,by,0)); x+=w+gp
    return placed,(cx-tot/2,cx+tot/2)
def scene121():
    bg='g9equ_bal121'; gl,gr=GEO[bg]
    im=Image.open(R+bg+'.png').convert('RGB'); base=im.copy()
    fl=2*halfchord(gl,gl[1]+F*gl[3]); fr=2*halfchord(gr,gr[1]+F*gr[3])
    # same scale for both pans (relative sizes kept): scale so the wider group fits
    H={'camel':520,'falcon':470,'oryx':560,'chest':330}
    def w(ic,h): return ic.width*h/ic.height
    sL=sum(w(i,H[k]) for i,k in ((camel,'camel'),(falcon,'falcon')))*1.04
    sR=sum(w(i,H[k]) for i,k in ((oryx,'oryx'),(chest,'chest')))*1.04
    s=min(fl/sL,fr/sR,1.0)
    pl,el=group(im,gl,[(camel,H['camel']*s),(falcon,H['falcon']*s)],fl)
    pr,er=group(im,gr,[(oryx,H['oryx']*s),(chest,H['chest']*s)],fr)
    draw(im,pl); draw(im,pr)
    for g in (gl,gr): restore_rim(im,base,g)
    return im,dict(s=s,L=el,R=er,chordL=(gl[0]-fl/2,gl[0]+fl/2),chordR=(gr[0]-fr/2,gr[0]+fr/2))
