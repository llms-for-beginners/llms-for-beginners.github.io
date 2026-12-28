import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math'); sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from mcom import *
# gray = normal model, orange (w) = shared layers, blue (in) = text and notes, red (err) = correction, purple (p) = weights of one round, green (out) = good, yellow = look here
CH=['1 Idea','2 Basics','3 Architecture','4 Training','5 Inference','6 Evidence','6 Choosing','7 Open']
kit.SEC={0:'#DDE1E8',1:'#DDE1E8',2:TX['w'],3:TX['err'],4:TX['in'],5:TX['out'],6:TX['yellow'],7:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','A draft and its editors'),'s02':(1,'Section 2.1','From a row to a loop'),'s03':(2,'Section 3.2','Half the layers, used twice'),'s04':(2,'Sections 3.2, 3.3','Help for each round'),'s05':(3,'Section 4.4','How the rounds learn'),'s06':(3,'Section 4.3','Checking an early round'),'s06b':(3,'Section 4.3','How much should it count?'),
's07':(4,'Section 5.1','More rounds, smaller gains'),'s08':(4,'Section 5.3','When words stop at different times'),'s09':(4,'Section 5.2','Choosing early is not saving'),'s10':(5,'Section 6.1','More rounds for some words only'),'s11':(5,'Section 6.1','How few layers are enough?'),'s12':(5,'Section 6.2','Loops on a phone'),'s13':(5,'Section 6.2','Faster, but heavier'),
's14':(6,'Section 6.2','Start with your tightest limit'),'s15':(7,'Section 7, Limitations','What is still open'),'s16':(7,'Section 8','In short')}
FIG={'s02':'Drawn from Figure 2','s03':'Table 1','s04':'Drawn from Figure 2','s05':'Drawn from Figure 3','s06':'Drawn from Figure 3','s08':'Drawn from Figure 4','s10':'Drawn from Figure 5','s11':'Drawn from Figure 5','s13':'Table 2','s14':'Drawn from Table 2'}
cx=lambda i:235+i*290
def upto(t): return al(1-ez(t-.3,.3))
def draft(x,y,k,t,w=130,h=150,n=6):
    "a page with n lines, k of them already improved (green)"
    with al(ez(t,.3)):
        box(x-w/2,y,w,h,P['in'][0],P['in'][1],3,8); g=(h-24)/n
        for i in range(n): box(x-w/2+14,y+16+i*g,(w-28)*[1,.8,.95,.7,.9,.6][i],g*.5,P['out'][1] if i<k else P['gray'][1],None,0,4)
def glow(x,y,w,h,t,c='yellow'):
    with al(ez(t)): box(x,y,w,h,None,TX[c],5,14)
ROW=[(290,430),(1655,430)]
def s00(b):
    title_slide(b[0],['Looped Transformers:','Architecture, Training, and Inference'],None,'Minh Le, Truong Giang Doan, Bao-Ngoc Dao, Minh Chu Xuan, et al.','Georgia Tech, Hanoi Univ. of Science and Technology, and others  ·  November 2026',[('Paper','arxiv.org/abs/2611.35712'),('List','github.com/ngocdaobao/Awesome-Looped-Transformers')])
    for i in range(2): box(1420+i*190,640,130,110,P['w'][0],P['w'][1],4,12)
    line([(1350,695),(1410,695)],TX['in'],6,1,True); line([(1555,695),(1600,695)],TX['in'],6,1,True); line([(1745,695),(1800,695),(1800,820),(1380,820),(1380,705)],TX['in'],7,1,True)
def s01(b):
    if G_()<b[1]-.05:
        e=cue(0,'six editors'); g=cue(0,'one after'); z=cue(0,'at the end'); st=(z-g)/6
        for i in range(6): person(cx(i),640,54,e+i*.12,'gray')
        with upto(g+.1): draft(cx(0),330,0,.1)
        for i in range(6):
            draft(cx(i),330,i+1,g+i*st,190,210)
            if i<5: arrow((cx(i)+70,600),(cx(i+1)-70,600),g+(i+.6)*st,MUT,5)
        label(cx(5),850,'much better',z+.2,'out',46,w=290); label(cx(0)+145,850,'six editors',e+.3,INK,46)
    else:
        X=(700,1220); u=cue(1,'two editors'); a=cue(1,'Then the draft'); s=cue(1,'The same two'); w=cue(1,"The same idea"); st=max(.55,(w-a-.4)/6)
        for x in X: person(x,560,60,b[1]-.2,'w')
        arrow((X[0]+90,520),(X[1]-90,520),u,MUT,5); path([(X[1]+120,540),(X[1]+240,540),(X[1]+240,790),(X[0]-240,790),(X[0]-240,540),(X[0]-125,540)],a,TX['yellow'],9)
        k=max([-1]+[i for i in range(6) if G_()>=a+.3+i*st]); label(960,850,'the draft goes around again',a+.3,'yellow',46)
        for i in range(6):
            if i==k: draft(X[i%2],260,i+1,a+.3+i*st-(1 if i==0 else 0),190,210)
        if k<0: draft(X[0],260,0,u,190,210)
        pulse([(X[1]+120,540),(X[1]+240,540),(X[1]+240,790),(X[0]-240,790),(X[0]-240,540),(X[0]-125,540)],w+.6,w+3.4,TX['in'],15)
        for r in range(3): bx(1580,300+r*120,240,96,f'round {r+1}','yellow' ,40,None,a+.3+r*2*st)
NUM=['0.4','−0.7','1.5','−0.3','0.6','−1.4']
def pair(i,s,c,t,n=None,y=360):
    bx(cx(i)-95,y,190,130,s,c,60,None,t)
def s02(b):
    w=cue(0,'its own weights'); q,r0,sm=cue(1,'stores only'),cue(1,'Their result'),cue(1,'the same weights'); d,d2,six,two=cue(2,'three rounds'),cue(2,'always with'),cue(2,'six steps'),cue(2,'only two'); L='ABCDEF'
    for i in range(6):
        if i>1:
            with upto(q+.1): bx(cx(i)-95,360,190,130,L[i],'gray',60,None,.2+i*.2); label(cx(i),555,NUM[i],w+i*.3,'gray',46,w=250)
        else:
            recolor(cx(i)-95,360,190,130,L[i],'gray','w',.2+i*.2,q,60); label(cx(i),555,NUM[i],w+i*.3,'gray' if G_()<q else 'w',46,w=250)
    for i in range(5):
        with (upto(q+.1) if i>0 else al(1)): arrow((cx(i)+100,425),(cx(i+1)-100,425),.6+i*.2,TX['in'],6)
    if G_()<q:
        label(960,290,'each layer improves the notes on the text',cue(0,'improves'),'in',44); label(960,680,'weights',w+.6,INK,50); pulse([(110,425),(1810,425)],cue(0,'improves'),cue(0,'improves')+3,TX['in'],14); pulse([(110,425),(1810,425)],w+3,w+5.6,TX['in'],14)
    with upto(b[2]+.1):
        P_=[(cx(1)+100,425),(cx(1)+190,425),(cx(1)+190,700),(100,700),(100,425),(cx(0)-100,425)]; path(P_,r0,TX['yellow'],9); label(430,770,'back to the start',r0+.4,'yellow',44)
        label(1290,440,'the same weights',sm,'w',56,w=900); label(1290,520,'are used again',sm+.2,'w',56,w=900)
        pulse([(cx(0),425)]+P_+[(cx(0),425)],r0+1,r0+3.2,INK,14)
    if G_()>b[2]-.1:
        for i in range(2,6): bx(cx(i)-95,360,190,130,'AB'[i%2],'w',60,None,d-.3+(i-1)*.45); label(cx(i),555,NUM[i%2],d2+.4+(i-2)*.25,'w',46,w=250); arrow((cx(i-1)+100,425),(cx(i)-100,425),d-.3+(i-1)*.45,TX['in'],6)
        for r in range(3):
            with al(ez(d-.5+r*.9)): box(cx(2*r)-125,265,540,320,None,TX['yellow'],3,16,[14,10])
            label(cx(2*r)+145,328,f'round {r+1}',d-.5+r*.9,'yellow',42)
        bx(300,690,600,130,'six steps deep','in',50,None,six); bx(1020,690,600,130,'two layers stored','w',50,None,two); z=cue(2,"But stored"); pulse([(110,425),(1810,425)],z+.2,z+3.4,TX['in'],15)
def row24(y,n,R,c,t,every=.03):
    "24 steps as tiles: n stored layers, used R times. Rounds after the first are outlined"
    for i in range(n*R):
        x=430+i*57
        with al(ez(t+i*every,.3)): box(x,y,49,90,P[c][1] if i<n else P[c][0],P[c][1],3,6)
def s03(b):
    f,s,m,p=cue(0,'The first model'),cue(0,'The second'),cue(1,'On math'),cue(1,'But at'); r=cue(0,'runs them twice')
    label(90,310,'normal',.1,'gray',46,'l'); row24(250,24,1,'gray',.4,.13); label(90,480,'looped',s,'w',46,'l'); row24(420,12,2,'w',s+.3,.05)
    label(430+285*1.2,560,'round 1',s+.8,'w',38); label(430+57*18,560,'round 2: the same 12',r,'w',38)
    for k,(x,h,hint,g,w_,mx,t,win) in enumerate((('90','math problems','higher is better',29.3,34.3,40,m,1),('1010','predicting plain text','error: lower is better',7.40,7.90,9,p,0))):
        x=int(x); label(x,660,h,t,INK,44,'l'); label(x+800,660,hint,t+.4,MUT,34,'r',360)
        for j,(v,c) in enumerate(((g,'gray'),(w_,'w'))):
            Y=690+j*95
            with al(ez(t+.3+j*.5)): box(x,Y,620*v/mx*ez(t+.3+j*.5,.7),76,P[c][1],None,0,8); text(x+620*v/mx+20,Y+54,f'{v:.1f}',46,TX[c],1)
        label(x+800,(840 if win else 745),'better',t+1.6,'out',38,'r')
    z=cue(1,'So it depends'); y_=cue(1,"There are"); glow(78,776,840,86,z,'out'); glow(998,681,840,86,z+.8,'out'); u=cue(0,'Both learned'); pulse([(430,295),(1790,295)],u,u+3,TX['in'],15); pulse([(430,465),(1790,465)],u,u+3,TX['in'],15); pulse([(430,465),(1790,465)],y_+.3,y_+3,TX['in'],15)
rx=lambda i:470+i*330
def rounds(t,y=430,n=4,every=.2,s='same layers',out='guess',tin=None,tout=None,lab=True,h=140,dim=()):
    "the main picture: the text goes through the same layers, round after round"
    bx(90,y-55,190,110,'text','in',44,None,tin if tin is not None else t); arrow((286,y),(rx(0)-122,y),t+.1,TX['in'],6)
    for i in range(n):
        q=t+i*every; bx(rx(i)-115,y-h/2,230,h,s,'w',38,None,q)
        if lab: label(rx(i),y-h/2-26,f'round {i+1}',q,INK,36)
        if i<n-1: arrow((rx(i)+122,y),(rx(i+1)-122,y),q+.15,TX['in'],6)
    if out: arrow((rx(n-1)+122,y),(1652,y),(tout or t+n*every)-.1,TX['in'],6); bx(1660,y-55,170,110,out,'in',42,None,tout or t+n*every)
def s04(b):
    g,o,n_=cue(0,'The large shared'),cue(0,'each round also'),cue(0,'like a short'); w,p=cue(1,'win back'),cue(1,'The price'); h_,i_,q=cue(2,'It shows'),cue(2,'in every round'),cue(2,'But how')
    rounds(.2,every=.55)
    label(960,270,'relaxed sharing',cue(0,'relaxed'),'yellow',52) if G_()<b[2]-.05 else label(960,270,'Huginn: the original input again, in every round',h_,'in',48)
    with upto(b[2]+.2):
        for i in range(4): bx(rx(i)-85,590,170,84,('−0.3','0.2','0.5','−0.1')[i],'p',42,None,o+i*.4); arrow((rx(i),586),(rx(i),508),o+i*.4+.2,TX['p'],6); pulse([(rx(i),590),(rx(i),440)],n_+.9+i*.25,n_+2.2+i*.25,TX['p'],13)
    if G_()<b[2]-.05:
        label(330,645,'own weights',o+.6,'p',38,'r')
        label(90,810,'stored',p-.3,INK,44,'l')
        with al(ez(p)): box(300,755,700,90,P['w'][0],P['w'][1],3,10); text(650,814,'shared weights',42,INK,1,an='c')
        for i in range(4): 
            with al(ez(p+.5+i*.15)): box(1012+i*62,755,52,90,P['p'][1],None,0,8)
        label(1290,814,'+ a few more',p+1,'p',44,'l')
    else:
        with al(ez(h_)): line([(185,490),(185,770),(rx(3),770)],TX['in'],7,ez(h_,1))
        for i in range(4): path([(rx(i),770),(rx(i),508)],h_+.5+i*.4,TX['in'],6)
        for i in range(4): pulse([(185,490),(185,770),(rx(i),770),(rx(i),500)],i_+.8,i_+3,INK,13)
        pulse(ROW,q+.3,q+3,TX['yellow'],16)
def check(x,y,t,s='check'):
    with al(ez(t)): dot(x,y,44,P['yellow'][1]); line([(x-20,y+2),(x-5,y+18),(x+22,y-16)],BG,9)
    label(x,y+92,s,t,'yellow',36,w=280)
def backs(t,ids,every=.35,y=545):
    for k,i in enumerate(ids): arrow((rx(i)+(195 if i==3 else 130),y),(rx(i)-(130 if i else 110),y),t+k*every,TX['err'],8)
def s05(b):
    ck,co=cue(0,'the guess is'),cue(0,'a correction'); ev,su=cue(1,'through every'),cue(1,'All rounds share'); cu,la,q=cue(2,'cuts the path'),cue(2,'only the last'),cue(2,'And how')
    rounds(-1 if G_()>1 else .1,tout=cue(0,'The model guesses')); check(1745,560,ck)
    if G_()<cu: backs(ev,[3,2,1,0],.4)
    else: backs(-9,[3,2])
    label(1260,270,'the correction travels back',co,'err',46,w=900)
    if G_()<b[1]-.05: arrow((1640,545),(1530,545),co+.2,TX['err'],8)
    with al(ez(su)): box(560,740,800,130,P['w'][0],P['w'][1],4,14); text(960,822,'one set of shared weights',46,INK,1,an='c')
    for k,i in enumerate((3,2,1,0)):
        if G_()<cu or i>1: arrow((rx(i),562),(960+(rx(i)-960)*.62,732),su+.5+k*.3,TX['err'],5)
    for k,i in enumerate((3,2,1,0)): u=cue(1,'add up'); pulse([(rx(i),562),(960+(rx(i)-960)*.62,732)],u+.2,u+1.8,INK,13); pulse([(1650,545),(rx(0)-110,545)],b[2]-.2,b[2]+2,TX['err'],13)
    if G_()>cu-.1:
        x=(rx(1)+rx(2))/2
        with al(ez(cu)): line([(x,330),(x,690)],TX['yellow'],7,ez(cu,.4),False,[18,12])
        label(x,725,'cut',cu+.2,'yellow',44); label(rx(0)+165,620,'no correction from here on',la,'gray',36,w=560)
        pulse([(1650,545),(rx(2)-110,545)],la+.6,la+2.8,INK,14); pulse(ROW,q+.3,q+3,TX['yellow'],16)
        note('Huginn uses at most the last eight rounds for this.')
def s06(b):
    e,z=cue(1,'can be checked'),cue(1,'one at the end')
    if True:
        rounds(-1 if G_()>1 else .1,tout=cue(0,'The model guesses')); pulse(ROW,.8,3,TX['in'],15); m=cue(1,'How much'); glow(rx(1)+165-130,505,260,165,m); label(rx(1)+165,755,'how much?',m+.3,'yellow',52); check(1745,560,cue(0,'the guess is')); glow(rx(1)+165-130,505,260,165,cue(1,'one after')) if G_()<m-.1 else None; glow(1650,365,190,130,z); pulse([(290,430),(rx(1)+165,430),(rx(1)+165,510)],e-.2,e+2,TX['in'],15); check(rx(1)+165,560,e,'early check'); path([(rx(1)+165,435),(rx(1)+165,510)],e-.1,TX['in'],6)
def s06b(b):
    l,f,h_,d=cue(0,'A light check'),cue(0,"didn't hurt"),cue(1,'A heavy'),cue(1,'But the final'); a=.1
    for k,(X,n,V,T_) in enumerate(((130,'first guess',(42.1,46.0,48.5),(a+.4,l+.3,h_+.3)),(1010,'final guess',(52.4,52.6,52.2),(a+1,f,d)))):
        label(X+390,270,n,a+k*.6,'in',50); line([(X,800),(X+780,800)],MUT,4,ez(a+k*.6))
        for i,(v,t) in enumerate(zip(V,T_)):
            x=X+130+i*260; c=('gray','yellow','w')[i]; hh=(v-36)*25*ez(t,.7); 
            with al(ez(t,.3)): box(x-75,800-hh,150,hh,P[c][1],None,0,8)
            label(x,800-(v-36)*25-18,f'{v:.1f}%',t+.3,c,46,w=240); label(x,850,('hardly any','light check','heavy check')[i],t,INK,36,w=250)
    z=cue(1,'So early'); g=cue(1,'And how'); glow(402,310,236,560,z,'out'); glow(1282,310,236,560,z+.6,'out'); pulse([(520,870),(520,320)],g+.3,g+2.6,INK,15); pulse([(1400,870),(1400,320)],g+.3,g+2.6,INK,15)
    note('Average few-shot accuracy, two rounds. The bars start at 36%.')
def s07(b):
    A=[58.5,64.7,65.2]; S_=[726,380,201]; ta=(cue(0,'Huginn')+.3,cue(0,'With 16'),cue(0,'But 32')); d=cue(1,'the speed'); ts=(b[1]+.3,d,d+.7)
    for k,(X,h,c) in enumerate(((130,'right answers','out'),(1010,'words per second','in'))):
        t0=.2 if k==0 else b[1]; label(X+390,270,h,t0,c,48); line([(X,700),(X+780,700)],MUT,4,ez(t0))
        for i in range(3):
            v=(A if k==0 else S_)[i]; t=(ta if k==0 else ts)[i]; H_=(v-46)*18 if k==0 else v*.47; x=X+130+i*260; hh=H_*ez(t,.7)
            with al(ez(t,.3)): box(x-75,700-hh,150,hh,P[c][1],None,0,8)
            label(x,700-H_-18,f'{v}%' if k==0 else str(v),t+.3,c,46,w=240)
            n=(8,16,32)[i]
            for j in range(n):
                with al(ez((ta[i] if k==0 else t0)-.1,.3)): box(x-60+(j%8)*15,780+(j//8)*20,12,16,P['w'][1],None,0,2)
            label(x,755,f'{n} rounds',ta[i]-.1 if k==0 else t0,'w',38,w=250)
    z=cue(1,'So it'); w=cue(1,"But an early")
    for X in (520,1400): glow(X-118,295,236,560,z+(.9 if X>999 else 0))
    pulse([(520,880),(520,300)],w+.4,w+2.8,TX['yellow'],15); pulse([(1400,880),(1400,300)],w+.4,w+2.8,TX['yellow'],15)
    note('HellaSwag, the bars start at 46%. The speed (tokens per second) was measured in a separate test.')
def wrow(y,w,n,T_,c='in',lab=True):
    bx(90,y-60,210,120,w,'in',54,None,T_[0]-.4)
    for i in range(n):
        bx(rx(i)-115,y-60,230,120,'notes',c,42,None,T_[i])
        arrow(((306 if i==0 else rx(i-1)+122),y),(rx(i)-122,y),T_[i]-.15,TX['in'],6)
def s08(b):
    r,k,f=cue(0,'is ready'),cue(0,'But “bank”'),cue(0,'It gets four'); g,s,no=cue(1,'In round three'),cue(1,'has already'),cue(1,'so round three'); Y1,Y2=400,720
    for i in range(4): label(rx(i),280,f'round {i+1}',.1+i*.1,'w',42)
    wrow(Y1,'the',2,[r-.6,r]); wrow(Y2,'bank',4,[k+.8,k+1.2,f,f+.5]); 
    x=rx(2)
    def gap(i,t):
        with al(ez(t)): box(rx(i)-115,Y1-60,230,120,None,MUT,3,12,[12,10])
    gap(2,s); gap(3,s+.3)
    if G_()<b[2]-.05: 
        arrow((x,Y2-68),(x,Y1+72),g+1,TX['yellow'],7); label(x+26,580,'?',no,'yellow',70,'l'); label(rx(2),Y1+12,'no notes',no,MUT,38,w=210)
        label(1630,Y1+12,'stopped',s,MUT,42,'l',200)
    elif G_()<b[3]-.05:
        for i in (2,3): path([(rx(i),Y2-68),(rx(i),570+(i-2)*30),(rx(1)-30+(i-2)*60,570+(i-2)*30),(rx(1)-30+(i-2)*60,Y1+70)],b[2]+.5+(i-2)*.5,TX['yellow'],7)
        label(960,880,'Huginn: read the latest notes',b[2]+.3,'yellow',50)
        with al(ez(b[2]+.3)): box(rx(1)-122,Y1-67,244,134,None,TX['yellow'],6,14)
    else:
        for i in (2,3): strike(rx(i)-115,Y1-60,230,120,b[3]+1.2+(i-2)*.3)
        label(960,880,'Mixture of Recursions: leave the word out',cue(3,'leaves')-.5,'yellow',50); z=cue(3,'So stopping'); pulse([(300,Y2),(rx(3)+115,Y2)],z,z+2.4,INK,15); z=cue(3,"The next"); pulse([(300,Y1),(rx(1)+115,Y1)],z+.3,z+2.6,TX['yellow'],15)
def s09(b):
    p,s=cue(0,'can pick'),cue(0,'But it still'); a,w=cue(1,'the answer comes'),cue(1,'but the work'); rounds(-1 if G_()>1 else .1,out=None)
    path([(rx(1)+165,435),(rx(1)+165,590)],p,TX['out'],8); bx(rx(1)+50,600,230,100,'answer','out',46,None,p+.3)
    for k,i in enumerate((2,3)):
        with al(ez(s+k*.5)): box(rx(i)-123,352,246,156,None,TX['err'],7,14)
    label((rx(2)+rx(3))/2,570,'still running',s+.4,'err',44); pulse([(rx(1)+165,430),(rx(3)+115,430)],s+.6,s+2.8,TX['err'],16)
    for (y,n,t,c,q) in ((740,2,a,'out','rounds used'),(840,4,w,'err','rounds done')):
        z=cue(1,'Choosing'); glow(945,832,340,90,z+.8); z=cue(1,"To save something"); pulse([(290,430),(rx(1)+165,430),(rx(1)+165,650)],z+.3,z+2.6,TX['out'],16)
        label(560,y+54,q,t,c,46,'r')
        for i in range(n):
            with al(ez(t+.2+i*.2)): box(600+i*170,y,155,74,P[c][1],None,0,8)
def s10(b):
    o,s=cue(0,'every word gets'),cue(0,'but only some'); l,q=cue(0,'It did a little'),cue(0,'with about'); sm,ch,al_=cue(1,'But the gain'),cue(1,'the model also'),cue(1,'How few'); W_=['the','boat','went','to','the','bank']; H_={1,2,5}
    for i,w in enumerate(W_):
        x=230+i*165; bx(x,300,150,84,w,'in',42,None,.2+i*.1); bx(x,440,150,110,'1','w',46,None,o+i*.12); arrow((x+75,388),(x+75,434),o+i*.12,TX['in'],5)
        if i in H_: bx(x,620,150,110,'2','w',46,None,s+.2+i*.1); arrow((x+75,554),(x+75,614),s+.2+i*.1,TX['in'],5)
        else:
            with al(ez(s+.2+i*.1)): box(x,620,150,110,None,LINE,3,12,[10,10])
    label(210,508,'round',o,'w',40,'r'); label(210,688,'round',s,'w',40,'r')
    X=1300; label(X,340,'right answers',l,'out',42,'l'); label(1815,342,'+0.6',l+.3,'out',50,'r'); glow(1685,285,145,80,sm+.2); label(X,470,'computation',q,INK,42,'l')
    for j,(v,c,n) in enumerate(((100,'gray','normal'),(74.5,'w','some words twice'))):
        with al(ez(q+.2+j*.5)): box(X,500+j*120,v*5.3*ez(q+.2+j*.5,.7),84,P[c][1],None,0,8); text(X+20,555+j*120,('100%','74.5%')[j],44,BG,1)
    label(230,850,'also changed:',ch+.2,'yellow',44,'l'); bx(590,795,500,90,'who gets a second round','yellow',38,None,ch+.7); bx(1115,795,500,90,'how notes are kept','yellow',38,None,ch+1.2)
    z=cue(1,'What does'); pulse([(230,495),(1200,495)],z+.2,z+2.2,INK,14); pulse([(230,495),(1200,495)],al_+.4,al_+3,INK,14)
    note('An example sentence. Both models were trained on the same amount of text.')
def s11(b):
    C_=((24,1,None,.3),(12,2,5.0,cue(0,'store fewer')),(8,3,-.9,cue(0,'store fewer')+.5),(6,4,.5,cue(0,'store fewer')+1),(4,6,-4.5,cue(0,'store fewer')+1.5)); tb_=(0,cue(1,'With 12'),cue(1,'With eight'),cue(1,'or six'),cue(1,'But with only')); z=460
    label(90,850,'stored',.3,'w',38,'l'); label(90,905,'rounds',.8,INK,38,'l')
    for i,(n,R,v,t) in enumerate(C_):
        x=420+i*300; c='gray' if i==0 else 'w'; 
        for j in range(n):
            with al(ez(t+j*.02,.3)): box(x-88+(6-min(n,6))*15+(j%6)*30,770-(j//6)*30,25,25,P[c][1],None,0,4)
        label(x,850,f'{n} layers',t,c,42,w=280); label(x,905,f'× {R}',t+.3,INK,42)
        if v is not None:
            q=tb_[i]; h=v*38; k='out' if v>1 else 'err' if v<-1 else 'gray'
            with al(ez(q,.3)): box(x-70,z-max(h,0)*ez(q,.7),140,abs(h)*ez(q,.7),P[k][1],None,0,4)
            label(x,z-h-16 if v>0 else z-h+46,f'{v:+.1f}'.replace('-','−'),q+.3,k,46)
    if True:
        with al(ez(.8)): line([(330,z),(1790,z)],MUT,4,1,False,[14,10])
        label(420,z-20,'normal model',1,'gray',40,w=260); label(90,270,'math score, in points',cue(0,'Every model'),INK,40,'l')
        e=cue(1,'So share'); g=cue(1,'What does'); glow(620,215,200,705,e,'out'); glow(1520,215,200,705,e+1,'err'); pulse([(330,z),(1790,z)],g+.4,g+3.2,TX['yellow'],15)
def s12(b):
    a,t2,la,sc=cue(0,"Here's a small"),cue(0,'runs each layer'),cue(0,"It isn't"),cue(0,'it scores'); u,n_=cue(1,'it takes almost'),cue(1,'A normal model')
    with al(ez(.1)): box(100,250,330,620,P['gray'][0],P['gray'][1],7,40); box(125,300,280,500,BG,None,0,12); dot(265,836,16,P['gray'][1])
    for j in range(30):
        with al(ez(a+j*.02,.3)): box(150+(j%5)*47,330+(j//5)*46,40,38,P['w'][1],None,0,6)
    label(265,680,'30 layers',a+.5,'w',40,w=270); path([(330,700+20),(330,765),(200,765),(200,722)],t2,TX['yellow'],7)
    R_=(('each layer once','gray',a,b[1]+.3,15.6,'46.3%',sc-.3),('each layer twice','w',t2,u,16.0,'47.0%',sc),('60 different layers','gray',n_,n_+.6,29.0,None,0))
    label(1130,260,'size',a+.4,MUT,40); label(1330,260,'score',sc-.3,MUT,40); label(1450,260,'time on the phone',b[1]+.1,MUT,40,'l',380)
    for i,(s,c,t,q,v,z,tz) in enumerate(R_):
        y=300+i*200; label(500,y+80,s,t,c,46,'l',470)
        for j in range(2 if i==2 else 1):
            with al(ez(t+.5 if i!=1 else la)): box(1080+j*58-(29 if i==2 else 0)+25,y+38,50,50,P['w' if i<2 else 'gray'][1],None,0,8)
        if z: label(1330,y+82,z,tz,c,46)
        with al(ez(q)): box(1450,y+28,v*9.3*ez(q,.7),74,P[c][1],None,0,8); text(1450+v*9.3+16,y+82,f'{v:.1f}',40,TX[c],1)
    z=cue(1,"So loops"); glow(1435,512,330,96,z-.6); pulse([(500,570),(1790,570)],z+.8,z+3.2,TX['yellow'],15)
    note('The time is in milliseconds, on an iPhone 13. The score is the average on common sense questions.')
def s13(b):
    w,l,f,m=cue(0,'One model writes'),cue(0,'The other one'),cue(0,'The loop was'),cue(0,'but its peak')
    if G_()<b[1]-.05:
        label(90,390,'steps',.1,'gray',46,'l'); [page(480+i*90,320,80,105,w+.4+i*.25,'gray',seed=i) for i in range(6)]
        label(90,640,'loop',.6,'w',46,'l'); bx(480,560,240,140,'same layers','w',36,None,l+.3); path([(730,630),(800,630),(800,770),(430,770),(430,630),(472,630)],l+.6,TX['yellow'],8)
        for X,h,V,F,t,mx in ((1080,'time',(15.2,11.5),'{} s',f,17),(1480,'peak memory',(3.3,6.3),'{} GiB',m,7.2)):
            label(X+175,270,h,t,INK,44,w=390); line([(X,800),(X+350,800)],MUT,4,ez(t))
            for i,v in enumerate(V):
                c=('gray','w')[i]; H_=420*v/mx; x=X+90+i*170
                with al(ez(t+.2+i*.4,.3)): hh=H_*ez(t+.2+i*.4,.7); box(x-65,800-hh,130,hh,P[c][1],None,0,8)
                label(x,800-H_-18,F.format(v),t+.5+i*.4,c,40,w=175); label(x,850,('steps','loop')[i],t+.2+i*.4,c,38)
        glow(1658,335,190,535,m+2.2)
        note('One H100 GPU, 128 coding prompts. The length and quality of the answers may differ.')
    else:
        d=(cue(1,'So storage'),cue(1,'time'),cue(1,'and memory')); s_,c_=cue(1,'A loop can save'),cue(1,'and cost')
        for i,(n,k) in enumerate((('storage','w'),('time','in'),('memory','p'))):
            x=380+i*580; label(x,300,n,d[i],k,56); q=ez(d[i]); lv=[.6,.6,.6][i]; lv=lerp(lv,(.25,.6,.6)[i],ez(s_+.3)); lv=lerp(lv,(.25,.6,.95)[i],ez(c_+.2))
            with al(q): box(x-120,350,240,440,NEU,P[k][1],5,16); box(x-108,778-416*lv,216,416*lv,P[k][1],None,0,8)
        label(380,860,'less',s_+.4,'out',50); label(1540,860,'more',c_+.3,'err',50)
def card(i,h,a,c,t,t2):
    x=90+(i%2)*890; y=215+(i//2)*355
    with al(ez(.1+i*.15)): box(x,y,850,325,None,LINE,4,16)
    with al(ez(t)): box(x,y,850,325,NEU,P[c][1],4,16); text(x+300,y+110,h,fit(h,520,50,1),TX[c],1)
    for k,l in enumerate(a.split('\n')): label(x+300,y+185+k*56,l,t2,INK,40,'l',520)
    return x+150,y+162
def s14(b):
    x,y=card(0,'storage','compare models\nof the same size','w',cue(0,"If it's storage"),cue(0,'compare'))
    for j in range(6):
        with al(ez(cue(0,"If it's storage")+.2+j*.05)): box(x-75+(j%3)*52,y-70+(j//3)*52,44,44,P['w'][1],None,0,6)
    for j in range(6):
        with al(ez(cue(0,'normal model')+.3+j*.05)): box(x-75+(j%3)*52,y+72+(j//3)*30,44,22,P['gray'][1],None,0,4)
    x,y=card(1,'memory','measure the peak,\nalso with long texts','p',cue(1,'memory'),cue(1,'measure')); q=ez(cue(1,'measure'),1.2)
    with al(ez(cue(1,'memory')+.2)): box(x-65,y-110,130,220,BG,P['p'][1],5,12); box(x-55,y+100-190*lerp(.3,.9,q),110,190*lerp(.3,.9,q),P['p'][1],None,0,6)
    x,y=card(2,'a trained model','try relaxed\nsharing','in',cue(2,'already have'),cue(2,'try relaxed')); bx(x-85,y-75,170,80,'layers','w',34,None,cue(2,'already have')+.2); bx(x-85,y+40,170,60,'0.2  −0.1','p',30,None,cue(2,'try relaxed')+.1)
    x,y=card(3,'easy and hard','try stopping early,\nmeasure real time','out',cue(3,'some requests'),cue(3,'try stopping'))
    for r,n in enumerate((2,4)):
        for j in range(n):
            with al(ez(cue(3,'are easy' if r==0 else 'others')+j*.1)): box(x-95+j*50,y-50+r*62,42,46,P['out'][1],None,0,6)
    z=cue(3,'But measure'); w=cue(3,"And one more"); glow(1262,772,440,56,z+.3)
    for i in range(4): glow(90+(i%2)*890,215+(i//2)*355,850,325,w+.2+i*.25,'yellow')
def s15(b):
    if G_()<b[1]-.05:
        g,n_=cue(0,'Several gains'),cue(0,'nobody has'); label(960,290,'from the original studies',.2,'in',48); line([(300,720),(1620,720)],MUT,4,ez(cue(0,'The numbers')))
        for i,(v,s) in enumerate(((.6,'some words twice'),(.7,'loop on a phone'),(.5,'16 to 32 rounds'))):
            x=520+i*440; t=g+i*.4
            with al(ez(t,.3)): box(x-90,720-v*300*ez(t,.6),180,v*300*ez(t,.6),P['out'][1],None,0,8)
            label(x,720-v*300-20,f'+{v}',t+.2,'out',46,w=400); label(x,775,s,t,INK,40,w=400)
        label(960,880,'more than chance?',n_,'yellow',54); glow(660,820,600,90,n_+2.6)
    else:
        rounds(b[1]-.2,every=.08); a,e,s=cue(1,'How does every'),cue(1,'good early'),cue(1,'And how do')
        for i in range(4):
            with al(ez(a+i*.15)): box(rx(i)-123,352,246,156,None,TX['yellow'],6,14)
        label(960,270,'does every round count?',a+.2,'yellow',48)
        path([(rx(1)+165,435),(rx(1)+165,570)],e,TX['out'],7); bx(rx(1)-35,580,400,100,'good early guess?','out',40,None,e+.2); path([(1745,490),(1745,570)],cue(1,'a good final'),TX['out'],7); bx(1500,580,330,100,'good final guess?','out',36,None,cue(1,'a good final')+.1)
        bx(560,770,800,110,'fewer rounds: real savings?','in',48,None,s); pulse(ROW,s+1.6,s+4.2,TX['yellow'],16)
def s16(b):
    X=(700,1220); L=[(X[1]+90,340),(X[1]+190,340),(X[1]+190,520),(X[0]-190,520),(X[0]-190,340),(X[0]-95,340)]; e=cue(0,"It's like"); z=cue(1,'So start')
    for x in X: person(x,330,46,.1,'w')
    arrow((X[0]+80,320),(X[1]-80,320),.3,MUT,5); path(L,.5,TX['yellow'],8)
    for t in (1.2,e+.3,b[1]+.2,z+.4): pulse([(X[0],340),(X[1],340)]+L,t,t+3,TX['in'],18)
    for i,(s,c,t) in enumerate((('a loop: more depth from the same weights','w',cue(0,'a loop gives')),('more rounds help less and less','in',cue(1,'more rounds')),('start with your limit, and measure that','yellow',z))): bx(330,575+i*117,1260,100,s,c,46,None,t)
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s07': [(178, 785, 697, 0, 0, 7.8)], 's08': [(90, 660, 210, 120, 1, -1.0)], 's13': [(260, 890, 1400, 0, 1, 6.1)]}
moves(globals(),MOVE)
