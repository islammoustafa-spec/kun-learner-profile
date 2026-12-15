import sys
W={'001':'a bright farm laboratory with plant pots and seed jars on shelves',
'002':'inside a space station with a round window showing Earth and stars',
'003':'a rocket launch hall with a white rocket seen through a tall window',
'004':'inside a small yellow submarine with a round window showing fish',
'005':'a volcano observatory with a big window showing a distant mountain with a thin line of smoke',
'006':'a harbour pier with boats resting on calm water',
'007':'the deck of a cargo ship with the sea and a port crane behind',
'008':'a modern desert weather station with solar panels and sand dunes far behind',
'009':'a wooden mountain hut with snowy peaks seen through the window',
'APP1':'an ice cave with blue walls, lit evenly by lamps on the wall',
'WE':'a bright farm laboratory with plant pots and seed jars on shelves'}
# (in,out,mult) lanes
L={'001':[(1,2),(3,6),(2,None)],'002':[(2,4),(4,8),(3,None)],'003':[(1,2),(2,4),(5,None)],'004':[(1,2),(2,4),(3,None)],
'005':[(2,4),(3,6),(4,None)],'006':[(3,6),(1,2),(2,None)],'007':[(1,3),(2,6),(3,None)],'008':[(2,6),(3,9),(4,None)],
'009':[(2,4),(5,10),(6,None)],'APP1':[(1,2),(4,8),(2,None)],'WE':[(1,2),(3,6),(2,4)]}
def lane(i,n,o,k):
    s=f"Lane {i}: top card has exactly {n} round yellow-orange 3D dot{'s' if n>1 else ''} in ONE single row"
    if o is None: return s+f"; bottom tray is EMPTY with a bold clearly visible white dashed rounded outline (no card, no dots)."
    g=o//n
    return s+f"; bottom card has exactly {o} dots arranged as exactly {g} rows of {n} dots each (a {g}x{n} grid)."
def prompt(k):
    lanes=" ".join(lane(i+1,n,o,k) for i,(n,o) in enumerate(L[k]))
    we=k=='WE'
    gold=" The third lane (its card and dots) is framed by a soft gold glow (#FFBE1E)." if we else ""
    return f"""Use the reference images ONLY for rendering style, lighting and colour palette; do NOT copy their camera angle, characters or layout. NEVER copy any robot or character from the references; no robots, no characters. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.
CAMERA: flat, straight-on FRONT view at machine height, no perspective convergence.
SCENE: {W[k]}, softly blurred behind. In the centre front stands one friendly chunky toy-like machine with THREE identical vertical lanes side by side, in indigo (#3c326a) and yellow (#fed561). In each lane a white rounded card sits in the top tray, a thick yellow downward arrow is in the middle below it, and a white card sits in the bottom tray. Dots are the ONLY marks on the cards. {lanes}{gold} Count the dots exactly, dots clearly separated, same size, neatly aligned.
START: a small glowing yellow 3D arrow just above the first (left) lane, pointing down.
Machine centred with margins, nothing cut off.
STRICT: no text, letters, numbers, digits, symbols on cards, screens or signs anywhere; no people, children or hands; no robots; no landmarks, no flags."""
print(prompt(sys.argv[1]))
