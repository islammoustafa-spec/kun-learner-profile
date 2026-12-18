S={
211:"green tea terraces on steep hills with mist in the valleys",
212:"a camp of tents on a river delta with reeds and winding channels of water",
213:"a high mountain pass with a winding stone road and snowy peaks on both sides",
214:"a small coral island with white sand and turquoise water all around it",
215:"a polar research base with red huts and a tall radio mast on white ice under a pale sky",
216:"a rocky canyon rim with layered red cliffs and a river far below",
217:"a wooden boardwalk over still water among mangrove trees with tangled roots",
218:"tall white wind turbines standing in a calm sea under a wide sky",
219:"ancient stone ruins with broken columns and arches on a sunny hill",
220:"a row of large white dish telescopes on a flat desert plain at dusk",
0:"a sunny open courtyard of an explorer base camp with warm stone walls and green plants",
}
def bg(k):
    return f"""Use the reference images ONLY for rendering style and lighting; do NOT copy their camera, layout, characters or robots. Pixar-like 3D animated film still, warm sunny light, bright saturated colours, Gulf feeling.
SCENE (setting only): {S[k]}, wide view, slightly soft background. The setting is visible across the WHOLE width of the picture, including the right side (open landscape, NO wall, NO slab, NO large plain block anywhere). Only the bottom strip (lower third) is a calm, EMPTY, flat open foreground (a plain flat ground / deck / rock / sand / snow surface) with nothing standing on it, left clear on purpose so an object can be placed there later. The ground surface runs across the full width at the bottom, its far edge near the lower third of the picture, camera at eye height looking straight ahead, no perspective tilt.
STRICT: NO card, NO board, NO sign, NO panel, NO frame, NO easel anywhere. NO people, NO children, NO characters, NO toys, NEVER copy any robot or character from the references, no robots. No text, letters, numbers, labels, no landmarks, no flags."""
if __name__=='__main__':
    import sys; print(bg(int(sys.argv[1])))
