import cairocffi as C, math, os, json
W,H=1920,1080
# Dark theme by default. palette.json in the project folder overrides any color, so each video can match its paper's figures.
# For a light video, copy template/palette.light.json to palette.json.
_P=dict(BG='#12151A',INK='#ECEEF2',MUT='#A4ABB6',LINE='#333944',NEU='#1D2129',CODE='#0B0D11',CODEHL='#3E3160',
 TEAL='#C9B2F0',TL='#2A2140',TM='#A283D6',GR='#252A33',GRB='#77808E',COR='#F08A7E',CL='#3B2020',OP='#1C3220',PROJ='#17303F',EMB='#3F2530')
if os.path.exists('palette.json'): _P.update(json.load(open('palette.json')))
globals().update(_P)
surf=C.ImageSurface(C.FORMAT_RGB24,W,H); ctx=C.Context(surf)
mc=C.Context(C.ImageSurface(C.FORMAT_RGB24,8,8))
SEC={}   # chapter index: accent color, for the rail, the section pill and the figure tag
class G: probe=False; log=[]; alpha=1.0; T=0.0
NAMES=dict(blue='#8CC8E8',green='#7DB56E',pink='#E58FA3',gray='#77808E',orange='#E0A04A',red='#F08A7E',yellow='#D9BE4C',purple='#A283D6')
def rgb(h):
    h=NAMES.get(h,h)
    return tuple(int(h[i:i+2],16)/255 for i in (1,3,5))
ENDS={}   # scene -> its length, filled in by render.times
def ez(t0,d=.5):
    e=ENDS.get(CUR[0]) if CUR else None   # a movement that would run past the end of its scene starts a little earlier
    if e and e-.4<t0+d<=e+1.2: t0=e-.4-d
    x=max(0,min(1,(G.T-t0)/d)); x=x*x*(3-2*x); G.log.append(round(x,4)); return x
def lerp(a,b,x): return a+(b-a)*x
class al:
    def __init__(s,a): s.a=a
    def __enter__(s): s.o=G.alpha; G.alpha*=s.a
    def __exit__(s,*x): G.alpha=s.o
def src(c,a=1): ctx.set_source_rgba(*rgb(c),G.alpha*a)
def font(c,sz,b=False,m=False):
    c.select_font_face('DejaVu Sans Mono' if m else ('Inter' if b!=2 else 'Inter SemiBold'),C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD if b==1 else C.FONT_WEIGHT_NORMAL); c.set_font_size(sz)
def tw(s,sz,b=False,m=False): font(mc,sz,b,m); return mc.text_extents(s)[4]
def text(x,y,s,sz=30,c=INK,b=False,m=False,an='l'):
    if G.probe or G.alpha<=.003: return
    w=tw(s,sz,b,m); x-= w/2 if an=='c' else w if an=='r' else 0
    font(ctx,sz,b,m); src(c); ctx.move_to(x,y); ctx.show_text(s)
def rr(x,y,w,h,r=10):
    ctx.new_path(); r=min(r,w/2,h/2)
    ctx.arc(x+w-r,y+r,r,-math.pi/2,0);ctx.arc(x+w-r,y+h-r,r,0,math.pi/2);ctx.arc(x+r,y+h-r,r,math.pi/2,math.pi);ctx.arc(x+r,y+r,r,math.pi,1.5*math.pi);ctx.close_path()
def box(x,y,w,h,f=None,s=None,lw=2,r=10,dash=None):
    if G.probe or G.alpha<=.003 or w<=0 or h<=0: return
    rr(x,y,w,h,r)
    if f: src(f); ctx.fill_preserve() if s else ctx.fill()
    if s:
        src(s); ctx.set_line_width(lw); ctx.set_dash(dash or []); ctx.stroke(); ctx.set_dash([])
def tb(x,y,w,h,s,sub=None,k='g',sz=30,ss=23,m=False):
    f,st,c={'g':(GR,GRB,INK),'t':(TL,TM,INK),'c':(CL,COR,INK),'w':(NEU,LINE,INK),'o':(OP,'#7DB56E',INK),'b':(PROJ,'#8CC8E8',INK),'p':(EMB,'#E58FA3',INK)}[k]
    box(x,y,w,h,f,st)
    if sub: text(x+w/2,y+h/2-4,s,sz,c,2,m,'c'); text(x+w/2,y+h/2+ss+6,sub,ss,c,False,False,'c')
    else: text(x+w/2,y+h/2+sz*.36,s,sz,c,2,m,'c')
def line(pts,c=MUT,lw=3,p=1.0,head=False,dash=None):
    if G.probe or p<=0 or G.alpha<=.003: return
    L=[math.dist(a,b) for a,b in zip(pts,pts[1:])]; rem=sum(L)*p
    src(c); ctx.set_line_width(lw); ctx.set_line_cap(C.LINE_CAP_ROUND); ctx.set_line_join(C.LINE_JOIN_ROUND); ctx.set_dash(dash or [])
    ctx.new_path(); ctx.move_to(*pts[0]); e=pts[0]; an=0
    for a,b,l in zip(pts,pts[1:],L):
        q=min(1,rem/l) if l else 1; e=(a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q); an=math.atan2(b[1]-a[1],b[0]-a[0]); ctx.line_to(*e); rem-=l
        if rem<=0: break
    ctx.stroke(); ctx.set_dash([])
    if head:
        for d in (2.55,-2.55): ctx.move_to(*e); ctx.line_to(e[0]+14*math.cos(an+d),e[1]+14*math.sin(an+d))
        ctx.stroke()
def dot(x,y,r,c,st=None):
    if G.probe or G.alpha<=.003: return
    ctx.new_path(); ctx.arc(x,y,r,0,7); src(c); ctx.fill()
CODE_FILE=os.environ.get('CODE_FILE','source_code.py')
SRC=open(CODE_FILE).read().split('\n') if os.path.exists(CODE_FILE) else []
CODE_NAME=os.path.basename(os.path.realpath(CODE_FILE))
def code(x,y,w,rng,hl=(),sz=21,title=True):
    """rng: list of (first,last) line ranges, verbatim from the repo; hl: list of (lineset, start, end)"""
    cw=tw('x'*50,sz,False,True)/50; mx=int((w-100)/cw); lh=int(sz*1.52)
    rows=[]
    for k,(a,b) in enumerate(rng):
        blk=SRC[a-1:b]; ind=min(len(l)-len(l.lstrip()) for l in blk if l.strip())
        if k: rows.append((None,'···'))
        for i,l in enumerate(blk):
            l=l[ind:].rstrip(); first=True; base=len(l)-len(l.lstrip())
            while True:
                if len(l)<=mx: rows.append((a+i if first else 0,l,a+i)); break
                cut=max(l.rfind(ch,base+4,mx)+1 for ch in ' ,(=/')
                if cut<=base+4: cut=mx
                rows.append((a+i if first else 0,l[:cut],a+i)); l=' '*(base+4)+l[cut:].lstrip(); first=False
    h=len(rows)*lh+74
    box(x,y,w,h,CODE,r=12); text(x+24,y+36,CODE_NAME,19,'#B9AFC4',False,True)
    yy=y+54
    act=[(ls,ez(s,.3)*(1-ez(e,.3))) for ls,s,e in hl]; any_=max([a for _,a in act],default=0)
    for r in rows:
        ln=r[2] if len(r)>2 else None; a=max([v for ls,v in act if ln in ls],default=0)
        if a>0:
            with al(a): box(x+8,yy,w-16,lh,CODEHL,r=4)
        with al(1-.5*any_*(1-a)):
            if r[0]: text(x+60,yy+lh*.7,str(r[0]),sz-3,'#958A9F',False,True,'r')
            text(x+80,yy+lh*.7,r[1],sz,'#F3EFF6',False,True)
        yy+=lh
    return h

def trap(cx,y,w,h,s,sz=26,k='b'):
    if G.probe or G.alpha<=.003: return
    ctx.new_path()
    for i,p in enumerate([(cx-w*.3,y),(cx+w*.3,y),(cx+w/2,y+h),(cx-w/2,y+h)]): (ctx.move_to if i==0 else ctx.line_to)(*p)
    ctx.close_path(); src(PROJ); ctx.fill_preserve(); src('#8CC8E8'); ctx.set_line_width(2); ctx.stroke(); text(cx,y+h/2+sz*.4,s,sz,INK,2,an='c')
def cyl(x,y,w,h,f,st):
    if G.probe or G.alpha<=.003: return
    e=22
    def ell(cy,a,b): ctx.save(); ctx.translate(x+w/2,cy); ctx.scale(w/2,e); ctx.arc(0,0,1,a,b); ctx.restore()
    ctx.new_path(); ell(y+e,math.pi,2*math.pi); ctx.line_to(x+w,y+h-e); ell(y+h-e,0,math.pi); ctx.close_path(); src(f); ctx.fill_preserve(); src(st); ctx.set_line_width(2); ctx.stroke()
    for o in(0,14): ctx.new_path(); ell(y+e+o,0,math.pi); ctx.stroke()

def mix(a,b,x): A,B=rgb(a),rgb(b); return '#%02X%02X%02X'%tuple(int(255*lerp(p,q,x)) for p,q in zip(A,B))
def note(s,y=926,x=90): text(x,y,s,21,MUT)
def curve(P,c,t,d,lw=5,dash=None):
    "draw a line chart series progressively, starting at t, over d seconds"
    n=len(P)-1; q=ez(t,d)*n
    if G.probe: return
    for i in range(n):
        if q>i: line([P[i],P[i+1]],c,lw,min(1,q-i),False,dash)
def pair(x,y,w,n,a,b_,t,mx=100):
    "baseline bar over new-method bar, with values"
    g=ez(t,.8); text(x,y+26,n,27,INK,2)
    box(x,y+40,a/mx*w*g,40,GR,GRB,r=5); box(x,y+86,b_/mx*w*g,40,TL,TM,r=5)
    with al(g): text(x+a/mx*w+14,y+70,f'{a:.1f}',27,MUT,2); text(x+b_/mx*w+14,y+116,f'{b_:.1f}',27,TEAL,1)
FIGPRE='Paper: '   # in scenes.py: kit.FIGPRE='Article: ' for a blog post
def frame(sid,CH,META,FIG):
    "chapter rail, section pill, scene title, figure tag. Chapter index -1 draws nothing (title slide)."
    i,sec,t=META[sid]
    if i<0: return
    w=1740/len(CH); A=SEC.get(i,INK)
    for k,n in enumerate(CH):
        x=90+k*w; box(x,38,w-8,6,SEC.get(k,INK) if k<=i else LINE,r=3); text(x,70,n,19,INK if k==i else MUT,2 if k==i else False)
    pw=tw(sec,24,2)+36; box(90,112,pw,44,A,r=22); text(90+pw/2,142,sec,24,BG,2,an='c'); text(90+pw+24,149,t,44,INK,1)
    if sid in FIG:
        l=FIGPRE+FIG[sid]; q=tw(l,24,2)+36; box(1830-q,112,q,44,None,A,2,22); text(1830-q/2,142,l,24,A,2,an='c')
def title_slide(t0,title,sub,authors,where,links):
    "title and sub may be lists of lines; links is [(label,address),...]"
    T=[title] if isinstance(title,str) else title; y=300; top=y-80
    for l in T: text(140,y,l,66 if len(T)>1 else 74,INK,1); y+=84
    for l in ([sub] if isinstance(sub,str) else sub or []): text(140,y,l,42,TEAL,2); y+=58
    if sub: y+=20
    text(140,y,authors,32,INK); y+=50; text(140,y,where,32,MUT); box(90,top,10,y-top+16,TM,r=5); y+=80
    for i,(k,v) in enumerate(links):
        box(140,y,130,68,TEAL if i==0 else MUT); text(205,y+45,k,29,BG,2,an='c'); text(300,y+47,v,36,INK,2); y+=92
