S={
211:"a mountain cable car station with a red cabin hanging on its cable, snowy peaks behind",
212:"the deck of a small research boat over a clear blue sea, coral visible under the water",
213:"a rope walkway high between giant rainforest trees, green leaves all around",
214:"an old red-and-white striped lighthouse on a grassy cliff above a calm sea",
215:"an archaeology dig site with string grids over the sand, soft brushes and old clay pottery pieces",
216:"a small white domed observatory on a green hill under a clear evening sky",
217:"a camp of orange tents beside a wide white glacier under a blue sky",
218:"a river bank with inflatable rafts, paddles and life jackets lined up beside fast water",
219:"a safari camp with canvas tents and acacia trees on a wide grassland",
220:"a wide field with colourful hot-air balloons resting on the grass at sunrise",
}
def prompt(n):
    return f"""Use the reference images ONLY for rendering style and lighting; do NOT copy their camera, layout, characters or robots. Pixar-like 3D animated film still, warm sunny light, bright saturated colours, Gulf feeling.
SCENE: {S[n]}, softly blurred, filling the LEFT and centre of the picture. On the RIGHT side stands one large upright rounded-rectangle white board (a blank table card) on two short wooden legs, facing the camera straight-on, occupying about 40% of the picture width and 70% of its height, perfectly flat, perfectly plain matt white, with a thin indigo (#3c326a) frame and a soft shadow. Nothing is drawn or written on the white board; it is completely empty.
STRICT: NEVER copy any robot or character from the references; no robots, NO people, NO children, NO characters, NO toys, no text, letters, numbers, signs or labels anywhere, no landmarks, no flags. Nothing in front of the board."""
