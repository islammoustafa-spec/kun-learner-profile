import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
R='/home/user/kun-learner-profile/work/raw/'
APPROX={
 'g9odd_q27':[(168,367,692,1118),(753,367,1252,1118),(1314,367,1819,1118),(1871,367,2386,1118)],
 'g10odd_q21':[(302,422,698,930),(824,422,1214,930),(1346,422,1735,930),(1862,423,2256,930)],
 'g10odd_q22':[(180,414,666,1040),(756,414,1226,1041),(1333,414,1799,1041),(1897,418,2369,1041)],
 'g10odd_q25':[(239,536,723,1170),(775,536,1255,1170),(1317,536,1791,1170),(1843,536,2290,1170)],
 'g10odd_q26':[(190,398,692,980),(753,398,1262,980),(1314,398,1819,980),(1871,398,2370,980)],
 'g10odd_q27':[(269,435,723,1026),(796,435,1240,1026),(1311,435,1745,1026),(1813,435,2281,1026)],
 'g10odd_blank23':[(150,765,640,1163),(732,765,1237,1163),(1314,765,1819,1163),(1886,765,2416,1163)],
 'g10odd_blank24':[(282,438,744,1102),(802,438,1231,1102),(1323,438,1745,1102),(1822,438,2266,1102)],
 'g10odd_blank28':[(181,383,661,1078),(750,383,1228,1078),(1323,383,1794,1078),(1886,383,2361,1078)],
 'g10odd_blank29':[(159,315,680,1127),(735,315,1240,1127),(1317,315,1816,1127),(1889,315,2389,1127)],
}
def navy(a):
    r,g,b=a[...,0].astype(int),a[...,1].astype(int),a[...,2].astype(int)
    return (r<150)&(b>=r+4)&(g<r+2)&(b<175)
def refine(a,box):
    x0,y0,x1,y1=box; w=x1-x0; h=y1-y0; P=70
    m=navy(a)
    sub=m[y0-P:y1+P, x0-P:x1+P]
    H,W=sub.shape
    mid_r=sub[int(H*.25):int(H*.75)]
    cs=mid_r.sum(0); rs=sub[:,int(W*.25):int(W*.75)].sum(1)
    xl=np.argmax(cs[:int(W*.28)]); xr=int(W*.72)+np.argmax(cs[int(W*.72):])
    yt=np.argmax(rs[:int(H*.2)]); yb=int(H*.8)+np.argmax(rs[int(H*.8):])
    return (x0-P+xl,y0-P+yt,x0-P+xr,y0-P+yb)
def rects(name):
    a=np.asarray(Image.open(R+name+'.png').convert('RGB'))
    rc=[refine(a,b) for b in APPROX[name]]
    ws=[r[2]-r[0] for r in rc]; mw=float(np.median(ws))
    mt=float(np.median([r[1] for r in rc])); mb=float(np.median([r[3] for r in rc]))
    out=[]
    for r,b in zip(rc,APPROX[name]):
        if abs((r[2]-r[0])-mw)<0.06*mw: cx=(r[0]+r[2])/2
        else: cx=(b[0]+b[2])/2
        out.append((int(cx-mw/2),int(mt),int(cx+mw/2),int(mb)))
    return out
def clean(im,rc,inset=17):
    a=np.asarray(im.convert('RGB')).astype(float)
    out=a.copy()
    for (x0,y0,x1,y1) in rc:
        X0,Y0,X1,Y1=x0+inset,y0+inset,x1-inset,y1-inset
        h=Y1-Y0; w=X1-X0
        def prof(arr):
            p=ndi.median_filter(arr,size=(121,1),mode='nearest'); return ndi.gaussian_filter(p,(15,0),mode='nearest')
        T=prof(np.median(a[Y0-1:Y0+3,X0:X1],axis=0)) 
        B=prof(np.median(a[Y1-3:Y1+1,X0:X1],axis=0))
        L=prof(np.median(a[Y0:Y1,X0-1:X0+3],axis=1))
        Rr=prof(np.median(a[Y0:Y1,X1-3:X1+1],axis=1))
        allp=np.concatenate([T,B,L,Rr]); p=np.percentile(allp,75,axis=0)-3
        ref=np.median(allp[allp.sum(1)>=np.percentile(allp.sum(1),50)],axis=0)
        T,B,L,Rr=[np.clip(q_,ref-12,ref+8) for q_ in (T,B,L,Rr)]
        u=np.linspace(0,1,w)[None,:,None]; v=np.linspace(0,1,h)[:,None,None]
        Tn=T[None,:,:]; Bn=B[None,:,:]; Ln=L[:,None,:]; Rn=Rr[:,None,:]
        c00=T[0]; c10=T[-1]; c01=B[0]; c11=B[-1]
        C=(1-v)*Tn+v*Bn+(1-u)*Ln+u*Rn-((1-u)*(1-v)*c00+u*(1-v)*c10+(1-u)*v*c01+u*v*c11)
        rng=np.random.RandomState(1)
        C=C+ndi.gaussian_filter(rng.randn(h,w),1.2)[...,None]*1.0
        al=np.ones((h,w)); 
        f=10; al[:f]*=np.linspace(0,1,f)[:,None]; al[-f:]*=np.linspace(1,0,f)[:,None]; al[:,:f]*=np.linspace(0,1,f)[None,:]; al[:,-f:]*=np.linspace(1,0,f)[None,:]
        al=al[...,None]
        out[Y0:Y1,X0:X1]=a[Y0:Y1,X0:X1]*(1-al)+C*al
    return Image.fromarray(np.clip(out,0,255).astype('uint8')).convert('RGBA')
if __name__=='__main__':
    import sys
    for n in APPROX:
        im=Image.open(R+n+'.png').convert('RGB'); rc=rects(n); print(n,rc)
        d=ImageDraw.Draw(im)
        for r in rc: d.rectangle(r,outline=(255,0,255),width=5)
        im.resize((1280,720)).save(f'/tmp/claude-0/s/365946204365/scratchpad/rc_{n}.png')
