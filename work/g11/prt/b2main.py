

def build_all():
    for n in ['131', '132', '133', '134', '135', '137', '139', '140']:
        out, aff = compose(SPECS[n])
        out.save(OUT + 'q%s.webp' % n, 'WEBP', quality=90)
        if n == '131':
            sWE2(out, aff)

def sWE2(im, aff):
    zc = aff['zc']; lib2.ZM = zc
    polys = [[(330, 658), (355, 646), (500, 640), (547, 643), (547, 662), (470, 668)],
             [(155, 674), (185, 656), (293, 646), (350, 654), (380, 674), (243, 691)],
             [(538, 667), (570, 652), (677, 642), (735, 654), (755, 670), (653, 686)],
             [(387, 680), (420, 664), (531, 654), (580, 668), (599, 687), (460, 703)]]
    for k, p in enumerate(polys):
        mp = [map_pt(aff, x, y) for x, y in p]
        im = fill_region(im, mp, mk_seed, (11 * zc, 8 * zc), (70, 45, 25), seed=50 + k)
    x0, y0 = map_pt(aff, 138, 628); x1, y1 = map_pt(aff, 772, 884)
    box = (x0, y0, x1, y1)
    g = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).rounded_rectangle(box, 36, outline=(255, 190, 30, 255), width=24)
    im = Image.alpha_composite(im.convert('RGBA'), g.filter(ImageFilter.GaussianBlur(20)))
    g2 = Image.new('RGBA', im.size, (0, 0, 0, 0)); ImageDraw.Draw(g2).rounded_rectangle(box, 36, outline=(255, 190, 30, 255), width=11)
    im = Image.alpha_composite(im, g2).convert('RGB')
    im.save('output/grade 11/WE/G11-PRT-WE.webp', 'WEBP', quality=90)
    im.save(SC + 'nWE.jpg', quality=90)
    print('WE', box)


if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'all':
    build_all()
elif __name__ == '__main__':
    names = sys.argv[1:] or ['131','132','133','134','135','137','139','140']
    for n in names:
        out, aff = compose(SPECS[n])
        out.save(SC + 'n%s.jpg' % n, quality=90)
        print(n, out.size)

