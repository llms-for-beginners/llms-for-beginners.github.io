"""The two mazes of the paper, redrawn. The rounds are drawn from the rules in Section 2.3 and Appendix B.2."""
import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
import kit
WALL='#454C59'; OPEN='#1B1F27'; VIS='#6A4226'; PATH='#E2622F'; START='#4A9BE8'; GOAL='#3FAE6B'; OURS=PATH
kit.FIGPRE=''
G_=lambda:kit.G.T
STEP=[(1,0),(0,-1),(0,1),(-1,0)]   # down, left, right, up: the fixed order of the paper
class Maze:
    def __init__(s,rows,S,G,walls=True):
        s.rows=rows; s.S=S; s.G=G; s.n=len(rows); s.d={G:0}; q=[G]
        ok=lambda i,j: 0<=i<s.n and 0<=j<s.n and (not walls or rows[i][j]!='#')
        for c in q:
            for a,b in STEP:
                e=(c[0]+a,c[1]+b)
                if ok(*e) and e not in s.d: s.d[e]=s.d[c]+1; q.append(e)
        s.p={c:next(k for k,(a,b) in enumerate(STEP) if s.d.get((c[0]+a,c[1]+b))==v-1) for c,v in s.d.items() if v}
        s.path=[S]
        while s.path[-1]!=G: a,b=STEP[s.p[s.path[-1]]]; s.path.append((s.path[-1][0]+a,s.path[-1][1]+b))
        s.D=len(s.path)-1; s.end=2*s.D
F5=Maze(['.#...','....#','.....','#..#.','.#...'],(4,4),(2,2))
_R=['#################','#...#.......#...#','###.#.#.###.#.###','#.#.#.#.#...#...#','#.#.###.#.#####.#','#.#.....#.#.....#','#.###.##..###.#.#','#...#.....#...#.#','#.#.#.##.##.###.#','#.#...#.....#.#.#','#.#######.###.#.#','#.......#.......#','#######.#.#.#####','#...#...#.#...#.#','#.#.#.###.###.#.#','#.#.............#','#################']
F14=Maze(_R,(15,12),(4,1)); F14W=Maze(_R,(15,12),(4,1),False)
def maze(M,x,y,c,t=0,arrows=False,num=None,path=True,wave=True,cross=False):
    "maze M after t rounds. x,y = top left, c = cell size"
    if kit.G.probe: return
    g=2 if M.n<10 else 0
    on={p for i,p in enumerate(M.path) if path and (i==0 or i==M.D or t>=M.D+1+i)}
    X_=[]
    for i in range(M.n):
        for j in range(M.n):
            k=(i,j); X,Y=x+j*c,y+i*c; w=M.rows[i][j]=='#'; o=k in on and k not in(M.S,M.G); v=wave and M.d.get(k,99)<=t
            f=PATH if o else WALL if w else VIS if v else OPEN
            box(X+g,Y+g,c-2*g+(0 if g else .6),c-2*g+(0 if g else .6),f,None,0,6 if g else 0)
            if k in(M.S,M.G): dot(X+c/2,Y+c/2,c*(.24 if g else .42),START if k==M.S else GOAL)
            elif num and v and not w: text(X+c/2,Y+c*.64,str(num(M.d[k])),c*.42,INK,1,an='c')
            elif cross and o and w: X_.append((X,Y))
            elif arrows and v and k in M.p: a,b=STEP[M.p[k]]; q=c*.24; line([(X+c/2-b*q,Y+c/2-a*q),(X+c/2+b*q,Y+c/2+a*q)],INK,max(2,c*.05),1,True)
    for X,Y in X_: box(X-3,Y-3,c+6,c+6,None,TX['yellow'],6,4)
def cell(M,x,y,c,k,col,t,lw=6,off=None):
    "a frame around cell k"
    with al(ez(t)*(1 if off is None else 1-ez(off))): box(x+k[1]*c,y+k[0]*c,c,c,None,col,lw,8)
def walk(M,x,y,c,cells): return [(x+(j+.5)*c,y+(i+.5)*c) for i,j in cells]
def legend(x,y,items,t,sz=30,down=0):
    for k,(n,c) in enumerate(items):
        with al(ez(t+k*.15)):
            if c in(START,GOAL): dot(x+13,y-10,13,c)
            else: box(x,y-24,26,26,c,None,0,5)
            text(x+42,y,n,sz,INK,2)
        if down: y+=down
        else: x+=42+tw(n,sz,2)+46
def runs(L,t0,d,n=9,gap=.6,c=INK,r=14):
    "dots that travel along L one after another, until the scene is over"
    sid,ls,b,D=kit.CUR; e=b[-1]+D.get(f'{sid}_{len(ls)-1}',len(ls[-1][0])/16.5)+.3
    for i in range(n):
        s=t0+i*(d+gap)
        if s+d<=e: pulse(L,s,s+d,c,r)
