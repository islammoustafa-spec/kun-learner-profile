import sys
S={'001':"a row of large white dish telescopes on a flat desert plain at dusk",'002':"a large limestone cave opening with stalactites, lit by soft warm lamps",
'003':"green tea terraces on steep hills with mist in the valleys",
'004':"a camp of tents on a river delta with reeds and winding channels of water",
'005':"a high mountain pass with a winding stone road and snowy peaks",
'006':"a small coral island with white sand and turquoise water, palm trees",
'007':"a polar research base with red huts and a tall radio mast on white ice under a pale sky",
'008':"a rocky canyon rim with layered red cliffs and a river far below",
'009':"a wooden boardwalk over still water among mangrove trees",
'APP1':"tall white wind turbines standing in a calm sea under a wide sky",
'WE':"a sunny desert airfield with a few palm trees and low sandstone hills"}
def prompt(k):
    return f"""Use the reference only for rendering style and lighting; do NOT copy any layout. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.
CAMERA: low, flat, straight-on front view at ground level, perfectly symmetrical, horizon perfectly horizontal, no tilt, no perspective convergence.
SCENE: in the far distance {S[k]}, softly blurred, in the top 35% of the picture. In front, ONE single VERY WIDE, TALL runway band running left to right across the ENTIRE width of the picture (edge to edge): its top edge is a perfectly horizontal solid white line at 38% of the picture height, its bottom edge is a perfectly horizontal solid white line at 94% of the picture height. Between them smooth dark grey asphalt with one long white dashed centre line exactly in the middle. The runway fills the whole lower 60% of the picture. Plain empty asphalt, large clear space.
STRICT: NO planes, NO vehicles, NO objects on the runway, NO people, NO characters, NO robots, no text/letters/numbers, no flags, no landmarks. Runway completely empty."""
