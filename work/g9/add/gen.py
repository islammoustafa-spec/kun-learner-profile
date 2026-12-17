import sys
HEAD="""Use the reference images ONLY for rendering style, lighting and colour palette; do NOT copy their camera angle, characters or layout. NEVER copy any robot or character from the references; no robots, no characters. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.
CAMERA: flat, straight-on FRONT view, no perspective convergence.
SCENE: {setting}, softly blurred behind, occupying the upper and side parts of the picture. """
DEC="In the centre foreground stands ONE big chunky toy-like signal decoder machine seen head-on, with an indigo (#3c326a) body and yellow (#fed561) trim, a few plain round knobs on the lower edge. Its screen is a very large wide rectangle (about 60% of the picture width and 55% of the picture height), perfectly flat, completely EMPTY and uniformly plain pale mint-green glowing, with a thin yellow bezel; absolutely nothing drawn on the screen. "
TAIL="Machine centred with wide margins, nothing cut off.\nSTRICT: NO people, NO children, NO characters, NO toys; no text, letters, numbers, digits, symbols or marks anywhere; no hands; no robots; no landmarks, no flags."
S={
"001":"A high mountain pass with a winding stone road and snowy peaks on both sides",
"002":"A small coral island with white sand and turquoise water all around it",
"003":"A polar research base with red huts and a tall radio mast on white ice under a pale sky",
"004":"A rocky canyon rim with layered red cliffs and a river far below",
"005":"A wooden boardwalk over still water among mangrove trees with tangled roots",
"006":"Tall white wind turbines standing in a calm sea under a wide sky",
"007":"Ancient stone ruins with broken columns and arches on a sunny hill",
"008":"A row of large white dish telescopes on a flat desert plain at dusk",
"APP1":"Green tea terraces on steep hills with mist in the valleys",
"WE":"A friendly explorer base camp with a sunny sky",
}
k=sys.argv[1]
if k=="009":
    print("""Use the reference images ONLY for rendering style, lighting and colour palette; do NOT copy their camera angle, characters or layout. NEVER copy any robot or character from the references; no robots, no characters. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.
CAMERA: flat, straight-on FRONT view, no perspective convergence.
SCENE: Inside a large limestone cave with stalactites, lit by soft warm lamps along a path, softly blurred behind. On the left stands ONE big chunky water tank, a tall clear blue-glass cylinder on a yellow base, about 55% of the picture height, filled with blue water about two thirds up, with a row of plain unlabelled short horizontal level tick marks on its side and a yellow tap at the bottom. On the right, a wide low smooth wooden-and-indigo display board standing on the ground, perfectly flat, completely EMPTY, plain pale mint-green surface, about 55% of the picture width and 35% of the picture height, nothing drawn on it.
Tank and board together centred with wide margins, nothing cut off.
STRICT: NO people, NO children, NO characters, NO toys; no text, letters, numbers, digits, symbols or marks anywhere; no hands; no robots; no landmarks, no flags.""")
else:
    print(HEAD.format(setting=S[k])+DEC+"\n"+TAIL)
