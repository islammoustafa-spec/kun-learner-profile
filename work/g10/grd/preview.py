import sys; sys.path.insert(0,'work/g10/grd')
from items import *
specs=[]
for k in sorted(ITEMS):
    for r in ITEMS[k]['rows']:
        for sp in r:
            if sp and sp not in specs: specs.append(sp)
    for sp in ITEMS[k]['ans']:
        if sp not in specs: specs.append(sp)
S=200; cols=10; rows=(len(specs)+cols-1)//cols
sheet=Image.new('RGB',(cols*S,rows*S),(255,255,255))
for i,sp in enumerate(specs):
    t=T(sp).resize((S,S),Image.LANCZOS); bg=Image.new('RGBA',(S,S),(240,240,240,255)); bg.alpha_composite(t); sheet.paste(bg.convert('RGB'),((i%cols)*S,(i//cols)*S))
sheet.save(sys.argv[1]); print(len(specs))
