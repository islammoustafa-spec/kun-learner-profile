import sys
from PIL import Image
q=sys.argv[1]; c=Image.new('RGB',(1024,1024))
for i,l in enumerate('abcd'):
    c.paste(Image.open(f'output/grade 6/SER/q{q}-{l}.webp').resize((512,512)),((i%2)*512,(i//2)*512))
c.save(f'/tmp/claude-0/s/365946204365/scratchpad/t{q}.png')
