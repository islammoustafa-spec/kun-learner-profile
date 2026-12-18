import sys
HEAD="""Use the reference images ONLY for rendering style, lighting and colour palette; do NOT copy their camera angle, characters or layout. NEVER copy any robot or character from the references; no robots, no characters. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.
CAMERA: flat, straight-on FRONT view, no perspective convergence.
SCENE: {setting}, softly blurred behind. """
GATE="In the centre foreground stands ONE big chunky toy-like dam gate control wall seen head-on, indigo (#3c326a) body with yellow (#fed561) trim, about 85% of the picture width. On its left side a big round counter dial (a glossy dome gauge with a plain cream face and one plain pointer, no marks, no numbers). To the right of the dial a very large wide rectangular panel (about 55% of the picture width and 55% of the picture height), perfectly flat, completely EMPTY and uniformly plain pale mint-green, with a thin yellow bezel; absolutely nothing drawn on it. "
WIDE=GATE.replace("about 55% of the picture width and 55% of the picture height","about 60% of the picture width and 40% of the picture height")
BAT="In the centre foreground, on the left, stands a row of four big chunky glossy toy batteries side by side, indigo with yellow caps, with one plain unlabelled glowing charge meter bar on top of them. To the right of them stands a very large wide upright panel on an indigo frame (about 55% of the picture width and 40% of the picture height), perfectly flat, completely EMPTY, uniformly plain pale mint-green with a thin yellow bezel; absolutely nothing drawn on it. "
TAIL="Everything centred with wide margins, nothing cut off.\nSTRICT: NO people, NO children, NO characters, NO toys; no text, letters, numbers, digits, symbols or marks anywhere; no hands; no robots; no landmarks, no flags."
S={"001":"Ancient stone ruins with broken columns and arches on a sunny hill",
"002":"A row of large white dish telescopes on a flat desert plain at dusk",
"003":"A large limestone cave with stalactites, lit by soft lamps along a path",
"004":"Green tea terraces on steep hills with mist in the valleys",
"005":"A camp of tents on a river delta with reeds and winding channels of water",
"006":"A high mountain pass with a winding stone road and snowy peaks on both sides",
"007":"A small coral island with white sand and turquoise water all around it",
"008":"A polar research base with red huts and a tall radio mast on white ice under a pale sky",
"009":"A rocky canyon rim with layered red cliffs and a river far below",
"APP1":"A wooden boardwalk over still water among mangrove trees with tangled roots",
"WE":"A friendly explorer base camp with a sunny sky"}
k=sys.argv[1]
m={"008":WIDE,"009":BAT}.get(k,GATE)
print(HEAD.format(setting=S[k])+m+"\n"+TAIL)
