import sys; sys.path.insert(0,'work/g10/grd'); from compose import *
OUT='output/grade 10/GRD/'; os.makedirs(OUT,exist_ok=True); os.makedirs('output/grade 10/WE',exist_ok=True)
for a in sys.argv[1:]:
    n=int(a); I=ITEMS[n]
    if n==0:
        scene('work/g10/grd/bg/bg0.png',I['n'],I['rows'],'output/grade 10/WE/G10-GRD-WE.webp',fill_slot=I['fill'],glow=True); continue
    scene(f'work/g10/grd/bg/bg{n}.png',I['n'],I['rows'],OUT+f'q{n}.webp')
    answers(I['ans'],[OUT+f'q{n}-{L}.webp' for L in 'abcd'],frac={41:.78,50:.8,43:.8,47:.8,46:.8,44:.8,49:.8,48:.8,42:.8,45:.8}[n])
