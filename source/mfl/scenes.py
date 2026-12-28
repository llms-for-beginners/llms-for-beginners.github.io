import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('red','#4A1C1E','#F0393B','#FF9490'); color('sand','#34322D','#B4B1AB','#F1EEE8'); color('blue','#1B3150','#4A86C5','#9CC8F2')   # as in the paper: red = this test, light gray = everything else, blue = real large models
CH=['1 Introduction','2 The test','2.3 The chain','3 Results','4 What agents do','6 Limits']
kit.SEC={0:'#DDE1E8',1:TX['red'],2:TX['blue'],3:TX['green'],4:TX['purple'],5:TX['yellow']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','AI that builds AI'),'s02':(0,'Section 1','Earlier tests are small'),'s03':(1,'Section 2','29 real training tasks'),'s04':(1,'Section 2.1','One example'),'s05':(1,'Section 2.1','The ground and the bar'),'s06':(1,'Section 2.1','The score'),'s07':(1,'Section 2.1','A fair check'),'s08':(2,'Section 2.3','One task leads to the next'),'s09':(2,'Section 2.3','The full loop'),'s10':(3,'Section 3.2','How often they reach the bar'),
's11':(3,'Section 3.3','Results of the full loop'),'s12':(4,'Section 4.1','After a result'),'s13':(4,'Section 4.1','Would new ideas help?'),'s14':(5,'Section 6','Limits'),'s15':(5,'Section 6','In short')}
FIG={'s02':'Figure 2','s03':'Drawn from Figure 1','s05':'Also Section 2.2','s06':'Drawn from Section 2.1','s08':'Drawn from Figure 4','s09':'Drawn from Figure 4','s10':'Table 2, Figure 25','s11':'Section 3.3','s12':'Figures 13 and 15','s13':'Appendix F'}
G_=lambda:kit.G.T
def tick(x,y,t,c='green',r=34):
    with al(ez(t,.3)): dot(x,y,r,P[c][1]); line([(x-r*.45,y),(x-r*.1,y+r*.38),(x+r*.5,y-r*.38)],BG,8)
def watch(x,y,t,t1,r=60,c='yellow'):
    with al(ez(t,.3)):
        box(x-10,y-r-24,20,26,P[c][1],None,0,4); dot(x,y,r,P[c][1]); dot(x,y,r-9,BG); a=-math.pi/2+2*math.pi*.8*lin(t,max(.2,t1-t)); line([(x,y),(x+(r-20)*math.cos(a),y+(r-20)*math.sin(a))],P[c][1],7)
def sweep(x0,x1,y,t,n=2,d=1.4):
    for k in range(n): pulse([(x0,y),(x1,y)],t+k*(d+.1),t+k*(d+.1)+d,TX['yellow'],14)
def pc(x,y,w,t,c='red',code=None):
    "a screen on a foot; code types from second code"
    h=w*.62
    with al(ez(t)): box(x+w*.42,y+h,w*.16,w*.1,P[c][1],None,0,2); box(x+w*.28,y+h+w*.09,w*.44,w*.045,P[c][1],None,0,6); box(x,y,w,h,P[c][0],P[c][1],5,14)
    if code is not None:
        for i,(d,q) in enumerate(((0,.55),(1,.6),(1,.4),(2,.42),(0,.5))): box(x+w*(.1+.08*d),y+h*(.14+i*.155),w*q*ez(code+i*.25,.35),h*.075,TX[c],None,0,4)
def gpus(x,y,s,t,n=8,cols=4,c='blue',every=.08):
    for i in range(n):
        X,Y=x+(i%cols)*(s+18),y+(i//cols)*(s+18)
        with al(ez(t+i*every,.3)): box(X,Y,s,s,P[c][0],P[c][1],4,8); box(X+s*.28,Y+s*.28,s*.44,s*.44,P[c][1],None,0,5)
GY_,BY=830,330   # ground and bar, the same in every picture
def jump(x0,x1,tg,tb,lab=True):
    with al(ez(tg)): box(x0-40,GY_,x1-x0+80,18,P['sand'][1],None,0,4)
    with al(ez(tb)):
        for x in (x0,x1): box(x-8,BY-30,16,GY_-BY+30,'#5A5F69',None,0,4)
        box(x0-8,BY-8,(x1-x0+16)*ez(tb,.7),16,P['red'][1],None,0,6)
    if lab: label(x0-60,GY_+16,'ground',tg+.2,'sand',46,'r'); label(x0-60,BY+14,'bar',tb+.2,'red',50,'r')
def s00(b):
    title_slide(b[0],['Mini-Frontier-Lab'],['Can Agents Automate AI Research and Train','Language Models from Scratch?'],'Jiacheng Zhu, Yuxiang Wei, Fred Zhang, and others','Meta, UC Berkeley, Princeton, Stanford, and others  ·  December 2026',[('Paper','arxiv.org/abs/2612.17333'),('Code','github.com/facebookresearch/mini-frontier-lab')])
    for i,(s,c) in enumerate((('agent','red'),('trains','sand'),('new model','blue'))): bx(1420,260+i*185,330,120,s,c,44,None,-9); i and arrow((1585,385+(i-1)*185),(1585,440+(i-1)*185),-9)
def s01(b):
    if G_()<b[1]-.05:
        w=cue(0,'It writes'); r=cue(0,'runs it'); d=cue(0,'and reads'); pc(230,290,620,.1,'red',w); label(540,860,'an AI agent',.5,'red',54)
        for i,(s,t,c) in enumerate((('writes code',w,'red'),('runs it',r,'yellow'),('reads the results',d,'green'))): bx(1120,280+i*190,560,130,s,c,52,None,t); i and arrow((1400,415+(i-1)*190),(1400,465+(i-1)*190),t-.1,INK,6)
        if G_()>d+.6: path([(1695,725),(1790,725),(1790,345),(1700,345)],d+.6,INK,6)
    else:
        t=cue(1,'each model'); q=cue(1,'a better')
        for i in range(3):
            h=170+i*70; u=b[1]+.1 if i==0 else q+(i-1)*1.1; bx(170+i*600,560-h,380,h,f'model {i+1}','blue',54,None,u)
            if i<2: arrow((565+i*600,470),(755+i*600,470),q+i*1.1-.3,TX['red'],9); label(660+i*600,440,'builds',q+i*1.1-.2,'red',42)
        pulse([(170,590),(550,590)],t,t+1.2,TX['yellow'],15)
        label(960,700,'recursive self-improvement',cue(1,'recursive'),'red',58)
        c=cue(2,'how close'); label(960,850,'how close are we?',c,'yellow',58)
        for k in range(2): pulse([(170,590),(1750,590)],c+k*1.7,c+1.6+k*1.7,TX['yellow'],15)
def s02(b):
    u=cue(0,'But only'); n=int(687*lin(cue(0,"Each square")-.3,2.2))
    for i in range(n):
        on=i<8 and G_()>u+.2+i*.4; r,c=divmod(i,43); box(150+c*38,205+r*32,30,24,P['red'][1] if on else P['gray'][0],P['red'][1] if on else P['gray'][1],1,4)
    sweep(150,1780,738,u+3.4,1,1.6)
    if on_(u): 
        with al(ez(u)): box(140,193,310,48,None,TX['yellow'],5,10)
    label(150,790,'687 tasks, 17 tests',cue(0,"Each square")+1,'gray',46,'l'); label(1770,790,'8 with a large model',u+.4,'red',46,'r')
    if G_()>b[1]-.1:
        g=cue(1,'a single'); label(150,890,'most tasks: one GPU or none',g,'sand',46,'l'); gpus(900,850,56,g+.4,1,1)
        with al(ez(cue(1,'or none'))): box(1000,850,56,56,None,P['gray'][1],4,8,[10,8])
    w=cue(1,'And most'); sweep(150,1780,738,w,1,2); h=cue(1,'the card that'); [pulse([(928,850),(928,906)],h+k*.8,h+k*.8+.7,INK,12) for k in range(3)]; sweep(150,1780,738,cue(1,'So what'),1,2)
    note('Large means 9 billion weights or more.',940)
def on_(t): return G_()>t-.05
def s03(b):
    if G_()<b[2]-.05:
        label(960,255,'29 tasks',cue(0,'29'),'red',62); [box(x,y,520,280,None,LINE,3,14) for x,y in ((130,300),(700,300),(1270,300),(415,610),(985,610))]; X=[130,700,1270,415,985]; T_=[cue(0,'pretraining'),cue(0,'further training'),cue(0,'practice with'),cue(1,'building agents'),cue(1,'tuning and')]; N=['pretraining','further training','practice with rewards','building agents','tune and run']
        for i in range(5):
            x,y,t=X[i],300 if i<3 else 610,T_[i]; c=('blue','sand','green','red','yellow')[i]
            with al(ez(t)): box(x,y,520,280,P[c][0],P[c][1],3,14); text(x+260,y+252,N[i],fit(N[i],480,44,1),INK,1,an='c')
            if i==0: [page(x+60+k*85,y+40,70,100,t+.3+k*.25,'blue',4,k) for k in range(5)]
            if i==1: page(x+90,y+30,120,150,t+.3,'sand',5,3); arrow((x+225,y+105),(x+300,y+105),t+.6,INK,6); chip(x+345,y+45,120,120,t+.7,t+1.6,'blue',5)
            if i==2: [tick(x+130+k*130,y+105,t+.3+k*.35,'green',44) for k in range(3)]
            if i==3: pc(x+165,y+25,190,t+.2,'red',t+.5)
            if i==4:
                chip(x+90,y+45,120,120,t+.2,t+.8,'yellow',5); stream((x+240,y+105),(x+450,y+105),t+.9,5,.4,'yellow',13)
    else:
        g,h,n=cue(2,'eight large'),cue(2,'a few hours'),cue(2,'no internet'); pc(140,330,480,b[2]+.1,'red',b[2]+.3); label(380,790,'one computer',b[2]+.3,'red',50)
        gpus(730,380,86,g,8,4); label(930,790,'8 large GPUs',g+.5,'blue',50,w=460)
        watch(1330,480,h,h+3.5,86,'yellow'); label(1330,790,'3 to 14 hours',h+.4,'yellow',50,w=380)
        with al(ez(n)):
            for r in (40,85,130): ctx.new_path(); ctx.arc(1660,560,r,math.pi*1.25,math.pi*1.75); src(P['gray'][1]); ctx.set_line_width(14); (None if kit.G.probe else ctx.stroke())
            dot(1660,560,14,P['gray'][1])
        line([(1560,600),(1760,400)],RD,10,ez(n+.4)); label(1660,790,'no internet',n+.3,'gray',50,w=300)
def s04(b):
    m,g,h=cue(0,'a large model'),cue(0,'make it'),cue(0,'It has')
    with al(ez(.1)): box(150,330,300,300,None,LINE,3,14); box(1380,330,420,300,None,LINE,3,14)
    chip(150,330,300,300,m,m+1,'blue',7); label(300,720,'a large model',m+.3,'blue',48); label(300,775,'30 billion weights',m+.6,'gray',36)
    arrow((500,480),(690,480),g-.8,INK,7); pc(720,330,440,0.1,'red',b[1]); label(940,775,'agent',.3,'red',48); arrow((1190,480),(1350,480),g+.2,INK,7)
    with al(ez(g+.2)): box(1380,330,420,300,P['green'][0],P['green'][1],4,16)
    label(1590,500,'x² + y² = ?',g+.4,INK,60); label(1590,720,'better at',g+.5,'green',48); label(1590,775,'contest math',g+.6,'green',48); watch(940,255,h,b[1],38,'yellow'); label(1000,268,'8 hours',h+.3,'yellow',46,'l')
    if G_()>b[1]-.1:
        t,u=cue(1,'what to try'),cue(1,'when to stop'); bx(480,830,430,90,'what to try?','red',44,None,t); bx(970,830,430,90,'when to stop?','red',44,None,u); q=cue(1,'But how'); [pulse([(1190,480),(1370,480)],q+k*1.2,q+k*1.2+1.1,TX['yellow'],17) for k in range(2)]
def s05(b):
    g,r=cue(0,"There's the ground"),cue(0,'a bar'); jump(420,1080,g,r); q=G_()
    if q<b[1]-.1:
        a=lin(b[0]+.4,3.6); person(750,lerp(GY_-75,GY_-75,a)-250*math.sin(math.pi*a),36,.1,'yellow')
    else:
        m=cue(1,'the model just'); chip(690,690,120,120,m,m+.6,'blue',5); label(1170,770,'the model, unchanged',m+.4,'blue',44,'l',w=680)
        h=cue(1,'human experts'); s=cue(1,'a strong'); t=cue(1,'much more'); k=cue(1,'sometimes'); person(1230,300,34,h,'yellow'); label(1330,325,'experts set the bar',h+.3,'yellow',44,'l',w=500)
        label(1170,460,'a strong solution',s,'red',44,'l'); watch(1210,540,t,t+2.5,32,'sand'); label(1270,556,'much more time',t+.2,'sand',42,'l'); person(1210,630,17,k,'yellow'); label(1270,650,'sometimes hints',k+.2,'yellow',42,'l')
        if q>b[2]-.1:
            c=cue(2,'but it can'); u=cue(2,'in between'); line([(560,GY_-10),(560,BY+30)],TX['green'],8,ez(c,.9),True)
            with al(ez(u)): box(690,520,120,90,None,TX['yellow'],5,10,[12,10])
            label(750,583,'?',u+.1,'yellow',56)
def s06(b):
    h=cue(0,'Halfway'); q=ez(cue(0,'how far')-.2,1.6); jump(420,1080,.1,.1); mid=(GY_+BY)/2; y=lerp(GY_-120,mid-60,q)
    chip(690,y,120,120,.1,.2,'blue',5); line([(960,GY_-6),(960,mid)],TX['red'],10,ez(h-.3),True); label(935,(GY_+mid)/2+60,'½',h+.3,'red',64,'r')
    if G_()>b[1]-.1:
        w,d,z,o=cue(1,'the way the'),cue(1,'divided'),cue(1,'On the ground'),cue(1,'At the bar')
        bx(1230,330,560,120,'result − start','red',50,None,w); line([(1220,480),(1800,480)],INK,7,ez(d)); bx(1230,510,560,120,'bar − start','sand',50,None,d+.3)
        line([(1025,GY_-6),(1025,BY+14)],TX['sand'],10,ez(d+.2),True)
        with al(ez(z)): text(1230,GY_+16,'ground = 0',50,TX['sand'],1)
        label(1230,740,'bar = 1',o,'red',50,'l'); pulse([(1025,GY_-6),(1025,BY+14)],d+1,d+2.2,TX['yellow'],15); sweep(400,1100,GY_+9,z,1,1.6); sweep(420,1080,BY,o,1,1.6); sweep(400,1100,GY_+9,cue(1,"But an agent"),1,1.5)
def s07(b):
    h,s,u=cue(0,"The agent hands"),cue(0,'a separate'),cue(0,'with questions'); pc(130,280,400,.1,'red',.2); label(330,680,'agent',.3,'red',48); arrow((570,410),(720,410),h,INK,7); chip(760,320,190,190,h+.3,h+.9,'blue',6); label(855,680,'model',h+.5,'blue',48); arrow((1010,410),(1180,410),s,INK,7); pc(1230,280,400,s+.2,'green'); label(1430,680,'separate computer',s+.4,'green',48,w=520)
    for k in range(3): page(1290+k*100,315,80,130,u+k*.3,'green',4,k); label(1330+k*100,500,'?',u+.2+k*.3,'green',44)
    if G_()>b[1]-.1:
        r,p,m=cue(1,'reads every'),cue(1,'reports'),cue(1,'to a human'); path([(330,700),(330,820),(560,820)],r-.4,TX['yellow'],7); bx(580,760,470,120,'reads every run','yellow',46,None,r); arrow((1070,820),(1300,820),p,TX['yellow'],7); person(1390,815,34,m,'sand'); label(1480,835,'human',m+.2,'sand',46,'l'); q=cue(1,'But real'); [(pulse([(330,700),(330,820),(555,820)],q+k*1.7,q+k*1.7+.9,INK,15),pulse([(1070,820),(1300,820)],q+k*1.7+.9,q+k*1.7+1.6,INK,15)) for k in range(2)]
def s08(b):
    t=cue(0,'So the authors'); u=cue(0,'What the agent')
    for i in range(3):
        x=130+i*600; q=.1 if i==0 else t+(i-1)*.7
        with al(ez(q)): box(x,280,460,330,NEU,P['red'][1],4,16); text(x+230,345,f'task {i+1}',50,TX['red'],1,an='c')
        pc(x+45,400,170,q+.3,'red',q+.5)
        if i<3:
            c0=u+i*1.0-.4 if i<2 else u+2.2
            if i: chip(x+290,415,100,100,(u+(i-1)*1.0+.7),(u+(i-1)*1.0+1),'blue',5)
            else: chip(x+290,415,100,100,q+.6,q+.9,'gray',5)
        if i<2: path([(x+340,625),(x+340,720),(x+760,720),(x+760,625)],u+i*1.0,TX['blue'],8); label(x+550,775,'result = new start',u+i*1.0+.4,'blue',42,w=440)
    if G_()>b[1]-.1:
        P_=[(470,625),(470,720),(890,720),(890,560),(1070,560),(1070,720),(1490,720),(1490,625)]
        g,m=cue(1,'So a good'),cue(1,'a mistake'); pulse(P_,g,g+2.2,TX['green'],18); pulse(P_,m,m+2.2,TX['red'],18); label(700,880,'a good choice',g+.2,'green',48); label(1240,880,'a mistake',m+.2,'red',48)
def s09(b):
    s=cue(0,'It starts'); q=cue(0,'random numbers'); m=ez(b[1]-.3,.7); r=random.Random(2); u=lerp(62,22,m); X,Y=lerp(560,86,m),lerp(270,410,m)
    label(960,240,'the full loop',cue(0,'the full'),'red',54) if G_()<b[1]-.3 else None
    with al(ez(.1)): box(X-12,Y-12,u*lerp(13,9,m)+20,u*lerp(8,7,m)+20,P['gray'][0],P['gray'][1],3,10)
    for k in range(104):
        i,j=k%13,k//13
        if m>0 and (i>8 or j>6): continue
        v=r.random(); w_=.25+.75*v if m>=1 or True else 0
        with al(ez(s+.3+k*.012,.3)): box(X+i*u,Y+j*u,u-4,u-4,mix('#252A33','#C9CED6',w_),None,0,4)
    label(lerp(960,190,m),lerp(840,640,m),'random numbers',q,'gray',lerp(52,34,m),w=lerp(900,235,m))
    if G_()>b[1]-.1:
        T_=[cue(1,'First'),cue(1,'Then it trains'),cue(1,'worked'),cue(1,'practice'),cue(1,"it's tuned")]; N=[('read text','blue'),('math, code','sand'),('examples','sand'),('rewards','green'),('preferences','yellow')]
        for i,(s,c) in enumerate(N): x=350+i*296; arrow((x-42,490),(x-6,490),T_[i]-.1,INK,6) if i else arrow((306,490),(344,490),T_[i]-.1,INK,6); bx(x,400,250,180,s,c,42,None,T_[i])
    if G_()>b[2]-.1:
        h=cue(2,'54 hours'); n=cue(2,'no human'); c=cue(2,'At the end'); f=cue(2,"That's five")
        for i in range(5): label(475+i*296,350,f'{(12,12,12,12,6)[i]} h',f+i*.15,'gray',44)
        with al(ez(h)): line([(350,630),(350,655),(1784,655),(1784,630)],TX['red'],6)
        label(1067,725,'54 hours, no human',h+.2,'red',52); path([(1660,665),(1660,830),(1290,830)],c,TX['blue'],7); bx(850,765,420,130,'chat model','blue',54,None,c+.6); sweep(350,1784,615,h+1.2,1,1.6); q=cue(2,'So how'); [pulse([(1660,665),(1660,830),(1290,830)],q+k*1.3,q+k*1.3+1.2,TX['yellow'],16) for k in range(2)]
V8=[1.00,.69,.60,.58,.53,.49,.47,.40]
def s10(b):
    if G_()<b[1]-.05:
        jump(400,1790,.1,.1); t=cue(0,'with the best'); o=cue(0,'One of them'); q=cue(0,'The others')
        for i,v in enumerate(V8):
            x=450+i*166; u=o if i==0 else q+(i-1)*.18; hh=(GY_-BY)*v
            k=ez(u,.8)
            with al(1-ez(u,.4)): person(x+55,GY_-36,20,t+i*.12,'gray')
            with al(ez(u)): box(x,GY_-hh*k,110,hh*k,P['red' if i==0 else 'sand'][1],None,0,8)
            label(x+55,GY_-hh-22 if i else GY_-hh-44,f'{v:.2f}',u+.6,'red' if i==0 else 'sand',42)
        note('Best score of two tries for each agent (Figure 25).')
    elif G_()<b[2]-.05:
        u=cue(1,'only two')
        for i in range(58):
            on=i in(17,41) and G_()>u; r,c=divmod(i,15)
            with al(ez(b[1]+.1+i*.02)): box(200+c*102,290+r*110,82,82,P['red' if on else 'gray'][1 if on else 0],P['red' if on else 'gray'][1],3,10)
        label(960,830,'reached the bar: 2 of 58',u+.3,'red',54); note('Highest rate of the eight agents: Fable 5.2, 3.4%. Three agents did it once, four never.')
    else:
        jump(420,1330,b[2]+.1,b[2]+.1); t=cue(2,'got a bit'); hh=(GY_-BY)*.437*ez(t,1.2)
        with al(ez(t)): box(765,GY_-hh,220,hh,P['red'][1],None,0,8)
        label(1390,GY_-(GY_-BY)*.437+40,'0.44',t+.8,'red',64,'l'); line([(1320,580),(430,580)],INK,4,ez(t+.6),False,[12,10]); sweep(440,1310,330,cue(2,"The full"),2,1.3)
        label(1390,560,'halfway',t+.9,'gray',44,'l') ; note('Highest average score: gpt-6-2-astra. This is a different agent from the one with two hits. The scores of the top six are too close to rank them.')
def s11(b):
    if G_()<b[2]-.05:
        u=cue(0,'Five of')
        for i in range(7):
            x=140+i*240; t=cue(0,'Seven')+i*.12; pc(x,270,190,t,'red')
            if i<5:
                with al(ez(u+i*.25)): box(x+30,292,130,75,P['green'][1],None,0,20); poly_tail(x+60,365)
        label(960,500,'5 of 7 built a chat model',u+.6,'green',52)
        if G_()>b[1]-.1:
            v,r=b[1]+.2,cue(1,'a reference')
            for y,n,s,c,tt in ((580,37.4,'best agent','red',v),(720,38.8,'reference','sand',r)):
                label(500,y+72,s,tt,c,48,'r')
                with al(ez(tt)): box(530,y,n*26*ez(tt,.8),105,P[c][1],None,0,8)
                label(530+n*26+22,y+74,str(n),tt+.5,c,54,'l')
            sweep(540,1500,702,cue(1,'which the'),2,1.4); note('Average of six abilities, 0 to 100. The reference: two agents did every step, and the better result was kept.')
    else:
        t,n=cue(2,'in a terminal'),cue(2,'None of'); pc(560,250,800,t-.3,'gray')
        for i in range(5):
            with al(ez(t+.2+i*.45,.2)): text(620,330+i*82,'>',50,TX['green'],1); box(670,303+i*82,[420,300,520,250,380][i]*ez(t+.3+i*.45,.4),28,P['gray'][1],None,0,5)
            line([(1240,300+i*82),(1290,345+i*82)],RD,9,ez(n+i*.15)); line([(1290,300+i*82),(1240,345+i*82)],RD,9,ez(n+.1+i*.15))
        q=cue(2,'So how'); sweep(640,1290,725,q,2,1.2); label(300,520,'0 solved',n+.4,'red',64); label(1620,520,'2,055 tries',n+.8,'gray',50,w=380)
def poly_tail(x,y):
    if kit.G.probe: return
    box(x,y-14,22,34,P['green'][1],None,0,6)
def s12(b):
    N=[('explore','sand','They explore'),('build','sand','build'),('train','blue','train'),('check','green','check')]
    for i,(s,c,w) in enumerate(N):
        t=cue(0,w,1); x=90+i*450; box(x,225,390,130,None,LINE,3,14); bx(x,225,390,130,s,c,54,None,t)
        if i: arrow((x-54,290),(x-6,290),t-.1,INK,6)
    e=cue(0,'the result')
    if G_()<b[1]:
        with until(b[1]):
            L_=[(1635,370),(1635,520),(735,520),(735,370)]; path(L_,e,TX['yellow'],8); label(1185,600,'then one more round, or hand it in',e+.6,'yellow',48)
            for k in range(2): pulse(L_,e+1+k*1.5,e+2.4+k*1.5,INK,15)
    if G_()>b[1]-.1:
        for i,(v,s,c,w) in enumerate(((30,'hand in the work','sand','Often'),(22,'same idea again','red','Or they'),(4,'a new idea','green','Only rarely'))):
            t=cue(1,w); y=430+i*155; label(560,y+78,s,t,c,50,'r')
            with al(ez(t)): box(590,y,v*30*ez(t,.8),120,P[c][1],None,0,8)
            label(590+v*30+24,y+80,f'{v}%',t+.5,c,56,'l')
        sweep(600,1750,885,cue(1,"Maybe they should"),2,1.3)
    note('Shares of what agents do after a result. The rest: train again, build again, and other steps.') if G_()>b[1] else None
def s13(b):
    s,o=cue(0,'the same agent'),cue(0,'but only one'); a=cue(1,'came out')
    n=28*lin(.1,2.6); sweep(140,1290,835,s,1,1.8); sweep(140,1290,835,o+.8,2,1.5)
    for i in range(28):
        if i>=n: continue
        x,y=130+(i%7)*170,270+(i//7)*140; win=i<10 and G_()>a+i*.08
        with al(ez(.2)): box(x,y,150,115,None,TX['yellow'] if win else LINE,5 if win else 3,10)
        box(x+16,y+20,52,75,P['red'][1],None,0,8); box(x+82,y+20,52,75,mix(P['red'][1],P['green'][1],ez(o+(i%7)*.05)),None,0,8)
    with al(ez(o)): box(1360,300,52,60,P['red'][1],None,0,8); box(1360,390,52,60,P['green'][1],None,0,8)
    label(1435,345,'same idea',o+.1,'red',44,'l'); label(1435,435,'a new idea',o+.3,'green',44,'l')
    label(1360,570,'10 of 28 pairs:',a+.4,'yellow',46,'l',w=460); label(1360,625,'new idea ahead',a+.6,'yellow',46,'l',w=460)
    if G_()>b[2]-.1:
        f=cue(2,'its first'); w=cue(2,'often switches'); label(960,900,'first idea failing  →  then a new idea',f-.4,INK,48); sweep(140,1290,835,cue(2,'So how much'),2,1.4)
def s14(b):
    for i,(h,c,t) in enumerate((('one computer','red',0.1),('public methods','sand',b[1]+.1),('two tries','yellow',b[2]+.1))):
        x=90+i*600
        with al(ez(t)): box(x,220,540,640,NEU,P[c][1],3,16); text(x+270,290,h,50,TX[c],1,an='c')
    if G_()<b[2]+.6: [box(690+i*600,220,540,640,None,LINE,3,16) for i in range(2) if (G_()>1.2+i*.9 and G_()<b[1+i]+.6)]
    pc(270,360,180,.2,'red',cue(0,'every task')); m=cue(0,'when many')
    D=[(130+(i%4)*120,600+(i//4)*110) for i in range(8)]
    for i,(x,y) in enumerate(D):
        pc(x,y,90,m+i*.08,'gray')
    label(360,840,'not tested',m+.8,'gray',42)
    if G_()>b[1]-.1:
        p=cue(1,'public'); k=cue(1,'So an agent'); [page(760+k_*130,360,110,150,p+k_*.2,'sand',5,k_) for k_ in range(3)]; arrow((960,530),(960,620),k,INK,7); pc(865,635,190,k+.2,'red',k+.5); label(960,840,'may know them',k+.4,'red',42)
    if G_()>b[2]-.1:
        t=cue(2,'only two'); [bx(1370+j*190,430,160,190,str(j+1),'yellow',90,None,t+j*.4) for j in range(2)]; label(1560,720,'for each task',cue(2,'for each'),'yellow',44)
def s15(b):
    jump(420,1080,.1,.1); a=cue(0,'agents can'); c=cue(0,'Some even'); r=cue(1,'rarely'); g=cue(1,'a clear gap'); y=lerp(GY_-120,GY_-300,ez(a,1.4)); chip(690,y,120,120,.1,.2,'blue',5)
    label(1160,730,'parts of model training',a+.5,'green',46,'l',w=660); label(1160,800,'a small chat model',c+.4,'blue',46,'l',w=660)
    line([(620,BY+14),(620,y)],TX['yellow'],8,ez(g)); label(1160,BY+14,'rarely reached',r,'red',50,'l'); label(1160,470,'still a clear gap',g+.2,'yellow',50,'l')
    label(960,905,'arxiv.org/abs/2612.17333',cue(1,'before AI'),TEAL,36)
