import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
color('slate','#2F3B4E','#8FA6C4','#B9CBE3'); color('teal','#16403A','#4FB09F','#7FD3C4'); color('gold','#40351A','#DDB04A','#F0CC78'); color('peach','#44301F','#E0935E','#F2B78C'); color('blue','#1B3050','#4F86D8','#8FB6F2')
# slate = shared part, blue = the question, yellow = loop, green = step and suggestion, purple = where am I, teal = one loop, gold = four loops
CH=['Introduction','Architecture','Training recipe','Depth distillation','Results']
kit.SEC={0:'#DDE1E8',1:TX['slate'],2:TX['peach'],3:TX['purple'],4:TX['gold']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(0,'Introduction','A question that needs more thought'),'s02':(1,'Architecture','Only the middle part repeats'),'s03':(1,'The loop update','The question stays in sight'),'s04':(1,'The loop update','Part of the way'),'s05':(1,'Loop conditioning','Which loop is this?'),
's06':(2,'Pretraining','Short first, then mixed'),'s07':(2,'Reinforcement learning','Practice, and a gap'),'s08':(3,'Depth distillation','A teacher inside'),'s09':(3,'Depth distillation','A lesson, word by word'),'s10':(3,'Depth distillation','What the lessons changed'),'s11':(4,'Results','How many loops?'),'s12':(4,'Summary','What to remember')}
FIG={'s02':'Drawn from Figure 5','s10':'From Figures 6 and 7'}
def mark(x,y,ok,t,k=1.0):
    c=TX['green' if ok else 'red']
    if ok: line([(x-22*k,y),(x-5*k,y+18*k),(x+24*k,y-22*k)],c,9*k,ez(t,.3))
    else: line([(x-20*k,y-20*k),(x+20*k,y+20*k)],c,9*k,ez(t,.3)); line([(x+20*k,y-20*k),(x-20*k,y+20*k)],c,9*k,ez(t+.1,.3))
def loops(x,base,w,n,t,c='slate',h=52,g=9,every=.1):
    "n equal blocks on top of each other: n loops"
    for i in range(n):
        with al(ez(t+i*every,.3)): box(x,base-(i+1)*(h+g)+g,w,h,P[c][0],P[c][1],4,9)
def ring(x0,x1,y,top,t,lw=9,c='yellow'):
    "loop arrow over the top, from the right end x1 back to the left end x0"
    path([(x1,y),(x1,top),(x0,top),(x0,y)],t,TX[c],lw)
def s00(b):
    title_slide(b[0],['Dory 2.0'],['A Looped Language Model','That Teaches Itself'],'Faisal Ladhak, Shantanu Acharya, and others','NVIDIA  ·  December 2026',[('Page','research.nvidia.com/labs/nemotron/dory2.0')])
    loops(1390,690,330,4,-1,h=74,g=14); line([(1385,390),(1310,390),(1310,650),(1380,650)],TX['yellow'],9,1,True)
def bubble(x,y,w,h,L,t,c='gray',sz=46):
    with al(ez(t)):
        box(x,y,w,h,P[c][0],P[c][1],4,26)
        for i,l in enumerate(L): text(x+w/2,y+h/2-(len(L)-1)*29+i*58+16,l,sz,INK,1,an='c')
def s01(b):
    if G_()<b[1]-.05:
        q,a,r,o=cue(0,"what's two"),cue(0,'You answer'),cue(0,'Then comes'),cue(0,'Now you go')
        person(960,650,84,.1,'orange')
        with until(r+.1): bubble(170,400,420,150,['2 + 2 = ?'],q,'blue',62); bubble(1330,400,300,150,['4'],a,'green',72); arrow((1085,560),(1310,490),a-.1,TX['green'],7)
        bubble(110,400,560,250,['four legs','can’t walk','you eat on it'],r+.3,'blue',50)
        W=[('a horse?','gray'),('a chair?','gray'),('a table!','green')]; st=1.45
        for i,(s,c) in enumerate(W): bubble(1290,300+i*170,380,140,[s],o+.2+i*st,c,60); mark(1750,370+i*170,i==2,o+.8+i*st,1.5)
        for i in range(3): pulse([(1070,470),(1040,340),(880,340),(850,470),(960,520),(1070,470)],o+i*st,o+(i+1)*st,TX['yellow'],16)
        path([(1070,470),(1040,340),(880,340),(850,470)],o,TX['yellow'],9); label(960,300,'again and again',o+.5,'yellow',48)
    else:
        w=cue(1,'every word'); q=cue(1,'So how'); y=520
        bx(110,y-60,250,120,'riddle','blue',50,None,b[1])
        for i in range(12):
            with al(ez(b[1]+.1+i*.05)): box(470+i*84,y-130,56,260,P['gray'][0],P['gray'][1],4,9)
        arrow((375,y),(455,y),b[1]+.3); arrow((1475,y),(1555,y),b[1]+.7); bx(1570,y-60,260,120,'next word','green',46,None,b[1]+.8)
        pulse([(375,y),(1560,y)],w,w+2.4,TX['yellow'],22); label(960,320,'one path, once',cue(1,'just once')-.5,'gray',52)
        with al(ez(q)): line([(1420,y+150),(1420,y+240),(510,y+240),(510,y+160)],TX['yellow'],8,1,True,[18,16])
        label(960,y+320,'again?',q+.3,'yellow',56); pulse([(1420,y+150),(1420,y+240),(510,y+240),(510,y+160)],q+.6,q+2.8,TX['yellow'],16)
NL=(14,24,14); XS=[]
def slabs(y,h,t,tc=-1,every=.02,dim=1):
    "52 layers, one bar each. From second tc on they are three groups"
    k=ez(tc,.8); n=0
    for g,(m,c) in enumerate(zip(NL,('blue','slate','peach'))):
        for i in range(m):
            x=146+n*31.5+(g-1)*36*k
            with al(ez(t+n*every,.2)): box(x,y,23,h,mix(P['gray'][0],P[c][0],k),mix(P['gray'][1],P[c][1],k),3,5)
            n+=1
GX=((110,542),(587,1334),(1379,1811))   # left and right end of each group
def s02(b):
    y=420; h=230; tc=cue(0,'they form'); slabs(y,h,.1,tc)
    e=cue(0,'Each layer'); pulse([(135,535),(1785,535)],e-1.3,e+1.9,INK,18)
    ts=[cue(0,'an input'),cue(0,'a shared'),cue(0,'and an output')]
    for (a,z),s,n,c,t in zip(GX,('input part','shared part','output part'),NL,('blue','slate','peach'),ts): label((a+z)/2,730,s,t,c,50,w=440); label((a+z)/2,785,f'{n} layers',t+.4,'gray',38)
    o=cue(1,'But the shared'); 
    for (a,z),t in ((GX[0],cue(1,'The input')),(GX[2],cue(1,'the output'))): label((a+z)/2,385,'once',t,'gray',46)
    if G_()>b[1]-.1:
        ring(600,1322,410,300,o); label(961,275,'loop',cue(1,'Each run'),'yellow',52); p=cue(1,'up to four')
        pulse([(115,535),(580,535)],o-1.5,o-.2,INK,18)
        for i in range(4):
            pulse([(600,535),(1322,535)],o+i*1.0,o+.75+i*1.0,TX['yellow'],20)
            if i<3: pulse([(1322,410),(1322,300),(600,300),(600,410)],o+.75+i,o+1.0+i,TX['yellow'],20)
        pulse([(1385,535),(1805,535)],o+4.0,o+5.2,INK,18)
    if G_()>b[2]-.1:
        for i in range(3): pulse([(600,535),(1322,535),(1322,300),(600,300),(600,410)],b[2]+i*1.7,b[2]+1.6+i*1.7,TX['yellow'],20)
        q=cue(2,'you pick'); label(400,880,'you pick:',q,'yellow',50,'r')
        for i in range(4): bx(450+i*330,825,290,84,f'{i+1} loop'+('s' if i else ''),'teal' if i==0 else 'gold' if i==3 else 'gray',42,None,q+.3+i*.3)
    pulse([(300,905),(1620,905)],b[2]+8.0,b[2]+10.0,TX['yellow'],12)
def s03(b):
    if G_()<b[1]-.05:
        i_,k=cue(0,'you have a first'),cue(0,'And you keep'); person(960,640,84,.1,'orange'); bubble(110,400,520,250,['four legs','can’t walk','you eat on it'],.2,'blue',50); label(370,720,'the question',.4,'blue',48)
        bubble(1290,430,420,150,['a chair?'],i_,'gray',60); label(1500,720,'first idea',i_+.3,'gray',48); path([(860,545),(660,525)],k,TX['yellow'],9); pulse([(860,545),(660,525)],k+.6,k+1.5,TX['yellow'],16)
        return
    Y=500; d,c=cue(1,'It has a draft'),cue(1,'keeps a copy'); a,s,q=cue(2,'this copy'),cue(2,'Then the shared'),cue(2,"But the model")
    bx(90,Y-75,250,150,'input part','blue',42,None,b[1]); arrow((350,Y),(440,Y),b[1]+.3); page(455,Y-85,140,170,d,'gray',4,2); label(525,Y-105,'draft',d+.1,'gray',46)
    page(145,725,140,150,c,'blue',4,1); path([(215,Y+85),(215,715)],c-.3,TX['blue'],7); label(310,850,'copy of the question',c+.3,'blue',46,'l')
    arrow((605,Y),(890,Y),b[1]+.8); pulse([(215,Y+85),(215,715)],c+1.2,c+2.2,TX['blue'],16); pulse([(215,Y+85),(215,715)],c+2.8,c+3.8,TX['blue'],16)
    with al(ez(a)): dot(745,Y,44,P['yellow'][1]); text(745,Y+21,'+',66,BG,1,an='c')
    path([(295,775),(745,775),(745,Y+58)],a,TX['blue'],8); pulse([(295,775),(745,775),(745,Y+58)],a+.8,a+2,TX['blue'],18)
    for i in range(12):
        with al(ez(b[1]+.5+i*.03)): box(905+i*37,Y-105,26,210,P['slate'][0],P['slate'][1],3,6)
    label(1125,Y+160,'shared part',b[1]+.7,'slate',46)
    arrow((1360,Y),(1450,Y),s,TX['green'],7); pulse([(800,Y),(1450,Y)],s-.3,s+1.1,TX['yellow'],18); page(1470,Y-85,140,170,s+.6,'green',4,9); label(1540,Y-105,'suggestion',s+.8,'green',46)
    ring(525,1540,Y-160,265,s+1.5); label(1035,250,'loop',s+1.8,'yellow',46); label(1700,Y+22,'?',q,'yellow',90)
def draftpage(x,y,w,h,t,ch=(),tc=0,c='gray'):
    "a text with six lines. lines in ch turn green at second tc"
    W_=(.68,.52,.66,.44,.6,.36); g=h/6.6
    with al(ez(t)):
        box(x,y,w,h,P[c][0],P[c][1],4,12)
        for i,q in enumerate(W_): box(x+w*.12,y+g*(i+.75),w*q,g*.36,mix(P['gray'][1],P['green'][1],ez(tc+.2*ch.index(i),.3)) if i in ch else P['gray'][1],None,0,6)
def s04(b):
    if G_()<b[1]-.05:
        f,l,k=cue(0,'Think of'),cue(0,'You like some'),cue(0,"but you don't")
        draftpage(150,340,360,420,.1); label(330,835,'your text',.3,'gray',50); draftpage(1410,340,360,420,f+.2,(0,1,2,3,4),-9,'green'); label(1590,835,'your friend’s version',f+.5,'green',48,w=520)
        draftpage(780,340,360,420,l,(1,3),l+.5,'yellow'); arrow((525,550),(765,550),l,TX['gray'],7); arrow((1395,550),(1155,550),l,TX['green'],7); label(960,835,'part of the way',cue(0,"It goes only") if G_()>l else 1e9,'yellow',52,w=520)
        for m in (0,1): pulse([(1395,550),(1155,550)],l+.9+m*1.8,l+2.3+m*1.8,TX['green'],15); pulse([(525,550),(765,550)],l+1.7+m*1.8,l+3.1+m*1.8,INK,15)
        return
    d,s,st,sm,la=cue(1,"here's the draft"),cue(1,"here's the sugg"),cue(1,'The draft takes'),cue(1,'For one word'),cue(1,'For another')
    for y,w,v,t in ((400,'it',.22,sm),(670,'eat',.72,la)):
        up=y==400; t0=b[1]+.05 if up else la-.7; a,z=640,1560; q=ez(st if up else t+.1,.9)*v; X=lerp(a,z,q)
        bx(110,y-60,250,120,w,'blue',52,None,t0)
        with al(ez(d if up else t0+.1)): line([(a,y),(z,y)],LINE,12); draftpage(a-160,y-70,120,140,d if up else t0+.1)
        draftpage(z+40,y-70,120,140,s if up else t0+.2,(0,1,2,3,4,5),-9,'green')
        if q>0: line([(a,y),(X,y)],TX['yellow'],14)
        for m in (0,1): pulse([(a,y),(lerp(a,z,v),y)],la+2+m*2.2,la+3.4+m*2.2,INK,12); pulse([(lerp(a,z,v),y),(z,y)],b[2]+.8+m*2.2,b[2]+2.2+m*2.2,TX['green'],12)
        with al(ez(d if up else t0+.1)): dot(X,y,30,TX['yellow'])
        label((a+lerp(a,z,v))/2+(60 if up else 0),y-60,('small step','large step')[not up],t+(0 if up else .4),'yellow',48)
    label(540,285,'draft',d,'gray',46); label(1660,285,'suggestion',s,'green',46); 
    n=cue(2,'with the same'); label(960,860,'next loop, same layers. Which loop is this?',n,'purple',50)
def s05(b):
    X=lambda i:560+i*320
    def lp(i,y,t,h=150,w=260):
        with al(ez(t)): box(X(i),y,w,h,P['slate'][0],P['slate'][1],3,14); text(X(i)+w/2,y+h/2+15,f'loop {i+1}',44,INK,1,an='c')
        if i: arrow((X(i)-52,y+h/2),(X(i)-14,y+h/2),t,MUT,5)
    if G_()<b[1]-.05:
        f,h=cue(0,'One says'),cue(0,'The other')
        for i in range(4): lp(i,300,.1+i*.15)
        line([(690,545),(1650,545)],TX['purple'],7,ez(f+.3))
        for i in range(4): arrow((690+i*320,545),(690+i*320,462),f+.5+i*.1,TX['purple'],7)
        for x,t,n in ((560,f,'how far along?'),(1240,h,'how many loops?')):
            with al(ez(t)): box(x,640,540,240,P['purple'][0],P['purple'][1],4,16); text(x+270,715,n,48,INK,1,an='c')
            line([(x+270,635),(x+270,545)],TX['purple'],7,ez(t+.2))
        with al(ez(f+.3)): box(610,790,440,34,LINE,None,0,17); box(610,790,220*ez(f+.6,1),34,TX['purple'],None,0,17)
        for i in range(4):
            with al(ez(h+.3+i*.15)): box(1300+i*108,770,90,60,TX['purple'],None,0,10)
        return
    s2,a,z4=cue(1,'the second loop'),cue(1,'If you asked for two'),cue(1,'If you asked for four'); last,hw=cue(1,"it's the last"),cue(1,"it's only half"); d=cue(1,'So the same')
    label(300,440,'you asked for 2',b[1]+.1,'yellow',46,w=400); label(300,740,'you asked for 4',b[1]+.4,'yellow',46,w=400)
    for y,n,t0,tt,s,v in ((350,2,.1,last,'the last one',1),(650,4,.4,hw,'halfway',.5)):
        for i in range(n): lp(i,y,b[1]+t0+i*.1)
        with al(ez(s2)): box(X(1)-10,y-10,280,170,None,TX['yellow'],7,18)
        w=n*320-60; q=ez(a if n==2 else z4,.8)
        with al(ez(a if n==2 else z4)): box(560,y+185,w,26,LINE,None,0,13); box(560,y+185,w*v*q,26,P['purple'][1],None,0,13)
        label(1240 if n==2 else 1190,y+(92 if n==2 else 262),s,tt,'purple',50,'l')
        for m in (0,1): pulse([(560,y+198),(560+w*v,y+198)],d+m*2,d+1.6+m*2,INK,15); pulse([(560,y+198),(560+w*v,y+198)],b[2]+.5+m*2.2,b[2]+2.3+m*2.2,TX['peach'],15)
    label(960,270,'the second loop',s2+.2,'yellow',46) if G_()<b[2] else label(960,270,'good with one loop, and with four?',b[2],'peach',50)
import random as Rn
R_=Rn.Random(4); RL=[1]*16+[R_.choice((1,2,3,4)) for _ in range(16)]
def s06(b):
    if G_()<b[1]-.05:
        f,h=cue(0,'For the first'),cue(0,'Then the number'); line([(100,790),(1820,790)],MUT,5,ez(.1)); pages(112,330,1700,130,16,.3,.2,'blue'); label(112,290,'text to read',.3,'blue',48,'l')
        for i,n in enumerate(RL): loops(122+i*53,780,40,n,f+.2+i*.12 if i<16 else h+.2+(i-16)*.15,'teal' if i<16 else 'slate',46,7,.03)
        label(525,860,'first half: one loop',f,'teal',48); label(1400,860,'second half: random, 1 to 4',h,'slate',48,w=860); return
    t,al_=cue(1,'So a tenth'),cue(1,'All chips'); st=int(max(0,min(7,(G_()-cue(1,'and they take'))/1.3+1))) if G_()>cue(1,'and they take') else 0
    pick=((3,14),(8,11),(0,17),(5,12),(9,16),(1,13),(6,18),(4,10))[st]; rr_=Rn.Random(st+2)
    for i in range(20):
        x=140+(i%10)*166; y=300+(i//10)*230; n=rr_.choice((1,2,3,4)); one=i in pick and G_()>t; n=1 if one else n; c='teal' if one else 'slate'
        with al(ez(b[1]+i*.03)): box(x,y,146,200,P['gray'][0] if not one else P['teal'][0],P[c][1],5 if one else 2,12)
        loops(x+28,y+186,90,n,b[1]+.2+i*.03,c,34,7,.02)
    label(960,265,'always one loop, in turns',t+.2,'teal',48); 
    for i in range(10): line([(213+i*166,735),(213+i*166,765)],TX['peach'],4,ez(al_+i*.04))
    line([(213,765),(1707,765)],TX['peach'],4,ez(al_)); arrow((960,765),(960,815),al_+.5,TX['peach'],6); label(960,875,'one lesson from all chips',al_+.4,'peach',52)
B0=(38.5,58.1); B1=(43.3,58.6)
def duo(v,t,x0=560,extra=None):
    "two bars: one loop and four loops"
    line([(x0-60,800),(x0+860,800)],MUT,5,ez(t[0]))
    for i,(k,c,n) in enumerate(zip(v,('teal','gold'),('one loop','four loops'))):
        x=x0+i*460; h=k*8*ez(t[i],.8)
        with al(ez(t[i])): box(x,800-h,300,h,P[c][1],None,0,10)
        label(x+150,865,n,t[i],c,50)
def s07(b):
    if G_()<b[1]-.05:
        c,h=cue(0,'can be checked'),cue(0,'The harder')
        for i in range(4):
            x=180+i*420; codecard(x,300,280,230,.1+i*.15,'blue'); mark(x+245,500,i in(0,1,3),c+i*.2,1.3); loops(x+50,850,180,i+1,h+.5+i*.4,('teal','slate','slate','gold')[i],46,8)
        label(180,600,'easy',h,'gray',46,'l'); label(1720,600,'hard',h+.2,'gray',46,'r'); arrow((330,586),(1570,586),h+.1,MUT,6); return
    a,f,o=cue(1,'This is the average'),cue(1,'With four'),cue(1,"So the strong"); duo(B0,(a,f)); line([(500,800),(1420,800)],MUT,5,ez(b[1])); label(710,800-38.5*8-24,'38.5',a+.4,'teal',56); label(1170,800-58.1*8-24,'58.1',f+.4,'gold',56)
    label(100,300,'average of 13 tests',b[1],'gray',44,'l'); path([(1010,365),(710,365),(710,412)],o,TX['purple'],8); pulse([(1010,365),(710,365),(710,412)],o+.9,o+2.2,TX['purple'],15); label(860,340,'help?',o+.3,'purple',50) 
def s08(b):
    if G_()<b[1]-.05:
        g,l,d=cue(0,'a bigger one'),cue(0,'like a student'),cue(0,'With more loops')
        dk=ez(d,.3)
        with al(1-dk):
            for x,w,h,n,t in ((400,190,170,'small model',.1),(1300,330,330,'bigger model',g)):
                with al(ez(t)): box(x-w/2,700-h,w,h,P['gray'][0],P['gray'][1],4,16)
                label(x,765,n,t,'gray',50)
        u=cue(0,'But Dory'); d=cue(0,'With more loops')
        if G_()<d+.2: strike(1100,340,400,390,u+.5)
        arrow((1080,540),(560,540),l,TX['purple'],9); label(400,300,'student',l+.1,'teal',54); label(1300,300,'teacher',l+.5,'gold',54)
        loops(300,700,200,1,d,'teal',64,12); loops(1200,700,200,4,d,'gold',64,12); label(400,765,'one loop',d+.1,'teal',50); label(1300,765,'more loops',d,'gold',50); label(850,870,'the same model',cue(0,"it's its own"),'yellow',56); return
    T=[cue(1,'Four loops teach'),cue(1,'Three teach'),cue(1,'And two')]
    for i in range(4):
        x=1420-i*430; base=545+i*98; n=4-i; c=('gold','slate','slate','teal')[i]
        loops(x,base,240,n,b[1]+i*.15,c,50,9); label(x+120,base+58,f'{n} loop'+('s' if n>1 else ''),b[1]+.1+i*.15,c,46)
        if i<3: path([(x-15,base-25),(x-95,base-25),(x-95,base+48)],T[i],TX['purple'],9) if 0 else arrow((x-18,base-30),(x-172,base+45),T[i],TX['purple'],10)
        if i<3: tz=cue(1,'This is called'); pulse([(x-18,base-30),(x-172,base+45)],tz+.8+i*.7,tz+1.5+i*.7,INK,14); pulse([(x-18,base-30),(x-172,base+45)],tz+3.4+i*.7,tz+4.1+i*.7,INK,14)
    label(110,330,'depth distillation',cue(1,'This is called'),'purple',60,'l'); label(110,400,'more loops teach fewer',cue(1,'This is called')+.5,'gray',44,'l')
WD=('it’s','maybe','a','table'); ST=(.6,.5,.7,.35); TE=(.66,.2,.72,.8)
def s09(b):
    r,m,ta,le,my,l2=cue(0,'Then the teacher'),cue(0,'For every word'),cue(1,'The teacher likes'),cue(1,'So the student'),cue(2,'The teacher likes'),cue(2,'so the student')
    X=lambda i:560+i*330
    f=G_()>b[1]-.05; tb_=f and G_()<b[2]-.05; mb=G_()>b[2]-.05 and G_()<b[3]-.05
    label(300,376,'student’s answer',.2,'teal',44,w=380)
    for i,w in enumerate(WD):
        hot=(i==3 and tb_) or (i==1 and mb); bx(X(i),310,270,110,w,'yellow' if hot else 'gray',56,None,.3+i*.35)
        for q0,dq in ((r,(m-r)/4),(m+2.6,.7),(cue(3,'The view'),.6)):
            with al(ez(q0+i*dq,.12)*(1-ez(q0+(i+1)*dq,.12))): box(X(i)-10,300,290,130,None,TX['gold'],8,18)
        with al(.3 if (tb_ or mb) and not hot else 1):
            for k,(v,c,t) in enumerate(((ST[i],'teal',m-.4+i*.15),(TE[i],'gold',m+.9+i*.3))):
                k_=v
                if k==0 and i==3: k_=lerp(v,.5,ez(le+.3,1))
                if k==0 and i==1: k_=lerp(v,.36,ez(l2+.3,1))
                h=330*k_*ez(t,.6); 
                with al(ez(t)): box(X(i)+25+k*115,820-h,100,h,P[c][1],None,0,8)
    line([(540,820),(1840,820)],MUT,5,ez(.2)); label(300,650,'how likely?',m-.4,'gray',44,w=380); label(300,730,'student',m-.3,'teal',46); label(300,800,'teacher',r,'gold',46)
    label(X(3)+135,885,'more often',le+.3,'green',48,w=300); label(X(1)+135,885,'less often',l2+.3,'red',48,w=300)
    if tb_: path([(X(3)+75,820-330*.35-14),(X(3)+75,820-330*.8-24),(X(3)+128,820-330*.8-24)],ta,TX['yellow'],6)
    if mb: path([(X(1)+75,820-330*.5-14),(X(1)+75,820-330*.5-40),(X(1)+190,820-330*.5-40),(X(1)+190,820-330*.2-16)],my,TX['yellow'],6)
    label(960,268,'no right answer needed',cue(3,'Nobody has'),'purple',50)
    note('The words and bars are an example.')
def s10(b):
    if G_()<b[1]-.05:
        o,f,g=cue(0,'With one loop'),cue(0,'With four'),cue(0,'So the quick'); duo(B0,(-1,-1)); label(100,300,'average of 13 tests',-1,'gray',44,'l')
        for i,t in enumerate((o,f)):
            x=560+i*460; h0,h1=B0[i]*8,B1[i]*8; e=ez(t+.2,1); box(x,800-lerp(h0,h1,e),300,lerp(0,h1-h0,e)+2 if e>0 else 0,TX['green'],None,0,4)
            label(x+150,800-B0[i]*8-24,f'{B0[i]}',-1,('teal','gold')[i],56) if G_()<t+.2 else label(x+150,800-h1-24,f'{B1[i]}',t+.2,'green',60)
        label(110,430,'gap before: 19.6',g,'gray',44,'l'); label(110,500,'gap after: 15.3',g+.5,'green',44,'l'); return
    w,o=cue(1,'But a few'),cue(1,'One of them')
    for k in range(4): label(940+k*230,300,f'{k+1} loop'+('s' if k else ''),b[1]+k*.05,('teal','slate','slate','gold')[k],44,w=210)
    for i,(n,D,t) in enumerate((('IFBench',(0,1,2,3),o),('GDPval',(3,),o+2.2),('τ³-Bench Banking',(0,3),o+3))):
        y=345+i*170; label(780,y+88,n,w+i*.4,INK,48,'r',640); 
        for k in range(4):
            with al(ez(w+i*.4)): box(840+k*230,y,200,140,NEU,LINE,2,12)
            if k in D: 
                with al(ez(t+k*.15)): box(840+k*230,y,200,140,P['red'][0],P['red'][1],4,12)
                line([(940+k*230,y+30),(940+k*230,y+108)],TX['red'],12,ez(t+k*.15,.4),True)
AV=(43.3,55.0,57.8,58.6)
def s11(b):
    a,l=cue(0,'The second loop'),cue(0,'After that')
    if G_()<b[1]-.05:
        line([(230,800),(1690,800)],MUT,5,ez(.1)); C=('teal','slate','slate','gold')
        for i,v in enumerate(AV):
            x=280+i*360; t=(.2,a,l+.2,l+.7)[i]; h=v*7.2*ez(t,.7); p=AV[i-1]*7.2 if i else 0
            with al(ez(t)): box(x,800-h,250,h,P[C[i]][1],None,0,10)
            if i and h>p: box(x,800-h,250,h-p,TX['green'],None,0,4)
            label(x+125,800-v*7.2-20,str(v),t+.4,C[i],54); label(x+125,865,f'{i+1} loop'+('s' if i else ''),t,C[i],48)
            if i:
                with al(ez(t)): line([(x-110,800-p),(x,800-p)],MUT,4,1,False,[12,10])
        label(230,270,'average of 13 tests',.2,'gray',44,'l'); label(1690,270,'green: what the loop adds',a+.6,'green',44,'r'); return
    if G_()<b[2]-.05:
        w,f,t=cue(1,'more work'),cue(1,'But the model'),cue(1,'With two loops')
        for y,n,k,c,q in ((330,1,1,'teal',f),(560,2,.66,'slate',t)):
            loops(300,y+120 if n==1 else y+140,170,n,b[1]+(0 if n==1 else .3),c,54,9); label(270,y+100,f'{n} loop'+('s' if n>1 else ''),b[1]+(.1 if n==1 else .4),c,46,'r')
            for i in range(30):
                if i<round(30*k):
                    with al(ez(q+.1+i*.03,.2)): box(560+i*42,y+20,34,110,P[c][1],None,0,5)
        label(560,285,'words it writes',f,'gray',44,'l'); 
        with al(ez(t+.9)): box(560+20*42,580,10*42-8,110,None,TX['green'],4,10,[14,12])
        label(560+25*42,765,'34% fewer',t+1.1,'green',50); label(385,870,'more work for each word',w,'peach',46,w=600); return
    t,c=cue(2,'On 10'),cue(2,'costs less')
    for i in range(13):
        ok=i<10; x=150+i*126
        with al(ez(b[2]+i*.06)): box(x,430,108,260,P['green' if ok and G_()>c else 'gray'][0],P['green' if ok and G_()>c else 'gray'][1],4,12)
        if ok: mark(x+54,560,True,c+i*.08,1.5)
    label(960,360,'13 tests',b[2],'gray',50); label(150+5*126-10,800,'two loops cost less',c+.4,'green',60,w=1300)
def s12(b):
    y=370; slabs(y,190,-1,-1); ring(600,1322,y-10,270,.2)
    for i in range(5): pulse([(600,y+95),(1322,y+95),(1322,270),(600,270),(600,y-10)],1+i*2.1,2.9+i*2.1,TX['yellow'],18)
    for i,(s,c,t) in enumerate((('you pick how often the middle part runs','yellow',cue(0,'and you pick')),('one loop is quick, more loops score higher','gold',cue(0,'One loop is')),('more loops teach fewer loops','purple',cue(0,'And with more')))): bx(330,600+i*106,1260,90,s,c,46,None,t)
