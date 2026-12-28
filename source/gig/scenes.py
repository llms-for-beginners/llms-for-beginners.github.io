import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
CH=['1 Introduction','4 The idea','4.2 An example','4.3 Both scores','5 Results','6 Limits']   # as in Figure 2: same colour = same situation (blue, yellow, red, green); purple = scores
kit.SEC={0:'#DDE1E8',1:TX['yellow'],2:TX['blue'],3:TX['purple'],4:TX['green'],5:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','An agent acts in steps'),'s02':(0,'Section 1','One signal at the end'),'s03':(0,'Sections 1, 4','GRPO: all steps the same'),'s04':(1,'Section 4','Trying everything costs too much'),'s05':(1,'Section 4','The same situations'),'s06':(1,'Section 4','Collect them'),'s07':(1,'Section 4','A group in a group'),'s08':(2,'Section 4.2','First attempt'),'s09':(2,'Section 4.2','Second attempt'),'s10':(2,'Section 4.2','The sooner, the more'),'s11':(2,'Section 4.2','Better than the average?'),'s12':(2,'Section 4.2','What GRPO misses'),'s13':(3,'Section 4.3','Add both scores'),'s14':(3,'Section 4.3','In the code'),
's15':(4,'Section 5.5','How often do they repeat?'),'s16':(4,'Section 5.2','Results'),'s17':(4,'Section 5.3','Questions with a web search'),'s18':(4,'Section 5.4','Both are needed'),'s19':(4,'Section 5.6','Almost free'),'s20':(5,'Section 6','The condition'),'s21':(5,'Section 6','In short')}
FIG={'s03':'Figure 1, left','s04':'Figure 1, middle','s05':'Figure 1, right, also Section 1','s06':'Figure 2, also Section 4.2','s07':'Figure 2','s08':'Figure 3','s09':'Figure 3','s10':'Equation 5','s11':'Equation 7','s13':'Equation 8','s15':'Figure 5','s16':'Table 1','s18':'Figure 4','s19':'Figure 6'}
PAT=[['blue','yellow','red','green','green'],['blue','yellow','yellow','red','orange'],['blue','red','yellow','green','purple'],['blue','yellow','red','red','green']]
def chain(y,cols,t,x0=330,g=250,s=100,every=.12,only=None):
    for i,c in enumerate(cols):
        k=x0+i*g
        if i: 
            with al(1 if only is None else 1-.75*ez(only[1])): arrow((k-g+s+12,y+s/2),(k-12,y+s/2),t+i*every)
        a=1 if (only is None or c==only[0]) else 1-.8*ez(only[1])
        with al(a*ez(t+i*every)): box(k,y,s,s,P[c][0],P[c][1],5,14)
def s00(b):
    title_slide(b[0],['Group-in-Group','Policy Optimization'],['for LLM Agent Training'],'Feng, Xue, Liu, An','Nanyang Technological University, Skywork AI  ·  May 2025',[('Paper','arxiv.org/abs/2505.10978'),('Code','github.com/langfengQ/verl-agent')])
    for r in range(3):
        for i in range(3): c=PAT[r][i]; box(1420+i*140,200+r*150,100,100,P[c][0],P[c][1],5,14)
def s01(b):
    l,c,h,n,g=[cue(0,w) for w in ('It looks','clicks on','and sees','Then it takes','That can go')]
    person(330,330,80,.1,'purple','agent'); shop(1330,215,400,330,cue(0,'shops online'))
    path([(1310,300),(560,300)],l,P['blue'][1],10); label(935,275,'looks at the page',l+.2,'blue',44); path([(560,450),(1310,450)],c,P['purple'][1],10); label(935,425,'clicks',c+.2,'purple',44)
    pulse([(1310,300),(560,300),(560,450),(1310,450)],h,h+2,TX['yellow'],18)
    k=int(max(0,min(50,(kit.G.T-n)/.07))); kit.G.log.append(k); [dot(140+i*33.5,740,12,P['purple'][1]) for i in range(k)]; label(960,830,'up to 50 steps',g,'purple',50)
def s02(b):
    q=cue(0,'So which'); m=cue(0,'And which'); o=cue(0,'one signal')
    for i in range(9):
        with al(ez(.1+i*.12)): box(90+i*172,340,125,180,P['gray'][0],P['gray'][1],4,14)
        if i: arrow((90+(i-1)*172+130,430),(90+i*172-5,430),.1+i*.12,lw=4)
    bx(1660,340,170,180,'✓ ✗','purple',50,None,o); label(1830,600,'the only signal',o+.2,'purple',44,'r'); pulse([(1745,535),(1745,640),(140,640)],q-1.4,q+.2,TX['purple'],16)
    label(530,780,'good step?',q+.3,'green',56); label(1090,780,'mistake?',m+.3,'red',56); [label(152+i*172,450,'?',.8+i*.25,sz=56) for i in range(9)]
    pulse([(140,560),(1570,560)],m+.6,m+2.6,TX['yellow'],16)
def s03(b):
    for r,(ok,w) in enumerate(((1,'If an attempt'),(0,'If it fails'))):
        y=260+r*270; t=cue(r,w); label(90,y+70,'attempt %d'%(r+1),.1+r*.3,sz=42,an='l'); on=kit.G.T>t; 
        for i in range(6):
            c=('green' if ok else 'red') if on else 'gray'
            with al(ez(.2+r*.3+i*.08)): box(380+i*190,y,120,110,P[c][0],P[c][1],5,14)
            if i: arrow((380+(i-1)*190+125,y+55),(380+i*190-5,y+55),.2+r*.3+i*.08)
            label(440+i*190,y+165,'+1' if ok else '−1',t+i*.06,c if on else 'gray',42,w=150)
        label(1640,y+75,'worked' if ok else 'failed',t-.3,'green' if ok else 'red',52,w=330)
    u=cue(0,'The agent tries'); pulse([(440,315),(1390,315)],u,u+1.6,TX['yellow'],16); pulse([(440,585),(1390,585)],u+1.4,u+3,TX['yellow'],16)
    label(960,850,'even the good ones',cue(1,'Even the good'),'red',52); z=cue(1,"It would"); pulse([(440,715),(1390,715)],z,z+2,TX['yellow'],16)
def s04(b):
    chain(470,['blue','yellow','red','green'],.1,130,440,130)
    for i in range(4):
        for k in range(4):
            t=cue(0,'try many')+i*.35+k*.05; x=195+i*440
            line([(x,465),(x-90+k*60,330)],P['gray'][1],4,ez(t)); 
            with al(ez(t+.2)): dot(x-90+k*60,315,17,P['purple'][1])
    label(960,740,'which is best?',cue(0,"Then you'd"),'purple',50); label(960,840,'far too much computing',cue(0,'far too'),'red',56); a=cue(0,'You could'); z=cue(0,"The authors found"); pulse([(270,535),(1510,535)],a+.2,a+1.6,TX['yellow'],16); pulse([(195,640),(1580,640)],z,z+1.8,TX['yellow'],16)
def rows(t,only=None,y0=240,g=155,**k):
    for r,c in enumerate(PAT): label(90,y0+68+r*g,'attempt %d'%(r+1),t+r*.25,sz=40,an='l'); chain(y0+r*g,c,t+r*.25,only=only,**k)
def s05(b):
    a=cue(0,'in the same place'); c=cue(0,'the same color'); w=cue(0,'like the same'); z=cue(0,'What does'); rows(.1)
    for i in range(4):
        with al(ez(a+i*.1)): box(322,232+i*155,116,116,None,INK,5,16)
    label(1620,410,'same color:',c,INK,46,w=420); label(1620,470,'same situation',c+.2,INK,46,w=420); label(1645,610,'the same page',w,'yellow',44,w=360)
    for k,(r_,i) in enumerate(((0,1),(1,1),(1,2),(2,2),(3,1))):
        with al(ez(w+.2+k*.15)): box(322+i*250,232+r_*155,116,116,None,TX['yellow'],6,16)
        pulse([(380+i*250,350+r_*155),(380+i*250,385+r_*155)],z+k*.2,z+1.2+k*.2,TX['yellow'],12)
def s06(b):
    t=cue(0,'You only have'); rows(.1,('yellow',t)); n=0
    bx(1590,260,250,420,' ','yellow',30,None,t+.6)
    for k in range(5): 
        with al(ez(t+.8+k*.2)): box(1625+(k%2)*105,285+(k//2)*105,85,85,P['yellow'][0],P['yellow'][1],5,12)
    c=cue(0,'For each'); pulse([(1590,470),(1300,470)] if 0 else [(700,875),(1590,875)],c,c+1.6,TX['yellow'],16)
    label(1715,740,'what did it do?',cue(0,'what the agent'),'yellow',36,w=300); label(1715,800,'how did it end?',cue(0,'how it ended'),'yellow',36,w=300)
def s07(b):
    with al(ez(cue(0,'The large'))): box(60,215,1130,650,None,P['purple'][1],5,20)
    for r,c in enumerate(PAT): chain(245+r*155,c,.1+r*.2,120,210,100,only=('yellow',cue(0,'The small')))
    label(1520,330,'large group',cue(0,'The large'),'purple',54,w=600); label(1520,395,'whole attempts',cue(0,'The large')+.2,'purple',40,w=600); label(1520,560,'small group',cue(0,'The small'),'yellow',54,w=600); label(1520,625,'steps in one situation',cue(0,'The small')+.2,'yellow',40,w=600); z=cue(1,'How does'); y_=cue(1,"That's why"); pulse([(60,215),(1190,215),(1190,865),(60,865),(60,215)],y_,y_+2.2,TX['purple'],18); label(1520,790,'group in group',y_+.3,INK,50,w=600); pulse([(1250,840),(1790,840)],z,z+2,TX['yellow'],16)
    j=cue(0,'The large'); pulse([(170,840),(1100,840)],j+1,j+2.6,TX['purple'],16); m2=cue(0,'The small'); pulse([(170,840),(1100,840)],m2+2,m2+3.6,TX['yellow'],16)
def shop(x,y,w,h,t,hi=None,th=0):
    with al(ez(t)):
        box(x,y,w,h,NEU,P['yellow'][1],5,12); text(x+w/2,y+48,'search results',32,INK,1,an='c')
        for i,s in enumerate(('1st item','2nd item')):
            on=hi==i and kit.G.T>th; box(x+20+i*(w-40)/2,y+75,(w-60)/2,h-165,P['green' if on and i==0 else 'red' if on else 'gray'][0],P['green' if on and i==0 else 'red' if on else 'gray'][1],3,8); text(x+20+i*(w-40)/2+(w-60)/4,y+75+(h-165)/2+12,s,30,INK,1,an='c')
        on=hi==2 and kit.G.T>th; box(x+20,y+h-75,w-40,58,P['red' if on else 'gray'][0],P['red' if on else 'gray'][1],3,8); text(x+w/2,y+h-35,'next page',30,INK,1,an='c')
def s08(b):
    v=cue(0,'the agent sees'); pulse([(90,300),(490,300),(490,630),(90,630),(90,300)],v,v+2,TX['yellow'],16)
    u=cue(0,'Success'); pulse([(290,700),(1740,700),(1740,545)],u+.4,u+2.1,TX['green'],16)
    label(90,265,'attempt 1',.1,sz=44,an='l'); shop(90,300,400,330,.1,1,cue(0,'it clicks')); arrow((500,465),(560,465),cue(0,"That's wrong")); bx(570,390,240,150,'wrong item','red',36,None,cue(0,"That's wrong")); arrow((820,465),(880,465),cue(0,'It goes back')); shop(890,300,400,330,cue(0,'It goes back'),0,cue(0,'clicks the first')); arrow((1300,465),(1360,465),cue(0,'and buys')); bx(1370,390,200,150,'buy','green',44,None,cue(0,'and buys')); arrow((1580,465),(1640,465),cue(0,'Success')); bx(1650,390,180,150,'✓','green',70,None,cue(0,'Success'))
    label(690,740,'the same page, twice',cue(0,'It goes back')+1,'yellow',50); path([(290,650),(290,680),(1090,680),(1090,650)],cue(0,'It goes back')+.5,P['yellow'][1],6,False)
def s09(b):
    n=cue(0,'It never'); pulse([(490,465),(890,465)],n+.6,n+2.2,TX['red'],16)
    label(90,265,'attempt 2',.1,sz=44,an='l'); shop(90,300,400,330,.1,2,cue(0,'it clicks')); arrow((500,465),(560,465),cue(0,'it clicks')+.4); bx(570,390,240,150,'next page','gray',38,None,cue(0,'it clicks')+.4); arrow((820,465),(880,465),cue(0,'It never')); bx(890,390,220,150,'✗','red',70,None,cue(0,'It never'))
    t=cue(0,"So that's"); 
    for i,(s,c) in enumerate((('1st item','green'),('2nd item','yellow'),('next page','red'))): bx(1290,260+i*150,540,120,s,c,46,None,t+i*.25)
    label(1560,770,'one situation, three choices',t+.8,sz=38,w=580); z=cue(0,'How good'); [label(1235,342+i*150,'?',z+i*.25,'yellow',80) for i in range(3)]
A1=(('2nd item','yellow'),('back','gray'),('1st item','green'),('buy','purple'))
def s10(b):
    e=cue(0,'The reward comes'); k=cue(0,'it shrinks'); m=cue(0,'So a click'); z=cue(0,'What about'); V=[.73,.81,.9,1]
    label(90,245,'attempt 1',-1,sz=44,an='l')
    for i,(n,c) in enumerate(A1):
        x=90+i*400; bx(x,270,300,120,n,c,46,None,.1+i*.25)
        if i: arrow((x-90,330),(x-10,330),.1+i*.25)
        t=e+.5 if i==3 else k+(2-i)*.6; h=V[i]*330
        with al(ez(t)): box(x+50,830-h*ez(t,.6),200,h*ez(t,.6),P[c][1],None,0,10)
        label(x+150,805-h,str(V[i]),t+.3,c,50,w=300)
        if i<3: path([(x+400+100,880),(x+200,880)],t,P['yellow'][1],7)
    line([(90,830),(1590,830)],LINE,4,ez(.4)); arrow((1590,330),(1640,330),e-.2); bx(1650,270,180,120,'✓','green',64,None,e)
    label(1615,890,'a bit less per step',k+.3,'yellow',36,'l',220) if 0 else None
    for i in (2,0):
        with al(ez(m+.3+(2-i)*.3)): box(90+i*400-8,262,316,136,None,INK,5,16)
    pulse([(240,410),(240,440),(1740,440),(1740,400)],m+1.4,m+3.2,TX['yellow'],14); pulse([(1040,905),(240,905)] if 0 else [(1490,860),(240,860)],z,z+2,TX['yellow'],16)
    note('The number 0.9 for each step back is only an example.')
def s11(b):
    I=[('1st item','0.9','+0.36','green','The first item','The first item is'),('2nd item','0.73','+0.19','yellow','The second item','The second one'),('next page','0','−0.54','red','And next page','And next page')]
    F=lambda v:470+v*800; V=(.9,.73,0); av=cue(1,'Now take'); z=cue(1,"GRPO doesn't")
    for i,(n,a,d,c,w,w2) in enumerate(I):
        y=280+i*160; t=cue(0,w); label(90,y+75,n,.1+i*.2,c,50,'l')
        with al(ez(t+.4)): box(470,y+15,max(6,V[i]*800*ez(t+.4,.9)),90,P[c][1],None,0,8)
        label(F(V[i])+25,y+80,a,t+.8,c,50,'l'); q=cue(1,w2); label(1700,y+80,d,q+.3,c,60,w=300)
        if kit.G.T>b[1]-.05: pulse([(F(.543),y+60),(F(V[i]) if V[i] else 480,y+60)],q,q+1.4,INK,16)
    n3=cue(0,'because that'); pulse([(490,660),(1550,660)],n3,n3+1.8,TX['red'],14)
    x=F(.543); label(x,790,'average',av+.4,'purple',50); label(1830,245,'against average',cue(1,'The first item is'),'gray',36,'r',360)
    with al(ez(av)): line([(x,260),(x,735)],BG,14); line([(x,260),(x,735)],TX['purple'],7)
    pulse([(470,850),(1550,850)],z,z+1.8,TX['yellow'],16); note('With 0.9 for each step back, as an example. The paper has two versions: this one, and one that also divides by the spread.')
def s12(b):
    p=cue(0,'it praises'); e=cue(0,'even the wrong'); z=cue(0,"Still, the")
    label(90,245,'attempt 1',-1,sz=44,an='l')
    for i,(n,c) in enumerate(A1):
        x=90+i*400; bx(x,270,300,120,n,c,46,None,-1)
        if i: arrow((x-90,330),(x-10,330),-1)
        if i in (0,2): label(x+150,500,'+1',p+.4+i*.2,'gray',72); arrow((x+150,400),(x+150,430),p+.2+i*.2)
    arrow((1590,330),(1640,330),-1); bx(1650,270,180,120,'✓','green',64,None,-1)
    label(90,650,'GRPO: the same praise',p+.8,'gray',50,'l'); label(240,560,'wrong click',e,'red',44)
    label(90,720,'GiGPO: 1st item above 2nd item',e+1,'yellow',50,'l') if 0 else None
    with al(ez(z)): box(75,190,1770,215,None,TX['purple'],6,18)
    label(960,800,'the whole attempt: still useful?',z+.2,'purple',54)
    pulse([(300,905),(1620,905)],b[0]+9.2,b[0]+11.2,TX['yellow'],12)
def s13(b):
    o=cue(0,'one for the attempt'); q=cue(0,'and one for'); t=cue(0,'Together'); z=cue(0,"The code shows")
    formula(230,[('the attempt','purple'),'+',('the step','yellow'),'=',('how strongly to encourage','green')],o,130,48,every=.9) if kit.G.T>o-.5 else label(960,330,'did the whole path lead to the goal?',.2,'purple',50); u=cue(0,"The score at"); pulse([(500,365),(1420,365)],u,u+2.2,TX['purple'],16)
    for i,(n,a,s,c,cc) in enumerate((('1st item',1,.36,'green','= 1.36'),('2nd item',1,.19,'yellow','= 1.19'),('next page',-1,-.54,'red','= −1.54'))):
        y=440+i*145; label(90,y+75,n,.1+i*.15,c,50,'l'); bx(420,y,260,115,('+1','+1','−1')[i],'purple',54,None,o+.3+i*.2); label(740,y+75,'+',q,INK,60); bx(800,y,300,115,('0.36','0.19','−0.54')[i],'yellow',54,None,q+.2+i*.2); label(1180,y+78,cc,t+i*.4,c,60,'l')
        with al(ez(t+.2+i*.4)): box(1480,y+20,max(0,[270,235,0][i]*ez(t+.2+i*.4,.8)),75,P[c][1],None,0,8); 
        if i==2: label(1480,y+75,'discourage',t+1.2,'red',44,'l',340)
    pulse([(420,895),(1750,895)],z,z+2,TX['yellow'],16); note('The score of an attempt is +1 for success and −1 for failure here, as an example.')
def s14(b):
    K=(('same situation','yellow',(163,164)),('compare in the small group','blue',(166,167)),('add both scores','purple',(169,170))); T_=(cue(0,'First, find'),cue(1,'Then'),cue(2,'And at the end')); z=cue(2,"Then the")
    for i,(s,c,rg) in enumerate(K):
        y=205+i*232; label(90,y+34,'%d  %s'%(i+1,s),T_[i] if i else .1,c,42,'l')
        with al(ez(T_[i]+.4)): cf('core_gigpo.py',90,y+52,1740,[rg],[((rg[1],),T_[i]+1.2,T_[i+1] if i<2 else z)],sz=26)
        pulse([(75,y+52),(75,y+205)],T_[i]+1.4,T_[i]+3,TX[c],13)
    pulse([(90,908),(1830,908)],z,z+2.4,TX['yellow'],14); pulse([(75,215),(75,860)],2.2,4.2,TX['yellow'],14); note('From the authors’ code: gigpo/core_gigpo.py',944)
def s15(b):
    if kit.G.T<b[1]-.05:
        m=cue(0,'most situations'); k=int(max(0,min(65,(kit.G.T-m)/.02))); kit.G.log.append(k)
        for i in range(100):
            with al(ez(.1+i*.008)): box(130+(i%20)*50,300+(i//20)*85,40,70,P['yellow' if i<k else 'gray'][1 if i<k else 0],None if i<k else LINE,2,6)
        label(1500,460,'over 65%',m+.6,'yellow',90,w=640); label(1500,540,'come up again',m+.8,'yellow',44); return
    N=('1','2–5','6–8','9 or more'); A=(34.2,32.2,11.0,22.7); B=(20.7,32.1,37.5,9.7); s=cue(1,'At the start'); r=cue(1,'very large'); c=cue(1,'runs in'); l=cue(2,'Later'); g=cue(2,'groups of six'); o=cue(2,'about one step'); z=cue(2,'And what'); q=ez(l,1.2)
    label(90,250,'how many steps are in a small group?',s,'gray',42,'l'); line([(150,770),(1200,770)],LINE,4,ez(s))
    for i,n in enumerate(N):
        v=lerp(A[i],B[i],q); t=s+.3+i*.25; hot=(i==3 and kit.G.T>r and q<.5) or (i==2 and kit.G.T>g); h=v*11.5*ez(t,.7)
        with al(ez(t)): box(180+i*260,770-h,200,h,P[('red' if i==3 else 'green') if hot else 'gray'][1],None,0,8)
        label(280+i*260,825,n,t,INK,40,w=250); label(280+i*260,750-v*11.5,'%.0f%%'%(A[i] if q<.5 else B[i]),t+.3,'gray',40,w=200)
    with until(l): label(1530,400,'at the start',s+.2,'red',54,w=560); label(1530,500,'running in circles',c,'red',46,w=560)
    label(1530,400,'later',l,'green',54,w=560); label(1530,500,'one step from',o,'green',46,w=560); label(1530,560,'about each attempt' if 0 else 'each attempt',o+.2,'green',46,w=560)
    pulse([(150,860),(1200,860)],z,z+2,TX['yellow'],16); note('Figure 5, iterations 10 and 140, values added up. There are eight attempts for each task.')
def s16(b):
    m=cue(0,'solves clearly'); h_=cue(0,'both in'); w=cue(0,'and in the web'); z=cue(0,'And what')
    for i,(n,a,g,t) in enumerate((('household',72.8,86.1,.2),('web shop',56.8,67.4,w-.4))):
        x=110+i*900; label(x+350,265,n,t,sz=46); line([(x+80,770),(x+620,770)],LINE,4,ez(t))
        for k,(v,c,l) in enumerate(((a,'gray','GRPO'),(g,'green','GiGPO'))):
            u=(t+.5 if k==0 else m) if i==0 else t+.4+k*.5; h=v*4.5*ez(u,.8)
            with al(ez(u)): box(x+130+k*240,770-h,180,h,P[c][1],None,0,10)
            label(x+220+k*240,745-v*4.5,'%.0f%%'%v,u+.4,c,50); label(x+220+k*240,825,l,u,c,42)
    pulse([(190,870),(1630,870)],z,z+2,TX['yellow'],16); note('Tasks solved in ALFWorld and WebShop, with a model of 1.5 billion weights.')
def s17(b):
    n=cue(0,'The agent learns'); z=cue(0,"The authors"); person(260,430,70,.1,'purple','agent')
    for i in range(3):
        t=cue(0,'a web search')+i*.4; y=270+i*170; bx(640,y,560,130,'the same search','red' if i else 'blue',44,None,t); arrow((430,430),(625,y+65),t-.1)
        if i: strike(640,y,560,130,cue(0,'again and')+i*.3)
    label(1530,520,'fewer repeats',cue(0,'again and')+.8,'green',56,w=560); pulse([(430,430),(625,335)],n,n+1.2,TX['yellow'],16); bx(500,800,400,100,'attempt','purple',44,None,z+.2); label(960,865,'+',z+.4,INK,60); bx(1020,800,400,100,'step','yellow',44,None,z+.5)
def s18(b):
    a=cue(0,"Without the score"); w=cue(0,'And without'); o=cue(0,'So both'); z=cue(0,"This also needs")
    for i,(n,V) in enumerate((('web shop',(67.4,56.8,62.5)),('household: carry two things',(79.5,54.6,63.2)))):
        x=110+i*900; label(x+350,265,n,.1+i*.3,sz=44,w=800); line([(x,750),(x+720,750)],LINE,4,ez(.1+i*.3))
        for k,(v,c,l,t) in enumerate(zip(V,('green','purple','yellow'),('both','only attempts','only steps'),(.6+i*.3,a+.6+i*.4,w+.5+i*.4))):
            h=v*4.8*ez(t,.8)
            with al(ez(t)): box(x+30+k*240,750-h,180,h,P[c][1],None,0,10)
            label(x+120+k*240,725-v*4.8,'%.0f%%'%v,t+.3,c,46); label(x+120+k*240,805,l,t,c,34,w=235)
    pulse([(140,850),(1700,850)],o,o+1.6,TX['green'],16); pulse([(140,850),(1700,850)],z,z+2,TX['yellow'],16); note('Tasks solved, read off Figure 4: WebShop and Pick2, the household task where two things must be found and placed.')
def s19(b):
    m=cue(0,"Most of"); l=cue(0,'and into'); c=cue(0,'To collect'); z=cue(0,"Still, the")
    label(90,310,'one training round',.1,'blue',48,'l'); q=ez(m,2.2)
    with al(ez(.2)): box(90,350,1740,150,P['blue'][0],P['blue'][1],3,10)
    box(90,350,1740*q,150,P['blue'][1],None,0,10); label(960,445,'attempts and learning: 6 minutes',l+.3,BG,56)
    label(90,620,'collect and compare',c,'orange',48,'l')
    with al(ez(c+.5)): box(90,660,4,150,P['orange'][1])
    label(130,755,'half a second',c+.8,'orange',56,'l'); pulse([(150,860),(1770,860)],z,z+1.8,TX['yellow'],16); note('363 seconds against 0.54 seconds. The widths fit the times.')
def s20(b):
    a=cue(0,'situations have'); t=cue(0,'In a very'); w=cue(0,'In the worst'); g=cue(0,'Then it works')
    chain(250,['blue','yellow','red','green'],.1,200,260,130); chain(430,['blue','yellow','red','orange'],.5,200,260,130); label(1530,420,'repeats: small groups',a+.4,'yellow',44,w=600)
    for i in (0,1,2):
        with al(ez(a+.2+i*.25)): box(190+i*260,240,150,330,None,TX['yellow'],5,18)
    C=['blue','orange','purple','gray']; chain(660,C,t,200,260,130); label(1530,690,'nothing repeats:',w,'orange',44,w=600); label(1530,770,'whole attempts only',w+1,'purple',48,w=600); label(1530,850,'like GRPO',g,'gray',48,w=600)
    pulse([(200,830),(1110,830)],g+.4,g+2.4,TX['gray'],14)
def s21(b):
    for r in range(3): chain(240+r*150,PAT[r],.1+r*.15,130,210,110,only=('yellow',cue(0,'Compare what')))
    label(1530,400,'every step gets',cue(0,'every single'),'yellow',54,w=600); label(1530,475,'its own feedback',cue(0,'every single')+.2,'yellow',54,w=600); label(960,830,'arxiv.org/abs/2505.10978',cue(0,'every single')+.8,TEAL,40)
