import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('pink','#3D1A2E','#F0529C','#FF8FC2'); color('teal','#123033','#4FA3A5','#8FD3D3')
CH=['1 Introduction','3 Tasks','4 Imitate','5 Compare','6 Practice','7 Results']   # as in Figures 1 and 18: pink = the recipe's steps and the reward, teal = the model
kit.SEC={0:'#DDE1E8',1:TX['yellow'],2:TX['teal'],3:TX['purple'],4:TX['pink'],5:TX['green']}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Post-training'),'s02':(0,'Section 1','Everything is open'),'s03':(0,'Section 2','Four stages'),'s04':(1,'Section 2.1','Start with the skills'),'s05':(1,'Section 3.1','Collect and write tasks'),'s06':(1,'Section 3.2','No test questions'),'s07':(2,'Section 4.1','Stage 2: imitate'),'s08':(3,'Section 5.2','Stage 3: compare'),'s09':(4,'Section 6','Stage 4: points from a program'),'s10':(4,'Section 6.1','An example'),'s12':(4,'Section 6.1','Checkable instructions'),'s13':(4,'Section 6.2','Not too far'),'s14':(4,'Section 6.2','Only the program'),
's15':(5,'Section 7.4','What each stage brings'),'s16':(5,'Results','Compared with others'),'s17':(5,'Section 8.1','At a huge size'),'s18':(5,'Section 8.3','What is missing'),'s19':(5,'In short','The whole recipe')}
FIG={'s03':'Figure 1, Section 2.3','s04':'Figure 1, Table 3','s08':'Figure 7','s09':'Figure 18','s13':'Figure 21','s14':'Figure 22','s15':'Tables 25, 31','s16':'Table 2, Section 2.4','s12':'Table 22'}
def glow(x,y,w,h,t,d=1.3,c=INK):
    "a frame that lights up around the part that is spoken about, and goes away again"
    with al(ez(t,.4)*(1-ez(t+d,.4))): box(x-12,y-12,w+24,h+24,None,c,6,20)
ST=[('collect','tasks','yellow'),('imitate','good answers','teal'),('compare','pairs of answers','purple'),('practice','checked by a program','pink')]
def s00(b):
    title_slide(b[0],['Tülu 3'],['Pushing Frontiers in Open','Language Model Post-Training'],'Lambert, Morrison, Pyatkin, Huang, Ivison, and others','Allen Institute for AI, University of Washington  ·  November 2024',[('Paper','arxiv.org/abs/2411.15124'),('Code','github.com/allenai/open-instruct')])
    for i,(a,_,c) in enumerate(ST): bx(1470,180+i*130,340,105,a,c,46,None,-1)
def s01(b):
    bx(90,300,460,190,'raw model','gray',52,'continues text',.1); arrow((570,395),(690,395),cue(0,'The next')); bx(710,300,460,190,'post-training','pink',52,None,cue(0,'post-training')); arrow((1190,395),(1310,395),cue(0,"That's where")); bx(1330,300,490,190,'assistant','teal',52,None,cue(0,"That's where")+.2); [label(1575,(230,535,580)[k] if k else 270,x,cue(0,w),'teal',36,w=480) for k,(x,w) in enumerate((('follows instructions','to follow'),('does math','do math'),('stays safe','stay safe')))]
    for i,(s,d,c,w) in enumerate((('best models','recipe mostly secret','red','mostly secret'),('open recipes','simpler, lagged behind','yellow','Open recipes'))): bx(90+i*890,640,840,190,s,c,52,d,cue(1,'The best') if i==0 else cue(1,w)-.3); 
    glow(90,640,840,190,cue(1,'But their'),1,P['red'][1]); lock(850,730,cue(1,'mostly secret'),'red'); glow(980,640,840,190,cue(1,'and lagged'),.7,P['yellow'][1]); glow(980,640,840,190,cue(1,"So the open"),1.2,P['yellow'][1])
def s02(b):
    for i,(s,c,w) in enumerate((('data','yellow','the data'),('code','blue','the code'),('tests','purple','the tests'),('models','teal','the finished'))): bx(90+i*445,330,405,330,s,c,68,None,cue(0,w)-.2 if i else .1); lock(290+i*445,320,cue(0,w),c,True)
    label(960,820,'their recipe?',cue(0,'So what'),'pink',60)
def s03(b):
    for i,((a,d,c),w) in enumerate(zip(ST,('First','Second','Third','fourth'))):
        t=cue(0,w)-.2 if i else .1; bx(90+i*450,330,390,420,a,c,64,d,t); 
        with al(ez(t)): dot(285+i*450,392,36,P[c][1]); text(285+i*450,407,str(i+1),42,BG,1,an='c')
        if i: arrow((485+(i-1)*450,540),(535+(i-1)*450,540),t)
    glow(1440,330,390,420,cue(0,'can check'),.8,P['pink'][1]); [glow(90+i*450,330,390,420,b[1]-1.5+i*.45,.3) for i in range(4)]; glow(90,330,390,420,cue(1,"First, the"),1.5,P['yellow'][1])
def s04(b):
    K=[('knowledge','Knowledge'),('reasoning','reasoning'),('math','math'),('coding','coding'),('instructions','following'),('safety','safety')]
    V=[.7,.6,.35,.75,.5,.9]
    for i,(k,w) in enumerate(K):
        y=235+i*108; bx(90,y,460,90,k,'yellow',44,None,cue(0,w) if i else .1); t=cue(0,'they pick'); 
        with al(ez(t+i*.1)): box(600,y+22,1000,46,P['gray'][0],LINE,2,8)
        t2=cue(0,'where the')-.4+i*.1; q=ez(t2,.8)
        with al(ez(t2)): box(600,y+22,1000*V[i]*q,46,P['red' if V[i]<.55 else 'green'][1],None,0,8)
        if V[i]<.55: label(1710,y+60,'weak',cue(0,'still weak')-.2,'red',40,w=240)
    note('The bars are only an example.')
    [glow(90,235+i*108,1720,90,cue(1,'But where')+k*.9,1.2,P['red'][1]) for k,i in enumerate((2,4))]
def s05(b):
    bx(90,300,440,190,'public sources','gray',46,None,.1); [page(610+i*85,310,70,95,cue(0,'public')+.4+i*.12,'gray',3,i) for i in range(13)]; [page(610+i*85,420,70,95,cue(0,'public')+.8+i*.12,'gray',3,i+20) for i in range(8)]
    [page(610+(8+i)*85,420,70,95,cue(0,'new ones')+i*.15,'yellow',3,i+30) for i in range(5)]; label(1500,580,'new ones',cue(0,'new ones'),'yellow',42)
    for i,(n,q,w) in enumerate((('nurse','Plan my night shifts.','A nurse'),('pilot','Explain this weather map.','a pilot'))):
        t=cue(1,w); x=200+i*840; person(x,670,46,t,'yellow'); label(x,810,n,t,'yellow',40)
        with al(ez(t+.3)): box(x+90,640,640,110,NEU,LINE,2,14); text(x+120,710,q,40,INK)
    label(960,885,'about 250,000 personas',cue(1,'than a pilot')+.6,'yellow',50); note('The example questions are made up.')
    glow(1282,412,425,112,b[1]-1.3,1,P['yellow'][1]); glow(605,300,1100,220,cue(2,'a lot'),1.2,P['yellow'][1]); [glow(610+i*85,y,70,95,cue(2,'some of them')+k*.35,1.2,P['red'][1]) for k,(i,y) in enumerate(((3,310),(6,420),(9,310)))]
def s06(b):
    label(420,265,'training data',.1,'yellow',46); label(1500,265,'test',.1,'purple',46)
    bad={(1,2),(2,4),(3,1)}; o=cue(0,'take out')
    for r in range(4):
        for c in range(6):
            x,y=100+c*112,300+r*130; h=(r,c) in bad
            with al(1-.75*ez(o+.6) if h else 1): page(x,y,90,112,.1+(r+c)*.05,'red' if h and kit.G.T>cue(0,'compare the')+.6 else 'gray',3,r*6+c)
            if h: strike(x,y,90,112,o)
    [page(1300+c*140,320+r*150,110,130,.2+(r+c)*.08,'purple',3,40+r*3+c) for r in range(3) for c in range(3)]
    t=cue(0,'compare the'); path([(1270,540),(800,540)],t,P['purple'][1],10); label(1035,510,'same text?',t+.3,'purple',44); label(1500,850,'skill, not memory',cue(0,'not skill')-.4,'green',50); label(430,880,'overlap removed',o,'red',44)
    glow(100,300,650,502,cue(1,'clean')-.3,1.6,P['green'][1])
def eggs(y,t):
    with al(ez(t)): box(90,y,1740,110,NEU,P['yellow'][1],3,14); text(130,y+70,'A box holds 12 eggs. How many are in 8 boxes?',46,TX['yellow'],1)
def s07(b):
    if kit.G.T<b[1]-.05:
        eggs(235,cue(0,'Say a box')); pulse([(1340,770),(1800,770)],cue(0,'sees a task'),cue(0,'sees a task')+2,INK,14); t=cue(0,'The model learns'); g=cue(0,'a good answer')
        label(120,440,'a good answer',g,'green',42,'l')
        with al(ez(g)): box(90,470,900,300,P['green'][0],P['green'][1],3,14)
        for i,s in enumerate(('One box has 12 eggs.','8 × 12 = 96','The answer is 96.')): label(130,550+i*80,s,cue(0,'8 boxes')+.2+i*.4,INK,46,'l')
        bx(1350,500,440,240,'model','teal',60,None,.3); arrow((1010,620),(1330,620),t,P['teal'][1],9); label(1170,590,'imitate',t,'teal',44); [pulse([(1010,620),(1330,620)],b[1]-2.6+k*1.3,b[1]-1.4+k*1.3,INK,14) for k in range(2)]; return
    for i,(k,c) in enumerate((('math','blue'),('coding','green'),('instructions','yellow'),('safety','red'))):
        y=250+i*140; u=cue(1,'First, they'); page(100,y,90,110,b[1]+.3+i*.4,c,3,i); arrow((205,y+55),(300,y+55),u+i*.4); bx(320,y,440,110,k,c,44,None,b[1]+.3+i*.4); path([(775,y+55),(1000,y+55),(1000,520),(1110,520)],cue(2,'they blend')+i*.2,P[c][1],6)
    label(540,880,'one specialist for each',cue(1,'a specialist'),'gray',42); bx(1130,400,640,240,'one model','teal',60,'closer to all of them',cue(2,'one model')); note('Four skills as an example.')
    glow(320,250,440,530,cue(1,'That shows'),1.2); q=cue(2,"But it should"); bx(1150,700,280,130,'answer 1','gray',44,None,q); bx(1470,700,280,130,'answer 2','gray',44,None,q+.5)
    pulse([(300,905),(1620,905)],b[2]+8.1,b[2]+10.1,TX['yellow'],12)
def s08(b):
    if kit.G.T<b[2]-.05:
        pulse([(90,410),(240,410),(240,590),(90,590),(90,410)],2,4,P['yellow'][1],14)
        page(100,420,130,160,.1,'yellow',4,2); label(165,640,'12 eggs,',.1,'yellow',38); label(165,690,'8 boxes',.1,'yellow',38)
        R=[('model 1','8 × 12 = 96',4.5),('model 2','96',3.8),('model 3','8 + 12 = 20',2.2),('Tülu','96 eggs',4.1)]; f=cue(0,'four models'); r=cue(1,'rates them')
        for i,(n,a,v) in enumerate(R):
            y=235+i*155; t=cue(0,'Tülu itself')-.5 if i==3 else f-.2+i*.45; line([(245,500),(330,y+60)],P['gray'][1],4,ez(t)); bx(350,y,280,120,n,'teal' if i==3 else 'gray',44,None,t); arrow((645,y+60),(710,y+60),t+.2)
            c='green' if i==0 and kit.G.T>cue(1,'The best') else 'red' if i==2 and kit.G.T>cue(1,'a weaker') else 'gray'
            bx(730,y,400,120,a,c,48,None,t+.3); label(1230,y+80,str(v),r+i*.35,'purple',54)
        label(1230,215,'1 to 5',r-.3,'purple',34); label(1540,315,'preferred',cue(1,'The best')+.3,'green',56); label(1540,625,'rejected',cue(1,'a weaker')+.4,'red',56); note('Made-up answers and ratings.')
    else:
        for i,(c,s,a,w,d) in enumerate((('green','more likely','8 × 12 = 96','more likely',1),('red','less likely','8 + 12 = 20','less likely',-1))):
            x=480+i*960; t=cue(2,w); bx(x-240,280,480,170,a,c,56,None,b[2]-.2); line([(x,700 if d>0 else 500),(x,500 if d>0 else 700)],P[c][1],24,ez(t),True); label(x,790,s,t,c,56)
        label(960,390,'DPO',cue(2,'DPO'),'purple',72); label(960,890,'354,192 pairs',cue(2,'many such'),'gray',40); bx(780,520,360,150,'judge model','purple',44,'gave the rating',cue(3,'the rating'))
    strike(780,520,360,150,cue(3,"Some answers")) if kit.G.T>b[3] else None
def s09(b):
    bx(90,560,330,170,'task','yellow',52,None,.1); arrow((435,645),(585,645),.4); bx(605,560,470,170,'model','teal',56,None,.3); t=cue(0,'a simple program')
    path([(1090,645),(1480,645),(1480,475)],cue(0,'writes'),P['teal'][1],8); label(1610,620,'answer',cue(0,'writes'),'teal',46)
    if kit.G.T<t+.4: bx(1230,290,500,170,'judge model','purple',46,None,-1)
    if kit.G.T>=t-.1: bx(1230,290,500,170,'program','pink',56,None,t)
    r=cue(0,'Is it right'); path([(1215,375),(840,375),(840,545)],r+.5,P['pink'][1],10); label(530,350,'right: 10 points',cue(0,'10 points')-.3,'green',50); label(530,430,'wrong: 0 points',cue(0,'If not'),'red',50); label(960,860,'RLVR: rewards that can be verified',cue(1,'verifiable'),'pink',54)
    q=cue(1,'This is'); [pulse(p,q+k*1.0,q+k*1.0+1.0,INK,14) for k,p in enumerate(([(435,645),(585,645)],[(1090,645),(1480,645),(1480,475)],[(1215,375),(840,375),(840,545)]))]; glow(1230,290,500,170,cue(1,'So how'),1.8)
def s10(b):
    eggs(235,-1)
    t=cue(0,'The model writes')
    with al(ez(t)): box(90,390,900,330,P['teal'][0],P['teal'][1],3,14)
    for i,s in enumerate(('One box has 12 eggs.','8 × 12 = 96')): label(130,470+i*80,s,t+.3+i*.6,INK,46,'l')
    label(130,660,'The answer is 96.',cue(0,'and ends'),'teal',54,'l')
    t=cue(1,'takes the last'); path([(1005,640),(1190,640)],t,P['pink'][1],10); bx(1210,570,260,140,'96','pink',70,None,t); label(1340,540,'last number',t,'pink',38)
    t=cue(1,'compares'); bx(1570,570,260,140,'96','yellow',70,None,t); label(1700,540,'solution',t+.3,'yellow',38); label(1520,665,'=',cue(1,'They match'),'green',70); label(1520,840,'10 points',cue(1,'10 points'),'green',70)
    glow(1210,570,260,140,cue(1,'But what'),1.8)
def s12(b):
    with al(ez(.1)): box(90,235,1000,110,NEU,P['yellow'][1],3,14); text(130,305,'Write exactly three paragraphs.',46,TX['yellow'],1)
    t=cue(0,'can count')
    v=cue(0,'Say you')
    with al(ez(v)): box(90,390,1000,430,P['teal'][0],P['teal'][1],3,14)
    for k in range(3):
        for j in range(3):
            with al(ez(v+.3+k*.4+j*.1)): box(130,425+k*130+j*30,(820,780,500)[j],16,P['teal'][1],None,0,8)
        with al(ez(t+k*.4)): dot(1020,460+k*130,32,P['pink'][1]); text(1020,474+k*130,str(k+1),40,BG,1,an='c')
    label(1480,305,'three: right',t+1.3,'green',54)
    h=cue(1,'instructions'); m=cue(1,'The other')
    bx(1240,430,480,170,'instructions','pink',50,'14,973',h); bx(1240,620,480,170,'math','blue',50,'14,973',m); label(1480,860,'all practice tasks',m+.6,'gray',38)
    glow(1240,430,480,360,cue(1,'So how'),1.6)
def s13(b):
    p=cue(0,'PPO'); label(1540,330,'more points:',cue(0,'Answers that'),'pink',46,w=560); label(1540,390,'more likely',cue(0,'more likely')-.3,'pink',46,w=560); label(1540,490,'PPO: small steps',p,'teal',46,w=560)
    F=chart(230,780,1230,270,'distance from the starting model','average over all skills',.1); t=cue(1,'If the penalty'); g=cue(1,'keeps the'); q=cue(1,'too much')
    C_=[F(i/20,.8-.6*(i/20)**1.8) for i in range(21)]
    with al(ez(g)): box(F(0,0)[0],F(0,1)[1],350,F(0,0)[1]-F(0,1)[1],P['green'][0],P['green'][1],3,8)
    with al(ez(.4)): dot(*C_[0],16,TX['teal'])
    curve(C_[:8],P['teal'][1],cue(0,'small steps'),2.4,9); curve(C_[7:],P['red'][1],t,1.6,9)
    label(F(.175,0)[0],330,'stay here',g,'green',44,w=330); label(1540,610,'penalty for distance',cue(1,'So a penalty'),'green',44,w=560); label(1540,700,'too weak: worse',t+.4,'red',46,w=560); note('A sketch of the usual trend. There are exceptions in the paper.')
    pulse(C_[7:],t+2,t+4.2,TX['red'],16); label(1540,810,'+ a judge’s points?',cue(2,"A judge model"),'purple',46,w=560)
def s14(b):
    o=cue(0,'It worked better'); t=cue(0,'when they'); bx(90,290,370,170,'program','pink',48,None,.1); label(490,390,'+',t,sz=60); bx(520,290,370,170,'judge model','purple',46,None,t+.2); t2=cue(0,'to bring more')
    pts=[(100+i*16,640+60*math.sin(i*1.7)*math.sin(i*.61+2)) for i in range(50)]; curve(pts,P['red'][1],t2,1.2,6); label(490,790,'more noise',t2+.3,'red',54)
    bx(1030,290,800,170,'program only','pink',54,None,o); curve([(1050+i*16,640) for i in range(48)],P['green'][1],o+.5,1.2,8); label(1430,790,'worked better',o+.4,'green',54); note('The two lines are a sketch.')
    glow(1030,290,800,170,b[1]-1,1.2,P['green'][1]); [bx(390+i*400,825,340,80,n,c,42,None,cue(1,'each stage')-.3+i*.3) for i,(n,_,c) in enumerate(ST[1:])]
def s15(b):
    for i,(n,v,c,w,q,a) in enumerate((('imitate',31.5,'teal','it solves','93.1','64.9'),('compare',42.0,'purple','Comparing','87.2','68.3'),('practice',43.7,'pink','the practice','85.5','68.8'))):
        t=cue(0,w); h=v*7.8*ez(t,.8); x=470+i*460
        with al(ez(t)): box(x,650-h,300,h,P[c][1],None,0,10); text(x+150,625-h,'%.1f%%'%v,56,TX[c],1,an='c')
        label(x+150,710,n,.1,c,48); label(x+150,785,q,cue(1,'Not every')+.3+i*.4,'red',48); label(x+150,860,a,cue(1,'But the')+i*.4,'green',48)
    label(90,470,'math',.1,'gray',44,'l'); label(90,785,'safety',cue(1,'Not every'),'red',44,'l'); label(90,860,'average',cue(1,'But the'),'green',44,'l'); note('Tables 25 and 31, for the model with 8 billion weights.')
    glow(450,222,1260,508,b[1]-1.2,.9); glow(450,820,1260,50,cue(1,"Other models are")+.5,1.4,P['green'][1])
def s16(b):
    hbars([('Tülu 3',76.2,'pink',.1,'76.2'),('Claude 3.5 Haiku',75.3,'gray',cue(0,'smaller comm'),'75.3'),('Llama 3.1',74.1,'gray',cue(0,'other open'),'74.1'),('Qwen 2.5',72.8,'gray',cue(0,'other open')+.7,'72.8'),('GPT-4o mini',69.6,'gray',cue(0,'smaller comm')+.6,'69.6')],y=240,x=560,W=1050,h=90,gap=122,size=44,vsize=48); note('Average over all tests in Table 2, with about 70 billion weights for the open models. The size of the commercial ones is not public.')
    glow(200,240,1560,90,cue(0,'slightly'),1.4,P['pink'][1]); glow(200,240,1560,90,cue(1,"And the recipe"),1.8,P['pink'][1])
def s17(b):
    for i,(n,s) in enumerate((('8 billion',8),('70 billion',70),('405 billion',405))):
        k=(s**.5)*21; x=(230,520,1000)[i]; t=(.1,.5,cue(0,'405'))[i]
        with al(ez(t)): box(x-k/2,740-k,k,k,P['teal'][0],P['teal'][1],4,8)
        label(x,810,n,t,'teal',42)
    label(1560,430,'25 steps',cue(0,'only a few'),'pink',84,w=560); label(1560,560,'over 5 points better',cue(0,'math was'),'green',52,w=600); note('The areas show the number of weights.')
    glow(1000-211,740-423,423,423,cue(0,'math was')+1.6,1,P['teal'][1])
def s18(b): limits([('Short conversations','2.4 turns on average.',.1,'yellow'),('Mostly English','Other languages are mostly left out.',cue(0,'They are mostly'),'orange'),('No tools','It has to do everything by itself.',cue(0,'And the model'),'blue')]); glow(90,551,1740,150,cue(0,'like a calc'),1.2,P['blue'][1])
def s19(b):
    for i,((a,d,c),w) in enumerate(zip(ST,('collect','imitate','compare','practice'))):
        t=cue(0,w)-.2 if i else .1; bx(90+i*450,330,390,260,a,c,60,d,t)
        if i: arrow((485+(i-1)*450,460),(535+(i-1)*450,460),t)
    label(960,730,'data, code, tests and models are open',cue(0,'everything'),'yellow',50); label(960,830,'arxiv.org/abs/2411.15124',cue(0,'everything')+.8,TEAL,40)
