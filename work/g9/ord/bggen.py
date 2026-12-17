import sys; sys.path.insert(0,'work/g9/ord')
import gen
def prompt(k):
    s=gen.SET[k][0] if k!='WE' else "a sunny stone harbour with two sandstone towers and a calm blue sea"
    return f"""Use the reference only for rendering style and lighting; do NOT copy any layout. Pixar-like 3D animated film still, warm sunny light, bright saturated colours.
CAMERA: raised camera looking straight out over a very WIDE open calm sea toward a small harbour entrance at the top centre, perfectly symmetrical.
SCENE: {s}, softly blurred, all in the top third of the picture. At the top centre a small harbour entrance: two stone towers (no flags, no writing) with a narrow opening between them. The whole lower two thirds of the picture is plain, empty, calm open water spreading wide to both left and right edges.
STRICT: NO buoys, NO ships, NO boats, NO objects floating on the water, NO people, NO characters, NO robots, no text/letters/numbers, no flags, no landmarks. The water is completely empty and clean."""
if __name__=='__main__': print(prompt(sys.argv[1]))
