import sys
H="Use the reference images ONLY for rendering style, lighting and colour mood; do NOT copy their camera angle, characters, items or layout. NEVER copy any robot or character from the references; no robots, no characters, no toys. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.\n"
S={
41:"The deck of a small research boat over a clear blue sea, with coral visible under the water",
42:"A rope walkway high between giant rainforest trees with green leaves all around",
43:"An old red-and-white striped lighthouse on a grassy cliff above a calm sea",
44:"An archaeology dig site with string grids over sand, soft brushes and old pottery pieces",
45:"A small white domed observatory on a green hill under a clear evening sky",
46:"A camp of orange tents beside a wide white glacier under a blue sky",
47:"A river bank with rafts, paddles and life jackets lined up beside fast water",
48:"A safari camp with canvas tents and acacia trees on a wide grassland",
49:"A wide field with colourful hot-air balloons resting on the grass at sunrise",
50:"A desert oasis with palm trees around a small blue pool and sand dunes behind",
0:"A sunny open sandy courtyard with a few palm trees and a woven market awning far behind",
}
print(H+"CAMERA: flat, straight-on FRONT view at eye height, horizon perfectly horizontal, no perspective tilt.\n"
f"SCENE: {S[int(sys.argv[1])]}, shown softly blurred as a wide backdrop. IMPORTANT: the whole central area of the picture (middle 60% width, from 8% to 92% height) is calm, open, low-detail and low-contrast (just soft ground, sky or distant scenery) so a large board can be placed there later; the main props of the setting stay at the left and right edges and far away. The foreground is a clean flat ground.\n"
"NOTHING stands in the centre: no board, no wall, no frame, no signs, no posts.\n"
"STRICT: no text, letters, numbers, labels, no people, NO children, NO characters, NO toys, no hands, no landmarks, no flags.")
