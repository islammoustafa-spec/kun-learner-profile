import sys
from PIL import Image
fs=sys.argv[2:];n=len(fs);w=1400//n if n>1 else 1400
W=Image.new('RGB',(w*n,int(w*9/16)))
for i,f in enumerate(fs): W.paste(Image.open(f).convert('RGB').resize((w,int(w*9/16))),(i*w,0))
W.save(sys.argv[1])
