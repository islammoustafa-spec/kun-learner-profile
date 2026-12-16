PRE="Use the reference images ONLY for rendering style, lighting and the look of items in a neat row; do NOT copy their camera angle, characters or layout. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.\nCAMERA: flat, straight-on FRONT ELEVATION view at item height, facing a long low smooth wooden bench head-on; top edge perfectly horizontal, no perspective convergence.\n"
POST="Items are all exactly the same size, same baseline, equal gaps. Row centred with margins, nothing cut off.\nSTRICT: NEVER copy any robot or character from the references; no robots, NO people, NO children, NO characters, NO toys, no hands; no other copies of the items anywhere; no text, letters, numbers, labels or signs; no landmarks or flags."
PAT={'red':'red with white stripes','blue':'blue with white polka dots','green':'completely plain glossy green','yellow':'yellow with a check pattern','black':'black with white zigzag lines','white':'white with wavy light-blue lines'}
ORDER=['red','blue','green','yellow','black','white']
KIND={
'mast':"masts, each a tall slim cylindrical pole standing upright on a small round base, with a small round ball on top",
'ladder':"ladders, each a tall straight ladder standing upright on the bench with two rails and about six rungs (the pattern is on the rails)",
'ribbon':"ribbons, each a long straight flat glossy ribbon strip hanging straight down from a small wooden peg, with a clean cut end at the bottom",
'bridge':"toy footbridges, each a long straight flat wooden footbridge with low rope rails, lying horizontally on the bench with its long side facing us (the pattern is on the bridge's side panel)",
'rocket':"rockets, each a tall toy rocket standing upright on three little fins, with a pointed nose cone (the pattern is on the body)"}
SET={251:('mast',"a small domed observatory on a green hill under a clear evening sky"),
252:('ladder',"a camp of orange tents beside a wide white glacier under a blue sky"),
253:('ribbon',"a river bank with rafts, paddles and life jackets lined up beside fast water"),
254:('bridge',"a safari camp with canvas tents and acacia trees on a wide grassland"),
255:('rocket',"a wide field with colourful hot-air balloons resting on the grass at sunrise"),
256:('mast',"a desert oasis with palm trees around a small blue pool and sand dunes behind"),
257:('ladder',"a mountain cable car station with a red cabin on its cable and snowy peaks behind"),
258:('ribbon',"the deck of a small research boat over a clear blue sea, coral seen under the water"),
259:('bridge',"a rope walkway high between giant rainforest trees, green leaves all around"),
260:('ribbon',"an old striped lighthouse on a grassy cliff above a calm sea")}
def scene(q):
    k,s=SET[q]; items="; ".join(f"a {PAT[c]} one" for c in ORDER)
    return PRE+f"SCENE: {s}, softly blurred behind (no people). On the clean flat wooden bench (nothing else on it) exactly six {KIND[k]}, in ONE horizontal row, left to right: {items}. Six different colours and patterns, all otherwise identical.\n"+POST
if __name__=='__main__':
    import sys; print(scene(int(sys.argv[1])))
