import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
CH=['1–2 The start','3.1 Rare words','3.2 Questions','3.3 Every word','3.4 Too long','4 Results']   # purple = DAPO, gray = GRPO before, green = right, red = wrong
kit.SEC={0:'#DDE1E8',1:TX['yellow'],2:TX['blue'],3:TX['orange'],4:TX['red'],5:TX['purple']}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Missing details'),'s02':(0,'Section 1','30 instead of 47'),'s03':(0,'Section 1','Four fixes'),'s04':(0,'Section 2.2','GRPO in short'),'s05':(1,'Section 3.1','Always the same answer'),'s06':(1,'Section 3.1','Why rare words are stuck'),'s07':(1,'Section 3.1','Fix 1: a higher limit'),'s08':(2,'Section 3.2','Questions that teach nothing'),'s09':(2,'Section 3.2','Fix 2: only useful questions'),'s10':(3,'Section 3.3','Long answers count too little'),'s11':(3,'Section 3.3','Fix 3: every word counts the same'),'s12':(4,'Section 3.4','Cut off'),'s13':(4,'Section 3.4','Fix 4: a soft penalty'),
's15':(5,'Section 4.2','What each fix brings'),'s16':(0,'Section 2.3','Free to change'),'s17':(0,'Section 2.4','Points and problems'),'s18':(5,'Section 4.4','It starts to check itself'),'s19':(5,'Section 4.3','Watch closely'),'s20':(5,'Section 5','In short')}
FIG={'s02':'Table 1','s05':'Figure 2b','s07':'Equation 10','s08':'Figure 3b','s09':'Equation 11','s17':'Equation 7, also Section 3.5','s11':'Equation 12','s13':'Equation 13','s15':'Table 1','s18':'Table 2'}
FX=[('rare words','more room','yellow'),('questions','only useful ones','blue'),('every word','counts the same','orange'),('too long','a soft penalty','red')]
def glow(x,y,w,h,t,d=1.3,c=INK):
    "a frame that lights up around the part that is spoken about, and goes away again"
    with al(ez(t,.4)*(1-ez(t+d,.4))): box(x-12,y-12,w+24,h+24,None,c,6,20)
def s00(b):
    title_slide(b[0],['DAPO'],['An Open-Source LLM Reinforcement','Learning System at Scale'],'Yu, Zhang, Zhu, Yuan, Zuo, and others','ByteDance Seed, Tsinghua University  ·  March 2025',[('Paper','arxiv.org/abs/2503.14476'),('Code','github.com/volcengine/verl')])
    for i,(a,_,c) in enumerate(FX): bx(1450,180+i*130,380,105,a,c,46,None,-1)
def s01(b):
    bx(90,300,460,200,'hard problem','gray',50,None,.1); arrow((565,400),(665,400),cue(0,'They solve')); bx(685,300,460,200,'model','purple',56,'thinks',cue(0,'They solve')); arrow((1160,400),(1260,400),cue(0,'get points')); bx(1280,300,550,200,'points','green',56,'for right answers',cue(0,'get points'))
    t=cue(0,'But the reports'); 
    with al(ez(t)): box(90,600,1740,210,NEU,LINE,2,14)
    for i in range(14):
        miss=i%4==2; t2=cue(0,'left out') if miss else t+.2+i*.04
        with al(ez(t2)): box(130+(i%7)*240,640+(i//7)*75,200,42,None if miss else P['gray'][1],P['red'][1] if miss else None,4,8,)
    label(960,870,'details missing',cue(0,'left out')+.3,'red',46)
    glow(90,600,1740,210,cue(1,"And without"),.7,P['red'][1]); glow(685,300,460,200,b[1]-1,1,P['purple'][1])
def s02(b):
    with al(ez(.1)): box(620,260,980,150,NEU,LINE,2,10); box(620,490,980,150,NEU,LINE,2,10)
    glow(620,260,980,150,cue(0,'a known'),1); glow(620,490,980,150,cue(0,'with the same'),1,P['blue'][1])
    hbars([('GRPO, the authors',30,'gray',cue(0,'Their model')-.2,'30'),('GRPO, DeepSeek',47,'blue',cue(0,"DeepSeek's")-.2,'47')],y=260,x=620,W=980,h=150,gap=230,size=50,vsize=64); label(1110,800,'points in the math competition AIME 2024',cue(0,'a hard math'),'gray',40); x=620+980*30/47
    with al(ez(cue(0,"So something"))): box(x+130,275,980-150-980*30/47,120,None,TX['red'],4,10,[12,10]); text((x+130+1580)/2,350,'missing',44,TX['red'],1,an='c')
def s03(b):
    for i,(a,d,c) in enumerate(FX):
        t=.1 if i==0 else cue(0,('','Questions','Every word','And answers')[i])-.1; bx(90+i*450,320,390,430,a,c,58,None,t); label(285+i*450,600,d,cue(0,('get more','to be useful','counts the same','a softer')[i]),INK,38,w=350)
        with al(ez(t)): dot(285+i*450,385,38,P[c][1]); text(285+i*450,400,str(i+1),44,BG,1,an='c')
    [glow(90+i*450,320,390,430,b[1]-1.6+i*.4,.3,P[c][1]) for i,(_,_,c) in enumerate(FX)]
def s04(b):
    bx(90,260,420,160,'one question','gray',46,None,.1); glow(620,660,1165,130,b[1]-1.3,1,P['purple'][1]); V=[1,0,1,1,0,0,1,0]
    for i,v in enumerate(V):
        t=cue(0,'answers each')+i*.12; x=620+i*150; on=kit.G.T>cue(0,'Answers above'); c=('green' if v else 'red') if on else 'gray'; page(x,250,115,150,t,c,4,i); w=cue(0,'more likely') if v else cue(0,'less likely'); line([(x+57,580 if v else 430),(x+57,430 if v else 580)],P[c][1],14,ez(w),True)
    bx(620,660,1165,130,'each step is limited','purple',52,None,cue(0,'And each'))
    t=cue(1,'ties the'); bx(90,660,420,130,'starting point','gray',46,None,t-.4); line([(510,725),(620,725)],P['red'][1],14,ez(t)); glow(90,660,420,130,cue(1,"The authors"),1.2,P['red'][1])
def s16(b):
    out=cue(0,'leave the'); go=ez(cue(1,'free'),1.6); x=720+620*go; cut=kit.G.T>cue(1,'Now')
    bx(150,340,420,260,'starting model','gray',46,None,.1)
    if not cut: line([(570,470),(720,470)],P['red'][1],14,ez(.3)); label(645,300,'penalty for moving away',cue(0,'a penalty'),'red',44,w=900); strike(560,425,180,90,out)
    if cut: line([(570,470),(610,490)],P['red'][1],14); line([(x-35,488),(x,470)],P['red'][1],14)
    bx(x,340,420,260,'model','purple',50,'learns to think',.1); label(960,780,'has to change a lot',cue(0,'change a lot'),'purple',54); glow(x,340,420,260,cue(0,'to learn to'),1.4,P['purple'][1]); label(960,870,'where do the points come from?',cue(1,'But where'),'yellow',46)
def s05(b):
    for r,(n,w) in enumerate((('at the start','at the start'),('later','many'))):
        y=260+r*270; t=.1 if r==0 else cue(0,'many answers'); label(90,y+115,n,t,'gray' if r==0 else 'yellow',46,'l')
        for i in range(7): c=['blue','yellow','green','orange','purple','red','gray'][i] if r==0 else 'gray'; page(480+i*195,y,150,190,t+i*.1,c,5,i if r==0 else 3)
    label(960,850,'nothing new to discover',cue(0,"it can't"),'red',50)
    glow(480,530,1320,190,cue(0,'stops trying'),1,P['yellow'][1]); glow(480,530,1320,190,b[1]-1,1.6,P['yellow'][1])
def bar_(x,y,w,h,v,t,c,cap=None,lab=None):
    with al(ez(t)): box(x,y,w,h,P['gray'][0],LINE,2,10); box(x,y+h-h*v*ez(t,.8),w,h*v*ez(t,.8),P[c][1],None,0,8)
def s06(b):
    x0=520
    label(90,330,'a common word',.1,'blue',46,'l'); label(90,650,'a rare word',b[1],'yellow',46,'l')
    t=cue(0,'already very'); 
    with al(ez(.3)): box(x0,260,1000,120,P['gray'][0],LINE,2,10)
    with al(ez(t)): box(x0,260,900*ez(t,.8),120,P['blue'][1],None,0,10)
    t2=cue(0,'all the way'); 
    with al(ez(t2)): box(x0+900,260,100*ez(t2,.8),120,TX['blue'],None,0,10)
    label(x0+450,335,'90%',t,BG,54); label(1680,340,'no limit',cue(0,'no limit'),'green',50,w=300)
    t=cue(1,'a rare')
    with al(ez(t)): box(x0,580,1000,120,P['gray'][0],LINE,2,10); box(x0,580,10,120,P['yellow'][1],None,0,2)
    t3=cue(1,'a little more')
    with al(ez(t3)): box(x0+10,580,3,120,TX['yellow'])
    label(x0+130,660,'1%',t,'yellow',54); label(x0+400,660,'→  1.2%',t3-.2,'yellow',54); label(1680,660,'stuck',cue(1,'hardly'),'red',50,w=300); label(1020,480,'at most 20% more per step',cue(0,'only become'),'purple',44); note('Exact: 90% times 1.2 would be 108%, so the limit never applies. 1% times 1.2 is 1.2%.')
    glow(520,260,1000,120,b[1]-1.3,.9,P['blue'][1]); glow(520,580,1000,120,cue(1,'How can'),1.5,P['yellow'][1])
def s07(b):
    y=480; F=lambda r:960+(r-1)*2400
    with al(ez(.1)): box(F(.8),y-60,F(1)-F(.8),120,P['blue'][0],P['blue'][1],3,8); box(F(1),y-60,F(1.2)-F(1),120,P['yellow'][0],P['yellow'][1],3,8)
    label(F(.9),y+16,'lower: 20%',.3,'blue',46,w=460); label(F(1.1),y+16,'upper: 20%' if kit.G.T<cue(0,'is raised')+.6 else 'upper: 28%',.3,'yellow',46,w=460)
    t=cue(0,'is raised'); q=ez(t,1.2)
    with al(ez(t)): box(F(1.2),y-60,(F(1.28)-F(1.2))*q,120,P['yellow'][1],None,0,8); 
    label(F(1.24),y-90,'+8',t+.6,'yellow',50,w=200); label(960,y+130,'as likely as before',.5,'gray',36); line([(960,y-90),(960,y+90)],'#FFFFFF',4,ez(.5))
    label(F(.9),y+230,'not wider: rare words could drop to zero',cue(0,'If it were'),'red',38,w=840) if 0 else label(500,760,'wider: rare words could vanish',cue(0,'If it were'),'red',42,w=860); label(1400,760,'answers stay varied',cue(1,'more varied')-.4,'green',50)
    glow(960-480,420,480,120,cue(0,'The lower'),1.5,P['blue'][1]); glow(960,420,672,120,b[1]-1.1,1,P['yellow'][1]); label(960,880,'and every question?',cue(1,"But not every"),'blue',46)
def s08(b):
    with al(ez(b[1])): note('The curve is a sketch of Figure 3b.')
    for r,(n,c,w) in enumerate((('all right','green','16 answers'),('all wrong','red','all are wrong'))):
        y=240+r*220; t=.1 if r==0 else cue(0,w); label(90,y+95,n,t,c,46,'l')
        for i in range(16): page(380+i*66,y+15,52,110,t+i*.04,c,3,i)
        label(1640,y+95,'signal: 0',cue(0,'is zero')-.3 if r==0 else cue(0,w)+.6,'gray',54,w=360)
    F=chart(500,865,1400,690,'','',b[1]); curve([F(i/20,.08+.8*(i/20)**1.3) for i in range(21)],P['green'][1],cue(1,'the more often'),1.6,8); label(1440,760,'more and more',cue(1,'the more often')+.9,'green',40,'l',380); label(1440,810,'“all right”',cue(1,'the more often')+.9,'green',40,'l'); label(480,790,'useless questions',b[1],'gray',36,'r') if 0 else label(290,790,'useless questions',b[1],'gray',36,w=380)
    glow(380,255,1050,110,cue(0,'Say all'),1,P['green'][1]); glow(380,255,1050,110,cue(0,'all average'),.8,P['green'][1])
    [glow(380,255+r*220,1050,110,cue(1,'So what')+r*.6,.9,P[c][1]) for r,c in enumerate(('green','red'))]
def s09(b):
    pat=['gggg','ggrg','rrrr','rgrg','gggg','grrr','rrgg','rrrr']; t0=.1; k=0
    for i,p in enumerate(pat):
        bad=len(set(p))==1; x=90+(i%8)*220; t=.1+i*.5
        a=1-.75*ez(t+1.2) if bad else 1
        with al(a):
            for j,ch in enumerate(p): page(x+(j%2)*92,250+(j//2)*112,80,100,t,'green' if ch=='g' else 'red',3,i*4+j)
        if bad: strike(x,250,172,212,t+1)
        else:
            tt=cue(0,'It keeps only')+k*.35
            path([(x+86,475),(x+86,540)],tt,P['blue'][1],6,False); k+=1
    with al(ez(cue(0,'It keeps only'))): box(90,560,1740,120,P['blue'][0],P['blue'][1],4,14); text(960,637,'full batch: some right, some wrong',50,TX['blue'],1,an='c')
    label(500,790,'more answers to generate',cue(1,'more answers'),'orange',46,w=820); label(1400,790,'fewer training steps',cue(1,'fewer steps'),'green',46,w=820); note('Shown with 4 answers per question instead of 16.')
    glow(90,560,1740,120,cue(0,'until the'),1.2,P['blue'][1]); glow(90,560,1740,120,cue(1,'So now'),1.3,P['blue'][1]); label(960,880,'and every word?',cue(1,"The words"),'purple',46)
    pulse([(300,905),(1620,905)],b[1]+8.5,b[1]+10.5,TX['yellow'],12)
def words_(x,y,n,cols,t,c,s=16,g=5):
    for i in range(n):
        with al(ez(t+i*.004)): box(x+(i%cols)*(s+g),y+(i//cols)*(s+g),s,s,P[c][1],None,0,2)
def s10(b):
    words_(90,300,100,10,.1,'blue'); words_(560,300,900,45,.5,'orange'); label(230,565,'100 words',1.0,'blue',44,w=360); label(1030,780,'900 words',1.6,'orange',44)
    label(230,630,'weight: ½',cue(0,'weighs'),'purple',44,w=310); label(1690,430,'weight: ½',cue(0,'weighs')+.2,'purple',44,w=300)
    label(230,720,'each word: 9',cue(1,'In the long'),'blue',46,w=310); label(1690,560,'each word: 1',cue(1,'much less'),'orange',46,w=300)
    glow(90,300,205,205,cue(0,'inside each')-.2,.9,P['blue'][1]); glow(550,290,970,430,cue(0,'inside each')+.7,.9,P['orange'][1]); glow(550,290,970,430,cue(1,'much longer'),1,P['orange'][1]); note('A made-up example with two answers.')
    pulse([(300,905),(1620,905)],b[0]+8.9,b[0]+10.9,TX['yellow'],12)
def s11(b):
    for i,(q,a,c,w) in enumerate((('good ideas in long answers','hardly learned','green','Good ideas'),('endless repetition','hardly punished','red','And bad'))): panel(90,235+i*160,1740,140,q,a,c,cue(0,w)-.1 if i else .1,46,36)
    t=cue(1,'In DAPO'); words_(90,600,100,10,t,'purple',12,5); words_(560,610,900,60,t+.2,'purple',14,3) if 0 else words_(380,600,900,75,t+.2,'purple',12,5)
    label(960,900,'every word: 1',cue(1,'every word'),'purple',50)
    glow(90,395,1740,140,cue(0,'hardly punished'),1.2,P['red'][1]); glow(375,595,1290,210,cue(1,"But long"),1.5,P['purple'][1])
def s12(b):
    with al(ez(.1)): box(90,300,1300,330,NEU,LINE,2,14)
    for i in range(5):
        with al(ez(.3+i*.35)): box(130,340+i*55,(1180,1100,1210,1050,1240)[i],26,P['green'][1],None,0,8)
    line([(1390,250),(1390,690)],P['red'][1],9,ez(cue(0,'get cut'))); label(1390,740,'cut off',cue(0,'get cut'),'red',46)
    for i in range(3):
        with al(.35*ez(cue(0,'it just needed'))): box(1430,340+i*55,(360,300,340)[i],26,P['green'][1],None,0,8)
    label(1620,580,'−1',cue(0,'a bad score'),'red',80); label(700,790,'the thinking was fine?',cue(0,'But maybe'),'green',50)
    glow(90,300,1300,330,b[1]-1.2,1.5,P['green'][1])
    pulse([(300,905),(1620,905)],b[0]+9.2,b[0]+11.2,TX['yellow'],12)
def s13(b):
    if kit.G.T<b[1]-.05:
        page(90,300,250,330,.1,'gray',6,2); line([(60,560),(370,560)],P['red'][1],8,ez(.3)); bx(400,370,420,170,'cut-off answers','gray',44,None,.1); g=cue(0,'ignored'); strike(400,370,420,170,g); label(610,620,'ignored',g,'orange',50); label(610,700,'that already helps',cue(0,'already'),'green',44)
        q=cue(0,'soft penalty'); arrow((860,455),(1060,455),q-.4); bx(1090,340,700,230,'a soft penalty','red',64,None,q); return
    line([(330,250),(330,720)],LINE,3,ez(b[1])); X=lambda v:330+(v/24000)*1170; Y=lambda v:320+(-v)*330
    kit.G.alpha; line([(330,320),(X(16384),320)],P['green'][1],12,ez(cue(1,'Up to'),1.2)); line([(X(16384),320),(X(20480),650)],P['orange'][1],12,ez(cue(1,'After that'),1.2)); line([(X(20480),650),(1500,650)],P['red'][1],12,ez(cue(1,'At the max')))
    label(230,335,'0',b[1],'gray',46,w=160); label(230,665,'−1',b[1],'gray',46,w=160)
    for v,s,w in ((16384,'16,384','Up to'),(20480,'20,480','At the max')): line([(X(v),300),(X(v),720)],LINE,3,ez(cue(1,w)),dash=[8,8]); label(X(v),770,s,cue(1,w),sz=42)
    label(720,280,'no penalty',cue(1,'Up to')+.5,'green',46); label(1690,520,'grows evenly',cue(1,'After that')+.4,'orange',44,w=330); label(1690,665,'full point',cue(1,'full point')-.3,'red',44,w=330); label(720,850,'length of the answer, in tokens',b[1]+.3,'gray',38)
    pulse([(330,320),(X(16384),320),(X(20480),650),(1500,650)],b[2]-1.6,b[2]+.6,INK,15)
def s15(b):
    I=[('GRPO',30,'gray'),('+ ignore cut-off answers',36,'red'),('+ higher limit',38,'yellow'),('+ soft penalty',41,'red'),('+ equal words',42,'orange'),('+ useful questions',50,'blue')]; e=cue(0,'Each fix'); g=cue(0,'The biggest')
    hbars([(n,v,c,.1 if i==0 else g if i==5 else e+(i-1)*(g-e-.5)/4,str(v)) for i,(n,v,c) in enumerate(I)],y=230,x=640,W=1030,h=72,gap=88,size=40,vsize=44)
    hbars([('DeepSeek',47,'gray',cue(1,"DeepSeek's"),'47')],y=790,x=640,W=1030*47/50,h=72,gap=88,size=40,vsize=44)
    line([(640,770),(1760,770)],LINE,3,ez(b[1]));  glow(120,670,1660,72,cue(0,'at the end'),1,P['blue'][1]); glow(120,670,1660,72,b[1]-1.8,1.2,P['blue'][1]); glow(120,670,1660,72,cue(1,'with half'),1.4,P['blue'][1]); glow(640,230,1120,512,cue(1,"Copying the"),1.4,P['yellow'][1]); note('AIME 2024, average over 32 tries, with a model of 32 billion weights. Each line adds one more fix.')
def s17(b):
    bx(90,260,850,170,'right: +1','green',60,None,.1); bx(980,260,850,170,'wrong: −1','red',60,None,cue(0,'minus 1'))
    t=cue(0,'they rewrote'); bx(90,520,850,130,'the answer is (2 + √3) ÷ 5','gray',44,None,t); arrow((955,585),(1055,585),t+.6); bx(1075,520,755,130,'2 + 3 + 5 = 10','blue',50,None,cue(0,'a whole number')-.4)
    label(960,790,'17,000 problems',cue(0,'These problems'),'blue',64); note('The numbers are an example after Section 3.5.')
    glow(90,260,1740,170,b[1]-1.3,1.1,P['green'][1]); glow(610,832,700,62,cue(1,'by itself'),1.6,P['purple'][1]); label(960,880,'how to think: up to the model',cue(1,'how to think'),'purple',46)
def s18(b):
    with al(ez(.1)): box(90,240,1740,240,NEU,LINE,2,14); 
    for i in range(4):
        with al(ez(.3+i*.3)): box(130,280+i*46,(1500,1420,1580,900)[i],22,P['gray'][1],None,0,8)
    label(960,545,'early: no checking',cue(0,'hardly ever'),'gray',42); t=cue(0,'Later')
    with al(ez(t)): box(90,590,1740,230,P['purple'][0],P['purple'][1],3,14)
    for i in range(1):
        with al(ez(t+.3)): box(130,630,1400,22,P['purple'][1],None,0,8)
    label(130,720,'“wait a moment, let’s rethink …”',cue(0,'wait a'),'purple',54,'l'); 
    with al(ez(cue(0,'rethink')+.4)): box(130,765,1250,22,P['green'][1],None,0,8)
    glow(90,590,1740,230,b[1]-1,1.6,P['purple'][1])
def s19(b):
    limits([('Small changes, large effects','In the data or in the settings.',.1,'orange'),('Watch closely','Length, points and variety of the answers.',cue(0,'So you have'),'blue'),('Only math','They expect it to work elsewhere too.',cue(0,'And they'),'yellow')])
    glow(90,215,1740,150,cue(0,'even small'),1,P['orange'][1]); glow(90,215,1740,150,cue(0,'a large'),1.2,P['orange'][1]); glow(90,551,1740,150,cue(0,"There was a")-.6,1.6,P['yellow'][1])
def s20(b):
    for i,((a,d,c),w) in enumerate(zip(FX,('give rare','use only','count every','cut off'))): bx(90+i*450,320,390,260,a,c,54,d,cue(0,w)-.1 if i else .1)
    label(960,720,'30  →  50',cue(0,'a big'),'purple',80); label(960,840,'arxiv.org/abs/2503.14476',cue(0,'a big')+.4,TEAL,40)
    glow(90,320,1740,260,cue(0,'Four small'),1,P['purple'][1])
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s11': [(90, 397, 1740, 0, 0, 0.9)]}
moves(globals(),MOVE)
