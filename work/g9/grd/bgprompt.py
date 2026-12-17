import sys
H="Use the reference images ONLY for rendering style, lighting and colour mood; do NOT copy their camera angle, characters, items or layout. NEVER copy any robot or character from the references; no robots, no characters, no toys. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.\n"
S={
41:"A polar research base: a few red huts and a tall radio mast on white ice under a pale sky",
42:"A rocky canyon rim with layered red cliffs and a river far below",
43:"A wooden boardwalk over still water among mangrove trees with tangled roots",
44:"Tall white wind turbines standing in a calm sea under a wide sky",
45:"Ancient stone ruins with broken columns and arches on a sunny hill",
46:"A row of large white dish telescopes on a flat desert plain at dusk",
47:"A large limestone cave with stalactites, lit by soft lamps along a path",
48:"Green tea terraces on steep hills with mist in the valleys",
49:"A camp of tents on a river delta with reeds and winding channels of water",
50:"A high mountain pass with a winding stone road and snowy peaks on both sides",
0:"A sunny open sandy courtyard with a few palm trees and a woven market awning far behind",
}
print(H+"CAMERA: flat, straight-on FRONT view at eye height, horizon perfectly horizontal, no perspective tilt.\n"
f"SCENE: {S[int(sys.argv[1])]}, shown softly blurred as a wide backdrop. IMPORTANT: the whole central area of the picture (middle 70% width, from 4% to 92% height) is calm, open, low-detail and low-contrast (just soft ground, sky or distant scenery) so a large board can be placed there later; the main props of the setting stay at the left and right edges and far away. The foreground is a clean flat ground.\n"
"NOTHING stands in the centre: no board, no wall, no frame, no signs, no posts.\n"
"STRICT: no text, letters, numbers, labels, no people, NO children, NO characters, NO toys, no hands, no landmarks, no flags.")
