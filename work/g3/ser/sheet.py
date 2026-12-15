import sys
from PIL import Image
c=Image.new('RGB',(1024,256*len(sys.argv[1:])))
for r,q in enumerate(sys.argv[1:]):
    for i,l in enumerate('abcd'):
        c.paste(Image.open(f'output/grade 3/SER/q{q}-{l}.webp').resize((256,256)),(i*256,r*256))
c.save('/tmp/claude-0/s/365946204365/scratchpad/t.png')
