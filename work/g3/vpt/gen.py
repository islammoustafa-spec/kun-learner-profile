import sys
S={
'001':("a greenhouse with rows of green plants in pots under a glass roof","TOP",
 "ONE bright green glossy watering can standing in the middle, its long spout pointing straight DOWN toward the bottom edge of the picture (toward the empty cushion), its handle arc on the far (top) side"),
'002':("a toy factory with a moving belt and shelves of plain toy boxes","RIGHT",
 "ONE glossy red toy train (engine with two blue wagons behind) in the middle, its front pointing to the RIGHT (toward the rabbit), the train lying along the table left to right"),
'003':("a quiet school library with tall bookshelves and reading tables","LEFT",
 "ONE glossy orange lunch box in the middle, its front face with a big yellow five-pointed star sticker facing the bottom edge (toward the empty cushion), and a side handle on its right end"),
'004':("a bicycle shop with wheels hanging on the wall and a bike on a repair stand","TOP",
 "ONE glossy yellow toy truck with a blue cab in the middle, lying along the table and pointing to the LEFT, its cab on the left, load bed on the right"),
'005':("a recycling centre with big plain coloured bins (blue, green, yellow) with no symbols and no writing","TOP",
 "exactly TWO objects side by side along the table: a brown teddy bear on the LEFT and a plump coral-red pillow on the RIGHT, each seen from the bottom"),
'006':("a post office sorting room with rows of plain pigeonholes and parcels on shelves","RIGHT",
 "exactly TWO objects side by side: a red toy drum with a white band on the LEFT and a yellow crayon box with colourful crayon tips on the RIGHT"),
'007':("a train platform with a long blue train waiting beside it","LEFT",
 "exactly TWO objects side by side: a big blue plastic comb on the LEFT and a pink hairbrush with a wooden handle on the RIGHT"),
'008':("a fire station garage with a red fire engine and rolled-up hoses on the wall","TOP",
 "exactly TWO objects in a column: a BIG plump coral-red pillow near the bottom edge (near the cushion) and a SMALL green toy car just behind it (toward the rabbit), the car about one third the size of the pillow"),
'009':("a warm bakery kitchen with a big oven and trays of bread on the shelves","TOP",
 "exactly TWO objects in a column: a TALL slim white lamp with a yellow shade near the TOP edge (near the rabbit) and a SMALL red toy block (cube) near the bottom edge (near the cushion)"),
'APP1':("a honey house with beehive boxes seen through a window and jars of honey on shelves","TOP",
 "ONE glossy yellow toy bus with blue windows in the middle, lying along the table and pointing to the RIGHT, its front on the right"),
'WE':("a bright workshop corner with a window","TOP",
 "ONE glossy teal teapot in the middle with its spout pointing to the RIGHT and its handle on the left"),
}
def prompt(i):
    s,side,obj=S[i]
    return f"""Use the reference image ONLY for rendering style and lighting; do NOT copy its layout. NEVER copy any robot or character from the references. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.
CAMERA: high-angle view looking DOWN at a plain light-wood rectangular table, seen from the bottom edge, the whole table fully visible and centred with margin.
SCENE: {s}, softly blurred in the background. On the table: {obj}. Nothing else on the table.
At the BOTTOM edge of the table: one empty round indigo cushion on a stool, nobody on it, with a small glowing yellow 3D arrow floating just above it pointing down. At the {side} edge of the table: one cute grey plush rabbit sitting upright on a small stool, facing the table, clearly visible.
STRICT: NO people, NO children, NO characters other than the one rabbit, NO robots, no other objects or copies, no text, letters, numbers or signs, no recycling symbols, no flags, no landmarks."""
if __name__=='__main__': print(prompt(sys.argv[1]))
