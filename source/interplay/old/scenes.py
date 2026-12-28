import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('green','#17361F','#4FA34F','#92D592'); color('red','#43201F','#D9625A','#FF9F98'); color('blue','#16324A','#3F8FC0','#8FC8EC'); color('gold','#40351A','#C99A2C','#F0CC78')   # as in the paper: gray = pretraining, green = practice, red = beyond, blue = mid-training + RL, gold = RL alone
CH=['1 Introduction','2 A small world','3 Question 1','4 Question 2','5 Question 3','6 Question 4','8 Conclusion']
kit.SEC={0:'#DDE1E8',1:TX['purple'],2:TX['red'],3:TX['green'],4:TX['blue'],5:TX['gold'],6:TX['yellow']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Polishing, or new skills?'),'s02':(0,'Section 1','Nobody knows what they’ve seen'),'s03':(1,'Section 2.1','Stories with counted steps'),'s04':(1,'Section 2.2','Known, just beyond, far beyond'),'s05':(1,'Section 2.3','128 tries'),'s06':(2,'Section 3','Practice with what it knows'),'s07':(2,'Section 3','The right difficulty'),'s08':(2,'Section 3','A practical rule'),
's09':(3,'Section 4','From the zoo to the school'),'s10':(3,'Section 4','How big must the seed be?'),'s11':(3,'Section 4','RL needs a seed'),'s12':(4,'Section 5','Dividing the computing'),'s13':(4,'Section 5','It depends on the goal'),'s14':(4,'Section 5','Better than RL alone'),'s15':(5,'Section 6','Right answer, wrong way'),'s16':(5,'Section 6','Check every step'),'s17':(5,'Section 6','Does it help?'),'s18':(6,'Section 8','Limits'),'s19':(6,'Section 8','In short')}
FIG={'s03':'Figure 2','s04':'Figure 2','s05':'Section 2.3','s06':'Figure 3','s07':'Figure 1','s09':'Figure 2','s10':'Figure 1','s13':'Figure 6','s14':'Figure 1','s16':'Equation 3','s17':'Figures 7 and 8'}
FIG.pop('s05')
G_=lambda:kit.G.T
def s00(b):
    title_slide(b[0],['On the Interplay of','Pre-Training, Mid-Training, and RL'],['on Reasoning Language Models'],'Charlie Zhang, Graham Neubig, Xiang Yue','Carnegie Mellon University  ·  December 2025',[('Paper','arxiv.org/abs/2512.07783'),('Code','github.com/Interplay-LM-Reasoning')])
    for i,(s,c,h) in enumerate((('read','gray',110),('study','blue',190),('practice','green',270))): box(1330+i*165,760-h,150,h,P[c][0],P[c][1],4,10); text(1405+i*165,800,s,32,TX[c],1,an='c')
def s01(b):
    label(90,245,'the stages of training',.1,'gray',38,'l')
    T=[cue(0,'First comes'),cue(0,'Then mid'),cue(0,'And then RL')]
    for i,(n,s,c) in enumerate((('pretraining','reads a huge amount','gray'),('mid-training','shorter, better chosen','blue'),('RL','practice with rewards','green'))): bx(110+i*600,270,480,190,n,c,52,s,T[i]); i and arrow((600+(i-1)*600,365),(700+(i-1)*600,365),T[i])
    t=cue(1,'Some say'); u=cue(1,'Others'); arrow((1550,470),(1550,540),b[1],TX['green']); bx(860,560,440,160,'polishes','yellow',48,'what it can already do',t); bx(1370,560,440,160,'teaches','purple',48,'new skills',u); label(1335,650,'?',b[1]+.2,sz=70); label(480,660,'what does RL do?',b[1],'green',46)
def s02(b):
    R=random.Random(5)
    for i in range(48):
        with al(ez(.1+i*.05)): page(120+(i%12)*100,250+(i//12)*140,80,115,0,'gray',4,i)
    t=cue(0,'nobody knows'); person(1580,430,90,.5,'blue'); label(1580,680,'the model',.7,'blue',42); label(720,870,'what was in there?',t,'yellow',52)
def s03(b):
    if G_()<b[1]-.05:
        label(960,240,'a program writes math stories',.1,'purple',42)
        for i,(s,w,c) in enumerate((('There are 2 elephants.','there are 2','gray'),('There are 4 more lions than elephants.','There are 4','gray'),('How many animals are there?','How many','yellow'))): bx(260,280+i*180,1400,140,s,c,52,None,cue(0,w))
    else:
        a,m,z=cue(1,'2 plus 4'),cue(1,'6 lions'),cue(1,'2 plus 6'); bx(120,440,380,170,'2','gray',64,'elephants',b[1]); 
        path([(510,525),(700,525)],a,TX['blue'],7); label(605,500,'+ 4',a,'blue',44); bx(710,440,380,170,'6','blue',64,'lions',m); path([(1100,525),(1300,525)],z,TX['green'],7); path([(310,430),(310,330),(1500,330),(1500,430)],z,TX['green'],7); bx(1310,440,380,170,'8','green',64,'animals',cue(1,"that's 8"))
        label(605,680,'step 1',a+.4,'blue',44); label(1200,680,'step 2',z+.4,'green',44); label(905,820,'the program knows every step',cue(1,'The program'),'yellow',46)
def s04(b):
    X=lambda n:150+(n-2)*86; T=[cue(0,'2 to 10'),cue(1,'11 to 14'),cue(1,'And 15')]
    for n in range(2,21):
        k=0 if n<=10 else 1 if n<=14 else 2; c=('gray','green','red')[k]
        with al(ez(.1+n*.03)): text(X(n)+38,640,str(n),36,INK,1,an='c')
        with al(ez(T[k]+(n%5)*.06)): h=80+n*12; box(X(n),590-h,74,h,P[c][0],P[c][1],3,8)
    for k,(x,s,q,c) in enumerate(((X(6)+38,'known','seen in pretraining','gray'),(X(12)+80,'just beyond','','green'),(X(17)+80,'far beyond','','red'))): label(x,740,s,T[k],c,48,w=480); q and label(x,795,q,T[k]+.2,'gray',36)
    label(960,870,'steps in the story',.4,'gray',38); note('The model has 100 million weights and reads 10 billion tokens.')
def dots(x,y,hits,t,c='green',n=128,cols=32,s=22,g=5):
    for i in range(n):
        on=i in hits
        with al(ez(t+i*.012,.2)): box(x+(i%cols)*(s+g),y+(i//cols)*(s+g),s,s,P[c][1] if on else P['gray'][0],TX[c] if on else P['gray'][1],2,4)
def s05(b):
    t=1.2; label(90,270,'128 tries, one right',t,sz=42,an='l'); dots(90,300,(77,),t+.2,s=30,g=6); u=cue(0,'the skill is there'); label(1290,380,'skill is there',u,'green',48,'l',540); label(1290,440,'not reliable yet',cue(0,"It's just"),'gray',42,'l',540)
    label(90,560,'128 tries, none right',b[1],sz=42,an='l'); dots(90,590,(),b[1]+.2,s=30,g=6); label(1290,680,'can’t do it',cue(1,'it really'),'red',48,'l',540)
def pair(x,a,z,ta,tz,n,c,k=4.6,y=790):
    for i,(v,cc,t) in enumerate(((a,'gray',ta),(z,c,tz))):
        with al(ez(t)): box(x+i*200,y-v*k*ez(t,.7),180,v*k*ez(t,.7),P[cc][1],None,0,8)
    label(x+190,y+60,n,ta,sz=44)
def s06(b):
    label(1500,330,'before RL',.2,'gray',42,'l',320); label(1500,400,'after RL',cue(0,'The first try'),'green',42,'l',320)
    u=cue(0,'But with'); pair(270,72,90,.3,cue(0,'gets better')-.4,'first try','green'); pair(880,99,99,u,u+.7,'128 tries','green'); label(460,330,'better',cue(0,'gets better'),'green',50); label(1070,300,'nothing changes',cue(0,'nothing changes'),'yellow',46)
    note('A sketch of Figure 3, for stories with 2 to 10 steps.')
def s07(b):
    label(90,245,'harder stories solved within 128 tries',.1,'gray',38,'l')
    hbars([('before RL',44,'gray',.4,'about 44%'),('practice: too easy',42,'blue',cue(0,'too easy'),'about 42%'),('practice: too hard',40,'red',cue(0,'too hard'),'about 40%'),('practice: just beyond',86,'green',cue(1,'just beyond'),'about 86%')],y=290,x=620,W=900,h=90,gap=135,mx=100); label(1230,870,'a new skill',cue(1,"That's a new"),'green',52); note('Values read off Figure 1.')
def s08(b):
    t=cue(0,'practice with'); 
    for i,(s,q,c,w) in enumerate((('works on the first try','too easy','gray',t),('fails first, but works sometimes','practice this','green',cue(0,'that fail')),('never works','too hard','red',cue(0,'at least once')))): bx(130,270+i*195,1000,160,s,c,50,None,w); arrow((1145,350+i*195),(1265,350+i*195),w+.3,TX[c]); label(1290,368+i*195,q,w+.4,c,52,'l',530)
    if G_()<t-.1: label(960,480,'both sides were right',.2,'yellow',64)
def s09(b):
    t,u=cue(0,'about a zoo'),cue(0,'about a school'); label(960,245,'one skill, two settings',.1,'green',42)
    for r,(n,A,c,tt) in enumerate((('zoo',('elephants','lions','animals'),'gray',t),('school',('teachers','students','people'),'purple',u))):
        y=290+r*270; label(290,y+95,n,tt-.3,c,52,'r',220)
        for i,(s,v) in enumerate(zip(A,(2,6,8))): bx(360+i*490,y,380,150,str(v),c,60,s,tt+i*.2); i and arrow((750+(i-1)*490,y+75),(840+(i-1)*490,y+75),tt+i*.2)
    label(1040,850,'different words, the same math',cue(0,'The math'),'yellow',50)
def s10(b):
    F=chart(250,790,1330,290,'steps in the story','solved within 128 tries',.1,[(str(n),(n-2)/18.6+.01) for n in (2,5,10,15,20)],[('0',0),('50%',.48),('100%',.96)]); X=lambda n:(n-2)/18.6+.01
    L=[('0%','gray',[(2,.0),(20,.0)],cue(0,'no school')),('0.1%','red',[(2,.96),(3,.33),(4,.09),(5,.13),(6,.02),(20,.0)],cue(0,'With 0.1')),('1%','green',[(2,.96),(8,.92),(12,.8),(16,.72),(20,.59)],cue(0,'But 1%'))]
    for i,(n,c,Q,t) in enumerate(L): series(F,[(X(a),v) for a,v in Q],c,t,1.6,dots=False,lw=9); label(1420,390+(2-i)*110,n,t+.4,c,54,'l',140)
    label(1420,290,'school stories',.4,'gray',36,'l',420); label(1420,328,'in pretraining',.4,'gray',36,'l',420); label(1610,720,'only 2 steps each',cue(1,'the easiest'),'yellow',42,w=430); note('Values read off Figure 1.')
def s11(b):
    for r,(s,q,c,t) in enumerate((('no seed','nothing grows','red',cue(0,"it can't")),('a small seed','a skill grows','green',cue(0,'It can make')))):
        x=300+(1-r)*800; y=640; line([(x-180,y),(x+380,y)],P['gold'][1],8); label(x+100,y+70,s,t if r==0 else .5,c,48); label(x+100,y+135,q,t+.5,c,44)
        if r: 
            with al(ez(.4)): dot(x+100,y-14,16,P['gold'][1])
            q_=ez(t,1.6); kit.G.log.append(round(q_,2)); line([(x+100,y-16),(x+100,y-16-300*q_)],P['green'][1],12)
            for k in range(3):
                h=90+k*85
                if 300*q_>h+15: line([(x+100,y-16-h),(x+100+(80 if k%2 else -80),y-60-h)],P['green'][1],10)
    label(960,270,'practice with rewards',.1,'gray',42)
def s12(b):
    label(960,255,'the same total computing',.1,sz=46)
    for r,(a,t,n) in enumerate(((80,cue(0,'In one'),'version A'),(20,cue(0,'In another'),'version B'))):
        y=330+r*230; label(290,y+92,n,t,'gray',42,'r',200); w=1450*a/100
        with al(ez(t)): box(330,y,w-8,150,P['blue'][0],P['blue'][1],4,10)
        text_a='mid-training' if a>50 else 'mid'
        label(330+w/2,y+70,text_a,t+.2,'blue',42,w=w-20); label(330+w/2,y+122,f'{a}%',t+.2,sz=42)
        with al(ez(t+.3)): box(330+w,y,1450-w,150,P['green'][0],P['green'][1],4,10)
        label(330+w+(1450-w)/2,y+70,'RL',t+.4,'green',42); label(330+w+(1450-w)/2,y+122,f'{100-a}%',t+.4,sz=42)
def s13(b):
    for r,(g,c,a,t,u) in enumerate((('just beyond','green',80,.2,cue(0,'a lot of mid')),('far beyond','red',20,cue(0,'For stories far'),cue(0,"it's better")))):
        y=280+r*280; bx(110,y,430,180,g,c,52,'steps 11 to 14' if r==0 else 'steps 15 to 20',t); arrow((555,y+90),(665,y+90),u); w=1130*a/100
        with al(ez(u)): box(680,y,w-8,180,P['blue'][0],P['blue'][1],4,10); box(680+w,y,1130-w,180,P['green'][0],P['green'][1],4,10); text(680+w/2,y+105,'mid-training' if a>50 else 'mid',46,INK,1,an='c'); text(680+w+(1130-w)/2,y+105,'RL',46,INK,1,an='c')
def s14(b):
    F=chart(260,790,1240,290,'steps in the story','solved within 128 tries',.1,[(str(n),(n-15)/5.3+.02) for n in range(15,21)],[('0',0),('40%',.45),('80%',.9)]); X=lambda n:(n-15)/5.3+.02; k=.9/80
    series(F,[(X(n),v*k) for n,v in zip(range(15,21),(62,30,14,3,1,0))],'gold',.6,1.4); t=cue(0,'mid-training plus'); series(F,[(X(n),v*k) for n,v in zip(range(15,21),(78,47,33,14,3,0))],'blue',t,1.4)
    label(1310,430,'mid-training + RL',t+.8,'blue',44,'l',500); label(1310,520,'RL alone',1.6,'gold',44,'l',500); label(1310,660,'about 11 points better',cue(0,'about 11'),'green',46,'l',520); note('Values read off Figure 1. The gain is the average over these difficulties (10.8 points).')
def s15(b):
    label(90,260,'2 elephants, 4 more lions. How many animals?',.2,sz=42,an='l')
    for i,(s,q,c,w) in enumerate((('2 + 5 = 7 lions','wrong: 4 more, not 5','red',cue(0,'with two')),('2 + 7 = 8 animals','wrong: that would be 9','red',cue(0,'with two')+1.0),('answer: 8','right!','green',cue(0,'cancel')))): bx(130,310+i*165,760,135,s,c,50,None,w); label(940,395+i*165,q,w+.4,c,44,'l',880)
    label(960,870,'rewarded for bad reasoning',b[1]+.3,'yellow',50); note('The numbers are an example.')
def s16(b):
    if G_()<b[1]-.05:
        t,u=cue(0,'The answer counts'),cue(0,'and the steps'); label(960,300,'one reward, two parts',.1,sz=46)
        with al(ez(t)): box(160,400,312,200,P['gold'][0],P['gold'][1],4,12)
        label(316,490,'answer',t,'gold',48,w=300); label(316,555,'20%',t+.2,sz=50)
        with al(ez(u)): box(484,400,1276,200,P['green'][0],P['green'][1],4,12)
        label(1122,490,'every step',u,'green',52); label(1122,555,'80%',u+.2,sz=50)
    else:
        t=cue(1,'the answer is'); bx(160,280,720,140,'answer: right','gold',48,None,t); u=cue(1,'but only half'); bx(1040,280,720,140,'steps: half right','green',48,None,u); formula(500,[('0.2 × 1','gold'),'+',('0.8 × 0.5','green'),'=',('0.6','yellow')],cue(1,'the reward is'),130,60); formula(710,[('0.2 × 1','gold'),'+',('0.8 × 1','green'),'=',('1','yellow')],cue(1,'For a full'),110,50)
    note('One of several mixes in the paper. In the public code, a wrong final answer gives 0 in any case.')
def s17(b):
    t=cue(0,'the first try'); u=cue(0,'And the model'); bx(130,300,760,300,'4 to 5% better','green',64,'first try, hard stories',t); bx(1030,300,760,300,'fewer mistakes','blue',64,'in the reasoning',u); label(960,740,'checking the steps helps',.1,sz=50)
def s18(b): limits([('A very small model','100 million weights. Large models have billions.',.1,'yellow'),('Only made-up math stories','That makes the test clean, but also narrow.',cue(0,'And it only'),'purple'),('Real training is messier','Mixed texts, many kinds of tasks, and rewards that are harder to check.',cue(0,'Real models'),'gray')])
def s19(b):
    label(960,250,'what each stage adds',.1,'yellow',44)
    for i,(n,s,c,w) in enumerate((('pretraining','plants the seeds','gray','pretraining'),('mid-training','prepares the ground','blue','Mid-training'),('RL','makes skills grow','green','And RL'))): t=cue(0,w); bx(110+i*600,290,480,230,n,c,52,s,t); i and arrow((600+(i-1)*600,405),(700+(i-1)*600,405),t)
    label(1550,580,'at the right difficulty',cue(0,'if the practice'),'yellow',38,w=520); label(960,720,'check the steps, not only the answer',b[1],'gold',50); label(960,850,'arxiv.org/abs/2512.07783',cue(1,'not only'),TEAL,40)
