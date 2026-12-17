import sys
from PIL import Image
qs=sys.argv[2:]; S=int(300)
W=Image.new('RGB',(S*4,S*len(qs)),(255,255,255))
for r,q in enumerate(qs):
    for c,l in enumerate('abcd'):
        try: W.paste(Image.open(f'output/grade 9/VPT/q{q}-{l}.webp').convert('RGB').resize((S,S)),(c*S,r*S))
        except Exception as e: print(e)
W.save(sys.argv[1])
