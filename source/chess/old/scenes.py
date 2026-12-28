import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('blue','#1B3150','#4A86C5','#9CC8F2'); color('orange','#452C18','#D07A3A','#F5B688'); color('green','#1C3A20','#4E9A4B','#97DB93'); color('red','#451E22','#C7505A','#F59AA2'); color('purple','#2F2850','#7562B5','#BBAEF2'); color('gold','#40340F','#D3A73A','#F2D074')   # as in Figure 1: blue = reading, orange = written thoughts, green = practice, purple = level, red = speed
CH=['1 Introduction','2 The chess world','3 Level and speed','4 What RL changes','5 Math','7 Conclusion']
kit.SEC={0:'#DDE1E8',1:TX['blue'],2:TX['purple'],3:TX['green'],4:TX['orange'],5:TX['yellow']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Reading and practice'),'s02':(1,'Section 2','Why chess?'),'s03':(1,'Section 2.1','Step 1: read games'),'s04':(1,'Section 2.2','Step 2: study written thoughts'),'s05':(1,'Section 2.3','Step 3: practice on puzzles'),'s06':(2,'Section 3','Reading sets the level'),'s07':(2,'Section 3','Reading also sets the speed'),'s08':(2,'Section 3.3','A start and a step'),'s09':(2,'Section 3.3','The best split'),'s10':(2,'Section 3.2','Don’t start too early'),
's11':(3,'Section 4.1','Easy puzzles: make it stronger'),'s12':(3,'Section 4.1','Hard puzzles: find rare moves'),'s13':(3,'Section 4.1','How they count it'),'s14':(3,'Section 4.2','Wider, but not deeper'),'s15':(4,'Section 5','A language model for math'),'s16':(5,'Appendix A','Limits'),'s17':(5,'Section 7','In short')}
FIG={'s03':'Figure 1a','s04':'Figure 1a','s05':'Figure 1a','s06':'Figure 1b','s07':'Figure 1b','s08':'Equation 10','s09':'Figure 4','s10':'Figure 2','s11':'Figure 1c','s12':'Figure 1c','s15':'Figure 6'}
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
def tok(x,y,L,c,t,w=120,h=70,sz=36):
    for i,s in enumerate(L): bx(x+i*(w+14),y,w,h,s,c,sz,None,t+i*.12)
def s00(b):
    title_slide(b[0],['Understanding Reasoning','from Pretraining','to Post-Training'],[],'Jingyan Shen, Ang Li, Salman Rahman, and others','NYU, Columbia University, University of Illinois  ·  July 2026',[('Paper','arxiv.org/abs/2607.16097'),('Code','github.com/pavelslab-nyu/pre2post-chess')])
    board(1340,250,52,-9,[('b6','e3',TX['green'],-9)])
def s01(b):
    t,u,v=cue(0,'First comes'),cue(0,'Later comes'),cue(1,'So it'); bx(170,330,650,250,'pretraining','blue',64,'reads a lot',.1); arrow((840,455),(1080,455),u-.2); bx(1100,330,650,250,'RL','green',64,'practices, gets rewards',u); label(960,760,'how does one change the other?',v,'yellow',56)
def s02(b):
    board(150,250,68,.1,[('g1','f3',TX['blue'],.8)]); 
    for i,(s,w,c) in enumerate((('fixed rules','The rules','blue'),('every answer can be checked','and a program','green'),('small models are enough','And small','orange'))): bx(860,250+i*145,900,115,s,c,46,None,cue(0,w))
    label(1310,770,'5 million to 1 billion weights',cue(0,'from 5'),'gray',46)
def s03(b):
    t,u=cue(0,'the model reads'),cue(1,'the piece'); board(130,240,66,.1,[('e2','e4',TX['blue'],t),('e7','e5',TX['orange'],t+1)])
    tok(820,280,['P','e2','e4'],'blue',t+.8,150,90,46); tok(1320,280,['P','e7','e5'],'orange',t+1.4,150,90,46)
    tok(820,400,['N','g1','f3'],'blue',t+2,150,90,46); tok(1320,400,['N','b8','c6'],'orange',t+2.3,150,90,46)
    for i,(s,w) in enumerate((('piece','the piece'),('from','where it stands'),('to','where it goes'))): label(895+i*164,555,s,cue(1,w),'gray',40)
    label(1300,720,'54 billion tokens',cue(1,'54'),'yellow',58)
def s04(b):
    t,u,v=cue(0,'A model tries'),cue(0,'joined'),cue(0,'written out'); A=[(('Ng5h3','Nc6e5','Qf3xf7'),'blue',300),(('Bc1f4','Nd5xf4'),'red',455),(('Pg2g3','Qd8e7','Ke1f1'),'green',610)]
    with al(ez(.1)): dot(260,498,62,P['gray'][1])
    text(260,512,'now',42,INK,1,an='c')
    for k,(L,c,y) in enumerate(A):
        tt=t+k*.6; path([(325,498),(400,498),(400,y+43),(470,y+43)] if y!=455 else [(325,498),(470,498)],tt if k==1 else tt,P[c][1],6)
        for i,s in enumerate(L): bx(485+i*400,y,290,86,s,c,42,None,tt+.2+i*.25); i and line([(775+(i-1)*400,y+43),(885+(i-1)*400,y+43)],P[c][1],6,ez(tt+.2+i*.25))
    X=130
    for i,(s,c) in enumerate((('think:','gray'),('Ng5h3','blue'),('Nc6e5','blue'),('Qf3xf7','blue'),('next','gray'),('Bc1f4','red'),('Nd5xf4','red'),('…','gray'),('move','gold'))): bx(X+i*186,780,172,76,s,c,34,None,v+i*.12)
    note('The moves are from Figure 1.')
def s05(b):
    t,u,w=.1,cue(0,'the program'),cue(0,'If every'); z=cue(0,'With one wrong'); bx(200,270,560,170,'model plays a move','green',46,None,t); bx(1160,270,560,170,'program answers','blue',46,None,u); path([(770,320),(1150,320)],u,INK,6); path([(1150,395),(770,395)],u+.6,INK,6); label(960,480,'and so on',cue(0,'and so on'),'gray',38)
    for y,L,r,c,tt in ((560,('Qg4h4','Rg1f1','Rf1f4'),'reward 1','green',w),(720,('Qg4h4','Pc2c4'),'reward 0','red',z)):
        for i,s in enumerate(L):
            bad=s=='Pc2c4'; bx(200+i*360,y,250,96,s,'red' if bad else 'green',42,None,tt+i*.3); i and arrow((455+(i-1)*360,y+48),(550+(i-1)*360,y+48),tt+i*.3)
        label(1500,y+64,r,tt+1,c,54)
def s06(b):
    F=chart(320,760,1080,280,'how well it predicts the next move, after reading','puzzle score after practice',.1,[('badly',.08),('very well',.9)],None); t=cue(0,'That number')
    for i,(x,y) in enumerate(((.08,.10),(.18,.15),(.3,.24),(.42,.33),(.54,.46),(.65,.57),(.76,.72),(.88,.86))):
        with al(ez(cue(0,'You can')+i*.25)): dot(*F(x,y),18,TX['purple'])
    curve([F(i/20,.07+.92*(i/20)**1.42) for i in range(1,20)],P['purple'][1],t,1.6,7); label(1450,480,'each dot:',cue(0,'You can'),'gray',40,'l',400); label(1450,535,'one model',cue(0,'You can'),'gray',40,'l',400); note('A sketch of the pattern, not the paper’s exact points.')
def s07(b):
    F=chart(300,760,1000,280,'practice','puzzle score',.1,None,None)
    for n,a,k,c,w in (('read little',.12,.18,'gray',cue(0,'A model')-.4),('read more',.3,.32,'orange',cue(0,'gains more')),('read a lot',.46,.46,'red',cue(0,'gains more')+.6)): series(F,[(.03,a),(.95,a+k)],c,w,1.3); label(1370,F(0,a+k)[1]+14,n,w+.8,c,46,'l',420)
    label(1370,F(0,.92)[1]+64,'a better start',cue(0,'with a better'),'purple',36,'l',420); label(1370,F(0,.92)[1]+108,'faster progress',cue(0,'faster'),'red',36,'l',420); note('A sketch. Practice is counted in steps of ten times more.')
def s08(b):
    if G_()<b[1]-.05:
        formula(400,[('score','gray'),'=',('start','purple'),'+',('step','red'),'×',('10× more practice','green')],.3,140,54); label(560,650,'set by how well it reads',cue(0,'is a start'),'purple',42); label(1300,650,'grows with how much it read',cue(0,'plus a step'),'red',42)
    else:
        t,u=cue(1,'Then a hundred'),cue(1,'If the model'); label(960,260,'100 × more practice = 2 steps',t,'green',50); label(90,420,'read less',cue(1,'the start is'),'gray',42,'l'); formula(350,[('40','purple'),'+',('2','green'),'×',('5','red'),'=',('50','gold')],cue(1,'the start is')+.3,120,60); label(90,640,'read more',u,'gray',42,'l'); formula(570,[('40','purple'),'+',('2','green'),'×',('10','red'),'=',('60','gold')],u+.4,120,60); note('The numbers are an example.')
def s09(b):
    for y,n,v,t in ((320,'50 million weights',20,.1),(560,'680 million weights',28,cue(0,'For 680'))):
        label(150,y-20,n,t,sz=44,an='l')
        with al(ez(t)): box(150,y,1620,130,P['blue'][0],P['blue'][1],4,10); w=1620*v/100*ez(t+.6,.8); box(1770-w,y,w,130,P['green'][1],None,0,10)
        label(700,y+82,'reading',t+.3,'blue',46); label(1770-1620*v/200,y+82,f'{v}%',t+1.1,INK and sz if 0 else 'BG' and None,50) if 0 else None
        with al(ez(t+1)): text(1770-1620*v/200,y+82,f'{v}%',50,INK,1,an='c')
    label(1580,280 if 0 else 750,'practice',.9 if 0 else cue(0,'into practice'),'green',46); label(960,860,'more computing: a bigger share for practice',cue(1,'the bigger'),'yellow',50)
def s10(b):
    t,u=cue(0,'If the model'),cue(0,'So at first')
    for x,n,h,g,c,tt in ((330,'read little',110,40,'gray',t),(1080,'read a lot',265,140,'gray',t+.9)):
        with al(ez(tt)): box(x,700-h,500,h,P['blue'][1],None,0,8); text(x+250,700-h/2+14,'reading',40,INK,1,an='c')
        with al(ez(tt+.6)): box(x,700-h-6-g*ez(tt+.6,.8),500,g*ez(tt+.6,.8),P['green'][1],None,0,8)
        label(x+250,700-h-g-30,'+ practice',tt+1,'green',40); label(x+250,765,n,tt,sz=46)
    label(960,870,'first read, then practice',u,'yellow',52); note('A sketch. The heights are not exact.')
def moves(x,y,L,t,c,star):
    for i,(m,v) in enumerate(L):
        s=m==star; label(x,y+i*85+40,m,t+i*.1,'gold' if s else None,46,'l') if s else label(x,y+i*85+40,m,t+i*.1,sz=46,an='l')
        with al(ez(t)): box(x+250,y+i*85+5,400,44,P['gray'][0],None,0,22); box(x+250,y+i*85+5,max(44,400*v*ez(t+.3,.8)),44,P[c][1],None,0,22)
def pair(A,B,st,t,u,f,g):
    board(110,265,54,.1,[(f,g,TX['green'],u)]); label(1000,290,'before practice',t,'red',44); moves(620,330,A,t,'red',st); label(1000,630,'after practice',u,'green',44); moves(620,670,B,u,'green',st)
    label(330,760,'gold: the right move',t+.4,'gold',38)
def s11(b): pair([('h4 → h2',.66),('h4 × d8',.6),('g7 × d4',.42)],[('h4 → h2',.92),('h4 × d8',.18),('g7 × d4',.18)],'h4 → h2',cue(0,'On easy'),cue(0,'Practice makes'),'h4','h2'); label(1600,480,'already a favorite',cue(0,'the right move'),'gold',40,w=420); label(1600,790,'now much stronger',cue(0,'much more'),'green',40,w=420); note('Example from Figure 1. Only the moving piece is drawn.')
def s12(b): pair([('b6 × f2',.52),('b6 → b4',.42),('b6 → e3',.05)],[('b6 → e3',.6),('b6 → b4',.18),('b6 × f2',.18)],'b6 → e3',cue(0,'On hard'),cue(0,'After practice'),'b6','e3'); label(1600,535,'below 5%',cue(0,'less than'),'gold',46,w=420); label(1600,750,'tail discovery',cue(0,'tail discovery'),'green',46,w=420); note('Example from Figure 1. Only the moving piece is drawn.')
def s13(b):
    if G_()<b[1]-.05:
        L=open('src_code/policy_analysis_lib.py').read().split('\n'); n=[i+1 for i,l in enumerate(L) if 'cat = "tail_discovery" if' in l][0]; cf('policy_analysis_lib.py',90,360,1740,[(n-1,n)],[((n-1,),cue(0,'Is the right'),cue(0,'And was')),((n,),cue(0,'And was'),99)],sz=27); label(960,270,'not in the top 3 before, but now it is',cue(0,'Is the right'),'green',46); label(960,650,'and its chance was below 5%',cue(0,'And was'),'gold',46); note('eps_tail is 0.05, and top_k is 3.')
    else:
        t=cue(1,'Sometimes'); label(960,270,'the bad case',b[1]+.1,'red',50)
        for x,n,v,w,tt in ((230,'before',.45,.05,t),(1060,'after practice',.85,.03,t+1.4)):
            label(x+315,370,n,tt,'gray',44)
            for i,(m,q,c) in enumerate((('wrong move',v,'red'),('right move',w,'gold'))):
                label(x+250,y:=460+i*120,m,tt,sz=42,an='r'); 
                with al(ez(tt)): box(x+275,y-36,400,50,P['gray'][0],None,0,25); box(x+275,y-36,max(50,400*q*ez(tt+.3,.8)),50,P[c][1],None,0,25)
        label(960,760,'more common on hard puzzles',cue(1,'That also'),'red',50); note('The bars are an example.')
def tree(x,y,W,t,n,c):
    with al(ez(t)): dot(x,y,26,P['gray'][1])
    for i in range(n):
        yy=y+(i-(n-1)/2)*W; q=ez(t+.2+i*.12)
        if q>0:
            line([(x+30,y),(x+170,yy)],P[c][1],6,q)
            for d in range(3):
                with al(ez(t+.4+i*.12+d*.1)): dot(x+190+d*150,yy,20,P[c][1]); d and line([(x+210+(d-1)*150,yy),(x+170+d*150,yy)],P[c][1],6)
def s14(b):
    t,u=.2,cue(0,'After practice'); label(480,260,'before',t,'gray',46); tree(230,520,130,t,2,'orange'); label(1400,260,'after practice',u,'green',46); tree(1130,520,84,u,6,'green'); label(1400,800,'more different moves',cue(0,'more different'),'green',44); label(1400,860,'not further ahead',cue(0,'further ahead'),'yellow',44); label(480,830,'more than 5 moves: still hard',cue(0,'Lines of'),'red',42,w=800); note('A sketch.')
def s15(b):
    t=cue(0,'save it'); label(960,270,'a language model reads math texts',cue(0,'The authors'),'blue',48); line([(150,470),(150+1620*ez(.3,1.2),470)],P['blue'][1],12)
    for i in range(14):
        with al(ez(t+i*.08)): dot(170+i*122,470,19,TX['orange'])
    label(200,550,'10 billion tokens',t,'gray',38,w=400) if 0 else label(110,550,'10 billion tokens',t,'gray',38,'l'); label(1790,550,'200 billion',t+1,'gray',38,'r'); label(960,550,'14 saved points',t+.5,'orange',42)
    u=cue(1,'more reading gives'); bx(230,660,700,150,'better score after practice','purple',44,None,u); bx(990,660,700,150,'faster progress','red',44,None,cue(1,'and faster'))
def s16(b): limits([('Chess is a narrow world','Every answer can be checked. Many real tasks aren’t like that.' if 0 else 'Every answer can be checked, and it’s either right or wrong.',.1,'yellow'),('Small models','At most one billion weights.',cue(0,'The models'),'orange'),('One case for math','The authors call it a case study.',cue(0,'And for math'),'purple')])
def s17(b):
    for i,(s,c,t) in enumerate((('reading sets the level','purple',.3),('reading also sets how fast practice helps','red',cue(0,'and it also')),('more computing: more practice','green',cue(1,'With more')),('hard problems: practice finds rare moves','gold',cue(1,'And on hard')))): bx(260,235+i*155,1400,125,s,c,48,None,t)
    label(960,895,'arxiv.org/abs/2607.16097',cue(1,'almost never'),TEAL,38)
