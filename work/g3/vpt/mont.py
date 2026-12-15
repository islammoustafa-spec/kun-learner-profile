import sys
from PIL import Image
fs=sys.argv[2:]; n=len(fs)
c=Image.new('RGB',(1600,450*((n+1)//2)))
for k,f in enumerate(fs): c.paste(Image.open(f).convert('RGB').resize((800,450)),((k%2)*800,(k//2)*450))
c.save(sys.argv[1])
