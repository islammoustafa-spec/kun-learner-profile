"""Shared helpers. Run with: python3 -I work/tools.py <cmd> ...
  item <ID>                      print scene/answers/key for one item (compact)
  we <FAM>                       print worked-example description + step 1-3 for a family
  scene <raw.png> <out.webp>     save scene as WebP 1672x941
  cut <grid.png> <outdir> <qN> <letters e.g. abc> [nodens]   cut 2x2 grid (TL,TR,BL,BR) into 1024 tiles on #F2F2F2
  overview <FAM>                 build output/_previews/G2-<FAM>-overview.jpg
"""
import sys, json, os
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GRADE = os.environ.get('GRADE', '2')
SJ = 'sheet.json' if GRADE == '2' else f'sheet{GRADE}.json'
SX = 'sheet.xlsx' if GRADE == '2' else f'sheet{GRADE}.xlsx'
def load(): return json.load(open(f'{ROOT}/work/{SJ}'))
def item(i):
    d = load()['items'][i]
    print(i, '| family', d['family'], '| difficulty', d['Difficulty'], '| key', d['Correct'], '| scene file', d['Question picture'])
    print('Q(en):', d['Question (English)'])
    print('SCENE:', d['Picture description for the designer'])
    for L in 'ABCD':
        if d[f'{L} picture description']:
            print(f'{L} [{d[f"{L} picture"]}] text:', d[f'{L} answer text (English)'], '| desc:', d[f'{L} picture description'][:400], '| reason:', d[f'{L} reason'])
def we(fam):
    import openpyxl
    ws = openpyxl.load_workbook(f'{ROOT}/work/{SX}', data_only=True)[fam]
    for r in ws.iter_rows(values_only=True):
        if r[0] and str(r[0]).startswith('Worked example'): print(r[0], '=>', r[1])
def scene(raw, out):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    Image.open(raw).convert('RGB').resize((1672, 941), Image.LANCZOS).save(out, 'WEBP', quality=90)
def cut(grid, outdir, q, letters, dens=True):
    from scipy import ndimage as ndi
    os.makedirs(outdir, exist_ok=True)
    im = Image.open(grid).convert('RGB'); W, H = im.size; h = W // 2
    for i, L in enumerate(letters):
        r, c = divmod(i, 2)
        t = im.crop((c*h+8, r*h+8, (c+1)*h-8, (r+1)*h-8)); a = np.asarray(t).astype(float)
        bg = np.median(np.concatenate([a[:20].reshape(-1, 3), a[:, :20].reshape(-1, 3)]), axis=0)
        m = np.abs(a-bg).sum(2) > 45
        m = ndi.binary_opening(m, iterations=2); m = ndi.binary_fill_holes(m)
        lab, n = ndi.label(m); sizes = ndi.sum(m, lab, range(1, n+1)); m = lab == (1+int(np.argmax(sizes)))
        if dens:
            cs = m.sum(0); cols = np.where(cs > 0.5*cs.max())[0]; m2 = m[:, cols.min():cols.max()+1]
            rs = m2.sum(1); rows = np.where(rs > 0.3*m2.shape[1])[0]
            box = np.zeros_like(m); box[rows.min():rows.max()+1, cols.min():cols.max()+1] = True
            m = m & box; m = ndi.binary_opening(m, iterations=4); m = ndi.binary_fill_holes(m)
        ys, xs = np.where(m); y0, y1, x0, x1 = ys.min(), ys.max()+1, xs.min(), xs.max()+1
        alpha = Image.fromarray((m*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.5))
        obj = t.copy(); obj.putalpha(alpha); obj = obj.crop((x0, y0, x1, y1))
        s = min(1.0, 880/max(obj.size))
        if s < 1: obj = obj.resize((int(obj.width*s), int(obj.height*s)), Image.LANCZOS)
        canvas = Image.new('RGB', (1024, 1024), (242, 242, 242)); ox = (1024-obj.width)//2; oy = (1024-obj.height)//2
        sh = Image.new('L', (1024, 1024), 0); shadow = Image.new('L', (obj.width, 28), 0)
        ImageDraw.Draw(shadow).ellipse((0, 0, obj.width, 28), fill=70); sh.paste(shadow, (ox, oy+obj.height-14)); sh = sh.filter(ImageFilter.GaussianBlur(10))
        canvas.paste((150, 150, 150), (0, 0), sh); canvas.paste(obj, (ox, oy), obj)
        canvas.save(f'{outdir}/{q}-{L}.webp', 'WEBP', quality=92); print(f'{q}-{L}', obj.size)
def FD(f): return 'CON_' if f=='CON' else f
def overview(fam):
    d = load(); ids = d['families'][fam]; f = ImageFont.load_default(size=26)
    RH = 300; ov = Image.new('RGB', (1500, RH*len(ids)), (255, 255, 255)); dr = ImageDraw.Draw(ov)
    for k, i in enumerate(ids):
        v = d['items'][i]; y = k*RH; q = v['Question picture'].replace('.webp', '')
        p = f'{ROOT}/output/grade {GRADE}/{FD(fam)}/{v["Question picture"]}'
        if os.path.exists(p): ov.paste(Image.open(p).resize((533, 300)), (0, y))
        dr.text((545, y+4), f'{i}  key={v["Correct"]}', fill=(60, 50, 106), font=f)
        for j, L in enumerate('ABCD'):
            if not v[f'{L} picture description']: continue
            if not v[f'{L} picture']:
                x = 545+j*238; dr.rectangle((x, y+40, x+228, y+268), outline=(180, 180, 180), width=2)
                dr.text((x+10, y+120), (L+': '+v[f'{L} answer text (English)'])[:24], fill=(60, 60, 60), font=f)
                if v['Correct'] == L: dr.rectangle((x, y+40, x+228, y+268), outline=(0, 170, 70), width=5)
                continue
            ap = f'{ROOT}/output/grade {GRADE}/{FD(fam)}/{v[f"{L} picture"]}'
            x = 545+j*238
            if os.path.exists(ap): ov.paste(Image.open(ap).resize((228, 228)), (x, y+40))
            key = v['Correct'] == L
            dr.text((x+4, y+42), L+(' = KEY' if key else ''), fill=(0, 140, 60) if key else (90, 90, 90), font=f)
            if key: dr.rectangle((x, y+40, x+228, y+268), outline=(0, 170, 70), width=5)
    out = f'{ROOT}/output/_previews/G{GRADE}-{fam}-overview.jpg'; os.makedirs(os.path.dirname(out), exist_ok=True); ov.save(out, quality=85); print(out)
if __name__ == '__main__':
    c = sys.argv[1]; a = sys.argv[2:]
    {'item': lambda: item(*a), 'we': lambda: we(*a), 'scene': lambda: scene(*a),
     'cut': lambda: cut(a[0], a[1], a[2], a[3], dens=not (len(a) > 4 and a[4] == 'nodens')), 'overview': lambda: overview(*a)}[c]()
