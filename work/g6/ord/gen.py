import sys
SET={
'001':("a small domed observatory on a green hill under a clear evening sky, seen softly beside and behind the channel",['triangle','round','diamond','hexagon']),
'002':("a camp of orange tents beside a wide white glacier under a blue sky",['hexagon','round','triangle','star']),
'003':("a river bank with paddles and orange life jackets lined up beside the water, rafting base",['square','triangle','star','round']),
'004':("a safari camp with canvas tents and acacia trees on a wide grassland",['hexagon','star','square','round','diamond']),
'005':("a wide field with colourful hot-air balloons resting on the grass at sunrise",['triangle','round','star','square','diamond']),
'006':("a desert oasis with palm trees around a small blue pool and sand dunes behind",['star','triangle','square','diamond','round']),
'007':("a mountain cable car station with a red cabin on its cable and snowy peaks behind",['round','hexagon','square','star','triangle','diamond']),
'008':("the deck of a small research boat over a clear blue sea, with coral seen under the water",['star','diamond','round','hexagon','triangle','square']),
'009':("a rope walkway high between giant rainforest trees, with green leaves all around",['diamond','hexagon','triangle','square','round','star']),
'APP1':("an old red-and-white striped lighthouse on a grassy cliff above a calm sea",['round','star','hexagon','diamond']),
}
B={'star':'RED raft with YELLOW five-pointed STAR badge','square':'BLUE raft with WHITE SQUARE badge','triangle':'ORANGE raft with WHITE TRIANGLE badge','round':'PURPLE raft with YELLOW ROUND DISC badge','diamond':'GREEN raft with WHITE DIAMOND badge','hexagon':'PINK raft with WHITE HEXAGON badge'}
def prompt(i):
    s,sh=SET[i]; n=len(sh)
    ordr=', '.join(f'{k}) {B[x]}' for k,x in enumerate(sh,1))
    w={3:'one quarter',4:'one fifth',5:'one sixth',6:'one seventh'}[n]
    return f"""Use the FIRST reference image ONLY for the exact look of the glossy toy inflatable rafts (same design: chunky rounded inflatable ring, one short mast with ONE big upright plain badge on a coloured plaque facing the camera) and for rendering style. Do NOT copy its layout or background. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.
CAMERA: slightly raised camera looking straight up ONE long straight calm water channel that runs from the bottom edge of the picture to the top, perfectly centred, narrowing smoothly with perspective.
SCENE: {s}. The channel has flat straight stone walkways on BOTH sides at the same level. At the top, the finish gate: two straight posts standing on the two walkways and a horizontal black-and-white checkered bar spanning over the water between them (checker pattern only, no flag). The water is a clean open channel: NOTHING stands in the water except the rafts: no pools, no dividers, no walls, no platforms, no rails inside the water.
RAFTS: exactly {n} rafts floating in the channel in ONE tidy row side by side across the channel near the bottom (start), all pointing up toward the finish gate, all exactly the same size (each raft about {w} of the picture width), each seen from behind at a 3/4 angle with its badge clearly visible facing the camera, equal gaps, none touching the walkways. From left to right: {ordr}. The whole water channel above the rafts is empty open water.
STRICT: NO people, NO children, NO characters, NO robots, NO toys other than the {n} rafts, no other rafts or copies, no text/letters/numbers/signs, no symbols or writing on anything, no flags, no landmarks. Nothing cut off."""
if __name__=='__main__': print(prompt(sys.argv[1]))
