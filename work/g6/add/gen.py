import sys
HEAD="""Use the reference images ONLY for rendering style, lighting and colour palette; do NOT copy their camera angle, characters or layout. NEVER copy any robot or character from the references; no robots, no characters. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.
CAMERA: flat, straight-on FRONT view at machine height, no perspective convergence.
SCENE: {setting}, softly blurred behind. """
RADIO="On the left stands a chunky retro toy radio set seen from the front, in yellow (#fed561) with a big round knob-dial with a plain pointer mark and a plain speaker grille (no numbers, no letters, no writing on the dial). "
M3="On the right of the radio stands one friendly chunky toy-like machine with THREE identical vertical lanes side by side, in indigo (#3c326a) and yellow (#fed561). In each lane a plain BLANK white rounded card (completely empty, no marks) sits in the top tray, a thick downward arrow is below it in the middle, and a BLANK white card sits in the bottom tray. {end3}"
END3="In the third lane the bottom tray is EMPTY, with a bold clearly visible white dashed outline where the card would go."
WE3="In the third lane the bottom tray also holds a BLANK white card (all six trays hold a blank white card)."
M1="On the right of the radio stands one friendly chunky toy-like machine with ONE single vertical lane, in indigo (#3c326a) and yellow (#fed561). A plain BLANK white rounded card (completely empty, no marks) sits in the top tray, a thick downward arrow below it, and a BLANK white card sits in the bottom tray. A thick curved yellow arrow runs from the bottom tray around the side of the machine back up to the top tray (the card goes round again)."
S3="START: a small glowing yellow 3D arrow just above the first (left) lane's top card, pointing down."
S1="START: a small glowing yellow 3D arrow just above the top tray, pointing down."
TAIL="Radio and machine together centred with margins, nothing cut off.\nSTRICT: NO people, NO children, NO characters, NO toys; no text, letters, numbers, digits, symbols or marks on cards, dial, screens or signs anywhere; no hands; no robots; no landmarks, no flags."
S={
"001":("3","A rope walkway high between giant rainforest trees, with green leaves all around"),
"002":("3","An old striped lighthouse on a grassy cliff above a calm sea"),
"003":("3","An archaeology dig site with string grids over the sand, soft brushes and old pottery pieces"),
"004":("3","A small domed observatory on a green hill under a clear evening sky"),
"005":("3","A camp of orange tents beside a wide white glacier under a blue sky"),
"006":("3","A river bank with rafts, paddles and life jackets lined up beside fast water"),
"007":("3","A safari camp with canvas tents and acacia trees on a wide grassland"),
"008":("1","A wide field with colourful hot-air balloons resting on the grass at sunrise"),
"009":("1","A desert oasis with palm trees around a small blue pool and sand dunes behind"),
"APP1":("3","A mountain cable car station with a red cabin on its cable and snowy peaks behind"),
"WE":("3","A friendly explorer base camp workshop with tools on the wall"),
}
k=sys.argv[1];n,s=S[k]
if k=="WE": body=M3.format(end3=WE3)+"\n"+S3
elif n=="3": body=M3.format(end3=END3)+"\n"+S3
else: body=M1+"\n"+S1
print(HEAD.format(setting=s)+RADIO+body+"\n"+TAIL)
