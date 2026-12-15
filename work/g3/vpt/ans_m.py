import sys
from PIL import Image
O='/home/user/kun-learner-profile/output/grade 3/VPT/'
qs=sys.argv[2:]
c=Image.new('RGB',(4*400,400*len(qs)))
for r,q in enumerate(qs):
    for k,L in enumerate('abcd'):
        c.paste(Image.open(f'{O}{q}-{L}.webp').convert('RGB').resize((400,400)),(k*400,r*400))
c.save(sys.argv[1])
