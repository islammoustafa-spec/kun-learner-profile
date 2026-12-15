import sys,json
H="Use the reference images ONLY for rendering style, lighting and the look of items; do NOT copy their camera angle, characters or layout. NEVER copy any robot or character from the references; no robots, no characters. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.\nCAMERA: flat, straight-on front view, no perspective."
def P(setting,l1t,l1b,l2t,l2b="an empty slot"):
    return H+f"""
SCENE: {setting}, softly blurred behind. In front stands ONE wide, tall toy-like 'changing machine': a smooth indigo (#3c326a) and cream panel with exactly TWO lanes side by side (left lane and right lane). Each lane has a TOP square display window and a BOTTOM square display window of the same size, both with a plain cream backdrop, with one bold yellow down-pointing arrow shape between them. Items sit inside the windows, each item alone and centred in its window, all items drawn in a clean friendly 3D toy style.
LEFT LANE: top window: {l1t}. Bottom window: {l1b}.
RIGHT LANE: top window: {l2t}. Bottom window: {l2b}, shown as a bold clearly visible white DASHED outline square on an otherwise empty cream window.
START: a small glowing yellow 3D arrow just above the LEFT lane top window, pointing down.
Machine centred with margins, nothing cut off.
STRICT: exactly four items in total (two per top/bottom of the left lane, one in the right top), nothing else inside the windows, no text/letters/numbers/labels/symbols on the machine, no people/children/hands, no landmarks/flags."""
S={
'001':P("A bright greenhouse with rows of green potted plants under a glass roof","one big green tree","one small green tree (about a third of the big tree's height)","one big house with a red roof"),
'002':P("A bicycle shop with wheels hanging on the wall and a bike on a repair stand","one empty clear drinking glass","one full clear drinking glass filled with blue water","one empty clear glass jug with handle"),
'003':P("A recycling centre with big coloured bins (plain, no writing)","one closed cardboard box with flaps shut","one open cardboard box with flaps up, empty inside","one closed red hardcover book lying flat"),
'004':P("A fire station garage with a red fire engine and rolled hoses on the wall","one plain white mug","one white mug with bold blue horizontal stripes","one plain white bowl"),
'005':P("A honey house with beehive boxes seen through the window and jars of honey on shelves","one blue boat pointing straight up (standing on its stern)","one blue boat pointing straight down (upside down, nose down)","one red rocket pointing straight up"),
'006':P("A warm bakery kitchen with a big oven and trays of bread on shelves","one small bird sitting ON TOP of a horizontal wooden branch","one small bird hanging UNDER the same kind of horizontal branch (bird below the branch)","one cat sitting on top of a wooden chair"),
'007':P("A fruit market with wooden stalls full of fruit under striped shades (no sellers)","exactly ONE red apple","exactly TWO red apples side by side","exactly ONE pink seashell"),
'008':P("A post office sorting room with rows of pigeonholes and parcels on shelves","one BIG flat white circle disc (fills most of the window)","one SMALL flat black circle disc (about a third of the window)","one BIG flat white square tile (fills most of the window)"),
'009':P("A quiet school library with tall bookshelves and reading tables","one BIG green arrow pointing straight up","one SMALL green arrow pointing right","one BIG golden key pointing straight up"),
'APP1':P("A train platform with a long blue train waiting beside it","one small white cup","one big white cup (about twice the size)","one small red hat"),
'WE':P("A bright science room of an explorer team","one small yellow star","one big yellow star (about twice the size)","one small silver moon crescent"),
}
if __name__=='__main__': print(S[sys.argv[1]])
