import sys; sys.path.insert(0,"/home/user/kun-learner-profile/work/g10/odd")
from shapes import *
from pie import pie
RAW='/home/user/kun-learner-profile/work/raw/'; O='/home/user/kun-learner-profile/output/grade 10/ODD/'
IND=(60,50,106); OR=(240,140,30)
# ---------- q23 dots
def dots(rows,D,step):
    W=(max(rows)-1)*step+D; H=(len(rows)-1)*step+D
    im=Image.new('RGBA',(W,H),(0,0,0,0)); dd=shaded_disc(D,(70,60,130))
    for r,c in enumerate(rows):
        x0=(W-((c-1)*step+D))/2
        for k in range(c): im.alpha_composite(dd,(int(x0+k*step),r*step))
    return im
im=Image.open(RAW+'g10odd_blank23.png').convert('RGBA')
cx=[(68+335)/2,(365+622)/2,(657+915)/2,(945+1210)/2]; cy=481
lay={0:[7],1:[11],2:[13],3:[5,5,5]}  # scene order 7,11,13,15
D=24; st=30
for i in range(4):
    d=dots(lay[i],D,st)
    shadow_paste(im,d,(int(cx[i]*2-d.width/2),int(cy*2-d.height/2)),off=(3,5),blur=4,alpha=110)
im.convert('RGB').save(RAW+'g10odd_q23.png')
# answers: A 13, B 15 (3x5), C 7, D 11
AD=58; AS=72
for L,rows in zip('abcd',[[13],[5,5,5],[7],[11]]): tile(dots(rows,AD,AS),O+f'q23-{L}.webp')
# ---------- q28 fractions
def cells(w,h,nx,ny,k,S=3):
    N=(w*S,h*S); im=Image.new('RGBA',N,(250,248,240,255)); d=ImageDraw.Draw(im)
    cw=w*S/nx; ch=h*S/ny; i=0
    for r in range(ny):
        for c in range(nx):
            if i<k: d.rectangle((c*cw,r*ch,(c+1)*cw,(r+1)*ch),fill=OR+(255,))
            i+=1
    lw=S*3
    for c in range(nx+1): d.line([(c*cw,0),(c*cw,h*S)],fill=IND,width=lw)
    for r in range(ny+1): d.line([(0,r*ch),(w*S,r*ch)],fill=IND,width=lw)
    d.rectangle((0,0,w*S-1,h*S-1),outline=IND,width=S*6)
    arr=np.asarray(im).astype(float)
    yy=np.linspace(0,1,h*S)[:,None]; xx=np.linspace(0,1,w*S)[None,:]
    arr[...,:3]*=(1.08-0.2*(0.5*yy+0.5*xx))[...,None]
    im=Image.fromarray(np.clip(arr,0,255).astype('uint8')); 
    m=Image.new('L',N,0); ImageDraw.Draw(m).rounded_rectangle((0,0,w*S-1,h*S-1),radius=S*6,fill=255); im.putalpha(m)
    return im.resize((w,h),Image.LANCZOS)
def frac_objs(sq,bw,bh):
    return {'sq':cells(sq,sq,2,2,3),'ci':pie(sq,8,6),'b9':cells(bw,bh,12,1,9),'b8':cells(bw,bh,12,1,8)}
im=Image.open(RAW+'g10odd_blank28.png').convert('RGBA')
cxs=[207,494,778,1064]; cy=365
o=frac_objs(300,390,80)
for x,key in zip(cxs,['sq','ci','b9','b8']):
    s=o[key]; shadow_paste(im,s,(int(x*2-s.width/2),int(cy*2-s.height/2)),off=(5,9),blur=8,alpha=110)
im.convert('RGB').save(RAW+'g10odd_q28.png')
o=frac_objs(520,780,130)
for L,key in zip('abcd',['b8','sq','ci','b9']): tile(o[key],O+f'q28-{L}.webp')
# ---------- q29 graphs: lines going down
def board10(side,kind,S=3):
    N=side*S; im=Image.new('RGBA',(N,N),(255,255,255,255)); d=ImageDraw.Draw(im); u=N/5
    for i in range(6):
        d.line([(i*u,0),(i*u,N)],fill=(170,175,205),width=S*2); d.line([(0,i*u),(N,i*u)],fill=(170,175,205),width=S*2)
    d.line([(S*4,0),(S*4,N)],fill=IND,width=S*8); d.line([(0,N-S*4),(N,N-S*4)],fill=IND,width=S*8)
    P=lambda gx,gy:(gx*u*0.96+S*4,N-gy*u*0.96-S*4)
    if kind=='steady': pts=[(0.3,4.6),(4.6,0.3)]
    elif kind=='steep': pts=[(1.0,4.7),(3.0,0.3)]
    elif kind=='gentle': pts=[(0.3,3.9),(4.7,1.7)]
    else: pts=[(0.3+i*0.05,0.5+4.1*np.exp(-(i*0.05)*0.9/1.0*1.0)) for i in range(0,89)]
    if kind=='curve': pts=[(0.3+t,0.4+4.1*np.exp(-t*1.1)) for t in np.linspace(0,4.4,90)]
    pp=[P(*p) for p in pts]
    sh=Image.new('RGBA',(N,N),(0,0,0,0)); ImageDraw.Draw(sh).line([(a+S*3,b+S*5) for a,b in pp],fill=(0,0,0,90),width=S*13,joint='curve')
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(S*3))); d=ImageDraw.Draw(im)
    d.line(pp,fill=(205,100,10),width=S*14,joint='curve'); d.line(pp,fill=(240,140,30),width=S*10,joint='curve')
    d.line([(a-S,b-S*2) for a,b in pp],fill=(255,190,90),width=S*3,joint='curve')
    for p in (pp[0],pp[-1]):
        r=S*7; d.ellipse((p[0]-r,p[1]-r,p[0]+r,p[1]+r),fill=(240,140,30))
    mask=Image.new('L',(N,N),0); ImageDraw.Draw(mask).rounded_rectangle((0,0,N-1,N-1),radius=S*8,fill=255); im.putalpha(mask)
    return im.resize((side,side),Image.LANCZOS)
im=Image.open(RAW+'g10odd_blank29.png').convert('RGBA')
cxs=[210,489,777,1071]; cy=360
for x,k in zip(cxs,['steady','steep','gentle','curve']):
    b=board10(350,k); shadow_paste(im,b,(int(x*2-175),int(cy*2-175)),off=(4,7),blur=7,alpha=80)
im.convert('RGB').save(RAW+'g10odd_q29.png')
for L,k in zip('abcd',['steady','steep','gentle','curve']): tile(board10(760,k),O+f'q29-{L}.webp')
