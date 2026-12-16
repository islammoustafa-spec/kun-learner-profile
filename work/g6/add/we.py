from PIL import Image, ImageDraw, ImageFilter
im=Image.open('work/raw/g6add/WE.png').convert('RGBA').resize((1672,941))
g=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(g)
d.rounded_rectangle([1182,580,1448,788],radius=26,outline=(255,190,30,255),width=10)
im.alpha_composite(g.filter(ImageFilter.GaussianBlur(14))); im.alpha_composite(g)
im.convert('RGB').save('output/grade 6/WE/G6-ADD-WE.webp','WEBP',quality=90)
im.convert('RGB').save('work/raw/g6add/WE_done.jpg')
