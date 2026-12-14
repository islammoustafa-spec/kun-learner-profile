import json,sys
S={
'001':("inside a space station with a round window showing Earth and stars","4","round, square, diamond, triangle"),
'002':("a rocket launch hall with a white rocket seen through a tall window","4",""),
'003':("a building site with a crane, stacked bricks and safety cones softly blurred in the background","4",""),
'004':("the deck of a cargo ship, with the sea and a port crane behind","4",""),
'005':("a volcano observatory with a big window showing a distant mountain with a thin line of smoke","4",""),
'006':("inside a small yellow submarine with a round window showing fish","4",""),
'007':("a bright farm laboratory with plant pots and seed jars on shelves","3",""),
'008':("a modern desert weather station with solar panels and sand dunes far behind","3",""),
'009':("a wooden mountain hut with snowy peaks seen through the window","3",""),
'APP1':("a bright museum display hall with stone columns and glass cases in the background","3",""),
}
B={'round':'a red car with a big flat round yellow disc badge on its roof and front','square':'a blue car with a big flat square white badge on its roof and front','diamond':'a green car with a big flat diamond-shaped (rhombus) white badge on its roof and front','triangle':'an orange car with a big flat triangle-shaped white badge on its roof and front'}
def prompt(i):
    s,n,_=S[i]
    shapes=['round','square','diamond','triangle'] if n=='4' else {'007':['round','square','triangle'],'008':['square','triangle','round'],'009':['diamond','round','square'],'APP1':['triangle','diamond','square']}[i]
    cars='; '.join(B[x] for x in shapes)
    return f"""Use the reference images ONLY for rendering style, lighting and polish; do NOT copy their camera angle, benches, blocks or layout. NEVER copy any robot or character from the references. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.
CAMERA: slightly raised view looking straight along a long straight race track that runs from the bottom edge of the picture up to the far top, perfectly centred, the track narrowing smoothly toward the top.
SCENE: {s}. A clean smooth grey race track with a white dashed centre line runs from the bottom up to a big black-and-white checkered finish arch at the top of the track (checker pattern only, no writing). Exactly {n} cute small robot toy cars, all exactly the same size, wait in a tidy line on a clean strip beside the track on the left side, parked in a mixed order (not sorted), all facing the track: {cars}. Each car is a chunky rounded Pixar toy car with big eyes-like headlights, different body colour, and its big simple badge shape clearly visible. The track itself is empty: no cars on it.
STRICT: exactly {n} cars in the whole picture, no other cars or copies, no text/letters/numbers/labels/signs, no people/children/hands, no national flags, no landmarks.
Nothing cut off."""
if __name__=='__main__': print(prompt(sys.argv[1]))
