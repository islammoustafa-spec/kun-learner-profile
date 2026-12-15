import sys
from PIL import Image
fam=sys.argv[1]; qs=[int(x) for x in sys.argv[2:-1]]; out=sys.argv[-1]
M=Image.new('RGB',(4*400,len(qs)*400),'white')
for j,q in enumerate(qs):
    for i,l in enumerate('abcd'):
        M.paste(Image.open(f'output/grade 3/{fam}/q{q}-{l}.webp').convert('RGB').resize((400,400)),(i*400,j*400))
M.save(out)
