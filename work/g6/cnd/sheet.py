import sys
from PIL import Image
qs=sys.argv[2:]; s=Image.new('RGB',(1600,400*len(qs)))
for j,q in enumerate(qs):
    for i,l in enumerate('abcd'): s.paste(Image.open(f'output/grade 6/CND/{q}-{l}.webp').resize((400,400)),(i*400,j*400))
s.save(sys.argv[1])
