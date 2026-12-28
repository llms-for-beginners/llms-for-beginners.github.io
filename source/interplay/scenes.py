import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('green','#17361F','#4FA34F','#92D592'); color('red','#43201F','#D9625A','#FF9F98'); color('blue','#16324A','#3F8FC0','#8FC8EC'); color('gold','#40351A','#C99A2C','#F0CC78')   # as in the paper: gray = pretraining, green = practice, red = beyond, blue = mid-training + RL, gold = RL alone
CH=['1 Introduction','2 A small world','3 Question 1','4 Question 2','5 Question 3','6 Question 4','8 Conclusion']
kit.SEC={0:'#DDE1E8',1:TX['purple'],2:TX['red'],3:TX['green'],4:TX['blue'],5:TX['gold'],6:TX['yellow']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Polishing, or new skills?'),'s02':(0,'Section 1','Nobody knows what they’ve seen'),'s03':(1,'Section 2.1','Stories with counted steps'),'s04':(1,'Section 2.2','Known, just beyond, far beyond'),'s05':(1,'Section 2.3','128 tries'),'s06':(2,'Section 3','Practice with what it knows'),'s07':(2,'Section 3','The right difficulty'),'s08':(2,'Section 3','A practical rule'),
's09':(3,'Section 4','From the zoo to the school'),'s10':(3,'Section 4','How big must the seed be?'),'s11':(3,'Section 4','Practice needs a seed'),'s12':(4,'Section 5','Dividing the computing'),'s13':(4,'Section 5','It depends on the goal'),'s14':(4,'Section 5','Better than practice alone'),'s15':(5,'Section 6','Right answer, wrong way'),'s16':(5,'Section 6','Check every step'),'s17':(5,'Section 6','Does it help?'),'s18':(6,'Limits','One small model'),'s19':(6,'Section 8','In short')}
FIG={'s03':'Drawn from Figure 2','s04':'Drawn from Figure 2','s06':'Figure 3','s07':'Figure 3','s09':'Drawn from Figure 2','s10':'Figure 1','s13':'Drawn from Figure 6','s14':'Figure 1','s16':'Drawn from Equation 3','s17':'Figures 7 and 8','s18':'From Section 2.4'}
G_=lambda:kit.G.T
def glow(x,y,w,h,t,c='yellow'):
    with al(ez(t)): box(x,y,w,h,None,TX[c],5,14)
def upto(t): return al(1-ez(t-.3,.3))
def mark(cx,cy,v,t,r=38):
    "a right (tick) or wrong (cross) try"
    with al(ez(t,.3)):
        dot(cx,cy,r,P['green' if v else 'red'][1]); w=max(3,r*.2)
        if v: line([(cx-r*.45,cy),(cx-r*.1,cy+r*.36),(cx+r*.5,cy-r*.4)],BG,w)
        else: line([(cx-r*.36,cy-r*.36),(cx+r*.36,cy+r*.36)],BG,w); line([(cx+r*.36,cy-r*.36),(cx-r*.36,cy+r*.36)],BG,w)
KC=lambda n:0 if n<=10 else 1 if n<=14 else 2
GN3=(('known','gray'),('just beyond','green'),('far beyond','red'))
def lad(on=None,t=-1,y=265):
    "the row of stories, small, at the top: one column for each number of steps. on = the group that is lit"
    q=ez(t)
    for n in range(2,21):
        k=KC(n); c=GN3[k][1]; h=14+n*2.6
        with al(1-(.72*q if on is not None and k!=on else 0)): box(90+(n-2)*48,y-h,42,h,P[c][1],None,0,4)
    for k,(s,c) in enumerate(GN3):
        with al(1-(.6*q if on is not None and k!=on else 0)): text(1050+(0,175,455)[k],y-14,s,36,TX[c],1)
def s00(b):
    title_slide(b[0],['On the Interplay of','Pre-Training, Mid-Training, and RL'],['on Reasoning Language Models'],'Charlie Zhang, Graham Neubig, Xiang Yue','Carnegie Mellon University  ·  December 2025',[('Paper','arxiv.org/abs/2512.07783'),('Code','github.com/Interplay-LM-Reasoning')])
    for i,(s,c,h) in enumerate((('read','gray',110),('study','blue',190),('practice','green',270))): box(1330+i*165,760-h,150,h,P[c][0],P[c][1],4,10); text(1405+i*165,800,s,32,TX[c],1,an='c')
def s01(b):
    if G_()<b[1]-.05:
        g,n,r=cue(0,'her score'),cue(0,'Did she'),cue(0,'Or did'); person(300,460,75,.1,'purple','the student')
        for i in range(5): page(480+i*62,390+(i%2)*12,54,80,.4+i*.35,'gray',seed=i)
        line([(960,720),(960,300)],MUT,4,ez(.3)); line([(960,720),(1220,720)],MUT,4,ez(.3))
        for i,(h,c) in enumerate(((190,'gray'),(350,'green'))):
            with al(ez(.5 if i==0 else g)): box(985+i*115,720-h*ez(.5 if i==0 else g,.7),95,h*ez(.5 if i==0 else g,.7),P[c][1],None,0,8)
        label(1090,780,'her score',g+.1,INK,44); arrow((830,440),(930,440),g-.4,INK,6)
        bx(1330,330,490,130,'something new?','purple',50,None,n); bx(1330,540,490,130,'more reliable?','yellow',50,None,r); arrow((1235,440),(1320,400),n-.1,MUT,5); arrow((1235,560),(1320,600),r-.1,MUT,5); pulse([(480,520),(790,520)],r+1.6,r+3.4,INK,13); pulse([(1235,560),(1320,600)],r+3.2,r+4.4,TX['yellow'],13)
    else:
        T=[cue(1,'First it reads'),cue(1,'Then it reads'),cue(1,'At the end')]; m=cue(1,"That's mid")
        for i,(n,c) in enumerate((('reading','gray'),('mid-training','blue'),('practice','green'))):
            x=110+i*600; bx(x,470,480,120,n,c,54,None,T[i] if i!=1 else m)
            if i: arrow((x-110,530),(x-12,530),T[i],INK,6)
        for i in range(12): page(120+i*38,330,34,115,T[0]+.2+i*.1,'gray',seed=i)
        for i in range(4): page(790+i*82,330,74,115,T[1]+.3+i*.15,'blue',seed=i)
        for i,v in enumerate((0,1,1,0,1)): mark(1385+i*90,390,v,T[2]+.3+i*.2)
        pulse([(110,620),(1790,620)],T[2]+1.6,T[2]+3.8,INK,13)
        p,o,q=cue(2,'practice only'),cue(2,'Others say'),cue(2,"And that's"); bx(860,690,430,130,'only polishes','yellow',48,None,p); bx(1390,690,430,130,'new skills','purple',48,None,o); path([(1480,600),(1480,640),(1075,640),(1075,682)],p-.1,TX['yellow'],6); arrow((1605,600),(1605,682),o-.1,TX['purple'],6)
        label(480,770,'which one?',q,INK,54,w=500); pulse([(860,860),(1820,860)],q+.3,q+2.2,INK,14); note('In the paper, practice with rewards is called RL, and the first reading is pretraining.')
def s02(b):
    h,n,w,o,q=cue(0,'read so much'),cue(0,'Nobody knows'),cue(0,'When a model'),cue(0,'Or had it'),cue(0,"You'd have")
    for i in range(60):
        c='yellow' if i==27 and G_()>o else 'gray'
        with al(1-.0): page(110+(i%12)*82,240+(i//12)*125,70,108,h-1.2+i*.05 if i>5 else .1+i*.05,c,4,i)
    label(600,905,'what was in there?',n,'yellow',50); arrow((1120,480),(1220,480),.5,INK,6); bx(1240,410,250,140,'model','purple',52,None,.6); page(1600,250,190,120,w,'yellow',4,27); label(1695,425,'a problem',w+.1,'yellow',40,w=300); arrow((1620,440),(1500,470),w+.3,TX['yellow'],6); mark(1365,640,1,w+1.2,46); arrow((1365,558),(1365,588),w+1,INK,6)
    label(1300,770,'new?',cue(0,'was it new'),INK,50); label(1645,770,'or seen before?',o,'yellow',50,w=370); path([(352+20,425),(352+20,400)],o+.2,TX['yellow'],0) ; glow(110+3*82-8,240+2*125-8,86,124,o); pulse([(400,560),(1240,480)],o+.5,o+2.2,TX['yellow'],14); pulse([(110,870),(1080,870)],q,q+2,TX['yellow'],14)
def animals(x,y,n,c,t,ev=.1,r=17):
    for i in range(n):
        with al(ez(t+i*ev,.25)): dot(x+(i%4)*46,y+(i//4)*46,r,P[c][1])
STO=(('There are 2 elephants.','There are 2','blue'),('There are 4 more lions than elephants.','There are 4','gold'),('How many animals are there?','How many','yellow'))
def s03(b):
    for i,(s,w,c) in enumerate(STO):
        t=cue(0,w)
        with al(ez(t)): box(110,235+i*100,1010,84,P[c][0],P[c][1],3,10); text(140,235+i*100+55,s,42,INK,1)
    page(1300,250,150,190,.1,'purple',6); label(1500,330,'a program',.3,'purple',46,'l'); label(1500,385,'writes the stories',cue(0,'writes'),INK,38,'l',330)
    l,a,tw_,k,lg,q=cue(1,'First you'),cue(1,'and then all'),cue(1,"That's two"),cue(1,'The program'),cue(1,'much longer'),cue(1,"But the model")
    bx(110,610,360,130,'2 elephants','blue',46,None,b[1]-.6); animals(200,780,2,'blue',b[1]-.4)
    arrow((482,675),(662,675),l,TX['gold'],7); label(572,650,'+ 4',l,'gold',44); bx(675,610,360,130,'6 lions','gold',46,None,l+.4); animals(780,780,6,'gold',l+.6)
    arrow((1047,675),(1227,675),a,TX['yellow'],7); label(1137,650,'+ 2',a,'yellow',44); bx(1240,610,360,130,'8 animals','yellow',46,None,a+.4); animals(1330,780,6,'gold',a+.6); animals(1330+92,826,2,'blue',a+1.2)
    label(572,765,'step 1',tw_-.2,INK,42); label(1137,765,'step 2',tw_+.2,INK,42)
    for j in range(8): 
        with al(ez(lg+j*.12)): box(1300+j*62,500-8*(j%2),46,46,P['purple'][1],None,0,8); (line([(1346+j*62,523-8*(j%2)),(1362+j*62,523-8*((j+1)%2))],MUT,4) if j<7 else None)
    pulse([(1300,480),(1790,480)],lg+1,lg+2.6,INK,13); pulse([(110,890),(1790,890)],q+.2,q+2.4,TX['yellow'],14)
def s04(b):
    X=lambda n:150+(n-2)*86; T=[cue(0,'stories with up'),cue(1,'just beyond'),cue(1,'far beyond')]; q=cue(1,'Now, how')
    label(110,260,'stories, by number of steps',.1,INK,44,'l')
    for n in range(2,21):
        k=KC(n); c=GN3[k][1]; h=60+n*14
        with al(ez(.2+n*.04)): box(X(n),690-h,74,h,None,LINE,2,8); 
        if n in (2,10,11,14,15,20): label(X(n)+37,738,str(n),T[k] if k else .6,INK,38)
        with al(ez(T[k]+(n%9)*.08)): box(X(n),690-h,74,h,P[c][0],P[c][1],4,8)
    for k,(x,(s,c)) in enumerate(zip((X(6)+37,X(12)+80,X(17)+80),GN3)): label(x,815,s,(cue(0,'So these are'),T[1],T[2])[k],c,54,w=460)
    label(X(6)+37,875,'read during training',cue(0,'So these are')+.3,INK,38)
    pulse([(X(2),690),(X(10)+74,690)],cue(0,'So these are')+.2,cue(0,'So these are')+2,INK,13); pulse([(X(2),770-20),(X(20)+74,770-20)],q,q+2.4,TX['yellow'],14)
def tries(x,y,hits,t,n=16,every=.12,s=82,cols=16,r=30):
    for i in range(n): mark(x+(i%cols)*s,y+(i//cols)*s,1 if i in hits else 0,t+i*every,r)
def s05(b):
    lad(); a,s,r,f,q=cue(0,'You let'),cue(0,'the skill is'),cue(0,"It's just"),cue(1,'every single'),cue(1,"Now practice")
    page(110,360,120,150,.2,'yellow'); label(170,560,'one story',.3,'yellow',38,w=220); arrow((245,435),(300,435),a,INK,5); tries(350,400,(10,),a+.2,32,.08); 
    glow(350+10*82-38,362,76,76,s-.4,'green'); label(350,570,'skill is there',s,'green',50,'l'); label(790,570,'but not reliable',r,'yellow',50,'l')
    y=700; page(110,y-40,120,150,b[1]-.3,'yellow',seed=2); arrow((245,y+35),(300,y+35),f-.3,INK,5); tries(350,y,(),f,32,.05); label(350,870,'can’t do it',f+1.8,'red',50,'l'); pulse([(350,620),(1660,620)],q,q+2,TX['yellow'],14)
    label(1830-180,570,'128 tries',a+1.2,INK,44,'c',330)
def two_(X,n,a,z,ta,tz,k,lo,c='green',y=800):
    line([(X,y),(X+560,y)],MUT,4,ez(ta-.2)); label(X+280,y+62,n,ta-.2,INK,48)
    for i,(v,cc,t) in enumerate(((a,'gray',ta),(z,c,tz))):
        h=(v-lo)*k
        with al(ez(t)): box(X+60+i*230,y-h*ez(t,.8),200,h*ez(t,.8),P[cc][1],None,0,10)
        label(X+160+i*230,y-h-18,f'{v}%',t+.4,cc,50)
def s06(b):
    lad(0,.3); f,m,n,c,q=cue(0,'the first try'),cue(0,'But with many'),cue(0,'nothing changes'),cue(0,'The model could'),cue(1,"Harder stories")
    two_(200,'first try',83,88,.6,f+.4,16,75); two_(980,'128 tries',99,99,m,n,16,75)
    label(230,345,'before',.8,'gray',42,'l'); label(400,345,'after practice',f+.5,'green',42,'l')
    p=cue(1,'only polishes'); glow(185,370,590,515,p); pulse([(980,395),(1540,395)],c,c+2,INK,13); pulse([(980,395),(1540,395)],c+2.2,c+4.2,INK,13); pulse([(90,290),(945,290)],q-.2,q+1.6,TX['green'],14)
    note('Read off Figure 3. The bars start at 75%.')
def s07(b):
    lad(1,.2); e,h,j,s,q=cue(0,'too easy'),cue(0,'too hard'),cue(1,'just beyond'),cue(1,"That's a new"),cue(1,"It all depends")
    label(90,345,'solved in 128 tries',.4,INK,42,'l')
    for i,(n,v,c,t) in enumerate((('before',44,'gray',.7),('too easy',42,'gray',e),('too hard',40,'red',h),('just beyond',86,'green',j))):
        y=380+i*122
        with al(ez(t)): box(430,y,v*12.5*ez(t,.9),92,P[c][1],None,0,8)
        label(400,y+62,n,t,c,48,'r',310); label(430+v*12.5+20,y+64,f'{v}%',t+.5,c,52,'l')
    pulse([(980,380),(980,832)],h+1,h+2.8,INK,13); None
    g=cue(1,'solves about'); arrow((430+44*12.5,846),(430+86*12.5,846),g,TX['yellow'],8); label(1240,900,'about twice as many',g+.2,'yellow',46); label(1380,560,'a new skill',s,'purple',62); arrow((1380,590),(1380,725),s+.2,TX['purple'],7)
    pulse([(90,290),(945,290)],q-.4,q+1.8,TX['yellow'],14); note('Read off Figure 3.')
def s08(b):
    lad(); R_=(('too easy','gray',cue(0,'If the first'),(0,1,3,4,6,7)),('practice with this','green',cue(0,'In between'),(3,6)),('too hard','red',cue(0,'If no try'),())); w=cue(0,"That's what"); st,q=cue(1,'harder tasks'),cue(1,'But what')
    mv=ez(st,1.4); pulse([(400,628),(1065,628)],R_[1][2]+1.4,w,INK,13); pulse([(400,628),(1065,628)],w+1,w+2.8,TX['green'],13)
    for i,(s,c,t,H_) in enumerate(R_):
        y=390+i*180
        for j in range(8): mark(400+j*95,y,1 if j in H_ else 0,t+.2+j*.12,36)
        page(130,y-60,95,120,t-.2,c,seed=i); arrow((240,y),(335,y),t,INK,5); label(1210,y+16,s,(w if i==1 else t+1.2),c,56,'l',600)
    glow(105,390+180-82,1720,164,w,'green')
    if G_()>st-.1: line([(75+100,390+360-70),(75+100,390+180+75)],TX['yellow'],9,mv,True); label(1210,840,'when the model is stronger',st,'yellow',44,'l',600); path([(1180,825),(1140,825),(1140,660)],st+.3,TX['yellow'],6)
    pulse([(130,890),(1100,890)],q,q+2.2,TX['purple'],14)
def zoo(y,k,t,ev=.3):
    A,c=((('2 elephants','6 lions','8 animals'),'gold'),(('2 teachers','6 students','8 people'),'purple'))[k]
    label(90,y+90,('zoo','school')[k],t-.2,c,58,'l',240)
    for i,s in enumerate(A):
        x=330+i*510; bx(x,y,390,150,s,c,48,None,t+i*ev)
        if i: arrow((x-108,y+75),(x-12,y+75),t+i*ev,INK,6); label(x-60,y+50,('+ 4','+ 2')[i-1],t+i*ev,INK,40)
def s09(b):
    z,s,m,q=cue(0,'about a zoo'),cue(0,'about a school'),cue(0,'but the math'),cue(0,"The authors"); zoo(290,0,.3); zoo(610,1,s)
    for i in range(3): line([(525+i*510,450),(525+i*510,600)],TX['yellow'],6,ez(m+i*.3),False,[12,10])
    label(1280,540,'the same math',m+.3,'yellow',50); path([(210,410),(210,600)],q,TX['green'],9); label(240,520,'carry over?',q+.2,'green',44,'l',260); pulse([(330,860),(1740,860)],q+.3,q+2.4,TX['yellow'],14); pulse([(330,860),(1740,860)],m+.6,m+2.2,INK,13)
def s10(b):
    F=chart(250,790,1330,300,'steps in the school story','solved within 128 tries',.1,[(str(n),(n-2)/18.6+.01) for n in (2,10,20)],[('0',0),('100%',.96)]); X=lambda n:(n-2)/18.6+.01
    L=[('none','gray',[(2,.0),(20,.0)],cue(0,'With no school')),('1 in 1,000','red',[(2,.96),(3,.33),(4,.09),(5,.13),(6,.02),(20,.0)],cue(0,'With one in a')),('1 in 100','green',[(2,.96),(8,.92),(12,.8),(16,.72),(20,.59)],cue(0,'But with one'))]
    label(1400,300,'school stories it read',.4,INK,40,'l',430)
    for i,(n,c,Q,t) in enumerate(L):
        series(F,[(X(a),v) for a,v in Q],c,t+.5,1.8,dots=False,lw=9); y=350+(2-i)*140; label(1400,y+68,n,t,c,48,'l',250)
        for j in range((0,1,6)[i]): page(1660+j*28,y+20,24,60,t+.2+j*.08,c,3,j)
    e,q=cue(1,'the easiest'),cue(1,'So what'); glow(1385,340,460,115,e,'yellow'); label(1610,830,'only two steps each',e+.2,'yellow',44,w=440); g=cue(0,'even for'); 
    with al(ez(g)): dot(*F(X(20),.59),18,P['green'][1])
    pulse([F(X(2),.96),F(X(8),.92),F(X(12),.8),F(X(16),.72),F(X(20),.59)],g+.3,g+2.4,INK,14); pulse([F(X(2),.96),F(X(8),.92),F(X(12),.8),F(X(16),.72),F(X(20),.59)],q,q+1.8,TX['yellow'],14); note('Values read off Figure 1. Here the model has read long stories about the zoo, and only short ones about the school.')
def plant(x,y,q,k=1.0):
    kit.G.log.append(round(q,2)); line([(x,y-16),(x,y-16-300*q*k)],P['green'][1],12)
    for i in range(3):
        h=(90+i*85)*k
        if 300*q*k>h+15: line([(x,y-16-h),(x+(80 if i%2 else -80)*k,y-16-h-44*k)],P['green'][1],10)
def s11(b):
    s,g,n,r,q=cue(0,'It needs'),cue(0,'Practice can'),cue(0,"But it can't"),cue(0,'So the reading'),cue(0,'Then how')
    for i,x in enumerate((520,1400)): line([(x-300,660),(x+300,660)],P['gold'][1],9)
    with al(ez(s)): dot(520,646,18,P['gold'][1])
    label(520,730,'a small seed',s,'gold',52); plant(520,660,ez(g+.2,2.0)); label(1400,730,'no seed',n,'red',52)
    for i,x in enumerate((520,1400)):
        for j in range(5):
            t=(g if i==0 else n)+.1+j*.12; p=ez(t,.8)
            if 0<p<1: line([(x-160+j*80,300+260*p),(x-160+j*80,335+260*p)],TX['blue'],8)
    label(960,265,'practice',g,'green',50); label(520,800,'grows',g+1.4,'green',48); label(1400,800,'nothing grows',n+.8,'gray',48); pulse([(220,860),(1700,860)],r,r+2.2,TX['gold'],14); pulse([(220,860),(1700,860)],q+.3,q+2.6,TX['yellow'],14)
def split(y,a,t,h=130,x=330,W=1450,lab=True):
    w=W*a/100*ez(t,.8)
    with al(ez(t)): box(x,y,W*a/100-8,h,P['blue'][0],P['blue'][1],4,10); box(x+W*a/100,y,W*(1-a/100),h,P['green'][0],P['green'][1],4,10)
    label(x+W*a/200,y+h/2+16,'mid-training' if a>45 else 'mid',t+.1,INK,46,w=W*a/100-24); label(x+W*a/100+W*(100-a)/200,y+h/2+16,'practice',t+.3,INK,46,w=W*(100-a)/100-20)
def s12(b):
    f,m,p,o,a,q=cue(0,"there's a fixed"),cue(0,'mid-training'),cue(0,'Or into'),cue(1,'One model'),cue(1,'Another'),cue(1,'Which one')
    pulse([(330,425),(1780,425)],1.0,f,INK,13); pulse([(1780,425),(330,425)],f,m-.1,INK,13)
    label(90,340,'computing',.1,INK,42,'l',230)
    with al(ez(.1)): box(330,265,1450*ez(.1,1),130,NEU,TX['yellow'],5,12)
    for i in range(6): page(420+i*70,275,58,105,m+.1+i*.1,'blue',seed=i)
    label(630,455,'mid-training',m,'blue',46); 
    for i,v in enumerate((0,1,0,1,1)): mark(1150+i*100,330,v,p+.1+i*.12,36)
    label(1350,455,'practice',p,'green',46)
    label(90,605,'model A',o,INK,46,'l',230); split(530,80,o+.3); label(90,795,'model B',a,INK,46,'l',230); split(720,20,a+.3); pulse([(330,690),(1780,690)],q-.2,q+2,TX['yellow'],14)
def s13(b):
    lad(1 if G_()<b[1]-.2 else 2,.2); e,m,f,p,q=cue(0,'For stories'),cue(0,'a lot of mid'),cue(1,'For stories'),cue(1,'a lot of practice'),cue(1,"You might")
    label(330,380,'just beyond',e,'green',50,'l'); split(410,80,m,150); label(1780,380,'best first try',cue(0,'best first'),'yellow',46,'r')
    label(330,650,'far beyond',f,'red',50,'l'); split(680,20,p,150); label(1780,650,'solves more',p+.8,'yellow',46,'r')
    for y,t in ((485,m+.5),(755,p+.5)): mark(210,y,1,t,50)
    glow(330+290-6,670,1172,170,q,'green'); label(960,895,'only practice?',q+.3,'green',50); pulse([(330,600),(1780,600)],m+1.4,m+3.2,INK,13)
def s14(b):
    F=chart(260,790,1240,290,'steps in the story','solved within 128 tries',.1,[(str(n),(n-15)/5.3+.02) for n in range(15,21)],[('0',0),('80%',.9)]); X=lambda n:(n-15)/5.3+.02; k=.9/80
    r,t,g,q=cue(0,'practice alone'),cue(0,'Some mid'),cue(0,'does worse'),cue(0,'And one'); A=(62,30,14,3,1,0); B=(78,47,33,14,3,0)
    series(F,[(X(n),v*k) for n,v in zip(range(15,21),B)],'blue',.6,1.4); series(F,[(X(n),v*k) for n,v in zip(range(15,21),A)],'gold',r,1.4)
    label(1290,430,'mid-training',1.2,'blue',46,'l',540); label(1290,485,'+ practice',1.4,'blue',46,'l',540); label(1290,600,'practice alone',r+.3,'gold',46,'l',540)
    for i in range(5):
        with al(ez(g+i*.12)): line([F(X(15+i),A[i]*k),F(X(15+i),B[i]*k)],TX['yellow'],6)
    label(1290,730,'the gap: 10.8 points',g+.6,'yellow',46,'l',540); pulse([F(X(n),v*k) for n,v in zip(range(15,21),B)],t,t+2.4,INK,14); pulse([(260,860),(1240,860)],q,q+2.4,TX['yellow'],14); note('Values read off Figure 1. The gap is the average for stories with 15 to 20 steps.')
def s15(b):
    u,w,m,n,c,a=.1,cue(0,'2 elephants'),cue(0,'The model makes'),cue(0,'and then another'),cue(0,'They cancel'),cue(0,'and the answer')
    for i,(s,co,t) in enumerate((('2 elephants','blue',w),('7 lions','red',m),('8 animals','yellow',n))):
        x=130+i*600; bx(x,330,420,160,s,co,54,None,t)
        if i: arrow((x-168,410),(x-12,410),t-.1,INK,7); label(x-90,382,('+ 4','+ 2')[i-1],t-.1,INK,44)
    label(940,560,'should be 6',m+.6,'red',46); label(1540,560,'should be 9',n+.6,'red',46); mark(940,630,0,m+.9,40); mark(1540,630,0,n+.9,40); arrow((1000,630),(1480,630),c,TX['yellow'],7); label(1240,600,'cancel out',c+.1,'yellow',44)
    label(130,260,'only the answer is checked',.1,INK,46,'l'); glow(1318,318,444,184,a,'green'); mark(1770,325,1,a+.3,40)
    r,q=cue(1,'rewarded'),cue(1,'How can'); bx(560,740,800,130,'full reward','green',58,None,r); path([(1770,370),(1790,370),(1790,805),(1375,805)],r-.1,TX['green'],6); label(300,825,'bad reasoning',r+.6,'red',46,w=420); pulse([(130,700),(1700,700)],q-.2,q+1.8,TX['yellow'],14)
def rbar(y,t,fa,fs,h=130):
    "one reward: answer part 20, steps part 80. fa, fs = how much of each part is filled"
    x=330; W=1450
    with al(ez(t)): box(x,y,W*.2-8,h,None,P['gold'][1],4,10); box(x+W*.2,y,W*.8,h,None,P['green'][1],4,10)
    return x,W
def s16(b):
    sm,lg=cue(0,'the final answer'),cue(0,'The larger'); st=cue(0,'check every')
    for i in range(5):
        x=330+i*320; bx(x,235,170,90,'8' if i==4 else f'step {i+1}','gold' if i==4 else 'gray',42 if i<4 else 52,None,.1+i*.08)
        if i<4: arrow((x+178,280),(x+312,280),.2+i*.08,MUT,5)
        if i<4 and G_()<b[1]-.1: glow(x-8,227,186,106,st+i*.15)
    with al(ez(sm)): box(330,430,282,120,P['gold'][0],P['gold'][1],4,10)
    label(471,505,'answer',sm,'gold',46); label(471,605,'20%',sm+.3,'gold',46)
    with al(ez(lg)): box(620,430,1160,120,P['green'][0],P['green'][1],4,10)
    label(1200,505,'steps',lg,'green',46); label(1200,605,'80%',lg+.3,'green',46); label(90,505,'reward',.6,INK,46,'l',220)
    a,h_,d,q=cue(1,'the answer is'),cue(1,'but only half'),cue(1,"So the model"),cue(1,"This change")
    mark(330+4*320+85,375,1,a,34)
    for i in range(4): mark(330+i*320+85,375,(1,0,1,0)[i],h_+i*.2,34)
    label(90,765,'it gets',a,INK,46,'l',220)
    if G_()>a-.1:
        with al(ez(a)): box(330,690,282,120,None,P['gold'][1],4,10); box(620,690,1160,120,None,P['green'][1],4,10); box(330,690,282*ez(a+.2),120,P['gold'][1],None,0,10)
        box(620,690,580*ez(h_+.3,1),120,P['green'][1],None,0,10)
    glow(1212,682,576,136,d,'red'); label(1500,870,'missing',d+.2,'red',46); label(780,870,'0.6 of 1',d+.6,INK,46); pulse([(330,650),(1780,650)],q-.2,q+1.8,TX['yellow'],14)
def s17(b):
    f,m,q=cue(0,'the first try'),cue(1,'leaves out'),cue(1,'But how')
    label(480,265,'first try right',.2,INK,50); label(480,325,'far beyond',.4,'red',40); label(1380,265,'steps left out',m-.3,INK,50); label(1380,325,'just beyond',m-.1,'green',40)
    for X,V,k,T_ in ((200,(5.6,9.9),36,(.7,f)),(1100,(9.0,1.3),40,(m,m+.6))):
        line([(X,800),(X+560,800)],MUT,4,ez(T_[0]-.2))
        for i,v in enumerate(V):
            c=('gray','green')[i]; t=T_[i]; h=v*k
            with al(ez(t)): box(X+50+i*250,800-h*ez(t,.8),210,h*ez(t,.8),P[c][1],None,0,10)
            label(X+155+i*250,800-h-18,f'{v}%',t+.4,c,50); label(X+155+i*250,855,('answer only','with steps')[i],t,c,40,w=245)
    pulse([(200,885),(760,885)],f+1,f+2.8,INK,13); pulse([(1100,885),(1660,885)],m+1.6,m+3.2,INK,13); pulse([(200,885),(1660,885)],q-.2,q+2,TX['yellow'],14)
def s18(b):
    o,e,c,r,l=cue(0,'one very small'),cue(0,'the same kind'),cue(0,'That makes'),cue(0,'But real texts'),cue(0,'and large')
    with al(ez(.1)): dot(300,430,46,P['purple'][1])
    label(300,540,'this model',.2,'purple',46); label(300,600,'100 million learned numbers',o+.4,INK,40,w=420)
    for i in range(10): page(640+(i%5)*74,340+(i//5)*108,62,94,e+i*.08,'gray',4,1)
    label(820,610,'one kind of story',e+.3,INK,42); label(820,670,'a clean test',c,'green',46)
    R=random.Random(4)
    for i in range(14):
        with al(1): page(1180+(i%7)*88+R.randint(-14,14),330+(i//7)*120+R.randint(-18,18),R.randint(48,84),R.randint(70,112),r+i*.07,R.choice(['blue','gold','red','purple','gray']),R.randint(2,6),i)
    label(1480,670,'real texts: messy',r+.3,'yellow',46)
    with al(ez(l)): box(560,740,800,130,None,P['purple'][1],4,14,[14,12])
    label(960,822,'large models: not tested here',l+.2,INK,46,w=760); pulse([(300,710),(1700,710)],l+1,l+3,TX['yellow'],14)
def s19(b):
    s,m,p,j,h=cue(0,'the long reading'),cue(0,'Mid-training'),cue(0,'And practice'),cue(0,"if it's just"),cue(1,'to check')
    for i,x in enumerate((360,960,1560)): line([(x-240,540),(x+240,540)],P['gold'][1],9)
    for k in range(3):
        with al(ez(s+k*.2)): dot(300+k*60,526,14,P['gold'][1])
    label(360,610,'reading',s,'gray',52); label(360,670,'plants the seeds',s+.3,INK,42)
    for k in range(6):
        with al(ez(m+k*.1)): line([(780+k*66,570-14),(800+k*66,528)],TX['blue'],8)
    with al(ez(m)): dot(960,500,14,P['gold'][1])
    label(960,610,'mid-training',m,'blue',52); label(960,670,'prepares the ground',m+.3,INK,42); plant(1560,540,ez(p+.2,1.8),.9); label(1560,610,'practice',p,'green',52); label(1560,670,'just beyond what it knows',j,INK,42,w=560)
    for k in range(5): mark(610+k*75,790,1,h+k*.15,30)
    label(1010,806,'check the steps, too',h,'yellow',50,'l'); label(960,890,'arxiv.org/abs/2512.07783',cue(1,'not only'),TEAL,40)
