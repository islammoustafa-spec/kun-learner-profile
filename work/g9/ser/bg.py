H="Use the reference images ONLY for rendering style, lighting and wood look; do NOT copy their camera angle, characters, items or layout. NEVER copy any robot or character from the references; no robots, no characters, no toys. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.\n"
def P(setting):
    return (H+"CAMERA: flat, straight-on FRONT ELEVATION view, camera at counter height facing a very long, wide, smooth, EMPTY wooden bench head-on; the bench top is a clean empty wooden band whose back edge is a perfectly horizontal line at about 62% of the picture height, the front edge of the bench top at about 80% height, below it the plain wooden front panel. No perspective convergence.\n"
    f"SCENE: {setting}, softly blurred, calm and uncluttered, far behind the bench. The scenery is spread evenly across the whole width, very softly blurred and low-contrast in the area from 30% to 62% height, with no big dark shapes or props right behind the bench, so objects placed on the bench will be easy to see.\n"
    "THE BENCH IS COMPLETELY EMPTY: nothing at all on it, no objects, no marks, no outlines, no shadows of objects.\n"
    "STRICT: no text, letters, numbers, labels, no people, NO children, NO characters, NO toys, no hands, no landmarks, no flags.")
S={
1:"A wooden boardwalk over still water among mangrove trees with tangled roots",
2:"Tall white wind turbines standing in a calm blue sea under a wide sky",
3:"Ancient stone ruins with broken columns and arches on a sunny hill",
4:"A row of large white dish telescopes on a flat desert plain at dusk, warm orange sky",
5:"A large limestone cave with stalactites, lit by soft warm lamps",
6:"Green tea terraces on steep hills with mist in the valleys",
7:"A camp of tents on a river delta with reeds and winding channels of water",
8:"A high mountain pass with a winding stone road and snowy peaks on both sides",
9:"A small coral island with white sand and turquoise water all around it",
10:"A polar research base with red huts and a tall radio mast on white ice under a pale sky",
}
import sys
print(P(S[int(sys.argv[1])]))
