import sys
ICON_HEAD="A 2x2 grid of four separate squares on a flat plain light grey background (#F2F2F2). Each square has ONE single glossy Pixar-like 3D toy object alone and centred, with a wide empty margin all around; the object fills only about 55% of its square and nothing touches the middle lines. NO cards, plates, tiles, panels or frames behind the objects, no clouds, smoke or vignette, no text, no people, no characters. "
ICONS={
1:"Top-left: a black ant with six legs (top-down view). Top-right: a round shiny dark-green beetle (top-down view, domed glossy shell, six legs). Bottom-left: a steel-grey hexagonal metal nut with a round hole, lying flat seen from the front. Bottom-right: a steel-grey SQUARE metal nut with a round hole, lying flat seen from the front.",
2:"Top-left: a green crocodile (side view, whole, long tail). Top-right: a coiled green snake with a yellow belly. Bottom-left: a white seagull with grey wings standing (side view). Bottom-right: a white pelican with a long orange beak standing (side view).",
3:"Top-left: a sand-brown camel with one hump standing (side view). Top-right: a brown horse standing (side view). Bottom-left: a white goat with small horns standing (side view). Bottom-right: a black and white spotted cow standing (side view).",
4:"Top-left: a green lizard (top-down view, whole). Top-right: a green frog sitting (side view). Bottom-left: a brown owl with big eyes standing (front view). Bottom-right: a blue solar panel on a small grey stand, tilted, with a grid of cells (no text).",
5:"Top-left: a white three-blade wind turbine with a tall tower (whole, front view, the whole tower and all blades visible). Top-right: a blue ballpoint pen lying diagonally. Bottom-left: a yellow wooden pencil with pink eraser lying diagonally. Bottom-right: a grey iron nail with a flat head lying diagonally.",
6:"Top-left: a coil of orange copper wire (a neat round loop of thick shiny copper wire). Top-right: a red cube (a perfect cube, glossy). Bottom-left: a blue triangular prism lying on its rectangular side. Bottom-right: a green hexagonal prism standing upright.",
7:"Top-left: a yellow glossy sphere (a ball). Top-right: an orange cone standing on its round base. Bottom-left: a purple rectangular box (cuboid, longer than wide) standing flat. Bottom-right: a pink pentagonal prism standing upright."}
SC_HEAD="Use the reference images ONLY for rendering style and lighting; do NOT copy their camera angle, characters or layout. Pixar-like 3D animated film still, warm sunny light, bright saturated colours, Gulf/Saudi feeling.\nCAMERA: flat, straight-on front view.\nSCENE: "
CARD=" In the centre foreground stands ONE big blank cream-white rectangular card on a simple wooden easel, facing the camera straight-on, large (about 60% of the picture width), perfectly upright and level, completely EMPTY and blank (nothing on it), plain flat surface with rounded corners."
STRICT="\nSTRICT: NO people, NO children, NO characters, NO toys, no animals, no figures. NEVER copy any robot or character from the references; no robots. No text, letters, numbers, labels, signs or writing anywhere; no flags, no landmarks."
SC={
261:"a large limestone cave with stalactites, lit by soft lamps along a path, softly blurred."+CARD,
262:"green tea terraces on steep hills with mist in the valleys, softly blurred."+CARD,
263:"a camp of tents on a river delta with reeds and winding channels of water, softly blurred."+CARD,
264:"a high mountain pass with a winding stone road and snowy peaks on both sides, softly blurred."+CARD,
265:"a small coral island with white sand and turquoise water all around it, softly blurred."+CARD,
266:"a polar research base with red huts and a tall radio mast on white ice under a pale sky, softly blurred."+CARD,
267:"a rocky canyon rim with layered red cliffs and a river far below, softly blurred."+CARD,
268:"a wooden boardwalk over still water among mangrove trees with tangled roots, softly blurred."+CARD,
269:"tall white wind turbines standing in a calm sea under a wide sky, softly blurred."+CARD,
270:"ancient stone ruins with broken columns and arches on a sunny hill, softly blurred."+CARD,
'we':"a sunny workshop yard with a wooden fence and green hedges, softly blurred."+CARD}
k=sys.argv[1]
if k.startswith('ic'): print(ICON_HEAD+ICONS[int(k[2:])])
else: print(SC_HEAD+SC[int(k) if k!='we' else 'we']+STRICT)
