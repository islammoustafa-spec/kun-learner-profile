import sys
from PIL import Image
OUT='output/grade 10/VPT/'
M={'q371':'g10vpt371_1','q372':'g10vpt372_3','q373':'g10vpt373_1','q374':'g10vpt374_2','q375':'g10vpt375_1','q376':'g10vpt376_2','q380':'g10vpt380_2'}
for k,v in M.items():
    Image.open(f'work/raw/{v}.png').convert('RGB').resize((1672,941),Image.LANCZOS).save(OUT+k+'.webp','WEBP',quality=92)
