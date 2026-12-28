import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/lwsp')
from mz import *
CH=['Problem','Write it','One step','The wave','Bigger','Training','In short']
kit.SEC={0:'#DDE1E8',1:TX['purple'],2:TX['orange'],3:TX['orange'],4:TX['orange'],5:TX['blue'],6:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'The problem','Knowing isn’t doing'),'s02':(1,'Idea 1','Write a tiny model instead'),'s03':(2,'Idea 2','One small step, repeated'),'s04':(3,'It works','A wave, then a path'),'s05':(4,'Idea 3','Bigger maze, same model'),'s06':(5,'The surprise','Training didn’t find it'),'s07':(6,'In short','What it needs, what it gives')}
FIG={}
def s00(b):
    title_slide(b[0],['Can one AI write','another AI by hand?'],['Looped Weight-Space Programming'],'Elsayed, Heakl, Shaker, Khan, Khan','December 2026',[('Paper','arxiv.org/abs/2612.41432'),('Code','github.com/mbzuai-oryx/LoopedWSP')])
    big(1210,200,20.5,400)
TRUE=[(6,0),(5,0),(5,1),(5,3)]
def s01(b):
    person(330,420,80,.1,'purple'); label(330,680,'AI chatbot',.2,'purple',40)
    with al(ez(cue(0,'explain'))): page(560,250,330,300,cue(0,'explain'),'green',5); 
    label(725,610,'explains it ✓',cue(0,'explain')+.4,'green',42)
    X,Y,c=1130,215,92; t=cue(0,'when they')
    with al(ez(t-.6)): small(X,Y,c,0)
    P=[(X+(j+.5)*c,Y+(i+.5)*c) for i,j in TRUE]; w=[P[0],P[1],P[2],P[3],(P[3][0]+c*1.0,P[3][1]),(P[3][0]+c*1.0,P[3][1]-c*.0)]
    line([P[0],P[1],P[2],P[3]],TX['purple'],12,lin(t,2),True)
    k=(P[3][0]+c,P[3][1]); line([P[3],(P[3][0]+c*.62,P[3][1])],RD,12,ez(t+2.1,.5),True)
    u=t+2.5
    with al(ez(u)): line([(k[0]-22,k[1]-22),(k[0]+22,k[1]+22)],RD,10); line([(k[0]+22,k[1]-22),(k[0]-22,k[1]+22)],RD,10)
    label(725,790,'gets lost doing it ✗',u,'red',42)
    with al(ez(b[1]+.2)): box(X-14,Y-14,7*c+28,7*c+28,None,RD,6,16)
def s02(b):
    person(270,420,80,.1,'purple'); label(270,680,'AI',.2,'purple',44)
    with al(ez(cue(0,"Don't"))): small(1330,240,64,0)
    t=cue(0,"Don't"); label(1554,750,'solve this?',t,'gray',38); strike(1330,240,448,448,t+.8)
    u=cue(0,'Write a'); arrow((470,450),(640,450),u,TX['purple'],7); label(555,410,'writes',u,'purple',36)
    with al(ez(u)): box(670,240,480,448,P['orange'][0],PATH,5,22)
    label(910,750,'a tiny model',u+.3,OURS,44)
    R=random.Random(4); q=lin(u+.4,b[1]+3-u); n=0
    for i in range(6):
        for j in range(5):
            if q*30>n:
                v=R.choice(['0','1','2','−8','0','−1','0','2']); text(670+(j+.5)*96,240+(i+.66)*74.6,v,34,INK if v!='0' else MUT,1,an='c')
            n+=1
    label(910,830,'no training',cue(1,'without'),'green',44)
def s03(b):
    X,Y,c=150,225,88; r=lin(b[1]+.1,2.9); t0=cue(0,'look')
    small(X,Y,c,2+int(r*9)); 
    i,j=1,4; cx,cy=X+(j+.5)*c,Y+(i+.5)*c
    with al(1-ez(b[1]-.2)):
        with al(ez(t0-.3)): box(X+j*c,Y+i*c,c,c,None,INK,6,8)
        for k,(a,d) in enumerate(((0,-1),(0,1),(-1,0),(1,0))): line([(cx+a*c*1.05,cy+d*c*1.05),(cx+a*c*.38,cy+d*c*.38)],TX['blue'],8,ez(t0+k*.2,.4),True)
    bx(960,250,380,190,'look at your neighbors','blue',42,None,t0); arrow((1352,345),(1428,345),cue(0,'then update')); bx(1440,250,380,190,'update yourself','green',42,None,cue(0,'then update'))
    path([(1630,452),(1630,560),(1150,560),(1150,456)],cue(1,'repeats'),PATH,8)
    label(1390,640,'again and again',cue(1,'again'),OURS,46)
    n=2+int(r*9)
    with al(ez(cue(1,'repeats'))): text(1390,790,f'round {n}',64,INK,1,an='c')
def s04(b):
    a=.1; mid=cue(0,'Once'); end=b[1]+1.2
    L=145*lin(a+.4,mid-a-.2)+146*lin(mid,end-mid); big(120,196,23.6,L)
    label(1170,300,'the wave spreads',a+.2,'orange',46,'l'); label(1170,355,'from the goal',a+.2,'orange',46,'l')
    with al(ez(.4)): dot(1115,314,17,GOAL)
    label(1170,500,'the path grows',mid+.3,OURS,46,'l'); label(1170,555,'from the start',mid+.3,OURS,46,'l')
    with al(ez(mid+.3)): dot(1115,514,17,START)
    label(1385,760,'every test maze solved ✓',cue(1,'every'),'green',50)
def s05(b):
    # the same block below, bigger mazes above
    t=[.1,1.0,2.2,cue(0,'The same')]; W=[70,150,290,500]; x=90
    for i,w in enumerate(W):
        with al(ez(t[i])):
            X=[90,230,460,840][i]; Y=720-w
            if i<3: k=w/30; big(X,Y,k,290*lin(t[i],1.2+i*.6))
            else:
                box(X,Y,w,w,VIS,PATH,4,4); q=lin(t[i]+.2,2.4)
                R=random.Random(2); px,py=X+20,Y+w-20; pts=[(px,py)]
                for s in range(60):
                    px+=R.choice([0,8,8,8,16]); py-=R.choice([0,8,8,8]); pts.append((min(px,X+w-20),max(py,Y+20)))
                line(pts,PATH,4,q); dot(X+20,Y+w-20,9,START)
                if q>=1: dot(*pts[-1],9,GOAL)
    label(1090,790,'10 billion cells',cue(0,'ten billion'),OURS,46); label(90,790,'more rounds, same model',cue(0,'more rounds'),sz=38,an='l')
    bx(1430,330,400,200,'the same small step','orange',42,None,.1); path([(1630,540),(1630,620),(1480,620),(1480,544)],cue(0,'more rounds'),PATH,7)
def s06(b):
    # Figure 7: a flat plain with one very narrow peak
    y0=740; xs=1270
    line([(90,y0),(1830,y0)],LINE,5,1,False)
    line([(xs-16,y0),(xs-3,310),(xs+3,310),(xs+16,y0)],PATH,7,ez(.2,1)); 
    with al(ez(.9)): dot(xs,302,15,PATH)
    label(xs,225,'the written model',.9,OURS,42)
    R=random.Random(9)
    for i in range(7):
        s=cue(0,'training')+i*.6; q=lin(s,2.6); X0=170+i*265; X=X0+40*math.sin(q*9+i)+(q*60)
        if abs(X-xs)<60: X+=90
        with al(ez(s,.3)): dot(X,y0-16-90*abs(math.cos(q*7))*(1-q),15,BL)
    label(420,540,'training tries',cue(0,'training'),'blue',44); label(420,600,'test mazes solved: none',cue(0,'never'),'blue',38)
    label(xs,820,'a very small target',cue(1,'small'),OURS,48)
    with al(ez(cue(1,'solution'))): kit.ctx.new_path(); kit.src(YL); kit.ctx.set_line_width(5); kit.ctx.arc(xs,302,36,0,7); (None if kit.G.probe else kit.ctx.stroke())
def s07(b):
    t=cue(0,'Still')
    with until(t):
        for i,s in enumerate(('step 1','step 2','step 3')): bx(200+i*540,360,430,190,s,'gray',46,'known',.1+i*.6)
        for i in range(2): arrow((645+i*540,455),(725+i*540,455),.5+i*.6)
        label(960,680,'needs a method people already know',cue(0,'already'),sz=44)
    person(330,400,64,t,'purple'); 
    with al(ez(t+.2)): small(480,240,46,0)
    line([(503,540),(503,493),(549,493),(595,493),(630,493)],RD,8,ez(t+.8,.8),True); label(641,620,'gets lost',t+1,'red',40)
    u=cue(0,'can build'); arrow((860,400),(1120,400),u,PATH,8); label(990,360,'builds',u,OURS,38)
    with al(ez(u)): small(1200,200,60,int(26*lin(u,1.7)))
    label(1410,680,'doesn’t get lost',u+1.0,'green',40)
    label(960,790,'Read the paper',t+.6,TEAL,40); label(960,850,'arxiv.org/abs/2612.41432',t+.8,sz=36)
