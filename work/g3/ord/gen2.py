import sys
S={
'001':("a toy factory: a conveyor belt and shelves of plain toy boxes",['square','round','star','triangle']),
'002':("a greenhouse: rows of green plants in pots under a glass roof",['round','star','diamond','triangle']),
'003':("a fire station garage: a red fire engine and rolled-up hoses on the wall",['star','square','diamond','triangle']),
'004':("a recycling centre: big plain coloured bins (blue, green, yellow) with no symbols or writing",['diamond','triangle','round','star']),
'005':("a honey house: beehive boxes seen through a window and jars of honey on shelves",['square','round','star','diamond']),
'006':("a toy factory: a conveyor belt and shelves of plain toy boxes",['triangle','diamond','star','square']),
'007':("a greenhouse: rows of green plants in pots under a glass roof",['diamond','star','round','square']),
'008':("a fire station garage: a red fire engine and rolled-up hoses on the wall",['triangle','round','diamond','square']),
'009':("a recycling centre: big plain coloured bins (blue, green, yellow) with no symbols or writing",['square','star','round','diamond']),
'APP1':("a honey house: beehive boxes seen through a window and jars of honey on shelves",['diamond','triangle','star','round']),
}
B={'star':'RED boat with a big YELLOW five-pointed STAR badge','square':'BLUE boat with a big WHITE SQUARE badge','triangle':'ORANGE boat with a big WHITE TRIANGLE badge (point up)','round':'PURPLE boat with a big YELLOW ROUND DISC badge','diamond':'GREEN boat with a big WHITE DIAMOND badge (a square standing on its corner)'}
def prompt(i):
    s,sh=S[i]
    ordr=', '.join(f'{n}) {B[x]}' for n,x in enumerate(sh,1))
    return f"""Use the reference images ONLY for the exact look of the glossy toy boats (same design: low rounded hull with white stripe, small cabin at the back, ONE big plain badge standing upright on a short mast in the middle of the deck like a sail) and for rendering style. Do NOT copy their layout, backgrounds or any character. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.
CAMERA: slightly raised camera looking straight up ONE long straight water channel that runs from the bottom edge of the picture to the top, perfectly centred, narrowing smoothly with perspective.
SCENE: inside {s}, softly seen beside and behind the channel. The channel has flat straight stone walkways on BOTH sides, at the same level as each other. At the top, the finish gate: two straight posts standing on the two stone walkways, and a horizontal black-and-white checkered bar spanning over the water between them (checker pattern only). The water is a clean calm open channel: NOTHING stands in the water except the boats: no pools, no side pockets, no dividers, no walls, no platforms, no rails inside the water.
BOATS: exactly 4 toy boats floating in the same channel in a tidy row near the bottom (start), side by side across the channel, all pointing up toward the finish gate, all exactly the same size and BIG (each boat about one fifth of the picture width, occupying the lower third of the picture), each seen from behind at a 3/4 angle with its badge clearly visible and facing the camera. From left to right: {ordr}. Badges are big and clearly different shapes. The whole water channel above the boats is empty open water.
STRICT: NO people, NO children, NO characters, NO robots, NO toys other than the 4 boats, no other boats or copies, no text/letters/numbers/signs, no bins or recycling symbols anywhere (except where the scene says bins), no symbols or writing on anything, no flags, no landmarks. Nothing cut off."""
if __name__=='__main__': print(prompt(sys.argv[1]))
