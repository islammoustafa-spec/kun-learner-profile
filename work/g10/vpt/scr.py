import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
sys.path.insert(0,'work/g9/vpt')
def coeffs(dst,src):
    A=[];B=[]
    for (x,y),(u,v) in zip(dst,src):
        A.append([x,y,1,0,0,0,-u*x,-u*y]);B.append(u)
        A.append([0,0,0,x,y,1,-v*x,-v*y]);B.append(v)
    return np.linalg.solve(np.array(A,float),np.array(B,float))
def paste(scene,content,out,crop=None,cc=None):
    sc=Image.open(scene).convert('RGB'); ct=Image.open(content).convert('RGB')
    if cc: ct=ct.crop(cc)
    a=np.asarray(sc).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
    m=(g>170)&(r<150)&(b<110)&(g-r>60)
    m=ndi.binary_opening(m,iterations=2)
    lab,n=ndi.label(m); sz=ndi.sum(m,lab,range(1,n+1)); m=lab==(1+int(np.argmax(sz)))
    m=ndi.binary_fill_holes(m); ys,xs=np.where(m)
    s=xs+ys; d=xs-ys
    q=[(xs[s.argmin()],ys[s.argmin()]),(xs[d.argmax()],ys[d.argmax()]),(xs[s.argmax()],ys[s.argmax()]),(xs[d.argmin()],ys[d.argmin()])]
    print(q, m.sum())
    # expand quad slightly to cover green fringe
    cx=sum(p[0] for p in q)/4; cy=sum(p[1] for p in q)/4
    q=[(cx+(x-cx)*1.06,cy+(y-cy)*0.99) for x,y in q]
    cw,ch=ct.size
    c=coeffs(q,[(0,0),(cw,0),(cw,ch),(0,ch)])
    w=ct.transform(sc.size,Image.PERSPECTIVE,tuple(c),Image.BICUBIC)
    mk=Image.new('L',sc.size,0); ImageDraw.Draw(mk).polygon([tuple(p) for p in q],fill=255)
    gm=Image.fromarray((ndi.binary_dilation(m,iterations=4)*255).astype('uint8'))
    mk=Image.fromarray(np.minimum(np.asarray(mk),np.asarray(gm))).filter(ImageFilter.GaussianBlur(1))
    o=sc.copy(); o.paste(w,(0,0),mk)
    A=np.asarray(o).astype(int); rr,gg,bb=A[...,0],A[...,1],A[...,2]
    res=(gg>rr+35)&(gg>bb+35)&ndi.binary_dilation(m,iterations=12)
    res=ndi.binary_dilation(res,iterations=2)&ndi.binary_dilation(m,iterations=12)
    idx=ndi.distance_transform_edt(res,return_distances=False,return_indices=True)
    B=A.copy(); B[res]=A[idx[0][res],idx[1][res]]
    o=Image.fromarray(B.astype('uint8'))
    if crop: o=o.crop(crop)
    o.resize((1672,941),Image.LANCZOS).save(out,'WEBP',quality=92)
R='work/raw/'; O='output/grade 10/VPT/'
paste(R+'g10vpt377_2.png',R+'g10vpt377_screen.png',O+'q377.webp',crop=(266,150,2560,1440),cc=(260,120,1150,621))
paste(R+'g10vpt378_2.png',R+'g10vpt378_screen.png',O+'q378.webp',cc=(150,0,1230,608))
paste(R+'g10vpt379_1.png',R+'g10vpt379_screen.png',O+'q379.webp',cc=(190,250,1010,711))
