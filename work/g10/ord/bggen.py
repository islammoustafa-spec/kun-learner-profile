import sys
S={'002':"a large limestone cave opening with stalactites, lit by soft warm lamps",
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
CAMERA: raised camera looking straight along a small airfield toward the top, perfectly symmetrical.
SCENE: a wide grey runway with white dashed centre-line crossing the upper part of the picture horizontally (small, in the top third), and a taxiway with white edge lines leading from the bottom-centre up to it; behind it {S[k]}, softly blurred. The whole lower half is a clean, plain, empty, wide concrete apron.
STRICT: NO planes, NO vehicles, NO objects on the apron, NO people, NO characters, NO robots, no text/letters/numbers, no flags, no landmarks. Apron completely empty."""
if __name__=='__main__': print(prompt(sys.argv[1]))
