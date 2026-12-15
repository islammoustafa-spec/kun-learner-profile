import numpy as np, pickle
from PIL import Image, ImageFilter
from scipy import ndimage as ndi
R='/home/user/kun-learner-profile/'
im=Image.open(R+'work/raw/g3fix_spoons.png').convert('RGB'); h=im.width//2
import sys; THR=float(sys.argv[1]); out=[]
for p in range(4):
    r,c=divmod(p,2); t=im.crop((c*h+14,r*h+14,(c+1)*h-14,(r+1)*h-14)); a=np.asarray(t).astype(float); g=a.mean(2)
    bg=ndi.gaussian_filter(ndi.median_filter(g[::8,::8],5),6); bg=np.kron(bg,np.ones((8,8)))[:g.shape[0],:g.shape[1]]
    d=bg-g  # darker than bg
    sd=np.sqrt(np.maximum(ndi.uniform_filter(g*g,7)-ndi.uniform_filter(g,7)**2,0)); m=(np.abs(d)>38)&~((d>38)&(sd<2.6)&(g<bg-25))
    m=ndi.binary_closing(m,iterations=3); m=ndi.binary_fill_holes(m); m=ndi.binary_opening(m,iterations=2)
    lab,n=ndi.label(m); s=ndi.sum(m,lab,range(1,n+1)); m=lab==(1+int(np.argmax(s)))
    # shadow trim: shadow = pixels far from bright/edge; remove pixels with low local variance and darker than 0.78*bg connected at boundary
    ys,xs=np.where(m); b=(xs.min(),ys.min(),xs.max()+1,ys.max()+1)
    al=Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.0))
    o=t.convert('RGBA'); o.putalpha(al); o=o.crop(b); out.append(o)
    w=Image.new('RGB',o.size,(205,160,115)); w.paste(o,(0,0),o); w.resize((o.width//2,o.height//2)).save(f'/tmp/claude-0/s/365946204365/scratchpad/spc{p}.png'); print(o.size)
pickle.dump(out,open('/tmp/claude-0/s/365946204365/scratchpad/sp2.pkl','wb'))
