import sys; sys.path.insert(0,"/home/user/kun-learner-profile/work/g11/vpt")
from comp import *
from screens import backdrop
from scenes import CFG
HT['pit_front']=0.95; HT['pit_back']=0.95
suf,Q,H,_=CFG['371']
sc=place(S('371',suf),Q,H,[('pit_front',0.5,0.45,False,1.15)])
bg=backdrop(900,500); W,Hh=bg.size
sh=Image.new('L',(W,Hh),0); im=sized('pit_back',330); cx=W//2; yb=440
ImageDraw.Draw(sh).ellipse((cx-im.width*0.5,yb-14,cx+im.width*0.5,yb+16),fill=110); sh=sh.filter(ImageFilter.GaussianBlur(8))
bg.paste(Image.new('RGBA',(W,Hh),(60,40,20,255)),(0,0),sh.point(lambda v:int(v*.7))); bg.alpha_composite(im,(cx-im.width//2,yb-im.height))
bg=bg.convert('RGB'); iw,ih=520,289; ins=bg.resize((iw,ih),Image.LANCZOS)
pad=10; ox,oy=1090,30
fr=Image.new('RGBA',(iw+2*pad,ih+2*pad),(0,0,0,0)); m=Image.new('L',fr.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,fr.width-1,fr.height-1),radius=18,fill=255)
glow=Image.new('RGBA',sc.size,(0,0,0,0)); gm=Image.new('L',sc.size,0); ImageDraw.Draw(gm).rounded_rectangle((ox-6,oy-6,ox+fr.width+6,oy+fr.height+6),radius=24,fill=255)
gm=gm.filter(ImageFilter.GaussianBlur(14)); out=sc.convert('RGBA'); out.paste(Image.new('RGBA',sc.size,(255,190,30,255)),(0,0),gm)
gold=Image.new('RGBA',fr.size,(255,190,30,255)); out.paste(gold,(ox,oy),m)
out.paste(ins.convert('RGBA'),(ox+pad,oy+pad))
out.convert('RGB').save('/home/user/kun-learner-profile/output/grade 11/WE/G11-VPT-WE.webp','WEBP',quality=92)
