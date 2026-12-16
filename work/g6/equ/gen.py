import sys
HEAD="""Use the reference images ONLY for rendering style, lighting and colour palette; do NOT copy their camera angle, characters or layout. NEVER copy any robot or character from the references; no robots, no characters. Pixar-like 3D animated film still, warm sunny light, bright saturated colours, Gulf feeling.
CAMERA: flat, straight-on FRONT view, the whole scale centred with wide margins, nothing cut off, no perspective convergence.
SCENE: {setting}, softly blurred behind. On a clean flat wooden table in the centre stands ONE classic level two-pan balance scale (a central post with a horizontal beam and two hanging round pans), the beam DEAD horizontal (zero tilt, both beam ends at exactly the same height) and both pans at exactly the same height, perfectly balanced. """
TAIL="\nNothing else on the table. STRICT: NO arrows, NO dashed outlines, no glowing marks anywhere; NO people, NO children, NO characters, NO toys; no text, letters, numbers, digits, symbols or marks anywhere (plain unmarked weights); no hands; no robots; no landmarks, no flags; no other scales or extra copies of the items."
CR="plain wooden crates of identical size"
S={
"001":("An old striped lighthouse on a grassy cliff above a calm sea","crate_barrel"),
"002":("An archaeology dig site with string grids over the sand, soft brushes and old pottery pieces","crate_barrel"),
"003":("A small domed observatory on a green hill under a clear evening sky","jars4"),
"004":("A camp of orange tents beside a wide white glacier under a blue sky","jars6"),
"005":("A river bank with rafts, paddles and life jackets lined up beside fast water",(3,1)),
"006":("A safari camp with canvas tents and acacia trees on a wide grassland",(5,2)),
"007":("A wide field with colourful hot-air balloons resting on the grass at sunrise",(4,1)),
"008":("A desert oasis with palm trees around a small blue pool and sand dunes behind",(6,2)),
"009":("A mountain cable car station with a red cabin on its cable and snowy peaks behind",(5,2)),
"APP1":("The deck of a small research boat over a clear blue sea, with coral seen under the water",(3,1)),
"WE":("A friendly explorer base camp workshop with tools on the wall",(3,1)),
}
W={"001":"","002":""}
k=sys.argv[1];s,t=S[k]
words={1:"one",2:"two",3:"three",4:"four",5:"five",6:"six"}
if t=="crate_barrel":
    body="Left pan: exactly two plain wooden crates standing side by side in ONE row on the pan, NOTHING stacked, no crate on top of another (same size). Right pan: exactly one plain wooden crate (same size as the others) on the left of the pan and one sealed wooden barrel with metal hoops (no marks) on the right of the pan, side by side, not stacked."
elif isinstance(t,str) and t.startswith("jars"):
    n=4 if t=="jars4" else 6
    body=f"Left pan: exactly {words[n]} sealed glass-and-cork jars that look exactly the same (filled with golden honey, tightly closed) standing in a neat group, plus exactly one small dark iron weight block. Right pan: exactly one big dark iron weight block (clearly larger than the small one), nothing else."
else:
    a,b=t
    body=f"Left pan: exactly {words[a]} closed cloth bags that look exactly the same (beige sacks tied at the top with a string, same size) and exactly one small dark iron weight block. Right pan: exactly {words[b]} of the same closed beige tied cloth bag{'s' if b>1 else ''} and exactly one larger dark iron weight block. Within each pan the items stand side by side in ONE row at the front (bags first, the weight block at the end of the row), NOTHING stacked, nothing behind anything, every bag clearly countable. Count carefully."
    if k=="WE":
        body=f"Left pan: exactly three closed beige tied cloth bags that look exactly the same and exactly one small dark iron weight block. Right pan: exactly one of the same closed beige tied cloth bag and exactly one larger dark iron weight block. Above the left pan and above the right pan a curved glowing yellow 3D arrow points upward (one bag lifted off each side). In front of the scale on the table, to the right, stands ONE single beige cloth bag of the same kind but open at the top showing golden grain, nothing else."
tl=TAIL.replace("Nothing else on the table.","Nothing else on the table except what is stated.") if k=="WE" else TAIL
print(HEAD.format(setting=s)+body+tl)
