H="Use the reference images ONLY for rendering style, lighting and wood look; do NOT copy their camera angle, characters, items or layout. NEVER copy any robot or character from the references; no robots, no characters, no toys. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.\n"
def P(setting):
    return (H+"CAMERA: flat, straight-on FRONT ELEVATION view, camera at counter height facing a very long, wide, smooth, EMPTY wooden counter head-on; the counter top is a clean empty wooden band whose back edge is a perfectly horizontal line at about 62% of the picture height, the front edge of the counter top at about 80% height, below it the plain wooden front panel. No perspective convergence.\n"
    f"SCENE: {setting}, softly blurred, calm and uncluttered, far behind the counter. The area directly behind the counter (from 20% to 62% height) is a plain, softly lit, nearly empty backdrop so objects placed there will be easy to see.\n"
    "THE COUNTER IS COMPLETELY EMPTY: nothing at all on it, no objects, no marks, no outlines, no shadows of objects.\n"
    "STRICT: no text, letters, numbers, labels, no people, NO children, NO characters, NO toys, no hands, no landmarks, no flags.")
S={
1:"A mountain cable car station with a red cabin hanging on its cable and snowy peaks behind",
2:"The deck of a small research boat over a clear blue sea, with coral visible under the water",
3:"A rope walkway high between giant rainforest trees with green leaves all around",
4:"An old red-and-white striped lighthouse on a grassy cliff above a calm sea",
5:"An archaeology dig site with string grids over sand, soft brushes and old pottery pieces",
6:"A small white domed observatory on a green hill under a clear evening sky",
7:"A camp of orange tents beside a wide white glacier under a blue sky",
8:"A river bank with rafts, paddles and life jackets lined up beside fast water",
9:"A safari camp with canvas tents and acacia trees on a wide grassland",
10:"A wide field with colourful hot-air balloons resting on the grass at sunrise",
}
import sys
print(P(S[int(sys.argv[1])]))
