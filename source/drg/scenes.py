import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
CH=['1 Introduction','2 The raw model','3.1 Two mistakes','3.2 Dr. GRPO','3.3 Questions','4 Summary']   # as in Figure 1: red = the terms that are removed, green = Dr. GRPO, blue = GRPO
kit.SEC={0:'#DDE1E8',1:TX['yellow'],2:TX['red'],3:TX['green'],4:TX['blue'],5:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Longer means better?'),'s02':(0,'Section 1','Two checks'),'s03':(1,'Section 2.1','A form for the question'),'s04':(1,'Section 2.2','Best without a form'),'s05':(1,'Section 2.3','The “aha moment” was there before'),'s06':(2,'Section 3','GRPO in short'),'s07':(2,'Section 3.1','Two extra divisions'),'s08':(2,'Section 3.1','Divided by the length'),'s09':(2,'Section 3.1','Long wrong answers get away'),'s10':(2,'Section 3.1','Divided by the spread'),'s11':(2,'Section 3.1','Hard and easy count too much'),
's12':(3,'Section 3.2','The fix'),'s14':(3,'Section 3.2','No more wild growth'),'s15':(3,'Section 3.2','Shorter wrong answers'),'s16':(2,'Section 3.1','Others have it too'),'s17':(4,'Section 3.3','Simple questions can be enough'),'s18':(4,'Section 3.4','Read math first'),'s19':(5,'In short','The recipe at work'),'s20':(5,'Section 4','Careful with big claims'),'s21':(5,'Section 4','In short')}
FIG={'s03':'Figure 3','s04':'Table 1','s05':'Figure 3','s07':'Equation 3','s09':'Figure 4','s11':'Figure 4','s12':'Figure 1','s14':'Figure 5','s15':'Figure 5','s16':'Table 2','s17':'Figure 6','s18':'Figure 7','s19':'Figure 2, Section 1','s20':'Also Section 3.3'}
def glow(x,y,w,h,t,d=1.3,c=INK):
    "a frame that lights up around the part that is spoken about, and goes away again"
    with al(ez(t,.4)*(1-ez(t+d,.4))): box(x-12,y-12,w+24,h+24,None,c,6,20)
FO=[('score − average','green'),'÷',('length','red'),'÷',('spread','red')]
def spots(items,sz,W=1740,x=90,gap=16):
    "left edge and width of each part of formula(): the same sums as there"
    ws=[tw(i,sz+8,1)+8 if isinstance(i,str) else tw(i[0],sz,1)+54 for i in items]; X=x+(W-sum(ws)-gap*(len(ws)-1))/2; O=[]
    for w in ws: O.append((X,w)); X+=w+gap
    return O
def lines_(x,y,w,n,t,c,every=.05,h=18,g=34,seed=0):
    r=random.Random(seed)
    for i in range(n):
        with al(ez(t+i*every)): box(x,y+i*g,w*(.7+.3*r.random()),h,P[c][1],None,0,8)
def s00(b):
    title_slide(b[0],['Understanding','R1-Zero-Like Training'],['A Critical Perspective'],'Liu, Chen, Li, Qi, Pang, Du, Lee, Lin','Sea AI Lab, National University of Singapore  ·  March 2025',[('Paper','arxiv.org/abs/2503.20783'),('Code','github.com/sail-sg/understand-r1-zero')])
    bx(1420,240,400,140,'÷ length','red',52,None,-1); bx(1420,420,400,140,'÷ spread','red',52,None,-1); strike(1420,240,400,140,-1); strike(1420,420,400,140,-1)
def s01(b):
    bx(90,270,400,180,'raw model','yellow',50,None,.1); arrow((505,360),(605,360),cue(0,'practices')); bx(625,270,460,180,'practice','blue',50,'hard questions',cue(0,'practices')); arrow((1100,360),(1200,360),cue(0,'starts to')); bx(1220,270,560,180,'R1-Zero','green',50,'starts to think',cue(0,'starts to'))
    t=cue(0,'longer and')
    for i in range(5):
        w=200+i*340; 
        with al(ez(t+i*.35)): box(90,540+i*50,w,30,P['blue'][1],None,0,10)
    label(1420,580,'better thinking?',cue(0,'Many took'),'yellow',54,w=760)
    glow(90,540,1560,230,cue(0,"This paper isn't"),1.4,P['yellow'][1])
def s02(b):
    bx(90,260,840,480,'the model at the start','yellow',56,'What can it already do?',cue(0,'First')-.4 if 0 else .1); bx(990,260,840,480,'the practice','blue',56,'Does it do what it should?',cue(0,'And second')-.1)
    glow(90,260,840,480,cue(0,'what can'),1.2,P['yellow'][1]); glow(990,260,840,480,cue(0,'does the method')+.6,1.2,P['blue'][1]); glow(90,260,840,480,cue(1,'the raw'),1.4,P['yellow'][1])
def s03(b):
    with al(ez(.1)): box(90,240,1740,110,NEU,LINE,2,14); text(130,310,'What is 7 × 8?',48,INK,1)
    t=cue(0,'it may simply'); bx(90,410,400,150,'raw model','yellow',46,None,.5); arrow((505,485),(600,485),t); label(640,500,'What is 8 × 8? What is 9 × 8? …',t,'red',46,'l')
    t=cue(0,'So you put')
    with al(ez(t)): box(90,630,1080,190,P['yellow'][0],P['yellow'][1],3,14)
    label(130,695,'The user asks a question.',t+.2,'yellow',42,'l'); label(130,770,'User: What is 7 × 8?  Assistant:',t+.5,INK,42,'l',1000); arrow((1190,725),(1300,725),cue(0,'Then it')); bx(1320,650,500,150,'56','green',70,None,cue(0,'Then it')); note('A shortened example.')
    glow(90,630,1080,190,b[1]-1.3,1.1,P['yellow'][1]); glow(90,630,1080,190,cue(1,"But not every")+.2,.9)
def s04(b):
    hbars([('no template',38.2,'green',cue(0,'without any'),'38%'),('Qwen template',26.5,'gray',.9,'27%'),('examples first',23.8,'gray',1.7,'24%'),('R1 template',0,'gray',2.5,'0%')],y=250,x=520,W=900,h=90,gap=122,size=44,vsize=50); label(960,825,'maybe it already saw many questions with answers?',cue(0,'The authors'),'yellow',44); note('Average over five math tests, Qwen2.5-Math with 7 billion weights.')
    glow(180,250,1480,90,cue(0,'a surprise'),1.2,P['green'][1]); glow(380,775,1160,70,cue(0,'questions with')+.3,1.4,P['yellow'][1]); glow(180,250,1480,90,b[1]-1.4,1,P['green'][1]); glow(180,250,1480,90,cue(1,'more than'),1.2,P['green'][1])
def s05(b):
    bx(90,270,820,210,'“wait …”  “aha!”','purple',60,None,.1); label(500,540,'before the practice',cue(0,"it's already"),'yellow',50); lines_(960,290,850,5,cue(0,'Even in'),'yellow',.15); label(1385,540,'DeepSeek’s own raw model',cue(0,'Even in')+.4,'yellow',46,w=880)
    bx(90,650,820,170,'checks itself more often','purple',46,None,cue(1,'checking')); label(960,755,'≠',cue(1,"didn't"),'red',80); bx(1010,650,820,170,'more right answers','green',46,None,cue(1,"didn't"))
    glow(970,280,840,190,b[1]-2,1.3,P['yellow'][1]); glow(90,270,820,210,cue(0,'stops and'),1.2,P['purple'][1]); glow(90,650,1740,170,cue(1,'So what'),1.5)
def group(V,y,t,x0=640,g=280,w=150,h=170):
    for i,v in enumerate(V): page(x0+i*g,y,w,h,t+i*.12,'green' if v else 'red',4,i)
def s06(b):
    group([1,0,0,1],235,.4); label(90,330,'one question',.1,sz=46,an='l')
    for r,(n,V,c,w) in enumerate((('score',['1','0','0','1'],'blue','From each'),('minus average',['+½','−½','−½','+½'],'green','you subtract'))):
        t=cue(0,w); label(90,530+r*130,n,t,c,46,'l'); [label(715+k*280,530+r*130,v,t+.2+k*.1,('green' if '+' in v else 'red' if '−' in v else c),60) for k,v in enumerate(V)]
    label(1135,830,'better or worse than expected?',cue(0,'That tells'),'yellow',48)
    glow(745,785,780,65,b[1]-2.9,.9,P['yellow'][1]); glow(600,235,1060,190,cue(0,'several times'),1); glow(620,565,1080,120,b[1]-1.3,1.2,P['green'][1]); glow(620,565,1080,120,cue(1,'But GRPO'),1.2,P['red'][1])
def s07(b):
    q=[.1,cue(0,'by the length'),cue(0,'by the length'),cue(0,'by the spread'),cue(0,'by the spread')]; Z=spots(FO,72)
    for it,(x,w),t in zip(FO,Z,q):
        with al(ez(t)):
            if isinstance(it,str): text(x+w/2,300+75+30,it,80,INK,1,an='c')
            else: box(x,300,w,150,P[it[1]][0],P[it[1]][1],3,12); text(x+w/2,300+75+26,it[0],72,INK,1,an='c')
    for k,n,w in ((2,'of the answer','of the answer'),(4,'of the scores','of the scores')): label(Z[k][0]+Z[k][1]/2,520,n,cue(0,w),'red',44,w=330)
    label(960,720,'both cause a problem',cue(0,'both cause'),'red',60); glow(Z[2][0],300,Z[2][1],150,cue(1,"The first one"),1.4)
def squares(x,y,n,cols,t,c,s=16,g=5,a=1):
    with al(a):
        for i in range(n):
            with al(a*ez(t+i*.002)): box(x+(i%cols)*(s+g),y+(i//cols)*(s+g),s,s,P[c][1],None,0,2)
def s08(b):
    bx(90,250,330,110,'penalty: −1','red',44,None,.1); label(90,500,'100 words',cue(0,'In a short'),INK,42,'l'); squares(420,430,100,10,cue(0,'In a short'),'red',14,4); label(720,520,'each word:  −1/100',cue(0,'a clear'),'red',56,'l')
    t=cue(0,'In a long'); label(90,760,'1,000 words',t,INK,42,'l'); squares(420,660,1000,72,t,'red',9,3) if 0 else squares(420,660,1000,50,t,'red',7,3); label(1000,770,'each word:  −1/1000',cue(0,'only a tiny'),'orange',56,'l')
    glow(90,250,330,110,cue(0,'is shared'),1.1,P['red'][1]); glow(410,650,1330,190,b[1]-1.2,1.2,P['orange'][1]); glow(410,650,1330,190,cue(1,'the model'),1.1,P['orange'][1]); note('A made-up example.')
def s09(b):
    for i,(s,w,c,th,wd) in enumerate((('wrong, short',300,'red',26,'So a long'),('wrong, long',1300,'red',6,'So a long'),('right, short',300,'green',26,'short ones'),('right, long',1300,'green',6,'short ones'))):
        y=240+i*140; t=cue(0,wd)-.6+.6*(i%2) if i>1 else .1+i*.7; label(90,y+60,s,t,c,42,'l')
        with al(ez(t)): box(440,y+15,w,60,P[c][0],P[c][1],3,10)
        up=c=='green'; 
        for k in range(3 if w<400 else 9): x=510+k*(80 if w<400 else 140); line([(x,y+110 if up else y+75),(x,y+75 if up else y+110)],P[c][1],th/1.6,ez(t+.3),False)
    label(960,850,'when unsure, writing a lot pays',cue(0,'it pays'),'red',50); note('The thickness of the marks shows how strongly each word is pushed.')
    glow(90,365,1680,115,cue(0,'hardly punished'),1.1,P['red'][1]); glow(90,365,1680,115,cue(0,'it pays'),1.4,P['red'][1]); glow(90,365,1680,115,b[1]-1.1,1.2,P['red'][1])
def s10(b):
    for r,(k,sp,f,w,wf) in enumerate(((4,'0.5','× 2','In this','stronger'),(1,'0.33','× 3','Here, only','even stronger'))):
        y=270+r*270; t=cue(r,w)
        for i in range(8): page(90+i*100,y,82,110,t+i*.05,'green' if i<k else 'red',3,i)
        label(1010,y+75,'spread '+sp,cue(r,'the spread'),'blue',50,'l'); label(1560,y+85,f,cue(r,wf),'red',90,w=300)
    label(1560,215+0,'signal',cue(0,'the signal')-.2,'red',40,w=300); note('Spread = standard deviation. For 1 of 8 it is 0.33, and 1 ÷ 0.33 = 3.')
    glow(1410,268,300,130,b[1]-1,.9,P['red'][1]); glow(1410,538,300,130,cue(1,'Which'),1.4,P['red'][1])
def s11(b):
    F=chart(330,760,1700,260,'share of right answers','weight of the question',.1,[('very hard',.04),('middle',.5),('very easy',.96)]); f=lambda p:min(1,.16/math.sqrt(p*(1-p)))
    pts=[(i/60,f(i/60)*.92/.82 if 0 else f(i/60)) for i in range(2,59)]; curve([F(*p) for p in pts],P['red'][1],cue(0,'They count')-1,2.2,10); line([F(0,.32),F(1,.32)],P['green'][1],8,ez(cue(0,"That's only")),dash=[18,12]); label(1000,F(0,.17)[1],'wanted: all the same',cue(0,"That's only"),'green',44)
    D=[F(*p) for p in pts]; [dot(*F(x,f(x)),16,TX['red']) for x,w in ((2/60,'very hard'),(58/60,'very easy')) if kit.G.T>cue(0,w)]; ez(cue(0,'very hard'),.2); ez(cue(0,'very easy'),.2); pulse(D,b[1]-1,b[1]+1.4,TX['red'],14)
def s16(b):
    for i,n in enumerate(('trl','OpenRLHF','verl','SimpleRL-Zero','Open-Reasoner-Zero')):
        x=90+(i%3)*590; y=280+(i//3)*230; t=.1 if i==0 else cue(0,'in other')+(i-1)*.8; bx(x,y,550,180,n,'gray',48,None,t); 
        with al(ez(cue(0,'had it')+i*.12)): dot(x+510,y+36,25,P['red'][1]); text(x+510,y+48,'!',36,BG,1,an='c')
    label(960,810,'÷ length',cue(0,'had it'),'red',56); note('State of the programs at the time of the paper.')
    glow(840,755,240,75,cue(1,'So how'),1.4,P['red'][1])
def s12(b):
    formula(300,FO,-1,150,72); Z=spots(FO,72); t=cue(0,'leave out'); [strike(Z[k][0]-14,300,Z[k][1]+28,150,t+j*.5) for j,k in enumerate((2,4))]
    label(960,640,'Dr. GRPO',cue(0,'The new'),'green',110); label(960,750,'GRPO done right',cue(0,'done right')-.3,'green',54); glow(Z[0][0],300,Z[0][1],150,b[1]-1.2,1.4,P['green'][1])
def s14(b):
    F=chart(230,780,1230,270,'practice →','length of the answers',.1); curve([F(i/30,.12+.8*(i/30)**1.1) for i in range(31)],P['blue'][1],cue(0,'With GRPO'),1.8,10); curve([F(i/30,.12+.33*(1-math.exp(-2.2*i/30))) for i in range(31)],P['green'][1],cue(0,'With Dr.'),1.6,10); label(1260,F(0,.92)[1]+14,'GRPO',cue(0,'With GRPO')+1.2,'blue',54,'l'); label(1260,F(0,.41)[1]+14,'Dr. GRPO',cue(0,'With Dr.')+1,'green',54,'l'); note('Sketched curves after Figure 5.')
    pulse([F(i/30,.12+.8*(i/30)**1.1) for i in range(31)],cue(0,'even when'),cue(0,'With Dr.')-.3,TX['blue'],15); pulse([F(i/30,.12+.8*(i/30)**1.1) for i in range(31)],b[1]-1.6,b[1]+.4,TX['blue'],15); pulse([F(i/30,.12+.33*(1-math.exp(-2.2*i/30))) for i in range(31)],b[1]-1.6,b[1]+.4,TX['green'],15); glow(1255,F(0,.41)[1]-45,280,75,cue(1,'Which'),1.4,P['green'][1])
def s15(b):
    label(90,300,'wrong answers',.1,'red',46,'l'); 
    for i,(n,w,c,wd) in enumerate((('GRPO',1200,'blue','Wrong answers'),('Dr. GRPO',620,'green','in particular'))):
        t=cue(0,'Wrong') if i==0 else cue(0,'in particular'); y=340+i*130; label(90,y+68,n,t,c,44,'l')
        with al(ez(t)): box(420,y+10,w*ez(t,.8),90,P[c][1],None,0,10)
    label(90,690,'accuracy',cue(0,'the accuracy'),sz=46,an='l')
    for i,(n,c) in enumerate((('GRPO','blue'),('Dr. GRPO','green'))):
        t=cue(0,'the accuracy')+i*.3
        with al(ez(t)): box(420,650+i*85,700*ez(t,.6),65,P[c][1],None,0,8)
    label(1500,740,'about the same',cue(0,'about the same'),sz=48,w=600); label(1100,540,'much shorter',cue(0,'in particular')+.6,'green',44,'l'); note('A sketch of Figure 5, without exact numbers.')
    g=cue(0,'a side effect'); w1=420+620; q=ez(g-.6,.5)
    with al(q): box(w1,350,580,90,None,TX['red'],4,10,[12,10]); text(w1+290,410,'side effect',44,BG,1,an='c')
    glow(420,650,700,150,b[1]-.9,1.1,P['green'][1])
def s17(b):
    bx(90,260,560,170,'school questions','yellow',48,'simple',.1); path([(665,345),(850,345)],cue(0,'even simple'),P['yellow'][1],12); bx(870,260,430,170,'practice','blue',48,None,cue(0,'even simple')); path([(1315,345),(1420,345)],cue(0,'They nearly'),P['green'][1],12); bx(1440,260,390,170,'hard tests','green',46,None,cue(0,'They nearly'))
    t=cue(0,'nearly double')
    for i,(h,c,n) in enumerate(((150,'gray','before'),(280,'green','after'))):
        with al(ez(t+i*.4)): box(400+i*230,810-h,170,h,P[c][1],None,0,8)
        label(485+i*230,865,n,t+i*.4,c,40)
    label(1330,680,'brings out what is already there',cue(1,'It seems'),'yellow',46,w=900); note('Bars: a sketch of Figure 6, right.')
    glow(630,530,170,268,b[1]-1,1.2,P['green'][1]); glow(870,260,430,170,cue(1,'And if'),1.5,P['blue'][1])
def s18(b):
    F=chart(230,780,1130,270,'practice →','math score',.1); curve([F(i/30,.10+.10*(1-math.exp(-4*i/30))) for i in range(31)],P['gray'][1],cue(0,'practice alone'),1.4,10); curve([F(i/30,.16+.62*(1-math.exp(-3.4*i/30))) for i in range(31)],P['green'][1],cue(0,'the practice brings')-.6,1.6,10); label(1170,F(0,.2)[1]+14,'practice alone',cue(0,'practice alone')+1,'gray',48,'l'); label(1170,F(0,.76)[1]+14,'math text first',cue(0,'the practice brings')+.6,'green',48,'l'); note('Sketched curves after Figure 7, left.')
    glow(1160,F(0,.76)[1]-40,440,80,b[1]-1,1,P['green'][1]); label(1170,770,'good raw model',cue(1,'a good'),'yellow',42,'l'); label(1170,840,'+ no side effects',cue(1,'a method'),'green',42,'l')
def s19(b):
    for i,(v,n,c,w) in enumerate((('43%','of the problems','green','On a hard'),('7 billion','weights','yellow','a fairly'),('27 hours','on 8 graphics cards','blue','the training'))):
        t=cue(0,w)-.2 if i else .1; bx(90+i*590,260,550,300,v,c,84,n,t)
    hb=[('this recipe',43.3,'green',cue(0,'does better')),('best of the others',27.6,'gray',cue(0,'does better')+.6)]
    glow(1270,260,550,300,cue(0,'little more'),1.4,P['blue'][1])
    hbars([(n,v,c,t,'%.1f%%'%v) for n,v,c,t in hb],y=620,x=560,W=900,h=80,gap=110,size=42,vsize=46); glow(180,620,1500,80,cue(1,'What does'),1.5,P['green'][1]); note('AIME 2024, models with 7 billion weights, Figure 2.')
    pulse([(300,905),(1620,905)],b[0]+1.3,b[0]+3.2,TX['yellow'],12)
def s20(b):
    label(960,290,'what looked like progress from practice',.1,sz=50); X=[90,690,1230,1830]; T_=[cue(0,'Some of the skill'),cue(0,'And some'),cue(0,'not from')+.6]
    with al(ez(.1)): box(90,340,1740,170,P['gray'][0],P['gray'][1],3,14)
    for i,(c,a,d) in enumerate((('yellow','already there','in the raw model'),('red','side effect','of the method'),('green','real gain','from practice'))):
        bx(X[i]+(6 if i else 0),340,X[i+1]-X[i]-(12 if i<2 else 6),170,a,c,54,None,T_[i]); label((X[i]+X[i+1])/2,590,d,T_[i]+.3,c,42,w=520)
    label(960,770,'careful with big claims',cue(0,'Be careful'),'purple',60); note('A sketch: the paper does not measure how large each part is.')
def s21(b):
    bx(90,300,780,170,'look at the raw model first','yellow',48,None,.1); bx(960,300,410,170,'÷ length','red',52,None,cue(0,"don't divide")); bx(1420,300,410,170,'÷ spread','red',52,None,cue(0,'or by the')); strike(960,300,410,170,cue(0,"don't divide")+.6); strike(1420,300,410,170,cue(0,'or by the')+.5)
    label(960,660,'less is more',cue(0,'less is'),'green',80); label(960,810,'arxiv.org/abs/2503.20783',cue(0,'less is')+.3,TEAL,40)
    glow(90,300,780,170,cue(0,'already do'),1,P['yellow'][1])
