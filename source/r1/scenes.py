import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
CH=['1 Introduction','2 R1-Zero','2.3 What happens','3 R1','F Small models','6 Limits']   # blue = the models, green = right, purple = thinking, yellow = examples, orange = practice
kit.SEC={0:'#DDE1E8',1:TX['orange'],2:TX['purple'],3:TX['blue'],4:TX['green'],5:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','The usual way: copy people'),'s02':(0,'Section 1','Check only the result'),'s03':(0,'Section 1','Two models'),'s04':(1,'Section 2.3','A simple form'),'s05':(1,'Section 2.2','The points'),'s06':(1,'Section 2.1','Practice with GRPO'),'s07':(2,'Section 2.3','From 16% to 78%'),'s08':(2,'Section 2.3','It thinks longer'),'s09':(2,'Appendix C.2','It checks itself'),'s10':(2,'Section 2.3','An “aha moment”'),'s11':(3,'Section 3','What R1-Zero lacks'),'s12':(3,'Section 3','R1: examples, then practice'),'s13':(3,'Section 3','R1: collect, then practice again'),'s14':(3,'Section 4','What each stage does'),'s15':(3,'Section 3.2, B.5','Careful with judges'),
's16':(4,'Appendix F','Small models learn from it'),'s17':(4,'Appendix F.1','Learn from the big one'),'s18':(5,'Section 6','What it needs'),'s19':(5,'Section 6','What is missing'),'s20':(5,'Section 6','In short')}
FIG={'s04':'Table 1','s07':'Figure 1a','s08':'Figure 1b','s09':'Figure 9','s10':'Table 2','s12':'Figure 2','s13':'Figure 2','s14':'Table 3','s15':'Figure 6','s16':'Table 15','s17':'Table 16'}
def glow(x,y,w,h,t,d=1.3,c=INK):
    "a frame that lights up around the part that is spoken about, and goes away again"
    with al(ez(t,.4)*(1-ez(t+d,.4))): box(x-12,y-12,w+24,h+24,None,c,6,20)
def s00(b):
    title_slide(b[0],['DeepSeek-R1'],['Incentivizing Reasoning Capability in','LLMs via Reinforcement Learning'],'DeepSeek-AI','January 2025',[('Paper','arxiv.org/abs/2501.12948'),('Models','huggingface.co/deepseek-ai')])
    bx(1400,220,400,140,'think …','purple',52,None,-1); bx(1400,390,400,140,'wait …','purple',52,None,-1); bx(1400,560,400,140,'answer ✓','green',52,None,-1)
def s01(b):
    person(170,430,56,.1,'yellow'); 
    for i in range(3): bx(330,270+i*135,460,110,'step %d'%(i+1),'yellow',44,None,cue(0,'step by step')-.8+i*.35)
    arrow((810,460),(1010,460),cue(0,'imitates')-.3); bx(1030,360,500,200,'model','blue',60,'imitates',cue(0,'imitates')); label(560,800,'a lot of work',cue(0,'a lot of work'),'red',50); label(1280,800,'thinks only like people',cue(0,'only learns'),'red',50,w=900)
    glow(330,270,460,380,b[1]-1.4,1,P['yellow'][1]); glow(1030,360,500,200,b[1]+.2,1.2,P['blue'][1])
def s02(b):
    bx(90,370,370,190,'hard question','gray',44,None,.1); arrow((475,465),(560,465),cue(0,'The model gets'))
    with al(ez(.4)): box(580,250,720,430,P['blue'][0],P['blue'][1],4,18); text(940,310,'model',44,TX['blue'],1,an='c')
    P0=[(620,465),(720,390),(800,560),(900,400),(980,590),(1080,430),(1170,520),(1260,465)]; curve([lerp2(P0,i/40) for i in range(41)],P['purple'][1],cue(0,'How it gets'),1.6,9); label(940,640,'its own way',cue(0,'up to the'),'purple',44)
    arrow((1315,465),(1400,465),cue(0,'at the end')); bx(1420,370,400,190,'result','green',52,'right or wrong?',cue(0,'only the result'))
    glow(1420,370,400,190,cue(0,"That sounds"),1.4,P['green'][1])
def lerp2(P_,q):
    n=len(P_)-1; k=min(n-1,int(q*n)); u=q*n-k; u=u*u*(3-2*u); return (P_[k][0]+(P_[k+1][0]-P_[k][0])*(q*n-k),P_[k][1]+(P_[k+1][1]-P_[k][1])*u)
def s03(b):
    t=cue(0,'R1-Zero'); bx(90,300,560,170,'R1-Zero','blue',60,'the experiment',.1); bx(770,300,560,170,'practice','orange',56,'no worked examples',cue(0,'only practice')); arrow((665,385),(755,385),cue(0,'only practice'))
    t=cue(0,'R1 is'); bx(90,580,560,170,'R1','blue',60,'the finished model',t)
    for i,(s,c) in enumerate((('examples','yellow'),('practice','orange'),('examples','yellow'),('practice','orange'))): bx(770+i*270,580,240,170,s,c,40,None,cue(0,'with a few')+i*.4)
    arrow((665,665),(755,665),cue(0,'with a few'))
    glow(90,300,560,170,cue(0,'pure exp'),1,P['blue'][1]); glow(90,300,1240,170,cue(1,'the experiment'),1.6,P['blue'][1])
def s04(b):
    with al(ez(.1)): box(90,240,1740,600,NEU,LINE,2,16)
    label(130,310,'Question: …',.2,'gray',46,'l'); t=cue(0,'First, think'); label(130,400,'<think>',t,'purple',50,'l'); 
    with al(ez(t+.3)): box(130,430,1640,210,P['purple'][0],P['purple'][1],3,12)
    label(950,550,'?',cue(0,'What the'),'purple',90); label(130,710,'</think>',t+.4,'purple',50,'l'); t=cue(0,'give the answer'); label(130,795,'<answer> … </answer>',t,'green',50,'l'); label(1450,550,'not said',cue(0,'is not said')-.4,'purple',44,w=500)
    glow(130,430,1640,210,b[1]-1,.9,P['purple'][1]); glow(90,240,1740,600,cue(1,'So how'),1)
def s05(b):
    bx(90,260,840,190,'Is the answer right?','green',54,None,.1); bx(990,260,840,190,'Is the form right?','purple',54,None,cue(0,'And is'))
    bx(90,480,410,150,'math','gray',46,'compare the result',cue(0,'For math')); bx(520,480,410,150,'code','gray',46,'run tests',cue(0,'For code')); label(1410,570,'<think> … </think>',cue(0,'with the thinking'),'purple',46)
    t=cue(1,'no judge'); bx(90,700,840,140,'judge model','red',48,None,t-.2); strike(90,700,840,140,cue(1,'In long')-.8); label(1410,785,'the model can find tricks',cue(1,'find tricks'),'red',46,w=820)
    glow(90,700,840,140,cue(1,'the model can'),1.2,P['red'][1]); glow(990,260,840,190,cue(2,'And what'),1.6,P['purple'][1])
def s06(b):
    bx(90,240,420,130,'one question','gray',44,None,.1); V=[.9,.2,.6,.1,.8,.3,.15,.7,.25,.5,.05,.85,.3,.2,.65,.1]; 
    ok=[v>.45 for v in V]; label(1130,325,'16 answers',cue(0,'many times'),sz=46); tm=cue(0,'better than')
    for i,v in enumerate(V):
        t=cue(0,'answers each')+i*.12; x=100+i*108; c=('green' if ok[i] else 'red') if kit.G.T>tm else 'gray'; page(x,440,86,110,t,c,3,i)
        w=cue(0,'more likely') if ok[i] else cue(0,'less likely'); line([(x+43,700 if ok[i] else 580),(x+43,580 if ok[i] else 700)],P[c][1],12,ez(w),True)
    label(560,810,'better than average: more likely',cue(0,'more likely'),'green',44,w=840); label(1420,810,'the others: less likely',cue(0,'less likely'),'red',44,w=760); label(1650,325,'GRPO',cue(0,'GRPO'),'orange',64); note('Green and red are only an example. Real training: 16 answers for each question.')
    glow(1530,250,240,100,b[1]-.8,1.2,P['orange'][1])
def s07(b):
    F=chart(230,780,1230,270,'practice →','problems solved',.1,None,[('0%',0),('50%',.5),('100%',1)]); f=[(i/30,.156+.623*(1-math.exp(-3.2*i/30))/(1-math.exp(-3.2))) for i in range(31)]; t1=cue(0,'At the end'); dot(*F(0,.156),13,P['blue'][1]) if kit.G.T>.3 else None; series(F,f,'blue',t1-.5,2.6,False); p=F(0,.156); label(p[0]+40,p[1]+50,'about 16%',cue(0,'about one'),'gray',44,'l'); label(1540,F(1,.779)[1]+16,'about 78%',cue(0,'three out'),'blue',72,w=560)
    label(1540,600,'without worked examples',cue(0,'without'),'yellow',40,w=580); note('AIME 2024, average over single tries. The curve is a sketch between the two numbers from the text.')
    Q=[F(*q) for q in f]; pulse(Q,b[1]-1.2,b[1]+1.4,TX['blue'],16)
def s08(b):
    label(330,270,'early',.1,'gray',46); label(330,560,'late',cue(0,'longer and')-.4,'purple',46)
    q=ez(cue(0,'longer and')-.4,2.6)
    with al(ez(.1)): box(90,300,480,150,NEU,LINE,2,12)
    for i in range(3):
        with al(ez(.3+i*.2)): box(120,325+i*38,(400,360,220)[i],18,P['gray'][1],None,0,8)
    w=480+1260*q
    with al(ez(cue(0,'longer and')-.4)):
        box(90,595,w,190,P['purple'][0],P['purple'][1],3,12)
        for i in range(4):
            for k in range(6):
                x=120+k*285; 
                if x+230<90+w: box(x,620+i*38,230 if (i+k)%3 else 170,18,P['purple'][1],None,0,8)
    label(1250,390,'thinking longer helps',cue(0,'it helps'),'purple',56,w=1000); glow(90,595,1740,190,b[1]-.8,1.6,P['purple'][1])
def s09(b):
    W=['wait','but','mistake','check','however','verify']; t0=cue(0,'Words like')
    for i,w in enumerate(W): bx(90+(i%3)*330,300+(i//3)*180,300,140,w,'purple',52,None,.2 if i==3 else (cue(0,{0:'wait',1:'but',2:'mistake'}.get(i,'mistake'))+(0 if i<3 else .3*(i-2))))
    F=1; t=cue(0,'5 to 7'); 
    with al(ez(.4)): box(1200,700,160,60,P['gray'][1],None,0,8)
    h=60*6*ez(t,1.2)
    with al(ez(t)): box(1490,760-h,160,h,P['purple'][1],None,0,8)
    label(1280,825,'at the start',.4,'gray',40); label(1570,825,'later',t,'purple',40); label(1570,760-60*6-25,'5 to 7 times',t+.8,'purple',50)
    glow(90,300,300,140,cue(0,'What does'),1.3,P['purple'][1])
def s10(b):
    with al(ez(.1)): box(90,240,1100,590,NEU,P['purple'][1],3,16)
    for i in range(4):
        with al(ez(.4+i*.4)): box(140,290+i*48,(900,780,860,420)[i],22,P['gray'][1],None,0,8)
    t=cue(0,'wait'); label(140,560,'Wait, wait … an aha moment.',t,'purple',58,'l',1000); t2=cue(0,'Then it goes')
    for i in range(4):
        with al(ez(t2+.8+i*.3)): box(140,610+i*48,(860,900,760,640)[i],22,P['green'][1],None,0,8)
    path([(1200,545),(1300,545),(1300,300),(1205,300)],t2,P['purple'][1],10); label(1570,430,'back to the start',t2+.3,'purple',46,w=520); label(1570,740,'new attempt',t2+1.2,'green',46)
    glow(125,500,930,85,cue(1,'For the'),1.6,P['purple'][1]); glow(90,240,1100,590,cue(1,"Still, this"),1.2)
def s11(b):
    for i,(q,a,c,w) in enumerate((('Hard to read','The thoughts are messy.','yellow','hard to read'),('Mixed languages','English and 中文 in the same thought.','orange','mixes'),('Only math, code and similar tasks','Following instructions is not its strength.','red','And it has'))): bx(90,250+i*200,260,170,('?','EN, ZH','+ =')[i],c,64,None,cue(0,w)-.2 if i else .1); panel(380,250+i*200,1450,170,q,a.replace('中文','Chinese'),c,cue(0,w),50,38)
    glow(90,650,1740,170,cue(0,'Following'),1.4,P['red'][1]); [glow(90,250+i*200,1740,170,b[1]-1.5+i*.6,.5,P[c][1]) for i,c in enumerate(('yellow','orange','red'))]; label(960,890,'the second model: R1',cue(1,'the second'),'blue',46)
STG=[('examples','a few thousand','yellow'),('practice','+ one language','orange'),('examples','800,000','yellow'),('practice','+ helpful, safe','orange')]
def pipe(ts,y=280):
    for i,((a,d,c),t) in enumerate(zip(STG,ts)):
        bx(90+i*450,y,390,200,a,c,52,d,t)
        if i: arrow((485+(i-1)*450,y+100),(535+(i-1)*450,y+100),t)
def s12(b):
    pipe([.1,b[1]+.2,999,999] if 0 else [.1,cue(1,'Then practice')]+[1e6]*2)
    with al(ez(cue(0,'with thinking'))): box(90,560,780,240,P['yellow'][0],P['yellow'][1],3,14); 
    label(480,660,'“Okay, let’s see …”',cue(0,'pleasant'),'yellow',46,w=740); label(480,740,'pleasant to read',cue(0,'pleasant')+.8,'yellow',38)
    t=cue(1,'extra point')
    with al(ez(t)): box(1000,560,830,240,P['orange'][0],P['orange'][1],3,14)
    for i in range(10):
        c='green' if i!=6 else 'red'
        with al(ez(t+i*.1)): box(1040+i*76,610,60,60,P[c][1],None,0,8)
    label(1415,740,'9 of 10 words in one language: 0.9',t+1,'orange',36,w=800); note('The sentence and the ten words are made-up examples.')
    q=cue(2,'like writing'); page(960+0*q,300,120,150,q-.6,'gray',4,5); label(1290,390,'other tasks?',q-.4,'gray',50); glow(90,560,780,240,b[2]+.2,1,P['yellow'][1])
def s13(b):
    pipe([.1,.1,cue(0,'Examples of')+.2,cue(1,'another round')]); 
    for i in range(14):
        good=i%3!=1; t=cue(0,'writes many')+i*.08; a=1
        if not good: a=1-.8*ez(cue(0,'only the good'))
        with al(a): page(120+i*62,560,52,72,t,'green' if good and kit.G.T>cue(0,'only the good') else 'gray',3,i)
    label(540,720,'keep only the good ones',cue(0,'only the good'),'green',44); label(540,790,'+ other tasks, like writing',cue(0,'like writing')-.6,'yellow',44)
    for i,(s,c,w) in enumerate((('program checks','green','with checked'),('judge: helpful','purple','helpful'),('judge: safe','purple','safe'))): bx(1120,550+i*95,700,82,s,c,40,None,cue(1,w))
    glow(990,280,390,200,cue(0,'The model learns'),1.3,P['yellow'][1]); glow(1120,645,700,177,cue(2,"But a model")-.4,1.6,P['purple'][1])
def s14(b):
    F=chart(230,790,1370,260,'','score in percent',.1,[('R1-Zero',.06),('+ examples',.34),('+ practice',.62),('R1',.94)],[('0',0),('50',.5),('100',1)])
    X=[.06,.34,.62,.94]; ts=[.1,cue(0,'instructions work'),cue(0,'The practice'),cue(0,'At the end')]
    for nm,c,V in (('math','blue',(77.9,59.0,74.0,79.8)),('instructions','orange',(46.6,71.7,72.0,83.3))):
        for i in range(4):
            if i: line([F(X[i-1],V[i-1]/100),F(X[i],V[i]/100)],P[c][1],9,ez(ts[i],.8))
            with al(ez(ts[i]+(.6 if i else 0))): dot(*F(X[i],V[i]/100),18,P[c][1])
    label(1410,F(0,.80)[1]+45,'math',1.7,'blue',46,'l'); label(1410,F(0,.86)[1]+5,'instructions',2.5,'orange',46,'l'); note('AIME 2024 and IF-Eval. The stage before the last (Dev3) is left out here.')
    q=b[1]-1.6; [pulse([F(X[k],V[k]/100) for k in range(4)],q,q+2.2,INK,12) for V in ((77.9,59.0,74.0,79.8),(46.6,71.7,72.0,83.3))]; label(1410,700,'a small model?',cue(1,"A small one"),'green',46,'l',420)
def s15(b):
    F=chart(230,780,1230,270,'more practice with a judge →','',.1); bx(1290,240,540,120,'judge models','purple',48,None,.1); t=cue(0,'the points'); curve([F(i/20,.15+.7*(i/20)**.7) for i in range(21)],P['purple'][1],t,1.5,9); curve([F(i/20,.62-.42*(i/20)**1.5) for i in range(21)],P['red'][1],cue(0,'got worse')-1.2,1.5,9)
    label(860,F(.5,.85)[1]-20,'points',t+1.2,'purple',46,'l'); label(1260,F(1,.2)[1]+14,'programming',cue(0,'got worse'),'red',46,'l')
    with al(ez(cue(0,'last 400'))): box(1290,430,540,170,P['green'][0],P['green'][1],3,14); text(1560,500,'only the last 400',44,INK,1,an='c'); text(1560,560,'of 1,700 steps',38,INK,an='c')
    note('Sketched curves after Figure 6.')
    glow(1290,430,540,170,b[1]-1.2,1,P['green'][1]); q=cue(1,'So what'); bx(1330,750,440,110,'each stage?','blue',44,None,q)
def s16(b):
    bx(90,260,520,300,'DeepSeek-R1','blue',56,None,.1); path([(625,410),(860,410)],cue(0,'learn from'),P['yellow'][1],12); label(745,370,'800,000',cue(0,'learn from')+.3,'yellow',42); label(745,470,'examples',cue(0,'learn from')+.3,'yellow',38)
    for i,s in enumerate((70,95,125,160,200)): bx(890+sum((70,95,125,160,200)[:i])+i*60,410-s/2,s,s,' ','green',30,None,cue(0,'learn from')+.8+i*.15)
    hbars([('1.5 billion weights, after',28.9,'green',cue(1,'a very small'),'28.9%'),('Claude 3.5 Sonnet',16.0,'gray',cue(1,'it beats'),'16.0%'),('GPT-4o',9.3,'gray',cue(1,'it beats')+.3,'9.3%')],y=620,x=720,W=800,h=62,gap=84,size=38,vsize=40); note('AIME 2024, one try per problem. Versions from May and October 2024.')
    glow(882,295,906,230,cue(0,'distillation'),1,P['yellow'][1]); glow(882,295,906,230,cue(1,'Even a very'),1.4,P['green'][1]); glow(230,620,1290,62,b[2]-1.3,1,P['green'][1]); glow(882,295,906,230,cue(2,"But maybe"),1.6,P['orange'][1])
def s17(b):
    for i,(a,c,v,w) in enumerate((('practice on its own','orange',47.0,'gets it this'),('learn from the big one','green',72.6,'gets it much'))):
        y=290+i*250; t=.1 if i==0 else cue(0,'learning from'); q=cue(0,w); bx(90,y,640,180,a,c,46,None,t); n=ez(q,1.0)
        with al(ez(q)): box(780,y+35,11*v*n,110,P[c][1],None,0,10)
        label(800+11*v,y+110,'%.1f%%'%v,q+.7,c,56,'l',240)
    glow(90,540,1740,180,b[1]-1.1,1.1,P['green'][1]); glow(90,290,640,180,cue(1,'practice first'),1.4,P['orange'][1]); note('Table 16: the same math competition (AIME 2024), one try per problem, models with 32 billion weights.')
def s18(b):
    for i,(s,c,w) in enumerate((('hard questions','yellow','hard questions'),('a reliable check','green','a reliable'),('computing power','blue','enough computing'))): bx(90+i*590,270,550,210,s,c,52,None,cue(0,w)-.1 if i else .1)
    t=cue(1,'For writing'); page(330,560,190,240,t,'gray',6,3); label(1100,650,'Is this a good story?',t+.3,'gray',52); label(1100,750,'no simple check',cue(1,'no simple'),'red',52)
    glow(680,270,550,210,cue(1,'So this'),1.6,P['green'][1])
    pulse([(300,905),(1620,905)],b[1]+6.0,b[1]+8.0,TX['yellow'],12)
def s19(b):
    limits([('No tools','No search engine, no calculator.',.1,'yellow'),('Overthinking','Too much thought for simple questions.',cue(0,'thinks too long'),'purple'),('Other languages','It may answer in English or mix languages.',cue(0,'And in other'),'orange')])
    glow(90,551,1740,150,cue(0,'or answer'),1.2,P['orange'][1])
def s20(b):
    F=[('hard question','gray','ask hard'),('its own way','purple','find its own'),('check the answer','green','check only')]
    bx(90,320,480,190,'hard question','gray',48,None,.1); bx(1350,320,480,190,'check the answer','green',46,None,cue(0,'check only')); bx(720,320,480,190,'its own way','purple',48,None,cue(0,'Let the')); arrow((585,415),(705,415),cue(0,'Let the')); arrow((1215,415),(1335,415),cue(0,'And check'))
    label(960,670,'it thinks longer, and corrects itself',cue(0,'It learns'),'purple',54); label(960,810,'arxiv.org/abs/2501.12948',cue(0,'It learns')+.6,TEAL,40)
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s05': [(90, 700, 840, 140, 1, 7.7)], 's15': [(1290, 240, 540, 120, 0, 1.0)], 's17': [(90, 290, 640, 180, 0, 0.8)], 's19': [(90, 387, 1740, 0, 0, 1.2)]}
moves(globals(),MOVE)
