from blocks import *
import random
CH=['The problem','Take notes','Few experts','Practice','One real job','Where it stands','In short']
kit.SEC={0:'#DDE1E8',1:TX['blue'],2:TX['green'],3:TX['orange'],4:'#DDE1E8',5:TX['purple'],6:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'The problem','Long jobs pile up text'),'s02':(1,'Idea 1','Take notes, don’t reread'),'s03':(2,'Idea 2','Wake only a few experts'),
 's04':(3,'Idea 3','Practice, then teach'),'s05':(4,'One real job','A chip in two days'),'s06':(5,'Where it stands','Close behind, and open'),'s07':(6,'In short','Three ideas for long jobs')}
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
    for k in range(3): v=cue(1,'How can')+k*.8; pulse([(960,735),(125+k*640,445)],v,v+1.1,YL,15)      # it keeps looking back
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
        X=90+i*445; t=cue(1,'It works')+i*.9 if i<3 else cue(1,'One in four')
        with al(ez(t)):
            box(X,230,405,610,NEU,BL if i<3 else GRB,3,16)
            if i<3: notebook(X+95,280,230,310,1,seed=i)
        if i==3:
            for k in range(12):
                with al(ez(cue(1,'One in four')+.2+k*.1,.2)): page(X+34+(k%4)*86,285+(k//4)*104,78,94,seed=k,n=3)
        label(X+202,710,'uses the notes' if i<3 else 'looks at it all',cue(1,'Most only')+.3+i*.4 if i<3 else t+.2,'blue' if i<3 else 'gray',40,w=370)
    v=cue(1,'But the model'); pulse([(90,870),(1830,870)],v-1.6,v+.2,BL,15); pulse([(90,870),(1830,870)],v,v+1.8,BL,15)      # the text passes through the steps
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
    v=cue(1,'But how'); q=ez(v,2.4)
    if 0<q<1:
        with al(math.sin(q*math.pi)): box(1235,755,275,120,None,TX['yellow'],5,18)      # the word that wakes them
    with al(1-ez(on-.5,.25)): label(960,835,'896 small experts',cue(0,'896'),'green',54)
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
    k=cue(1,'they all teach')
    with al(1-ez(b[1]-.05,.25)):
        w0=cue(0,'it writes')
        with al(1-ez(w0-.35,.35)):                           # a long road of steps to the finish
            line([(130,520),(1780,520)],LINE,10,ez(b[0]-.6,.7))
            for i in range(14): dot(130+i*127,520,30*ez(b[0]-.5+i*.07,.2),OR if i<13 else GN)
            label(1815,620,'job done',b[0]+.35,'green',50,'r')
        e=cue(0,'tries again'); T=[w0,e-.6,e-.1]; V=[cue(0,'runs'),e-.3,e+.25]
        for i in range(3):
            X=90+i*620; codecard(X,225,500,370,T[i],[1,3,None][i])
            arrow((X+250,612),(X+250,700),V[i]); bx(X+80,715,340,150,'✗  fails' if i<2 else '✓  works','red' if i<2 else 'green',50,None,V[i]+.1 if i else V[i]+.25)
            if i<2: arrow((X+515,410),(X+605,410),T[i+1]-.15)
    H=[cue(1,w)-.1 for w in('a little','more, or','a lot')]
    for r,n in enumerate(('coding','assistants','general')):
        t=cue(1,'three kinds')+r*.45; label(290,345+r*200,n,t,'orange',38,'r')
        for c in range(3):
            X=310+c*200; Y=240+r*200
            with al(ez(b[1]+.1+(r*3+c)*.13,.3)): box(X,Y,180,175,P['orange'][0],OR,3,14); person(X+90,Y+80,27,OR)
            with al(ez(H[c],.3)):
                for j in range(c+1): dot(X+90+(j-c/2)*24,Y+155,7,INK)
        p,q=(905,Y+88),(1272,528+(r-1)*90); line([p,q],OR,6,ez(k,.5),True)
        for c in range(3): pulse([p,q],k+.2+c*.25+r*.08,k+.8+c*.25+r*.08,TX['orange'],15)
    for r in range(3):
        for c in range(2): v=cue(1,"And then")+c*.8+r*.1; pulse([(905,328+r*200),(1272,528+(r-1)*90)],v,v+.9,TX['orange'],15)
    label(600,882,'more dots = more thinking',H[2]+.4,sz=34)
    with al(ez(k)): box(1290,300,540,456,P['purple'][0],PU,4,24); person(1560,490,70,TX['purple'] if G.T>k+1.3 else PU); text(1560,705,'one model',52,TX['purple'],1,an='c'); ez(k+1.3,.01)
def ideas(x,y,i,t,w=540,h=360):
    "one of the three ideas as a small picture"
    n,c=(('takes notes','blue'),('wakes a few experts','green'),('learns from specialists','orange'))[i]; cx=x+w/2
    with al(ez(t)):
        box(x,y,w,h,NEU,P[c][1],3,16)
        if i==0: notebook(cx-80,y+35,170,205)
        if i==1:
            for j in range(40): box(cx-160+(j%8)*40,y+38+(j//8)*40,34,34,TX['green'] if j in(11,29) else mix(P['green'][0],GN,.18),None,0,5)
        if i==2:
            for j in range(9): dot(cx-150+(j%3)*46,y+90+(j//3)*52,15,OR)
            line([(cx-20,y+142),(cx+60,y+142)],OR,6,1,True); person(cx+135,y+135,34,TX['purple'])
        text(cx,y+h-40,n,42,TX[c],1,an='c')
def s05(b):
    r=.1; e=cue(0,'48 hours')+.6; g=cue(0,'designed')
    with al(ez(r)): person(330,440,84,TX['purple']); text(330,685,'Kimi K3',48,TX['purple'],1,an='c')
    arrow((560,470),(790,470),g-.3)
    with al(ez(g-.1)): box(930,225,560,480,P['purple'][0],PU,5,18)
    for k in range(9):                                        # pins, then the parts inside
        with al(ez(g+k*.06,.2)):
            for X in(878,1494): box(X,255+k*50,48,20,PU,None,0,4)
    for k,(x,y,w,h) in enumerate(((0,0,250,180),(270,0,250,80),(270,100,250,160),(0,200,250,100),(0,320,300,120),(320,280,200,160))):
        with al(ez(g+.4+k*.4,.35)): box(950+x,245+y,w,h,PU if k%2 else TX['purple'],None,0,8)
    for k in range(3): pulse([(954,465),(1466,465),(1466,680),(954,680),(954,465)],cue(1,'tested')+k*1.3,cue(1,'tested')+1.2+k*1.3,TX['yellow'],14)      # the test signal
    label(1690,430,'a small',cue(0,'small'),'purple',42,w=250); label(1690,485,'prototype',cue(0,'small'),'purple',42,w=250)
    label(1690,590,'tested in a',cue(1,'tested'),YL,38,w=260); label(1690,640,'simulation',cue(1,'tested'),YL,38,w=260)
    with al(ez(r)): box(90,785,1740,34,LINE,None,0,17); text(90,872,'start',38,INK,2)
    box(90,785,1740*ez(cue(0,'it worked'),e-cue(0,'it worked')),34,PU,None,0,17); label(1830,872,'48 hours',cue(0,'48'),'purple',46,'r')
def lock(cx,cy,c,open_=False):
    X=cx+(58 if open_ else 0); line([(X-32,cy-4),(X-32,cy-48),(X-20,cy-66),(X+20,cy-66),(X+32,cy-48),(X+32,cy-(34 if open_ else 4))],c,13); box(cx-50,cy-8,100,82,c,None,0,14)
def s06(b):
    o=cue(0,'open, so')
    for i,(x,y,n,c,t) in enumerate(((690,230,'closed model','gray',cue(0,'two')+.35),(90,230,'closed model','gray',cue(0,'two')),(1290,340,'Kimi K3','purple',.1))):
        m=(y+860)/2
        with al(ez(t)): box(x,y,540,860-y,P[c][0],P[c][1],4,18); text(x+270,m+100,n,54,INK if i<2 else TX['purple'],1,an='c')
        if i<2:
            with al(ez(t)): lock(x+270,m-60,P[c][1])
        else:
            with al(ez(o)): lock(x+250,m-60,TX['purple'],True)
    label(1560,790,'open',o,'purple',44); label(960,910,'the heights are a sketch, not scores',cue(0,'two')+.8,sz=30)
def s07(b):
    for i,w in enumerate(('takes notes','wakes only','learns from')): ideas(90+i*600,230,i,cue(0,w) if i else .1)
    label(960,700,'Read the paper',cue(0,'nine')+.6,TEAL,44); label(960,770,'arxiv.org/abs/2607.24653',cue(0,'nine')+.6,sz=38)
