import sys
from PIL import Image
qs=sys.argv[2:]; O='/home/user/kun-learner-profile/output/grade 3/ANA/'
W=Image.new('RGB',(4*256,len(qs)*256),'white')
for r,q in enumerate(qs):
    for c,l in enumerate('abcd'):
        W.paste(Image.open(f'{O}q{q}-{l}.webp').convert('RGB').resize((256,256)),(c*256,r*256))
W.save(sys.argv[1])
