import sys
from PIL import Image
O='/home/user/kun-learner-profile/output/grade 3/ORD/'
q=sys.argv[1]
ims=[Image.open(O+q+'-'+l+'.webp').resize((400,400)) for l in 'abcd']
c=Image.new('RGB',(800,800));[c.paste(im,((i%2)*400,(i//2)*400)) for i,im in enumerate(ims)];c.save('/tmp/claude-0/s/365946204365/scratchpad/c.png')
