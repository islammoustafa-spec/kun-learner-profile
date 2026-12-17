import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g9/equ')
import scenes as sc, chain
from comp import *
S=2.56
OUT='/home/user/kun-learner-profile/output/grade 9/EQU/'
DWQ={124:76,125:76,126:76,127:76,128:66,129:76,130:80}
for q,c in list(sc.CFG.items()):
    c=list(c); c[4]=DWQ[q]; sc.CFG[q]=tuple(c)
def chains(im,bgname,cxs,by,dw):
    b=Image.open(R+bgname+'.png').convert('RGB')
    for cx in cxs: chain.front_chain(im,b,((cx-3.4*dw)*2.56,0,(cx+3.4*dw)*2.56,by*2.56))
res={}
for q in sc.CFG:
    bg,cl,cr,by,dw,nl,nr,sl,sr=sc.CFG[q]
    im=sc.render(q); chains(im,bg,(cl,cr),by,dw); res[q]=im
# 122: jerrycans
bg,cl,cr,by,dw,nl,nr=sc.JC[122]; dw=84
im=Image.open(R+bg+'.png').convert('RGB'); dwp=dw*S
sc.pan(im,cl*S,by*S,sc.jerry,nl,[(sc.weight,dwp*0.95)],dwp)
sc.pan(im,cr*S,by*S,sc.jerry,nr,[(sc.weight,dwp*1.9)],dwp)
chains(im,bg,(cl,cr),by,dw); res[122]=im
# 123
bg='g9equ_bal123'; im=Image.open(R+bg+'.png').convert('RGB'); dwp=84*S
sc.pan(im,253*S,468*S,sc.jerry,12,[(sc.weight,dwp*0.95)],dwp)
sc.pan(im,745*S,468*S,sc.jerry,0,[(sc.weight,dwp*2.0)],dwp)
chains(im,bg,(253,745),468,84); res[123]=im
# 121
im=Image.open(R+'g9equ_bal121.png').convert('RGB')
camel,falcon,oryx,sack=icons(R+'g9equ_icons2_nobg.png')
def put(ic,w,x,y):
    ic=sized(ic,w*S); shadow(im,x*S,y*S,w*S,120); im.paste(ic,(int(x*S-ic.width/2),int(y*S-ic.height)),ic)
by=488; k=1.3
put(camel,150*k,257-72*k,by); put(falcon,95*k,257+110*k,by+6)
put(oryx,130*k,745-75*k,by); put(sc.chest,120*k,745+92*k,by+4)
chains(im,'g9equ_bal121',(257,745),by,95); res[121]=im
for q,im in res.items():
    im.resize((1672,941),Image.LANCZOS).save(OUT+'q%d.webp'%q,'WEBP',quality=90)
    im.resize((1672,941),Image.LANCZOS).save('/tmp/claude-0/s/365946204365/scratchpad/n%d.png'%q)
