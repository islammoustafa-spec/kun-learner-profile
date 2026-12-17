from comp import *
ic=icons(R+'g9equ_icons1_nobg.png'); drum,weight,jerry,chest=ic
print([i.size for i in ic])
im=build(R+'g9equ_bal004b.png',[635,1915],drum,[8,3],[weight,weight],[150,230],1135)
im.resize((1672,941),Image.LANCZOS).save('/tmp/t004.png')
