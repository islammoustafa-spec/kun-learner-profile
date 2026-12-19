import sys
from PIL import Image, ImageDraw
files=sys.argv[2:]; out=sys.argv[1]
M=Image.new('RGB',(1672,941))
for i,f in enumerate(files):
    im=Image.open(f).convert('RGB').resize((1672,941),Image.LANCZOS); d=ImageDraw.Draw(im)
    for x in range(0,1672,100):
        d.line((x,0,x,941),fill=(255,255,255)); d.text((x+3,3),str(x),fill=(255,255,0))
    for y in range(0,941,100):
        d.line((0,y,1672,y),fill=(255,255,255)); d.text((3,y+3),str(y),fill=(255,255,0))
    M.paste(im.resize((836,470),Image.LANCZOS),((i%2)*836,(i//2)*470))
M.save(out)
