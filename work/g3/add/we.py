from PIL import Image, ImageDraw, ImageFilter
im=Image.open('work/raw/g3add/WE.png').convert('RGB')
S=4
lay=Image.new('RGBA',im.size,(0,0,0,0)); sh=Image.new('RGBA',im.size,(0,0,0,0))
d=ImageDraw.Draw(lay); ds=ImageDraw.Draw(sh)
# (x0,x1,y0,y1) visible card area
top={0:(695,940,402,545),1:(1148,1392,402,545),2:(1595,1840,402,545)}
bot={0:(682,935,945,1100),1:(1145,1392,945,1100),2:(1595,1850,945,1100)}
def dots(box,n):
    x0,x1,y0,y1=box
    rows=[min(n,4)]+([n-4] if n>4 else [])
    r=21; gx=62; gy=62
    cy0=(y0+y1)/2-(len(rows)-1)*gy/2
    cx=(x0+x1)/2
    for j,k in enumerate(rows):
        for i in range(k):
            x=cx+(i-(k-1)/2)*gx; y=cy0+j*gy
            ds.ellipse([x-r+3,y-r+5,x+r+3,y+r+5],fill=(40,30,70,110))
            d.ellipse([x-r,y-r,x+r,y+r],fill=(60,50,106,255))
            d.ellipse([x-r*0.55,y-r*0.7,x-r*0.05,y-r*0.2],fill=(120,110,170,255))
for lane,(a,b) in enumerate([(2,5),(5,8),(4,7)]):
    dots(top[lane],a); dots(bot[lane],b)
sh=sh.filter(ImageFilter.GaussianBlur(5))
out=im.convert('RGBA'); out.alpha_composite(sh); out.alpha_composite(lay)
# gold frame lane 3
g=Image.new('RGBA',im.size,(0,0,0,0)); gd=ImageDraw.Draw(g)
box=[1530,252,1915,1222]
gd.rounded_rectangle(box,radius=40,outline=(255,190,30,255),width=14)
glow=g.filter(ImageFilter.GaussianBlur(18))
out.alpha_composite(glow); out.alpha_composite(g)
out.convert('RGB').save('work/raw/g3add/WE_done.png')
