import sys
def EMPTY(s):
    return f"""Use the reference images ONLY for rendering style, lighting and the look of items; do NOT copy their camera angle, characters or layout. NEVER copy any robot or character from the references; no robots, no characters. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.
CAMERA: flat, straight-on front view, no perspective.
SCENE: {s}, softly blurred behind. In front stands ONE toy-like 'changing machine', fully visible with margin on all four sides (about 55% of the picture width and 85% of its height, top edge well inside the picture): a smooth indigo (#3c326a) and cream panel with exactly TWO lanes side by side. Each lane has a TOP square display window and a BOTTOM square display window of the same size, all four windows VERY LARGE with a plain cream backdrop and EMPTY (nothing inside), with one bold yellow down-pointing arrow shape between top and bottom window in each lane. The bottom window of the RIGHT lane shows ONE bold clearly visible white DASHED rounded-square outline along its edge, with nothing at all inside it (no centre line, no mark). A small glowing yellow 3D arrow just above the LEFT lane top window, pointing down.
STRICT: all windows empty except the dashed outline, no text/letters/numbers/symbols, NO people, NO children, NO characters, NO toys, no hands, no landmarks/flags."""
S={'33':"A small coral island with white sand and turquoise water all around it",
'34':"A polar research base with red huts and a tall radio mast on white ice under a pale sky",
'35':"A rocky canyon rim with layered red cliffs and a river far below",
'36':"A wooden boardwalk over still water among mangrove trees with tangled roots",
'37':"Tall white wind turbines standing in a calm sea under a wide sky",
'38':"Ancient stone ruins with broken columns and arches on a sunny hill",
'39':"A row of large white dish telescopes on a flat desert plain at dusk",
'40':"A large limestone cave with stalactites, lit by soft lamps along a path",
'WE':"A sunny metal workshop yard with a workbench and tools softly blurred in the distance"}
if __name__=='__main__': print(EMPTY(S[sys.argv[1]]))
