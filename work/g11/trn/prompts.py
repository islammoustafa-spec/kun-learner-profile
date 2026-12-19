import sys
sys.path.insert(0,'work/g9/trn')
from prompts import PRE,POST as P0,PAT,ORDER,BENCH,TOP
POST=P0.replace(", NO toys","")
BENCH2="CAMERA: flat, straight-on FRONT ELEVATION view at item height, facing a long low smooth wooden bench head-on; top edge perfectly horizontal, no perspective convergence. The row spans about 85% of the picture width.\n"
KIND={
'mast':(BENCH2,"exactly six, in ONE horizontal row, left to right","masts, each a tall slim cylindrical pole standing upright on a small round base, with a small round ball on top (the colour and pattern cover the pole)"),
'train':(TOP,"exactly six, side by side as six parallel vertical strips pointing up the picture","toy trains, each a long straight toy train seen from above made of one small locomotive and about six connected carriages, all in one colour and pattern, same length"),
'river':(TOP,"exactly six, side by side as six parallel vertical strips pointing up the picture","toy rivers, each a long narrow straight glossy resin river channel with softly rounded ends lying flat, with small rounded stones along both edges (the colour and pattern cover the water)"),
'rope':(TOP,"exactly six, side by side as six parallel vertical strips pointing up the picture","ropes, each a long straight thick twisted rope lying flat on the table with a small knot loop at both ends (the colour and pattern cover the rope)"),
'ladder':(BENCH2,"exactly six, in ONE horizontal row, left to right","ladders, each a tall straight ladder standing upright on the bench with two rails and about six rungs (the pattern is on the rails)"),
'antenna':(BENCH2,"exactly six, in ONE horizontal row, left to right","radio antennas, each a tall slim straight pole standing upright on a small round base with two short horizontal crossbars near the top (like a TV aerial); the colour and pattern cover the whole antenna"),
'corridor':(TOP,"exactly six, side by side as six parallel vertical strips pointing up the picture","toy corridors, each a long narrow straight toy hallway seen from above with a floor strip and two low straight side walls, open top, no doors (the colour and pattern cover the floor and walls)"),
'pipe':(TOP,"exactly six, side by side as six parallel vertical strips pointing up the picture","pipes, each a long straight thick glossy pipe lying on the table with a wide flange ring at both ends (the colour and pattern cover the pipe)"),
}
SET={251:('mast',"a small coral island with white sand and turquoise water all around"),
252:('train',"a polar research base with red huts and a tall radio mast on white ice under a pale sky"),
253:('river',"a rocky canyon rim with layered red cliffs and a river far below"),
254:('rope',"a wooden boardwalk over still water among mangrove trees with tangled roots"),
255:('ladder',"tall white offshore wind turbines standing in a calm sea under a wide sky"),
256:('antenna',"ancient stone ruins with broken columns and arches on a sunny hill"),
258:('corridor',"a large limestone cave with stalactites, lit by soft lamps"),
259:('pipe',"green tea terraces on steep hills with mist in the valleys")}
def scene(q):
    k,s=SET[q]; cam,lay,obj=KIND[k]; items="; ".join(f"a {PAT[c]} one" for c in ORDER)
    on = "on the clean flat wooden table (nothing else on it)" if cam==TOP else "on the clean flat wooden bench (nothing else on it)"
    return PRE+cam+f"SCENE: {s}, softly blurred behind (no people). {on} {lay}: six {obj}: {items}. Six different colours and patterns, all otherwise identical, same length. Objects LARGE, each rests visibly on the surface with a contact shadow, the row fills most of the picture with a margin.\n"+POST
if __name__=='__main__': print(scene(int(sys.argv[1])))
