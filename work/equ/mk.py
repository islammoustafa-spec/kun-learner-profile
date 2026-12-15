import sys,json
H="Use the reference images ONLY for rendering style and lighting; do NOT copy their camera angle, characters or layout. NEVER copy any robot or character from the references; no robots, no characters. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.\nCAMERA: flat, straight-on front view, scale centred, nothing cut off.\n"
S="SCENE: {s} softly blurred behind. On a clean flat table in the centre stands one classic level two-pan balance scale, beam perfectly horizontal, both pans at exactly the same height, perfectly balanced. Left pan: one big heavy brass weight. Right pan: one smaller brass weight and one closed tied cloth bag (sealed, you cannot see inside). Nothing else on the table.\n"
T="STRICT: no other scales or copies, no text, letters, numbers or labels anywhere, no people/children/hands, no landmarks/flags."
sc={
'q133':"A bright farm laboratory with plant pots and seed jars on shelves,",
'q134':"A harbour pier with boats resting on calm water,",
'q135':"The deck of a cargo ship, with the sea and a port crane,",
'q136':"A modern desert weather station with solar panels and sand dunes far,",
'q137':"A clean bright vet clinic with an empty pet basket by the wall,",
'q138':"Inside a space station, with a round window showing Earth and stars,",
'q139':"A wooden mountain hut with snowy peaks seen through the window,",
'q140':"Inside a small yellow submarine, with a round window showing fish,",
'q141':"A rocket launch hall with a white rocket seen through a tall window,",
'q142':"A volcano observatory with a big window showing a distant mountain with a thin line of smoke,",
}
for k,v in sc.items(): open(f'work/equ/{k}.txt','w').write(H+S.format(s=v)+T)
