import sys; sys.path.insert(0,'work/g6/grd'); from compose import *
OUT='output/grade 6/GRD/'; os.makedirs(OUT,exist_ok=True); os.makedirs('output/grade 6/WE',exist_ok=True)
for a in sys.argv[1:]:
    n=int(a); I=ITEMS[n]
    if n==0:
        scene('work/g6/grd/bg/bg0.png',I['n'],I['rows'],'output/grade 6/WE/G6-GRD-WE.webp',fill_slot=('basket','big','checked'),glow=True); continue
    scene(f'work/g6/grd/bg/bg{n}.png',I['n'],I['rows'],OUT+f'q{n}.webp')
    for L,sp in zip('abcd',I['ans']): answer(sp,OUT+f'q{n}-{L}.webp')
