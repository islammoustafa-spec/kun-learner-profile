import sys
from PIL import Image
O='/home/user/kun-learner-profile/output/grade 6/CON/'
names=sys.argv[2:]; w=int(sys.argv[1])
cv=Image.new('RGB',(w*min(4,len(names)),w*((len(names)+3)//4)),(255,255,255))
for i,n in enumerate(names):
    im=Image.open(O+n+'.webp').convert('RGB').resize((w,w)); cv.paste(im,((i%4)*w,(i//4)*w))
cv.save('/tmp/claude-0/s/365946204365/scratchpad/sheet.png')
