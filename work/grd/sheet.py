import sys
from PIL import Image
ns=[int(x) for x in sys.argv[2].split(',')]; L=sys.argv[3]
ims=[Image.open('/home/user/kun-learner-profile/output/grade 2/GRD/q%d-%s.webp'%(n,l)).resize((256,256)) for n in ns for l in L]
c=Image.new('RGB',(256*len(L),256*len(ns)))
for i,m in enumerate(ims): c.paste(m,((i%len(L))*256,(i//len(L))*256))
c.save(sys.argv[1])
