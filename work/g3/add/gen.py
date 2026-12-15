import sys
base3="""Use the reference images ONLY for rendering style, lighting and colour palette; do NOT copy their camera angle, characters or layout. NEVER copy any robot or character from the references; no robots, no characters. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.
CAMERA: flat, straight-on FRONT view at machine height, no perspective convergence.
SCENE: {setting}, softly blurred behind. In the centre front stands one friendly chunky toy-like machine with THREE identical vertical lanes side by side, in indigo (#3c326a) and yellow (#fed561). In each lane a plain BLANK white rounded card (completely empty, no marks) sits in the top tray, a thick downward arrow is below it in the middle, and a BLANK white card sits in the bottom tray. In the third lane the bottom tray is EMPTY, with a bold clearly visible white dashed outline where the card would go.
START: a small glowing yellow 3D arrow just above the first (left) lane, pointing down.
Machine centred with margins, nothing cut off.
STRICT: NO people, NO children, NO characters, NO toys; no text, letters, numbers, digits, symbols or marks on cards, screens or signs anywhere; no hands; no robots; no landmarks, no flags."""
base1="""Use the reference images ONLY for rendering style, lighting and colour palette; do NOT copy their camera angle, characters or layout. NEVER copy any robot or character from the references; no robots, no characters. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.
CAMERA: flat, straight-on FRONT view at machine height, no perspective convergence.
SCENE: {setting}, softly blurred behind. In the centre front stands one friendly chunky toy-like machine with ONE single vertical lane, in indigo (#3c326a) and yellow (#fed561). A plain BLANK white rounded card (completely empty, no marks) sits in the top tray, a thick downward arrow below it, and a BLANK white card sits in the bottom tray. A thick curved yellow arrow runs from the bottom tray around the side of the machine back up to the top tray (the card goes round again).
START: a small glowing yellow 3D arrow just above the top tray, pointing down.
Machine centred with margins, nothing cut off.
STRICT: NO people, NO children, NO characters, NO toys; no text, letters, numbers, digits, symbols or marks on cards, screens or signs anywhere; no hands; no robots; no landmarks, no flags."""
S={
"001":("3","A bicycle shop with wheels hanging on the wall and a bike standing on a repair stand"),
"002":("3","A recycling centre with big plain coloured bins for paper, glass and cans (no writing on them)"),
"003":("3","A fire station garage with a red fire engine and rolled-up hoses on the wall"),
"004":("3","A honey house with beehive boxes seen through the window and jars of honey on the shelves"),
"005":("3","A warm bakery kitchen with a big oven and trays of bread on the shelves"),
"006":("3","A fruit market with wooden stalls full of fruit under striped shades, nobody there"),
"007":("3","A post office sorting room with rows of empty pigeonholes and parcels on the shelves"),
"008":("1","A quiet school library with tall bookshelves and reading tables"),
"009":("1","A train platform with a long blue train waiting beside it"),
"APP1":("3","A factory hall with a moving conveyor belt and shelves of plain closed cardboard boxes"),
"WE":("3","A friendly workshop with tools on the wall"),
}
k=sys.argv[1];n,s=S[k]
print((base3 if n=="3" else base1).format(setting=s))
