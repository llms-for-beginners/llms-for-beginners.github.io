from blocks import *
import random
CH=['The problem','Take notes','Few experts','Practice','Together','Where it stands']
kit.SEC={0:'#DDE1E8',1:TX['blue'],2:TX['green'],3:TX['orange'],4:'#DDE1E8',5:TX['purple']}
META={'s00':(-1,'','Title'),'s01':(0,'The problem','Long jobs pile up text'),'s02':(1,'Idea 1','Take notes, don’t reread'),'s03':(2,'Idea 2','Wake only a few experts'),
 's04':(3,'Idea 3','Practice, then teach'),'s05':(4,'Together','One job, two days'),'s06':(5,'Where it stands','Close to the top, and open')}
FIG={}
# one meaning per color: gray = the text so far, yellow = the new word, blue = notes, green = experts, orange = practice, purple = Kimi K3
def page(x,y,w,h,c='gray',n=4,seed=0):
    "a sheet of text"
    box(x,y,w,h,P[c][0],P[c][1],3,8); r=random.Random(seed); g=h/(n+1)
    for i in range(n): box(x+w*.15,y+g*(i+.75),w*.7*r.uniform(.55,1),max(5,g*.28),P[c][1],None,0,3)
def notebook(x,y,w,h,fill=1.0,seed=3):
    "a notebook with rings and blue lines"
    box(x,y,w,h,P['blue'][0],BL,4,14); r=random.Random(seed); n=5; g=(h-w*.1)/(n+.4)
    for i in range(6): box(x-w*.05,y+h*(i+.6)/6.4,w*.12,h*.03,BL,None,0,4)
    for i in range(n): box(x+w*.17,y+w*.12+g*i,w*.68*r.uniform(.5,1)*max(0,min(1,fill*n-i)),g*.34,BL,None,0,5)
def s00(b): title_slide(b[0],['How do you build an open AI model','that can work on one task for hours?'],['Kimi K3: Open Frontier Intelligence'],'Kimi Team','July 2026',[('Paper','arxiv.org/abs/2607.24653')])
def s01(b):
    n=12; w=1740/n; T=[b[0]-.45+i*.4 for i in range(6)]+[cue(1,'pile')+i*.22 for i in range(6)]
    L=[cue(0,'looks back')+i*.12 for i in range(6)]+[t+.25 for t in T[6:]]
    for i in range(n):
        x=90+i*w
        with al(ez(T[i],.3)): page(x+8,230,w-16,190,seed=i)
        with al(.75): line([(960+(i-5.5)*34,730),(x+w/2,436)],YL,4,ez(L[i],.4),True)
    bx(740,745,440,130,'new word','yellow',50,None,cue(0,'new word'))
def s02(b):
    with al(1-ez(b[1]-.3,.4)):
        g=cue(0,'however')
        for k in range(12):                                  # the pile of text grows
            with al(ez(b[0]+k*.06 if k<4 else g+(k-4)*.17,.2)): page(90+k*17,470-k*17,230,300,seed=20+k)
        label(300,850,'the text so far',b[0]+.3,'gray',44)
        arrow((590,480),(1000,480),b[0]+.4,LINE,8)
        t0=b[0]+.5; n=9; st=(b[1]-.3-t0)/n
        for i in range(n):                                   # sheets slide into the notebook one after another
            q=ez(t0+i*st,.9)
            with al(ez(t0+i*st,.2)*(1-ez(t0+i*st+.75,.2))): page(lerp(560,900,q),390,140,180,seed=i)
        with al(ez(cue(0,'notes'))):
            x,y,w,h=1050,230,400,520; box(x,y,w,h,P['blue'][0],BL,4,14)
            for i in range(6): box(x-20,y+h*(i+.6)/6.4,46,16,BL,None,0,4)
            for i in range(5):                               # the lines are rewritten, the page never grows
                v=.55
                for j in range(n): v=lerp(v,random.Random(i*31+j).uniform(.35,1),ez(t0+j*st+.7,.3))
                box(x+66,y+52+i*88,290*v,34,BL,None,0,6)
        u=cue(0,'same size'); arrow((1490,232),(1490,748),u); arrow((1490,748),(1490,232),u)
        label(1520,475,'always',u,'blue',50,'l',310); label(1520,535,'this size',u,'blue',50,'l',310)
    for i in range(4):
        X=90+i*445; t=(b[1]-.1+i*.3) if i<3 else cue(1,'One in four')
        with al(ez(t)):
            box(X,230,405,610,NEU,BL if i<3 else GRB,3,16)
            if i<3: notebook(X+95,280,230,310,1,seed=i)
        if i==3:
            for k in range(12):
                with al(ez(cue(1,'One in four')+.2+k*.1,.2)): page(X+34+(k%4)*86,285+(k//4)*104,78,94,seed=k,n=3)
        label(X+202,710,'uses the notes' if i<3 else 'looks at it all',t+.2,'blue' if i<3 else 'gray',40,w=370)
        label(X+202,775,f'step {i+1}',t+.2,sz=34)
R=random.Random(7); WORDS=['fix','the','failing','test']; LIT=[set(R.sample(range(896),16)) for _ in WORDS]
def s03(b):
    c,s=56,1740/56; rv=ez(b[0]-.4,cue(0,'896')-b[0]+.4); on=cue(1,'16'); d=1.15
    A=[ez(on+i*d,.2)*(1 if i==3 else 1-ez(on+(i+1)*d-.1,.2)) for i in range(4)]
    for i in range(896):
        x,y=90+(i%c)*s,215+(i//c)*s
        a=max(0,min(1,rv*57-(i%c)))
        if a<=0: continue
        g=max([A[k] for k in range(4) if i in LIT[k]] or [0]); 
        with al(a): box(x+2,y+2,s-5,s-5,mix(P['green'][0],GN,.18),None,0,5)
        if g>0:
            with al(g): box(x-3,y-3,s+5,s+5,TX['green'],None,0,7)
    with al(1-ez(on-.5,.25)): label(960,835,'896 small experts',cue(0,'896')-.2,'green',54)
    for k,w in enumerate(WORDS):
        X=420+k*275
        with al(ez(on-.2)): bx(X,765,255,100,w,'gray',46)
        with al(A[k]): bx(X,765,255,100,w,'yellow',46)
def codecard(x,y,w,h,t,bad):
    "a sheet of code that is typed in; `bad` is the line that is still wrong"
    with al(ez(t,.3)): box(x,y,w,h,P['orange'][0],OR,3,14)
    for i,(ind,q) in enumerate([(0,.6),(1,.7),(1,.45),(2,.5),(1,.62)]): box(x+36+ind*38,y+38+i*62,(w-140)*q*ez(t+.1+i*.08,.2),30,RD if i==bad else OR,None,0,7)
def person(cx,cy,r,c): dot(cx,cy-r*.75,r,c); box(cx-r*1.7,cy+r*.55,r*3.4,r*1.45,c,None,0,r*.7)
def s04(b):
    k=cue(1,'teach')
    with al(1-ez(b[1]-.05,.25)):
        w0=cue(0,'It writes')
        with al(1-ez(w0-.35,.35)):                           # a long road of steps to the finish
            line([(130,520),(1780,520)],LINE,10,ez(b[0]-.6,.7))
            for i in range(14): dot(130+i*127,520,30*ez(b[0]-.5+i*.07,.2),OR if i<13 else GN)
            label(100,620,'start',b[0]-.3,sz=44,an='l'); label(1815,620,'job done',b[0]+.35,'green',50,'r')
        e=cue(0,'tries again'); T=[w0,e-.6,e-.1]; V=[cue(0,'runs'),e-.3,e+.25]
        for i in range(3):
            X=90+i*620; codecard(X,225,500,370,T[i],[1,3,None][i])
            arrow((X+250,612),(X+250,700),V[i]); bx(X+80,715,340,150,'✗  fails' if i<2 else '✓  works','red' if i<2 else 'green',50,None,V[i]+.1 if i else V[i]+.25)
            if i<2: arrow((X+515,410),(X+605,410),T[i+1]-.15)
    for r,n in enumerate(('coding','assistants','general')):
        label(290,345+r*200,n,b[1]+.15+r*.25,'orange',38,'r')
        for c in range(3):
            X=310+c*200; Y=240+r*200
            with al(ez(b[1]+.15+r*.25+c*.12,.3)):
                box(X,Y,180,175,P['orange'][0],OR,3,14); person(X+90,Y+80,27,OR)
                for j in range(c+1): dot(X+90+(j-c/2)*24,Y+155,7,INK)
        p,q=(905,Y+88),(1272,528+(r-1)*90); line([p,q],OR,6,ez(k,.5),True)
        for c in range(3): pulse([p,q],k+.2+c*.25+r*.08,k+.8+c*.25+r*.08,TX['orange'],15)
    label(600,882,'more dots = more thinking',b[1]+.9,sz=32)
    with al(ez(k)): box(1290,300,540,456,P['purple'][0],PU,4,24); person(1560,490,70,TX['purple'] if G.T>k+1.3 else PU); text(1560,705,'one model',52,TX['purple'],1,an='c'); ez(k+1.3,.01)
def s05(b):
    t=[b[0]-.2+i*.35 for i in range(3)]; g=cue(0,'keep going')
    for i,(n,c) in enumerate((('notes','blue'),('few experts','green'),('practice','orange'))):
        Y=215+i*182
        with al(ez(t[i])):
            box(90,Y,540,162,NEU,P[c][1],3,16)
            if i==0: notebook(135,Y+22,95,118)
            if i==1:
                for j in range(25): box(125+(j%5)*24,Y+22+(j//5)*24,20,20,TX['green'] if j in(7,18) else mix(P['green'][0],GN,.18),None,0,4)
            if i==2:
                for j in range(3): dot(145+j*42,Y+81,17,OR if j<2 else GN)
            text(275,Y+97,n,46,TX[c],1)
        arrow((645,Y+81),(785,427+i*52),g+i*.1,P[c][1])
    with al(ez(g+.2)): box(800,330,270,300,P['purple'][0],PU,4,20); person(935,445,44,TX['purple']); text(935,592,'Kimi K3',46,TX['purple'],1,an='c')
    r=cue(0,'In one run'); e=cue(0,'48 hours')+.5; q=ez(r,e-r)
    arrow((1085,480),(1195,480),r)
    with al(ez(r)): box(1270,225,500,480,P['purple'][0],PU,5,18)
    for k in range(9):                                        # pins, then the parts inside
        with al(ez(r+.2+k*.08,.2)):
            for X in(1218,1774): box(X,255+k*50,48,20,PU,None,0,4)
    for k,(x,y,w,h) in enumerate(((0,0,220,180),(240,0,220,80),(240,100,220,160),(0,200,220,100),(0,320,270,120),(290,280,170,160))):
        with al(ez(cue(0,'designed')+k*.4,.35)): box(1290+x,245+y,w,h,PU if k%2 else TX['purple'],None,0,8)
    label(1520,765,'a small prototype chip',cue(0,'small'),'purple',42)
    with al(ez(r)): box(90,805,1740,34,LINE,None,0,17); text(90,892,'start',38,INK,2)
    box(90,805,1740*q,34,PU,None,0,17); label(1830,892,'48 hours',cue(0,'48')-.2,'purple',46,'r')
def lock(cx,cy,c,open_=False):
    X=cx+(58 if open_ else 0); line([(X-32,cy-4),(X-32,cy-48),(X-20,cy-66),(X+20,cy-66),(X+32,cy-48),(X+32,cy-(34 if open_ else 4))],c,13); box(cx-50,cy-8,100,82,c,None,0,14)
def s06(b):
    e=cue(1,'anyone')-.2
    with al(1-ez(e-.35,.35)):
        for i,(x,y,n,c,t) in enumerate(((690,230,'closed model','gray',cue(0,'two')+.3),(90,230,'closed model','gray',cue(0,'two')),(1290,380,'Kimi K3','purple',b[0]-.2))):
            m=(y+860)/2
            with al(ez(t)): box(x,y,540,860-y,P[c][0],P[c][1],4,18); lock(x+(250 if i==2 else 270),m-60,P[c][1] if i<2 else TX['purple'],i==2); text(x+270,m+100,n,54,INK if i<2 else TX['purple'],1,an='c')
    closing('An open model for long jobs','Kimi K3: Open Frontier Intelligence','arxiv.org/abs/2607.24653',e,'purple',e+.8)
