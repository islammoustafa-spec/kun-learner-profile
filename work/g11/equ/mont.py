import sys
from PIL import Image
S='/tmp/claude-0/s/365946204365/scratchpad/'
qs=[int(a) for a in sys.argv[2:]]
W=Image.new('RGB',(1672,941*((len(qs)+1)//2)//2*1+0 or 1))
W=Image.new('RGB',(1672,470*((len(qs)+1)//2)))
for i,q in enumerate(qs): W.paste(Image.open(S+'g11_%d.png'%q).resize((836,470)),((i%2)*836,(i//2)*470))
W.save(S+sys.argv[1])
