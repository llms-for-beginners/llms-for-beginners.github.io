import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('blue','#1B3150','#4A86C5','#9CC8F2'); color('orange','#452C18','#D07A3A','#F5B688'); color('green','#1C3A20','#4E9A4B','#97DB93'); color('red','#451E22','#C7505A','#F59AA2'); color('purple','#2F2850','#7562B5','#BBAEF2'); color('gold','#40340F','#D3A73A','#F2D074')   # as in Figure 1: blue = reading, orange = written thoughts, green = practice, purple = level, red = speed
CH=['1 Introduction','2 The chess world','3 Level and speed','4 What RL changes','5 Math','7 Conclusion']
kit.SEC={0:'#DDE1E8',1:TX['blue'],2:TX['purple'],3:TX['green'],4:TX['orange'],5:TX['yellow']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Reading and practice'),'s02':(1,'Section 2','Why chess?'),'s03':(1,'Section 2.1','Step 1: read games'),'s04':(1,'Section 2.2','Step 2: study written thoughts'),'s05':(1,'Section 2.3','Step 3: practice on puzzles'),'s06':(2,'Section 3','Reading sets the level'),'s07':(2,'Section 3','Reading also sets the speed'),'s08':(2,'Section 3.3','A start and a gain'),'s09':(2,'Section 3.3','The best split'),'s10':(2,'Section 3.2','Don’t start too early'),
's11':(3,'Section 4.1','Easy puzzles: make it stronger'),'s12':(3,'Section 4.1','Hard puzzles: find rare moves'),'s13':(3,'Section 4.1','How they count it'),'s14':(3,'Section 4.2','Wider, but not deeper'),'s15':(4,'Section 5','A language model for math'),'s16':(5,'Appendix A','Limits'),'s17':(5,'Section 7','In short')}
FIG={'s03':'Drawn from Figure 1','s04':'Drawn from Figure 1','s05':'Drawn from Figure 1','s06':'Drawn from Figure 3','s07':'Drawn from Figure 3','s08':'Drawn from Equation 1','s09':'Numbers: Figure 4','s10':'Drawn from Figure 2','s11':'Figure 1','s12':'Figures 1 and 5','s13':'Figure 5','s14':'Drawn from Section 4.2','s15':'Drawn from Figure 6'}
G_=lambda:kit.G.T
def board(x,y,s,t,arr=()):   # plain 8x8 board; arr=(from,to,color,t)
    q=ez(t)
    if q<=0: return
    with al(q):
        for r in range(8):
            for c in range(8): box(x+c*s,y+r*s,s,s,'#8A6748' if (r+c)%2 else '#D9C3A0',None,0,0)
        box(x,y,8*s,8*s,None,'#2B2F3A',6,4)
    P_=lambda sq:(x+(ord(sq[0])-97+.5)*s,y+(8-int(sq[1])+.5)*s)
    for a,b,c,tt in arr:
        with al(ez(tt)): dot(*P_(a),s*.3,'#15171C')
        arrow(P_(a),P_(b),tt+.2,c,12)
def glow(x,y,w,h,t,c='yellow'):
    with al(ez(t)): box(x,y,w,h,None,TX[c],5,14)
def upto(t): return al(1-ez(t-.3,.3))
def mark(cx,cy,v,t,r=38):
    "a right (tick) or wrong (cross) try"
    with al(ez(t,.3)):
        dot(cx,cy,r,P['green' if v else 'red'][1]); w=max(3,r*.2)
        if v: line([(cx-r*.45,cy),(cx-r*.1,cy+r*.36),(cx+r*.5,cy-r*.4)],BG,w)
        else: line([(cx-r*.36,cy-r*.36),(cx+r*.36,cy+r*.36)],BG,w); line([(cx+r*.36,cy-r*.36),(cx-r*.36,cy+r*.36)],BG,w)
def bar(x,y,w,h,share,t,lab=0,sz=48):
    "the hours: blue = reading, green = practice; share = part for practice"
    with al(ez(t)):
        box(x,y,w,h,P['blue'][1],None,0,12)
        if share>0: box(x+w*(1-share),y,w*share,h,P['green'][1],None,0,12)
        for i in range(1,20): line([(x+w*i/20,y+6),(x+w*i/20,y+h-6)],BG,2)
def dots5(x,y,t,c='purple',k=1.0,every=.25):
    for i,r in enumerate((10,17,27,40,57)):
        with al(ez(t+i*every)): dot(x+(0,70,160,280,440)[i]*k,y,r*k,P[c][1])
def s00(b):
    title_slide(b[0],['Understanding Reasoning','from Pretraining','to Post-Training'],[],'Jingyan Shen, Ang Li, Salman Rahman, and others','New York University and others  ·  July 2026',[('Paper','arxiv.org/abs/2607.16097'),('Code','github.com/pavelslab-nyu/pre2post-chess')])
    board(1340,250,52,-9,[('b6','e3',TX['green'],-9)])
def s01(b):
    h,r,p=cue(0,'a hundred hours'),cue(0,'reading games'),cue(0,'solving puzzles'); m,pt,l,rl=cue(1,'First it'),cue(1,"That's pre"),cue(1,'Later it'),cue(1,"That's RL"); a,q=cue(2,'So how'),cue(2,"Chess is")
    T=G_(); s=lerp(.5,.28,ez(p+.6,1.0))+(lerp(0,.4,ez(p+1.8,1.0))-lerp(0,.18,ez(p+3.0,1.0)) if T>p+1.8 else 0)
    for i in range(6): page(150+i*110,250+(i%2)*14,96,150,r+i*.12,'blue',5,i)
    board(1430,235,27,p,[('b6','e3',TX['green'],p+.5)])
    bar(110,540,1700,120,s if T>p else 0,.1); pulse([(110,690),(1810,690)],.6,h+.8,INK,13); label(960,510,'100 hours',h,'yellow',46)
    label(110,725,'read games',r,'blue',50,'l'); label(1810,725,'solve puzzles',p+.2,'green',50,'r')
    label(110,815,'pretraining',pt,'blue',60,'l'); label(1810,815,'RL: with rewards',rl,'green',60,'r')
    pulse([(110,690),(1810,690)],m,m+1.6,INK,13); pulse([(1810,690),(110,690)],l,l+1.4,INK,13); pulse([(110,850),(1810,850)],rl+.9,rl+2.6,INK,13)
    line([(110,848),(1810,848)],TX['yellow'],6,ez(a)); label(960,905,'how does one change the other?',a+.3,'yellow',46); pulse([(110,848),(1810,848)],q,q+2,INK,14)
def s02(b):
    f,c,m,z,q=cue(0,'the rules'),cue(0,'a program'),cue(0,'And small'),cue(0,'So the authors'),cue(1,'How does')
    board(130,240,72,.1,[('g1','f3',TX['blue'],.6)]); label(860,290,'fixed rules',f,'blue',56,'l'); label(860,440,'a program checks every move',c,'green',56,'l'); mark(1760,425,1,c+.5,44)
    label(860,590,'small models are enough',m,'purple',56,'l'); dots5(890,720,z); label(890,860,'5 million',z+.2,'gray',42,'c',300); label(1330,860,'1 billion weights',z+1.2,'gray',42,'c',500); pulse([(860,800),(1420,800)],q-.4,q+2,TX['yellow'],14)
def s03(b):
    s,m,A=cue(0,'In step one'),cue(0,'Each move'),[cue(0,'the piece'),cue(0,'where it stands'),cue(0,'where it goes')]; g,q=cue(1,'to guess'),cue(1,"But a good")
    board(130,240,72,.1,[('e2','e4',TX['blue'],m),('e7','e5',TX['orange'],b[1]-1.2),('g1','f3',TX['blue'],g+.9)])
    if G_()<m:
        with upto(m): [page(800+(i%6)*165,330+(i//6)*200,130,170,s-.9+i*.25,'blue',6,i) for i in range(12)]
    label(1300,270,'a move, in tokens',m,INK,48); X=lambda i:800+i*340
    for i,(k,n) in enumerate((('P','piece'),('e2','from'),('e4','to'))): bx(X(i),310,300,110,k,'blue',60,None,A[i]); label(X(i)+150,475,n,A[i]+.3,'gray',44)
    for i,k in enumerate(('P','e7','e5')): bx(X(i),520,300,110,k,'orange',60,None,b[1]-1.2+i*.2)
    for i,k in enumerate(('N','g1')): bx(X(i),670,300,110,k,'blue',60,None,cue(1,'Then the')+.2+i*.3)
    if G_()<g+.9: bx(X(2),670,300,110,'?','yellow',60,None,g)
    else: bx(X(2),670,300,110,'f3','blue',60,None,-9); glow(X(2)-10,660,320,130,g+.9)
    pulse([(X(0),815),(X(2)+300,815)],q,q+2.2,TX['yellow'],14); note('54 billion tokens in total. A fourth token per move marks special cases.')
def s04(b):
    t,j=cue(0,'tries several'),cue(0,'joined'); w,e,l,q=cue(1,'written out'),cue(1,'with the best'),cue(1,'The model learns'),cue(1,"Now the moves"); C_=(('blue','Ng5h3',300),('red','Bc1f4',440),('green','Pg2g3',580))
    with al(ez(.1)): board(110,310,38,.1)
    for k,(c,n,y) in enumerate(C_):
        tt=t+k*.6; path([(430,462),(500,462),(500,y),(570,y)] if y!=462 else [(430,462),(570,462)],tt,P[c][1],7); bx(585,y-45,300,90,n,c,46,None,tt+.2)
        for i in range(3): line([(885+i*230,y),(970+i*230,y)],P[c][1],7,ez(tt+.5+i*.25)); 
        for i in range(3):
            with al(ez(tt+.6+i*.25)): box(970+i*230,y-40,145,80,P[c][0],P[c][1],3,10)
    pulse([(430,462),(570,462)],j,j+1,INK,13); [pulse([(585,y+58),(1575,y+58)],j+.4+k*.4,j+1.9+k*.4,INK,11) for k,(c,n,y) in enumerate(C_)]
    x=110
    for k,(c,n,y) in enumerate(C_):
        for i in range(4):
            with al(ez(w+k*.5+i*.1)): box(x,720,92,90,P[c][0],P[c][1],3,10)
            x+=100
        x+=30
    label(700,875,'thinking',w+.6,'orange',50); bx(1440,712,370,106,'best way','gold',50,None,e); arrow((1330,765),(1425,765),e,INK,6); glow(1432,704,386,122,q); pulse([(110,835),(1400,835)],l,l+2.4,INK,14); note('The moves are from Figure 1.')
def s05(b):
    m,u,w,o=cue(0,'The model'),cue(0,'the program'),cue(0,'If every'),cue(0,'the reward'); z,zz,q=cue(1,'With a single'),cue(1,"it's zero"),cue(1,'So what')
    board(110,250,46,.1,[('b6','e3',TX['green'],m)]); bx(620,250,470,120,'model: a move','green',46,None,m); bx(1330,250,470,120,'program: answer','blue',46,None,u); arrow((1100,285),(1320,285),u-.2,INK,6); arrow((1320,335),(1100,335),u+.5,INK,6)
    for k in range(3): pulse([(1100,285),(1320,285),(1320,335),(1100,335)],u+1+k*.9,u+1.9+k*.9,TX['yellow'],12)
    for y,R_,r,c,tt,rt in ((490,(1,1,1),'reward 1','green',w,o),(700,(1,0),'reward 0','red',z,zz)):
        for i,v in enumerate(R_): mark(700+i*230,y+50,v,tt+i*.35,48); i and line([(755+(i-1)*230,y+50),(645+i*230,y+50)],MUT,6,ez(tt+i*.35))
        arrow((770+230*(len(R_)-1),y+50),(1360,y+50),rt-.1); label(1580,y+68,r,rt,c,60)
    pulse([(110,860),(1800,860)],q,q+2.2,TX['blue'],15)
def s06(b):
    F=chart(330,770,1330,270,'how well it guesses the next move, after reading','score after practice',.1,[('badly',.1),('very well',.88)],None); D=((.08,.10),(.18,.15),(.3,.24),(.42,.33),(.54,.46),(.65,.57),(.76,.72),(.88,.86)); t=cue(0,'you can measure'); o=cue(0,'Each dot'); h,q=cue(1,'the higher'),cue(1,"Reading also")
    label(1390,420,'one dot: a model',o,'purple',44,'l',440); C_=[F(i/20,.07+.92*(i/20)**1.42) for i in range(1,20)]; curve(C_,P['purple'][1],h-.4,1.6,8);
    for i,(x,y) in enumerate(D):
        with al(ez(t+i*.25)): dot(*F(x,y if G_()>h-.4 else y),20,TX['purple'])
    pulse([F(x,y) for x,y in D],o+1.2,o+3.4,INK,13); label(1390,520,'better reading,',h,'yellow',44,'l',440); label(1390,580,'higher score',h+.4,'yellow',44,'l',440); pulse(C_,q,q+2.4,INK,15); pulse(C_,h+1.4,h+3,INK,13); note('A sketch of Figure 3, not the exact points.')
LN=(('read little',.12,.16,'gray'),('read a lot',.44,.46,'red'))
def lines2(F,T,x):
    for (n,a,k,c),t in zip(LN,T): series(F,[(.03,a),(.95,a+k)],c,t,1.6,lw=9); label(x,F(0,a+k)[1]+14,n,t+1,c,48,'l',430)
def s07(b):
    F=chart(300,770,1290,270,'practice','puzzle score',.1,None,None); a,c=cue(0,'This model'),cue(0,'With more'); u,h,f,q=cue(1,'This one'),cue(1,'It starts'),cue(1,'it also'),cue(1,"But the order"); lines2(F,(a+.3,u),1340)
    pulse([F(.03,.12),F(.95,.28)],c,c+2,INK,14); x,y=F(.03,.44)
    with al(ez(h)): line([F(.03,.16),F(.03,.41)],TX['purple'],9); dot(x,y,20,TX['purple'])
    label(x+40,F(0,.30)[1]+10,'better start',h,'purple',46,'l',400); label(F(.68,0)[0],F(0,.60)[1]+30,'faster',f+.2,'red',46,'l',300); pulse([F(.03,.44),F(.95,.90)],f,f+1.8,INK,14); pulse([F(.03,.44),F(.95,.90)],q,q+2.2,TX['yellow'],15); note('A sketch. Each step to the right is ten times more practice.')
def s08(b):
    st,ad,sm=cue(0,'a start'),cue(0,'what practice'),cue(0,'And practice'); Y=800; H_=lambda v:(v-30)*11
    if G_()<b[1]-.05:
        pulse([(1000,610),(1250,610)],ad+.6,sm+.3,INK,13); pulse([(1000,610),(1790,610)],sm+2.0,sm+4.4,INK,13)
        bx(130,430,300,150,'score','gray',58,None,.4); label(490,525,'=',st-.2,INK,64); bx(550,430,330,150,'start','purple',58,None,st); label(940,525,'+',ad-.1,INK,64)
        for i in range(3): bx(1000+i*270,430,250,150,'gain','red',56,None,ad+i*.3 if i==0 else sm+.4+i*.5)
        for i in range(3): label(1125+i*270,650,'10 ×',sm+.6+i*.5,'green',46); arrow((1040+i*270,700),(1210+i*270,700),sm+.6+i*.5,TX['green'],6)
        label(1395,770,'more practice',sm+1,'green',50); label(715,650,'from reading',st+.4,'purple',46)
    else:
        q=cue(2,'So how'); line([(110,Y),(1810,Y)],MUT,4)
        pulse([(170,905),(870,905)],cue(1,'A hundred')+1,b[2]-.4,INK,13)
        for g,(n,a,k,T) in enumerate((('read little',40,5,(b[1]+.2,cue(1,'Ten times'),cue(1,'A hundred'))),('read more',45,10,(cue(2,'It starts'),cue(2,'each gain'),cue(2,'each gain')+.8)))):
            x0=170+g*880; label(x0+350,280,n,T[0]-.2 if g==0 else b[2]+.1,('gray','yellow')[g],52,w=700)
            for i in range(3):
                x=x0+i*245; t=T[i]
                with al(ez(t)):
                    box(x,Y-H_(a),210,H_(a),P['purple'][1],None,0,6)
                    for j in range(i): h=k*11; box(x,Y-H_(a+k*(j+1)),210,h-5,P['red'][1],None,0,6)
                label(x+105,Y-H_(a+k*i)-18,str(a+k*i),t+.2,INK,50); label(x+105,Y+60,('start','10 ×','100 ×')[i],t,'green' if i else 'purple',44)
        pulse([(1050,905),(1750,905)],q,q+2.4,TX['yellow'],14); note('The numbers are an example. The bars start at 30.',925)
def s09(b):
    s,f=cue(0,'With a small'),cue(0,'about a fifth'); l,c,m,q=cue(1,'With a much'),cue(1,"it's more"),cue(1,'the bigger'),cue(1,'But what')
    bar(110,330,760,140,.20*ez(f,.9),s); label(110,290,'small budget, small model',s,'blue',48,'l'); label(110+760*.9,545,'20%',f+.4,'green',56); label(110+760*.4,545,'reading',s+.4,'blue',48)
    bar(110,680,1700,140,.28*ez(c,.9),l); label(110,640,'large budget, large model',l,'blue',48,'l'); label(110+1700*.86,890,'28%',c+.4,'green',56); label(1270,420,'practice',f+.6,'green',54); arrow((1120,405),(885,405),f+.6,TX['green'],6); glow(110+1700*.72-8,672,1700*.28+16,156,m); pulse([(110,850),(1810,850)],q,q+2.4,TX['yellow'],14); note('Models with 50 and 680 million weights. The lengths of the bars are a sketch.')
def s10(b):
    l,g,w=cue(0,'If the model')-1.2,cue(0,'practice brings'),cue(0,'So with little'); e,p,q=cue(1,'After enough'),cue(1,'more practice'),cue(1,"The authors"); Y=640
    for x,n,h,k,c,tt,u in ((250,'read too little',90,40,'gray',l,g),(1070,'read enough',220,130,'blue',e,p)):
        with al(ez(tt)): box(x,Y-h,600,h,P['blue'][1],None,0,8)
        with al(ez(u)): z=ez(u,.9); box(x,Y-h-6-k*z,600,k*z,P['green'][1],None,0,8)
        label(x+300,Y-h-k-30,('small gain','larger gain')[x>300],u+.4,'green',48); label(x+300,Y+65,n,tt,c,50)
    label(110,815,'little computing:',w,'yellow',46,'l'); bar(560,770,1250,70,.05,w+.3); pulse([(560,870),(1810,870)],w+1,w+3,INK,13); pulse([(110,870),(1810,870)],q,q+2.6,TX['yellow'],14); note('A sketch. The heights and the split are not exact.')
def favs(L,t,u,rc):
    "favorite moves of the model: the bars change from before to after practice; the right move is gold"
    q=ez(u,1.0)
    for i,(m,v0,v1,r) in enumerate(L):
        y=360+i*150; label(660,y+50,m,t+i*.25,'gold' if r else INK,50,'l')
        with al(ez(t+i*.25)): box(960,y,840,70,P['gray'][0],None,0,30); box(960,y,max(60,840*lerp(v0,v1,q)*ez(t+.2+i*.25,.7)),70,P['gold' if r else 'gray'][1],None,0,30)
        if G_()>u: 
            with al(q): line([(960+840*v0,y-8),(960+840*v0,y+78)],INK,5)
    if G_()<u: label(1380,310,'before practice',t,'red',48)
    else: label(1380,310,'after practice',u,'green',48)
def s11(b):
    e,t,r=cue(0,'This is'),cue(0,'Before practice'),cue(0,'the right move'); u,s,q=b[1],cue(1,'makes stronger'),cue(1,"But practice"); board(110,265,62,.1,[('h4','h2',TX['gold'],r)]); label(358,840,'easy puzzle',e,'blue',50); favs([('h4 → h2',.66,.92,1),('h4 × d8',.6,.18,0),('g7 × d4',.42,.18,0)],t,u,1); glow(640,345,1175,100,r+.2,'gold'); pulse([(960,452),(1500,452)],r+1,r+2.6,INK,12); pulse([(960,452),(1700,452)],u+1,u+2.6,INK,12); label(1230,840,'a favorite gets stronger',s,'gold',52); pulse([(660,870),(1800,870)],q,q+2.2,TX['yellow'],14); note('Example from Figure 1. Only the moving piece is drawn. White line: before practice.')
def s12(b):
    t,r=cue(0,'on this hard'),cue(0,'the model almost'); u,d=cue(0,'After practice'),cue(0,'The authors'); rr,h,q=cue(1,'It stays'),cue(1,"it's more"),cue(1,'How do')
    board(110,265,62,.1,[('b6','e3',TX['gold'],r)]); label(358,840,'hard puzzle',t,'red',50); favs([('b6 × f2',.52,.18,0),('b6 → b4',.42,.18,0),('b6 → e3',.05,.6,1)],t+.4,u,1); glow(640,645,1175,100,r+.2,'gold'); pulse([(960,755),(1460,755)],u+1.1,d,INK,12); pulse([(960,755),(1460,755)],d+.8,d+2.6,INK,12); label(1230,825,'tail discovery',d,'gold',56); label(1230,890,'at most 5% of the puzzles',rr,INK,44); pulse([(110,872),(606,872)],h,h+1.8,INK,13); pulse([(660,755),(1800,755)],q,q+2.2,TX['yellow'],14); note('Example from Figure 1. White line: before practice.')
def s13(b):
    if G_()<b[2]-.05:
        L=open('src_code/policy_analysis_lib.py').read().split('\n'); n=[i+1 for i,l in enumerate(L) if 'cat = "tail_discovery" if' in l][0]
        a,s,g=cue(0,'Was the right'),cue(0,'is it still'),cue(0,'If its chance'); o,v,d,q=cue(1,'Is it only'),cue(1,'was it very'),cue(1,"Then it's"),cue(1,'And if')
        cf('policy_analysis_lib.py',90,455,1740,[(n-4,n-2)],[((n-4,),a,g),((n-3,n-2),g,b[1]-.2)],sz=30)
        with al(ez(o-.2)): cf('policy_analysis_lib.py',90,675,1740,[(n-1,n)],[((n-1,),o,v),((n,),v,99)],sz=30)
        pulse([(110,440),(830,440)],g+.9,g+2.6,INK,13)
        for x,nm,vs,tt in ((110,'stronger',(1,1),a),(1000,'tail discovery',(0,1),o)):
            label(x+110,290,'before',tt,INK,42); mark(x+110,370,vs[0],tt+.3,46); arrow((x+190,370),(x+300,370),tt+.6); label(x+380,290,'after',tt+.5,INK,42); mark(x+380,370,vs[1],(s if x==110 else tt)+.6,46)
        label(620,388,'stronger',g,'gold',52,'l',300); label(1500,388,'tail discovery',d,'gold',50,'l',360); pulse([(110,875),(1810,875)],q,q+2.4,TX['yellow'],14); note('sft: before practice, rl: after practice. The mark says: is the right move in the top three?')
    else:
        t,s,h,q=cue(2,'Sometimes'),cue(2,'even stronger'),cue(2,'On the hardest'),cue(2,'So what'); z=ez(s-.4,1.0)
        for i,(m,v0,v1,c) in enumerate((('wrong move',.45,.85,'red'),('right move',.05,.03,'gold'))):
            y=290+i*120; label(110,y+52,m,t+i*.4,c,50,'l')
            with al(ez(t+i*.4)): box(500,y,1300,74,P['gray'][0],None,0,30); box(500,y,max(60,1300*lerp(v0,v1,z)),74,P[c][1],None,0,30); line([(500+1300*v0,y-8),(500+1300*v0,y+82)],INK,5,z)
        label(960,600,'on the hardest puzzles',h,INK,50)
        for i,(m,v,c,s_) in enumerate((('wrong gets stronger',.19,'red','about 19%'),('tail discovery',.047,'gold','about 5%'))):
            y=650+i*105; label(110,y+50,m,h+.3+i*.7,c,46,'l',540)
            with al(ez(h+.3+i*.7)): box(680,y,3800*v*ez(h+.4+i*.7,.8),70,P[c][1],None,0,10)
            label(710+3800*v,y+50,s_,h+.8+i*.7,c,46,'l',400)
        pulse([(110,870),(1810,870)],q,q+2.2,TX['orange'],14); note('Upper bars: an example. Lower bars: read off Figure 5, last step.')
def tree(x,y,W,t,n,c):
    with al(ez(t)): dot(x,y,28,INK)
    for i in range(n):
        yy=y+(i-(n-1)/2)*W; q=ez(t+.2+i*.2)
        if q>0:
            line([(x+30,y),(x+170,yy)],P[c][1],7,q)
            for d in range(3):
                with al(ez(t+.4+i*.2+d*.12)): dot(x+190+d*150,yy,21,P[c][1]); d and line([(x+210+(d-1)*150,yy),(x+170+d*150,yy)],P[c][1],7)
def s14(b):
    u,m,f=cue(0,'After practice'),cue(0,'more different'),cue(0,"But it doesn't"); w,s,q=cue(1,'When a puzzle'),cue(1,'it still'),cue(1,"And then"); label(420,275,'before',.2,INK,50); tree(170,500,150,.3,2,'orange'); label(1300,275,'after practice',u,'green',50); tree(1050,500,72,u+.2,6,'green')
    line([(1010,300),(1010,700)],TX['green'],9,ez(m)); label(990,515,'wider',m,'green',48,'r',200); arrow((1080,745),(1560,745),f,TX['yellow'],8); arrow((1080,745),(1100,745),99); label(1320,810,'not deeper',f+.2,'yellow',50)
    for i in range(7):
        with al(ez(w+i*.12)): dot(170+i*85,785,24,P['orange' if i<5 else 'red'][1]); i and line([(195+(i-1)*85,785),(145+i*85,785)],MUT,5)
    label(425,865,'more than 5 moves: hard',s,'red',48,w=720); pulse([(1080,870),(1800,870)],q,q+2,TX['yellow'],14); note('A sketch.')
def s15(b):
    m,s,l,q=cue(0,'with math'),cue(0,'they save'),cue(0,'others a lot'),cue(1,'So how')
    board(110,235,22,.1,[('b6','e3',TX['green'],.1)]); label(330,340,'chess',.2,INK,54,'l'); arrow((560,322),(740,322),m-.3)
    for i in range(3): page(780+i*150,240,130,170,m+i*.15,'blue',6,i)
    label(1270,340,'math',m+.2,'blue',54,'l')
    if G_()<b[1]-.05:
        r=cue(0,'the model reads'); line([(130,610),(130+1660*ez(r,2.4),610)],P['blue'][1],14)
        for i in range(14):
            with al(ez(s+i*.1)): dot(170+i*121,610,20,TX['orange'])
        label(960,560,'14 saved copies',s+.4,'orange',50); label(130,710,'read little',cue(0,'Some have'),'gray',50,'l'); label(1790,710,'read a lot',l,'red',50,'r'); label(130,775,'10 billion tokens',cue(0,'Some have')+.3,INK,42,'l'); label(1790,775,'200 billion',l+.3,INK,42,'r')
        pulse([(130,610),(1790,610)],s+1.6,l+1.8,INK,14)
    else:
        F=chart(330,810,1290,480,'practice','math score',b[1],None,None); g,f=cue(1,'more reading'),cue(1,'and faster'); lines2(F,(cue(1,'Then the'),g-.3),1340); pulse([F(.03,.44),F(.95,.90)],f,f+1.6,INK,14); pulse([F(.03,.44),F(.95,.90)],q,q+2.4,TX['yellow'],15); note('A sketch of Figure 6. Each copy first studies worked solutions.')
def s16(b):
    a,s,m,q=cue(0,'every move'),cue(0,'The models'),cue(0,'And math'),cue(0,'So with'); board(120,270,48,.1,[('b6','e3',TX['green'],.3)]); mark(504,300,1,a,46); label(312,740,'every move',a,'yellow',48); label(312,800,'can be checked',a+.2,'yellow',48)
    dots5(720,470,s,'purple',.8,.15); label(900,740,'at most',s+.4,'purple',48); label(900,800,'1 billion weights',s+.6,'purple',48); 
    for i in range(3): page(1440+i*24,330+i*24,210,270,m+i*.1,'blue',7,i)
    label(1580,740,'math:',m+.2,'blue',48); label(1580,800,'one case',m+.4,'blue',48); pulse([(110,860),(1810,860)],q,q+3,TX['yellow'],15)
def s17(b):
    g,f,m,h=cue(0,'reading sets'),cue(0,'how fast'),cue(0,'With more'),cue(1,'on hard'); s=lerp(.20,.28,ez(m+.4,1.4)); bar(110,300,1700,130,s,.1); label(110,270,'reading',.2,'blue',50,'l'); label(1810,270,'practice',.3,'green',50,'r')
    bx(110,490,800,120,'sets the level','purple',52,None,g+.3); bx(1010,490,800,120,'sets the speed','red',52,None,f); arrow((300,440),(300,482),g+.2,TX['blue'],6); path([(700,440),(700,460),(1200,460),(1200,482)],f-.2,TX['blue'],6)
    x=110+1700*(1-s)
    with al(ez(m)): box(x-6,292,1700*s+12,146,None,TX['yellow'],5,14)
    label(110,700,'more computing: more practice',m+.4,'green',50,'l'); label(110,790,'hard puzzles: rare moves come out',h,'gold',50,'l'); 
    with al(ez(h)): box(1190,740,620,64,P['gray'][0],None,0,30); box(1190,740,lerp(60,430,ez(h+1,1.4)),64,P['gold'][1],None,0,30)
    label(960,890,'arxiv.org/abs/2607.16097',cue(1,'almost never'),TEAL,40)
