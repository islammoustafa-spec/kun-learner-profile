import sys
base="""Use the reference images ONLY for rendering style, lighting and colour palette; do NOT copy their camera angle, characters or layout. NEVER copy any robot or character from the references; no robots, no characters. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.
CAMERA: flat, straight-on FRONT view at machine height, no perspective convergence.
SCENE: {setting}, softly blurred behind. In the centre front stands one friendly chunky toy-like machine with THREE identical vertical lanes side by side, in indigo (#3c326a) and yellow (#fed561). In each lane a large plain BLANK white rounded card (completely empty, no marks) sits in the top tray, a thick downward arrow is below it in the middle, and a large BLANK white card sits in the bottom tray. In the third lane the bottom tray is EMPTY, with a bold clearly visible white dashed outline where the card would go. Cards are wide landscape rectangles.
START: a small glowing yellow 3D arrow just above the first (left) lane, pointing down.
Machine centred with margins, nothing cut off.
STRICT: NO people, NO children, NO characters, NO toys; no text, letters, numbers, digits, symbols or marks on cards, screens or signs anywhere; no hands; no robots; no landmarks, no flags."""
S={"001":"A honey house with beehive boxes seen through the window and jars of honey on the shelves",
"002":"A warm bakery kitchen with a big oven and trays of bread on the shelves",
"003":"A fruit market with wooden stalls full of fruit under striped shades, nobody there",
"004":"A post office sorting room with rows of empty pigeonholes and parcels on the shelves",
"005":"A quiet school library with tall bookshelves and reading tables",
"006":"A train platform with a long blue train waiting beside it",
"007":"A toy factory with a moving belt and shelves of plain closed toy boxes",
"008":"A greenhouse with rows of green plants in pots under a glass roof",
"009":"A bicycle shop with wheels hanging on the wall and a bike standing on a repair stand",
"APP1":"A recycling centre with big plain coloured bins for paper, glass and cans (no writing on them)",
"WE":"A friendly honey-yellow workshop with plain wooden shelves"}
print(base.format(setting=S[sys.argv[1]]))
