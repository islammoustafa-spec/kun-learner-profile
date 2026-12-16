import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
def coeffs(dst, src):
    A=[]; B=[]
    for (x,y),(u,v) in zip(dst,src):
        A.append([x,y,1,0,0,0,-u*x,-u*y]); B.append(u)
        A.append([0,0,0,x,y,1,-v*x,-v*y]); B.append(v)
    return np.linalg.solve(np.array(A,float),np.array(B,float))
def paste(scene, content, quad, out, crop=None):
    s=Image.open(scene).convert('RGB'); c=Image.open(content).convert('RGB')
    if crop: c=c.crop(crop)
    k=s.width/1024; q=[(x*k,y*k) for x,y in quad]
    w,h=c.size
    co=coeffs(q,[(0,0),(w,0),(w,h),(0,h)])
    warped=c.transform(s.size,Image.PERSPECTIVE,tuple(co),Image.BICUBIC)
    m=Image.new('L',s.size,0); ImageDraw.Draw(m).polygon(q,fill=255); m=m.filter(ImageFilter.GaussianBlur(1))
    s.paste(warped,(0,0),m); s.save(out)
if __name__=='__main__':
    sc,ct,out=sys.argv[1:4]; quad=eval(sys.argv[4]); paste(sc,ct,quad,out)
