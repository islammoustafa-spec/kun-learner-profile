import sys; sys.path.insert(0,"/home/user/kun-learner-profile/work/g11/vpt")
from comp import *
from scenes import CFG
OUT='/home/user/kun-learner-profile/output/grade 11/VPT/'
def coeffs(dst,src):
    A=[];B=[]
    for (x,y),(u,v) in zip(dst,src):
        A.append([x,y,1,0,0,0,-u*x,-u*y]);B.append(u)
        A.append([0,0,0,x,y,1,-v*x,-v*y]);B.append(v)
    return np.linalg.solve(np.array(A,float),np.array(B,float))
def backdrop(W=1600,H=860):
    a=np.zeros((H,W,3),float); yy=np.linspace(0,1,H)[:,None]
    top=np.array([196,225,245.]); bot=np.array([245,232,205.])
    wall=top*(1-yy)[...,None]+np.array([235,245,252.])*yy[...,None]
    a[:]=wall; fl=int(H*0.62); a[fl:]=np.array([226,196,150.])*(1-0.25*np.linspace(0,1,H-fl)[:,None,None])
    return Image.fromarray(a.astype('uint8')).convert('RGBA')
def content(kind):
    bg=backdrop(); W,H=bg.size; base=int(H*0.9)
    def put(name,h,cx,yb,flip=False):
        im=sized(name,h,flip); sh=Image.new('L',(W,H),0); ImageDraw.Draw(sh).ellipse((cx-im.width*0.5,yb-im.width*0.07,cx+im.width*0.5,yb+im.width*0.08),fill=110)
        sh=sh.filter(ImageFilter.GaussianBlur(9)); bg.paste(Image.new('RGBA',(W,H),(60,40,20,255)),(0,0),sh.point(lambda v:int(v*.7)))
        bg.alpha_composite(im,(int(cx-im.width/2),int(yb-im.height)))
    if kind=='377': put('rover_side',560,W//2,base)
    if kind=='378':
        put('shelf',720,W//2+40,int(H*0.78)); put('fan',430,W//2-250,base)
    if kind=='379':
        put('router',230,W//2-330,int(H*0.74)); put('fan',330,W//2+330,int(H*0.76))
        put('monitor',420,W//2-330,base); put('speaker',440,W//2+330,base)
    return bg.convert('RGB')
def paste(scene,ct):
    sc=scene.convert('RGB'); a=np.asarray(sc).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
    m=(g>170)&(r<150)&(b<110)&(g-r>60); m=ndi.binary_opening(m,iterations=2)
    lab,n=ndi.label(m); sz=ndi.sum(m,lab,range(1,n+1)); m=lab==(1+int(np.argmax(sz))); m=ndi.binary_fill_holes(m); ys,xs=np.where(m)
    s=xs+ys; d=xs-ys
    q=[(xs[s.argmin()],ys[s.argmin()]),(xs[d.argmax()],ys[d.argmax()]),(xs[s.argmax()],ys[s.argmax()]),(xs[d.argmin()],ys[d.argmin()])]
    cx=sum(p[0] for p in q)/4; cy=sum(p[1] for p in q)/4
    q=[(cx+(x-cx)*1.04,cy+(y-cy)*1.03) for x,y in q]
    cw,ch=ct.size; c=coeffs(q,[(0,0),(cw,0),(cw,ch),(0,ch)])
    w=ct.transform(sc.size,Image.PERSPECTIVE,tuple(c),Image.BICUBIC)
    mk=Image.new('L',sc.size,0); ImageDraw.Draw(mk).polygon([tuple(p) for p in q],fill=255)
    gm=Image.fromarray((ndi.binary_dilation(m,iterations=5)*255).astype('uint8'))
    mk=Image.fromarray(np.minimum(np.asarray(mk),np.asarray(gm))).filter(ImageFilter.GaussianBlur(1))
    o=sc.copy(); o.paste(w,(0,0),mk)
    A=np.asarray(o).astype(int); rr,gg,bb=A[...,0],A[...,1],A[...,2]
    zone=ndi.binary_dilation(m,iterations=12); res=(gg>rr+35)&(gg>bb+35)&zone; res=ndi.binary_dilation(res,iterations=2)&zone
    idx=ndi.distance_transform_edt(res,return_distances=False,return_indices=True); B=A.copy(); B[res]=A[idx[0][res],idx[1][res]]
    return Image.fromarray(B.astype('uint8'))
if __name__=='__main__':
    for n in sys.argv[1:]:
        suf,Q,H,items=CFG[n]
        sc=place(S(n,suf),Q,H,items)
        out=paste(sc,content(n)); out.save(OUT+f'q{n}.webp','WEBP',quality=92)
        sys.argv=sys.argv
