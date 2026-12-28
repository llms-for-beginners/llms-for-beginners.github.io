import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('orange','#45300F','#DB8B2E','#F7BE7A'); color('green','#1C3A20','#4E9A4B','#97DB93'); color('blue','#17304F','#3F86C9','#93C6F5'); color('purple','#33284F','#8A6BD1','#C8B5F5'); color('red','#431D20','#D9484C','#F79A9A')   # as in Figure 1: orange memory, green word and output, blue selection. purple: Mamba
CH=['1 Introduction','2 Background','3.1 The puzzle','3.2 Selection','3.3 Speed','3.4 The block','3.5 Delta','4 Results','5 Discussion']
kit.SEC={0:'#DDE1E8',1:TX['orange'],2:TX['yellow'],3:TX['blue'],4:TX['green'],5:TX['purple'],6:TX['yellow'],7:TX['blue'],8:TX['orange']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Keep everything, or choose'),'s02':(1,'Section 2','A memory with fixed rules'),'s03':(2,'Section 3.1','A puzzle for fixed rules'),'s04':(3,'Section 3.2','Each word sets the rules'),'s05':(6,'Section 3.5','Delta: take in or ignore'),'s06':(6,'Section 3.5.1','The gate, with numbers'),'s07':(6,'Section 3.5.2','Skip and reset'),'s08':(3,'Section 3.2','The settings in code'),'s09':(4,'Section 3.3','Same rules for all: step by step'),'s09b':(4,'Section 3.3','Same rules for all: everything at once'),'s09c':(4,'Section 3.3','Own rules: convolution no longer works'),'s10':(4,'Section 3.3.2','Compute in the fast part'),'s11':(5,'Section 3.4','The Mamba block'),
's12':(7,'Section 4.1.1','Test: scattered colors'),'s13':(7,'Section 4.1.2','Test: Harry … Potter'),'s14':(7,'Section 4.2.2','Language'),'s15':(7,'Section 4.3.2','DNA'),'s16':(7,'Section 4.5','Speed'),'s17':(7,'Section 4.6.2','Which setting matters?'),'s18':(8,'Section 5','Limits'),'s19':(8,'Section 6','In short')}
FIG={'s01':'More in Section 3.1','s09':'Background: Section 2','s09b':'Background: Section 2','s02':'Drawn from Equation 2','s03':'Drawn from Figure 2','s04':'Drawn from Figure 1','s06':'Drawn from Theorem 1','s10':'Drawn from Figure 1','s11':'Drawn from Figure 3','s12':'Paper: Table 1','s13':'Paper: Table 2','s14':'Paper: Table 3','s15':'Paper: Figure 5','s16':'Paper: Figure 8','s17':'Paper: Table 7'}
G_=lambda:kit.G.T
W_=['Anna','um','went','uh','home']; GOOD={0:'green',2:'green',4:'green'}
def s00(b):
    title_slide(b[0],['Mamba: Linear-Time','Sequence Modeling with','Selective State Spaces'],[],'Albert Gu, Tri Dao','Carnegie Mellon and Princeton  ·  December 2023',[('Paper','arxiv.org/abs/2312.00752'),('Code','github.com/state-spaces/mamba')])
    for i,c in enumerate(('green','gray','green')): bx(1360+i*160,250,130,90,'word',c,34,None,-9); arrow((1425+i*160,350),(1585+(i-1)*40,470),-9,P[c][1],7 if c=='green' else 3)
    bx(1430,485,310,130,'memory','orange',48,None,-9); arrow((1585,630),(1585,710),-9,TX['green'],7)
def row5(y,t,c='gray',lit={},every=.25,h=110): return words(235,y,W_,t,c,w=280,h=h,sz=52,lit=lit,every=every)
def s01(b):
    if G_()<b[2]-.05:
        label(90,265,'transformer: a note on every word',.1,'gray',46,'l'); q=cue(1,'But the notes'); t=cue(1,'each new word'); k=cue(0,'a key'); v=cue(0,'and a value')
        for i in range(10):
            a=.3+i*.35 if i<3 else q+(i-3)*.26; x=90+i*133
            with al(ez(a)): box(x,320,122,230,'#1B2027','#6B7480',3,10)
            if i<3: bx(x+9,334,104,94,'key','blue',36,None,k+i*.12); bx(x+9,442,104,94,'value','orange',34,None,v+i*.12)
            else:
                with al(ez(a)): box(x+9,334,104,94,P['blue'][0],P['blue'][1],3,12); box(x+9,442,104,94,P['orange'][0],P['orange'][1],3,12)
        label(620,640,'key: what it’s about',k+.6,'blue',42,'r') if G_()<q-.1 else None; label(700,640,'value: the content',v+.6,'orange',42,'l') if G_()<q-.1 else None
        e=cue(0,'Each note'); pulse([(80,565),(490,565)],e-.8,e+1,TX['yellow'],14)
        bx(1490,370,300,130,'new word','green',46,None,t)
        for i in range(10): path([(1640,510),(1640,660),(156+i*133,660),(156+i*133,565)],t+.3+i*.08,TX['yellow'],3)
        label(960,790,'the notes pile up, and so does the work',t+1.3,'yellow',50)
    else:
        X=row5(300,b[2]+.1,'green'); label(690,700,'never grows',cue(2,'It never'),'orange',46,'r')
        for i,x in enumerate(X): arrow((x,420),(960+(i-2)*70,590),cue(2,'squeeze')+i*.15,TX['green'],7)
        bx(720,605,480,160,'memory','orange',60,None,cue(2,'small memory')-.2); label(960,865,'what should it keep?',cue(2,"So it has"),'yellow',54)
        for i,x in enumerate(X): pulse([(x,420),(960+(i-2)*70,590)],cue(2,"But it can't")+i*.2,cue(2,"But it can't")+1+i*.2,TX['yellow'],14)
X3=(330,960,1590)
def s02(b):
    r=cue(0,'It reads one'); t=[cue(1,'the old memory'),cue(1,'Then something'),cue(1,'And the output')]
    for i,x in enumerate(X3):
        bx(x-130,430,260,130,'memory','orange',44,None,.1 if i==0 else t[0]+(i-1)*.3); bx(x-120,730,240,110,W_[i],'green',48,None,r+i*.4)
        if i: arrow((X3[i-1]+140,495),(x-145,495),t[0]+i*.3-.2,TX['orange'],(11,7)[i-1]); label((X3[i-1]+x)/2,465,'fades',t[0]+.2+i*.3,'orange',40)
        arrow((x,720),(x,575),t[1]+i*.25,TX['green'],8); label(x+24,660,'written in',t[1]+.2+i*.25,'green',38,'l')
        arrow((x,420),(x,330),t[2]+i*.25,TX['blue'],8); label(x,300,'output',t[2]+.1+i*.25,'blue',42)
    m=cue(0,'called a'); pulse([(190,420),(470,420),(470,570),(190,570),(190,420)],m-.6,m+1.6,TX['yellow'],14)
    f=cue(2,'these rules'); a=cue(2,"And sometimes"); u=cue(2,'a filler'); pulse([(X3[0],720),(X3[0],500),(X3[2],500),(X3[2],335)],t[2]+1.2,t[2]+3.4,TX['yellow'],16); label(960,910,'the same rules for every word',f,'yellow',50)
    for x,q in ((X3[0],a),(X3[1],u)):
        with al(ez(q)): box(x-134,716,268,138,None,TX['yellow'],6,16)
    w=cue(2,"And sometimes"); pulse([(X3[1],720),(X3[1],575)],w,w+1.2,TX['red'],16)
def cells(y,cols,t,x0=300,s=62,every=.03):
    for i,c in enumerate(cols):
        with al(ez(t+i*every,.2)): box(x0+i*s,y,s-8,s-8,{'w':'#2A3038','k':'#0A0C0F'}.get(c,c),'#7C8696',2,4)
def s03(b):
    R,B,O,G='#D9484C','#3F6FD0','#DB8B2E','#4E9A4B'; e=cue(0,'If the distance'); m=cue(0,'some colors'); o=cue(0,'has to repeat')
    label(270,345,'in',m,'gray',40,'r'); label(270,425,'out',o,'gray',40,'r'); label(300,275,'always the same distance',e,'gray',44,'l')
    cells(305,['w']*18,.1,every=.02); cells(305,[B,O,R,G],m,every=.2); cells(385,['w']*14,o-.3); cells(385+0,[B,O,R,G],o+.2,300+14*62,every=.2); label(1690,400,'easy',cue(0,'a fixed rule'),'green',56)
    for i in range(4): pulse([(327+i*62,332),(327+i*62+14*62,412)],e+i*.25,e+1.4+i*.25,(B,O,R,G)[i],13)
    if G_()>b[1]-.05:
        t,n,u,k=cue(1,'Now'),cue(1,'has to notice'),cue(1,'and skip'),cue(1,'So what if'); label(300,575,'scattered between blanks',t+.2,'gray',44,'l'); label(270,645,'in',-9 if G_()>b[1] else 9e9,'gray',40,'r'); label(270,725,'out',b[1]+.2,'gray',40,'r')
        cells(605,['w']*18,b[1],every=.02); L={1:B,4:O,5:R,11:G}
        for j,(i,c) in enumerate(L.items()):
            cells(605,[c],t+.5+j*.25,300+i*62)
            with al(ez(n+j*.25)): box(294+i*62,599,66,66,None,TX['yellow'],5,8)
        cells(685,['w']*14,b[1]+.2,every=.02); cells(685,[B,O,R,G],u,300+14*62,every=.2); label(1690,700,'hard',cue(1,'A fixed rule'),'red',56)
        label(960,860,'one rule for each word?',k,'blue',54)
def s04(b):
    t=[cue(1,'B, the'),cue(1,'C, the'),cue(1,'And delta')]; p=cue(0,'From each'); s=cue(0,'This is called'); w=cue(0,'each word sets')
    line([(120,345),(1800,345)],P['orange'][1],9,ez(.1,.8),True); bx(140,280,300,130,'old memory','orange',42,None,.1); bx(1420,280,300,130,'new memory','orange',42,None,.4)
    bx(140,690,260,130,'word','green',50,None,w); arrow((410,755),(560,755),w+.4,TX['blue'],8); bx(575,690,290,130,'selection','blue',48,None,s)
    bx(640,480,140,95,'B','blue',58,None,p+.5); bx(1110,480,140,95,'C','blue',58,None,p+1.0); label(620,495,'input matrix',t[0]+.1,'blue',40,'r'); label(1370,705,'output matrix',t[1]+.1,'blue',40); bx(850,300,180,95,'delta','blue',50,None,p+1.5)
    arrow((710,680),(710,585),p+.3,TX['blue'],6); path([(875,755),(1180,755),(1180,585)],p+.8,TX['blue'],6); path([(875,720),(940,720),(940,405)],p+1.3,TX['blue'],6)
    arrow((710,470),(710,360),t[0]+.2,TX['green'],10); label(620,548,'how it’s written',t[0]+.2,'green',40,'r')
    path([(1180,355),(1180,470)],t[1],TX['orange'],10); arrow((1260,528),(1485,528),t[1]+.3,TX['green'],10); bx(1500,470,240,115,'output','green',46,None,t[1]+.4); label(1370,650,'what is read out',t[1]+.6,'green',40)
    with al(ez(t[2])): box(838,288,204,119,None,TX['yellow'],6,14)
    label(940,255,'step size: how much the word counts',t[2]+.3,'yellow',42); z=cue(2,'Where do'); pulse([(130,345),(1790,345)],z,z+2.4,TX['yellow'],16)
    k=cue(1,'how much the'); pulse([(410,755),(875,720),(940,720),(940,405)],k+.3,k+2.5,TX['yellow'],15); m=cue(2,'In Mamba')
    if G_()<m: label(960,895,'fixed rules: the same B, C and delta for every word',cue(2,'every word'),'gray',46)
    else: label(960,895,'Mamba: each word gets its own B, C and delta',m,'blue',46)
    if G_()>b[2]-.1: note('There is also a setting A. It stays the same for every word, even in Mamba.',y=934)
def s05(b):
    k=[cue(0,'and the new word'),cue(1,'and the word')]
    for i,(y,s,c,q,o,w) in enumerate(((255,'large delta','purple',cue(0,'When delta'),.15,'the new word takes over'),(590,'small delta','blue',b[1]-.1,.94,'the word is almost ignored'))):
        label(90,y+30,s,q,c,54,'l'); u=cue(0,'the old memory') if i==0 else cue(1,'the memory stays'); f=1-(1-o)*ez(u if i==0 else k[1],1.6)
        with al(ez(.2 if i==0 else q+.3)): box(330,y+80,1300,120,P['green'][1],None,0,8); box(330,y+80,1300*f,120,P['orange'][1],None,0,8)
        with al(ez(.3 if i==0 else q+.4)*(1-ez(u,.5) if i==0 else 1)): text(980 if i==0 else 330+650*.94,y+156,'old memory',48,INK,1,an='c')
        if i==0: label(330+1300*(f+1)/2,y+156,'new word',k[0],INK,48)
        label(980,y+262,w,k[i]+.3,'yellow',48)
    h=cue(0,'how much the'); g=cue(0,'When delta')
    if G_()<g: label(980,517,'delta: how much the new word counts',h,'yellow',48); pulse([(340,475),(1620,475)],h,h+1.8,TX['yellow'],14)
    z=cue(1,'How does'); pulse([(340,820),(1620,820)],z,z+1.5,TX['yellow'],14)
def s06(b):
    g=cue(0,'a gate between'); o,n=cue(0,'an old memory'),cue(0,'and a new word'); T_=[b[1]-.1,b[2]-.1,b[3]-.1]; now=sum(G_()>=t for t in T_)
    label(90,265,'memory',o,'orange',46,'l'); label(1830,265,'new word',n,'green',46,'r'); bx(90,300,330,190,'10','orange',96,None,o); bx(1500,300,330,190,'30','green',96,None,n)
    v=0; 
    for i,(a,c) in enumerate(((0,1),(1,1),(.5,1))): v=lerp(v,a,ez(T_[i]+.5,1.1))
    label(960,265,'gate',g,'blue',50); line([(560,395),(1360,395)],P['blue'][1],14,ez(.1,1.2))
    with al(ez(g+.2)): text(560,482,'0',46,TX['blue'],1,an='c'); text(1360,482,'1',46,TX['blue'],1,an='c')
    with al(ez(cue(0,'It says how'))): dot(560+800*v,395,32,TX['yellow'])
    pulse([(560,395),(1360,395),(560,395)],cue(0,'how much')+.4,cue(0,'how much')+2.2,TX['yellow'],20)
    with al(ez(T_[0]+.4)): text(960,600,'new memory',46,TX['orange'],1,an='c'); w=1300; box(310,640,w,130,P['green'][1],None,0,10); box(310,640,w*(1-v) if v<.995 else 0,130,P['orange'][1],None,0,10)
    for i,(s,d,c) in enumerate((('10','skipped','orange'),('30','replaced','green'),('20','a mix of both','yellow'))):
        q=T_[i]+1.2; e=ez(q)*(1-ez(T_[i+1]) if i<2 else 1)
        with al(e): text(960,728,s,84,INK,1,an='c'); text(960,850,d,54,TX[c],1,an='c')
    k=cue(1,'The memory stays'); pulse([(330,705),(1590,705)],k,k+1.6,TX['yellow'],14); z=cue(3,'So what'); pulse([(320,800),(1600,800)],z,z+1.8,TX['yellow'],14)
    note('The numbers are an example.')
def s07(b):
    if G_()<b[1]-.05:
        t=cue(0,'skip fillers'); u=cue(0,"So they"); X=row5(300,.1,'gray',GOOD)
        bx(720,625,480,170,'memory','orange',60,None,.5)
        for i,x in enumerate(X):
            if i%2: strike(x-140,300,280,110,t+(i//2)*.4)
            else: arrow((x,425),(960+(i-2)*90,610),u+i*.2,TX['green'],8)
        label(960,880,'useful words stay',u+1,'green',50)
    else:
        n,t,k=cue(1,'a new text'),cue(1,'it can clear'),cue(1,'Then the old'); label(480,265,'old text',b[1]+.2,'gray',46); label(1440,265,'new text',n,'blue',46)
        for i in range(3): page(160+i*220,300,180,220,b[1]+.1+i*.15,'gray',4,i); page(1130+i*220,300,180,220,n+i*.15,'blue',4,i+5)
        line([(960,240),(960,560)],TX['yellow'],6,ez(n),False,[16,12]); bx(250,650,440,150,'memory','orange',56,None,b[1]+.4)
        for i in range(3): arrow((250+i*220,530),(400+i*70,640),b[1]+.6+i*.2,P['gray'][1],5)
        arrow((710,725),(1190,725),t,TX['yellow'],9); label(950,700,'clear',t+.1,'yellow',50); bx(1210,650,440,150,'memory','gray',56,None,t+.4); label(1430,870,'empty',t+.7,'gray',46)
        z=cue(1,"Next, the"); pulse([(260,860),(1000,860)],z,z+1.6,TX['yellow'],14)
def s08(b):
    L=open('src_code/mamba_simple.py').read().split('\n'); n=[i+1 for i,l in enumerate(L) if 'x_dbl = self.x_proj' in l][0]; o=cue(0,'one small'); a=cue(0,'all three'); t=cue(1,'into delta')
    with al(ez(o-.3)): cf('mamba_simple.py',90,215,1740,[(n,n)],[((n,),o,99)],sz=28)
    if G_()>b[1]-.2:
        with al(ez(b[1]-.1)): cf('mamba_simple.py',90,365,1740,[(n+1,n+1)],[((n+1,),b[1],99)],sz=28)
    bx(90,640,260,150,'word','green',56,None,.1); arrow((362,715),(452,715),o,TX['blue'],9)
    with al(ez(o)): box(465,620,240,190,P['blue'][0],P['blue'][1],4,14); [dot(525+j*60,665+i*50,14,mix(P['blue'][0],TX['blue'],.35+.6*abs(math.sin(i*3+j*2+ez(cue(0,'The model learns'),2)*3)))) for i in range(3) for j in range(3)]
    label(585,870,'a small layer',o+.2,'blue',44); arrow((718,715),(805,715),a,TX['blue'],9)
    with al(ez(a)*(1-ez(t-.1))): box(820,650,1010,130,P['blue'][0],P['blue'][1],4,12)
    for i,s in enumerate(('delta','B','C')): bx(820+i*345,650,320,130,s,'blue',60,None,t+i*.5)
    label(1325,870,'its own rules',cue(1,'So every word'),'yellow',48); z=cue(1,'But that'); pulse([(830,820),(1820,820)],z,z+1.6,TX['yellow'],14); z=cue(1,'Which one'); pulse([(830,820),(1820,820)],z-.4,z+1.4,TX['red'],14); z=cue(1,'its own B'); pulse([(830,630),(1820,630)],z,z+1.8,TX['blue'],14)
N3=(8,2,4); M3=(8,6,7)
def s09(b):
    k,a,t,m=cue(0,'keep half'),cue(0,'and add'),cue(1,'Here are'),[cue(1,w) for w in ('eight','then six','then seven')]; w=cue(1,'But each step'); z=cue(1,"There's also")
    for i,x in enumerate(X3):
        bx(x-130,380,260,140,str(M3[i]) if G_()>m[i] else '','orange',64,None,.1+i*.15); bx(x-110,700,220,120,str(N3[i]) if G_()>t+.3+i*.3 else 'word','green',60 if G_()>t+.3+i*.3 else 46,None,.5+i*.15)
        arrow((x,690),(x,530),a+i*.25,TX['green'],8); label(x+24,625,'add',a+.2+i*.25,'green',42,'l')
        if i: arrow((X3[i-1]+140,450),(x-145,450),k+(i-1)*.3,TX['orange'],9); label((X3[i-1]+x)/2,420,'half',k+.2+(i-1)*.3,'orange',44)
    label(960,310,'memory',.3,'orange',46); g=cue(0,'where every'); label(960,900,'the same rules for every word',g,'gray',46) if G_()<b[1]-.2 else None; [pulse([(x,860),(x,690)],g+i*.4,g+1.2+i*.4,TX['yellow'],14) for i,x in enumerate(X3)]; pulse([(330,690),(330,560),(960,560),(960,540)],a+1.4,a+3.4,TX['yellow'],15)
    label(640,500,'4',m[1]-.4,'gray',40); label(1275,500,'3',m[2]-.4,'gray',40)
    label(960,910,'each step waits',w+.3,'red',50); pulse([(330,560),(1590,560)],w+.6,w+2.4,TX['red'],14); pulse([(1450,370),(1730,370),(1730,530),(1450,530),(1450,370)],z,z+1.8,TX['yellow'],15)
def s09b(b):
    c,l,f=cue(0,'called a'),cue(0,'You take'),(cue(0,'and the one before that'),cue(0,'the one before it'),cue(0,'The newest')); sl,mu=cue(1,'Now slide'),cue(1,'multiply and'); e=[cue(1,x) for x in ('eight','then six','then seven')]; a=cue(2,'All of them')
    px=lambda k: 960+240*k; g=2-2*ez(sl+.2,1.2)+ez(e[1]-.9,.7)+ez(e[2]-.9,.7); kit.G.log.append(round(g,1))
    for x,y,t_,q,k in ((330,360,'words',.1,'green'),(330,535,'weights',l,'blue'),(330,800,'results',sl+.3,'orange')): label(x,y,t_,q,k,46,'r')
    for i in range(3):
        bx(px(i)-100,285,200,120,str(N3[i]),'green',60,None,.1+i*.15)
        with al(ez(l+i*.12)): box(px(g-2+i)-88,465,176,110,P['blue'][0],P['blue'][1],4,12)
        with al(ez(f[i])): text(px(g-2+i),541,('¼','½','1')[i],58,INK,1,an='c')
        bx(px(i)-100,725,200,120,str(M3[i]) if G_()>e[i] else '','orange',64,None,sl+.3+i*.1)
    label(1700,540,'convolution',c,'yellow',46); k=cue(1,'the same as'); pulse([(860,860),(1540,860)],k,k+1.8,TX['yellow'],15)
    n=G_(); w=0 if n<e[1]-.5 else 1 if n<e[2]-.5 else 2; q=(mu,e[1]-.4,e[2]-.4)[w]
    if mu<n<b[2]: label(960,665,('1 × 8 = 8','½ × 8  +  1 × 2 = 6','¼ × 8  +  ½ × 2  +  1 × 4 = 7')[w],q,'gray',50)
    k=cue(2,'the list is')
    if n>b[2]-.1:
        with al(ez(k)): box(px(0)-98,455,676,130,None,TX['yellow'],5,16)
        label(960,905,'all places at once',a+.3,'yellow',46)
        for i in range(3): arrow((px(i),595),(px(i),715),a+.1,TX['orange'],8); pulse([(px(i),590),(px(i),715)],a+.8,a+2.2,TX['yellow'],14)
    pulse([(300,905),(1620,905)],b[2]+2.5,b[2]+4.5,TX['yellow'],12)
def s09c(b):
    X=[230+i*365 for i in range(5)]; e,h=cue(0,'at um'),cue(0,'At another'); g=cue(1,'So one list'); w=cue(1,'now the memory'); z=cue(1,'How do')
    for i,x in enumerate(X):
        bx(x-105,300,210,110,'memory','orange',42,None,.1+i*.08); bx(x-105,560,210,100,W_[i],'gray' if i%2 else 'green',44,None,.3+i*.08); arrow((x,550),(x,420),.6+i*.08,P['gray' if i%2 else 'green'][1],3 if i%2 else 8)
        if i: arrow((X[i-1]+110,355),(x-112,355),.7+i*.08,TX['orange'],9); label((X[i-1]+x)/2,275,'all' if i%2 else 'half',(e if i%2 else h)+.3+i*.1,'orange',46)
    with al(ez(e)): box(X[1]-115,550,230,120,None,TX['yellow'],5,14)
    with al(ez(h)): box(X[2]-115,550,230,120,None,TX['yellow'],5,14)
    if G_()>b[1]-.3:
        for i,v in enumerate(('¼','½','1')): bx(765+i*135,735,120,95,v,'blue',50,None,b[1]-.2)
        strike(750,730,420,105,g+.8); label(1200,800,'no longer fits',g+1.2,'red',46,'l')
        v=cue(1,'convolution no'); pulse([(760,850),(1165,850)],v+.4,v+2.2,TX['red'],14)
        label(960,900,'a new memory at every word',w+.3,'red',46); [bx(x-105,300,210,110,'memory','red',42,None,w+k*.25) for k,x in enumerate(X)]; pulse([(X[0],455),(X[4],455)],z,z+1.6,TX['yellow'],14)
    note('The kept shares are an example.')
def s10(b):
    "left: the card with its two storages. right: what happens in them"
    gl=1-ez(b[2]-.35,.3)
    with al(ez(.1)): box(90,205,660,690,None,P['gray'][1],4,20); text(420,265,'graphics card',44,TX['gray'],1,an='c')
    lg,sm=cue(0,'The card has'),cue(0,'and a small')
    with al(ez(lg)): box(130,590,580,270,P['green'][0],P['green'][1],4,14); text(420,645,'large, slow storage',42,TX['green'],1,an='c')
    with al(ez(sm)): box(230,295,380,210,P['orange'][0],P['orange'][1],4,14); text(420,345,'small, fast storage',36,TX['orange'],1,an='c')
    if b[1]-.05<=G_()<b[2]-.05:
        s,u,v=cue(1,'The settings'),cue(1,'There, Mamba'),cue(1,'Only the'); q=ez(s+.5,.9); y=lerp(690,385,q)
        bx(300,y,240,90,'settings','blue',42,None,s); arrow((420,585),(420,512),s+.4,TX['blue'],9)
        for i in range(5): bx(830+i*200,280,170,80,W_[i],'green',40,None,u+i*.35); arrow((915+i*200,365),(915+i*200,425),u+.15+i*.35,TX['green'],6); box(830+i*200,440,170,90*ez(u+.2+i*.35),P['orange'][1],None,0,8)
        label(1315,600,'the memory after each word',u+.9,'orange',44); arrow((1115,770),(716,770),v,TX['green'],10); bx(1130,700,400,140,'output','green',56,None,v-.2)
    elif b[2]-.05<=G_()<b[3]-.05:
        r,v=cue(2,'they’re computed' if 0 else "they're computed"),cue(2,'That saves'); label(1315,275,'steps in between',b[2]+.1,'orange',48); s=cue(2,'are never')
        for i in range(5):
            X=830+i*200; back=ez(r+i*.2)
            with al(ez(b[2]+.1+i*.05)*(1-ez(s+i*.1)*(1-back))): box(X,320,170,100,P['orange'][1],None,0,8)
            with al(ez(s+i*.1)): box(X,320,170,100,None,P['orange'][1],3,8,[10,8])
        label(1315,500,'not saved',s+.3,'red',50) if G_()<r else label(1315,500,'computed again',r+.2,'yellow',50)
        arrow((370,585),(370,512),b[2]+.1,TX['blue'],9); arrow((470,512),(470,585),b[2]+.1,TX['green'],9); label(1315,720,'little slow traffic',v+.2,'green',54); pulse([(1150,775),(1480,775)],v+.6,v+2.2,TX['green'],14)
    elif G_()>=b[3]-.05:
        p,q,k=cue(4,'in pairs'),cue(4,'then in pairs'),cue(4,'This is called'); pulse([(830,400),(1805,400)],b[3]+.5,b[3]+2.3,TX['yellow'],14); m=cue(3,'Two steps'); u=cue(3,'even before'); [pulse([(x,385),(942,440)],u+.1+j*1.2,u+1.3+j*1.2,TX['yellow'],13) for j,x in enumerate((880,1005))]; label(1315,265,'the steps',b[3]+.1,'orange',44); Y=(300,445,590,735); X=[[830+i*125 for i in range(8)]]
        for l in range(3): X.append([(X[l][2*i]+X[l][2*i+1])/2 for i in range(len(X[l])//2)])
        T_=[b[3]+.1,p,q,q+1.2]
        for l in range(4):
            for i,x in enumerate(X[l]):
                w=100+l*36
                if l:
                    for s in (0,1): line([(X[l-1][2*i+s]+50,Y[l-1]+80),(x+50,Y[l]-4)],TX['blue'],5,ez((m+.6 if (l,i)==(1,0) else T_[l])-.1))
                with al(ez((m+.6 if (l,i)==(1,0) else T_[l])+.15)): box(x+50-w/2,Y[l],w,76,P['orange' if l==0 else 'blue'][1],None,0,8)
        if G_()<p-.1:
            with al(ez(m)): box(820,290,245,96,None,TX['yellow'],5,14)
            label(1040,490,'two steps become one',m+1,'yellow',46,'l')
        label(1315,882,'parallel scan',k,'blue',54); z=b[5]; pulse([(110,920),(1810,920)],z+.2,z+2.4,TX['orange'],14)
def s11(b):
    t=[cue(0,"it's first mixed"),cue(0,'Then it goes'),cue(1,'The right path'),cue(1,'the left one')]; two_=cue(0,'takes two'); L=350; R=760; st=cue(2,'stacked')
    with al(ez(.1)): box(90,215,900,655,'#12181F',P['purple'][1],4,16)
    i_=cue(0,'Each word'); line([(555,920),(555,858)],TX['green'],8,ez(i_)); label(580,911,'word',i_,'green',38,'l'); path([(555,858),(L,858),(L,846)],two_-.2,INK,6,False); path([(555,858),(R,858),(R,846)],two_,INK,6,False)
    bx(L-150,770,300,72,'linear layer','green',38,None,two_); bx(R-150,770,300,72,'linear layer','green',38,None,two_+.3)
    arrow((L,766),(L,728),t[0]-.2,INK,6); bx(L-190,644,380,78,'mix last words','blue',42,None,t[0]); arrow((L,640),(L,614),t[0]+.3,INK,6); bx(L-75,556,150,54,'curve','gray',34,None,t[0]+.5); arrow((L,552),(L,522),t[1]-.2,INK,6); bx(L-190,430,380,88,'selective memory','orange',42,None,t[1])
    arrow((R,766),(R,614),t[2],INK,6); bx(R-75,556,150,54,'curve','gray',34,None,t[2]+.2); label(R,510,'gate',t[2]+.4,'yellow',46,'l') if 0 else None
    arrow((L,426),(L,398),t[3]-.2,INK,6); path([(R,552),(R,366),(L+38,366)],t[3]-.3,TX['yellow'],7); label(565,350,'gate',t[2]+.6,'yellow',44)
    with al(ez(t[3])): dot(L,366,30,P['yellow'][1]); text(L,382,'×',48,BG,2,an='c')
    arrow((L,334),(L,312),t[3]+.4,INK,6); bx(L-150,236,300,72,'linear layer','green',38,None,t[3]+.6); arrow((L,232),(L,192),t[3]+.8,INK,6)
    for i in range(9):
        with al(ez(st+i*.12)): box(1290,790-i*66,330,54,P['purple'][0],P['purple'][1],3,8)
    path([(1000,560),(1130,560),(1130,817),(1278,817)],st-.4,TX['purple'],5); label(1455,235,'the model',st+1.1,'purple',46)
    k=t[3]+1.1; pulse([(R,850),(R,366),(L,366),(L,200)],k,k+2,TX['yellow'],15); n=cue(2,'no attention'); pulse([(L,850),(L,200)],n,n+1.6,TX['orange'],15); z=cue(2,'So what can'); pulse([(1455,860),(1455,255)],z,z+1.6,TX['orange'],16)
    note('The paper’s names: Conv for the mixing, SSM for the memory, σ for the curve.',x=1000,y=918)
def s12(b):
    B,O,R,G='#3F6FD0','#DB8B2E','#D9484C','#4E9A4B'; cells(225,['w',B,'w','w',O,R,'w','w','w','w','w',G,'w','w']+['w']*4,.05,402,62,.02)
    f,s=cue(0,'only about'),cue(1,"it's nearly"); label(560,395,'how much is right',.4,'gray',46,'l')
    hbars([('fixed rules (S4)',56.4,'gray',f,'56%'),('with selection',99.8,'purple',s,'99.8%')],y=440,x=560,W=1000,h=150,gap=205,mx=100,size=50,vsize=58)
    with al(ez(.5)): box(560,440,1000,150,None,LINE,3,8)
    with al(ez(b[1])): box(560,645,1000,150,None,LINE,3,8)
    k=cue(0,'the scattered'); pulse([(410,310),(1500,310)],k,k+1.8,TX['yellow'],15); k=cue(0,'the same block'); pulse([(570,515),(1550,515)],k,k+1.4,TX['gray'],15); z=cue(1,"It should"); pulse([(410,310),(1500,310)],z,z+2,TX['yellow'],15); note('Both use the Mamba block. Fixed rules: with the older S4 layer inside.')
def s13(b):
    h,n,p=cue(0,'Harry Potter'),cue(0,'After the next'),cue(0,'should say'); X=words(110,235,['Harry','Potter'],h,lit={0:'blue',1:'purple'},w=230,h=110,sz=50,every=.4)
    for i in range(4): box(620+i*110,255,92,70,'#2A3038','#7C8696',2,8) if ez(.1+i*.1)>.5 else None
    words(1075,235,['Harry'],n,lit={0:'blue'},w=230,h=110,sz=50); arrow((1320,290),(1400,290),p,INK,7); bx(1415,235,240,110,'Potter','purple',50,None,p+.1)
    path([(1535,352),(1535,400),(468,400),(468,352)],p+.5,TX['yellow'],6) if G_()<b[1]-.05 else None
    if G_()<b[1]-.05: label(1000,560,'look back, find it, copy it',p+1.2,'yellow',54); return
    P_=lambda L:math.log2(L/64)/14; q,g=cue(1,'Then the test'),cue(1,'The other'); m=cue(2,'Mamba still')
    F=chart(330,810,1500,470,'length of the test text','right answers',b[1]+.1,None,[('100%',1),('0',0)]); x=F(P_(256),0)[0]; line([(x,470),(x,810)],TX['blue'],4,ez(cue(1,'train on')),False,[12,10]); label(x+20,785,'training',cue(1,'train on')+.1,'blue',38,'l')
    series(F,[(0,1),(P_(256),1),(P_(512),1),(P_(1024),.68),(P_(2048),.25),(P_(4096),.14),(P_(8192),.1),(P_(16384),.08),(1,.08)],'gray',q+.3,max(1.5,g-q+.8),False); series(F,[(0,1),(1,1)],'purple',m,2,False)
    label(1525,490,'Mamba',m+1.2,'purple',48,'l'); label(1525,790,'the others',g+.3,'gray',44,'l'); label(1500,865,'1 million',m+1.6,INK,38)
    k=cue(2,'thousands of'); pulse([(340,470),(1500,470)],k,k+1.6,TX['purple'],20); z=cue(2,'What about'); pulse([(120,375),(1650,375)],z,z+1.5,TX['yellow'],13); note('Gray: the best other method at each length, read off the chart. Attention was tested up to 16,384.',y=934)
def s14(b):
    label(700,275,'average of six tests',.1,'gray',46,'l'); m,t,e=cue(0,'Mamba gets'),cue(0,'a transformer of'),cue(1,'Even a')
    for i in range(6):
        with al(ez(.3+i*.15)): page(1180+i*85,215,64,80,.3+i*.15,'gray',4,i)
    hbars([('Mamba',63.3,'purple',m,'63.3'),('same size',59.1,'gray',t,'59.1'),('more than twice as large',61.7,'gray',e,'61.7')],y=335,x=700,W=900,h=130,gap=185,mx=70,size=46,vsize=56)
    k=cue(0,'trained on'); pulse([(710,488),(1500,488)],k,k+1.8,TX['yellow'],14); z=cue(1,"Mamba should"); pulse([(710,890),(1600,890)],z,z+2,TX['purple'],14); note('Percent right. Mamba 2.8B against the transformers Pythia 2.8B and Pythia 6.9B.')
def s15(b):
    C_=dict(A='green',C='blue',G='orange',T='red'); W='ACGTTAGCCATGACGTAACTG'; d=cue(0,'only four'); g=cue(0,'The models get'); q=ez(g,2.4)
    for i,c in enumerate(W):
        with al(ez(.1+i*.05,.2)): box(100+i*82,225,72,72,P[C_[c]][1],None,0,8)
        if i<4: label(136+i*82,277,c,d+i*.2,INK,46)
    with al(ez(g-.3)): box(92,215,lerp(170,1734,q),92,None,TX['yellow'],6,12)
    F=chart(330,810,1500,430,'length of each piece','how unsure the model is',b[1]-1.2,[('1 thousand',0),('1 million',1)]); V=lambda L:[(i/5,(v-2.84)/.18) for i,v in enumerate(L)]; t,u=b[1]+.1,cue(2,'Mamba gets')
    series(F,V((2.935,2.935,2.938,2.948,2.965,3.005)),'gray',t,2.2); series(F,V((2.895,2.876,2.866,2.868,2.862,2.86)),'purple',u,2.2); label(1525,475,'HyenaDNA',t+1.4,'gray',44,'l'); label(1525,780,'Mamba',u+1.4,'purple',48,'l')
    label(960,540,'gets worse',cue(1,'gets worse'),'red',42); label(1000,700,'gets better',cue(2,'gets better')+.4,'green',42) if 0 else None
    k=cue(1,'it has the'); pulse([(100,325),(1826,325)],k,k+2.4,TX['gray'],14); z=cue(2,"And all this"); pulse([(100,325),(1826,325)],z,z+1.6,TX['yellow'],13); note('Lower is better. Values read off the chart. The older model is HyenaDNA.',y=934)
def s16(b):
    k,m,w=cue(0,'keeps a growing'),cue(0,'Mamba only'),cue(0,'So it can'); label(500,265,'transformer',.1,'gray',50); pages(130,300,740,150,7,k,.35); label(1420,265,'Mamba',m-.2,'purple',50); bx(1180,300,480,150,'memory','orange',58,None,m+.2)
    for i in range(5): page(1180+i*98,470,86,100,w+i*.2,'purple',4,i)
    page(130,470,86,100,w-.2,'gray',4,9)
    v=cue(1,'it writes'); f=cue(1,'five times'); label(430,650,'text per second',v-.4,'gray',46,'l'); hbars([('transformer',1,'gray',v,''),('Mamba',5,'purple',f-.4,'up to 5×')],y=680,x=430,W=1050,h=90,gap=112,size=46)
    z=cue(1,'So which'); pulse([(440,905),(1480,905)],z,z+1.8,TX['blue'],14)
def s17(b):
    label(420,275,'how unsure the model is',cue(0,'The bars show')-.2,'gray',46,'l'); label(1160,275,'lower is better',cue(0,'lower is'),'yellow',46,'l'); h=cue(0,'B and C'); u=cue(1,'Delta alone'); a=cue(1,'all three')
    hbars([('all fixed',10.93,'gray',.3,'10.9'),('only B',10.15,'blue',h,'10.2'),('only C',9.98,'blue',h+.4,'10.0'),('only delta',9.81,'yellow',u,'9.8'),('all three',8.71,'purple',a,'8.7')],y=310,x=420,W=1200,h=90,gap=118,size=46)
    z=cue(1,"Some points are"); pulse([(430,892),(1620,892)],z,z+1.6,TX['yellow'],11); note('Models with about 350 million parameters.',y=934)
def s18(b):
    s,o=cue(0,'The models here'),cue(0,'still open'); m,c=cue(1,'some signals'),cue(1,'choosing can')
    with al(ez(.1)): box(90,215,850,680,NEU,LINE,3,16)
    dot(290,640,70*ez(s),P['purple'][1]); label(290,780,'tested',s+.2,'purple',48)
    with al(ez(o)): kit.ctx.new_path() if 0 else None; dot(680,560,195,'#3A3352'); dot(680,560,188,NEU); text(680,610,'?',150,TX['yellow'],1,an='c')
    arrow((375,630),(470,600),o,TX['yellow'],8); label(680,835,'much larger',o+.2,'yellow',48); label(515,285,'size of the model',.2,'gray',46)
    k=o+2.2; pulse([(290,640),(680,560)],k,k+1.5,TX['yellow'],16)
    with al(ez(b[1]-.1)): box(980,215,850,680,NEU,LINE,3,16)
    label(1405,285,'kind of signal',b[1],'gray',46); q=ez(m,1.8); pts=[(1040+i*7.4,500+110*math.sin(i*.11)*math.cos(i*.023)) for i in range(int(100*q)+1)]
    if len(pts)>1: line(pts,TX['blue'],9)
    label(1405,700,'smooth, like sound',cue(1,'like sound')-.4,'blue',48); label(1405,790,'fixed rules can be better',cue(1,'and the older'),'orange',48); pulse([(1040,650),(1770,650)],c,c+1.8,TX['orange'],14)
def s19(b):
    X=row5(235,.1,'gray',GOOD); m,k,f=cue(0,'a small memory'),cue(0,'a name like'),cue(0,'and skip'); bx(720,530,480,160,'memory','orange',60,None,m)
    for i,x in enumerate(X):
        if i%2: strike(x-140,235,280,110,f+(i//2)*.3)
        else: arrow((x,357),(960+(i-2)*90,517),k+i*.12,TX['green'],8)
    w=cue(0,'For each word'); pulse([(250,375),(1670,375)],w,w+2.6,TX['yellow'],14); r,t=cue(1,'A special'),cue(1,'it matches'); chip(180,530,240,160,r,r+1.5,'green',6); label(300,765,'fast',r+.4,'green',50); label(1525,580,'matches or beats',t,'purple',48,w=600); label(1525,645,'transformers of its size',t+.8,'purple',44,w=600)
    label(960,870,'arxiv.org/abs/2312.00752',t+1,TEAL,42)
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s10': [(90, 905, 1715, 0, 4, 6.2)], 's11': [(160, 430, 380, 88, 0, 9.1)], 's15': [(100, 319, 1712, 0, 0, 1.7)], 's16': [(130, 592, 1530, 0, 0, 8.5)], 's18': [(90, 905, 1740, 0, 1, 6.4)]}
moves(globals(),MOVE)
