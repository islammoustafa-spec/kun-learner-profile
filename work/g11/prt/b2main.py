
if __name__ == '__main__':
    names = sys.argv[1:] or list(SPECS)
    for n in names:
        out, aff = compose(SPECS[n])
        out.save(SC + 'n%s.jpg' % n, quality=90)
        print(n, out.size)
