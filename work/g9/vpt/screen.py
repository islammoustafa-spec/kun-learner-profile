import sys, numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
def quad(scene):
    a=np.asarray(scene.convert('RGB')).astype(int); H,W,_=a.shape
    r,g,b=a[...,0],a[...,1],a[...,2]
    m=(b>200)&(g>180)&(r>120)&(r<215)&(b-r>25)&(np.arange(W)[None,:]>W*0.5)
    m=ndi.binary_opening(m,iterations=3)
    lab,n=ndi.label(m); sz=ndi.sum(m,lab,range(1,n+1)); top=set(np.unique(lab[0:3]))
    sz=[0 if (i+1) in top else s for i,s in enumerate(sz)]; k=1+int(np.argmax(sz)); m=lab==k
    m=ndi.binary_fill_holes(m)
    ys,xs=np.where(m)
    s=xs+ys; d=xs-ys
    tl=(xs[s.argmin()],ys[s.argmin()]); br=(xs[s.argmax()],ys[s.argmax()])
    tr=(xs[d.argmax()],ys[d.argmax()]); bl=(xs[d.argmin()],ys[d.argmin()])
    return [tl,tr,br,bl], m
def coeffs(dst,src):
    A=[];B=[]
    for (x,y),(u,v) in zip(dst,src):
        A.append([x,y,1,0,0,0,-u*x,-u*y]);B.append(u)
        A.append([0,0,0,x,y,1,-v*x,-v*y]);B.append(v)
    return np.linalg.solve(np.array(A,float),np.array(B,float))
def paste(scene_png, content_png, out, shrink=0.045):
    sc=Image.open(scene_png).convert('RGB'); ct=Image.open(content_png).convert('RGB')
    q,m=quad(sc); print(q)
    cx=sum(p[0] for p in q)/4; cy=sum(p[1] for p in q)/4
    q=[(cx+(x-cx)*(1-shrink),cy+(y-cy)*(1-shrink)) for x,y in q]
    # fit content aspect: crop content to the quad's aspect
    w=(np.hypot(q[1][0]-q[0][0],q[1][1]-q[0][1])+np.hypot(q[2][0]-q[3][0],q[2][1]-q[3][1]))/2
    h=(np.hypot(q[3][0]-q[0][0],q[3][1]-q[0][1])+np.hypot(q[2][0]-q[1][0],q[2][1]-q[1][1]))/2
    ar=ct.width/ct.height
    ct=ct.resize((1000,int(1000/ar)),Image.LANCZOS); cw,ch=ct.size
    src=[(0,0),(cw,0),(cw,ch),(0,ch)]
    c=coeffs(q,src)  # maps dest(x,y)->src
    warped=ct.transform(sc.size,Image.PERSPECTIVE,tuple(c),Image.BICUBIC)
    # mask of quad
    from PIL import ImageDraw
    mk=Image.new('L',sc.size,0); ImageDraw.Draw(mk).polygon([tuple(p) for p in q],fill=255)
    # subtle glass gloss: diagonal lighter band
    out_im=sc.copy(); out_im.paste(warped,(0,0),mk)
    out_im.save(out); print('ok',out)
if __name__=='__main__': paste(sys.argv[1],sys.argv[2],sys.argv[3])
