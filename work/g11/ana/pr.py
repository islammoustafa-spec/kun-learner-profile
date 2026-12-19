from mk import EMPTY
def full(s,a,b,c):
    p=EMPTY(s)
    p=p.replace("and EMPTY (nothing inside), with one bold","with one bold")
    p=p.replace("STRICT: all windows empty except the dashed outline,",f"CONTENT: left lane top window holds ONE {a}; left lane bottom window holds ONE {b}; right lane top window holds ONE {c}. Each object glossy 3D, Pixar-like, alone, centred, large (filling about 70% of its window), not cropped, no card or plate behind it. The right lane bottom window stays EMPTY with only the dashed outline.\nSTRICT: right-bottom window empty except the dashed outline,")
    return p.replace("NO toys, ","")
P={'q31':full("A large limestone cave with stalactites, lit by soft lamps along a path",
 "glass thermometer with a red liquid column and plain unmarked tube (no numbers, no tick labels)",
 "bold orange-red 3D flame",
 "classic brass balance scale with two hanging pans (no numbers)"),
'q32':full("Green tea terraces on steep hills with mist in the valleys",
 "closed pink flower bud on a short green stem with two leaves",
 "fully open pink flower with petals on a short green stem with two leaves",
 "small cute white woolly lamb standing, seen from the side, light pink face (an animal, not a character)")}
if __name__=='__main__':
    for k,v in P.items(): open(k+'.txt','w').write(v)
