from PIL import Image
import sys
O='/home/user/kun-learner-profile/output/grade 3/CPD/'
qs=sys.argv[1:]
c=Image.new('RGB',(5*300,len(qs)*300),'white')
for r,q in enumerate(qs):
    c.paste(Image.open(O+q+'.webp').convert('RGB').resize((300,169)),(0,r*300))
    for k,L in enumerate('abcd'): c.paste(Image.open(O+f'{q}-{L}.webp').convert('RGB').resize((300,300)),((k+1)*300,r*300))
c.save('/tmp/claude-0/s/365946204365/scratchpad/s.jpg',quality=88)
