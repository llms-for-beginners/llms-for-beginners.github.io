import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('teal','#123033','#4FA3A5','#8FD3D3')
CH=['1 Introduction','2 Expectations','3.1 Old words','3.2 Good guesses','4 Results','6 Summary']   # as in Figure 2: gray = waiting, blue = ready; teal = SAO, green = GRPO's group, purple = value model
kit.SEC={0:'#DDE1E8',1:TX['teal'],2:TX['orange'],3:TX['purple'],4:TX['blue'],5:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Some tasks take long'),'s02':(0,'Section 1','Waiting for the slowest'),'s03':(0,'Section 1','Learn while others run'),'s04':(0,'Sections 1, 3.1','Attempts get old'),'s05':(0,'Section 1','GRPO waits for its group'),'s06':(0,'Section 1','One attempt per task'),'s07':(1,'Section 2','A second model guesses'),'s08':(1,'Section 2','Better than expected?'),'s09':(3,'Section 3.2','The guess has to be good'),'s10':(3,'Section 3.2','It learns twice as often'),'s11':(3,'Section 3.2','Keep the attention frozen'),'s12':(3,'Section 3.2','Skip the replies'),'s13':(3,'Section 3.2','Train it before'),'s14':(2,'Section 3.1','Then and now'),'s15':(2,'Section 3.1','Limits on both sides'),
's16':(4,'Section 4.2','It stays stable'),'s17':(4,'Section 4.2','What it brings'),'s18':(4,'Section 4.5','When the taste changes'),'s20':(4,'Section 4.3','Is the value model worth it?'),'s21':(5,'Section 6','In short')}
FIG={'s05':'Figure 2, top','s06':'Figure 2, bottom','s08':'Section 2','s10':'Table 3','s11':'Table 3','s12':'Equations 4, 5','s14':'Equation 2','s15':'Equation 3, Figure 2','s16':'Figure 3','s17':'Tables 1, 2','s18':'Figure 5b','s20':'Table 4'}
FIG.pop('s08')
D=[3,8,2,5,10,4]
def sched(t,W=1300,x0=330,y0=250,rows=6,done_c='blue',run_c='gray',prog=None,h=70,g=90):
    for i in range(rows):
        w=D[i]*W/10; q=1 if prog is None else max(0,min(1,prog*10/D[i])); label(90,y0+i*g+48,'attempt %d'%(i+1),t+i*.05,sz=36,an='l')
        with al(ez(t+i*.05)): box(x0,y0+i*g,max(4,w*q),h,P[done_c if q>=1 else run_c][1 if q>=1 else 0],P[done_c if q>=1 else run_c][1],3,8)
def s00(b):
    title_slide(b[0],['SAO'],['Single-Rollout Asynchronous Optimization','for Agentic Reinforcement Learning'],'Hou, Li, Tang, Dong','Tsinghua University  ·  July 2026',[('Paper','arxiv.org/abs/2607.07508')])
    for i,(w,c) in enumerate(((330,'teal'),(150,'teal'),(420,'gray'),(230,'teal'))): 
        box(1370,250+i*85,w,60,P[c][1],None,0,8)
def s01(b):
    a=cue(0,'One task'); h=cue(0,'Another may'); z=cue(0,'Why is')
    person(250,300,58,.1,'teal','agent'); bx(560,230,330,140,'tool','gray',46,None,.6); arrow((400,300),(545,300),.8); u=cue(0,'step by step'); pulse([(400,300),(545,300),(400,300),(545,300)],u-.6,u+1.4,TX['teal'],15)
    for i,(n,w,c,tx,t) in enumerate((('task 1',50,'green','1 minute',a),('task 2',1200,'orange','1 hour',h))):
        y=530+i*150; label(90,y+72,n,t,sz=46,an='l')
        with al(ez(t+.2)): box(280,y+5,w*ez(t+.3,1.6),105,P[c][1],None,0,8)
        label((280+w+30) if i==0 else 1510,y+75,tx,t+.8,c,46,'l')
    pulse([(1480,585),(340,585)],z,z+2,TX['red'],16); note('The times are only an example.')
def s02(b):
    o=cue(0,'The learning only'); q=lin(.3,o+1.2-.3); sched(.1,prog=q)
    for i in range(6):
        w=D[i]*130
        if q*10>D[i]:
            for k in range(int((q*1300-w)/40)): box(330+w+10+k*40,250+i*90+22,22,26,P['red'][0],P['red'][1],2,4)
    line([(1645,230),(1645,790)],TX['yellow'],7,ez(o+1.2)); label(1745,520,'learn',o+1.4,'yellow',46,w=200); label(960,870,'many cards stand idle',cue(0,'many graphics'),'red',50); z=cue(0,"But they"); pulse([(330,815),(1630,815)],z,z+2,TX['yellow'],16)
def s03(b):
    T9=cue(0,"That's called"); q=lin(.3,T9-.3); sched(.1,prog=q)
    for i in range(6):
        if q*10>=D[i]: x=330+D[i]*130; tt=.3+D[i]/10*(T9-.3); line([(x+8,250+i*90+35),(1700,250+i*90+35)],P['teal'][1],5,ez(tt,.6),True)
    bx(1710,250,120,520,' ','teal',40,None,.1); label(1770,830,'learn',.3,'teal',42,w=200); label(960,870,'asynchronous',cue(0,'asynchronous'),'teal',46); z=cue(0,'But this'); pulse([(330,810),(1690,810)],z,z+1.8,TX['yellow'],16)
def s04(b):
    m=cue(0,'the model keeps'); f=cue(0,'it was made'); l=cue(0,'The longer'); z=cue(0,'What makes'); st=(f-m)/5
    label(90,330,'model',.1,'teal',44,'l'); label(90,590,'attempt',.4,'yellow',44,'l')
    for i in range(6): t=.1 if i==0 else m+(i-1)*st; bx(322+i*250,260,232,120,'version %d'%(i+1),'teal',36,None,t)
    with al(ez(.5)): box(330,520,1460*max(.06,lin(m,f-m)),120,P['yellow'][0],P['yellow'][1],4,10)
    label(360,597,'made by version 1',f,'yellow',46,'l'); line([(435,385),(435,515)],TX['yellow'],6,ez(f)); line([(1685,385),(1685,515)],TX['red'],6,ez(l))
    arrow((450,720),(1670,720),l+.2,TX['red'],8); label(1060,790,'out of date',l+.6,'red',54,w=820); pulse([(450,840),(1670,840)],z,z+2,TX['yellow'],16)
def s05(b):
    n=cue(0,'needs several'); f=cue(0,'So the fast'); w=cue(0,'have to wait'); g=cue(0,'they get old'); z=cue(0,"So the authors"); X=330; q=lin(.6,w+1.4-.6)
    label(90,245,'one task, four attempts',n-.4,'green',44,'l')
    for i,d in enumerate((2,3,7,10)):
        y=280+i*125; k=d*125; done=q*10>=d; label(90,y+62,'attempt %d'%(i+1),.1+i*.3,sz=38,an='l')
        with al(ez(.2+i*.3)): box(X,y,max(4,min(k,q*1250)),95,P['green' if done else 'gray'][1 if done else 0],P['green'][1],3,8)
        if q*10>d:
            with al(ez(f)): box(X+k+6,y+20,max(4,q*1250-k-6),55,P['gray'][0],P['gray'][1],3,8,[10,8])
    line([(1592,265),(1592,775)],TX['green'],7,ez(w+1.4)); label(1715,530,'compare',w+1.6,'green',42,w=220); label(960,855,'the fast ones wait, and get old',g-.3,'red',50); pulse([(330,790),(1580,790)],z,z+2,TX['yellow'],16)
def s06(b):
    o=cue(0,'just one'); a=cue(0,"As soon as"); n=cue(0,'nothing to compare'); z=cue(0,'So how')
    for i in range(4):
        y=240+i*135; t=o+i*.3; bx(90,y,330,105,'task %d'%(i+1),'gray',44,None,.1+i*.15); arrow((435,y+52),(535,y+52),t); bx(555,y,420,105,'attempt','blue',44,None,t+.1); path([(990,y+52),(1290,y+52)],a+.3+i*.3,P['teal'][1],8)
    bx(1310,240,520,510,'model','teal',64,None,.3); label(960,845,'no group, no waiting',a+1.8,'green',50); label(1130,398,'?',z,'yellow',100,w=200); pulse([(560,775),(970,775)],n,n+1.8,TX['yellow'],16)
def s07(b):
    g=cue(0,'Is that good'); d=cue(0,'It depends'); t=cue(0,"So there's"); e=cue(0,'It guesses'); v=cue(0,"That's called"); z=cue(0,"And the guess")
    page(180,260,220,270,.1,'blue',6,2); label(290,610,'1 point',.5,'blue',56); label(290,690,'good or bad?',g,'yellow',44,w=420)
    person(1300,400,85,t,'purple'); label(1300,620,'value model',v,'purple',54,w=600); label(1300,300,'?',e,'yellow',1) if 0 else None
    with al(ez(e)): box(700,300,330,120,P['purple'][0],P['purple'][1],4,30); text(865,376,'maybe 0.8?',46,INK,1,an='c'); line([(1040,360),(1140,360)],P['purple'][1],6)
    label(865,490,'expected points',e+.4,'purple',42,w=420); path([(420,800),(1500,800)],z,TX['yellow'],6,False) if 0 else None
    pulse([(520,395),(690,395)],d,d+1.4,TX['yellow'],16); label(960,840,'better than expected?',z,'green',56)
def s08(b):
    E=((cue(0,'it expects a lot'),cue(0,'only a little')),(cue(1,'it expects very'),cue(1,'is a big')))
    for i,(n,e,d,t) in enumerate((('easy task',.8,'+0.2',.1),('hard task',.1,'+0.9',cue(1,'On a hard')))):
        y=265+i*290; te,tw=E[i]; label(90,y+95,n,t,sz=48,an='l')
        with al(ez(t+.1)): box(420,y+15,1000,130,P['gray'][0],LINE,3,10)
        with al(ez(te)): box(420,y+15,1000*e*ez(te,.8),130,P['purple'][1],None,0,10)
        with al(ez(tw)): box(420+1000*e,y+15,1000*(1-e)*ez(tw,.8),130,P['green'][1],None,0,8)
        label(420,y+205,'expected: %s'%e,te+.3,'purple',42,'l',400); label(1420,y+205,'better: %s'%d,tw+.4,'green',50,'r',500); label(1640,y+95,'1 point',cue(0,'The agent gets') if i==0 else cue(1,'So the same'),'blue',48,w=340)
    z=cue(1,'But there'); k=cue(1,'and the model learns'); pulse([(520,850),(1420,850)],k,k+1.8,TX['green'],16); pulse([(420,850),(1420,850)],z,z+1.8,TX['yellow'],16); note('The numbers are only an example. The full bar is 1 point.')
def s09(b):
    w=cue(0,'learns the wrong'); u=cue(0,'gets unstable'); t=cue(0,'in four'); z=cue(0,"Each one makes")
    bx(90,270,480,200,'wrong guess','purple',54,None,.1); arrow((585,370),(685,370),w-.2,TX['red'],9); bx(700,270,480,200,'wrong lesson','teal',54,None,w); arrow((1195,370),(1295,370),u-.2,TX['red'],9); bx(1310,270,520,200,'unstable','red',54,None,u)
    for i in range(4): bx(90+i*440,610,420,160,str(i+1),'purple',72,None,t+i*.25)
    label(960,850,'four kinds of care',t+1,'purple',46); pulse([(90,585),(1830,585)],z,z+1.6,TX['yellow'],16)
def s10(b):
    a=cue(0,'For each step'); q=cue(0,'it takes two'); k=cue(0,'it keeps'); z=cue(0,'But it also')
    label(90,370,'main model',.1,'teal',48,'l'); label(90,650,'value model',.5,'purple',48,'l')
    for i in range(3):
        bx(480+i*450,290,400,130,'step','teal',46,None,a+i*.3); [bx(480+i*450+j*205,570,195,130,'step','purple',42,None,q+i*.5+j*.25) for j in range(2)]
    label(960,820,'two for one: it keeps up',k,'green',52); pulse([(480,740),(1780,740)],z,z+2,TX['yellow'],16)
def s11(b):
    k=cue(0,'two kinds'); a=cue(0,'The attention'); u=cue(0,'caused most'); f=cue(1,'So they stay'); o=cue(1,'Only the other'); e=cue(1,'the expert'); z=cue(1,'What else')
    for i in range(6):
        at=i%2==0; c='gray' if at and kit.G.T>f+.3 else 'yellow' if at else 'purple'; y=235+i*98; bx(90,y,880,84,'attention' if at else 'experts',c,42,None,.1 if i==0 else k+i*.2)
        if at: lock(910,y+48,f+i*.12,'gray',False,.55)
        else: path([(985,y+42),(1090,y+42)],o+i*.12,P['purple'][1],7)
    if kit.G.T<f: pulse([(130,225),(130,825)],.8,k,TX['yellow'],14)
    for j in range(3): pulse([(100+(j%2)*860,240+j*196),(960-(j%2)*860,240+j*196),(100+(j%2)*860,240+j*196)],u,u+2,TX['red'],16)
    label(1440,360,'attention:',a,'yellow',50,w=700); label(1440,430,'connects the words',a+.4,INK,42,w=700); label(1440,500,'most of the unrest',u,'red',46,w=700); label(1440,570,'frozen',f+.2,'gray',54,w=700); label(1440,730,'experts: go on learning',e,'purple',50,w=700); pulse([(1130,800),(1750,800)],z,z+1.8,TX['yellow'],16)
def s12(b):
    S_=[('act','teal'),('reply','gray'),('act','teal'),('reply','gray'),('act','teal')]; a=cue(0,'An agent acts'); p=cue(0,'a program replies'); w=cue(0,"isn't its own"); t=cue(0,'the calculation jumps'); z=cue(0,'And how')
    for i,(n,c) in enumerate(S_): bx(100+i*350,420,310,170,n,c,56,None,.1 if i==0 else (a if c=='teal' else p)+i*.2)
    label(255,650,'by the agent',a+.6,'teal',42,w=330); label(605,650,'by a program',p+.6,'gray',42,w=330)
    for i in (1,3):
        with al(ez(w)): box(92+i*350,412,326,186,None,TX['gray'],5,16,[14,10])
    for k in range(2): path([(255+k*700,405),(255+k*700,300),(955+k*700,300),(955+k*700,405)],t+k*.7,P['purple'][1],10)
    label(960,780,'jump over the replies',t+.6,'purple',52); pulse([(1655,840),(255,840)],z,z+1.8,TX['yellow'],16)
def s13(b):
    d=cue(0,'a lot of data'); u=cue(0,'useful'); z=cue(0,"Together, these")
    for i in range(48): page(100+(i%12)*70,250+(i//12)*125,54,96,.1+i*.05,'purple',3,i)
    arrow((960,490),(1130,490),d); person(1440,420,85,.6,'purple'); label(1440,640,'value model',.8,'purple',52,w=600); stream((960,490),(1130,490),d+.3,4,.4,'purple',14); label(1440,730,'useful from the beginning',u,'green',46,w=760)
    pulse([(100,790),(920,790)],z,z+2.2,TX['yellow'],16); label(510,865,'stable?',cue(0,"Together, these"),'yellow',48,w=800)
def s14(b):
    W=['open','the','file','and','check','it']; P0=[.6,.8,.5,.7,.2,.6]; P1=[.62,.78,.1,.72,.24,.55]; h=cue(0,'How likely was'); n=cue(0,'And how likely'); f=cue(1,'too far apart'); g=cue(1,'is ignored'); z=cue(1,"So there")
    label(90,460,'then',h,'yellow',46,'l'); label(90,640,'now',n,'teal',46,'l')
    for i,w in enumerate(W):
        x=330+i*250; bad=i==2; bx(x,240,225,100,w,'red' if bad and kit.G.T>g else 'gray',44,None,.1+i*.12)
        for y,V,t,c in ((380,P0,h+.3+i*.2,'yellow'),(560,P1,n+.3+i*.2,'teal')):
            with al(ez(t)): box(x,y,225,120,P['gray'][0],LINE,2,8); box(x,y+120*(1-V[i]*ez(t,.6)),225,120*V[i]*ez(t,.6),P[c][1],None,0,6)
        if bad:
            strike(x,240,225,100,g)
            with al(ez(f)): box(x-10,370,245,322,None,TX['red'],7,14)
    label(960,770,'full box: certain to come next',h+1.7,'gray',36) ; label(960,860,'too far apart',f+.2,'red',52); pulse([(705,800),(705,720)],z,z+1.2,TX['yellow'],14); note('The words and values are only an example.')
def s15(b):
    F=lambda v:170+math.log(v/.25)/math.log(48)*1600; y=440; a=cue(0,"There's an"); p=cue(1,'only cuts'); d=cue(1,'SAO drops'); z=cue(1,'But what if')
    with al(ez(.1)): box(170,y-40,1600,80,P['gray'][0],LINE,2,8)
    with al(ez(a+.4)): box(F(.7),y-40,F(6)-F(.7),80,P['green'][0],P['green'][1],4,8)
    for v,s in ((.7,'0.7'),(6,'6')): line([(F(v),y-70),(F(v),y+70)],TX['green'],7,ez(a+.6)); label(F(v),y-95,s,a+.8,'green',50,w=160)
    label((F(.7)+F(6))/2,y-95,'allowed range',a+.5,'green',46,w=560)
    for v,w,s,c,l in ((1.1,'A word that','1.1','green','counts'),(.4,'One that has','0.4','red','dropped'),(9,'And so is','9','red','dropped')):
        t=cue(0,w)+.6
        with al(ez(t)): dot(F(v),y,30,P[c][1])
        label(F(v),y+130,s,t,c,50,w=160); label(F(v),y+190,l,t+.4,c,42,w=220)
    bx(170,730,780,120,'PPO: cuts some of them','gray',46,None,p); bx(990,730,780,120,'SAO: drops them all','teal',46,None,d); pulse([(F(.7),y),(F(6),y)],z,z+1.8,TX['yellow'],16); o=cue(1,'That takes'); pulse([(1000,870),(1760,870)],o,o+1.8,TX['teal'],14); k=cue(0,'And so is'); pulse([(F(9),y-75),(F(6),y-75)] if 0 else [(F(.4),y+225),(F(9),y+225)],k+1.6,k+3.4,TX['red'],14); note('Scale: how many times as likely as before. This range is from the math tests. PPO’s cut also depends on whether the attempt was good or bad.')
SX=[40*i for i in range(1,25)]
F3=dict(GD=[83.8,84.5,84.6,84.8,87.1,86.4,87.7,86.9,88.5,89.2,88.4,90.5,88.2,88.7,89.3,92.1,92.3,90.0,92.3,92.9,93.7,93.6,93.6,94.4],SAO=[80.6,83.8,86.7,85.9,87.4,89.8,89.2,90.5,89.7,92.6,89.8,92.9,94.2,94.9,95.7,95.5,96.0,94.2,95.3,95.8,97.3,95.3,97.1,95.8],G=[80.2,79.6,84.3,70])   # Figure 3, left, read from the drawing
def s16(b):
    o=cue(0,'ordinary GRPO'); w=cue(0,'With the rule'); s=cue(0,'SAO uses'); h=cue(0,"it's ahead"); z=cue(0,'What does'); q=lambda V:[(x/1000,(v-70)/30) for x,v in zip(SX,V)]
    F=chart(230,780,1330,270,'','',.1); label(230,248,'right answers, in %',.3,'gray',34,'l',600); label(780,868,'training steps',.5,'gray',34)
    for v in (70,80,90,100): label(214,F(0,(v-70)/30)[1]+10,str(v),.6+(v-70)*.02,'gray',30,'r')
    for v in (500,1000): label(F(v/1000,0)[0],822,f'{v:,}',1.4+v/2500,'gray',30)
    series(F,q(F3['G']),'red',o,1.6,False,None,9); label(F(.2,0)[0],F(0,.1)[1],'GRPO collapses',o+1.5,'red',44,'l')
    series(F,q(F3['GD']),'green',w,1.8,False,None,9); label(1360,F(0,.76)[1]+22,'GRPO with rule',w+1.5,'green',46,'l'); series(F,q(F3['SAO']),'teal',s,2.2,False,None,9); label(1360,F(0,.88)[1],'SAO',s+1.6,'teal',52,'l')
    pulse([F(*p) for p in q(F3['SAO'])],h,h+2,INK,16); pulse([(1000,885),(1330,885)] if 0 else [F(0,.02),F(1,.02)],z,z+1.8,TX['yellow'],16); note('Math competition AIME 2025. The curves are read from the drawing in Figure 3. SAO trained for about a thousand steps.')
def s17(b):
    f=cue(0,'And it fixes'); g=cue(0,'SAO gets'); z=cue(0,'But it needs')
    for i,(n,R,k) in enumerate((('math competition',[('GRPO',84.2,'gray',.5),('with rule',93.5,'green',1.1),('SAO',97.3,'teal',g)],4.4),('real software bugs',[('before',23.0,'gray',f),('GRPO with rule',27.0,'green',f+.7),('SAO',29.8,'teal',f+1.4)],12.5))):
        x=90+i*930; label(x+380,250,n,.1 if i==0 else f-.3,sz=44,w=800); line([(x-10,790),(x+790,790)],LINE,4,ez(.1 if i==0 else f-.3))
        for j,(l,v,c,t) in enumerate(R):
            h=v*k*ez(t,.8)
            with al(ez(t)): box(x+j*265,790-h,230,h,P[c][1],None,0,10)
            label(x+j*265+115,768-v*k,'%.0f%%'%v,t+.4,c,46,w=200); label(x+j*265+115,845,l,t,c,36,w=255)
    pulse([(90,885),(1800,885)],z,z+2,TX['yellow'],16); note('Solved tasks in AIME 2025 (with Python) and SWE-bench Verified. The model is Qwen3-30B-A3B. The two scales differ.')
F5=dict(SAO=[.251,.267,.295,.355,.412,.462,.488,.51,.547,.587,.6,.447,.26,.38,.582,.633,.662,.701,.728,.645,.37,.114,.082,.181,.399,.601,.672,.686,.689],RM=[.282,.29,.362,.492,.573,.613,.658,.701,.713,.733,.663,.439,.334,.312,.272,.286,.325,.399,.467,.522,.437,.256,.202,.287,.443,.547,.567,.575,.593])   # Figure 5b, read from the drawing, every 15 steps
def s18(b):
    c1,c2,c3=cue(0,'from cute'),cue(0,'to dramatic'),cue(0,'and then to'); d=cue(0,'the score drops'); r_=cue(1,'SAO recovers'); g=cue(1,'The gray line'); k=cue(1,"GRPO can't"); z=cue(1,"So what's")
    F=chart(230,740,1690,280,'','',.1); label(230,255,'points from the reader',.3,'gray',34,'l',600); E=(0,155/422,290/422,1); u=lambda V,a,e:[(i*15/422,V[i]/.85) for i in range(a,e)]
    for i,(n,c,t) in enumerate((('cute','red',c1),('dramatic','purple',c2),('classical','yellow',c3))):
        with al(ez(t)): box(F(E[i],0)[0]+3,F(0,1)[1],(E[i+1]-E[i])*1460-6,F(0,0)[1]-F(0,1)[1],P[c][0],None,0,0)
        label(F((E[i]+E[i+1])/2,0)[0],795,n,t,c,46,w=420)
    series(F,u(F5['SAO'],0,11),'teal',c1+.2,1.0,False,None,10); series(F,u(F5['SAO'],10,20),'teal',c2+.2,1.0,False,None,10); series(F,u(F5['SAO'],19,29),'teal',c3+.2,1.0,False,None,10); label(1715,F(0,.81)[1]+10,'SAO',c3+1.1,'teal',44,'l',140)
    for i,p in enumerate((12,22)): x,y=F(p*15/422,F5['SAO'][p]/.85); label(x+14,y+8 if i==0 else y-60,'',d) if 0 else None; pulse([F(p*15/422,.95),F(p*15/422,F5['SAO'][p]/.85)],d+i*.5,d+1.4+i*.5,TX['red'],18)
    pulse([F(*q) for q in u(F5['SAO'],12,19)],r_,r_+1.6,INK,17); series(F,u(F5['RM'],0,29),'gray',g,2.4,False,None,8); label(1715,F(0,.70)[1]+16,'average',g+2,'gray',34,'l',150)
    label(960,868,'GRPO: needs a group of answers',k+.3,'red',46); pulse([(230,895),(1690,895)] if 0 else [(230,278),(1690,278)],z,z+1.8,TX['yellow'],16); note('Read from the drawing in Figure 5b. “Dramatic” is a Japanese style called chuunibyou. Gray: the average of the last 128 scores.')
def s20(b):
    w=cue(0,'Without it'); l=cue(0,'And with less'); p=cue(1,'But it has'); g=cue(1,'SAO was'); z=cue(1,"Sometimes, the"); pulse([(100,882),(1820,882)],z,z+1.8,TX['yellow'],14)
    hbars([('SAO',74.8,'teal',.2,'75%'),('no value model',55.3,'red',w,'55%'),('one step, not two',69.8,'gray',l,'70%'),('nothing frozen',74.5,'gray',l+.8,'74.5%')],y=240,x=560,W=950,h=92,gap=118,size=42,vsize=48); bx(90,750,840,115,'price: a second model','purple',46,None,p+.3); mm=cue(1,'a second model needs'); pulse([(100,732),(920,732)],mm,mm+2,TX['purple'],14); bx(990,750,840,115,'used to train GLM-5.2','teal',46,None,g+.3); v=cue(1,'to train a very'); pulse([(1000,732),(1820,732)],v+.6,v+2.8,TX['teal'],14); note('BeyondAIME, Table 4. “No value model”: it uses the average of the last eight scores instead. GLM-5.2 has 750 billion weights.')
def s21(b):
    l,v,i_=cue(0,'learn from'),cue(0,'Let a'),cue(0,'And ignore')
    for i,(a,c,t) in enumerate((('learn right away','teal',.1),('know what to expect','purple',v),('ignore old words','orange',i_))): bx(90+i*590,560,550,130,a,c,46,None,t)
    for k in range(3): 
        with al(ez(.3+k*.3)): box(150,280+k*75,[180,320,250][k],52,P['teal'][1],None,0,8)
        arrow((160+[180,320,250][k],306+k*75),(560,306+k*75),l+.3+k*.3,TX['teal'],6)
    person(955,360,72,v+.2,'purple'); bx(1370,310,340,120,'file','red',50,None,i_+.2); strike(1370,310,340,120,i_+.7); label(960,830,'arxiv.org/abs/2607.07508',i_+1.2,TEAL,44)
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s18': [(230, 898, 1600, 0, 1, 8.3)]}
moves(globals(),MOVE)
