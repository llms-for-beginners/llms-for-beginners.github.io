import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('orange','#45300F','#DB8B2E','#F7BE7A'); color('green','#1C3A20','#4E9A4B','#97DB93'); color('blue','#17304F','#3F86C9','#93C6F5'); color('purple','#33284F','#8A6BD1','#C8B5F5'); color('red','#431D20','#D9484C','#F79A9A')   # Figure 2: orange delta rule, green linear layers, blue feed-forward, red convolution, yellow norm. purple: the memory
CH=['1 Introduction','2.2 The delta rule','3.1 The trick','3.2 Chunks','3.3 The model','4.1 Recall tests','4.2 Language','5.3 Limits']
kit.SEC={0:'#DDE1E8',1:TX['orange'],2:TX['green'],3:TX['purple'],4:TX['blue'],5:TX['yellow'],6:TX['green'],7:TX['red']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','A memory that only adds'),'s02':(1,'Section 2.2','The delta rule'),'s03':(1,'Section 2.2','With numbers'),'s04':(1,'Section 2.2','The problem: a chain'),'s05':(2,'Section 3.1','Correct the values'),'s06':(2,'Section 3.1','Two parts'),'s07':(3,'Section 3.2','In chunks'),'s08':(3,'Section 3.2','The method in code'),'s09':(3,'Section 3.2','How much faster?'),'s10':(4,'Section 3.3','The full model'),'s11':(5,'Section 4.1','A recall test'),'s12':(5,'Section 4.1','Six puzzles'),'s13':(6,'Section 4.2','Real language'),'s14':(6,'Section 4.2','A little attention'),'s15':(6,'Section 4.2','Training speed'),'s16':(7,'Section 5.3','Limits'),'s17':(7,'Section 7','In short')}
FIG={'s05':'Equation 3','s07':'Equations 8 and 9','s09':'Figure 1','s10':'Simplified from Figure 2','s11':'Figure 4','s12':'Figure 3','s13':'Table 1','s14':'Table 1','s15':'Figure 6'}
G_=lambda:kit.G.T
def lines(f,rows,y=230,h=118,sz=32,gap=34,x=90,W=1740):
    "code, line by line: (line number, plain words, color, second). Copied word for word from src_code; the line that is being explained is lit"
    src_=open('src_code/'+f).read().split('\n'); lit=max([i for i,q in enumerate(rows) if G_()>=q[3]-.05] or [-1])
    with al(ez(.1)): text(x,y+8,f,30,MUT,False,True)
    for i,(n,s,c,t) in enumerate(rows):
        Y=y+36+i*(h+gap); l=src_[n-1].strip(); z=sz
        while tw(l,z,False,True)>W-150: z-=1
        with al(ez(t)):
            box(x,Y,W,h,kit.CODEHL if i==lit else kit.CODE,P[c][1],3 if i==lit else 1,10); text(x+80,Y+48,str(n),24,MUT,False,True,'r'); text(x+110,Y+48,l,z,INK,False,True)
        label(x+110,Y+96,s,t+.6,c,36,'l')
def ask(P_,t,d=2.4,c='yellow',r=16): pulse(P_,t,t+d,TX[c],r)
def around(x,y,w,h,g=16): return [(x-g,y-g),(x+w+g,y-g),(x+w+g,y+h+g),(x-g,y+h+g),(x-g,y-g)]
def tab(x,y,s,t,c='purple',n=4,seed=0):
    q=ez(t)
    if q<=0: return
    with al(q):
        for i in range(n*n):
            v=.25+.75*abs(math.sin(i*1.7+seed)); box(x+(i%n)*s,y+(i//n)*s,s-6,s-6,P[c][1] if v>.6 else P[c][0],P[c][1],2,4)
def s00(b):
    title_slide(b[0],['Parallelizing Linear','Transformers with the','Delta Rule'],['over Sequence Length'],'Songlin Yang, Bailin Wang, Yu Zhang, Yikang Shen, Yoon Kim','MIT, Soochow University, MIT-IBM Watson AI Lab  ·  June 2024',[('Paper','arxiv.org/abs/2406.06484'),('Code','github.com/fla-org/flash-linear-attention')])
    for i in range(4): bx(1330+i*125,250,105,90,'','orange',30,None,-9); arrow((1382+i*125,350),(1382+i*125,430),-9,TX['orange'],6)
    bx(1330,445,480,130,'memory','purple',50,None,-9); label(1570,660,'all at once',-9,'green',46)
def s01(b):
    if G_()<b[2]-.05:
        t,u=cue(0,'Linear attention'),cue(1,'Each word'); label(480,270,'transformer',.1,'gray',48); pages(110,310,740,190,7,.2,.3); label(1440,270,'linear attention',t,'purple',48); bx(1210,310,460,190,'memory','purple',56,'one table, fixed size',t+.4)
        z=cue(0,'looks back'); path([(800,515),(800,560),(165,560),(165,515)],z,TX['red'],6); label(480,625,'looks back at every word',z+.4,'red',42)
        ask(around(1210,310,460,190),cue(0,'That table')-.3,2.4)
        for i in range(3):
            X=1130+i*210; k=cue(1,'A key says')+i*.35; v=cue(1,'and a value')+i*.35
            bx(X,690,95,90,'key','orange',30,None,k); bx(X+100,690,95,90,'value','green',28,None,v); arrow((X+97,680),(1340+i*100,515),v+.5,TX['purple'],6)
        label(1440,850,'one entry for each word',u,'gray',42,w=700)
    else:
        t,u=cue(2,'After a while'),cue(2,"and it's hard"); A=b[2]; label(960,270,'only adds',A+.1,'purple',50)
        with al(ez(A+.1)): box(260,320,1400,360,P['purple'][0],P['purple'][1],4,16)
        R=random.Random(4)
        for i in range(34):
            k=P[('orange','green','blue')[i%3]]; x_,y_=290+R.random()*1210,345+R.random()*240
            with al(ez(A+.3+i*.12)): box(x_,y_,115,66,k[0],k[1],3,12)
        label(960,780,'entries run into each other',t+.4,'red',48); label(960,860,'hard to clear old ones out',u,'red',48); ask(around(260,320,1400,360),cue(2,"So it would"),2.6)
def s02(b):
    tt=[cue(0,w) for w in ('First, it','Then it compares','and writes')]; label(960,265,'DeltaNet',.1,'orange',54)
    tab(785,340,86,.4); label(955,740,'memory',.6,'purple',46)
    bx(130,340,430,140,'new key','orange',54,None,tt[0]); arrow((580,410),(765,410),tt[0]+.3,TX['orange'],8); arrow((1145,410),(1310,410),tt[0]+.8,TX['purple'],8); bx(1330,340,430,140,'old value','purple',54,None,tt[0]+1.1)
    bx(1330,560,430,140,'new value','green',54,None,tt[1]); label(1545,540,'≠',tt[1]+.6,'yellow',56)
    path([(1545,715),(1545,800),(955,800),(955,762)],tt[2],TX['orange'],8); label(1250,850,'write only the difference',tt[2]+.4,'orange',44,w=700); label(400,850,'the delta rule',cue(0,"That's the"),'yellow',58); ask([(200,875),(600,875)],cue(0,'How does'),2.2)
def s03(b):
    if G_()<b[1]-.05:
        t,n,u,v=cue(0,'the memory holds a'),cue(0,'and the new'),cue(0,'The model adds'),cue(0,'Now the memory'); bx(300,250,560,150,'memory: 10','purple',56,None,t); bx(1060,250,560,150,'new value: 30','green',56,None,n); formula(480,[('30','green'),'−',('10','purple'),'=',('20','orange')],u,125,64,every=.25); label(1520,562,'difference',u+1.1,'orange',44); formula(680,[('10','purple'),'+',('20','orange'),'=',('30','purple')],v,125,64,every=.25)
        label(1520,762,'memory',v+1.1,'purple',44)
    else:
        t,u=cue(1,'with a number'),cue(1,'With one half'); label(960,270,'how strongly to write',b[1]+.1,'yellow',52)
        with al(ez(b[1]+.6)): line([(360,430),(1560,430)],LINE,10)
        for n,s in ((0,'0: not at all'),(1,'1: fully')): label(360+n*1200,520,s,t+.2+n*.5,'gray',42,w=500)
        with al(ez(t+.2)): dot(1560-600*ez(u,1),430,28,TX['yellow'])
        formula(620,[('10','purple'),'+',('½','yellow'),'×',('20','orange'),'=',('20','purple')],u+.5,140,66,every=.25); ask([(560,800),(1360,800)],cue(1,'so why was'),2.4)
    note('The numbers are an example.')
def s04(b):
    t=cue(0,'To write'); m=cue(0,'And that'); z=cue(1,"So it's"); w=lambda i:t+.8 if i==0 else m+.6 if i==1 else z+(i-2)*.7
    for i in range(6):
        X=110+i*295; bx(X,650,215,105,f'word {i+1}','orange',38,None,.2+i*.2); arrow((X+107,640),(X+107,560),w(i),TX['orange'],7); bx(X,430,215,120,'memory','purple',38,None,w(i)+.1)
        if i: arrow((X-75,490),(X-8,490),w(i)-.2,TX['red'],9)
    label(960,320,'each step waits for the one before',z+.8,'red',50); label(960,860,'the graphics card mostly waits',cue(1,'but here'),'yellow',46); q=cue(1,"So the authors"); ask([(110,490),(1800,490)],q,2.6); ask([(405,780),(620,780)],cue(0,'until the word'),2)
def s05(b):
    V=(10,30,50); U=(10,20,20); E=('10','30 − 10','50 − 10 − 20')
    if G_()<b[1]-.05:
        t,u=cue(0,"Don't"),cue(0,'Correct the'); bx(250,380,560,230,'the memory','purple',60,None,.4); strike(250,380,560,230,t+.6); bx(1110,380,560,230,'the values','green',60,None,u); label(1390,720,'correct these first',u+.6,'green',46); label(960,275,'what do we correct?',.1,'gray',46)
        return
    A=b[1]; T=[cue(1,'The first one'),cue(1,'From the next'),cue(1,'And do the')]; q=[cue(1,w) for w in ('10, then','30, then','50. The')]
    label(330,265,'value',A+.1,'green',42); label(900,265,'minus what was written before',T[0],'gray',42,w=700); label(1500,265,'corrected value',T[0]+.5,'orange',42)
    for i in range(3):
        y=300+i*145; bx(200,y,260,115,str(V[i]),'green',58,None,q[i]); label(900,y+74,E[i],T[i]+.4,INK,50); arrow((480,y+57),(700,y+57),T[i]+.2,INK,5); arrow((1100,y+57),(1350,y+57),T[i]+.7,INK,5); bx(1370,y,260,115,str(U[i]),'orange',58,None,T[i]+.9)
    if G_()>b[2]-.05: formula(755,[('10','orange'),'+',('20','orange'),'+',('20','orange'),'=',('50','purple')],b[2]+.5,120,60,every=.25); label(1610,832,'the newest value',cue(2,'The sum is'),'yellow',44,w=600); ask([(250,900),(1700,900)],cue(2,'What does'),2.6)
    note('An example with full writing strength.')
def s06(b):
    t,u,v=cue(0,'First, turn'),cue(0,'That takes'),cue(1,"it's plain")
    for i in range(6): bx(130,250+i*100,150,80,'','green',30,None,.1+i*.15); bx(850,250+i*100,150,80,'','orange',30,None,t+.8+i*.15)
    label(205,890,'values',.4,'green',42); label(925,890,'corrected',t+1.2,'orange',42); arrow((310,540),(410,540),t,INK,7); bx(425,440,290,200,'correct','gray',50,'key overlaps',t+.2); arrow((730,540),(835,540),t+.6,INK,7)
    ask(around(425,440,290,200),u+.8,2); m=cue(0,"It doesn't"); bx(425,260,290,110,'memory','purple',44,None,m); strike(425,260,290,110,m+.5)
    arrow((1020,540),(1120,540),v,INK,7); bx(1135,400,640,280,'linear attention','purple',58,'all words at once',v+.2); ask(around(425,440,290,200),cue(1,"And the first"),2.4)
def s07(b):
    ask([(110,690),(1800,690)],cue(0,'with large'),2.6)
    ask([(110,850),(1800,850)],.9,2.4)
    a,g=cue(0,'So the text'),cue(0,'Inside a')
    for k in range(3):
        X=110+k*600; m=b[1]+.1+k*.9
        for i in range(8):
            with al(ez(.1+(k*8+i)*.06)): box(X+i*62,740,54,70,P['green'][0],P['green'][1],3,6)
        with al(ez(a+k*.4)): box(X-14,725,520,100,None,TX['yellow'],5,12)
        label(X+246,880,f'chunk {k+1}',a+k*.4,'yellow',40); arrow((X+246,715),(X+246,625),g+k*.3,TX['orange'],8); bx(X+16,490,460,125,'solve together','orange',46,None,g+.2+k*.3)
        if G_()>b[1]-.05: bx(X+66,270,360,120,'memory','purple',48,None,m); arrow((X+246,480),(X+246,400),m,TX['purple'],7); k and arrow((X-165,330),(X+55,330),m-.2,TX['purple'],9)
    ask([(110,425),(1700,425)],cue(1,'How does'),2.4)
def s08(b):
    lines('naive.py',[(65,'adjust the values with the memory so far','orange',cue(0,'the values are')),(66,'read from the memory','blue',cue(0,'Then the output')),(67,'read from the chunk itself','blue',cue(0,'and from the chunk')),(68,'update the memory','purple',cue(0,'And last'))],y=220,h=112,gap=22); ask([(110,850),(1810,850)],cue(1,'So how much'),1.8); ask([(110,790),(1810,790)],cue(0,'is updated')+.5,2); note('S is the memory. This is the plain version of the authors’ code.')
def s09(b):
    F=chart(330,790,1450,320,'length of the text','times faster',.1,[('500',0),('16,000',1)],[('20×',.5),('40×',1)]); D=[('small memory','gray',[4,4.5,5.8,9.5,15.8,23.7]),('medium','yellow',[7,7.4,7.2,10.5,15.8,32.8]),('large memory','orange',[10.2,10.2,10.2,17.5,28.7,36.7])]
    for i,(n,c,V) in enumerate(D): t=(cue(0,'The longer'),cue(0,'and the larger'),cue(0,'the bigger'))[i]; series(F,[(j/5,v/40) for j,v in enumerate(V)],c,t,1.6); label(1475,F(1,V[-1]/40)[1]+14,n,t+1.4,c,42,'l',380)
    ask([(630,280),(1290,280)],cue(0,'more than thirty'),2.2); w=cue(0,'going one'); ask([F(0,.025),F(1,.025)],w-.4,2.4); label(960,250,'up to about 37 times faster',cue(0,'At best'),'orange',52); ask([F(1,.92),F(.6,.4),F(0,.25)],cue(0,'So now it'),2.4); note('Read off Figure 1. Small, medium and large: 64, 128 and 256 numbers per head.')
def s10(b):
    k=cue(0,'Only the')
    with al(ez(.1)): box(120,300,440,480,'#171C22',LINE,4,16)
    label(340,265,'one layer',.3,'gray',38); bx(190,350,300,120,'small network','blue',38,None,.7)
    recolor(190,580,300,130,'attention','gray','orange',.4,k,44) if G_()<k else bx(190,580,300,130,'delta rule','orange',44,None,k)
    for y0,y1 in ((850,720),(570,482),(342,308)): arrow((340,y0),(340,y1),.5,INK,5)
    label(340,886,'words',.3,'gray',38)
    if G_()<b[1]-.05: ask(around(190,580,300,130),k+.6,2.4)
    if G_()>b[1]-.05:
        A=b[1]; path([(500,645),(640,645)],A,TX['orange'],6)
        with al(ez(A+.1)): box(660,215,1170,670,'#171C22',P['orange'][1],4,16)
        with al(ez(A+.4)): box(720,300,1050,130,P['orange'][0],P['orange'][1],4,12); text(1245,385,'delta rule, with the memory',50,INK,1,an='c')
        bx(720,770,1050,95,'every word','gray',46,None,A+.7); s=cue(1,'Queries and')
        for i,(n,w,c) in enumerate((('query','a query','blue'),('key','a key','orange'),('value','a value','green'),('strength','and the writing','yellow'))):
            x=835+i*273; t=cue(1,w); arrow((x,765),(x,680),t,INK,5); bx(x-115,580,230,95,n,c,42,None,t+.1); arrow((x,572),(x,438),t+.4,INK,5) if i>1 or G_()<s else None
            if i<2 and G_()>=s: arrow((x,572),(x,538),s,INK,5); arrow((x,474),(x,438),s,INK,5)
        bx(720,478,503,58,'same length','purple',36,None,s+.2); q=cue(1,'With the query'); ask([(835,570),(835,440)],q,1.8); ask(around(720,300,1050,130),cue(1,'which keeps'),2.4,'purple')
        if G_()>b[2]-.05: ask(around(720,300,1050,130),cue(2,"It still has"),2.2)
    note('Figure 2 also shows normalization, linear and convolution layers.')
def s11(b):
    if G_()<b[1]-.1:
        label(960,270,'read many pairs, then answer',.1,'gray',46); a=cue(0,'Where does'); ask([(560,300),(1360,300)],cue(0,'a recall test'),1.8)
        with al(ez(.3)):
            for i in range(3): box(150+i*560,350,485,130,'#1B2027','#4A5361',2,12)
        for i,(k,v) in enumerate((('Anna','Rome'),('Ben','Oslo'),('Mia','Lima'))): q=cue(0,k+' and'); bx(150+i*560,350,240,130,k,'orange',50,None,q); bx(395+i*560,350,240,130,v,'green',50,None,q+.5)
        bx(560,630,340,150,'Mia?','orange',60,None,a); arrow((920,705),(1050,705),a+.6); bx(1070,630,340,150,'Lima','green',60,None,a+1.2); note('The names are an example. The test has 64 pairs in 512 words.'); return
    label(90,265,'percent right, small models',b[1]-.1,'gray',44,'l'); t=b[1]+.1; u=cue(1,'Mamba and'); hbars([('DeltaNet',100,'orange',t,'100'),('Mamba',81,'gray',u,'81'),('GLA',22,'gray',u+.8,'22'),('RetNet',5,'gray',u+1.6,'5')],y=310,x=420,W=1200,h=110,gap=140,mx=108); ask([(420,870),(1620,870)],cue(1,"But DeltaNet"),2.2); note('Read off Figure 4, for models with 64 numbers per word.')
def s12(b):
    label(90,255,'percent right',.1,'gray',42,'l'); D=[('exact recall',94.1,90.4,100),('noisy recall',86.8,90.1,100),('rough match',29.8,6.7,35.7),('memorize',85.2,89.5,52.8)]; q=cue(0,'DeltaNet is best'); T=[q-1.4,q+.6,cue(0,'In the hardest'),cue(0,'But at plain')]
    line([(100,830),(1820,830)],MUT,4,ez(.2))
    for i,(n,a,m,d) in enumerate(D):
        X=130+i*435
        for j,(v,c) in enumerate(((a,'gray'),(m,'blue'),(d,'orange'))):
            z=T[i]+j*.35; h=v*4.6*ez(z,.6)
            with al(ez(z)): box(X+j*115,830-h,100,h,P[c][1],None,0,6); text(X+50+j*115,815-h,f'{v:.0f}',38,TX[c],1,an='c')
        label(X+165,890,n,T[i],INK,40)
    for j,(s,c) in enumerate((('transformer','gray'),('Mamba','blue'),('DeltaNet','orange'))): label(1000+j*330,255,s,.3+j*.4,c,42)
    ask([(1000,285),(1800,285)],cue(0,'And how about'),2); note('Four of the six puzzles. “Rough match” is called fuzzy recall in the paper. The other scores come from an earlier paper.',y=932)
def s13(b):
    if G_()<b[1]-.05: t=cue(0,'DeltaNet is'); label(90,265,'common sense questions, percent right',.1,'gray',44,'l'); ask([(100,300),(1000,300)],cue(0,'the models answer'),2); hbars([('DeltaNet',51.6-45,'orange',t,'51.6'),('transformer',50.9-45,'gray',cue(0,'the transformer'),'50.9'),('Mamba',50-45,'blue',cue(0,'and of Mamba'),'50.0')],y=330,x=480,W=1100,h=135,gap=190,mx=7); note('The bars start at 45. Models with 1.3 billion parameters. Every model learned from 100 billion tokens.')
    else: label(90,265,'finding facts in web pages, percent right',b[1]+.1,'gray',44,'l'); t=cue(1,'There, the'); hbars([('transformer',66.6,'gray',t+.2,'66.6'),('DeltaNet',49.5,'orange',b[1]+.6,'49.5'),('Mamba',41.4,'blue',b[1]+1.2,'41.4')],y=330,x=480,W=1100,h=135,gap=190,mx=72); z=cue(1,"But DeltaNet"); ask([(1250,588),(1500,588)],z,2.2); note('The SWDE test. Models with 1.3 billion parameters.')
def s14(b):
    t=cue(0,"They replace"); u=cue(0,'Now the model')
    for i in range(12):
        with al(ez(.1+i*.08)): box(130+i*140,265,120,110,P['orange'][0],P['orange'][1],3,8)
        if i in (1,6):
            with al(ez(t+(i>1)*.5)): box(130+i*140,265,120,110,P['blue'][1],TX['blue'],4,8)
    label(960,440,'two attention layers',t+.8,'blue',44); hbars([('DeltaNet',49.5,'orange',u-.6,'49.5'),('with two attention layers',71,'blue',u+.6,'71.0'),('transformer',66.6,'gray',cue(0,'even more than'),'66.6')],y=490,x=680,W=900,h=105,gap=130,mx=74); z=cue(0,'And how fast'); ask([(130,390),(1790,390)],z,2.4); note('Finding facts in web pages, percent right. The number of layers is an example.')
def s15(b):
    ask([(330,790-470*.73),(1077,790-470*.715),(1450,790-470*.685)],cue(0,'whose memory'),2,'green')
    F=chart(330,790,1450,320,'length of the text','words a second',.1,[('2,000',0),('4,000',.333),('8,000',.667),('16,000',1)],[('15,000',.25),('30,000',.5),('45,000',.75)]); g=cue(0,"It's also"); q=cue(1,'On shorter'); w=cue(1,'But it slows'); x=(0,1/3,2/3,1)
    def L(V,c,t,n,dy): series(F,list(zip(x,V)),c,t,1.4); label(1475,F(1,V[-1])[1]+dy,n,t+1.2,c,44,'l',360)
    L((.69,.69,.665,.62),'orange',.4,'DeltaNet',17); L((.38,.38,.38,.43),'blue',cue(0,'than Mamba')-.2,'Mamba',28); L((.73,.725,.715,.685),'green',g,'GLA',-3)
    if G_()>b[1]-.05: L((.856,.778,.645,.485),'red',q,'transformer',4); ask([F(0,.69),F(1/3,.69),F(2/3,.665),F(1,.62)],cue(1,'and then'),2); ask([F(0,.856),F(1/3,.778),F(2/3,.645),F(1,.485)],w,2.4); label(960,255,'on longer texts, DeltaNet is ahead',cue(1,'and then'),'yellow',46); ask([(1475,770),(1810,770)],cue(1,"Still, some"),2)
    note('Read off Figure 6. Models with 1.3 billion parameters on one H100 card. The transformer is an improved version.')
def s16(b):
    T=(cue(0,'Training is'),cue(0,'A larger memory'),cue(0,'And on texts'))
    for i,(h,c) in enumerate((('training speed','yellow'),('memory size','purple'),('longer texts','red'))):
        X=90+i*595
        with al(ez(.2+i*.4)): box(X,225,550,640,NEU,P[c][1],3,16)
        label(X+275,295,h,.3+i*.4,c,46,w=500)
    for k,(n,v,c) in enumerate((('GLA',340,'green'),('DeltaNet',306,'orange'))): t=T[0]+k*.5; h=v*ez(t,.8); box(160+k*230,770-h,180,h,P[c][1],None,0,8); label(250+k*230,825,n,t,c,40,w=230)
    chip(860,480,200,200,T[1]+.1,T[1]+1,'gray',6); 
    with al(ez(T[1]+1)): box(785,400,350,350,None,TX['purple'],6,16,[16,12])
    label(960,825,'too big for the card',T[1]+1.3,'purple',40,w=500)
    F=chart(1340,740,1780,380,'','',T[2],None,None); series(F,[(0,.85),(.5,.85)],'orange',T[2]+.3,.8,False); series(F,[(.5,.85),(.75,.62),(1,.25)],'red',T[2]+1.1,1.2,False); 
    with al(ez(T[2]+.9)): line([F(.5,0),F(.5,1)],MUT,3,1,False,[10,10])
    label(1450,795,'as trained',T[2]+.5,'orange',34,w=230); label(1680,795,'longer',T[2]+1.3,'red',34,w=230); ask([(785,785),(1135,785)],cue(0,'hard to fit'),2); ask([F(0,-.03),F(1,-.03)],cue(0,'hold up'),1.8); note('Sketches, not measured values.')
def s17(b):
    t=cue(0,'The new method'); u=cue(0,'chunk by chunk'); v=cue(1,'can now be'); w=cue(1,'And with two')
    tab(1500,290,72,.3); label(1642,630,'corrected memory',cue(0,'the delta rule'),'purple',42,w=420)
    for i in range(6):
        x=110+i*88+(i>2)*40; bx(x,300,78,110,'','green',30,None,.3+i*.1); bx(x+680,300,78,110,'','orange',30,None,t+.6+i*.15)
    label(390,480,'values',.6,'green',42); label(1070,480,'corrected values',t+.8,'orange',42); arrow((700,355),(775,355),t+.2); arrow((1375,355),(1480,355),t+1.6)
    for k in (0,1):
        with al(ez(u+k*.4)): box(778+k*304,285,286,140,None,TX['yellow'],5,12)
    bx(260,680,680,120,'trained at full size','green',48,None,v); bx(980,680,680,120,'two attention layers help','blue',48,None,w)
    label(960,880,'arxiv.org/abs/2406.06484',cue(1,'in most'),TEAL,38)
