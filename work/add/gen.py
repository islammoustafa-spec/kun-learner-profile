import sys,json
base="""Use the reference images ONLY for rendering style, lighting and colour palette; do NOT copy their camera angle, characters or layout. NEVER copy any robot or character from the references; no robots, no characters. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.
CAMERA: flat, straight-on FRONT view at machine height, no perspective convergence.
SCENE: {setting}, softly blurred behind. In the centre front stands one friendly chunky toy-like machine with THREE identical vertical lanes side by side, in indigo (#3c326a) and yellow (#fed561). In each lane a plain BLANK white rounded card (completely empty, no marks) sits in the top tray, a thick downward arrow is below it in the middle, and a BLANK white card sits in the bottom tray. In the third lane the bottom tray is EMPTY, with a bold clearly visible white dashed outline where the card would go.
START: a small glowing yellow 3D arrow just above the first (left) lane, pointing down.
Machine centred with margins, nothing cut off.
STRICT: no text, letters, numbers, digits, symbols or marks on cards, screens or signs anywhere; no people, children or hands; no robots; no landmarks, no flags."""
print(base.format(setting=sys.argv[1]))
