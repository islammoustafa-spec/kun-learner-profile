import sys; sys.path.insert(0,'work/g11/grd'); from compose import *
OUT='output/grade 11/GRD/'; os.makedirs(OUT,exist_ok=True); os.makedirs('output/grade 11/WE',exist_ok=True)
BG={41:44,42:45,43:46,44:47,45:48,46:49,47:50,48:0,49:41,50:42}
for a in sys.argv[1:]:
    n=int(a); I=ITEMS[n]
    if n==0:
        scene('work/g11/grd/bg/bg0.png',I['n'],I['rows'],'output/grade 11/WE/G11-GRD-WE.webp',fill_slot=I['fill'],glow=True); continue
    scene(f'work/g11/grd/bg/bg{BG[n]}.png',I['n'],I['rows'],OUT+f'q{n}.webp')
    outs=[OUT+f'q{n}-{c}.webp' for c in 'abcd']
    answers(I['ans'],outs)
