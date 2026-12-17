import sys; sys.path.insert(0,'work/g9/odd')
from lib import *
def pie(d,n,k,S=4):
    N=d*S; y,x=np.mgrid[0:N,0:N]; c=(N-1)/2; R=N/2*0.98
    dx=(x-c)/R; dy=(y-c)/R; rr=np.sqrt(dx**2+dy**2)
    ang=(np.degrees(np.arctan2(dx,-dy))%360)  # clockwise from top
    sec=np.floor(ang/(360/n)).astype(int)
    shaded=(sec<k)
    col=np.zeros((N,N,3)); col[...]=[250,248,240]
    col[shaded]=[240,140,30]
    # dividing lines
    for i in range(n):
        a=np.radians(i*360/n); 
        px=dx*np.cos(a)+dy*np.sin(a)   # along-line distance perpendicular
        # distance to ray direction (sin a, -cos a)
        t=dx*np.cos(a)+dy*np.sin(a)
        along=dx*np.sin(a)-dy*np.cos(a)
        line=(np.abs(t)<0.022)&(along>0)
        col[line]=[60,50,106]
    col[(rr>0.93)&(rr<=1)]=[60,50,106]
    # 3D shading
    z=np.sqrt(np.clip(1-np.minimum(rr,1)**2,0,1))
    df=np.clip(-0.35*dx-0.45*dy+0.8*z,0,1)
    col=col*(0.82+0.25*df[...,None])+(np.clip(-0.4*dx-0.5*dy+.77*z,0,1)**40)[...,None]*60
    a=Image.fromarray(((rr<=1)*255).astype('uint8')).filter(ImageFilter.GaussianBlur(S*.7))
    im=Image.fromarray(np.clip(col,0,255).astype('uint8')).convert('RGBA'); im.putalpha(a)
    return im.resize((d,d),Image.LANCZOS)
