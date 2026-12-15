import sys
sys.path.insert(0,'work/fixB')
import cut3
from PIL import Image
def cut(grid,outdir,q,letters,M=600):
    im=Image.open(grid).convert('RGB'); objs=[cut3.obj_of(im,i) for i in range(len(letters))]
    # grid tiles share the same zoom: one common scale so the largest object is M px
    s=M/max(max(o.size) for o in objs)
    for L,o in zip(letters,objs):
        o2=o.resize((max(1,int(o.width*s)),max(1,int(o.height*s))),Image.LANCZOS)
        c=Image.new('RGB',(1024,1024),(242,242,242)); c.paste(o2,((1024-o2.width)//2,(1024-o2.height)//2),o2)
        c.save(f'{outdir}/{q}-{L}.webp','WEBP',quality=92); print(q,L,o.size,'->',o2.size)
if __name__=='__main__': cut(sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],*(int(x) for x in sys.argv[5:]))
