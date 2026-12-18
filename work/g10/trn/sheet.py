import sys
from PIL import Image
k=sys.argv[1]
ims=[Image.open(f'work/g10/trn/tiles/{k}-{c}.png').resize((400,400)) for c in ['red','blue','green','yellow','black','white']]
s=Image.new('RGB',(1200,800))
for i,im in enumerate(ims): s.paste(im,((i%3)*400,(i//3)*400))
s.save(f'/tmp/t_{k}.jpg')
