import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/wsp')
from mz import *
CH=['1 Introduction','2 Method','2.3 The maze','3 Results','4 Training','5 Larger inputs','6–7 More tasks','8 Reading weights','10 Limits']
kit.SEC={0:'#DDE1E8',1:TX['orange'],2:TX['orange'],3:TX['orange'],4:TX['blue'],5:TX['orange'],6:TX['purple'],7:TX['green'],8:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Knowing isn’t doing'),'s02':(0,'Section 1','Write one step, then loop it'),'s03':(0,'Section 1','Two questions'),'s04':(1,'Section 2.1','The looped transformer'),'s06':(1,'Section 2.1','Trick 1: exact lookup'),'s07':(1,'Section 2.1','Trick 2: snapping'),'s08':(1,'Section 2.2','How the weights get written'),'s09':(2,'Section 2.3','What each cell remembers'),'s10':(2,'Section 2.3','A wave from the goal'),'s11':(2,'Appendix B.2','When does a cell join?'),'s12':(2,'Section 2.3','Arrows, then the path'),'s13':(2,'Section 2.3','On a larger maze'),'s14':(3,'Section 3','A tiny solution exists'),'s15':(4,'Section 4','Can training find it?'),'s16':(4,'Section 4','A very narrow peak'),'s17':(5,'Section 5','Bigger mazes, more rounds'),'s19':(6,'Section 6','Why not just solve it in text?'),'s20':(6,'Section 7','Beyond mazes'),'s21':(7,'Section 8','Reading the weights'),'s22':(7,'Section 8','Editing the weights'),'s24':(8,'Section 10','What it can’t do'),'s25':(8,'Section 10','In short')}
FIG={'s02':'Drawn from Figure 5','s04':'Drawn from Figure 5','s06':'Drawn from Appendix B.1','s07':'Drawn from Figure 2','s08':'Drawn from Figure 3','s09':'Drawn from Figure 4','s10':'Drawn from Figure 5','s11':'Drawn from Equation 6','s12':'Drawn from Figure 5','s14':'Figure 1, Table 5','s15':'Drawn from Figure 6','s16':'After Figures 7 and 8','s17':'Drawn from Figure 9','s19':'Table 2','s20':'Figures 12 and 13','s21':'Table 3','s22':'Drawn from Figure 14'}
def s00(b):
    title_slide(b[0],['Looped Weight-Space','Programming'],['LLM-Written Transformers for','Long Algorithmic Reasoning'],'Elsayed, Heakl, Shaker, Khan, Khan','December 2026',[('Paper','arxiv.org/abs/2612.41432'),('Code','github.com/mbzuai-oryx/LoopedWSP')])
    maze(F14,1190,200,37,99)
def s01(b):
    person(280,400,80,.1,'purple'); label(280,650,'language model',.2,'purple',40,w=400)
    e=cue(0,'explain'); page(520,250,300,310,e,'green',5); label(670,650,'explains it ✓',e+.4,'green',40,w=400)
    t=cue(0,'But when'); X,Y,c=1100,200,40
    with al(ez(.4)): maze(F14,X,Y,c,0,wave=False)
    w=walk(F14,X,Y,c,[(15,12),(15,5),(15,3),(13,3),(13,1)]); q=lin(t,3); line(w,PU,11,q); 
    dot(*w[0],17,START); g=cue(0,'gets lost'); x,y=w[-1]
    with al(ez(g)): line([(x-20,y-20),(x+20,y+20)],RD,10); line([(x+20,y-20),(x-20,y+20)],RD,10)
    label(280,760,'does it in text ✗',g+.2,'red',40,w=420)
    u=b[1]
    for i in range(10):
        bad=i>=3
        with al(ez(u+.1+i*.2,.2)): box(500+i*56,735,50,50,P['red' if bad else 'green'][0],P['red' if bad else 'green'][1],3,8); 
        line(([(514+i*56,749),(536+i*56,771)] if bad else [(513+i*56,761),(521+i*56,770),(538+i*56,750)]),TX['red' if bad else 'green'],5,ez(u+.1+i*.2,.2)); bad and line([(536+i*56,749),(514+i*56,771)],TX['red'],5,ez(u+.1+i*.2,.2))
    label(778,850,'one wrong step ruins the rest',cue(1,'ruins'),sz=36,w=640)
    note('The maze is from Figure 14 of the paper. The wrong way is only an example.')
def s02(b):
    with al(ez(.1)): box(90,205,400,460,NEU,BL,3,18); text(290,262,'the maze',40,TX['blue'],1,an='c'); maze(F5,130,300,64,0,wave=False)
    n=cue(0,"doesn't solve"); line([(464,186),(512,234)],RD,11,ez(n,.3)); line([(512,186),(464,234)],RD,11,ez(n+.15,.3))
    u=cue(0,'It writes'); person(640,370,56,cue(0,'The language'),'purple'); label(640,545,'language model',cue(0,'The language'),'purple',32,w=290); arrow((560,610),(735,610),u,TX['purple'],8); label(640,660,'writes',u,'purple',36)
    with al(ez(u+.2)): box(800,205,1030,300,NEU,PATH,4,18); text(1315,262,'a small transformer',40,OURS,1,an='c')
    bx(850,300,420,130,'read neighbors','blue',42,None,cue(1,'read your')); arrow((1280,365),(1350,365),cue(1,'then')); bx(1360,300,420,130,'update the cell','green',42,None,cue(1,'then'))
    w=b[2]; path([(1570,436),(1570,472),(1060,472),(1060,438)],w+.2,PATH,7)
    for i,k in enumerate((0,1,2,4,8)):
        with al(ez(w+.3+i*.7)): maze(F5,800+i*210,560,37,k,True); text(892+i*210,790,('start','1 round','2','4','8')[i],34,INK,1,an='c')
    L=[(1570,440),(1570,472),(1060,472),(1060,440)]; runs(L,w+1.4,1.3); runs([(560,610),(735,610)],u+.7,.9,3,.4,TX['purple'])
    label(1315,870,'written directly, no training',cue(2,'without'),'green',42)
def s03(b):
    two(('1  Is there a solution?','orange',.1),('2  Does training find it?','blue',cue(0,'And would')-.1))
    t=cue(0,'Can such')
    with al(ez(.3)): maze(F5,340,340,70,int(9*lin(t+.4,3)),True)
    label(515,780,'a small transformer, hard puzzles',t+1,sz=36)
    u=cue(0,'And would')
    with al(ez(u)): line([(1030,700),(1780,700)],MUT,5); line([(1486,700),(1497,390),(1503,390),(1514,700)],PATH,6); dot(1500,382,14,PATH)
    q=lin(u+.3,max(2,cue(0,'First')+1.4-u)); 
    with al(ez(u+.2)): dot(1080+q*330,682-70*abs(math.cos(q*14))*(1-q),17,BL)
    label(1405,780,'a ball looks for the solution',u+.8,'blue',36,w=760); note('The picture on the right is a sketch.')
def s04(b):
    X,Y,c=90,290,74
    with al(ez(.1)): maze(F5,X,Y,c,2,True)
    t=cue(0,'its own list'); K=[(0,2),(2,1),(4,2)]
    for i,k in enumerate(K):
        cell(F5,X,Y,c,k,'#FFFFFF',t+i*.3,5); y=300+i*130
        with al(ez(t+.1+i*.3)):
            for j in range(9): box(545+j*31,y,27,72,P['gray' if j<3 else 'orange' if j<6 else 'blue'][0],P['gray' if j<3 else 'orange' if j<6 else 'blue'][1],2,4)
    label(684,740,'the cells’ notes',cue(0,'notes'),sz=38,w=360)
    o=cue(0,'One block')
    with al(ez(o)): box(910,250,480,480,NEU,PATH,4,20); text(1150,315,'one block',42,OURS,1,an='c')
    arrow((835,490),(898,490),o)
    bx(950,350,400,130,'attention','blue',44,'reads other cells',cue(1,'attention')); m=cue(1,'Then a'); arrow((1150,486),(1150,540),m); bx(950,550,400,130,'MLP','green',44,'updates the cell',m); runs([(1150,460),(1150,570)],m+.9,.9,2,.5)
    v=cue(1,'runs again'); path([(1150,736),(1150,810),(872,810),(872,215),(1150,215),(1150,246)],v,PATH,8); label(1175,822,'again and again',v+.4,OURS,42,'l',400); L=[(1150,740),(1150,810),(872,810),(872,215),(1150,215),(1150,244)]; runs(L,v+1,1.8,9,.4); runs([(700,490),(1140,490)],o+.7,1.2,2,.5)
    w=b[2]; arrow((1396,490),(1465,490),w); bx(1475,410,355,160,'readout','gray',44,None,w)
    with al(ez(cue(2,'the answer'))): maze(F5,1555,600,40,8,wave=False)
    e=cue(2,'tiny errors'); label(300,860,'tiny errors add up?',e,'red',44,w=480)
def s06(b):
    X0,Y0=110,215
    for i in range(3):
        for j in range(3):
            X,Y=X0+j*205,Y0+i*205; me=(i,j)==(1,1); tg=(i,j)==(0,1); d=i**2+(j-1)**2; s=cue(1,'that neighbor') if tg else cue(1,'Every other')+.12*(i*3+j)
            with al(ez(.1+(i*3+j)*.12)): box(X,Y,190,190,P['orange' if me else 'gray'][0],INK if me else P['gray'][1],5 if me else 2,10)
            if tg:
                with al(ez(cue(0,'one neighbor'))): box(X,Y,190,190,P['blue'][0],BL,6,10)
            with al(ez(s)): text(X+95,Y+(172 if me else 116),'0' if tg else f'−{100*d}',60 if tg else 40,TX['blue'] if tg else MUT,1,an='c')
            if me: label(X+95,Y+104,'a head',cue(0,'called a head'),sz=38,w=180)
    arrow((X0+300,Y0+203),(X0+300,Y0+150),cue(0,'one neighbor')+.2,TX['blue'],10)
    [pulse([(X0+300,Y0+100),(X0+300,Y0+270)],q,q+1.1,TX['blue'],18) for q in (cue(2,'The neighbor')+.8,cue(2,'So the reading')+.2,cue(2,'So the reading')+1.6)]; z=cue(2,"Then comes")
    with al(ez(z)): box(X0+199,Y0+199,202,202,None,TX['yellow'],8,14)
    label(1330,260,'read one cell, and nothing else',cue(0,'nothing else'),'blue',46,w=980)
    label(1330,350,'far lower score everywhere else',cue(1,'far lower'),'gray',42,w=980)
    u=cue(2,'softmax'); arrow((745,520),(865,520),u,INK,7); label(805,480,'softmax',u,sz=34,w=200)
    for i,(n,v,s,w) in enumerate((('the neighbor',1,'≈ 100%',cue(2,'The neighbor')),('all others',.004,'≈ 0%',cue(2,'everything')))):
        Y=470+i*180
        with al(ez(w)): text(910,Y,n,42,INK,1); box(910,Y+24,max(6,660*v*ez(w,.9)),76,BL if i==0 else GRB,None,0,6); text(910+max(6,660*v)+22,Y+78,s,46,TX['blue'] if i==0 else MUT,1)
    note('Score = −100 × (squared distance to the target cell).')
    pulse([(300,905),(1620,905)],b[0]+2.0,b[0]+4.0,TX['yellow'],12)
def s07(b):
    x0,x1,y0,y1=220,1250,740,330; X=lambda z:x0+(z+2)/5*(x1-x0); Yv=lambda v:y0-v*(y0-y1)
    with al(ez(.1)):
        line([(x0,y0),(x1,y0)],LINE,3)
        for z in(-1,0,1,2): text(X(z),y0+46,str(z).replace('-','−'),30,MUT,1,an='c')
        text(x0-24,y0+10,'0',42,INK,1,an='r'); text(x0-24,y1+12,'1',42,INK,1,an='r'); text((x0+x1)/2,y0+104,'what comes in',36,MUT,2,an='c')
    line([(X(-2),Yv(0)),(X(0),Yv(0)),(X(1),Yv(1)),(X(3),Yv(1))],GN,9,ez(cue(0,'pushed'),1.4)); label(1570,250,'exactly 0 or 1',cue(0,'exactly'),'green',46,w=520)
    for z,v,w,n,k in((1.5,1,'yes','yes','at least 1.5'),(-.5,0,'a no','no','at most −0.5')):
        t=cue(1,w); q=.38*math.sin(6.3*lin(b[2]+.3,3.4)*2); yy=390 if v else 590
        with al(ez(t)): dot(X(z)+(X(1)-X(0))*q,Yv(v),22,PATH)
        label(1570,yy,n,t,OURS,56,w=520); label(1570,yy+56,k,t+.4,sz=36,w=520)
    label(735,250,'the input wobbles, the output stays',cue(2,'the output'),sz=40)
    note('Output = ReLU(z) − ReLU(z − 1), Equation 1 of the paper.')
def tag(x,y,n,t):
    with al(ez(t)): dot(x,y,26,INK); text(x,y+11,str(n),32,BG,1,an='c')
def s08(b):
    o=cue(0,'Claude'); r=cue(2,'more rounds'); m=cue(2,'The answer'); f=cue(2,'Only then'); g=cue(0,'It gets')
    with al(ez(g)): box(90,215,400,300,NEU,P['gray'][1],3,14)
    for i,s in enumerate(('task','design','rules')): label(150,300+i*78,'•  '+s,cue(0,('task','design','rules')[i]),sz=44,an='l')
    arrow((500,365),(570,365),g+.2)
    with al(ez(.1)): box(580,215,1250,300,P['orange'][0],PATH,4,14); text(1205,280,'Claude Opus 5.5',44,OURS,1,an='c')
    bx(630,325,330,110,'formulas','gray',42,None,cue(1,'code')); arrow((968,380),(1030,380),cue(1,'weight')-.2); bx(1040,325,330,110,'weights','orange',42,None,cue(1,'weight')); y=cue(1,'try'); arrow((1378,380),(1440,380),y); bx(1450,325,340,110,'practice','blue',42,None,y)
    path([(1620,442),(1620,482),(795,482),(795,442)],cue(1,'correct'),PATH,6)
    path([(1205,522),(1205,570),(580,570),(580,602)],m-.1)
    with al(ez(m)): box(90,610,980,250,NEU,P['gray'][1],3,14); text(130,665,'same answer after …',38,INK,1)
    for i,(s,n) in enumerate((('R rounds',1),('2 × R',2),('4 × R',4))):
        with al(ez(r+i*.5)): maze(F5,440+i*210,690,26,8,wave=False); text(505+i*210,848,s,28,INK,1,an='c')
    arrow((1080,735),(1200,735),f); bx(1210,610,620,250,'hidden test','green',52,'fixed script, run once',f)
    z=cue(2,'So what'); runs([(500,365),(570,365)],z-1.2,.8,1,0,TX['yellow'],14); runs([(1205,522),(1205,570),(580,570),(580,602)],z-.3,1.4,1,0,TX['yellow'],14); runs([(1080,735),(1200,735)],z+1.2,.9,1,0,TX['yellow'],14)
    for (x,yy),n,u in zip(((90,215),(580,215),(90,610),(1210,610)),range(1,5),(g,.1,m,f)): tag(x,yy,n,u)
def s09(b):
    X,Y,c=90,240,84
    with al(ez(.1)): maze(F5,X,Y,c,2,True); 
    cell(F5,X,Y,c,(3,2),'#FFFFFF',.3,7); label(300,725,'one cell',.4,sz=40)
    def cells(x,y,V,f,t,every=.1,w=84):
        for i,v in enumerate(V):
            with al(ez(t if not isinstance(t,list) else t[i],.3) if not every else ez((t if not isinstance(t,list) else t[i])+(i*every if not isinstance(t,list) else 0),.3)):
                box(x+i*w,y,w-8,w-8,P[f][0],P[f][1],3,8); m=(w-8)/2
                if v=='W': box(x+i*w+m-17,y+m-17,34,34,'#8A93A3',None,0,4)
                elif v in('S','G'): dot(x+i*w+m,y+m,17,START if v=='S' else GOAL)
                elif v=='P': box(x+i*w+10,y+10,w-28,w-28,PATH,None,0,5)
                elif v: text(x+i*w+m,y+m+13,v,36 if len(v)<3 else 26,INK,1,an='c')
    f=cue(0,'The first'); p=cue(0,'its place'); label(620,240,'what the cell is',f,'gray',42,'l',700); cells(620,270,['1','r','c','r²+c²','W','S','G'],'gray',[p,p+.15,p+.3,p+.45,cue(0,'a wall'),cue(0,'the start'),cue(0,'the goal')],.1,96)
    s=b[1]; d,e,h=cue(1,'a distance'),cue(1,'a direction'),cue(1,'whether'); label(620,460,'what the search has found',s,OURS,42,'l',800); cells(620,490,['0','1','2','↓','←','→','↑','P'],'orange',[d,d+.1,d+.2,e,e+.1,e+.2,e+.3,h],.1,96)
    t=b[2]; label(620,680,'a copy of the neighbors’ notes',t,'blue',42,'l',800); z=cue(2,'How do')
    with al(ez(z)): box(610,480,776,96,None,TX['yellow'],7,14)
    for i in range(4): cells(620+i*305,715,['']*5,'blue',t+.4+i*.4,.03,56)
    for k,n in (((2,2),0),((4,2),1),((3,1),2),((3,3),3)): cell(F5,X,Y,c,k,BL,t+.4+n*.4,7)
def s10(b):
    X,Y,c=90,215,128; w=cue(0,'In every')-.6; r=min(4,int(5*lin(w,b[1]-.4-w))); t=cue(2,'starts again'); num=(lambda d:d) if G_()<t else (lambda d:d%3); lin(t,.4)
    maze(F5,X,Y,c,r,num=num,path=False)
    label(1290,280,'a wave from the goal',.3,OURS,50); n=cue(0,'Each number'); 
    with until(t+.3): label(1290,370,'the number: steps to the goal',n,sz=44)
    k=cue(1,'which neighbor'); label(1290,500,'Which neighbor is closer?',k,'yellow',48)
    cell(F5,X,Y,c,(1,0),TX['yellow'],k-.3,9); label(1290,580,'Distances can get large.',cue(1,'distances'),sz=42)
    label(1290,640,'Each note holds only 0 or 1.',cue(1,'each note'),sz=42); label(1290,730,'count 0, 1, 2, start again',cue(2,'counts 0'),OURS,48)
    u,v=cue(2,'a closer'),cue(2,'a farther'); cell(F5,X,Y,c,(1,1),TX['green'],u,9); cell(F5,X,Y,c,(0,0),'#FFFFFF',v,9)
    bx(870,770,400,100,'closer: 2','green',48,None,u); bx(1310,770,400,100,'farther: 1','gray',48,None,v)
    z=cue(2,'But how'); [cell(F5,X,Y,c,q,TX['yellow'],z+i*.35,9,z+.5+i*.35) for i,q in enumerate(((2,2),(2,3),(1,3),(0,3),(0,4)))]
def s11(b):
    n,w,h=cue(0,'Visited'),cue(0,'Being'),cue(0,'a little')
    bx(150,210,560,105,'2 × visited neighbors','orange',42,None,n); label(765,283,'−',w,sz=60); bx(820,210,560,105,'8 if wall or visited','gray',42,None,w); label(1430,283,'−',h,sz=60); bx(1480,210,200,105,'½','blue',50,None,h)
    X,Y,c=90,370,98
    z=cue(2,'But a wave'); lin(z,2.4)
    with al(ez(.1)): maze(F5,X,Y,c,1 if G_()<z else min(4,2+int((G_()-z)/.8)),path=False)
    R=[((0,2),'a visited neighbor','2 − 0 − ½ = 1.5','yes → joins','green',b[1]),((0,0),'none yet','0 − 0 − ½ = −0.5','no → waits','gray',cue(1,'This one')),((3,3),'a wall','4 − 8 − ½ = −4.5','no, never','red',b[2])]
    for i,(k,nm,f,res,col,t) in enumerate(R):
        y=370+i*172; cell(F5,X,Y,c,k,TX[col],t,8,z-.2); label(660,y+40,nm,t+.2,col,40,'l',700); label(660,y+110,f,t+.6,INK,56,'l',620); label(1300,y+110,res,t+1.6,col,50,'l',520)
    note('Equation 6, for one of the three counters. The result is then snapped to 0 or 1.')
def s12(b):
    X,Y,c=90,215,128; r=4 if G_()>b[1]-.3 else int(4.99*lin(.2,b[1]-1)); s=cue(1,'the path'); r=int(4+4.99*lin(s,2.2)) if G_()>s else r
    maze(F5,X,Y,c,r,arrows=True)
    label(1290,330,'each arrow: one step closer',cue(0,'points'),sz=48); t=cue(1,'reaches'); cell(F5,X,Y,c,(4,4),TX['yellow'],t,8); label(1290,480,'the wave is at the start',t,'yellow',46); label(1290,600,'the path follows the arrows',s,OURS,50); L=walk(F5,X,Y,c,F5.path); runs(L,s+2.4,1.5,4,.3,INK,20)
    legend(840,780,[('start',START),('goal',GOAL),('visited',VIS),('path',PATH),('wall',WALL)],.4,34)
def s13(b):
    m=cue(0,'the path about'); w0=cue(0,'The wave')-.6; q=lin(w0,m-w0); p=lin(m,3); maze(F14,90,205,41,int(26.99*q) if G_()<m else int(26+26.99*p))
    label(860,310,'the wave: 26 rounds',cue(0,'The wave'),'yellow',50,'l'); label(860,520,'the path: 26 more',m,OURS,50,'l')
    for y,k,c,t in ((345,q,'yellow',w0),(555,p,'orange',m)):
        with al(ez(t-.1)): box(860,y,960,64,None,LINE,3,8)
        box(860,y,960*k,64,YL if c=='yellow' else PATH,None,0,8)
    legend(860,760,[('start',START),('goal',GOAL),('visited',VIS),('path',PATH)],.4,38)
    note('The maze of Figure 14. The rounds are drawn from the rules in Section 2.3.')
def s14(b):
    R=[('written','19,936 weights',100,'100%',PATH,cue(0,'solves every'),19936),('best trained model','1.8 million weights',99.8,'99.8%',BL,cue(0,'comes very'),1794240),('written, smaller','928 weights',100,'100%',PATH,cue(1,'and still'),928)]
    label(480,250,'test mazes solved',cue(0,'On a'),sz=40,an='l'); label(1180,250,'size of the model',cue(0,'comes very'),sz=40,an='l')
    H=[.1,cue(0,'The best'),cue(1,'A new session')]; W=[cue(0,'solves every')+.8,cue(0,'90 times'),cue(1,'fewer than')]
    for i,(n,s,v,vs,c,t,w) in enumerate(R):
        y=300+i*195; col=OURS if c==PATH else TX['blue']
        with al(ez(H[i])): text(90,y+66,n,38,col,1)
        with al(ez(t)): box(480,y+10,470*v/100*ez(t,.8),100,c,None,0,6); text(975,y+78,vs,48,INK,1)
        with al(ez(W[i])): box(1180,y+10,max(4,600*w/1794240*ez(W[i],1)),100,c,None,0,4); text(1180 if i==1 else 1210,y+(152 if i==1 else 76),s,38,INK,1)
    z=cue(1,'So a small')
    with al(ez(z)): box(1165,680,345,120,None,TX['yellow'],6,12)
    label(960,890,'would training find it?',cue(1,"But training"),'yellow',42)
    note('Maze-Hard: 1,000 test mazes of 30 × 30 cells. The best trained model is LDT.')
def s15(b):
    R=[('random start','',0,cue(0,"doesn't solve")),('where to look: given','a',45.4,cue(1,'almost half')),('all attention: given','ab',97.7,cue(1,'nearly all')),('all written','abc',100,cue(1,'nearly all')+1)]; S_=[.1,cue(1,'where to look'),cue(1,'If all'),cue(1,'nearly all')+.6]
    for i,(n,G,v,t) in enumerate(R):
        y=245+i*117
        with al(ez(S_[i])):
            text(90,y+60,n,36,INK,1)
            for j,(k,m) in enumerate((('a','look'),('b','copy'),('c','update'))): on=k in G; box(490+j*150,y+8,138,80,P['orange'][0] if on else P['blue'][0],PATH if on else BL,3,8)
        with al(ez(t)): box(970,y+8,max(6,640*v/100*ez(t,.8)),80,PATH if i==3 else BL,None,0,6); text(970+max(6,640*v/100)+20,y+66,f'{v}%',46,INK,1)
    with until(b[1]):
        h=cue(0,'to copy'); label(960,470,'one round of the written transformer',cue(0,'and train')-.2,OURS,42)
        with al(ez(cue(0,'and train'))): maze(F5,480,520,62,1); maze(F5,1130,520,62,2)
        arrow((820,675),(1100,675),cue(0,'and train')+.4,PATH,8); label(960,640,'copy this',h,'blue',42)
    for j,m in enumerate(('look','copy','update')): label(559+j*150,228,m,.2+j*.2,sz=36,w=150)
    legend(490,755,[('written',PATH),('trained',BL)],b[1]+.1,34); label(970,755,'test mazes solved',b[1]+.4,'gray',34,'l'); z=cue(2,'Why is')
    with al(ez(z)): box(482,246,302,460,None,TX['yellow'],7,12)
    bx(90,790,850,95,'learns: how to update','green',42,None,cue(2,'update')); bx(980,790,850,95,'misses: whom to read, what to copy','red',42,None,cue(2,"doesn't learn"))
def s16(b):
    y0=790; xs=960; a=cue(0,'one very thin'); m=cue(0,'Mix in'); f=cue(0,'falls'); w=cue(1,'Two trained')
    line([(90,y0),(1830,y0)],MUT,5,ez(.1,1)); line([(xs-14,y0),(xs-4,300),(xs+4,300),(xs+14,y0)],PATH,8,ez(a,1)); s=cue(0,'The written')
    label(xs-60,290,'written weights: 100%',s,OURS,42,'r',800); q=lin(f-.5,1.1); u=cue(1,'moves away'); p=lin(u-.3,1.4)
    with al(ez(s)*(1-ez(w-.2))): dot(xs+q*70,284+q*(y0-300),18,PATH)
    label(1110,600,'random numbers mixed in: 0.01%',m,'yellow',40,'l',720); label(1110,670,'score: 0%',f,'red',44,'l')
    curve([(100+i*16,y0-380*math.exp(-((i-25)/11)**4)) for i in range(51)],BL,w,1.6,8); label(500,370,'trained models',w+.6,'blue',42,w=600); label(500,620,'1,000 ×',cue(1,'a thousand'),'blue',64); label(500,685,'more is fine',cue(1,'a thousand')+.3,'blue',40)
    with al(ez(cue(1,'And training'))): dot(xs+p*70,284+p*(y0-300),20,YL)
    label(1110,340,'training starts here …',cue(1,'And training'),'yellow',40,'l',720); label(1110,400,'… and moves away',u,'yellow',40,'l',720)
    with al(ez(cue(2,'small target'))): kit.ctx.new_path() if not kit.G.probe else None; line([(xs+46*math.cos(k*.2),290+46*math.sin(k*.2)) for k in range(33)],TX['yellow'],6)
    label(xs,875,'a very small target',cue(2,'small target'),OURS,46); note('A sketch of the landscape. The shares come from Figures 7 and 8: the trained models hold up to 1%.')
def s17(b):
    N=[('30 × 30',70,'256'),('100 × 100',130,'768'),('512 × 512',230,'3,776'),('100,000 × 100,000',400,'238,791')]; XS=[150,370,620,960]; T=[.1,cue(0,'larger maze'),cue(0,'more rounds'),cue(1,'even solved')]
    for i,(n,w,r) in enumerate(N):
        X,Y=XS[i],670-w
        with al(ez(T[i])):
            box(X,Y,w,w,VIS,PATH,4,4); R=random.Random(4+i); p=[(X+w*.08,Y+w*.92)]
            for s in range(40): h=s%2; p.append((min(X+w*.92,p[-1][0]+(w*R.uniform(.02,.066) if h else 0)),max(Y+w*.08,p[-1][1]-(0 if h else w*R.uniform(.02,.066)))))
            p.append((p[-1][0],Y+w*.08)); p.append((X+w*.92,Y+w*.08)); line(p,PATH,max(4,w/70),lin(T[i]+.3,1.6)); dot(*p[0],max(7,w/40),START); dot(*p[-1],max(7,w/40),GOAL)
            text(X+w/2,722,n,34,INK,1,an='c')
        with al(ez(max(T[i],cue(0,'more rounds'))+.3)): text(X+w/2,770,r,34,OURS,1,an='c')
    label(1420,770,'rounds',cue(0,'more rounds')+.3,OURS,34,'l')
    e=cue(0,'The block'); bx(1450,330,380,150,'same block','orange',46,None,e); L=[(1640,486),(1640,560),(1500,560),(1500,488)]; path(L,e+.4,PATH,8); z=cue(2,'But if')
    runs(L,z-.6,.9,5,.4)
    label(1160,245,'ten billion cells',cue(1,'ten billion'),'yellow',46)
    t=cue(2,'Three'); label(130,860,'three trained models:',t,'blue',42,'l')
    for i in range(3): bx(610+i*170,808,150,80,'0%','blue',48,None,cue(2,'solved none')+i*.3)
    label(1140,860,'60 × 60 to 512 × 512',cue(2,'twice the size'),'blue',42,'l',690)
    note('The mazes are sketches, not to scale. The trained models: HRM, TRM and EBR.')
def s19(b):
    R=[('asked directly',26,PU,cue(0,'a quarter')),('told how to search',48,PU,cue(0,'about half')),('best version',50,PU,cue(0,'close to')),('written transformer',100,PATH,cue(0,'close to')+1.6)]; H=[.1,cue(0,'told how'),cue(0,'close to')-.3,cue(0,'close to')+1.2]
    label(560,240,'test mazes solved',.2,'gray',36,'l')
    for i,(n,v,c,t) in enumerate(R):
        y=262+i*98
        with al(ez(H[i])): text(90,y+58,n,40,INK,1)
        with al(ez(t)): box(560,y+4,1000*v/100*ez(t,.8),78,c,None,0,6); text(560+10*v+20,y+62,f'{v}%',48,INK,1)
    t=cue(1,'The first one'); k0=cue(1,'So it knows'); 
    for i in range(24):
        k=i<8
        with al(ez(k0+.3+i*.2 if k else t+(i-8)*.13,.2)): dot(115+i*73,745,25,GN if k else RD)
    label(115,830,'one path, step by step',k0,sz=40,an='l'); label(115+8*73,830,'first mistake',t+.3,'red',42,'l'); z=cue(1,"And it isn't"); pulse([(560,600),(1560,600)],z-.2,z+1.6,INK,15)
    note('Claude Opus 5.5 answering in text, on 50 test mazes. The row of steps is a sketch.')
def s20(b):
    N=[(90,'Sudoku',cue(0,'For hard')-.2),(685,'Tower of Hanoi',b[1]-.1),(1280,'Graph puzzle',b[2]-.1)]
    for x,n,t in N:
        with al(ez(t) if x>90 else ez(.1)): box(x,215,550,650,NEU,PATH,3,16); text(x+275,280,n,46,OURS,1,an='c')
    R=random.Random(5)
    for i in range(9):
        for j in range(9):
            X,Y=151+j*48,315+i*48
            with al(ez(.2)): box(X,Y,44,44,OPEN,LINE,1,3)
            if R.random()<.23 and (i,j)!=(4,4):
                with al(ez(.4+R.random()*5)): text(X+22,Y+33,str((i*3+i//3+j)%9+1),30,MUT,1,an='c')
    g,k=cue(0,'guesses'),cue(0,'goes back'); X,Y=151+4*48,315+4*48
    with al(ez(g)*(1-ez(k+.4))): box(X,Y,44,44,YL,None,0,4); text(X+22,Y+33,'5',32,BG,1,an='c')
    with al(ez(k+.7)): box(X,Y,44,44,GN,None,0,4); text(X+22,Y+33,'9',32,BG,1,an='c')
    label(365,825,'guess, or go back',g,sz=40,w=500)
    t=b[1]
    with al(ez(t)): line([(720,680),(1200,680)],GRB,8); [line([(800+q*160,680),(800+q*160,390)],GRB,8) for q in range(3)]
    st=int(lin(t+.6,6)*31); pegs=[0]*5
    for m in range(1,st+1): d=(m&-m).bit_length()-1; pegs[d]=(pegs[d]+(2 if d%2==0 else 1))%3
    hh=[0]*3
    for d in range(4,-1,-1):
        q=pegs[d]; w=50+d*22
        with al(ez(t)): box(800+q*160-w/2,648-hh[q]*38,w,34,[TX['orange'],PATH,YL,TX['pink'],PU][d],None,0,8)
        hh[q]+=1
    label(960,765,'checked: 6 disks',cue(1,'a few disks'),'yellow',40,w=500); label(960,825,'works: 20 disks',cue(1,'many more'),'green',40,w=500)
    u=b[2]; N=[(1360,430),(1470,370),(1480,530),(1600,450),(1640,590),(1750,390),(1740,530),(1390,620)]; E_=[(0,1),(0,2),(1,3),(2,3),(3,5),(3,6),(2,4),(2,7),(4,6)]
    for i,(a,c) in enumerate(E_): line([N[a],N[c]],GRB,5,ez(u+i*.12,.3))
    for i,p in enumerate(N):
        with al(ez(u+i*.1)): dot(*p,24,VIS)
    for i,q in enumerate((0,1,3,6)):
        with al(ez(u+1.6+i*.5)): dot(*N[q],27,PATH)
    L=[N[k] for k in (0,1,3,6)]; runs(L,u+3.6,1.7,5,.3)
    label(1555,765,'very long texts',cue(2,'very long'),sz=40,w=500); label(1555,825,'all correct',cue(2,'very long')+.8,'green',40,w=500)
    note('Example pictures. Graph: prompts of up to a million tokens.')
def s21(b):
    R=random.Random(3); q=lin(.1,5)
    with al(ez(.05)): box(90,230,520,520,P['orange'][0],PATH,4,18)
    V=['0','2','−8','1','0','−2','0','−8','2']
    for i in range(9):
        if q*9>i: text(90+(i%3+.5)*173,230+(i//3+.6)*173,V[i],64,INK,1,an='c')
    z=cue(1,'can you')
    for i in (2,7):
        with al(ez(z+(.3 if i>2 else 0))): box(90+(i%3)*173+22,230+(i//3)*173+22,130,130,None,TX['yellow'],6,12)
    for i in range(3): runs([(625,490),(735,315+i*165)],cue(0,'a note')+.5+i*.3,.9,3,.7,TX['yellow'])
    label(350,830,'only the weights',cue(0,'only the'),OURS,46)
    m=cue(0,'about mazes'); w=cue(1,'worked out')
    for i,n in enumerate(('Claude Opus 5.5','GPT-6.2 Sol','Gemini 4 Carbon')):
        y=300+i*165; t=cue(0,'Three')+i*.4; arrow((625,490),(735,y+15),t); person(810,y,38,t,'purple'); label(890,y+30,n,t,'purple',40,'l',380)
        with al(ez(w+i*.4)): maze(F5,1370,y-55,25,8)
        label(1530,y+30,'11 of 11 ✓',w+.4+i*.4,'green',42,'l',300)
    label(1380,830,'random weights: 0 of 11',cue(1,'random'),'gray',46); note('The numbers in the box are only an example. The models had to answer 11 questions about the design.')
def s22(b):
    s,t,g=cue(0,'six weights'),cue(0,'Take them'),cue(0,'and the path'); c=35
    label(396,240,'as written',.1,OURS,44)
    with al(ez(.2)): maze(F14,90,270,c,99,wave=False)
    label(960,330,'six weights',s,sz=44,w=440)
    for i in range(6):
        X=775+(i%3)*126; Y=380+(i//3)*150
        with al(ez(s+i*.15)*(1-ez(t+i*.12,.3))): box(X,Y,116,120,P['gray'][0],P['gray'][1],3,12); text(X+58,Y+78,'−8',52,INK,1,an='c')
        with al(ez(t+i*.12+.2)): box(X,Y,116,120,P['orange'][0],PATH,4,12); text(X+58,Y+78,'0',52,INK,1,an='c')
    label(960,740,'taken out',t+.8,OURS,42,w=400)
    label(1524,240,'without them',g-.3,OURS,44)
    with al(ez(g-.3)): maze(F14W,1218,270,c,int(24+26*lin(g,2.4)),wave=False,cross=True)
    x=cue(0,'the walls'); label(1515,905,'through two walls',x,'yellow',38); L=walk(F14W,1218,270,c,F14W.path); runs(L,x+.5,1.7,3,.3,INK,13)
def s24(b):
    L=[('Needs a method people already know','no open tasks, such as writing',.1,cue(0,"doesn't fit"),'yellow'),('Has a size limit','for example, 20 disks',cue(1,'Each'),cue(1,'size'),'orange'),('Some depend on the exact wording','the ones that read text',cue(1,'Some'),cue(1,'exact'),'pink'),('One author','a single language model',cue(1,'And a'),cue(1,'wrote them'),'purple')]
    for i,(h,t,a,c,k) in enumerate(L):
        y=215+i*170
        with al(ez(a)): box(90,y,1740,150,NEU,LINE,2,10); box(90,y,12,150,P[k][1],None,0,4); text(136,y+64,h,44,TX[k],1)
        with al(ez(c)): text(136,y+118,t,36,INK)
def s25(b):
    r=int(8.99*lin(.3,b[1]-1)); maze(F5,90,240,116,r,True)
    bx(780,240,450,140,'one small step','orange',46,None,cue(0,'one small')); path([(1005,388),(1005,440),(850,440),(850,388)],cue(0,'the loop'),PATH,8); f=cue(0,'fits'); arrow((1240,310),(1325,310),f); bx(1335,240,495,140,'a tiny transformer','orange',46,None,f)
    bx(780,480,1050,120,'training didn’t find it','blue',46,None,cue(0,'training')); label(1305,680,'the limit: finding the right weights',cue(1,'finding'),OURS,50,w=1050)
    p=cue(1,'And a model'); person(850,790,34,p,'purple'); arrow((930,790),(1030,790),cue(1,'can still'),TX['purple'],7)
    with al(ez(cue(1,'can still'))): maze(F5,1050,725,28,8,wave=False)
    label(1240,775,'Read the paper',p+.5,TEAL,40,'l'); label(1240,830,'arxiv.org/abs/2612.41432',p+.7,sz=38,an='l')
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s07': [(168, 874, 886, 0, 0, 1.0)], 's16': [(348, 905, 1417, 0, 2, 2.7)], 's22': [(90, 888, 596, 0, 0, 1.3)], 's24': [(90, 387, 1740, 0, 0, 4.4)]}
moves(globals(),MOVE)
