import sys
S={
'001':("a toy factory with a moving belt and shelves of toy boxes",['star','square','triangle','round']),
'002':("a greenhouse with rows of green plants in pots under a glass roof",['diamond','triangle','round','star']),
'003':("a fire station garage with a red fire engine and rolled-up hoses on the wall",['diamond','triangle','square','star']),
'004':("a recycling centre with big coloured bins for paper, glass and cans (plain, no writing on them)",['triangle','star','round','diamond']),
'005':("a honey house with beehive boxes seen through the window and jars of honey on the shelves",['round','diamond','square','star']),
'006':("a toy factory with a moving belt and shelves of toy boxes",['star','square','triangle','diamond']),
'007':("a greenhouse with rows of green plants in pots under a glass roof",['square','round','diamond','star']),
'008':("a fire station garage with a red fire engine and rolled-up hoses on the wall",['round','square','triangle','diamond']),
'009':("a recycling centre with big coloured bins for paper, glass and cans (plain, no writing on them)",['star','diamond','round','square']),
'APP1':("a honey house with beehive boxes seen through the window and jars of honey on the shelves",['triangle','round','diamond','star']),
}
B={'star':'a red boat with a big flat yellow five-pointed STAR badge on its deck','square':'a blue boat with a big flat white SQUARE badge on its deck','triangle':'an orange boat with a big flat white TRIANGLE badge (apex pointing up) on its deck','round':'a purple boat with a big flat yellow ROUND disc badge on its deck','diamond':'a green boat with a big flat white DIAMOND-shaped (rhombus) badge on its deck'}
def prompt(i):
    s,sh=S[i]
    boats='; '.join(B[x] for x in sh)
    return f"""Use the reference images ONLY for rendering style, lighting and polish; do NOT copy their camera angle, benches, blocks or layout. NEVER copy any robot or character from the references; no robots, no characters. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.
CAMERA: slightly raised view looking straight along a long straight water channel that runs from the bottom edge of the picture up to the far top, perfectly centred, the channel narrowing smoothly toward the top.
SCENE: inside {s}. A clean smooth blue water channel with a stone-edged bank runs from the bottom up to a big black-and-white checkered finish arch over the water at the top (checker pattern only, no writing). Exactly 4 cute small toy boats, all exactly the same size, float in a tidy line on a calm strip of water beside the channel on the left side, in a mixed order (not sorted), all pointing toward the finish arch: {boats}. Each boat is a chunky rounded Pixar toy boat, faceless, different hull colour, with its big simple badge shape clearly visible from above. The channel itself is empty: no boats on it.
STRICT: exactly 4 boats in the whole picture, no other boats or copies, no text/letters/numbers/labels/signs, no people/children/hands, no national flags, no landmarks.
Nothing cut off."""
if __name__=='__main__': print(prompt(sys.argv[1]))
