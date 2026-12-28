"""Drawing blocks for scenes.py:  from blocks import *
Canvas 1920x1080. Draw between x 90-1830 and y 200-900. Colors by name: blue green pink gray orange red yellow purple.
Every block takes t, the second when it fades in. Get t from cue(), which finds the moment a word is spoken."""
from extra import *
import kit
P={k:v[:2] for k,v in PAIR.items()}; TX={k:v[2] for k,v in PAIR.items()}
BL,GN,PK,GY,OR,RD,YL,PU=(PAIR[k][1] for k in('blue','green','pink','gray','orange','red','yellow','purple'))
def cue(i,word,nth=1):
    "second at which `word` is spoken in line i of this scene (0 = first line). Copy it from the caption. It takes the first match (nth=2 for the second), also inside a longer word. Estimated from the position in the line, so up to a few tenths of a second off."
    sid,L,b,D=kit.CUR; c=L[i][0]; p=-1
    for _ in range(nth):
        p=c.lower().find(word.lower(),p+1)
        if p<0:
            m=f'{sid}: cue({i},{word!r}): this word is not in line {i}: "{c}"'
            if hasattr(kit,'CUE_ERR'): m in kit.CUE_ERR or kit.CUE_ERR.append(m); return b[i]
            raise SystemExit(m)
    g=D.get(f'{sid}_{i}#')
    if g:   # the line has pause marks: count from the start of its own group
        import say; o=[0]+say.MARKS[c]+[len(c)+1]; j=max(k for k in range(len(g)) if o[k]<=p); s,e=g[j]; return b[i]+max(0,s+(e-s)*(p-o[j])/(o[j+1]-1-o[j])-.12)
    d=D.get(f'{sid}_{i}',len(c)/16.5); return b[i]+max(0,d*p/len(c)-.12)
def fit(s,w,sz,b=2,lo=24):
    while sz>lo and kit.tw(s,sz,b)>w: sz-=1
    return sz
def lines_of(s,w,sz,b=2):
    if '\n' in s: return s.split('\n')
    if kit.tw(s,sz,b)<=w or ' ' not in s: return [s]
    q=s.split(); k=min(range(1,len(q)),key=lambda k:abs(kit.tw(' '.join(q[:k]),sz,b)-kit.tw(' '.join(q[k:]),sz,b))); return [' '.join(q[:k]),' '.join(q[k:])]
def bx(x,y,w,h,s,c='gray',sz=40,sub=None,t=None):
    "box with a label (and a smaller second line). The text wraps and shrinks to fit, so it can't spill out."
    c=P[c] if isinstance(c,str) else c
    def go():
        box(x,y,w,h,c[0],c[1],3,12); m=w-44
        z=sz if kit.tw(s,sz,2)<=m or h<sz*2.6+(30 if sub else 0) else sz; L=lines_of(s,m,z) if h>=z*2.5+(z if sub else 0) else [s]; z=min(fit(l,m,z) for l in L)
        S=lines_of(sub,m,max(24,int(z*.72)),0) if sub and h>=z*1.3*len(L)+max(24,z*.72)*2.6 else [sub] if sub else []; q=min([fit(l,m,max(24,int(z*.72)),0) for l in S] or [0])
        H=len(L)*z*1.22+(len(S)*q*1.3+6 if S else 0); yy=y+h/2-H/2+z*.93
        for l in L: text(x+w/2,yy,l,z,INK,1,an='c'); yy+=z*1.22
        yy+=6-z*.93+q*.8
        for l in S: text(x+w/2,yy,l,q,INK,an='c'); yy+=q*1.3
    if t is None: go()
    else:
        with al(ez(t)): go()
# from extra.py: pulse([p,q,...],t0,t1,color) is one dot that travels along a line, for example around a loop
def label(x,y,s,t,c=INK,sz=36,an='c',w=1700):
    "free text, y is the baseline. an: c centered on x, l starts at x, r ends at x"
    with al(ez(t)): text(x,y,s,fit(s,w,sz,1),TX.get(c,c),1,an=an)
def arrow(p,q,t,c=INK,lw=5):
    "arrow from point p to point q, drawn over half a second"
    line([p,q],c,lw,ez(t,.5),True)
def path(pts,t,c=INK,lw=5,head=True):
    "a line through several points, drawn over 0.9 s. head=False leaves out the arrowhead"
    line(pts,c,lw,ez(t,.9),head)
def strike(x,y,w,h,t):
    "crosses a box out"
    line([(x+30,y+h-16),(x+w-30,y+16)],RD,7,ez(t,.4),False)
def flow(items,y=380,h=230,x=90,W=1740,gap=110,back=None):
    "boxes in a row with arrows between them. items: (title, small line or None, color, t). back=t draws a loop from the last box to the first."
    n=len(items); w=(W-gap*(n-1))/n
    for i,(a,s,c,t) in enumerate(items):
        if i: arrow((x+i*(w+gap)-gap+12,y+h/2),(x+i*(w+gap)-12,y+h/2),t-.1)
        bx(x+i*(w+gap),y,w,h,a,c,46 if n<4 else 38,s,t)
    if back is not None: path([(x+W-w/2,y+h+10),(x+W-w/2,y+h+90),(x+w/2,y+h+90),(x+w/2,y+h+12)],back)
def two(left,right,y=220,h=620):
    "two panels side by side. each: (title, color, t). Returns [(x,y,w,h) of the free area inside each] for your own drawing."
    R=[]
    for i,(a,c,t) in enumerate((left,right)):
        X=90+i*890
        with al(ez(t)): box(X,y,850,h,NEU,P[c][1],3,16); text(X+425,y+70,a,fit(a,780,42,1),TX[c],1,an='c')
        R.append((X+50,y+110,750,h-150))
    return R
def tiles(n,cols,x,y,w,h,c,t,word=None,gap=16,every=.08,lit=None,dim='gray'):
    "n equal tiles in a grid that appear one after another. lit: indexes shown in color c, all others gray."
    every=min(every,1.6/n) if n>30 else every
    cw=(w-gap*(cols-1))/cols; rows=-(-n//cols); ch=(h-gap*(rows-1))/rows
    for i in range(n):
        k=c if lit is None or i in lit else dim
        with al(ez(t+i*every)):
            X,Y=x+(i%cols)*(cw+gap),y+(i//cols)*(ch+gap)
            if word: bx(X,Y,cw,ch,word,k,32)
            else: box(X,Y,cw,ch,P[k][1],None,0,min(8,cw/4))
def timeline(items,y=430):
    "items: (when, word, color, t)"
    n=len(items); s=1740/n; line([(90+s/2,y),(1830-s/2,y)],LINE,6,ez(items[0][3]-.2,1))
    for i,(a,w,c,t) in enumerate(items):
        X=90+s*(i+.5)
        with al(ez(t)): dot(X,y,18,P[c][1]); text(X,y-46,a,42,INK,1,an='c')
        bx(X-s/2+16,y+50,s-32,130,w,c,38,None,t)
def closing(word,sub,link,t,c='orange',t2=None):
    "last scene: the idea in a few big words, then where to read the paper"
    with al(ez(t)): box(90,300,1740,300,NEU,P[c][1],3,16); text(960,455,word,fit(word,1640,92,1),TX[c],1,an='c'); text(960,540,sub,fit(sub,1640,38),INK,2,an='c')
    with al(ez(t2 if t2 is not None else t+1)): text(960,720,'Read the paper',40,TEAL,1,an='c'); text(960,785,link,36,INK,2,an='c')
# ---------- pictures: use these before reaching for boxes with words in them
import random
def until(t): return al(1-ez(t-.35,.3))
until.__doc__="with until(b[1]): ...   draws something that fades out just before second t. Use it to swap pictures between two lines."
def page(x,y,w,h,t,c='gray',n=4,seed=0):
    "a sheet of text"
    r=random.Random(seed); g=h/(n+1)
    with al(ez(t,.3)):
        box(x,y,w,h,P[c][0],P[c][1],3,8)
        for i in range(n): box(x+w*.15,y+g*(i+.75),w*.7*r.uniform(.55,1),max(5,g*.28),P[c][1],None,0,3)
def pages(x,y,W,h,n,t,every=.25,c='gray'):
    "a row of n sheets that keeps growing, one after another. Done at t+n*every. Returns the center x of each sheet."
    w=W/n
    for i in range(n): page(x+i*w+6,y,w-12,h,t+i*every,c,seed=i)
    return [x+(i+.5)*w for i in range(n)]
def pile(x,y,w,h,n,t,every=.2,c='gray'):
    "a pile of sheets that grows up and to the right. Done at t+n*every"
    for i in range(n): page(x+i*14,y-i*14,w,h,t+i*every,c,seed=i)
def notebook(x,y,w,h,t,c='blue',rewrite=0,seed=3):
    "a notebook. rewrite=n rewrites its lines n times: new notes, same size. Done at t+0.7*n+0.6"
    r=random.Random(seed); n=5; g=(h-w*.12)/(n+.4)
    with al(ez(t,.3)):
        box(x,y,w,h,P[c][0],P[c][1],4,14)
        for i in range(6): box(x-w*.05,y+h*(i+.6)/6.4,w*.12,h*.03,P[c][1],None,0,4)
        for i in range(n):
            v=r.uniform(.5,1)
            for k in range(rewrite): v=lerp(v,random.Random(i*31+k+seed).uniform(.3,1),ez(t+.6+k*.7,.35))
            box(x+w*.17,y+w*.14+g*i,w*.68*v,g*.36,P[c][1],None,0,5)
def person(cx,cy,r,t,c='orange',name=None):
    "a person: a teacher, an expert, a user. r is the size of the head"
    with al(ez(t,.3)):
        dot(cx,cy-r*.75,r,P[c][1]); box(cx-r*1.7,cy+r*.55,r*3.4,r*1.45,P[c][1],None,0,r*.7)
        if name: text(cx,cy+r*2+44,name,fit(name,max(200,r*6),34,1),TX[c],1,an='c')
def codecard(x,y,w,h,t,c='orange',bad=None):
    "a sheet of code being typed, done at t+0.8. bad = number of the line that is still wrong (0 to 4), shown in red"
    with al(ez(t,.3)): box(x,y,w,h,P[c][0],P[c][1],3,14)
    g=h/6
    for i,(ind,q) in enumerate([(0,.6),(1,.7),(1,.45),(2,.5),(1,.62)]): box(x+w*(.08+.07*ind),y+g*(i+.7),w*.7*q*ez(t+.15+i*.1,.2),g*.5,RD if i==bad else P[c][1],None,0,6)
def lock(cx,cy,t,c='gray',open_=False,k=1.0):
    "a padlock, closed or open. k scales it"
    X=cx+(58*k if open_ else 0)
    with al(ez(t,.3)): line([(X-32*k,cy-4*k),(X-32*k,cy-48*k),(X-20*k,cy-66*k),(X+20*k,cy-66*k),(X+32*k,cy-48*k),(X+32*k,cy-(34*k if open_ else 4*k))],P[c][1],13*k); box(cx-50*k,cy-8*k,100*k,82*k,P[c][1],None,0,14*k)
def stream(p,q,t,n=6,every=.45,c='orange',r=14):
    "n dots that travel from p to q one after another: knowledge, data or words flowing. Done at t+n*every+0.9"
    line([p,q],LINE,6,ez(t-.2,.4),True)
    for i in range(n):
        u=ez(t+i*every,.9)
        if 0<u<1: dot(lerp(p[0],q[0],u),lerp(p[1],q[1],u),r,P[c][1])
def awake(n,cols,x,y,w,h,t,lit_t,k,c='green',rounds=1,every=1.2):
    "n small tiles appear at t, together within a second. At lit_t, k of them light up. rounds>1 lights a different set each `every` seconds, to show that each word wakes others. Done at lit_t+rounds*every."
    s=w/cols; rows=-(-n//cols); u=min(s,h/rows); q=ez(t,1.0); R=random.Random(7); S_=[set(R.sample(range(n),k)) for _ in range(rounds)]
    A=[ez(lit_t+i*every,.25)*(1 if i==rounds-1 else 1-ez(lit_t+(i+1)*every-.1,.2)) for i in range(rounds)]; ox=x+(w-u*cols)/2; low=mix(P[c][0],P[c][1],.2)
    for i in range(n):
        a=max(0,min(1,q*(cols+1)-(i%cols)))
        if a<=0: continue
        X,Y=ox+(i%cols)*u,y+(i//cols)*u
        with al(a): box(X+u*.07,Y+u*.07,u*.86,u*.86,low,None,0,u*.16)
        for m in range(rounds):
            if i in S_[m] and A[m]>0:
                with al(A[m]): box(X-u*.08,Y-u*.08,u*1.16,u*1.16,TX[c],None,0,u*.2)
def progress(x,y,w,t,t1,c='purple',left=None,right=None):
    "a bar that fills from second t to second t1: a long job, time passing"
    with al(ez(t)): box(x,y,w,34,LINE,None,0,17)
    box(x,y,w*ez(t,max(.2,t1-t)),34,P[c][1],None,0,17)
    if left: label(x,y+84,left,t,sz=36,an='l')
    if right: label(x+w,y+84,right,t1-.3,c,40,'r')
def recolor(x,y,w,h,s,c0,c1,t0,t,sz=40,sub=None):
    "a box in color c0 from t0 that turns to c1 at second t: something is chosen, finished or fails"
    bx(x,y,w,h,s,c0,sz,sub,t0); bx(x,y,w,h,s,c1,sz,sub,t)
def chip(x,y,w,h,t,t1=None,c='purple',cols=8):
    "a computer chip. With t1 it fills with parts from t to t1"
    with al(ez(t,.3)):
        for i in range(8):
            for X in (x-26,x+w+2): box(X,y+h*(i+.75)/9,24,h/22,P[c][1],None,0,3)
        box(x,y,w,h,P[c][0],P[c][1],5,16)
    q=ez(t+.2,max(.3,(t1 or t+1)-t-.2)); n=cols*cols; g=(w-50)/cols; k=(h-50)/cols
    for i in range(n):
        if q*n>i: box(x+25+(i%cols)*g+3,y+25+(i//cols)*k+3,g-6,k-6,P[c][1] if (i*7)%5 else TX[c],None,0,4)
