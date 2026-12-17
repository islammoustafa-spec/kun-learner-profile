import sys; sys.path.insert(0,'work/g9/grd'); from compose import *
OUT='output/grade 9/GRD/'; os.makedirs(OUT,exist_ok=True); os.makedirs('output/grade 9/WE',exist_ok=True)
for a in sys.argv[1:]:
    n=int(a); I=ITEMS[n]
    if n==0:
        scene('work/g9/grd/bg/bg0.png',I['n'],I['rows'],'output/grade 9/WE/G9-GRD-WE.webp',fill_slot=I['fill'],glow=True); continue
    scene(f'work/g9/grd/bg/bg{n}.png',I['n'],I['rows'],OUT+f'q{n}.webp')
    answers(I['ans'],[OUT+f'q{n}-{L}.webp' for L in 'abcd'],frac=(.72 if n in (41,50) else .60))
