PRE="Use the reference images ONLY for rendering style, lighting and the look of items in a neat row; do NOT copy their camera angle, characters or layout. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.\n"
POST="Items are all exactly the same size, equal gaps, whole and fully inside the picture with a clear margin, large and clearly readable. Nothing cut off by the frame edges.\nSTRICT: NEVER copy any robot or character from the references; no robots, NO people, NO children, NO characters, NO toys, no hands; no other copies of the items anywhere; no text, letters, numbers, labels or signs; no landmarks or flags."
PAT={'red':'red with white stripes','blue':'blue with white polka dots','green':'completely plain glossy green','yellow':'yellow with a check pattern','black':'black with white zigzag lines','white':'white with wavy light-blue lines'}
ORDER=['red','blue','green','yellow','black','white']
BENCH="CAMERA: flat, straight-on FRONT ELEVATION view at item height, facing a long low smooth wooden bench head-on; top edge perfectly horizontal, no perspective convergence.\n"
TOP="CAMERA: straight top-down overhead view onto a large clean light wooden table, no perspective.\n"
SHELF="CAMERA: flat, straight-on FRONT ELEVATION view facing two long wooden shelves, one above the other, head-on, perfectly horizontal.\n"
# kind: (camera, layout text, object text)
KIND={
'building':(BENCH,"exactly six, in ONE horizontal row, left to right","buildings, each a tall slim rectangular toy tower building with a flat roof and a few small plain windows, standing upright on a small base (the colour and pattern cover the whole facade)"),
'road':(TOP,"exactly six, side by side as six parallel vertical strips pointing up the picture","straight toy roads, each a long narrow straight road strip with low rounded kerbs on both sides and no markings other than its pattern (the colour and pattern cover the road surface)"),
'fence':(SHELF,"exactly six: three on the upper shelf and three on the lower shelf, left to right","fences, each a straight horizontal garden fence panel made of about eight upright rounded pickets joined by two rails, standing on the shelf (the colour and pattern cover the pickets)"),
'river':(TOP,"exactly six, side by side as six parallel vertical strips pointing up the picture","toy rivers, each a long narrow straight glossy resin river channel with softly rounded ends lying flat, with small rounded stones along both edges (the colour and pattern cover the water)"),
'track':(TOP,"exactly six, side by side as six parallel vertical strips pointing up the picture","toy railway tracks, each a long straight wooden toy train track with two rails and about ten sleepers (the colour and pattern cover the sleepers and rails)"),
'mast':(BENCH,"exactly six, in ONE horizontal row, left to right","masts, each a tall slim cylindrical pole standing upright on a small round base, with a small round ball on top"),
'wall':(SHELF,"exactly six: three on the upper shelf and three on the lower shelf, left to right","walls, each a straight long thick toy brick wall segment with a flat top and rounded corners, standing on the shelf (the colour and pattern cover the front face)"),
'ladder':(BENCH,"exactly six, in ONE horizontal row, left to right","ladders, each a tall straight ladder standing upright on the bench with two rails and about six rungs (the pattern is on the rails)"),
'trail':(TOP,"exactly six, side by side as six parallel vertical strips pointing up the picture","toy hiking trails, each a long narrow straight flat path strip with small rope edges (the colour and pattern cover the path surface)"),
'stone':(BENCH,"exactly six, in ONE horizontal row, left to right","stones, each a big smooth rounded glossy boulder (the colour and pattern cover the whole stone)"),
}
SET={251:('building',"calm sea with tall white offshore wind turbines far away under a wide sky"),
252:('road',"ancient stone ruins with broken columns and arches on a sunny hill"),
253:('fence',"large white dish telescopes on a flat desert plain at dusk"),
254:('river',"a limestone cave with stalactites lit by soft lamps"),
255:('track',"green tea terraces on steep hills with mist in the valleys"),
256:('mast',"a camp of tents on a river delta with reeds and winding water channels"),
257:('wall',"a high mountain pass with a winding stone road and snowy peaks"),
258:('ladder',"a small coral island with white sand and turquoise water all around"),
259:('trail',"a polar research base with red huts and a tall radio mast on white ice under a pale sky"),
260:('stone',"a rocky canyon rim with layered red cliffs and a river far below")}
def scene(q):
    k,s=SET[q]; cam,lay,obj=KIND[k]; items="; ".join(f"a {PAT[c]} one" for c in ORDER)
    on = "on the clean flat wooden table (nothing else on it)" if cam==TOP else ("on the clean wooden shelves (nothing else on them)" if cam==SHELF else "on the clean flat wooden bench (nothing else on it)")
    return PRE+cam+f"SCENE: {s}, softly blurred behind (no people). {on} {lay}: six {obj}: {items}. Six different colours and patterns, all otherwise identical, same length.\n"+POST
if __name__=='__main__':
    import sys; print(scene(int(sys.argv[1])))

# ---- answer grids (3x2, six colours) ----
OBJ={
'building':"a tall slim rectangular toy tower building with a flat roof and a few small plain windows, front view",
'road':"a long narrow straight toy road strip with low rounded kerbs, shown from above, standing vertical (long side up the picture)",
'fence':"a straight horizontal garden fence panel with about eight upright rounded pickets joined by two rails, front view, long side horizontal",
'river':"a long narrow straight glossy resin toy river channel with rounded ends and small stones along both edges, shown from above, vertical (long side up the picture)",
'track':"a long straight wooden toy train track with two rails and about ten sleepers, shown from above, vertical (long side up the picture)",
'mast':"a tall slim cylindrical pole standing upright on a small round base, with a small round ball on top",
'wall':"a straight long thick toy brick wall segment with a flat top and rounded corners, front view, long side horizontal",
'ladder':"a tall straight ladder with two rails and six rungs, front view (the pattern is on the rails)",
'trail':"a long narrow straight flat toy hiking path strip with small rope edges, shown from above, vertical (long side up the picture)",
'stone':"a big smooth rounded glossy boulder"}
POS=['Top-left','Top-middle','Top-right','Bottom-left','Bottom-middle','Bottom-right']
def grid(kind):
    o=OBJ[kind]; parts="; ".join(f"{p}: {o}, {PAT[c]}" for p,c in zip(POS,ORDER))
    return ("A 3x2 grid (3 columns, 2 rows) of six separate squares on a flat plain light grey background (#F2F2F2). Each square has ONE object alone and centred, with a wide empty margin all around; the object fills only about 55% of its square and nothing touches the lines between squares. NO cards, plates, tiles, panels or frames behind the objects, no clouds, smoke or vignette, no text. All six objects are exactly the same shape and size, only colour and pattern differ. Glossy Pixar-like 3D look. "+parts+". NO people, NO children, NO characters, NO toys.")
KINDS=['building','road','fence','river','track','mast','wall','ladder','trail','stone']
