import sys
from PIL import Image
fs=sys.argv[2:]
c=Image.new('RGB',(6*256,len(fs)*256))
for r,k in enumerate(fs):
  for i,col in enumerate(['red','blue','green','yellow','black','white']):
    c.paste(Image.open(f'work/g9/trn/tiles/{k}-{col}.png').resize((256,256)),(i*256,r*256))
c.save(sys.argv[1])
