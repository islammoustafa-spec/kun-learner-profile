import sys; sys.path.insert(0,"/home/user/kun-learner-profile/work/g11/vpt")
import sys
from comp import *
OUT='/home/user/kun-learner-profile/output/grade 11/VPT/'
# n: (file suffix, quad FL,FR,BR,BL, H, items)
CFG={
'371':('_1',[(380,500),(1190,650),(1420,400),(580,285)],230,[('fan',0.22,0.45),('router',0.5,0.45),('speaker',0.78,0.45)]),
'372':('_2',[(396,528),(1230,500),(1120,300),(370,370)],210,[('lamp',0.2,0.45),('globe',0.5,0.45),('monitor',0.8,0.45)]),
}

CFG.update({
'373':('_2',[(338,496),(1398,670),(1458,480),(588,360)],270,[('mon_front',0.45,0.4)]),
'374':('_2',[(336,410),(1120,600),(1380,470),(524,320)],240,[('fan',0.2,0.12),('router',0.78,0.12),('speaker',0.2,0.78),('monitor',0.78,0.78)]),
'375':('_2',[(260,420),(1050,560),(1230,390),(430,290)],230,[('shelf',0.5,0.55),('fan',0.2,0.35),('speaker',0.8,0.35)]),
'376':('_1',[(380,490),(1120,600),(1320,400),(660,280)],240,[('fan',0.2,0.12),('router',0.78,0.12),('speaker',0.2,0.75),('monitor',0.78,0.75)]),
'380':('_1',[(300,430),(1190,680),(1340,420),(510,240)],300,[('oil_front',0.42,0.22)]),
'377':('_1',[(430,690),(1280,490),(1010,268),(230,420)],340,[('rover_back',0.5,0.5)]),
'378':('_1',[(210,440),(1180,730),(1490,450),(600,250)],260,[('shelf',0.5,0.5),('fan',0.2,0.4),('speaker',0.8,0.4)]),
'379':('_1',[(450,545),(1285,448),(1050,312),(360,430)],240,[('fan',0.2,0.15),('router',0.8,0.15),('speaker',0.2,0.8),('monitor',0.8,0.8)]),
})
def build(n,dbg=False):
    suf,Q,H,items=CFG[n]
    im=place(S(n,suf),Q,H,items,dbg)
    im.save(OUT+f'q{n}.webp' if not dbg else f'/tmp/claude-0/s/365946204365/scratchpad/dbg{n}.png','WEBP' if not dbg else 'PNG',**({'quality':92} if not dbg else {}))
if __name__=='__main__':
    dbg=sys.argv[1]=='d'
    for n in sys.argv[2:]: build(n,dbg)
