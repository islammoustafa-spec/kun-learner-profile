BASE=("Pixar-like 3D animated film still, warm sunny light, bright saturated colours. "
"CAMERA: high angle about 55 degrees looking down at a large low rectangular wooden work table with thick planks, pulled back a little so the ENTIRE table, all four legs and the ENTIRE round indigo stool in front of it are fully visible with a margin all around. The table fills about 75 percent of the image width and the stool is small compared with the table, sitting well inside the frame with ground visible below its legs (about 6 percent of the image height free at the bottom). "
"PLACE: a round indigo (#3c326a) stool stands at the bottom edge in front of the table, with a small glowing yellow 3D arrow just above it pointing down at the stool. ")
TAIL=(" The table top is otherwise COMPLETELY EMPTY and clean, with a lot of free wooden surface. "
"STRICT: NO people, NO children, NO characters, NO robots, NO toys, no objects on the table other than described, no text, letters, numbers or labels, no flags, no landmarks. Nothing cropped by the frame edge.")
CAM=lambda side:(f"ONE black tripod video camera on a stand, big and clearly drawn (about 15 percent of the table width), standing on the table top {side}, pointing at the middle of the table. ")
S={
'371':"SETTING (softly blurred behind): a rocky canyon rim with layered red cliffs and a river far below. "+CAM("at the middle of the FAR edge (the edge opposite the stool)"),
'372':"SETTING: a wooden boardwalk over still water among mangrove trees with tangled roots. "+CAM("at the middle of the RIGHT short edge"),
'373':"SETTING: tall white wind turbines standing in a calm blue sea under a wide sky; the table stands on a white offshore platform deck. "+CAM("at the middle of the LEFT short edge"),
'374':"SETTING: ancient stone ruins with broken columns and arches on a sunny hill. "+CAM("at the middle of the LEFT short edge"),
'375':"SETTING: a row of large white dish telescopes on a flat desert plain at dusk. "+CAM("at the middle of the RIGHT short edge"),
'376':"SETTING: a large limestone cave with stalactites, lit by soft lamps along a path. "+CAM("at the middle of the FAR edge (the edge opposite the stool)"),
'380':"SETTING: a small coral island with white sand and turquoise water all around. "+CAM("at the middle of the FAR edge (the edge opposite the stool)"),
}
STANDS=("FOUR small black tripod camera stands around the table, each with a DIFFERENT shape on top: a RED cube on the stand NEAR the stool (middle of the near edge), a GREEN sphere on the stand on the FAR side (middle of the far edge), a BLUE cone on the stand at the LEFT short side, a PURPLE cylinder on the stand at the RIGHT short side; the stands stand on the ground right beside the table edges. "
"A large flat computer monitor on a stand stands on the ground to the right of the table, tilted a little toward the viewer, its screen filled with a FLAT PURE BRIGHT GREEN (#00FF00) colour and a thin dark frame. ")
S2={
'377':"SETTING (softly blurred behind): green tea terraces on steep hills with mist in the valleys. "+STANDS,
'378':"SETTING: a camp of tents on a river delta with reeds and winding channels of water. "+STANDS,
'379':"SETTING: a high mountain pass with a winding stone road and snowy peaks on both sides. "+STANDS,
}
def scene(k): return BASE+S[k]+TAIL
def scene2(k): return BASE+S2[k]+TAIL
if __name__=='__main__':
    import sys; print(scene(sys.argv[1]) if sys.argv[1] in S else scene2(sys.argv[1]))
