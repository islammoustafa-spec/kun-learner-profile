import sys
sys.path.insert(0,'/home/user/kun-learner-profile/work/g11/cnd')
from build import *
OUT='/home/user/kun-learner-profile/output/grade 11/CND/'
def hstack(parts,gap=24):
    h=max(p.height for p in parts); w=sum(p.width for p in parts)+gap*(len(parts)-1)
    c=Image.new('RGBA',(w,h),(0,0,0,0)); x=0
    for p in parts: c.alpha_composite(p,(x,(h-p.height)//2)); x+=p.width+gap
    return c
Q=lambda h: lib.fit(I['q'],int(h*0.85),int(h*0.85))
def tile(o,name,maxw=800,maxh=600):
    o=lib.fit(o,maxw,maxh)
    c=Image.new('RGBA',(1024,1024),(242,242,242,255))
    # contact shadow ellipse
    sh=Image.new('L',(1024,1024),0); d=ImageDraw.Draw(sh); cy=512+o.height//2; w=int(o.width*0.75)
    d.ellipse((512-w//2,cy-14,512+w//2,cy+16),fill=70); sh=sh.filter(ImageFilter.GaussianBlur(14))
    c=Image.composite(Image.new('RGBA',(1024,1024),(150,150,155,255)),c,sh)
    c.alpha_composite(o,(512-o.width//2,512-o.height//2))
    c.convert('RGB').save(OUT+name+'.webp','WEBP',quality=92)
def qm(o): return hstack([Q(o.height),o],10)
IND=(60,50,106)
def arr(d,col=IND,h=150): return lib.arrow(h,d,col)
ANS={
91:[I['dehum'],hstack([I['hygro'],arr('up',(255,140,30),260)],20),I['window'],lib.cross(I['dehum'])],
92:[I['kettle'],hstack([I['ice'],arr('right',IND,120),I['cupflame']],20),I['meltcup'],I['ice']],
93:[I['truck'],I['scaleH'],qm(I['box']),lib.cross(I['truck'])],
94:[I['fastweb'],qm(I['srvbad']),I['srvbad'],lib.cross(I['srvbad'])],
95:[lib.cross(I['salt']),I['salt'],qm(I['salt']),I['bulbhg']],
96:[I['bulb'],hstack([I['docok'],arr('right',IND,120),I['unlock']],20),I['robot'],I['docok']],
97:[I['receipt'],qm(I['receipt']),lib.cross(I['receipt']),I['box']],
98:[I['rivlow'],qm(I['melt']),I['melt'],lib.cross(I['melt'])],
99:[lib.cross(I['cold']),I['heater'],I['cold'],qm(I['cold'])],
100:[I['smoke'],I['brokenfan'],qm(I['detector']),lib.cross(I['detector'])],
}
if __name__=='__main__':
    for q,L in ANS.items():
        for l,o in zip('abcd',L): tile(o,f'q{q}-{l}')
    S='/tmp/claude-0/s/365946204365/scratchpad/'
    M=Image.new('RGB',(4*256,10*256))
    for r,q in enumerate(ANS):
        for c,l in enumerate('abcd'): M.paste(Image.open(OUT+f'q{q}-{l}.webp').resize((256,256)),(c*256,r*256))
    M.crop((0,0,1024,1280)).save(S+'an1.png'); M.crop((0,1280,1024,2560)).save(S+'an2.png')
