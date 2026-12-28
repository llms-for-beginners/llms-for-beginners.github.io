import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
import kit
# one color per role in the whole series: input blue, weights orange, output green, error red. yellow = look here, purple = chances
color('in','#17303F','#6DB6E3','#9AD3F5'); color('w','#40290F','#E0953A','#FBBF77'); color('out','#1B3820','#63AF55','#A5DE98'); color('err','#431D20','#D9595E','#FFA1A1'); color('p','#2B2350','#9079E0','#C4B5FF')
G_=lambda:kit.G.T
kit.FIGPRE=''; kit.SEC={0:'#DDE1E8',1:TX['p'],2:TX['yellow'],3:TX['out'],4:'#DDE1E8'}
CH=['The idea','The rule','A closer look','In the papers','In short']
def nums(x,y,V,c,t,w=150,h=110,sz=60,gap=14,every=.15):
    for i,v in enumerate(V): bx(x+i*(w+gap),y,w,h,str(v).replace('-','−'),c,sz,None,t+i*every)
def plane(cx,cy,u,l,r,d,up,t=.1):
    "axes with a light grid, origin at cx,cy; u pixels a step"
    with al(ez(t)):
        for i in range(-l,r+1): line([(cx+i*u,cy+d*u),(cx+i*u,cy-up*u)],'#252B35',2)
        for j in range(-d,up+1): line([(cx-l*u,cy-j*u),(cx+r*u,cy-j*u)],'#252B35',2)
        line([(cx-l*u,cy),(cx+r*u,cy)],MUT,4); line([(cx,cy+d*u),(cx,cy-up*u)],MUT,4)
def vec(cx,cy,u,v,c,t,lw=10): arrow((cx,cy),(cx+v[0]*u,cy-v[1]*u),t,TX[c],lw)
def paper(i,name,sec,a,c,t,n=3):
    h=min(200,620/n-24); y=225+i*(h+24)
    with al(ez(t)): box(90,y,1740,h,NEU,LINE,2,10); box(90,y,12,h,P[c][1],None,0,4); text(140,y+h*.42,name,46,TX[c],1); text(1790,y+h*.42,sec,32,MUT,2,an='r'); text(140,y+h*.78,a,38,INK)
def short(items):
    n=len(items); h=min(150,620/n-22)
    for i,(s,c,t) in enumerate(items): bx(230,240+i*(h+22),1460,h,s,c,50,None,t)

_bx=bx
def bx(x,y,w,h,s,c='gray',sz=40,sub=None,t=None):
    "a number with a small name under it, both clear of the edges. Without sub: the usual box"
    if not sub: return _bx(x,y,w,h,s,c,sz,None,t)
    a=min(sz,h*.46); q=min(36,h*.25)
    with al(ez(t) if t is not None else 1): box(x,y,w,h,P[c][0],P[c][1],3,12); text(x+w/2,y+h*.53,s,fit(s,w-30,a,2),INK,1,an='c'); text(x+w/2,y+h*.84,sub,fit(sub,w-24,q,0),INK,an='c')

def T(b,lines,n,ch,paper,course): title_slide(b[0],lines,[],f'The math behind AI  ·  Idea {n}',ch,[('Paper','arxiv.org/abs/'+paper),('Course',course)])
def row(y,items,h=160,w=300,op=90,sz=80,x=None):
    "one line of a calculation. number: (text,color,small name or None,t[,width]); sign: (text,t). Centered, or starting at x"
    ws=[(i[4] if len(i)>4 else w) if len(i)>2 else op for i in items]; k=min(1,1740/sum(ws)); ws=[a*k for a in ws]; X=(960-sum(ws)/2) if x is None else x; C=[]
    for i,a in zip(items,ws):
        if len(i)>2: bx(X,y,a,h,i[0],i[1],sz,i[2],i[3])
        else: label(X+a/2,y+h*.62,i[0],i[1],INK,66,w=a)
        C.append(X+a/2); X+=a
    return C
def vbars(x,y,V,names,c,t,w=120,gap=40,H=360,mx=1,fmt=None,sz=44,every=.12,lit=None):
    "upright bars on a line at y; the value above, the name below"
    line([(x-20,y),(x+len(V)*(w+gap)-gap+20,y)],MUT,4,ez(t if not isinstance(t,list) else t[0]))
    for i,v in enumerate(V):
        q=t[i] if isinstance(t,list) else t+i*every; k=ez(q,.6); cc=c[i] if isinstance(c,(list,tuple)) else c; hh=max(3,H*v/mx*k)
        with al(ez(q,.3)): box(x+i*(w+gap),y-hh,w,hh,P[cc][1],None,0,8)
        s=fmt[i] if fmt else str(v)
        label(x+i*(w+gap)+w/2,y-hh-16,s,q+.2,cc,sz,w=w+gap)
        if names: label(x+i*(w+gap)+w/2,y+50,names[i],q,INK,38,w=w+gap)
OWN={'AdamW':'adam W','RMSNorm':'R M S norm','ReLU':'ray loo'}
def papers_(L):
    "the papers scene: (name, year and section, line, color, t), all on one screen"
    for k,(a,y,s,c,q) in enumerate(L): paper(k,a,y,s,c,q,max(3,len(L)))
KVS=(('cat','a living thing','what “cat” means'),('saw','an action','what “saw” means'),('milk','a drink','what “milk” means'))
def kvtab(x,y,t,h=110,gap=22,tk=None,tv=None,wk=430,wv=430):
    "the three words of the common sentence with key (label) and value (content). t: times of the words"
    tk=tk or t; tv=tv or t
    label(x+245+wk/2,y-30,'key: the label',tk[0],'p',42); label(x+265+wk+wv/2,y-30,'value: the content',tv[0],'out',42)
    for i,(w,k,v) in enumerate(KVS): yy=y+i*(h+gap); bx(x,yy,225,h,w,'in',52,None,t[i]); bx(x+245,yy,wk,h,k,'p',42,None,tk[i]); bx(x+265+wk,yy,wv,h,v,'out',42,None,tv[i])
_cue=cue
def cue(i,word,nth=1):
    "like the kit's cue, but if the words are not in line i it looks in the lines after it, then before it. So a caption can be split without touching the scenes"
    L=kit.CUR[1]
    for k in list(range(i,len(L)))+list(range(i)):
        if word.lower() in L[k][0].lower(): return _cue(k,word,nth)
    return _cue(i,word,nth)
