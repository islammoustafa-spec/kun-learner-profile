import sys
HEAD="""Use the reference images ONLY for rendering style, lighting and colour palette; do NOT copy their camera angle, characters or layout. NEVER copy any robot or character from the references; no robots, no characters. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.
CAMERA: flat, straight-on FRONT view at machine height, no perspective convergence.
SCENE: {setting}, softly blurred behind. """
M="One friendly chunky toy-like machine stands in the centre, in indigo (#3c326a) and yellow (#fed561), with exactly THREE identical vertical lanes side by side. In each lane a plain BLANK white rounded card (completely empty, no marks) sits in the top tray, a thick downward arrow is below it in the middle of the lane, and a BLANK white card sits in the bottom tray. {end}"
END="In the third (right) lane the bottom tray is EMPTY, with a bold clearly visible white dashed outline where the card would go (the first two lanes keep their bottom cards)."
WE="Between the top and the bottom of each lane sit two small plain step boxes (two small indigo boxes, one above the other, no writing). In the third (right) lane the bottom card is framed by a bright gold (#FFBE1E) glowing frame. All six trays hold a blank white card."
S="START: a small glowing yellow 3D arrow just above the first (left) lane's top card, pointing down."
TAIL="Machine centred with margins, nothing cut off.\nSTRICT: NO people, NO children, NO characters, NO toys; no text, letters, numbers, digits, symbols or marks on cards, machine or signs anywhere; no hands; no robots; no landmarks, no flags."
D={"001":"An archaeology dig site with string grids over the sand, soft brushes and old pottery pieces",
"002":"A small domed observatory on a green hill under a clear evening sky",
"003":"A camp of orange tents beside a wide white glacier under a blue sky",
"004":"A river bank with rafts, paddles and life jackets lined up beside fast water",
"005":"A safari camp with canvas tents and acacia trees on a wide grassland",
"006":"A wide field with colourful hot-air balloons resting on the grass at sunrise",
"007":"A desert oasis with palm trees around a small blue pool and sand dunes behind",
"008":"A mountain cable car station with a red cabin on its cable and snowy peaks behind",
"009":"The deck of a small research boat over a clear blue sea, with coral seen under the water",
"APP1":"A rope walkway high between giant rainforest trees, with green leaves all around",
"WE":"A friendly explorer base camp workshop with tools on the wall"}
k=sys.argv[1]
if k=="WE": b=M.format(end=WE)
else: b=M.format(end=END)+"\n"+S
print(HEAD.format(setting=D[k])+M.split(" {end}")[0].join(["",""]) if False else HEAD.format(setting=D[k])+b+"\n"+TAIL)
