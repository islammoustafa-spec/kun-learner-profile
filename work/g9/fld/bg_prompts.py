BASE=("Use the reference images ONLY for rendering style and lighting; do NOT copy their layout, objects, characters or camera. Pixar-like 3D animated film still, warm sunny light, bright saturated colours. "
"CAMERA: flat straight-on FRONT view at table height. In the foreground a long, wide, clean, EMPTY light wooden workshop table seen head-on, its top edge a perfectly horizontal line at about 78% of the picture height, nothing at all on the table, the whole upper part of the picture above the table is open background. "
"BACKGROUND (softly blurred, friendly, natural, tidy): {S} "
"STRICT: the table is completely empty; no paper, no cards, no toys, no objects on or in front of the table; no people, no children, no characters, no robots, no animals; no text, letters, numbers, signs, logos; no flags, no real landmarks.")
S={
'001':"a sunny rocky canyon rim with layered red and orange cliffs, a thin blue river far below, clear sky.",
'002':"a sunny wooden boardwalk beside calm shallow turquoise water, with a few cheerful, healthy, round green mangrove trees on slim trunks, each standing on only a few neat thin roots; clean and friendly, NO tangled, dense, dark or scary roots anywhere.",
'003':"a calm blue sea with several tall white offshore wind turbines in the distance under a wide bright sky; the table stands on a clean wooden platform deck.",
'004':"ancient sandstone city ruins with a few broken columns and round arches on a sunny grassy hill, blue sky.",
'005':"a flat golden desert plain at dusk with a row of large white dish radio telescopes in the distance, orange and purple sky.",
'006':"a large limestone cave with smooth stalactites and stalagmites, soft warm lamps along a stone path, cosy golden light.",
'007':"green highland tea terraces on steep hills with soft mist in the valleys, bright morning sky.",
'008':"a river delta camp with a few cream canvas tents, tall green reeds and winding channels of blue water, sunny.",
'009':"a high mountain pass with a winding stone road and snowy peaks on both sides, deep blue sky.",
'APP1':"a small coral island with white sand, a few palm trees and turquoise water all around it, sunny.",
}
def prompt(k): return BASE.format(S=S[k])
if __name__=='__main__':
    import sys; print(prompt(sys.argv[1]))
