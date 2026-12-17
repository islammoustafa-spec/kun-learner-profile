import sys; sys.path.insert(0,'/home/user/kun-learner-profile/work/g9/equ')
import scenes as sc
from comp import *
import copy
OUT='/home/user/kun-learner-profile/output/grade 9/EQU/'
DW=int(sys.argv[1]) if len(sys.argv)>1 else 76
for q,c in list(sc.CFG.items()):
    c=list(c); c[4]=DW; sc.CFG[q]=tuple(c)
for q in sc.CFG:
    im=sc.render(q); im.resize((1672,941),Image.LANCZOS).save('/tmp/claude-0/s/365946204365/scratchpad/n%d.png'%q)
