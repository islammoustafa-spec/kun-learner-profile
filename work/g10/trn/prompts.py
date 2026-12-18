import sys
sys.path.insert(0,'work/g9/trn')
from prompts import PRE,POST as POST0
POST=POST0.replace(", NO toys","")
from prompts import PAT,ORDER,BENCH,TOP,SHELF,POS
BENCH2="CAMERA: flat, straight-on FRONT ELEVATION view at item height, facing a long low smooth wooden bench head-on; top edge perfectly horizontal, no perspective convergence. The row spans about 85% of the picture width.\n"
KIND={
'boat':(BENCH2,"exactly six, in ONE horizontal row, left to right","toy boats seen from the side, each a long glossy hull with pointed bow and a small cabin and one small mast, resting on a small wooden cradle stand on the bench (the colour and pattern cover the hull and cabin)"),
'statue':(BENCH2,"exactly six, in ONE horizontal row, left to right","friendly chess-pawn-shaped statues, each with a round ball head clearly separated by a small flat collar ring from a smooth cone-shaped body that tapers upward and is widest at the bottom, standing on a low wide round plinth (NOT a person, no face, no hands; the colour and pattern cover the whole statue)"),
'scarf':(TOP,"exactly six, side by side as six parallel vertical strips pointing up the picture","scarves, each a long narrow straight flat scarf lying on the table with short fringe at both ends (the colour and pattern cover the scarf)"),
'snake':(TOP,"exactly six, side by side as six parallel vertical strips pointing up the picture","toy snakes, each a long thick straight friendly toy snake lying on the table with a rounded head with two small eyes and a tiny tail (body only very gently wavy, the colour and pattern cover the body)"),
'belt':(TOP,"exactly six, side by side as six parallel vertical strips pointing up the picture","belts, each a long narrow straight leather belt lying flat on the table with a small silver buckle at one end and a row of small holes (the colour and pattern cover the belt)"),
'bus':(BENCH2,"exactly six, in ONE horizontal row, left to right","toy buses seen from the side, each a long boxy city bus with a row of windows and two wheels visible (the colour and pattern cover the body)"),
'cactus':(BENCH2,"exactly six, in ONE horizontal row, left to right","cacti, each a tall smooth rounded cactus with two short arms, standing in a small plain brown pot (the colour and pattern cover the cactus)"),
'pencil':(BENCH2,"exactly six, in ONE horizontal row, left to right","big pencils, each a tall straight chunky pencil standing upright on a small round base with a sharpened cone tip"),
'rug':(TOP,"exactly six, side by side as six parallel vertical strips pointing up the picture","rugs, each a long narrow straight rectangular rug lying flat on the table with short fringe at both short ends (the colour and pattern cover the rug)"),
'hose':(TOP,"exactly six, side by side as six parallel vertical strips pointing up the picture","garden hoses, each a long straight thick hose lying on the table with a small brass nozzle at one end (the colour and pattern cover the hose)")}
SET={251:('boat',"large white dish telescopes on a flat desert plain at dusk"),
252:('statue',"a large limestone cave with stalactites, lit by soft lamps"),
253:('scarf',"green tea terraces on steep hills with mist in the valleys"),
254:('snake',"a camp of tents on a river delta with reeds and winding channels of water"),
255:('belt',"a high mountain pass with a winding stone road and snowy peaks"),
256:('bus',"a small coral island with white sand and turquoise water all around"),
257:('cactus',"a polar research base with red huts and a tall radio mast on white ice under a pale sky"),
258:('pencil',"a rocky canyon rim with layered red cliffs and a river far below"),
259:('rug',"a wooden boardwalk over still water among mangrove trees"),
260:('hose',"tall white wind turbines standing in a calm sea under a wide sky")}
def scene(q):
    k,s=SET[q]; cam,lay,obj=KIND[k]; items="; ".join(f"a {PAT[c]} one" for c in ORDER)
    on = "on the clean flat wooden table (nothing else on it)" if cam==TOP else "on the clean flat wooden bench (nothing else on it)"
    return PRE+cam+f"SCENE: {s}, softly blurred behind (no people). {on} {lay}: six {obj}: {items}. Six different colours and patterns, all otherwise identical, same length. Objects LARGE, each rests visibly on the surface with a contact shadow.\n"+POST
OBJ={'boat':"a chubby toy boat seen from the side: long glossy hull with pointed bow, small cabin with windows and a funnel, one thin mast with a small white pennant, long side horizontal",
'statue':"a friendly chess-pawn-shaped statue: a round ball head, a small flat collar ring below it, a smooth cone-shaped body tapering upward and widest at the bottom, on a low wide round plinth; not a person, no face, no hands",
'scarf':"a long narrow straight flat scarf with short fringe at both ends, shown from above, vertical (long side up the picture)",
'snake':"a long thick straight friendly toy snake with rounded head and two small eyes, shown from above, vertical, body very gently wavy",
'belt':"a long narrow straight leather belt with a small silver buckle at one end and small holes, shown from above, vertical",
'bus':"a long boxy toy city bus seen from the side with a row of windows and two wheels, long side horizontal",
'cactus':"a tall smooth rounded cactus with two short arms in a small plain brown pot",
'pencil':"a tall straight chunky pencil standing upright on a small round base, sharpened cone tip pointing up",
'rug':"a long narrow straight rectangular rug with short fringe at both short ends, shown from above, vertical",
'hose':"a long straight thick garden hose with a small brass nozzle at one end, shown from above, vertical"}
def grid(kind):
    o=OBJ[kind]; parts="; ".join(f"{p}: {o}, {PAT[c]}" for p,c in zip(POS,ORDER))
    return ("A 3x2 grid (3 columns, 2 rows) of six separate squares on a flat plain light grey background (#F2F2F2). Each square has ONE object alone and centred, with a wide empty margin all around; the object fills only about 55% of its square and nothing touches the lines between squares. NO cards, plates, tiles, panels or frames behind the objects, no clouds, smoke or vignette, no text. All six objects are exactly the same shape and size, only colour and pattern differ. Glossy Pixar-like 3D look. "+parts+". NO people, NO children, NO characters.")
if __name__=='__main__':
    print(scene(int(sys.argv[1])) if sys.argv[1]!='g' else grid(sys.argv[2]))
