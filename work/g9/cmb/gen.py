HEAD="Use the reference images ONLY for rendering style and lighting; do NOT copy their camera angle, characters or layout. NEVER copy any robot or character from the references. Pixar-like glossy 3D toy animated film still, warm sunny light, bright saturated colours. CAMERA: straight-on front view, slightly wide, the whole scene visible. "
MID=" FOREGROUND: on the LEFT third of the picture stands one big glossy 3D lock box on a short pedestal: a rounded indigo (#3c326a) box with a large golden padlock on its front top, below it a keypad of twelve plain blank round yellow buttons (no markings at all), and above the padlock two small round glowing lamps side by side (one green, one yellow). The lock box is about 450 px wide and fully visible with a margin around it. On the RIGHT 55% of the picture stands one very large, completely EMPTY, plain smooth light-cream rounded rectangular board, upright and facing the camera, about 880 px wide and 700 px tall, with a thin wooden frame; its surface is totally blank and flat, nothing on it, nothing in front of it. Both the lock box and the board are entirely inside the frame with at least 5% empty margin to every edge, nothing cropped. STRICT: NO text, letters, numbers, labels, signs or writing anywhere; NO people, NO children, NO characters, NO robots, NO toys; no landmarks, no flags."
S={
"221":"BACKGROUND: a row of large white dish telescopes on a flat desert plain at dusk, softly blurred.",
"222":"BACKGROUND: a large limestone cave with stalactites, lit by soft lamps along a path, softly blurred.",
"223":"BACKGROUND: green tea terraces on steep hills with mist in the valleys, softly blurred.",
"224":"BACKGROUND: a camp of tents on a river delta with reeds and winding channels of water, softly blurred.",
"225":"BACKGROUND: a high mountain pass with a winding stone road and snowy peaks on both sides, softly blurred.",
"226":"BACKGROUND: a small coral island with white sand and turquoise water all around it, softly blurred.",
"227":"BACKGROUND: a polar research base with red huts and a tall radio mast on white ice under a pale sky, softly blurred.",
"228":"BACKGROUND: a rocky canyon rim with layered red cliffs and a river far below, softly blurred.",
"229":"BACKGROUND: a wooden boardwalk over still water among mangrove trees with tangled roots, softly blurred.",
"230":"BACKGROUND: tall white wind turbines standing in a calm sea under a wide sky, softly blurred.",
"WE":"BACKGROUND: a bright neutral workshop with soft warm light, softly blurred.",
}
def prompt(k): return HEAD+S[k]+MID
if __name__=="__main__": import sys;print(prompt(sys.argv[1]))
