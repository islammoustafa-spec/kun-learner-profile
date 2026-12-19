import sys
from PIL import Image
SCR='/tmp/claude-0/s/365946204365/scratchpad/'
ids=sys.argv[1:]
ims=[Image.open(SCR+'q%s.png'%i).convert('RGB') for i in ids]
w=900; hs=[int(im.height*w/im.width) for im in ims]
S=Image.new('RGB',(w*(2 if len(ims)>1 else 1),(sum(hs)+1)//2+hs[0] if False else max(hs)*((len(ims)+1)//2)),(255,255,255))
for i,im in enumerate(ims): S.paste(im.resize((w,hs[i])),((i%2)*w,(i//2)*hs[0]))
S.save(SCR+'view.jpg',quality=85)
