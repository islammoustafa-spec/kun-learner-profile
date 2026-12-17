import sys
SET={
'001':("an offshore wind farm: tall white wind turbines standing in the calm sea in the distance on both sides of the channel",['square','diamond','triangle','hexagon']),
'002':("ancient stone ruins with broken columns and arches on a sunny sandy hill on the shore beside the channel",['round','square','star','triangle','hexagon']),
'003':("a row of large white dish telescopes on a flat desert plain at dusk on the shore beside the channel, warm orange dusk sky",['hexagon','square','triangle','star','diamond']),
'004':("a large limestone sea cave with stalactites and soft lamps along a path at the shore beside the channel",['hexagon','star','diamond','round','triangle','square']),
'005':("green tea terraces on steep hills with mist in the valleys at the shore beside the channel",['triangle','round','star','square','diamond','hexagon']),
'006':("a river delta camp of tents with reeds and winding water channels beside the channel",['diamond','star','square','triangle','round','hexagon']),
'007':("a high mountain pass with a winding stone road and snowy peaks on both sides of the water",['triangle','round','square','star','diamond','hexagon']),
'008':("a small coral island with white sand and turquoise water all around it",['diamond','hexagon','square','star','triangle','round']),
'009':("a polar research base with red huts and a tall radio mast on white ice under a pale sky, icy sea",['star','triangle','square','diamond','hexagon','round']),
'APP1':("a rocky canyon rim with layered red cliffs and a river far below, calm water",['hexagon','square','star','round']),
}
B={'star':'RED hull with a big YELLOW five-pointed STAR badge on a red plaque','square':'BLUE hull with a big WHITE SQUARE badge on a blue plaque','triangle':'ORANGE hull with a big WHITE TRIANGLE badge on an orange plaque','round':'PURPLE hull with a big YELLOW ROUND DISC badge on a purple plaque','diamond':'GREEN hull with a big WHITE DIAMOND (rhombus) badge on a green plaque','hexagon':'PINK hull with a big WHITE HEXAGON badge on a pink plaque'}
def prompt(i):
    s,sh=SET[i]; n=len(sh)
    ordr=', '.join(f'{k}) {B[x]}' for k,x in enumerate(sh,1))
    w={4:'one fifth',5:'one sixth',6:'one seventh'}[n]
    return f"""Use the FIRST reference image ONLY for the exact design of the glossy toy cargo ships (chunky rounded hull, three small containers on deck, tall boxy white deckhouse at the stern whose rear wall carries ONE big plaque with a big plain badge shape) and for rendering style; use the second only for style. Do NOT copy their layout or background. NEVER copy any robot or character from the references. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.
CAMERA: raised camera looking straight out over open calm sea toward a harbour at the top of the picture, perfectly symmetrical, with natural perspective.
SCENE: {s}, softly blurred. At the TOP CENTRE of the picture a small harbour entrance: two stone towers (no flags, no writing) with an opening between them, and a straight channel of small red and green marker buoys (about 5 buoys on each side) leading from the bottom-centre of the water up to the entrance. The open sea in front is empty and clean.
SHIPS: exactly {n} cargo ships in ONE tidy row side by side across the bottom of the picture (waiting at sea), all exactly the same size (each ship about {w} of the picture width, big and clearly readable), all bows pointing UP toward the harbour, each seen from behind at a raised three-quarter angle so its big badge plaque is clearly visible facing the camera, equal gaps, nothing cut off. From left to right: {ordr}. 
STRICT: NO people, NO children, NO characters, NO robots, NO toys other than the {n} ships, no other ships or copies, no text/letters/numbers/signs, no flags, no landmarks."""
if __name__=='__main__': print(prompt(sys.argv[1]))
