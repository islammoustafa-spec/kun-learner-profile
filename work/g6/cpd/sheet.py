from PIL import Image
import sys
O='/home/user/kun-learner-profile/output/grade 6/CPD/'
qs=sys.argv[2:]
c=Image.new('RGB',(5*340,len(qs)*340),'white')
for r,q in enumerate(qs):
    c.paste(Image.open(O+q+'.webp').convert('RGB').resize((340,191)),(0,r*340))
    for k,L in enumerate('abcd'): c.paste(Image.open(O+f'{q}-{L}.webp').convert('RGB').resize((340,340)),((k+1)*340,r*340))
c.save(sys.argv[1],quality=88)
