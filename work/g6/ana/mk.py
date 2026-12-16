import sys
H="Use the reference images ONLY for rendering style, lighting and the look of items; do NOT copy their camera angle, characters or layout. NEVER copy any robot or character from the references; no robots, no characters. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.\nCAMERA: flat, straight-on front view, no perspective."
def P(setting,l1t,l1b,l2t,l2b="an empty slot"):
    return H+f"""
SCENE: {setting}, softly blurred behind. In front stands ONE wide, tall toy-like 'changing machine': a smooth indigo (#3c326a) and cream panel with exactly TWO lanes side by side (left lane and right lane). Each lane has a TOP square display window and a BOTTOM square display window of the same size, both with a plain cream backdrop, with one bold yellow down-pointing arrow shape between them. Items sit inside the windows, each item alone and centred in its window, all items drawn in a clean friendly 3D toy style.
LEFT LANE: top window: {l1t}. Bottom window: {l1b}.
RIGHT LANE: top window: {l2t}. Bottom window: {l2b}, shown as a bold clearly visible white DASHED outline square on an otherwise empty cream window.
START: a small glowing yellow 3D arrow just above the LEFT lane top window, pointing down.
Machine centred with margins, nothing cut off.
STRICT: nothing else inside the windows, no text/letters/numbers/labels/symbols on the machine, NO people, NO children, NO characters, NO toys, no hands, no landmarks/flags."""
S={
'001':P("A safari camp with canvas tents and acacia trees on wide grassland","one small blue bird (sitting, side view)","one brown twiggy bird nest with three small eggs","one yellow-and-black striped bee"),
'002':P("A wide field with colourful hot-air balloons resting on the grass at sunrise","one green caterpillar","one orange butterfly with open wings","one small black tadpole with a round head and a tail"),
'040':P("A camp of orange tents beside a wide white glacier under a blue sky","one whole round green watermelon","one round watermelon cut into exactly 4 equal wedge parts, the 4 wedges slightly separated, arranged as a circle, red inside","one whole orange pumpkin"),
'EMPTY':lambda s:H+f"""
SCENE: {s}, softly blurred behind. In front stands ONE wide, tall toy-like 'changing machine': a smooth indigo (#3c326a) and cream panel with exactly TWO lanes side by side. Each lane has a TOP square display window and a BOTTOM square display window of the same size, all four windows with a plain cream backdrop and EMPTY (nothing inside), with one bold yellow down-pointing arrow shape between top and bottom window in each lane. The bottom window of the RIGHT lane shows ONE bold clearly visible white DASHED rounded-square outline along its edge, with nothing at all inside it (no centre line, no mark). A small glowing yellow 3D arrow just above the LEFT lane top window, pointing down. Machine centred with margins, nothing cut off.
STRICT: all windows empty except the dashed outline, no text/letters/numbers/symbols, NO people, NO children, NO characters, NO toys, no hands, no landmarks/flags.""",
}
if __name__=='__main__':
    k=sys.argv[1]
    print(S[k] if k!='EMPTY' else S[k](sys.argv[2]))
