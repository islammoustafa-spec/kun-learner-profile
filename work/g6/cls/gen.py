import json,sys
ICON_HEAD="A 2x2 grid of four separate squares on a flat plain light grey background (#F2F2F2). Each square has ONE single glossy Pixar-like 3D object alone and centred, with a wide empty margin all around; the object fills only about 55% of its square and nothing touches the middle lines. NO cards, plates, tiles, panels or frames behind the objects, no clouds, smoke or vignette, no text, no people, no characters. "
ICONS={
3:"Top-left: one white daisy flower with a yellow centre, green stem and two leaves, lying diagonally. Top-right: a big blue whale (side view, small smiling closed mouth, white belly, no spout). Bottom-left: a grey dolphin (side view, jumping pose). Bottom-right: a grey-brown seal with whiskers, sitting up.",
4:"Top-left: a red crab (front view). Top-right: a purple octopus with curled tentacles. Bottom-left: an orange starfish with five arms. Bottom-right: a steel iron claw hammer with a grey metal head and a dark wooden handle, lying diagonally.",
5:"Top-left: a grey steel iron wrench (spanner), lying diagonally. Top-right: a grey steel iron garden trowel with a metal handle, lying diagonally. Bottom-left: a wooden mallet made entirely of light brown wood, lying diagonally. Bottom-right: a small garden hand rake made entirely of light brown wood, lying diagonally.",
6:"Top-left: a golden lion with a big mane, standing (side view). Top-right: an orange tiger with black stripes, standing (side view). Bottom-left: a yellow leopard with black spots, standing (side view). Bottom-right: a grey elephant with a raised trunk (side view).",
7:"Top-left: a brown bear standing on four legs (side view). Top-right: a slim green-brown river trout with dark spots (side view, swimming). Bottom-left: a silvery river perch with a tall spiky back fin and orange fins (side view, swimming). Bottom-right: an orange and white striped clownfish (side view, swimming).",
8:"Top-left: a blue and yellow sea fish (blue tang) with a round flat body (side view, swimming). Top-right: a brown wooden violin with a bow lying beside it, no strings text, lying flat. Bottom-left: a wooden acoustic guitar, orange-brown, standing upright, no text. Bottom-right: a bee with black and yellow stripes and little wings (side view).",
9:"Top-left: a black ant with six legs (side view). Top-right: a light brown wooden spatula made entirely of wood, lying diagonally. Bottom-left: a small garden trowel made entirely of light brown wood, lying diagonally. Bottom-right: a light brown wooden paddle made entirely of wood, lying diagonally."}
SC_HEAD="Use the reference images ONLY for rendering style and lighting; do NOT copy their camera angle, characters or layout. Pixar-like 3D animated film still, warm sunny light, bright saturated colours, Gulf/Saudi feeling.\nCAMERA: flat, straight-on front view.\nSCENE: "
CARD=" In the centre foreground stands ONE big blank cream-white rectangular card on a simple wooden easel, facing the camera straight-on, large (about 60% of the picture width), perfectly upright and level, completely EMPTY and blank (nothing on it), plain flat surface with rounded corners."
STRICT="\nSTRICT: NO people, NO children, NO characters, NO toys, no animals, no figures. NEVER copy any robot or character from the references; no robots. No text, letters, numbers, labels, signs or writing anywhere; no flags, no landmarks."
SC={
262:"a desert oasis with palm trees around a small blue pool and sand dunes behind, softly blurred."+CARD,
263:"a mountain cable car station with a red cabin hanging on its cable and snowy peaks behind, softly blurred."+CARD,
265:"a rope walkway high between giant rainforest trees with green leaves all around, softly blurred."+CARD,
266:"an old red-and-white striped lighthouse on a grassy cliff above a calm sea, softly blurred."+CARD,
267:"an archaeology dig site with string grids over the sand, soft brushes and old pottery pieces, softly blurred."+CARD,
268:"a small domed observatory on a green hill under a clear evening sky, softly blurred."+CARD,
269:"a camp of orange tents beside a wide white glacier under a blue sky, softly blurred."+CARD,
270:"a river bank with rafts, paddles and orange life jackets lined up beside fast water, softly blurred."+CARD,
'we':"a sunny flower garden with green hedges and a wooden bench, softly blurred."+CARD,
264:"the deck of a small research boat over a clear blue sea, with coral seen under the water, softly blurred. On the wooden deck in the centre foreground lies ONE very large open travel bag (a big soft duffel bag, teal fabric), opened wide and seen from slightly above so that its inside floor is a big flat, empty, light cream-coloured area occupying most of the picture (about 60% of the width), completely EMPTY inside: nothing in it, no clothes, no books. The bag's inside area is a clean rectangle with soft padded rim."}
k=sys.argv[1]
if k.startswith('ic'): print(ICON_HEAD+ICONS[int(k[2:])])
else: print(SC_HEAD+SC[int(k) if k!='we' else 'we']+STRICT)
