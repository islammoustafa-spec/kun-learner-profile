import json
S={
'q121':("a warm bakery kitchen with a big oven and trays of bread on shelves","cupcakes","5","4"),
'q122':("a fruit market with wooden stalls full of fruit under striped shades","yellow lemons","9","6"),
'q123':("a toy factory with a moving belt and shelves of plain toy boxes","coloured rubber balls","15","10"),
'q124':("a post office sorting room with rows of empty pigeonholes and parcels on shelves","plain sealed envelopes (blank, no writing)","14","9"),
'q125':("a honey house with beehive boxes seen through a window and jars of honey on shelves","golden beeswax blocks","15","8"),
'q126':("a train platform with a long blue train waiting beside it","small cardboard boxes","17","9"),
'q127':("a quiet school library with tall bookshelves and reading tables (no one there)","small closed books with plain coloured covers","18","11"),
'q128':("a bicycle shop with wheels hanging on the wall and a bike on a repair stand","small silver bicycle bells","20","13"),
'q129':("a recycling centre with big coloured bins (no writing on them)","coloured bottle caps","19","7"),
'q130':("a fire station garage with a red fire engine and rolled-up hoses on the wall","small silver whistles","10","6"),
}
def p(k):
    s,it,a,b=S[k]
    return f"""Use the reference images ONLY for rendering style and lighting; do NOT copy their camera angle, characters or layout. NEVER copy any robot or character from the references; no robots, no characters. Pixar-like 3D animated film still, warm sunny light, bright saturated colours, Gulf feeling.
CAMERA: flat, straight-on front view, scale centred, nothing cut off.
SCENE: {s}, softly blurred behind. On a clean flat table in the centre stands one classic level two-pan balance scale, beam perfectly horizontal, both pans at exactly the same height, perfectly balanced. Left pan: a tall pile of about {a} {it}. Right pan: a visibly smaller pile of about {b} {it} plus one closed tied plain cloth bag (sealed, you cannot see inside), the bag sitting next to the pile. Nothing else on the table.
STRICT: NO people, NO children, NO characters, NO toys other than the stated items. No other scales or copies, no text, letters, numbers or labels anywhere, no hands, no landmarks/flags."""
if __name__=='__main__':
    import sys;print(p(sys.argv[1]))
