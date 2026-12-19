import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g10/odd')
from lib import *
def bevel_poly(pts,color,S=3,pad=12):
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    w=int(max(xs)-min(xs))+2*pad; h=int(max(ys)-min(ys))+2*pad
    N=(w*S,h*S); m=Image.new('L',N,0)
    ImageDraw.Draw(m).polygon([((x-min(xs)+pad)*S,(y-min(ys)+pad)*S) for x,y in pts],fill=255)
    mk=np.asarray(m).astype(float)/255
    hh=ndi.gaussian_filter(ndi.distance_transform_edt(mk>0.5),S*3)
    hh=np.minimum(hh,S*12)
    gy,gx=np.gradient(hh)
    n=np.sqrt(gx**2+gy**2)+1e-6
    light=np.clip(-(gx*-0.6+gy*-0.8)/n*np.clip(n*3,0,1),-1,1)
    base=np.array(color,float)[None,None,:]
    col=base*(1+0.38*light[...,None])
    col=col*(0.92+0.1*np.clip(hh/(S*12),0,1)[...,None])
    a=m.filter(ImageFilter.GaussianBlur(S*0.6))
    im=Image.fromarray(np.clip(col,0,255).astype('uint8')).convert('RGBA'); im.putalpha(a)
    return im.resize((w,h),Image.LANCZOS)
def square(s,c): return bevel_poly([(0,0),(s,0),(s,s),(0,s)],c)
def rect(w,h,c): return bevel_poly([(0,0),(w,0),(w,h),(0,h)],c)
def rhombus(w,h,c): return bevel_poly([(w/2,0),(w,h/2),(w/2,h),(0,h/2)],c)
def trapezoid(w,h,c): return bevel_poly([(w*.22,0),(w*.78,0),(w,h),(0,h)],c)
COL=dict(sq=(40,120,220),re=(240,140,30),rh=(50,170,70),tr=(140,60,190))
def shapes24(u):
    return [square(u,COL['sq']),rect(int(u*1.5),int(u*.8),COL['re']),rhombus(int(u*1.15),int(u*1.5),COL['rh']),trapezoid(int(u*1.4),int(u*.85),COL['tr'])]
def tile(obj,out,zoom=1.0):
    cv=Image.new('RGBA',(1024,1024),(242,242,242,255))
    x=(1024-obj.width)//2; y=(1024-obj.height)//2
    sh=Image.new('L',(1024,1024),0); w=int(obj.width*.7)
    ImageDraw.Draw(sh).ellipse((512-w//2,y+obj.height-6,512+w//2,y+obj.height+22),fill=55)
    sh=sh.filter(ImageFilter.GaussianBlur(14)); cv.paste((150,150,150,255),(0,0),sh)
    cv.alpha_composite(obj,(x,y)); cv.convert('RGB').save(out,'WEBP',quality=92)
