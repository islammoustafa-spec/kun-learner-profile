import json,sys
S=json.load(open('work/g3/mag/settings.json'))
def p(k):
    return f"""Use the reference images ONLY for rendering style, lighting and the look; do NOT copy their camera angle, characters or layout. NEVER copy any robot or character from the references; no robots. Pixar-like 3D animated film still, warm sunny light, bright saturated colours, Gulf feeling.
CAMERA: flat, straight-on front view at card height, facing a long low smooth wooden table head-on, top edge perfectly horizontal.
SCENE: {S[k]}, softly blurred behind. On the clean table, standing upright, exactly THREE identical large plain white rectangular cards, side by side, same size, same height, equal gaps, centred, each card taking about one quarter of the picture width. Each card has a thick glossy badge at its top centre: left card a yellow circle badge, middle card a teal square badge, right card an orange triangle badge (the badges differ in shape). The card faces below the badges are COMPLETELY EMPTY, pure plain white: no dots, no marks, no patterns.
STRICT: NO people, NO children, NO characters, NO toys, no robots, no text, letters, numbers or labels anywhere, no other cards, nothing else on the table, no landmarks/flags. Nothing cut off."""
