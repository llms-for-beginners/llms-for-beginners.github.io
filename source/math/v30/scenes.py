import sys,random; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one sentence and one picture all the way: words on the left, layers to the right. blue = word, orange = layer, green = improved list, yellow = loop
META={'s00':(-1,'','Title'),'s01':(0,'The idea','Reading it again'),'s02':(1,'Many layers','Every layer is different'),'s03':(1,'The loop','One layer, used again'),'s04':(1,'The loop','What a word gains'),'s05':(2,'Stopping early','When is a word ready?'),'s06':(2,'Stopping early','Stopped words are copied'),'s07':(2,'The price','Less to store, not less to do'),'s08':(3,'Section 3.1','How many rounds a sentence takes'),'s09':(4,'In short','What to remember')}
FIG={'s08':'Drawn from Figure 3'}
CH=['The idea','The rule','A closer look','In the paper','In short']
W5=['the','bat','hit','the','ball']; NEED=[1,3,2,1,2]
ry=lambda i:285+i*112      # top of a word's row
def column(t,every=.1,lit={},a=1,x=90):
    for i,s in enumerate(W5):
        with al(a if i not in lit else 1): bx(x,ry(i),210,88,s,lit.get(i,'in'),46,None,t+i*every)
def layer(x,t,seed=0,w=150,a=1,y=265,h=576,rows=9,cols=3):
    "a tall layer; its pattern of tiles is its weights"
    r=random.Random(seed*7+3)
    with al(ez(t)*a):
        box(x,y,w,h,P['w'][0],P['w'][1],4,14); g=(w-24)/cols; k=(h-24)/rows
        for i in range(rows):
            for j in range(cols): box(x+12+j*g+3,y+12+i*k+3,g-6,k-6,mix(P['w'][0],TX['w'],r.uniform(.05,.95)),None,0,5)
def rows_(x0,x1,t,c=MUT,every=0):
    for i in range(5): arrow((x0,ry(i)+44),(x1,ry(i)+44),t+i*every,c,5)
def shape(pts,c):
    if kit.G.probe or kit.G.alpha<=.003: return
    kit.ctx.new_path(); [kit.ctx.line_to(*p) for p in pts]; kit.ctx.close_path(); src(c); kit.ctx.fill()
def animal(cx,cy,k,t,c='#A99BD6'):
    "a bat, the animal"
    with al(ez(t)):
        for s in (-1,1):
            f=lambda x,y:(cx+s*x*k,cy+y*k)
            shape([f(10,-20),f(60,-62),f(120,-70),f(190,-30),f(178,38),f(150,12),f(118,46),f(88,18),f(56,52),f(10,34)],c)
            shape([f(4,-52),f(24,-84),f(30,-44)],c)
        dot(cx,cy-36*k,31*k,c); shape([(cx-28*k,cy-20*k),(cx+28*k,cy-20*k),(cx+16*k,cy+66*k),(cx-16*k,cy+66*k)],c)
        for s in (-1,1): dot(cx+s*11*k,cy-40*k,6*k,BG)
def ballbat(cx,cy,k,t,c=None):
    "a bat and a ball"
    c=c or TX['w']; r=math.radians(-28); f=lambda x,y:(cx+k*(x*math.cos(r)-y*math.sin(r)),cy+k*(x*math.sin(r)+y*math.cos(r)))
    with al(ez(t)):
        shape([f(-150,-8),f(-40,-11),f(60,-25),f(140,-27),f(140,27),f(60,25),f(-40,11),f(-150,8)],c); dot(*f(140,0),27*k,c); shape([f(-164,-17),f(-148,-17),f(-148,17),f(-164,17)],c); dot(cx+75*k,cy+62*k,30*k,INK)
def s00(b):
    T(b,['Loops:','the same layers again'],30,'Learning to reason','1807.03819','cme295.stanford.edu')
    X=1430; line([(X-140,490),(X-20,490)],MUT,6); layer(X,-1,1,150,1,400,180,3,3); line([(X+150,490),(X+290,490)],MUT,6,1,True); line([(X+215,490),(X+215,650),(X-75,650),(X-75,505)],TX['yellow'],9,1,True)
def s01(b):
    an,go,ag,cl=cue(0,'an animal'),cue(0,'Then you get'),cue(0,'So you go back'),cue(0,"Now it's"); X=[150+i*330 for i in range(5)]; u=cue(1,'only one more')
    for i,s in enumerate(W5): bx(X[i],300,300,130,s,'in',64,None,.1+i*.25)
    for i in (1,4):
        with al(ez(go if i==4 else an-.5)): box(X[i]-6,294,312,142,None,TX['yellow'],6,16)
    animal(X[1]+150,720,1.1,an,mix('#A99BD6',BG,.7*ez(cl)))
    label(X[1]+150,895,'an animal?',an+.3,'p',48); path([(X[4]+150,440),(X[4]+150,520),(X[0]-40,520),(X[0]-40,365),(X[0]-8,365)],ag,TX['yellow'],9)
    pulse([(X[0],465),(X[4]+300,465)],.2,go,TX['in'],13); pulse([(X[0],465),(X[4]+300,465)],ag+1,cl,TX['yellow'],15)
    ballbat(X[3]+80,725,1.1,cl); label(X[3]+80,895,'from a ball game!',cl+.4,'out',48)
    e_=cue(1,'new eyes'); pulse([(X[0],465),(X[4]+300,465)],e_-.5,e_+1.6,TX['in'],13); label(960,580,'one more round',u,'yellow',50,w=500); pulse([(X[4]+150,520),(X[0]-40,520),(X[0]-40,365)],u+.3,u+2.6,INK,16)
LX=lambda i:430+i*222
def out_(t,x=1755):
    for i in range(5):
        with al(ez(t+i*.06)): box(x,ry(i)+9,70,70,P['out'][0],P['out'][1],4,10)
def s02(b):
    t=cue(0,'The words go'); e=cue(0,'Each layer'); w=cue(1,'each layer has'); s=cue(1,'all of them'); q=cue(1,"But maybe")
    column(.1)
    for i in range(6): arrows=rows_(LX(i)-(120 if i==0 else 62),LX(i)-12,t+i*.45)
    rows_(LX(5)+160,1745,t+2.8); 
    for i in range(6): layer(LX(i),t+.2+i*.45,i)
    out_(e)
    for k in (0,2,4): pulse([(310,ry(k)+44),(1745,ry(k)+44)],e+.2,e+3,TX['yellow'],15)
    for i in range(6):
        with al(ez(w+.2+i*.2)*(1-ez(s,.3))): box(LX(i)-8,257,166,592,None,TX['yellow'],6,18)
    label(1055,905,'6 layers, 6 sets of weights to store',s,'w',48)
    for k in (0,2,4): pulse([(310,ry(k)+44),(1745,ry(k)+44)],q,q+2.8,TX['yellow'],15)
def s03(b):
    a,k,r,p=cue(0,"Take away"),cue(0,'What comes out'),cue(0,'same layer again'),cue(0,'Each pass')
    if G_()<b[1]-.05:
        column(-1); m=ez(a+1.2,1); x=lerp(LX(0),900,m); g=1-ez(a,.8)
        with al(g):
            for i in range(1,6): rows_(LX(i)-62,LX(i)-12,-1); layer(LX(i),-1,i)
            rows_(LX(5)+160,1745,-1)
        for i in range(5): line([(310,ry(i)+44),(x-14,ry(i)+44)],MUT,5,1,True)
        layer(x,-1,0); 
        for i in range(5): arrow((x+162,ry(i)+44),(1745,ry(i)+44),a+2.1,MUT,5)
        out_(-1); path([(1400,ry(4)+50),(1400,905),(600,905),(600,ry(4)+56)],k,TX['yellow'],10); 
        with al(ez(k)): line([(1400,ry(0)+44),(1400,ry(4)+50)],TX['yellow'],10); line([(600,ry(0)+44),(600,ry(4)+44)],TX['yellow'],10)
        label(1000,885,'one more round',p,'yellow',46,w=600); L=[(600,ry(2)+44),(1400,ry(2)+44),(1400,905),(600,905),(600,ry(2)+44)]
        pulse(L,k+.5,k+2.8,INK,17); pulse(L,r,r+2.4,INK,17); pulse(L,p+.3,p+2.7,INK,17)
    else:
        t=b[1]; h=cue(1,'But it'); q=cue(1,'What does'); column(-1); out_(-1); rows_(310,LX(0)-12,-1); rows_(LX(5)+160,1745,-1)
        for i in range(6): layer(LX(i),t+i*.25,0); label(LX(i)+75,245,f'round {i+1}',t+.1+i*.25,'yellow',40,w=210); rows_(LX(i)-62,LX(i)-12,t+i*.25) if i else None
        label(1055,905,'6 rounds, only 1 layer to store',h,'w',48); pulse([(310,ry(1)+44),(1745,ry(1)+44)],q,q+2.6,TX['yellow'],17)
LIST=[[3,1,0,2],[4,1,2,1],[5,0,4,1],[6,0,7,0]]; SH=[(.5,.5),(.35,.65),(.18,.82),(.05,.95)]
def s04(b):
    n,h,o=cue(0,'a list'),cue(0,'the animal'),cue(0,'or the bat'); lk,up,hi=cue(1,'a word looks'),cue(1,'Then its'),cue(1,'Hit and ball'); ro=cue(1,'So round'); L=G_()
    hint={1:'yellow'}; 
    if L>hi: hint.update({2:'out',4:'out'})
    if L>cue(2,"An easy word"): hint={0:'yellow',3:'yellow'}
    column(-1,0,hint,lerp(1,.4,ez(n)) if L<lk else lerp(.4,1,ez(lk)),x=150)
    for i in (0,2,3,4): path([(144,ry(i)+44),(105,ry(i)+44),(105,ry(1)+44),(142,ry(1)+44)],lk+.1,TX['yellow'],6)
    x=lambda k:450+k*350; T_=[n,up,ro-.2,ro+1.7]; k3=cue(2,'three rounds'); pulse([(450,ry(1)+110),(1780,ry(1)+110)],k3-.4,k3+1.6,TX['yellow'],15); note('Example numbers. A real list is much longer.')
    for k in range(4):
        t=T_[k]; label(x(k)+142,ry(0)+50,'start' if k==0 else f'round {k}',t,'yellow' if k else INK,44,w=300)
        for j,v in enumerate(LIST[k]):
            with al(ez(t+.1)): box(x(k)+j*72,ry(1),66,88,mix(P['out'][0],P['out'][1],v/9),P['out'][1],3,8); text(x(k)+j*72+33,ry(1)+58,str(v),40,INK,1,an='c')
        if k: arrow((x(k)-58,ry(1)+44),(x(k)-10,ry(1)+44),t,TX['yellow'],7)
        for j,(c,q) in enumerate(((P['p'][1],h),(TX['w'],o))):
            q=q if k==0 else t+.6+j*.4; H=210*SH[k][j]*ez(q,.6); X=x(k)+30+j*125; box(X,765-H,100,H,c,None,0,8); animal(X+50,825,.3,q) if j==0 else ballbat(X+50,825,.32,q)
def s05(b):
    r,a,l1,s1,z=cue(0,'After every'),cue(1,'These numbers'),cue(1,'The word'),cue(1,'so it stops'),cue(1,'Bat gets'); q=cue(2,'What happens'); X0,W_=370,1200; LIM=X0+W_*.9
    for k,(w,V,y) in enumerate((('the',[.94],330),('bat',[.2,.3,.45],610))):
        c='in' if k==0 else 'yellow'; bx(90,y,210,130,w,c,56,None,.1+k*.2)
        with al(ez(cue(0,'when to stop')+k*.3)): box(X0,y,W_,130,NEU,LINE,3,12)
        x=X0
        for i,v in enumerate(V):
            t=(l1+.6) if k==0 else [a+.3,a+.3,z+.6][i]
            if k==1 and i==0: t=r+1
            if k==0: t=r+.7
            p=ez(t,.7); box(x+4,y+6,(W_*v-8)*p,118,P['p'][0],P['p'][1],4,10); label(x+W_*v/2,y+80,f'round {i+1}',t+.3,'p',42,w=W_*v-16); x+=W_*v
        t=s1 if k==0 else z+1.4; label(1590,y+82,'stop' ,t,'out',54,'l',230)
    label(X0,290,'how ready to stop?',cue(0,'how ready'),'p',46,'l')
    with al(ez(cue(1,'the limit')-.2)): line([(LIM,300),(LIM,770)],TX['yellow'],6,1,False,[16,14]); text(LIM,820,'limit',46,TX['yellow'],1,an='c')
    with al(ez(q)): box(80,320,230,150,None,INK,5,16,[16,12])
CX=lambda r:380+r*490
def grid(T_,work=None,cp=None):
    "words by rounds. an orange layer and a new list while a word is at work, a dashed copy after it has stopped"
    for r in range(3):
        label(CX(r)+215,250,f'round {r+1}',T_[r],'yellow',44)
        for i in range(5):
            y=ry(i); x=CX(r); on=r<NEED[i]; t=T_[r]+.1
            if on:
                arrow((x-68,y+44),(x-8,y+44),t,MUT,5); bx(x,y,170,88,'layer','w',38,None,t); arrow((x+178,y+44),(x+232,y+44),t,MUT,5)
                with al(ez(t)): box(x+242,y,170,88,P['out'][0],P['out'][1],4,12); [box(x+260+j*36,y+20,26,48,mix(P['out'][0],P['out'][1],random.Random(i*9+r*3+j).uniform(.3,1)),None,0,5) for j in range(4)]
            else:
                t=(cp if cp and r==1 else t); k=NEED[i]-1
                with al(ez(t)): line([(x-68,y+44),(x+232,y+44)],MUT,5,1,True,[14,12]); box(x+242,y,170,88,None,GRB,4,12,[12,9]); [box(x+260+j*36,y+20,26,48,mix(P['gray'][0],P['gray'][1],random.Random(i*9+k*3+j).uniform(.3,1)),None,0,5) for j in range(4)]
                label(x+82,y+30,'copy',t+.2,MUT,34)
def s06(b):
    r2=cue(0,'The others go on'); c=cue(0,'From then on'); lo=cue(0,'they can still'); r3=cue(1,'After round two'); e=cue(1,'The loop ends')
    column(.1); grid([cue(0,'The two easy')-.6,r2,r3],cp=c)
    for i in (0,3): 
        with al(ez(lo)*(1-ez(b[1]-.3,.3))): box(CX(1)+234,ry(i)-8,186,104,None,TX['yellow'],5,16)
    with al(ez(e)): line([(CX(2)+440,240),(CX(2)+440,860)],TX['yellow'],8)
    label(CX(2)+440,908,'the loop ends',e+.2,'yellow',44,'r'); v,f,z=cue(1,'when every'),cue(1,'or when'),cue(1,"But a loop"); label(90,908,'every word has stopped',v,'out',42,'l'); label(640,908,'or a fixed number of rounds',f,'gray',42,'l'); pulse([(310,ry(1)-12),(CX(2)+420,ry(1)-12)],z,z+2.4,TX['yellow'],15)
def s07(b):
    if G_()<b[1]-.05:
        st,no,sx=cue(0,"It's cheaper"),cue(0,"But it isn't"),cue(0,'Six rounds')
        for k,(n,y) in enumerate((('6 layers',300),('6 rounds',590))):
            label(90,y+105,n,.1+k*.3,INK,48,'l')
            for i in range(6):
                X=360+i*145
                if k and i:
                    with al(ez(sx)*.95): layer(X,sx+i*.12,0,115,1,y,170,4,3)
                    arrow((X-28,y+85),(X-4,y+85),sx+i*.12,TX['yellow'],5)
                else: layer(X,.1+k*.3+i*.05,i,115,1,y,170,4,3)
            bx(1290,y+20,220,130,('6','1')[k],('err','out')[k],72,None,st+.4+k*.4); bx(1570,y+20,220,130,'6','err',72,None,no+.4 if k==0 else sx+.6)
        label(1400,262,'to store',st+.2,INK,44,w=260); label(1680,262,'to compute',no+.2,INK,44,w=260); label(960,880,'less to store, the same work',sx+1,'yellow',50)
    else:
        w=cue(1,'So the result'); s=cue(1,'the slowest'); column(b[1]-.3,0,{1:'yellow'} if G_()>s else {}); grid([-1]*3)
        for r in (0,1): pulse([(CX(r),895),(CX(r+1),895)],b[1]+.3+r*1.1,b[1]+1.4+r*1.1,TX['yellow'],15)
        with al(ez(w)): line([(CX(2)+440,240),(CX(2)+440,860)],TX['yellow'],8)
        label(CX(2)+440,908,'the result is ready',w+.2,'yellow',44,'r')
        with al(ez(s)): box(80,ry(1)-9,CX(2)+432-80,106,None,TX['yellow'],6,16)
        d=cue(1,'Do words'); pulse([(80,ry(0)-14),(CX(0)+420,ry(0)-14)],d,d+1.2,TX['in'],14); pulse([(80,ry(1)+99),(CX(2)+430,ry(1)+99)],d+.3,d+3,INK,14)
STORY=[('John dropped the apple.',2),('John grabbed the apple.',4),('John went to the office.',3),('Sandra went back to the bedroom.',1),('Sandra took the milk.',1),('John journeyed to the bathroom.',5)]
def s08(b):
    y=lambda i:270+i*84; t=.1; a=cue(0,'answers a'); g=cue(0,'each sentence gets'); q,sa,jo=cue(1,'The question'),cue(1,'The sentences about'),cue(1,'The ones about'); m=cue(2,'And over'); f=cue(2,'The more facts')
    for i,(s,n) in enumerate(STORY):
        J=s[0]=='J'; u=(jo+.2+[0,1,2,0,0,3][i]*.3) if J else sa+.4; bx(90,y(i),610,70,s,'in',36,None,t+i*.55)
        for k in range(n):
            with al(ez(u+k*.12,.3)): box(722+k*80,y(i),70,70,P['out' if J else 'gray'][0],P['out' if J else 'gray'][1],4,10)
        with al(ez(sa if not J else jo)*(1-ez((jo if not J else b[2])-.1,.3))): box(83,y(i)-6,624,82,None,TX['yellow'],5,14)
    bx(90,800,610,84,'Where was the apple before the bathroom?','yellow',36,None,a)
    for k in range(3):
        with al(ez(q+.3+k*.15,.3)): box(722+k*80,807,70,70,P['yellow'][0],P['yellow'][1],4,10)
    label(722,245,'rounds',g,'out',42,'l')
    c=cue(1,'In this part'); pulse([(76,y(0)),(76,y(5)+70)],c-.4,c+1.4,TX['in'],13)
    label(1500,300,'rounds on average',m+.2,'out',44,w=560); vbars(1275,800,[2.3,3.1,3.8],['1 fact','2 facts','3 facts'],'out',[f,f+.9,f+1.8],120,50,400,4)
    z=cue(2,'on average'); pulse([(1335,500),(1505,420),(1675,350)],z+.5,z+2.6,TX['yellow'],15)
    note('Part of the story in Figure 3. The averages are over all test samples (Section 3.1). The paper calls a round a “step”.')
def s09(b): short([('a loop: the same layer, again and again','w',.2),('less to store','in',cue(0,'so there')),('each word can stop when it’s ready','out',cue(0,'Each word')),('but every round still takes time','err',cue(0,'But every'))])
