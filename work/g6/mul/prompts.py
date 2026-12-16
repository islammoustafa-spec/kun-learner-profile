import sys,json
base="""Use the reference images ONLY for rendering style, lighting and colour palette; do NOT copy their camera angle, characters or layout. NEVER copy any robot or character from the references; no robots, no characters. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.
CAMERA: flat, straight-on FRONT view at machine height, no perspective convergence.
SCENE: {setting}, softly blurred behind. In the centre front stands one friendly chunky toy-like machine with THREE identical vertical lanes side by side, in indigo (#3c326a) and yellow (#fed561). In each lane a large plain BLANK white rounded card (completely empty, no marks) sits in the top tray, a thick glossy downward arrow is below it in the middle, and a large BLANK white card sits in the bottom tray{third}. Cards are wide landscape rectangles.
START: a small glowing yellow 3D arrow just above the first (left) lane, pointing down.
Machine centred with margins, nothing cut off.
STRICT: NO people, NO children, NO characters, NO toys; no text, letters, numbers, digits, symbols or marks on cards, screens or signs anywhere; no hands; no robots; no landmarks, no flags."""
third_q=". In the third lane the bottom tray is EMPTY, with a bold clearly visible white dashed outline where the card would go"
third_we=". ALL THREE lanes have a bottom card; the bottom card of the third lane is surrounded by a soft glowing gold frame"
S={"001":"A camp of orange tents beside a wide white glacier under a blue sky",
"002":"A river bank with rafts, paddles and life jackets lined up beside fast water",
"003":"A safari camp with canvas tents and acacia trees on a wide grassland",
"004":"A wide field with colourful hot-air balloons resting on the grass at sunrise",
"005":"A desert oasis with palm trees around a small blue pool and sand dunes behind",
"006":"A mountain cable car station with a red cabin on its cable and snowy peaks behind",
"007":"The deck of a small research boat over a clear blue sea, with coral seen under the water",
"008":"A rope walkway high between giant rainforest trees, with green leaves all around",
"009":"An old striped lighthouse on a grassy cliff above a calm sea",
"APP1":"An archaeology dig site with string grids over the sand, soft brushes and old pottery pieces",
"WE":"A friendly honey-yellow workshop with plain wooden shelves"}
k=sys.argv[1]
print(base.format(setting=S[k],third=third_we if k=="WE" else third_q))
