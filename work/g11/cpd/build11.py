import sys, json, math
sys.path.insert(0,'/home/user/kun-learner-profile/work/g10/cpd')
import build10 as B10
from build10 import *
ROOT='/home/user/kun-learner-profile'
B10.OUT=OUT=f'{ROOT}/output/grade 11/CPD'; B10.WEOUT=WEOUT=f'{ROOT}/output/grade 11/WE'
B10.S10=json.load(open(f'{ROOT}/work/sheet11.json'))
CELLS['s']=SHP.flip(SHP.S4)  # S piece chirality so the key set tiles by rotation only
CELLS['v3']=[(0,0),(0,1),(1,1)]
STY9['v3']=((230,90,60),'check')
STY9['i3']=(PU,'none')
def star():
    pts=[]
    for k in range(6):
        a=math.radians(60*k); pts.append((math.cos(a),math.sin(a)))
        a=math.radians(60*k+30); pts.append((math.sqrt(3)*math.cos(a),math.sqrt(3)*math.sin(a)))
    mx=min(p[0] for p in pts); my=min(p[1] for p in pts)
    return dict(polys=[[(x-mx,y-my) for x,y in pts]],col=BLUE)
def star_tris():
    t=list(hex_target(1)); v=[(math.cos(math.radians(60*k)),math.sin(math.radians(60*k))) for k in range(7)]
    for k in range(6):
        a=math.radians(60*k+30); t.append([v[k],v[k+1],(math.sqrt(3)*math.cos(a),math.sqrt(3)*math.sin(a))])
    return t
def para(): return dict(polys=[[P_(0,0),P_(3,0),P_(3,2),P_(0,2)]],col=BLUE)
def para_tris(): return [T(k,i,j) for i in range(3) for j in range(2) for k in 'ud']
O={
'G11-CPD-001':('x001',R(5,4),[['j','l','l','s','s'],['o','l','l','s','s'],['l','l','l','s','s'],['j','l','l','s']]),
'G11-CPD-002':('x002',R(5,3),[['V','U','V'],['U','U','V'],['P','U'],['P','U','V']]),
'G11-CPD-003':('x003',hexa(1),[['tz','tri','tri','tri','rh'],['sq','sq','tri','tri'],['tz','tri','tri','tri'],['tz','tri','tri']]),
'G11-CPD-004':('x004',R(5,5),[['V','N','P','T'],['V','N','P','T','P'],['P','N','P','T','P'],['N','N','P','T','P']]),
'G11-CPD-005':('x005',R(10,4),[['L','P','T','T','U','V','V','V'],['X','P','T','T','U','V','V','V'],['P','P','T','T','U','V','V','V'],['L','P','T','T','U','V','V']]),
'G11-CPD-006':('x006',para(),[['rh']*5,['rh']*6+['tri'],['tz']*3+['sq'],['rh']*6]),
'G11-CPD-007':('x007',R(8,5),[['N','N','P','T','T','W','W','Y'],['L','N','P','T','T','W','W'],['L','N','P','T','T','W','W','Y'],['F','N','P','T','T','W','W','Y']]),
'G11-CPD-008':('x008',R(10,5),[['I','N','L','V','V','V','W','W','Z'],['I','N','L','V','V','V','W','W','Z','Z'],['X','N','L','V','V','V','W','W','Z','Z'],['N','N','L','V','V','V','W','W','Z','Z']]),
'G11-CPD-009':('x009',star(),[['tz','tz']+['tri']*6,['rh','rh']+['tri']*6,['tz','tz']+['tri']*5,['tz','tz']+['tri']*6+['sq']]),
'G11-CPD-APP1':('xAPP1',R(3,3),[['i3','i3'],['i3','i3','v3'],['i3','i3','i3','m'],['i3','i3','i3']]),
}
B10.O=O
B10.BG={'x001':'005','x002':'006','x003':'007','x004':'008','x005':'009','x006':'APP1','x007':'g10new','x008':'001','x009':'002','xAPP1':'003','WE':'WE'}
def verify(only=None):
    cells={'001':(5,4),'002':(5,3),'004':(5,5),'005':(10,4),'007':(8,5),'008':(10,5),'APP1':(3,3)}
    for i,(bg,tg,opts) in O.items():
        n=i.split('-')[-1]
        if only and n not in only: continue
        for L,o in zip('abcd',opts):
            if n in cells:
                w,h=cells[n]; ps=[CELLS[k] for k in o]
                if sum(len(p) for p in ps)!=w*h: print(i,L,'count mismatch',sum(len(p) for p in ps),w*h); continue
                print(i,L,'rot:',bool(SHP.solve(w,h,ps,False)),'flip:',bool(SHP.solve(w,h,ps,True)),flush=True)
            else:
                tt={'003':TRI['hx'] and [T(k,i2,j) for k,i2,j in TRI['hx']],'006':para_tris(),'009':star_tris()}[n]
                if any(k not in TRI for k in o): print(i,L,'has square -> False'); continue
                print(i,L,'n',sum(len(TRI[k]) for k in o),'target',len(tt),'rot',tri_cover(tt,o),'flip',tri_cover(tt,o,True),flush=True)
def make_we():
    c=base9('WE'); x0,y0,x1,y1=box_of('WE'); cx=float((x0+x1)/2); h=float(y1-y0); y0=float(y0)
    u=min(h*0.105,110.)
    sty=[(PU,'none'),(OR,'diag'),(TE,'check'),(PK,'dots')]
    def D(k): d=cells([(0,0),(0,1)],sty[k][0]); d['pat']=sty[k][1]; return d
    TT=cells([(i,j) for i in range(4) for j in range(2)],BLUE)
    ty=y0+h*0.04; put2(c,TT,u,cx-2*u,ty,sa=0.25)
    my=ty+2*u+h*0.06
    xs=[cx-3.6*u,cx-1.3*u,cx+1.0*u,cx+3.3*u]
    for k in range(4): put2(c,D(k),u,xs[k],my)
    by=my+2*u+h*0.07
    fx0,fx1=cx-2*u-0.4*u,cx+2*u+0.4*u; fy0,fy1=by-0.4*u,by+2*u+0.4*u
    gl=Image.new('RGBA',c.size,(0,0,0,0)); d=ImageDraw.Draw(gl)
    d.rounded_rectangle((fx0,fy0,fx1,fy1),radius=int(u*0.25),fill=(255,190,30,80))
    c.alpha_composite(gl.filter(ImageFilter.GaussianBlur(u*0.15)))
    d=ImageDraw.Draw(c); d.rounded_rectangle((fx0,fy0,fx1,fy1),radius=int(u*0.25),outline=(255,190,30),width=max(5,int(u*0.07)))
    for k in range(4): put2(c,D(k),u,cx-2*u+k*u,by)
    c.convert('RGB').save(f'{WEOUT}/G11-CPD-WE.webp','WEBP',quality=90); return round(u),(fy1,y1)
if __name__=='__main__':
    args=sys.argv[1:]
    if 'verify' in args: verify([a for a in args if a!='verify'])
    else:
        for i in O:
            if args and i not in args: continue
            print(i,B10.make_scene(i),B10.make_answers(i),flush=True)
        if not args or 'WE' in args: print(make_we())
