import sys
from PIL import Image
q=sys.argv[1]; d='/home/user/kun-learner-profile/output/grade 10/CND'
s=Image.new('RGB',(1000,1000))
for i,c in enumerate('abcd'):
    s.paste(Image.open(f'{d}/q{q}-{c}.webp').resize((500,500)),((i%2)*500,(i//2)*500))
s.save(f'/tmp/claude-0/s/365946204365/scratchpad/s{q}.png')
