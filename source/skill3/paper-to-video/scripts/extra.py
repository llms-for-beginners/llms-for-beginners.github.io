"""Drawing helpers shared by scenes: arrows, small matrices, chart axes, gates, dials."""
from kit import *
import kit
# (fill, outline, text) for the usual figure colors, tuned for the dark background. Pass PAIR['blue'][:2] to bx().
PAIR=dict(orange=('#3A2A14','#E0A04A','#F2C078'),green=('#1C3220','#7DB56E','#A5D696'),purple=('#2A2140','#A283D6','#C9B2F0'),blue=('#17303F','#8CC8E8','#8CC8E8'),
 pink=('#3F2530','#E58FA3','#F5B5C2'),red=('#3B2020','#F08A7E','#F08A7E'),yellow=('#37300F','#D9BE4C','#EBD67A'),gray=('#252A33','#77808E','#C3C9D3'))
def pulse(P,t0,t1,c=INK,r=13):
    "a dot that travels along the path P between two times"
    q=ez(t0,t1-t0)
    if q<=0 or q>=1 or G.probe: return
    D=[math.dist(a,b) for a,b in zip(P,P[1:])]; rem=sum(D)*q
    for a,b,d in zip(P,P[1:],D):
        if rem<=d: dot(a[0]+(b[0]-a[0])*rem/d,a[1]+(b[1]-a[1])*rem/d,r,c); return
        rem-=d
def moves(ns,M):
    "small movements for pictures that would stand still. M: {scene: [(x,y,w,h,line,seconds after the line starts), ...]}. A dot goes once around the box that is being talked about; with h=0 it runs along the line below the drawing"
    def add(f,Q):
        def g(b):
            f(b)
            for x,y,w,h,i,s in Q: pulse([(x,y),(x+w,y)] if not h else [(x-14,y-14),(x+w+14,y-14),(x+w+14,y+h+14),(x-14,y+h+14),(x-14,y-14)],b[i]+s,b[i]+s+2.2,ns['TX']['yellow'],14)
        return g
    for k,Q in M.items(): ns[k]=add(ns[k],Q)
def cf(f,*a,**k): kit.SRC=open('src_code/'+f).read().split('\n'); kit.CODE_NAME=f; return code(*a,**k)
def bx(x,y,w,h,s,c,sz=26,sub=None,r=8,lw=2.5):
    box(x,y,w,h,c[0],c[1],lw,r)
    if sub: text(x+w/2,y+h/2-3,s,sz,INK,2,an='c'); text(x+w/2,y+h/2+sz-2,sub,max(18,sz-6),INK,an='c')
    else: text(x+w/2,y+h/2+sz*.36,s,sz,INK,2,an='c')
def ar(*p,c=INK,lw=2.5,dash=None): line(list(p),c,lw,1,True,dash)
def ln(*p,c=INK,lw=2.5,dash=None): line(list(p),c,lw,1,False,dash)
def op(x,y,s,r=17): dot(x,y,r,INK); dot(x,y,r-3,BG); text(x,y+r*.62,s,r*1.7,INK,1,an='c')
def circ(x,y,s,c='#B5413C',r=24): dot(x,y,r,INK); dot(x,y,r-3,BG); text(x,y+8,s,24,c,1,an='c')
def dial(x,y,v,r=26,c='#C44E52'): dot(x,y,r,c); dot(x,y,r-4,BG); a=math.pi*(.75+1.5*v); line([(x,y),(x+(r-8)*math.cos(a),y+(r-8)*math.sin(a))],c,4)
def poly(pts,f,s=INK,lw=2.5):
    ctx.move_to(*pts[0]); [ctx.line_to(*p) for p in pts[1:]]; ctx.close_path(); src(f); ctx.fill_preserve(); src(s); ctx.set_line_width(lw); ctx.stroke()
def trapz(cx,y,w,h,s,f,sz=24,up=True):
    k=w*.16; poly([(cx-w/2,y+h),(cx+w/2,y+h),(cx+w/2-k,y),(cx-w/2+k,y)] if up else [(cx-w/2+k,y+h),(cx+w/2-k,y+h),(cx+w/2,y),(cx-w/2,y)],f); text(cx,y+h/2+sz*.36,s,sz,INK,2,an='c')
def grid(x,y,vals,c,s=44,g=4,br=True):
    R=len(vals); C=len(vals[0])
    for i,r in enumerate(vals):
        for j,v in enumerate(r):
            if v>0: box(x+j*(s+g),y+i*(s+g),s,s,mix(BG,c,.12+.88*min(1,v)),None,0,6)
    if br:
        h=R*(s+g)-g; w=C*(s+g)-g
        for a,d in((x-14,8),(x+w+14,-8)): ln((a+d,y-10),(a,y-10),(a,y+h+10),(a+d,y+h+10))
def axes(x0,x1,y0,y1,yt,xl,sz=21):
    for v,p in yt: y=lerp(y0,y1,p); line([(x0,y),(x1,y)],LINE,1); text(x0-12,y+7,str(v),sz,MUT,an='r')
    for l,p in xl: text(lerp(x0,x1,p),y0+30,str(l),sz,MUT,an='c')
def bars(x,y,items,t,mx,w=900,lab=330,h=56,gap=72,f='{:.1f}',st=.5,sz=27,lo=0):
    """items: (name,value,colour[,bold])"""
    for i,it in enumerate(items):
        n,v,c=it[:3]; yy=y+i*gap; tt=t+i*st; L=w*(v-lo)/(mx-lo); text(x,yy+h/2+10,n,sz,INK,1 if len(it)>3 and it[3] else 2); box(x+lab,yy,L*ez(tt,.8),h,c,r=4)
        with al(ez(tt+.5)): text(x+lab+L+16,yy+h/2+11,f.format(v),sz+3,INK,1)
def cards(b_items,y=206,gap=172,h=150):
    for i,(hd,s,t,c) in enumerate(b_items):
        with al(ez(t)): yy=y+i*gap; box(90,yy,1740,h,NEU,LINE); box(90,yy,12,h,c,r=4); text(136,yy+64,hd,36,c,1); text(136,yy+114,s,28)
def block(x,y,w,layers,c=NEU,lh=54,gap=26):
    """residual stack, drawn bottom to top; layers: list of pairs [(name,colour),(name,colour)]"""
    H=len(layers)*(2*lh+gap+58)+16; box(x,y,w,H,c,INK,2.5,20); cx=x+w/2+14; bw=w-110; ar((cx,y+H+26),(cx,y-26)); yy=y+H-34
    for (a,ca),(m,cm) in layers:
        y0=yy; ln((cx,y0),(x+24,y0),(x+24,y0-2*lh-gap-24),(cx-14,y0-2*lh-gap-24)); bx(cx-bw/2,y0-16-lh,bw,lh,a,ca,23); bx(cx-bw/2,y0-16-2*lh-gap+8,bw,lh,m,cm,23); op(cx,y0-2*lh-gap-24,'+',13); yy=y0-(2*lh+gap+58)
    return H
