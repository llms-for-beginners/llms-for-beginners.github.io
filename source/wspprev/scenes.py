import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/wspprev')
from mz import *
CH=['Problem','Write it','One step','The wave','Bigger','Training','In short']
kit.SEC={0:'#DDE1E8',1:TX['purple'],2:TX['orange'],3:TX['orange'],4:TX['orange'],5:TX['blue'],6:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'The problem','Knowing isn’t doing'),'s02':(1,'Idea 1','Write a tiny model instead'),'s03':(2,'Idea 2','One small step, repeated'),'s04':(3,'It works','A wave, then a path'),'s05':(4,'Idea 3','Bigger maze, same model'),'s06':(5,'The surprise','Training didn’t find it'),'s07':(6,'In short','What it needs, what it gives')}
FIG={}
LOST=[(15,12),(15,5),(15,3),(13,3),(13,1)]     # a wrong way that stays in the corridors and ends in a dead end
def lost(x,y,c,t,d,lw=11):
    w=walk(F14,x,y,c,LOST); line(w,PU,lw,lin(t,d)); dot(*w[0],c*.42,START); X,Y=w[-1]; r=c*.5
    with al(ez(t+d)): line([(X-r,Y-r),(X+r,Y+r)],RD,lw*.9); line([(X+r,Y-r),(X-r,Y+r)],RD,lw*.9)
def s00(b):
    title_slide(b[0],['Can one AI write','another AI by hand?'],['Looped Weight-Space Programming'],'Elsayed, Heakl, Shaker, Khan, Khan','December 2026',[('Paper','arxiv.org/abs/2612.41432'),('Code','github.com/mbzuai-oryx/LoopedWSP')])
    maze(F14,1200,200,36,99)
def s01(b):
    person(330,420,80,.1,'purple'); label(330,680,'AI chatbot',.2,'purple',40)
    page(560,250,330,300,cue(0,'explain'),'green',5); label(725,620,'explains it ✓',cue(0,'explain')+.4,'green',42)
    note('The maze is from Figure 14 of the paper. The wrong way is only an example.'); X,Y,c=1130,210,39; t=cue(0,'when they')
    with al(ez(.4)): maze(F14,X,Y,c,0,wave=False)
    g=cue(0,'get lost'); lost(X,Y,c,t,max(1,g+.2-t)); label(725,790,'gets lost doing it ✗',g+.2,'red',42)
    with al(ez(b[1]+.2)): box(X-10,Y-10,17*c+20,17*c+20,None,RD,6,12)
def s02(b):
    person(270,420,80,.1,'purple'); label(270,680,'AI',.2,'purple',44)
    t=cue(0,"Don't"); X,Y,c=1330,240,27
    with al(ez(.5)): maze(F14,X,Y,c,0,wave=False)
    label(1559,765,'solve this?',t,'gray',42)
    with al(ez(t+.7)): box(X-12,Y-12,17*c+24,17*c+24,None,RD,7,12); line([(X+17*c-24,Y-34),(X+17*c+30,Y+20)],RD,12); line([(X+17*c+30,Y-34),(X+17*c-24,Y+20)],RD,12)
    u=cue(0,'Write a'); arrow((470,450),(640,450),u,TX['purple'],7); label(555,410,'writes',u,'purple',36)
    with al(ez(u)): box(670,240,480,448,P['orange'][0],PATH,5,22)
    label(910,755,'a tiny model',u+.3,OURS,44)
    V=['0','2','−8','1','0','−1','0','−8','2']; q=lin(u+.4,b[1]+3-u)
    for i in range(9):
        if q*9>i: text(670+(i%3+.5)*160,240+(i//3+.6)*149,V[i],64,INK if V[i]!='0' else MUT,1,an='c')
    z=cue(1,'But how'); runs([(470,450),(660,450)],z-1,1,4,.4,TX['purple'])
    note('The numbers are only an example.'); label(910,835,'no training',cue(1,'without'),'green',44)
def s03(b):
    X,Y,c=110,225,122; t0=cue(0,'look'); w=cue(1,'repeats'); r=1 if G_()<w else 1+int(3.99*lin(w,b[1]+3.2-w))
    maze(F5,X,Y,c,r,path=False); k=(0,2); cx,cy=X+2.5*c,Y+.5*c; up=cue(0,'then update')
    with al(1-ez(b[1]-.2)):
        with al(ez(.3)): box(X+2*c,Y,c,c,None,INK,7,8)
        for q,(a,d) in enumerate(((-1,0),(1,0),(0,1))): line([(cx+a*c*1.0,cy+d*c*1.0),(cx+a*c*.38,cy+d*c*.38)],TX['blue'],10,ez(t0+q*.25,.4),True)
        with al(ez(up)): box(X+2*c+5,Y+5,c-10,c-10,VIS,TX['green'],7,8)
    bx(960,250,380,190,'look at your neighbors','blue',42,None,t0); arrow((1352,345),(1428,345),up); bx(1440,250,380,190,'update yourself','green',42,None,up)
    path([(1630,452),(1630,560),(1150,560),(1150,456)],w,PATH,8)
    label(1390,640,'again and again',cue(1,'again'),OURS,46)
    with al(ez(w)): text(1390,790,f'round {r}',72,INK,1,an='c')
    note('The small maze of Figure 5 in the paper.')
def s04(b):
    mid=cue(0,'Once'); end=cue(0,'back to')+1.2; r=int(26.99*lin(.2,mid-.2)) if G_()<mid else int(26+26.99*lin(mid,end-mid)); maze(F14,120,200,41,r)
    label(1070,300,'the wave spreads',.3,'yellow',46,'l'); label(1070,355,'from the goal',.3,'yellow',46,'l')
    with al(ez(.4)): dot(1015,314,20,GOAL)
    label(1070,500,'the path grows',mid+.3,OURS,46,'l'); label(1070,555,'from the start',mid+.3,OURS,46,'l')
    with al(ez(mid+.3)): dot(1015,514,20,START)
    label(1330,740,'every test maze solved ✓',cue(1,'every'),'green',50)
    note('The maze of Figure 14 in the paper. The rounds are drawn from its rules.')
def s05(b):
    t=[.1,.9,cue(0,'more rounds'),cue(0,'The same')]; W=[90,170,300,500]; XS=[90,230,450,820]
    for i,w in enumerate(W):
        X,Y=XS[i],730-w; R=random.Random(4+i); p=[(X+w*.08,Y+w*.92)]
        for s in range(40): h=s%2; p.append((min(X+w*.92,p[-1][0]+(w*R.uniform(.02,.066) if h else 0)),max(Y+w*.08,p[-1][1]-(0 if h else w*R.uniform(.02,.066)))))
        p.append((X+w*.92,Y+w*.08)); a,z=max(7,w/36),max(7,w/36)
        with al(ez(t[i])): box(X,Y,w,w,VIS,PATH,4,4); line(p,PATH,max(4,w/60),lin(t[i]+.2,1.6)); dot(*p[0],a,START); dot(*p[-1],z,GOAL)
    label(1070,800,'10 billion cells',cue(0,'ten billion'),OURS,50); label(90,800,'more rounds, same step',cue(0,'more rounds'),sz=42,an='l')
    bx(1430,330,400,200,'the same small step','orange',42,None,.1); path([(1630,540),(1630,620),(1480,620),(1480,544)],cue(0,'more rounds'),PATH,8)
    runs([(1630,540),(1630,620),(1480,620),(1480,544)],b[1],1.4,3,.2)
    note('The mazes are sketches, not to scale.')
def s06(b):
    y0=740; xs=1270
    line([(90,y0),(1830,y0)],MUT,5,1,False)
    line([(xs-16,y0),(xs-3,310),(xs+3,310),(xs+16,y0)],PATH,8,ez(.2,1))
    with al(ez(.9)): dot(xs,302,17,PATH)
    label(xs,235,'the written model',.9,OURS,44)
    for i in range(7):
        s=cue(0,'training')+i*.5; q=lin(s,2.6); X=150+i*250+40*math.sin(q*9+i)+q*60
        if abs(X-xs)<60: X+=90
        with al(ez(s,.3)): dot(X,y0-18-90*abs(math.cos(q*7))*(1-q),16,BL)
    label(480,480,'training tries',cue(0,'training'),'blue',46); label(480,550,'test mazes solved: none',cue(0,'never'),'blue',42)
    label(xs,825,'a very small target',cue(1,'small'),OURS,50); t=cue(1,'solution')
    line([(xs+40*math.cos(k*.2),302+40*math.sin(k*.2)) for k in range(33)],TX['yellow'],6,ez(t))
    z=cue(1,"But writing"); runs([(xs+40*math.cos(k*.2),302+40*math.sin(k*.2)) for k in range(33)],z,1.3,4,.2,TX['yellow'],12)
    note('A sketch of the idea.')
def s07(b):
    with until(b[1]):
        for i in range(3): bx(110+i*330,330,270,180,f'step {i+1}','green',50,None,.1+i*.5)
        for i in range(2): arrow((388+i*330,420),(432+i*330,420),.4+i*.5)
        label(575,640,'steps already known ✓',cue(0,'already'),'green',50)
        o=cue(0,'open tasks'); page(1330,270,330,330,o,'gray',6); label(1495,690,'open tasks ✗',o+.3,'red',50)
    t=b[1]; person(280,400,64,t,'purple')
    with al(ez(t+.2)): maze(F14,440,240,21,0,wave=False)
    if G_()>t: lost(440,240,21,t+.4,1.2,7)
    label(618,670,'gets lost',cue(1,'gets lost')+.4,'red',46)
    u=cue(1,'can build'); arrow((850,400),(1120,400),u,PATH,8); label(985,360,'builds',u,OURS,44)
    with al(ez(u)): maze(F14,1220,220,24,int(52.99*lin(u,2)))
    label(1424,690,'doesn’t get lost',cue(1,"doesn't")+.2,'green',46)
    label(960,820,'arxiv.org/abs/2612.41432',cue(1,"doesn't")+.8,TEAL,44)
