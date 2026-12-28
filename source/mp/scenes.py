import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
CH=['1 Introduction','3.1 Three stages','3.2 The push','3.3 No waiting','4 Results','4.4 Same start','5 In practice']   # blue = math, yellow = instructions, green = programming, purple = the student
kit.SEC={0:'#DDE1E8',1:TX['yellow'],2:TX['purple'],3:TX['orange'],4:TX['green'],5:TX['blue'],6:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Many skills, one model'),'s02':(0,'Section 1','All mixed together'),'s03':(0,'Section 1','Three other ways'),'s04':(1,'Section 3.1','Stage 1: a common start'),'s05':(1,'Section 3.1','Stage 2: the specialists'),'s06':(1,'Section 3.1','Stage 3: teachers and a student'),'s07':(1,'Section 3.1','To the right teacher'),'s08':(1,'Section 3.1','A comment on every word'),'s09':(2,'Section 3.2','More often or less often'),'s10':(2,'Section 3.2','How strong is the push?'),'s11':(1,'Section 3.1','Feedback on every word'),'s12':(1,'Section 3.1','Its own texts'),'s13':(3,'Section 3.3','Hardly any extra time'),
's14':(4,'Section 4.2','How much is kept?'),'s15':(4,'Section 4.2','Even in all subjects'),'s16':(5,'Section 4.4','A stronger teacher from outside?'),'s17':(5,'Section 4.4','A second round'),'s18':(4,'Section 4.3','In a large model'),'s19':(6,'Section 5','Teams can work alone'),'s20':(6,'Section 6','In short')}
FIG={'s02':'Table 1','s03':'Table 1','s10':'Equation 3','s14':'Table 2','s15':'Table 2','s17':'Table 5','s18':'Table 3','s16':'Figure 3','s06':'Figure 1','s07':'Figure 1'}
SUB=[('math','blue'),('instructions','yellow'),('programming','green')]
def s00(b):
    title_slide(b[0],['MOPD'],['Multi-Teacher On-Policy Distillation','for Capability Integration'],'Ma, Wei, Zhao, Zhang, Xiao, and others','Xiaomi, Peking University  ·  June 2026',[('Paper','arxiv.org/abs/2606.30406')])
    for i,(s,c) in enumerate(SUB): bx(1400,190+i*130,400,105,s,c,42,None,-1); 
    bx(1400,620,400,130,'student','purple',50,None,-1); line([(1600,560),(1600,612)],INK,6,1,True)
def s01(b):
    for i,((s,c),w) in enumerate(zip(SUB,('For math','for following','for programming'))): bx(90+i*590,270,550,170,s,c,54,None,cue(0,w)-.1 if i else .1); path([(365+i*590,455),(365+i*590 if i!=1 else 955,520),(955,520),(955,590)] if i!=1 else [(955,455),(955,590)],cue(1,'you want')+i*.1,P[c][1],7)
    bx(620,610,670,190,'one model','purple',64,'can do everything',cue(1,'you want')+.4); v=cue(0,'Each subject'); pulse([(100,235),(1820,235)],v,v+1.8,INK,14); z=cue(1,'How do'); pulse([(365,850),(1545,850)],z,z+2,TX['yellow'],16)
SENT=['First','we','divide','both','sides','by','two']; TV=[70,80,60,75,90,95,10]; SV=[65,85,20,75,90,90,50]
def sent(t=.1,mark=None,step=0):
    for i,w in enumerate(SENT): bx(90+i*250,240,232,105,w,'gray' if mark and i not in mark else 'purple',42,None,t+i*step)
def bars(t,step=.18,pt=None):
    line([(90,750),(1822,750)],LINE,3,ez(t-.2))
    for i,v in enumerate(TV):
        x=90+i*250+126
        with al(ez(t+i*step)): box(x,750-v*3,92,v*3*ez(t+i*step,.4) if 0 else v*3,P['blue'][1],None,0,6)
        label(x+46,795,'%d%%'%v,pt[i],'blue',36,w=120) if pt and i in pt else None
def s02(b):
    m=cue(0,'practice everything'); u=cue(0,'When one'); d=cue(0,'another goes'); z=cue(0,'What else'); g=G.T if 0 else kit.G.T
    q=.28*(lin(.6,1.2)*0+ (ez(u,1.0) - 2*ez(d+.9,1.2))); kit.G.log.append(round(q,3)); cx,cy,R=960,620,620
    path([(cx-90,820),(cx,cy+12),(cx+90,820)],.1,P['gray'][1],10,False)
    ends=[(cx+k*R*math.cos(q),cy-k*R*math.sin(q)) for k in (-1,1)]; line(ends,INK,12,ez(.1))
    for (x,y),(s,c),t in zip((ends[0],ends[1]),(SUB[0],SUB[2]),(m,m+.5)): h=abs(math.sin(q))*200; line([(x,y),(x,y-15-h)],P['gray'][1],8,ez(t)); bx(x-190,y-150-h,380,135,s,c,48,None,t)
    label(960,260,'one up, another down',d,'red',52,w=900); pulse([(340,860),(1580,860)],z,z+2,TX['yellow'],16)
def s03(b):
    L=[('one after the other','may forget the first ones','red',.1),('copy the specialists','not its own mistakes','orange',cue(1,'Or it')),('average the weights','unreliable','yellow',cue(2,'And you could'))]; E=(cue(0,'may forget'),cue(1,'But then'),cue(2,"That's unreliable"))
    for i,(q,a,c,t) in enumerate(L):
        y=240+i*205; bx(560,y,620,175,q,'gray',46,None,t); bx(1200,y,630,175,a,c,46,None,E[i])
        if i==0: [bx(90+k*150,y+30,135,120,'✓' if 0 else str(k+1),s[1],54,None,.4+k*.4) for k,s in enumerate(SUB)]
        if i==1: page(110,y+18,110,140,t,'green',4,1); arrow((235,y+90),(345,y+90),t+.3); page(365,y+18,110,140,t+.5,'gray',4,1)
        if i==2: label(300,y+107,'(A + B) ÷ 2',cue(2,'average'),'yellow',54,w=440)
    z=cue(2,"The team"); pulse([(90,868),(1830,868)],z,z+2,TX['yellow'],16)
def s04(b):
    bx(560,250,800,180,'common start','gray',64,'the same basic training',.1); t=cue(0,'All models'); f=cue(0,'First, a'); pulse([(560,230),(1360,230),(1360,445)],f,f+1.6,INK,14)
    for i,(s,c) in enumerate(SUB+[('student','purple')]): x=90+i*445; path([(960,445),(960,520),(x+200,520),(x+200,610)],t+i*.25,P['gray'][1],7); bx(x,625,405,170,s,c,46,None,t+.4+i*.25)
    z=cue(0,'And then'); pulse([(290,850),(1630,850)],z,z+1.2,TX['yellow'],16)
def s05(b):
    bx(90,420,320,200,'start','gray',56,None,.1)
    for i,((s,c),w) in enumerate(zip(SUB,('one model practices','One practices','And one'))):
        y=250+i*200; t=cue(0,w); path([(425,520),(520,520),(520,y+80),(640,y+80)] if i!=1 else [(425,520),(640,520)],t,P[c][1],8); q=lin(t+.4,2.5)
        with al(ez(t+.2)): box(660,y,900,160,P[c][0],P[c][1],4,12); box(660,y+130,max(4,900*q),30,P[c][1],None,0,8); text(1110,y+88,'only '+s,50,INK,1,an='c')
        page(1610,y+10,110,140,t+2.6,c,4,i)
    label(960,880,'at the same time',cue(0,'at the same time'),sz=46); z=cue(0,'How do'); pulse([(1665,415),(1665,640)],z,z+1.8,TX['yellow'],16)
def s06(b):
    f=cue(0,"They're frozen")-.3; o=cue(0,'for one student'); z=cue(0,"And each")
    for i,(s,c) in enumerate(SUB): bx(90+i*590,250,550,190,s,c,54,'teacher',.1+i*.2); lock(608+i*590,262,f+i*.15,'gray',False,.7); path([(365+i*590,455),(365+i*590,530),(960,530),(960,600)] if i!=1 else [(960,455),(960,600)],o+i*.15,P[c][1],7)
    bx(620,620,670,180,'student','purple',62,None,o); label(960,865,'also from the common start',cue(0,'common start'),'purple',44); pulse([(365,480),(1545,480)],z,z+1.8,TX['yellow'],16)
def s07(b):
    w=cue(0,'writes its own'); z=cue(1,'And what'); bx(90,440,320,190,'student','purple',56,None,.1); page(200,660,100,130,w,'purple',4,1)
    for i,(s,c) in enumerate(SUB): bx(1400,235+i*215,430,170,s,c,50,None,.3+i*.2)
    label(1615,888,'teachers',.9,sz=44)
    for k,(q,c,y,i,wt,g) in enumerate((('math','blue',260,0,'If it was','the answer goes'),('programming','green',690,2,'A programming','goes to the programming'))):
        t=cue(k,wt); page(640,y-10,110,140,t,c,4,k); label(695,y+185,q+' task',t+.2,c,40,w=500); path([(425,535),(490,535),(490,y+60),(620,y+60)],t,P['purple'][1],7); path([(780,y+60),(1385,y+60)],cue(k,g),P[c][1],10)
    pulse([(1370,320),(1370,750)],z,z+2.2,TX['yellow'],16)
def s08(b):
    t=cue(0,'And for every'); r=cue(0,"The teacher reads"); z=cue(0,'Why is'); sent(.1,None,.3); bars(t+.3,.3); label(90,405,'the student’s text',2.3,'purple',40,'l'); pulse([(100,365),(1820,365)],r,r+1.6,TX['blue'],16)
    label(960,870,'how likely would the teacher write it?',cue(0,'how likely'),'blue',46,w=1400); pulse([(100,365),(1820,365)],z,z+2,TX['yellow'],16); note('The task: solve 4x = 12. The text and the values are only an example.')
def s09(b):
    d=cue(0,'Look at'); m=cue(0,'The teacher finds'); o=cue(0,'So the student'); t=cue(1,'With the word'); l=cue(1,'So this word'); a=cue(1,'And where'); n=cue(1,'nothing changes'); z=cue(1,'But how'); sent(.1); bars(.1,0,{2:d+.8,6:t+.8,4:a+.3}); pulse([(662,610),(740,545)],m,m+1.6,INK,14)
    for i,tt in ((2,d+.5),(6,t+.5),(4,a)):
        x=90+i*250+18; v=SV[i]
        with al(ez(tt)): box(x,750-v*3*ez(tt,.6),92,v*3*ez(tt,.6),P['purple'][1],None,0,6); box(80+i*250,230,252,585,None,TX['yellow'],5,14)
        label(x+46,795,'%d%%'%v,tt+.2,'purple',36,w=120)
    pulse([(600,840),(812,840)] if 0 else [(716,365),(716,745)],o+1.4,o+3,TX['green'],14)
    for i,tt,w,c in ((2,o,'more often','green'),(6,l,'rarer','red'),(4,n,'stays','gray')): label(206+i*250,870,w,tt,c,48,w=300)
    label(90,405,'purple: the student',d+.7,'purple',34,'l'); label(90,450,'blue: the teacher',.1,'blue',34,'l'); pulse([(600,900),(1720,900)],z,z+1.6,TX['yellow'],16); note('The text and the values are only an example.')
def s10(b):
    f=cue(0,'Divide the'); l=cue(0,'A logarithm'); p=cue(1,'If the teacher'); m=cue(1,"If it's lower"); z=cue(1,"But all these")
    for i,(w,t_,s_,c,r,t) in enumerate((('divide',60,20,'green','+1.1',p),('two',10,50,'red','−1.6',m))):
        y=250+i*280; bx(90,y+15,260,150,w,'purple',50,None,.1 if i==0 else .5)
        label(560,y+110,'%d%%'%t_,f+.2,'blue',62,w=200); label(700,y+110,'÷',f+.4,sz=62,w=80); label(840,y+110,'%d%%'%s_,f+.6,'purple',62,w=200); arrow((980,y+90),(1180,y+90),l,TX['orange'],9)
        with al(ez(t)): line([(1500,y+20),(1500,y+170)],TX['gray'],4); g=(110 if i==0 else -160)*ez(t+.2,.7); box(min(1500,1500+g),y+55,max(4,abs(g)),80,P[c][1],None,0,8)
        label(1740,y+113,r,t+.4,c,60,w=190)
    label(560,240,'teacher',f+.2,'blue',38,w=220); label(840,240,'student',f+.6,'purple',38,w=220); label(1080,240,'logarithm',l+.2,'orange',38,w=260); label(1500,240,'push',p,sz=38,w=200)
    pulse([(500,850),(1720,850)],z,z+2,TX['yellow'],16); note('Natural logarithm. Very strong pushes are cut off, so that the training stays stable.')
def s11(b):
    o=cue(0,"there's one"); h=cue(0,"Here, there's"); f=cue(0,'So the student'); z=cue(0,'And whose'); sent(.1)
    label(90,440,'ordinary practice',.4,'gray',46,'l'); label(90,640,'here',h,'orange',46,'l'); line([(90,510),(1822,510)],P['gray'][1],8,ez(o)); 
    with al(ez(o+.4)): dot(1706,510,34,P['gray'][1])
    for i in range(7):
        with al(ez(h+.3+i*.18)): dot(206+i*250,710,34,P['orange'][1])
    label(960,850,'fewer examples needed',f,'green',54); pulse([(100,375),(1820,375)],z,z+2,TX['yellow'],16)
def s12(b):
    i_=cue(0,'If it only'); n=cue(0,'where its own'); w=cue(0,"With its own"); p=cue(0,"That's what"); z=cue(0,'But how')
    A=[(215,500),(560,500),(980,350),(1780,350)]; B=[(560,500),(980,680),(1780,680)]
    line(A,P['gray'][1],12,ez(i_-.0,1.4)); label(1380,310,'other texts',i_+.6,'gray',46,w=780)
    person(130,465,44,.1,'purple'); line(B,P['purple'][1],12,ez(n,1.4)); label(1380,760,'its own path',n+.6,'purple',46,w=700)
    for k,(x,y) in enumerate(((770,590),(1180,680),(1420,680),(1660,680))):
        with al(ez(w+.4+k*.3)): dot(x,y,26,P['orange'][1])
    label(470,680,'here it learns',w+.6,'orange',46,w=600); label(960,865,'on-policy: practice on its own texts',p,'green',50,w=1200); pulse(A,z,z+2.4,TX['yellow'],16)
def s13(b):
    label(90,345,'student',.1,'purple',48,'l'); label(90,625,'teacher',.3,'blue',48,'l'); d=cue(0,"As soon"); s_=cue(0,"it's sent"); m=cue(0,'Meanwhile'); z=cue(0,'So how')
    for i in range(4):
        t=.3 if i==0 else m+(i-1)*.8; bx(400+i*350,265,330,130,'writes','purple',44,None,t); x=725+i*350
        if i<3: u=(s_ if i==0 else t+.8); path([(x,410),(x,545)],u-.4,P['blue'][1],7); bx(x-95,560,190,130,'reads','blue',42,None,u)
    label(960,800,'hardly any waiting',m+2.6,'green',56); pulse([(400,850),(1780,850)],z,z+2,TX['yellow'],16)
def s14(b):
    h=cue(0,'how much of'); pulse([(520,868),(1600,868)],h,h+2,TX['blue'],16); m=cue(0,'With MOPD'); x=cue(1,'Mixed practice'); a=cue(1,'Simply'); z=cue(1,"The subjects")
    for i,(n,v,c,t,l) in enumerate((('MOPD',93.7,'purple',m,'94%'),('mixed',88.2,'gray',x,'88%'),('weights, smarter',85.7,'gray',x+.9,'86%'),('copy',82.4,'gray',x+1.4,'82%'),('one by one',77.5,'gray',x+1.9,'78%'),('plain average',32.8,'red',a,'33%'))):
        y=270+i*95; label(495,y+53,n,t,sz=44,an='r')
        with al(ez(t)): box(520,y,max(4,10.8*v*ez(t,.8)),74,P[c][1],None,0,8)
        label(1640,y+53,l,t+.4,c,46,'l')
    label(520,240,'0%: the common start',.1,'gray',36,'l'); label(1600,240,'100%: the specialists',.8,'blue',36,'r'); line([(1600,260),(1600,830)],TX['blue'],5,ez(.9)); pulse([(520,868),(1600,868)],z,z+2,TX['yellow'],16); note('Average over three subjects, 30-billion model. “Smarter”: only the changes against the start are added up.')
def s15(b):
    k=cue(0,'The student keeps'); c_=cue(0,'When it copies'); l=cue(0,'or learns'); f=cue(0,'one subject falls'); z=cue(0,"The next"); F=lambda v:560+(v-.5)*2200; line([(F(.5),800),(F(1.05),800)],LINE,3,ez(.1)); [label(F(v),850,'%d%%'%round(v*100),.1,'gray',36,w=160) for v in (.5,.75,1.0)]
    for i,(n,a,e,c,t) in enumerate((('MOPD',.91,.95,'purple',.3),('mixed',.84,.91,'gray',k+1),('copy',.65,1.01,'gray',c_),('one by one',.57,.98,'gray',l))):
        y=250+i*135; label(90,y+58,n,t,c,48,'l')
        with al(ez(t+.2)): box(F(a),y,(F(e)-F(a))*ez(t+.2,.8),84,P[c][1],None,0,10)
        if i>1:
            with al(ez(f+(i-2)*.3)): dot(F(a),y+42,24,P['red'][1])
    label(F(.95)+25,308,'even',k,'purple',42,'l'); label(330,240,'',.1) if 0 else None; pulse([(F(.5),885),(F(1.05),885)],z,z+2,TX['yellow'],16); note('Each bar goes from the weakest to the strongest of the three subjects. 100% = the specialist.')
def s18(b):
    R=[('AIME 2025',.2),('HMMT 2025',1.8),('LiveCodeBench',.6),('SWE-bench',-.8),('IFBench',-2.2)]; X=1130; K=250; m=cue(0,'On most'); u=cue(0,'the student is even'); pulse([(X,835),(X,250)],u+.8,u+2.4,TX['green'],16); w=cue(1,'On two'); z=cue(1,"An even stronger"); line([(X,260),(X,810)],TX['blue'],6,ez(.1)); label(X,240,'the teacher',.1,'blue',42,w=400)
    for i,(n,v) in enumerate(R):
        y=275+i*108; t=m+i*.7 if v>0 else w+(i-3)*.6; c='green' if v>0 else 'orange'; g=v*K*ez(t+.2,.6); label(90,y+58,n,t,sz=44,an='l')
        with al(ez(t+.2)): box(min(X,X+g),y,max(6,abs(g)),78,P[c][1],None,0,8)
        label(X+v*K+(25 if v>0 else -25),y+55,('+%.1f' if v>0 else '−%.1f')%abs(v),t+.5,c,46,'l' if v>0 else 'r')
    pulse([(X,835),(X,250)],z,z+1.8,TX['yellow'],16); note('Points compared with the teacher. Five of the seven tests in Table 3; the student is ahead in the other two as well. The model has 309 billion weights.')
F3=dict(own=[49.9,53.9,55.8,57.9,55.8,55.1,56.9,58.4,57.5,57.8,58.9])   # Figure 3, left, read from the drawing, every 6 steps
def s16(b):
    t=cue(0,'They took'); g=cue(0,'got worse'); d=cue(1,'The two'); u=cue(1,'The teacher finds'); c_=cue(1,"That's why"); z=cue(1,"But the student"); q=lambda P_:[(x/60,(v-45)/15) for x,v in P_]
    F=chart(170,780,980,290,'','',.1); label(170,258,'math score, in %',.5,'gray',34,'l',500); label(575,862,'training steps',.9,'gray',34); [label(155,F(0,(v-45)/15)[1]+10,str(v),1.2+(v-45)*.03,'gray',30,'r') for v in (45,60)]; label(F(1,0)[0],820,'60',2,'gray',30)
    series(F,q([(6*i,v) for i,v in enumerate(F3['own'])]),'blue',1.4,1.6,False,None,9); label(1010,F(0,.93)[1]+10,'own teacher',2.8,'blue',42,'l')
    series(F,q([(0,49.9),(6,54.1),(12,53.1),(18,50.5),(24,47.3),(28.5,45)]),'red',g-.4,1.0,False,None,9); series(F,q([(36.5,45),(42,48.6),(48,47.3),(52,45)]),'red',g+.7,.6,False,None,9); label(1010,F(0,.12)[1],'larger teacher',t+.4,'red',42,'l')
    label(1600,300,'“unlikely”',u+.6,'red',50,w=440); label(1600,370,'“unlikely”',u+1,'red',50,w=440); label(1600,440,'“unlikely”',u+1.4,'red',50,w=440); label(1590,575,'the same start',c_,'green',50,w=460); label(1590,635,'matters',c_+.2,'green',50,w=460); pulse([F(0,.33),F(.1,.6)],d,d+1.2,TX['red'],16)
    pulse([(170,890),(1780,890)],z,z+1.8,TX['yellow'],16); note('Read from the drawing in Figure 3. The larger teacher is Qwen3-235B. The red curve leaves the picture twice at the bottom.')
def s17(b):
    N=[('start','gray'),('specialists','yellow'),('student','purple')]; X=[150,740,1330]; n=cue(0,'becomes the'); s_=cue(0,'for new'); r2=cue(0,'After the'); z=cue(0,"It sounds")
    for i,(k,c) in enumerate(N): bx(X[i],280,440,170,k,c,54,None,.1+i*.4); (arrow((X[i-1]+450,365),(X[i]-15,365),.1+i*.4) if i else None)
    path([(1550,465),(1550,545),(370,545),(370,465)],n,P['purple'][1],10); label(960,525,'new start',n+.4,'purple',42); pulse([(370,365),(960,365),(1550,365)],s_,s_+1.8,TX['purple'],18)
    for i,(l,v,s,t) in enumerate((('round 1',93.7,'94%',.9),('round 2',98.6,'99%',r2))):
        y=620+i*110; label(150,y+58,l,t,'gray' if i==0 else 'purple',48,'l')
        with al(ez(t+.1)): box(420,y,1100*v/100*ez(t+.2,.8),82,P['gray' if i==0 else 'purple'][1],None,0,8)
        label(1540,y+58,s,t+.5,'gray' if i==0 else 'purple',52,'l')
    pulse([(420,865),(1500,865)],z,z+1.6,TX['yellow'],16); note('100% = the specialists of the first round. In round 2, only math and instructions were practiced again.')
def s19(b):
    tf=cue(0,'training run fails'); g=cue(0,'only that one'); o=cue(0,'The others'); e=cue(0,'Every team'); A=o+1.2
    for i,(s,c) in enumerate(SUB):
        y=250+i*195; [person(150+k*90,y+55,30,.1+i*.3,c) for k in range(3)]; fail=i==1; T=kit.G.T; q=lin(e+i*.2,A-e) 
        if fail: q=min(q,(tf-e)/(A-e)) if T<g else .45*lin(g,A-g)
        x=P['red' if fail and tf<T<g else c][1]
        with al(ez(.3+i*.3)): box(460,y,1000,130,P[c][0],P[c][1],3,10)
        with al(ez(e)): box(460,y,max(4,1000*q),130,x,None,0,10)
        label(1490,y+82,s,.4+i*.3,c,46,'l')
        if fail and T>g: label(1300,y+82,'starts again',g,'yellow',42,w=280)
    label(960,870,'the others go on',o,'green',50)
def s20(b):
    l=cue(0,'Then let'); w=cue(0,'comments')
    for i,(s,c) in enumerate(SUB): bx(90+i*590,240,550,150,s,c,50,None,.1+i*.25); path([(365+i*590,405),(365+i*590,470),(960,470),(960,530)] if i!=1 else [(960,405),(960,530)],l+.2,P[c][1],7)
    bx(520,545,880,150,'one student','purple',62,None,l)
    for i in range(7):
        with al(ez(w+i*.12)): dot(660+i*100,745,24,P['orange'][1])
    label(960,865,'arxiv.org/abs/2606.30406',w+.9,TEAL,40)
