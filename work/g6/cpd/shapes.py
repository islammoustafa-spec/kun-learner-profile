# polyomino definitions (cells) + solver
def norm(c):
    mx=min(x for x,y in c);my=min(y for x,y in c); return sorted((x-mx,y-my) for x,y in c)
def rot(c): return norm([(-y,x) for x,y in c])
def flip(c): return norm([(-x,y) for x,y in c])
def orients(c,flips):
    s=set();c=norm(c)
    for f in ([c,flip(c)] if flips else [c]):
        for _ in range(4): f=rot(f); s.add(tuple(f))
    return [list(o) for o in s]
P=[(0,0),(1,0),(0,1),(1,1),(0,2)]
V=[(0,0),(0,1),(0,2),(1,2),(2,2)]
LL=[(0,0),(0,1),(0,2),(0,3),(1,3)]   # long L
I5=[(0,i) for i in range(5)]
U=[(0,0),(2,0),(0,1),(1,1),(2,1)]
T5=[(0,0),(1,0),(2,0),(1,1),(1,2)]
N=[(0,0),(0,1),(1,1),(1,2),(1,3)]
Y=[(0,0),(0,1),(0,2),(0,3),(1,1)]
L4=[(0,0),(0,1),(0,2),(1,2)]
J4=[(1,0),(1,1),(1,2),(0,2)]
T4=[(0,0),(1,0),(2,0),(1,1)]
S4=[(1,0),(2,0),(0,1),(1,1)]
Z4=[(0,0),(1,0),(1,1),(2,1)]
O4=[(0,0),(1,0),(0,1),(1,1)]
I2=[(0,0),(0,1)]
def solve(W,H,pieces,flips,find_all=False):
    n=sum(len(p) for p in pieces)
    if n!=W*H: return None
    grid={}
    def rec(used,filled):
        # first empty cell
        for y in range(H):
            for x in range(W):
                if (x,y) not in filled: break
            else: continue
            break
        else: return {}
        for i,p in enumerate(pieces):
            if i in used: continue
            for o in orients(p,flips):
                # anchor: first cell of o (sorted by x then y) -> need min by (y,x)
                oo=sorted(o,key=lambda c:(c[1],c[0])); ax,ay=oo[0]
                cs=[(x+cx-ax,y+cy-ay) for cx,cy in o]
                if all(0<=a<W and 0<=b<H and (a,b) not in filled for a,b in cs):
                    r=rec(used|{i},filled|set(cs))
                    if r is not None:
                        r=dict(r); r[i]=cs; return r
        return None
    return rec(frozenset(),frozenset())
if __name__=='__main__':
    R=lambda w,h:(w,h)
    T={'P':P,'V':V,'L':LL,'I':I5,'U':U,'T':T5,'N':N,'Y':Y,'l':L4,'t':T4,'s':S4,'z':Z4,'o':O4,'i':I2}
    tests={
    1:((5,2),['PP','P','PL','PT']),2:((3,3),['Pt','Vl','Po','Pl']),
    4:((5,3),['NYL','VPL','UPL','VP']),5:((4,4),['szlJ'.replace('J','l'),'llTT'.replace('T','t'),'szl','szlt']),
    7:((5,4),['YYLL','VPL','VPLI','UPLI']),8:((5,5),['PPLLU','PPLLI','VVPPI','PPLL']),
    9:((6,4),['lllloo','llllo','lllloT'.replace('T','t'),'ttssoo']),
    }
    tests[5]=((4,4),['szll','llt'+'t','szl','szlt'])
    for k,((w,h),opts) in tests.items():
        for ch,o in zip('abcd',opts):
            ps=[T[c] for c in o]
            print(k,ch,o,'rot:',bool(solve(w,h,ps,False)),'flip:',bool(solve(w,h,ps,True)))
