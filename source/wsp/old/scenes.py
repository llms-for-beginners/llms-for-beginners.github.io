import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/lwsp')
from mz import *
CH=['1 Introduction','2 Method','2.3 The maze','3 Results','4 Training','5 Larger inputs','6–7 More tasks','8 Reading weights','10 Limits']
kit.SEC={0:'#DDE1E8',1:TX['orange'],2:TX['orange'],3:TX['orange'],4:TX['blue'],5:TX['orange'],6:TX['purple'],7:TX['green'],8:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Knowing isn’t doing'),'s02':(0,'Section 1','Write one step, then loop it'),'s03':(0,'Section 1','Two questions'),'s04':(1,'Section 2.1','The looped transformer'),'s05':(1,'Section 2.1','The code'),'s06':(1,'Section 2.1','Trick 1: exact lookup'),'s07':(1,'Section 2.1','Trick 2: snapping'),'s08':(1,'Section 2.2','How the weights get written'),'s09':(2,'Section 2.3','What each cell remembers'),'s10':(2,'Section 2.3','A wave from the goal'),'s11':(2,'Appendix B.2','The math for one cell'),'s12':(2,'Section 2.3','Arrows, then the path'),'s13':(2,'Section 2.3','On a 30 × 30 maze'),'s14':(3,'Section 3','A tiny solution exists'),'s15':(4,'Section 4','Can training find it?'),'s16':(4,'Section 4','A very narrow peak'),'s17':(5,'Section 5','Bigger mazes, more rounds'),'s18':(5,'Section 5','Extra rounds do no harm'),'s19':(6,'Section 6','Why not just solve it in text?'),'s20':(6,'Section 7','Beyond mazes'),'s21':(7,'Section 8','Reading the weights'),'s22':(7,'Section 8','Editing the weights'),'s23':(7,'Section 8','Testing the testing tools'),'s24':(8,'Section 10','What it can’t do'),'s25':(8,'Section 10','In short')}
FIG={'s02':'Figure 5','s04':'Figure 5','s07':'Figure 2','s08':'Figure 3','s09':'Figure 4','s14':'Figure 1','s15':'Figure 6','s16':'Figures 7 and 8','s17':'Figure 9, Table 6','s18':'Figure 11','s19':'Table 2','s20':'Figures 12 and 13','s21':'Table 3','s22':'Figure 14'}
WR=(P['orange'][0],PATH)      # written = orange, as in the paper
def fm(y,items,t,h=100,sz=40,x=90,W=1740,gap=18):
    "a formula as colored boxes: (text, color) or an operator string"
    ws=[(tw(i,sz+10,1)+10) if isinstance(i,str) else tw(i[0],sz,1)+54 for i in items]; X=x+(W-sum(ws)-gap*(len(ws)-1))/2
    with al(ez(t)):
        for i,w in zip(items,ws):
            if isinstance(i,str): text(X+w/2,y+h/2+sz*.42,i,sz+10,INK,1,an='c')
            else: c=P[i[1]]; box(X,y,w,h,c[0],c[1],3,12); text(X+w/2,y+h/2+sz*.36,i[0],sz,INK,1,an='c')
            X+=w+gap
def tag(x,y,n,t):
    with al(ez(t)): dot(x,y,26,INK); text(x,y+11,str(n),32,BG,1,an='c')
def s00(b):
    title_slide(b[0],['Looped Weight-Space','Programming'],['LLM-Written Transformers for','Long Algorithmic Reasoning'],'Elsayed, Heakl, Shaker, Khan, Khan','December 2026',[('Paper','arxiv.org/abs/2612.41432'),('Code','github.com/mbzuai-oryx/LoopedWSP')])
    big(1210,200,20.5,400)
def s01(b):
    person(260,380,72,.1,'purple'); label(260,610,'language model',.2,'purple',36,w=400)
    page(480,240,280,270,cue(0,'explain'),'green',5); label(620,580,'explains it ✓',cue(0,'explain')+.3,'green',38)
    t=cue(0,'But when'); X,Y,c=1080,205,70; P_=[(X+(j+.5)*c,Y+(i+.5)*c) for i,j in((6,0),(5,0),(5,3),(5,4))]
    with al(ez(t-.3)): small(X,Y,c,0)
    line(P_[:3],TX['purple'],10,lin(t,1.8),True); line([P_[2],(P_[3][0]-24,P_[3][1])],RD,10,ez(t+1.9,.4),True); k=P_[3]
    with al(ez(t+2.2)): line([(k[0]-18,k[1]-18),(k[0]+18,k[1]+18)],RD,9); line([(k[0]+18,k[1]-18),(k[0]-18,k[1]+18)],RD,9)
    label(1660,400,'does it',t+.4,'red',38,w=260); label(1660,450,'in text ✗',t+.4,'red',38,w=260)
    u=b[1]+.1
    for i in range(20):
        bad=i>=7; x=90+i*88
        with al(ez(u+i*.16,.2)): box(x,745,76,76,P['red' if bad else 'green'][0],P['red' if bad else 'green'][1],3,8); text(x+38,797,'✗' if bad else '✓',34,TX['red' if bad else 'green'],1,an='c')
        pass
    label(960,880,'after one wrong step, the rest is wrong too',cue(1,'ruins'),sz=34)
def s02(b):
    with al(ez(.1)): box(90,210,440,640,NEU,BL,3,18); text(310,268,'the task',38,TX['blue'],1,an='c'); text(310,335,'mark a shortest path',29,INK,2,an='c'); text(310,375,'from start to goal',29,INK,2,an='c')
    with al(ez(.4)): small(142,430,48,0)
    label(310,825,'an example maze',.6,'gray',28)
    u=cue(0,'writes only'); person(680,400,52,u-.3,'purple'); label(680,570,'language model',u-.2,'purple',28,w=215); arrow((590,660),(770,660),u,TX['purple'],7); label(680,720,'writes the',u,sz=32); label(680,760,'weights',u,sz=32)
    with al(ez(u+.4)): box(810,210,1020,640,NEU,PATH,4,18); text(1320,268,'a looped transformer',38,OURS,1,an='c')
    v=cue(0,'numbers inside'); bx(880,320,360,140,'read neighbors','blue',38,'attention',v); arrow((1250,390),(1360,390),v+.4); bx(1370,320,390,140,'update the cell','green',38,'MLP',v+.4)
    w=cue(1,'repeats'); path([(1565,470),(1565,530),(1060,530),(1060,468)],w,PATH,7)
    for i,n in enumerate((0,4,9,18,26)):
        with al(ez(w+.1+i*.6)): small(845+i*194,600,25,n); text(845+i*194+87,812,f'round {n}' if i else 'start',27,MUT,2,an='c')
def s03(b):
    L,R_=two(('1  Is there a solution?','orange',cue(0,'Can a')-.1),('2  Does training find it?','blue',cue(0,'does training')-.2))
    label(515,480,'?',.1,'orange',10) if False else None
    t=cue(0,'Can a'); bx(210,400,610,200,'a small looped transformer','orange',42,'can it hold the algorithm?',.1); arrow((515,610),(515,680),t+.6); label(515,755,'all puzzles solved?',t+.8,sz=40)
    u=cue(0,'does training')
    with al(ez(u)):
        xs=1500; line([(1030,740),(1780,740)],LINE,5); line([(xs-14,740),(xs-3,420),(xs+3,420),(xs+14,740)],PATH,6); dot(xs,412,13,PATH)
    q=lin(u+.3,1.5)
    with al(ez(u+.2)): dot(1080+q*330,722-70*abs(math.cos(q*8))*(1-q),16,BL)
def s04(b):
    with al(ez(.1)): small(90,300,58,3)
    label(293,770,'each cell',.2,sz=34); 
    t=cue(0,'short list'); 
    for i in range(3):
        with al(ez(t+i*.2)): 
            for j in range(9): box(560+i*18,330+i*130+0,0,0) if False else box(545+j*30,330+i*120,26,64,P['gray'][0] if j<4 else P['orange'][0] if j<6 else P['blue'][0],P['gray'][1] if j<4 else PATH if j<6 else BL,2,4)
    label(680,770,'a list of numbers',t+.3,sz=34); arrow((510,500),(536,500),t)
    u=cue(1,'two parts')
    with al(ez(cue(0,'One block'))): box(900,270,500,480,NEU,PATH,4,20); text(1150,330,'one block',40,OURS,1,an='c')
    arrow((830,500),(890,500),cue(0,'One block'))
    bx(950,370,400,130,'attention','blue',42,'reads other cells',cue(1,'Attention')); arrow((1150,505),(1150,560),cue(1,'A small')); bx(950,570,400,130,'MLP','green',42,'updates the cell',cue(1,'A small'))
    v=cue(1,'runs again'); path([(1150,755),(1150,830),(870,830),(870,230),(1150,230),(1150,266)],v,PATH,7); label(1175,818,'× R rounds',v+.4,OURS,42,'l')
    w=b[2]; arrow((1405,500),(1475,500),w); bx(1485,410,345,180,'readout','gray',42,'an answer per cell',w)
    with al(ez(cue(2,'answer'))): small(1540,620,30,26)
def s05(b):
    with until(b[1]): cf('run.py',90,205,1240,[(97,97),(99,100),(103,109)],[((105,),cue(0,'Compare'),cue(0,'read')),((106,),cue(0,'read'),cue(0,'and add')),((108,),cue(0,'and add'),cue(0,'Then update')),((109,),cue(0,'Then update'),99)],sz=23)
    with until(b[1]):
        for i,(a,s,c,w) in enumerate((('compare','a score for each cell','blue','Compare'),('read','softmax picks the match','blue','read'),('update','snaps to 0 or 1','green','Then update'))): bx(1380,215+i*190,450,160,a,c,40,s,cue(0,w))
    with al(ez(b[1]-.05)):
        cf('run.py',90,205,1240,[(112,112),(117,124)],[((120,121,122),cue(1,'loop'),99)],sz=23)
    bx(1380,300,450,190,'same weights','orange',42,'in every round',cue(1,'same layers')); path([(1605,500),(1605,590),(1440,590),(1440,500)],cue(1,'again and'),PATH,7)
    note('From the authors’ code: weights/run.py, shortened.')
SC=[(0,-1,'0'),(0,1,'−400'),(-1,0,'−200'),(1,0,'−200')]
def s06(b):
    t=b[1]
    with until(b[1]+.1):
        with al(ez(.2)): line([(880,300),(880,740),(1790,740)],LINE,3); text(1335,790,'rounds',32,MUT,2,an='c'); text(880,275,'error',32,MUT,2)
        curve([(880+i*45,735-3*1.27**i) for i in range(21)],RD,.4,4.2,8); label(1290,400,'small errors add up',cue(0,'add up'),'red',42); label(1290,460,'1  exact lookup',cue(0,'use two'),'blue',42); label(1290,520,'2  snapping',cue(0,'use two')+.4,'green',42)
    for i in range(3):
        for j in range(3):
            X,Y=140+j*200,215+i*200; me=(i,j)==(1,1); tg=(i,j)==(0,1); d=(i-0)**2+(j-1)**2
            with al(ez(.1+(i*3+j)*.3)): box(X,Y,186,186,P['gray'][0] if not me else P['orange'][0],INK if me else P['gray'][1],5 if me else 2,10)
            if tg:
                with al(ez(cue(1,'That neighbor'))): box(X,Y,186,186,P['blue'][0],BL,6,10)
            with al(ez(cue(1,'That neighbor') if tg else cue(1,'All other')+.1*(i*3+j)*.5)): text(X+93,Y+(70 if me else 108),'0' if tg else f'−{100*d}',46 if tg else 40,TX['blue'] if tg else MUT,1,an='c')
            if me: label(X+93,Y+130,'reads',.6,sz=34)
    arrow((440,404),(440,404-18),t+.4,TX['blue'],8) if False else None
    label(440,860,'scores of one attention head',cue(1,'score of'),'blue',34)
    u=cue(2,'softmax'); arrow((770,510),(880,510),u,INK,6); label(825,470,'softmax',u,sz=34,w=200)
    for i,(n,v,s) in enumerate((('the neighbor',1,'≈ 100%'),('every other cell',.004,'≈ 0%'))):
        w=cue(2,'The neighbor') if i==0 else cue(2,'the rest'); Y=360+i*190
        with al(ez(w)): text(930,Y,n,40,INK,1); box(930,Y+24,max(6,640*v*ez(w,.9)),76,BL if i==0 else GRB,None,0,6); text(930+max(6,640*v)+22,Y+76,s,44,TX['blue'] if i==0 else MUT,1)
    label(1330,240,'reads exactly one cell',cue(1,'one neighbor'),'blue',46)
    note('Score = −100 × (squared distance to the target cell). For the maze transformer, from Section 2.1 and Appendix B.1.')
def s07(b):
    x0,x1,y0,y1=220,1250,740,330; X=lambda z:x0+(z+2)/5*(x1-x0); Y=lambda v:y0-v*(y0-y1)
    with al(ez(.1)):
        line([(x0,y0),(x1,y0)],LINE,3); 
        for z in(-1,0,1,2): text(X(z),y0+46,str(z).replace('-','−'),30,MUT,1,an='c')
        text(x0-24,y0+10,'0',36,INK,1,an='r'); text(x0-24,y1+12,'1',36,INK,1,an='r'); text((x0+x1)/2,y0+100,'input',32,MUT,2,an='c')
    line([(X(-2),Y(0)),(X(0),Y(0)),(X(1),Y(1)),(X(3),Y(1))],GN,9,ez(cue(0,'turns'),1.4)); label(1580,250,'0 or 1, nothing in between',cue(0,'exactly 0'),'green',38,w=520)
    for z,v,w,n in((1.5,1,'at least','yes: 1.5 or more'),(-.5,0,'at most','no: −0.5 or less')):
        t=cue(1,w); q=.38*math.sin(6.3*lin(b[2]+.3,3.2)*2) if True else 0
        with al(ez(t)): dot(X(z)+(X(1)-X(0))*q,Y(v),20,PATH)
    label(1580,360,'yes: 1.5 or more',cue(1,'at least'),OURS,42,w=520); label(1580,415,'→ exactly 1',cue(1,'at least')+.3,'green',42)
    label(1580,560,'no: −0.5 or less',cue(1,'at most'),OURS,42,w=520); label(1580,615,'→ exactly 0',cue(1,'at most')+.3,'green',42)
    label(735,250,'the input wobbles, the output stays',b[2]+.3,sz=38); label(1580,790,'errors wiped out',cue(2,'Errors'),'green',44,w=520)
    note('Output = ReLU(z) − ReLU(z − 1), Equation 1 of the paper.')
def s08(b):
    t=[.1,b[1],cue(2,'answer must'),cue(2,'twice'),cue(2,'Then a')]
    with al(ez(t[0])): box(90,215,430,300,NEU,P['gray'][1],3,14); text(305,275,'task description',36,INK,1,an='c')
    for i,s in enumerate(('the task','the design','the rules')): label(150,345+i*58,'•  '+s,cue(0,('task','design','rules')[i]),sz=34,an='l')
    arrow((530,365),(600,365),cue(0,'gets'))
    with al(ez(cue(0,'One session'))): box(610,215,1220,300,WR[0],WR[1],4,14); text(1220,275,'Claude Opus 5.5, in Claude Code',36,OURS,1,an='c')
    a=cue(1,'code'); bx(660,320,320,110,'formulas','gray',36,None,a); arrow((988,375),(1040,375),a+.4); bx(1050,320,320,110,'weights','orange',36,None,cue(1,'weight')); arrow((1378,375),(1430,375),cue(1,'try')); bx(1440,320,340,110,'practice runs','blue',34,'20 at most',cue(1,'try'))
    path([(1610,438),(1610,482),(820,482),(820,438)],cue(1,'at most'),PATH,5)
    path([(1220,522),(1220,560),(305,560),(305,600)],t[2]-.2)
    bx(90,610,430,250,'the loop','gray',40,'R rounds',t[2]-.1); arrow((530,735),(600,735),t[3])
    with al(ez(t[3]-.1)): box(610,610,590,250,NEU,P['gray'][1],3,14)
    for i,s in enumerate(('R','2R','4R')):
        u=t[3]+i*.4
        with al(ez(u)):
            text(700,680+i*68,s,36,INK,1,an='r'); [box(730+j*50,650+i*68,44,38,PATH if j in(1,3,4) else P['gray'][0],None,0,5) for j in range(6)]; text(1048,682+i*68,'✓ same',31,TX['green'],1)
    arrow((1210,735),(1270,735),t[4]); bx(1280,610,550,250,'hidden test','gray',42,'fixed script, run once',t[4])
    for (x,y),n,u in zip(((90,215),(610,215),(90,610),(610,610),(1280,610)),range(1,6),(t[0],cue(0,'One session'),t[2]-.1,t[3]-.1,t[4])): tag(x,y,n,u)
def s09(b):
    c=78
    def cells(x,y,V,f,s,t,sz=32,every=.08):
        for i,v in enumerate(V):
            with al(ez(t+i*every,.3)):
                box(x+i*c,y,c-8,c-8,f,s,3,8)
                if v=='W': box(x+i*c+19,y+19,32,32,'#8A93A3',None,0,4)
                elif v in 'SG' and v: dot(x+i*c+35,y+35,15,START if v=='S' else GOAL)
                elif v=='P': box(x+i*c+8,y+8,c-24,c-24,PATH,None,0,5)
                else: text(x+i*c+35,y+47,v,sz if len(v)<3 else 26,INK,1,an='c')
    t=cue(0,'first seven'); cells(90,300,['1','r','c','r²…','W','S','G'],P['gray'][0],P['gray'][1],.1); label(355,270,'where and what',t,'gray',34); label(355,430,'fixed',t,'gray',32)
    for w,a,n in (('where it',1,3),('a wall',4,1),('the start',5,1),('the goal',6,1)):
        q=cue(0,w)
        with al(ez(q,.25)): box(90+a*c-5,293,n*c+2,c+6,None,YL,4,10)
    u=b[1]; cells(1190,300,['0','1','2','↓','←','→','↑','P'],WR[0],WR[1],u-.1)
    for x,w,n in((1303,'Three','distance'),(1576,'four','direction'),(1770,'path','path')): label(x,270,n,cue(1,w),OURS,34,w=260)
    label(1500,430,'search notes, updated in every round',cue(1,'search'),OURS,34,w=700)
    v=b[2]
    for i,n in enumerate(('from above','from below','from the left','from the right')):
        cells(90+i*445,620,['0','1','2','→','P'] if False else ['','','','',''],P['blue'][0],BL,cue(2,'Four')+i*.4); label(90+i*445+191,590,n,cue(2,'Four')+i*.4,'blue',32)
    label(960,770,'buffer: copied from the four neighbors',cue(2,'buffer'),'blue',38)
    with al(ez(.3)): small(790,205,32,4); box(790+4*32,205+2*32-32,32,32,None,INK,4,4); box(700+4*32,205+2*32,32,32,None,INK,4,4) if False else box(700+3*32,205+1*32,0,0)
    label(902,480,'one maze cell = 35 numbers',cue(0,'35'),sz=34,w=520)
def s10(b):
    X,Y,c=90,205,96; r=lin(.6,b[1]+1-.6); n=int(1+r*11)
    with until(b[2]): small(X,Y,c,n if kit.G.T>.6 else 0)
    with al(ez(b[2]-.05)): small(X,Y,c,12,mod=True)
    label(1290,290,'a wave from the goal',.4,'orange',48); label(1290,360,'one cell farther in every round',cue(0,'In every'),sz=38)
    with until(b[1]+.2): 
        with al(ez(.5)): text(1290,560,f'round {n}',80,INK,1,an='c')
    with until(b[2]):
        label(1290,540,'Which way back to the goal?',cue(1,'which'),'yellow',44); label(1290,620,'The distance can get huge.',cue(1,'very large'),sz=38); label(1290,680,'A note holds only 0 or 1.',cue(1,'only holds'),sz=38)
    t=cue(2,'remainder')
    label(1290,470,'distance ÷ 3, keep the remainder',t,'yellow',42)
    for i in range(8):
        with al(ez(t+.3+i*.15)): text(900+i*105,555,str(i),40,MUT,1,an='c'); box(865+i*105,585,70,70,WR[0],PATH,3,8); text(900+i*105,635,str(i%3),40,INK,1,an='c')
    u=cue(2,'A closer'); label(1290,745,'at a cell with remainder 2:',u,sz=36)
    bx(870,775,400,100,'closer: 1','green',38,None,u+.5); bx(1310,775,400,100,'farther: 0','gray',38,None,cue(2,'farther'))
def s11(b):
    bx(150,215,560,110,'2 × visited neighbors','orange',42,None,.1); label(760,290,'−',cue(0,'Subtract 8'),sz=56); bx(810,215,560,110,'8 if wall or visited','gray',42,None,cue(0,'Subtract 8')); label(1420,290,'−',cue(0,'Then subtract'),sz=56); bx(1470,215,200,110,'½','blue',46,None,cue(0,'Then subtract'))
    with until(b[1]):
        small(560,400,68,2); small(1060,400,68,3); arrow((1045,640) if False else (1041,640),(1056,640),1); label(798,372,'round 2',.4,sz=30); label(1298,372,'round 3',.9,sz=30)
        with al(ez(cue(0,'each visited'))): box(560+4*68,400+68,68,68,None,INK,5,8)
        with al(ez(cue(0,'already visited'))): box(1060+4*68,400+68,68,68,None,INK,5,8)
    rows=[('open cell, one visited neighbor',[('2','orange'),'−',('0','gray'),'−',('½','blue'),'=',('1.5','yellow')],'→ 1   joins the wave','green',b[1]),('open cell, no visited neighbor',[('0','orange'),'−',('0','gray'),'−',('½','blue'),'=',('−0.5','yellow')],'→ 0   waits','gray',cue(1,'No visited')),('wall, one visited neighbor',[('2','orange'),'−',('8','gray'),'−',('½','blue'),'=',('−6.5','yellow')],'→ 0   stays a wall','red',b[2])]
    for i,(n,F,s,c,t) in enumerate(rows):
        y=375+i*180; label(90,y+22,n,t,sz=34,an='l',w=640); fm(y+42,F,t+.4,88,40,60,900); label(1090,y+102,s,t+1.4,c,46,'l')
    note('Equation 6 of the paper, for one of the three remainders. The result is then snapped to 0 or 1.')
def s12(b):
    X,Y,c=90,205,96; n=int(14+12.9*lin(b[1]+.4,4.2))
    k=ez(.1); 
    with until(b[1]): small(X,Y,c,2+int(11*lin(.3,b[1]-.9)),arrows=True)
    with al(ez(b[1]-.05)): small(X,Y,c,n if kit.G.T>b[1]+.4 else 14,arrows=True)
    label(1290,320,'each arrow points one step',cue(0,'points'),sz=44); label(1290,380,'closer to the goal',cue(0,'points'),sz=44)
    label(1290,560,'the path follows the arrows',cue(1,'path'),OURS,46); label(1290,620,'from start to goal',cue(1,'path'),OURS,46)
    legend(960,790,[('start',START),('goal',GOAL),('visited',VIS),('path',PATH),('wall',WALL)],.4,30)
def s13(b):
    m=cue(0,'Then the path')-.3; e=m+2.7; L=145*lin(.3,m-.3)+146*lin(m,e-m); big(90,200,23.2,L)
    with al(ez(.2)): text(1330,330,f'round {int(min(L,290))}',84,INK,1,an='c')
    label(1330,470,'wave: 145 rounds',cue(0,'as many'),'orange',46); label(1330,560,'path: 145 more',m+.3,OURS,46)
    legend(960,720,[('start',START),('goal',GOAL)],.4,34); legend(960,780,[('visited',VIS),('path',PATH)],.4,34)
    note('A maze made with the authors’ code, drawn from the state of their maze transformer after each round.')
def s14(b):
    R=[('written','no training',100,19.9,PATH,cue(0,'solves all')),('best trained','LDT',99.8,1794,BL,cue(0,'99.8%')-.5)]
    label(90,250,'1,000 hard test mazes, solved',cue(0,'1,000')-.2,sz=36,an='l'); label(1180,250,'number of weights',cue(0,'transformer'),sz=36,an='l')
    for i,(n,s,v,w,c,t) in enumerate(R):
        y=290+i*170
        with al(ez(.2 if i==0 else t-.4)): text(90,y+56,n,40,INK,1); text(90,y+98,s,28,MUT,2)
        with al(ez(t)): box(380,y+10,480*v/100*ez(t,.8),92,c,None,0,6); text(880,y+74,f'{v}%'.replace('100%','100%'),46,INK,1)
        with al(ez(t+.5 if i==0 else cue(0,'90 times'))):
            if i==0: box(1180,y+40,9,33,c,None,0,2); text(1210,y+74,'about 20,000',42,INK,1)
            else: box(1180,y+10,440*ez(cue(0,'90 times'),.9),92,c,None,0,6); text(1650,y+74,'90 ×',46,INK,1)
    t=cue(1,'smaller'); 
    with al(ez(t)): box(90,650,1740,220,WR[0],WR[1],4,18)
    label(480,780,'928 weights',cue(1,'928'),OURS,80,w=700); label(1330,780,'every test maze solved ✓',cue(1,'still'),'green',50)
    note('Maze-Hard, 1,000 test mazes of 30 × 30 cells.')
def s15(b):
    R=[('random start','nothing given',0,cue(1,'none')),('where to look','is given',45.4,cue(1,'45%')),('all attention','is given',97.7,cue(1,'about 98')),('all written','no training',100,cue(1,'about 98')+1)]
    for i,(n,s,v,t) in enumerate(R):
        y=215+i*118; G=['','a','ab','abc'][i]
        with al(ez([.1,cue(0,'can training'),cue(0,'same design'),cue(0,'to copy')][i])):
            text(90,y+42,n,36,INK,1); text(90,y+80,s,27,MUT,2)
            for j,(k,m) in enumerate((('a','look'),('b','copy'),('c','update'))): on=k in G; box(400+j*150,y+8,138,76,WR[0] if on else P['blue'][0],WR[1] if on else BL,3,8); text(469+j*150,y+56,m,29,INK,2,an='c')
        with al(ez(t)): box(900,y+8,max(6,690*v/100*ez(t,.8)),76,PATH if i==3 else BL,None,0,6); text(900+max(6,690*v/100)+20,y+64,f'{v}%',44,INK,1)
    for w,k in (('where to look',0),('all of the attention',1)):
        q=cue(1,w)
        with al(ez(q,.3)*(1-ez(q+1.6,.3))): box(394,217+118*(k+1),150+150*k,88,None,YL,5,10)
    legend(400,730,[('written','#C9562A'),('trained',BL)],.5,30); label(900,730,'test mazes solved',.5,'gray',30,'l')
    bx(90,770,850,105,'learns: how to update','green',38,None,cue(2,'update rule')); bx(980,770,850,105,'doesn’t learn: whom to read, what to copy','red',36,None,cue(2,"doesn't learn"))
def s16(b):
    y0,y1=760,300; x0=190; W=1570; X=lambda e:x0+(e+6)/6*W    # powers of ten, 1e-6 ... 1
    with al(ez(.1)):
        line([(x0,y0),(x0+W,y0)],LINE,4); [text(X(e),y0+44,s,28,MUT,2,an='c') for e,s in((-6,'0.0001%'),(-5,'0.001%'),(-4,'0.01%'),(-3,'0.1%'),(-2,'1%'),(-1,'10%'),(0,'100%'))]; text(x0+W/2,y0+95,'share of random numbers mixed in',32,MUT,2,an='c'); text(x0-14,y1+10,'100%',28,MUT,1,an='r'); text(x0-14,y0+4,'0%',28,MUT,1,an='r')
    line([(X(-6),y1),(X(-5),y1),(X(-4),y0),(X(0),y0)],PATH,9,ez(cue(0,'0.01%'),1.6)); label(X(-5)+170,y1-30,'written weights',cue(0,'drops'),OURS,40,'l')
    with al(ez(cue(0,'narrow peak'),.4)*(1-ez(cue(0,'Mix in'),.4))): line([(1172,y0),(1187,y1),(1193,y1),(1208,y0)],PATH,7); dot(1190,y1-6,14,PATH); text(1240,y1+30,'one narrow peak',40,OURS,1)
    t=cue(1,'Two trained'); q=ez(t,1.4)
    line([(X(-6),y1+70),(X(-2),y1+70),(X(-.52),y0-6),(X(0),y0-6)],BL,9,q); label(X(-2)+60,y1+60,'trained models',t+.5,'blue',40,'l')
    u=cue(1,'starts right'); 
    with al(ez(u)): 
        v=lin(u+.4,1.8); dot(X(-6)+40+v*(X(-4)-X(-6)-30),y1 if v<.45 else lerp(y1,y0-20,min(1,(v-.45)/.5)),18,YL)
    label(X(-6)+40,y1+250,'training',u,'yellow',38,'l'); label(X(-6)+40,y1+296,'moves away',u,'yellow',38,'l')
    note('Redrawn from Figures 7 and 8. The blue line is schematic: HRM and TRM keep their accuracy up to 1% and solve none at 30%.')
def s17(b):
    R=[('30',30,'111+'),('100',52,''),('1,024',110,''),('10,000',215,''),('100,000',400,'')]; x=90; 
    P_=['about 110','363–407','up to 4,400','18,167','119,395']; T=[.1,.7,cue(0,'But a')-.2,cue(0,'more rounds')+.6,cue(1,'100,000')]
    for i,(n,w,_) in enumerate(R):
        xs=[120,300,480,700,1040][i]; t=T[i]
        with al(ez(t)):
            Y=640-w
            if i<2: big(xs,Y,w/30,290*lin(t+.2,1.5))
            else: box(xs,Y,w,w,VIS,PATH,3,3); RR=random.Random(i); p=[(xs+w*.06,Y+w*.94)]; 
            if i>=2:
                for s in range(50): p.append((min(p[-1][0]+w*RR.choice([0,.02,.02,.03]),xs+w*.94),max(p[-1][1]-w*RR.choice([0,.02,.02,.03]),Y+w*.06)))
                line(p,PATH,max(3,w/90),lin(t+.3,1.8)); dot(p[0][0],p[0][1],max(4,w/45),START)
            text(xs+w/2,690,n,34,INK,1,an='c'); text(xs+w/2,732,P_[i],26,MUT,2,an='c')
    label(90,785,'top: cells per side  ·  below: steps in the shortest path',.6,'gray',28,'l')
    with al(ez(cue(0,'45 by'))): box(100,560,115,95,None,YL,4,8) 
    label(100,535,'checked up to 45',cue(0,'45 by'),'yellow',30,'l')
    bx(1500,240,330,150,'same block','orange',38,'more rounds',cue(0,'more rounds')); path([(1665,398),(1665,450),(1560,450),(1560,398)],cue(0,'more rounds')+.2,PATH,6)
    bx(1500,520,330,150,'10 billion cells','orange',38,None,cue(1,'10 billion'))
    for i,(n,w) in enumerate((('HRM','Three trained'),('TRM','solved none'),('EBR','60 by 60'))): bx(90+i*300,808,280,86,n+':  0%','blue',36,None,cue(2,w))
    label(1010,863,'on mazes from 60 to 512 cells per side',cue(2,'60 by 60')+.6,'blue',34,'l',820)
    note('The large mazes are drawn as sketches. Table 6 and Section 5 of the paper.') if False else None
def s18(b):
    n=int(14+12*lin(.2,2.5)); small(90,205,66,min(26,n) if kit.G.T>.2 else 14)
    with al(ez(cue(0,'every round'))):
        for i in range(3): small(640+i*160,300,20,26); text(710+i*160,480,['2 ×','3 ×','4 ×'][i]+' rounds',28,MUT,2,an='c'); 
    label(870,560,'exactly the same state',cue(0,'exactly'),'green',42,w=560)
    x0,x1,y0,y1=1210,1800,600,250
    with al(ez(b[1]-.1)): line([(x0,y1),(x0,y0),(x1,y0)],LINE,3); text((x0+x1)/2,y0+44,'rounds',30,MUT,2,an='c'); text(x0,y1-20,'mazes solved',28,MUT,2)
    line([(x0,y0-20),(x0+150,y1),(x1,y1)],PATH,8,ez(b[1],1.4)); label(1810,y1-20,'written',b[1]+.6,OURS,34,'r')
    t=cue(1,'One older'); curve([(x0+i*29.5,y0-(y0-y1-30)*(math.sin(min(1,i/6)*math.pi/2) if i<=6 else max(.12,1-((i-6)/14)**1.1*.88))) for i in range(21)],BL,t,3,7); label(1490,550,'an older trained model',t+1,'blue',32,'c',500)
    label(960,800,'finds the answer, and keeps it',cue(0,'complete')+.3,OURS,46)
    note('Right: a sketch after Figure 11. The older model is DeepThinking, on 13 × 13 mazes.')
def s19(b):
    R=[('asked directly',26,PU,cue(0,'26%')),('told how to search',48,PU,cue(0,'48%')),('best version',50,PU,cue(0,'50%')),('written transformer',100,PATH,cue(0,'50%')+1.0)]
    label(90,245,'test mazes solved',.1,'gray',32,'l')
    with until(cue(0,'told how')): person(1650,360,60,.2,'purple'); pages(1050,560,700,130,5,cue(0,'just solve'),.5)
    for i,(n,v,c,t) in enumerate(R):
        y=265+i*92
        with al(ez([.1,cue(0,'told how'),cue(0,'The best'),cue(0,'50%')+.8][i])): text(90,y+52,n,36,INK,1)
        with al(ez(t)): box(520,y+4,1000*v/100*ez(t,.8),70,c,None,0,6); text(520+10*v+20,y+54,f'{v}%',44,INK,1)
    t=cue(1,'first wrong')
    with al(ez(b[1]+.2)): text(90,700,'one path, step by step',34,INK,1)
    for i in range(24):
        k=i<8
        with al(ez((b[1]+.4 if k else t)+(i%8)*.12 if k else t+(i-8)*.08,.2)): dot(115+i*73,770,24,GN if k else RD)
    label(115+8*73,850,'↑ first wrong step, a third of the way',t+.3,'red',36,'l')
    note('Claude Opus 5.5 answering in text, on 50 test mazes.')
def s20(b):
    # sudoku
    x=90
    with al(ez(.1)): box(90,215,550,640,NEU,PATH,3,16); text(365,275,'Sudoku',42,OURS,1,an='c')
    R=random.Random(5)
    for i in range(9):
        for j in range(9):
            X,Y=160+j*46,310+i*46
            with al(ez(.2)): box(X,Y,42,42,OPEN,LINE,1,3)
            if R.random()<.42 and (i,j)!=(4,4):
                with al(ez(.4+R.random()*3.8)): text(X+21,Y+32,str((i*3+i//3+j)%9+1),28,MUT,1,an='c')
    g=cue(0,'guess'); X,Y=160+4*46,310+4*46
    with al(ez(g)*(1-ez(cue(0,'goes back')+.3))): box(X,Y,42,42,YL,None,0,4); text(X+21,Y+32,'5',28,BG,1,an='c')
    with al(ez(cue(0,'goes back')+.5)): box(X,Y,42,42,GN,None,0,4); text(X+21,Y+32,'9',28,BG,1,an='c')
    label(365,800,'guess, go back if wrong',g,sz=34,w=500)
    # hanoi
    t=b[1]
    with al(ez(t-.1)): box(685,215,550,640,NEU,PATH,3,16); text(960,275,'Tower of Hanoi',42,OURS,1,an='c'); line([(720,640),(1200,640)],GRB,8); [line([(800+k*160,640),(800+k*160,360)],GRB,8) for k in range(3)]
    q=lin(t+.4,6); st=int(q*31); pegs=[0]*5
    for m in range(1,st+1):
        d=(m&-m).bit_length()-1; pegs[d]=(pegs[d]+(2 if d%2==0 else 1))%3
    hh=[0,0,0]
    if st>=0:
        for d in range(4,-1,-1):
            k=pegs[d]; w=50+d*22
            with al(ez(t)): box(800+k*160-w/2,612-hh[k]*34,w,30,[TX['orange'],PATH,YL,TX['pink'],PU][d],None,0,8)
            hh[k]+=1
    label(960,730,'checked: 6 disks',cue(1,'6 disks'),'yellow',36); label(960,790,'solves: up to 20',cue(1,'20'),'green',36)
    # graph
    u=b[2]
    with al(ez(u-.1)): box(1280,215,550,640,NEU,PATH,3,16); text(1555,275,'Graph puzzles',42,OURS,1,an='c')
    N=[(1360,400),(1470,340),(1480,500),(1600,420),(1640,560),(1750,360),(1740,500),(1390,590)]; E_=[(0,1),(0,2),(1,3),(2,3),(3,5),(3,6),(2,4),(2,7),(4,6)]
    for i,(a,c) in enumerate(E_): line([N[a],N[c]],GRB,4,ez(u+i*.12,.3))
    for i,p in enumerate(N):
        with al(ez(u+i*.1)): dot(*p,22,VIS)
    for i,k in enumerate((0,1,3,6)):
        with al(ez(u+1.6+i*.5)): dot(*N[k],24,PATH)
    label(1555,730,'up to a million tokens',cue(2,'a million'),sz=34,w=500); label(1555,790,'all correct',cue(2,'100%'),'green',36)
def s21(b):
    with al(ez(.1)): box(90,230,520,520,WR[0],WR[1],4,18)
    R=random.Random(3); q=lin(.3,3.6)
    for i in range(6):
        for j in range(6):
            if q*36>i*6+j: text(90+(j+.5)*86,230+(i+.68)*86,R.choice(['0','0','−8','2','1','0','−2']),34,INK,1,an='c')
    label(350,810,'only the weights',cue(0,'only the'),OURS,40); label(350,870,'nobody says what they do',cue(0,'without being'),sz=34)
    for i,n in enumerate(('Claude Opus 5.5','GPT-6.2 Sol','Gemini 4 Carbon')):
        y=330+i*170; t=cue(0,'Three')+i*.4; arrow((625,490),(735,y+20),t); person(800,y,34,t,'purple'); label(880,y+30,n,t,'purple',36,'l',330)
        u=cue(1,'all 11')+i*.35
        for k in range(11):
            with al(ez(u+k*.05,.2)): box(1220+k*38,y-10,32,46,GN,None,0,5)
        label(1660,y+30,'11 of 11',u+.5,'green',38,'l',200)
    label(1040,250,'what does it do?',cue(0,'told what'),'yellow',38,w=360)
    for i in range(3): label(880,403+i*170,'✓ found the algorithm',cue(1,'full algorithm')+i*.3,'green',30,'l',330)
    label(1430,250,'questions answered',cue(1,'questions'),sz=34); label(1430,830,'random weights: 0 of 11',cue(1,'random'),'gray',38); note('The numbers in the box are only an example.')
def s22(b):
    t=cue(0,'Set those'); 
    label(330,250,'before',.1,sz=40); small(105,280,68,26)
    for i in range(6):
        X=690+(i%3)*180; Y=330+(i//3)*150
        with al(ez(cue(0,'six times')+i*.15)*(1-ez(t+i*.12,.3))): box(X,Y,160,120,P['gray'][0],P['gray'][1],3,12); text(X+80,Y+78,'−8',52,INK,1,an='c')
        with al(ez(t+i*.12+.2)): box(X,Y,160,120,WR[0],WR[1],4,12); text(X+80,Y+78,'0',52,INK,1,an='c')
    label(950,280,'the wall numbers',cue(0,'minus 8'),sz=38); label(950,690,'6 weights changed',t+.5,OURS,40)
    u=cue(0,'and the path'); label(1590,250,'after',u-.2,sz=40)
    if ez(u-.2)>0 and not kit.G.probe:
        with al(ez(u-.2)):
            R=SM['rows']
            for i in range(7):
                for j in range(7):
                    k=i*7+j; X,Y=1352+j*68,280+i*68; ch=R[i][j]; box(X+2,Y+2,64,64,WALL if ch=='#' else VIS,None,0,6)
                    if ch in 'SG': dot(X+34,Y+34,17,START if ch=='S' else GOAL)
    q=int(14*lin(u,1.8))
    if not kit.G.probe:
        for k in range(49):
            p=ED['path'][k]; mx=min(x for x in ED['path'] if x>=0)
            if p>=0 and p-13<=q and SM['rows'][k//7][k%7] not in 'SG' and ED['out'][k//7][k%7]=='o':
                X,Y=1352+k%7*68,280+k//7*68; w=SM['rows'][k//7][k%7]=='#'; box(X+2,Y+2,64,64,PATH,RD if w else None,5,6)
    label(1590,820,'through the walls',u+1.2,'red',38)
    note('Made by setting the six wall weights of the authors’ maze transformer to zero.')
def s23(b):
    n=86; c=22; imp=set(random.Random(1).sample(range(n),62)); f1=set(random.Random(2).sample(sorted(imp),8))
    def g(x,y,lit,t,col,un):
        q=lin(t,un or 1.2)
        for i in range(n):
            X,Y=x+(i%c)*35,y+(i//c)*50
            with al(ez(.1 if un else t-.2)): box(X,Y,30,42,col if i in lit and q*n>i else P['gray'][0],None if i in lit else LINE,2,5)
    label(90,255,'neurons that matter: 62 of 86',cue(0,'right answer'),OURS,38,'l'); g(90,280,imp,cue(0,'look for'),PATH,5)
    label(1000,250,'known, because someone wrote them',cue(0,'known'),sz=36,an='l') ; label(1000,330,'so tools can be tested',cue(0,'tested'),sz=36,an='l')
    t=cue(1,'One common'); label(90,560,'common tool: finds 13%',t,'red',38,'l'); g(90,590,f1,t+.3,RD,0); label(90,850,'tiny change → no effect → score zero',cue(1,'tiny'),'gray',32,'l')
    u=cue(1,'Another'); label(1000,560,'other tool: finds all',u,'green',38,'l'); g(1000,590,imp,u+.3,GN,0); label(1000,850,'turns each neuron down, all the way',u+.8,'gray',32,'l')
    note('Attribution patching (12.9%) and integrated gradients. Which squares are lit is only an illustration.')
def s24(b):
    L=[('Needs a known algorithm','Not for open tasks, such as writing text.',.1,cue(0,'needs a'),'yellow'),('Works up to a certain size','For example, 20 disks for the Tower of Hanoi.',cue(1,'certain')-.6,cue(1,'certain')+.4,'orange'),('Some depend on the exact wording','The ones that read text only know one format.',cue(1,'some depend'),cue(1,'wording'),'pink'),('One author','A single language model wrote all of them, and it may know these tasks.',cue(1,'all of them'),cue(1,'single'),'purple')]
    for i,(h,t,a,c,k) in enumerate(L):
        y=215+i*168
        with al(ez(a)): box(90,y,1740,150,NEU,LINE,2,10); box(90,y,12,150,P[k][1],None,0,4); text(136,y+64,h,38,TX[k],1)
        with al(ez(c)): text(136,y+114,t,31,INK)
    label(1640,300,'✗ open tasks',cue(0,"doesn't fit"),'red',34,w=300)
def s25(b):
    r=lin(.3,b[1]+1); small(90,215,84,int(26*r))
    bx(800,230,400,150,'one small step','orange',42,None,cue(0,'one small')); path([(1000,388),(1000,450),(850,450),(850,388)],cue(0,'loop'),PATH,7); arrow((1215,305),(1315,305),cue(0,'fits')); bx(1330,230,500,150,'a tiny transformer','orange',42,'that solves the task',cue(0,'fits'))
    bx(800,520,1030,140,'training didn’t find it','blue',44,None,cue(1,'training')); label(1315,745,'finding the right weights, not size',cue(1,'finding'),OURS,44,w=1030)
    label(1315,850,'arxiv.org/abs/2612.41432',cue(1,'finding')+1,TEAL,36)
