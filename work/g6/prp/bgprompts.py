from scenes import S
S=dict(S); S['we']="an ancient open-air stone amphitheatre with curved rows of stone seats, warm sunlight"
def bg(k):
    return f"""Use the reference images ONLY for rendering style and lighting; do NOT copy their camera, layout, characters or robots. Pixar-like 3D animated film still, warm sunny light, bright saturated colours, Gulf feeling.
SCENE (setting only): {S[k]}, wide view, slightly soft background. The LEFT and centre show the setting. The RIGHT half of the picture and the whole bottom strip are a calm, EMPTY, flat open foreground (a plain flat ground / deck / grass / sand surface) with nothing standing on it, left clear on purpose so an object can be placed there later. The ground surface runs across the full width at the bottom, its far edge near the lower third of the picture, camera at eye height looking straight ahead, no perspective tilt.
STRICT: NO card, NO board, NO sign, NO panel, NO frame, NO easel anywhere. NO people, NO children, NO characters, NO toys, NEVER copy any robot or character from the references, no robots. No text, letters, numbers, labels, no landmarks, no flags."""
