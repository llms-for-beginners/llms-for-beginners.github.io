"""More ready pictures for full videos: from more import *  (includes blocks). Layer stacks, line charts, bars, formulas, cards."""
from blocks import *
def lin(t0,d):
    "steady movement from 0 to 1 between second t0 and t0+d"
    x=max(0,min(1,(kit.G.T-t0)/d)); kit.G.log.append(round(x,3)); return x
def color(name,fill,line_,txt): P[name]=(fill,line_); TX[name]=txt
def stack(x,y,w,n,t,h=36,g=10,lit=(),c='blue',c2='red',dash=0,every=.06):
    "n layers, layer 1 at the bottom, y = bottom edge. lit: indexes in color c2. dash: width given up at the right. Returns each layer's center y"
    C_=[]
    for i in range(n):
        Y=y-(i+1)*(h+g); C_.append(Y+h/2); k=P[c2 if i in lit else c]
        with al(ez(t+i*every,.3)):
            if dash: box(x+w-dash,Y,dash,h,None,k[1],2,5,[7,6])
            box(x,Y,w-dash,h,k[0],k[1],3,5)
    return C_
def loopback(x,y1,y0,t,c='red',s='×2',d=60,size=50):
    "loop arrow left of a stack, from the top of the loop (y1) back to its bottom (y0)"
    path([(x-10,y1),(x-d,y1),(x-d,y0),(x-14,y0)],t,P[c][1],8)
    if s: label(x-d-14,(y0+y1)/2+18,s,t+.3,c,size,'r',200)
def chart(x0,y0,x1,y1,xl,yl,t=.1,xt=None,yt=None):
    "axes. (x0,y0)=bottom left, (x1,y1)=top right in pixels. xt/yt: [(label, 0..1), ...]"
    with al(ez(t)):
        line([(x0,y1),(x0,y0),(x1,y0)],LINE,4); text(x0,y1-22,yl,32,MUT,2); text((x0+x1)/2,y0+(88 if xt else 48),xl,32,MUT,2,an='c')
        for s,q in xt or []: text(lerp(x0,x1,q),y0+42,s,30,INK,1,an='c')
        for s,q in yt or []: text(x0-16,lerp(y0,y1,q)+10,s,28,MUT,2,an='r')
    return lambda a,b:(lerp(x0,x1,a),lerp(y0,y1,b))
def series(F,pts,c,t,d=1.6,dots=True,dash=None,lw=7):
    "a line through pts (0..1 coordinates of chart), drawn over d seconds"
    Q=[F(*p) for p in pts]; k=P[c][1] if c in P else c; curve(Q,k,t,d,lw,dash)
    if dots:
        for i,p in enumerate(Q):
            with al(ez(t+d*i/max(1,len(Q)-1),.2)): dot(*p,10,k)
def hbars(items,y=280,x=460,W=1000,h=74,gap=110,mx=None,size=40,vsize=46,lab=True):
    "items: (name, value, color, t, text shown). Bars from x to the right"
    mx=mx or max(i[1] for i in items)
    for i,(n,v,c,t,s) in enumerate(items):
        Y=y+i*gap
        with al(ez(t)): text(x-28,Y+h/2+14,n,fit(n,x-120,size,1),INK,1,an='r'); box(x,Y,max(6,W*v/mx*ez(t,.8)),h,P[c][1],None,0,8); text(x+W*v/mx+22,Y+h/2+16,s,vsize,TX[c],1)
def formula(y,items,t,h=100,sz=42,x=90,W=1740,gap=16,every=0):
    "a formula as boxes: (text, color) in a box, or a plain string for an operator. every: seconds between parts"
    ws=[tw(i,sz+8,1)+8 if isinstance(i,str) else tw(i[0],sz,1)+54 for i in items]; k=min(1,W/(sum(ws)+gap*(len(ws)-1))); sz*=k; ws=[w*k for w in ws]; X=x+(W-sum(ws)-gap*(len(ws)-1))/2
    for i,(it,w) in enumerate(zip(items,ws)):
        with al(ez(t+i*every)):
            if isinstance(it,str): text(X+w/2,y+h/2+sz*.4,it,sz+8*k,INK,1,an='c')
            else: box(X,y,w,h,P[it[1]][0],P[it[1]][1],3,12); text(X+w/2,y+h/2+sz*.36,it[0],sz,INK,1,an='c')
        X+=w+gap
def limits(items):
    "cards for the limits scene: (title, small line, t, color)"
    n=len(items); s=min(168,690/n)
    for i,(h,d,t,c) in enumerate(items):
        y=215+i*s
        with al(ez(t)): box(90,y,1740,s-18,NEU,LINE,2,10); box(90,y,12,s-18,P[c][1],None,0,4); text(136,y+s*.38,h,40,TX[c],1)
        with al(ez(t+.3)): text(136,y+s*.7,d,32,INK)
def words(x,y,W_,t,c='gray',w=170,h=80,lit={},every=.12,sz=36):
    "a row of word boxes. lit: {index: color}. Returns the center x of each"
    R=[]
    for i,s in enumerate(W_):
        k=lit.get(i,c); X=x+i*(w+14); R.append(X+w/2)
        with al(ez(t+i*every,.3)): box(X,y,w,h,P[k][0],P[k][1],4 if i in lit else 2,10); text(X+w/2,y+h/2+13,s,fit(s,w-16,sz,1),INK,1,an='c')
    return R
def panel(x,y,w,h,q,a,c,t,sz=46,sz2=36):
    "a card with a coloured edge: a big line and a smaller line under it"
    with al(ez(t)): box(x,y,w,h,NEU,LINE,2,8); box(x,y,10,h,P[c][1],None,0,4); text(x+44,y+h*.44,q,sz,TX[c],1); text(x+44,y+h*.82,a,sz2,INK)
