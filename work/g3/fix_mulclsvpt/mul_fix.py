import sys, numpy as np
sys.path.insert(0,'work/g3/mul')
from PIL import Image, ImageDraw, ImageFilter
import mk
S=2560/1100
def arrow_layer(size, cx, top, hd, tip, hw, sw):
    """yellow 3D arrow, view coords (1100 wide)"""
    SS=3; W,H=size
    def poly(c,t,h,tp,hwid,swid):
        return [(c-swid,t),(c+swid,t),(c+swid,h),(c+hwid,h),(c,tp),(c-hwid,h),(c-swid,h)][:0] or \
          [(c-swid,t),(c+swid,t),(c+swid,h),(c+hwid,h),(c,tp),(c-hwid,h),(c-swid,h)]
    P=lambda pts:[(x*S*SS,y*S*SS) for x,y in pts]
    big=(W*SS,H*SS)
    lay=Image.new('RGBA',big,(0,0,0,0)); d=ImageDraw.Draw(lay)
    sh=Image.new('RGBA',big,(0,0,0,0)); ds=ImageDraw.Draw(sh)
    pts=poly(cx,top,hd,tip,hw,sw)
    ds.polygon(P([(x+3,y+5) for x,y in pts]),fill=(20,15,50,150))
    d.polygon(P(pts),fill=(90,60,10,255))                      # outline
    k=0.9
    inner=poly(cx,top+1.5,hd+0.5,tip-3.2,hw-4.5,sw-2.5)
    d.polygon(P(inner),fill=(254,213,97,255))
    # highlight on left/top, shade on bottom-right
    hl=poly(cx-2,top+1.5,hd-1,tip-7,hw-12,sw-5.5)
    d.polygon(P(hl),fill=(255,236,150,255))
    lay=lay.filter(ImageFilter.GaussianBlur(1.2*SS)).resize((W,H),Image.LANCZOS)
    sh=sh.filter(ImageFilter.GaussianBlur(3*SS)).resize((W,H),Image.LANCZOS)
    return sh,lay
def fix_arrows(src,cxs,top,hd,tip,hw,sw):
    im=Image.open(src).convert('RGBA')
    for cx in cxs:
        sh,lay=arrow_layer(im.size,cx,top,hd,tip,hw,sw)
        im.alpha_composite(sh); im.alpha_composite(lay)
    return im.convert('RGB')
if __name__=='__main__':
    # 205: dark arrows
    a=fix_arrows('work/raw/g3mul/005.png',[345,550,752],293,334,375,37,19)
    a.save('work/g3/fix_mulclsvpt/raw/005.png')
    b=fix_arrows('work/raw/g3mul/APP1.png',[265,550,833],322,367,409,38,19)
    b.save('work/g3/fix_mulclsvpt/raw/APP1.png')
    for n in ('005','APP1'):
        Image.open(f'work/g3/fix_mulclsvpt/raw/{n}.png').resize((1100,619)).save(f'work/g3/fix_mulclsvpt/v/arr{n}.png')
