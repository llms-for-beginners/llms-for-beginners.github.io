import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('green','#24380F','#76A92B','#B5DD74'); color('blue','#17304F','#3F86C9','#93C6F5'); color('orange','#45300F','#DB8B2E','#F7BE7A'); color('red','#431D20','#D9484C','#F79A9A'); color('purple','#33284F','#8A6BD1','#C8B5F5')   # green: the new rule. orange: Mamba 2 and the gate. blue: DeltaNet and the delta rule. purple: memory
CH=['1 Introduction','3.1 The gated rule','3.2 Hidden fact','3.3 Chunks','3.4 The layer','4 Results','6 Conclusion']
kit.SEC={0:'#DDE1E8',1:TX['green'],2:TX['yellow'],3:TX['blue'],4:TX['purple'],5:TX['orange'],6:TX['green']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','A full memory'),'s02':(0,'Section 1','Two ways to make room'),'s03':(0,'Section 1','Replace one fact'),'s04':(0,'Section 1','Clear everything'),'s05':(1,'Section 3.1','The gated delta rule'),'s06':(1,'Section 3.1','The rule in code'),'s07':(2,'Section 3.2','Hidden in repeated text'),'s08':(2,'Section 3.2','Hidden in real essays'),'s09':(3,'Section 3.3','Fast training in chunks'),'s10':(4,'Section 3.4','One word goes in'),'s10b':(4,'Section 3.4','Step 1: the same size'),'s10c':(4,'Section 3.4','Step 2: a gate for the answer'),'s10d':(4,'Section 3.4','The whole layer'),'s11':(4,'Section 3.4','Why add attention?'),'s11b':(4,'Section 3.4','Hybrid model: Gated DeltaNet-H1'),'s11c':(4,'Section 3.4','Hybrid model: Gated DeltaNet-H2'),'s12':(5,'Section 4','Common sense'),'s13':(5,'Section 4','Facts in documents'),'s14':(5,'Section 4','Training speed'),'s15':(6,'Section 6','In short')}
FIG={'s05':'Equation 10','s07':'Table 2','s08':'Table 2','s10':'Simplified from Figure 1','s10b':'Simplified from Figure 1','s10c':'Simplified from Figure 1','s10d':'Simplified from Figure 1','s11b':'Figure 1','s11c':'Figure 1','s12':'Table 3','s13':'Table 4','s14':'Figure 3'}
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
    title_slide(b[0],['Gated Delta Networks:','Improving Mamba2','with Delta Rule'],[],'Songlin Yang, Jan Kautz, Ali Hatamizadeh','MIT CSAIL and NVIDIA  ·  December 2024',[('Paper','arxiv.org/abs/2412.06464'),('Code','github.com/NVlabs/GatedDeltaNet')])
    bx(1350,250,420,110,'gate','orange',48,'fades everything',-9); label(1560,440,'+',-9,'yellow',72); bx(1350,475,420,110,'delta rule','blue',48,'replaces one fact',-9); arrow((1560,600),(1560,665),-9,TX['green'],8); bx(1350,680,420,110,'both','green',52,None,-9)
def s01(b):
    label(960,265,'the memory: one table of fixed size',.1,'purple',50); t=cue(1,"Once it's"); m=cue(1,'and they get')
    with al(ez(.1)): box(380,310,1160,340,P['purple'][0],P['purple'][1],4,16)
    N=[1,9,4,6]; ask(around(380,310,1160,340),m+.9,2.4,'red')
    for i in range(12):
        x,y=415+(i%6)*185,340+(i//6)*150; q=t+.3+N.index(i)*.4 if i in N else 999
        if G_()<q+.6: bx(x,y,165,120,'','blue',38,None,.4+i*.18)
        else: bx(x,y,165,120,'mixed' if i in (1,9) else '','red',38,None,q+.6)
        if q<=G_()<q+.6: d=ez(q,.6); box(x,y-190*(1-d),165,120,P['orange'][0],P['orange'][1],4,12)
    label(960,745,'each fact: a key and a value',cue(0,'a key'),'blue',48) if G_()<t-.3 else None; ask(around(415,340,165,120),cue(0,'Each word')-.2,2.2); ask(around(600,340,165,120),cue(0,'and a value')-.4,2.2)
    label(960,745,'old and new get mixed up',m,'red',48); label(960,860,'how to make room?',b[2]+.1,'yellow',54); ask(around(380,310,1160,340),b[2]+.6,2.4)
def bars(x,y,w,vals,cols,t,h=110):
    for i,v in enumerate(vals):
        with al(ez(t+i*.2)): box(x,y+i*(h+16),w,h,'#1B2027','#4A5361',2,8); box(x,y+i*(h+16),max(4,w*v),h,P[cols[i]][1],None,0,8)
def s02(b):
    t=cue(0,'the whole memory'); label(480,270,'gate',.1,'orange',56); label(480,325,'Mamba 2',cue(0,'Mamba 2'),'gray',38)
    f=1-.5*ez(t+.2,2); bars(180,360,600,[.95*f,.8*f,.9*f],['purple']*3,.4); label(480,800,'clears quickly',cue(0,'That clears'),'green',44); label(480,865,'but everything fades',cue(0,'But everything'),'red',44)
    if G_()>b[1]-.05:
        q=b[1]; k=cue(1,'It looks up'); u=cue(1,'and replaces'); label(1440,270,'delta rule',q+.1,'blue',56); label(1440,325,'DeltaNet',cue(1,'DeltaNet'),'gray',38); g=ez(u,1.2); bars(1140,360,600,[.95,.8*(1-g)+.4*g,.9],['purple','blue' if G_()>k else 'purple','purple'],q+.3); ask(around(1140,486,600,110,8),k,2,'blue'); label(1440,800,'only one fact changes',u+.8,'green',44); ask([(1140,890),(1740,890)],cue(1,'How does'),2)
def s03(b):
    def pair(x,y,a,bn,t,c1='purple',c2='purple'): bx(x,y,330,130,f'Anna: {a}',c1,52,None,t); bx(x+360,y,330,130,f'Ben: {bn}',c2,52,None,t+.6)
    n=cue(0,'Now Anna'); label(90,315,'before',.1,'gray',46,'l'); pair(420,235,'10','40',cue(0,'Anna is')); label(1200,315,'Anna should be 30',n,'yellow',46,'l'); ask(around(420,235,330,130,8),n+.4,2.2)
    if G_()>b[1]-.05: t,u,v=cue(1,'both facts'),cue(1,'So Anna'),cue(1,'And Ben'); label(90,510,'gate ½',b[1]+.1,'orange',50,'l'); ask([(420,400),(1110,400)],t,1.8,'orange'); bx(420,430,330,130,'Anna: 35','red',52,'5 + 30',u); bx(780,430,330,130,'Ben: 20','red',52,'half of 40',v); label(1200,510,'both are wrong',v+1,'red',46,'l')
    if G_()>b[2]-.05: v=cue(2,'and Ben'); label(90,705,'delta rule',b[2]+.1,'blue',50,'l'); bx(420,625,330,130,'Anna: 30','green',52,'10 + 20',cue(2,'She becomes')); bx(780,625,330,130,'Ben: 40','green',52,None,v); label(1200,705,'both are right',v+.8,'green',46,'l'); ask([(420,800),(1500,800)],cue(2,"But the delta"),2.2)
    note('The names and numbers are an example.')
def s04(b):
    label(960,265,'new topic: nothing here is useful now',cue(0,'nothing in'),'yellow',48); t=cue(0,'the gate'); u=cue(1,'has to')
    for r,(s,c) in enumerate((('gate','orange'),('delta rule','blue'))):
        y=320+r*270; A=.2 if r==0 else b[1]+.1
        if r and G_()<b[1]-.05: continue
        label(90,y+110,s,A,c,52,'l',330)
        for i in range(8):
            a=1-ez((t+.6) if r==0 else u+i*.55,.5)
            with al(ez(A)): box(430+i*170,y+30,150,140,'#1B2027','#4A5361',2,10)
            with al(a*ez(A)): box(430+i*170,y+30,150,140,P['purple'][1],None,0,10)
    label(1100,545,'one step',t+1,'orange',46); label(1100,815,'one by one',cue(1,'one by one'),'blue',46); ask([(430,860),(1770,860)],cue(1,'Why not'),2)
def s05(b):
    if G_()<b[2]-.05:
        s=cue(0,'the model picks'); t,u=cue(1,'Alpha is'),cue(1,'Beta says'); label(960,265,'the gated delta rule',cue(0,'the gated'),'green',52)
        bx(110,470,280,150,'word','gray',54,None,.2); path([(400,520),(480,520),(480,400),(570,400)],s,INK,6); path([(400,570),(480,570),(480,740),(570,740)],s+.3,INK,6)
        for y,n,d,q,l,c,v in ((310,'alpha','the gate',t,'how much of the memory stays','orange',cue(1,'how much')),(650,'beta','the strength',u,'how strongly to replace one fact','blue',cue(1,'how strongly'))):
            if G_()<q: bx(585,y,480,180,'?','gray',62,None,s+.5)
            bx(585,y,480,180,n,c,62,d,q); label(1110,y+105,l,v,c,42,'l',740)
        ask(around(585,650,480,180),u+1.6,2.4,'blue')
    else:
        t,u=cue(2,'If alpha is 1'),cue(2,'If alpha is 0'); label(960,275,'alpha',b[2]+.1,'orange',56)
        for x,h,s,d,c,q,e in ((180,'1','pure delta rule','nothing fades','blue',t,cue(2,'nothing fades')),(1020,'0','memory cleared','at once','orange',u,cue(2,'the memory is'))): bx(x,340,720,200,h,'gray',110,None,q); arrow((x+360,555),(x+360,635),e,INK,8); bx(x,650,720,190,s,c,58,d,e+.3)
        ask([(180,890),(1740,890)],cue(2,'How does'),2)
def s06(b):
    lines('naive.py',[(54,'the gate fades the memory','orange',cue(0,'First, the')),(56,'look up the old value, take the difference','yellow',cue(0,'Then the rule')),(57,'beta sets the strength','blue',cue(0,'Beta sets')),(58,'write it in','green',cue(0,'and the result'))],gap=28)
    ask([(100,850),(1820,850)],cue(1,"First, it")+.2,2.4); label(960,905,'the model with this rule: Gated DeltaNet',cue(1,'is called'),'green',46); note('h is the memory. This is a plain version of the rule, one word at a time, from the first author’s library.')
def rail(t):
    "the empty part of three bars, up to 100 percent"
    with al(ez(t)):
        for i in range(3): box(420,330+i*190,1200*100/106,140,'#1B2027','#4A5361',2,8)
def s07(b):
    if G_()<b[1]-.05:
        h,a,o=cue(0,'hide one'),cue(0,'and ask'),cue(0,'Around it')
        for i in range(7):
            if i==3: bx(330,235+i*88,1260,72,'the hidden fact','yellow',36,None,h)
            else:
                bx(330,235+i*88,1260,72,'','gray',36,None,.1+i*.1); bx(330,235+i*88,1260,72,'the same line again','gray',36,None,o+.2+i*.15) if i==1 else None
        label(960,900,'what is the hidden fact?',a,'yellow',44); ask(around(330,499,1260,72,6),cue(0,"So there's"),2.4)
    else: label(90,265,'found, percent',b[1]+.1,'gray',44,'l'); rail(b[1]+.1); hbars([('DeltaNet',98.8,'blue',b[1]+.2,'99'),('Mamba 2',30.4,'orange',cue(1,'Mamba 2 often'),'30'),('Gated DeltaNet',91.8,'green',cue(2,'Gated DeltaNet'),'92')],y=330,x=420,W=1200,h=140,gap=190,mx=106); ask([(420,880),(1620,880)],cue(2,'What happens'),2); ask([(420,700),(1540,700)],cue(2,'But the lines'),2.2)
    if G_()>b[1]-.05:   # Mamba 2's whole memory gets paler with every word
        w,l=cue(1,'With every'),cue(1,'the fact is lost'); label(900,560,'its whole memory',w,'yellow',36,'l')
        for i in range(8):
            with al((1-i*.125)*ez(w+.4+i*.75)): box(900+i*78,580,62,62,P['yellow'][1],None,0,8)
        label(1565,612,'fact lost',l,'orange',40,'l')
    note('The paper’s model has 1.3 billion parameters. The text here has about 8,000 tokens, which are words or parts of words.') if G_()>b[1]-.05 else None
def s08(b):
    two=G_()>b[3]-.05
    if two:
        t=b[3]; label(90,265,'found, percent, twice as long',t+.1,'gray',44,'l'); rail(t+.1); hbars([('DeltaNet',14.4,'blue',t+.6,'14'),('Mamba 2',17,'orange',t+1.2,'17'),('Gated DeltaNet',29.6,'green',t+1.8,'30')],y=330,x=420,W=1200,h=140,gap=190,mx=106); ask([(420,880),(1000,880)],cue(3,'So the gated'),2.2,'green'); ask([(420,880),(1620,880)],cue(4,'But in training'),2.4); ask([(90,290),(720,290)],cue(4,"That's how well"),1.8); label(1330,265,'training: fast enough?',cue(4,"So the new"),'yellow',44)
    else:
        t=cue(1,'until it')
        if G_()<t-.3:
            pages(330,330,1260,420,6,.2,.2); ask([(330,790),(1590,790)],cue(0,'Every line'),2.2); label(960,265,'which one will it need?',cue(0,'The model can'),'yellow',44); h=cue(0,'is hidden'); bx(810,480,300,100,'fact','yellow',48,None,h); label(560,850,'the memory fills up',cue(0,'the memory fills'),'red',44); label(1330,850,'DeltaNet: one fact at a time',cue(1,'DeltaNet can only'),'blue',44); ask(around(810,480,300,100,8),cue(1,'replace one'),2.2)
            for i,(c,dx,dy) in enumerate((('blue',-70,-34),('red',60,-26),('green',-46,38),('purple',74,30),('orange',6,4))):   # the facts pile up on top of each other
                with al(.6*ez(cue(1,'and nothing else')+i*.95)): box(810+dx,480+dy,300,100,P[c][1],None,0,12)
        else: label(90,265,'found, percent',t-.2,'gray',44,'l'); rail(t-.2); hbars([('DeltaNet',18.6,'blue',t,'19'),('Mamba 2',56.2,'orange',cue(2,'and finds'),'56'),('Gated DeltaNet',92.2,'green',cue(2,'Gated DeltaNet'),'92')],y=330,x=420,W=1200,h=140,gap=190,mx=106); ask([(420,880),(1620,880)],cue(2,'almost always')+.6,2.2,'green'); ask([(420,675),(1540,675)],cue(2,'Mamba 2 clears'),1.8,'orange')
    note('Here the hidden fact is a number. The first text has about 4,000 tokens, the longer one 8,000.')
def s09(b):
    a,g,m,k=cue(0,"The text is"),cue(0,'Inside a'),cue(1,'only the'),cue(1,'The gate fits')
    for c in range(3):
        X=110+c*600
        for i in range(8):
            with al(ez(.1+i*.03+c*.1)): box(X+i*62,740,54,70,P['gray'][0],P['gray'][1],3,6)
        with al(ez(a+c*.3)): box(X-14,725,520,100,None,TX['yellow'],5,12)
        label(X+246,880,f'chunk {c+1}',a+.2+c*.3,'yellow',40); arrow((X+246,715),(X+246,625),g+c*.3,TX['blue'],8); bx(X+16,490,460,125,'all together','blue',46,None,g+.2+c*.3)
        if G_()>b[1]-.05:
            bx(X+66,270,360,120,'memory','purple',48,None,m+c*.6); arrow((X+246,480),(X+246,400),m+c*.6,TX['purple'],7)
            if c: arrow((X-165,330),(X+55,330),m+c*.6,TX['purple'],9); bx(X-140,215,170,72,'gate','orange',38,None,k+c*.4)
    ask(around(94,725,1720,100),cue(0,'with large'),2.4); ask([(110,440),(1800,440)],cue(1,'So what'),2)
def s10(b):
    bx(90,490,250,120,'one word','gray',42,None,.1)
    R=(('query','a question for the memory','blue',cue(0,'it makes a query'),cue(0,"That's a question")),('key','what the fact is about: Anna','yellow',cue(1,'makes a key'),cue(1,'The first says')),('value','the content: 30','purple',cue(1,'and a value'),cue(1,'The second is')),('alpha','how much of the memory stays','orange',cue(2,'Alpha says'),cue(2,'how much')),('beta','how strongly to replace','blue',cue(2,'and beta'),cue(2,'how strongly')))
    for i,(n,d,c,t,v) in enumerate(R):
        y=250+i*125; path([(345,550),(390,550),(390,y+50),(425,y+50)],t-.2,INK,5); bx(440,y,200,100,n,c,44,None,t); label(665,y+64,d,v,c,38,'l',510)
    if G_()>b[3]-.05:
        r,w,k=cue(3,'the gated'),cue(3,'updates'),cue(3,'and gives'); arrow((1185,550),(1255,550),b[3]+.2,TX['green'],9); bx(1275,480,520,130,'gated delta rule','green',50,None,r)
        tab(1435,235,50,w); label(1660,345,'memory',w+.1,'purple',40,'l'); arrow((1535,470),(1535,440),w+.3,TX['purple'],7); arrow((1535,620),(1535,690),k,INK,7); bx(1355,705,360,120,'answer','yellow',50,None,k+.2); ask(around(1355,705,360,120,10),cue(3,"But this")+.2,2.2)
    ask(around(440,375,200,225,10),cue(1,"That's a new"),2.4)
    ask([(425,620),(425,810)],cue(2,'And it')+.2,1.8,'orange')
    note('The fact is the example from before. Each part also passes through a few small steps that aren’t drawn.')
def chain(k):
    "the way out of the layer; step k is lit"
    for i,(n,c) in enumerate((('answer','yellow'),('same size','yellow'),('gate','orange'),('next layer','gray'))):
        x=230+i*380; bx(x,235,300,80,n,c if i==k or i==0 else 'gray',40,None,.1); 
        if i<3: arrow((x+308,275),(x+368,275),.1,INK,5)
def s10b(b):
    chain(1); u,v=cue(0,'very large'),cue(0,'and sometimes'); q=ez(cue(1,'scaled to'),1.6)
    for X,n,c,t,raw,to in ((230,'one answer','red',u,(.9,.5,1,.7,.4),(.54,.3,.6,.42,.24)),(1050,'another answer','blue',v,(.1,.16,.05,.13,.09),(.38,.6,.19,.49,.34))):
        with al(ez(t)):
            box(X,390,640,400,'#1B2027','#4A5361',2,12)
            for i in range(5): h=370*(raw[i]*(1-q)+to[i]*q); box(X+45+i*115,785-h,90,h,P[c][1],None,0,6)
        label(X+320,845,n+(': large numbers' if c=='red' else ': tiny numbers') if q<.5 else n,t+.2,c,42)
    label(960,905,'now both have about the same size',cue(1,'about the same')+1,'green',44); ask([(230,365),(1690,365)],cue(0,'Sometimes the')-.2,1.8); ask([(230,365),(1690,365)],cue(1,'Then the next'),2.6,'green'); note('The bars are an example.')
def s10c(b):
    chain(2)
    if G_()<b[1]-.05:
        t,g,p,h=cue(0,'For each part'),cue(0,'the word decides'),cue(0,"What's useful"),cue(0,'and the rest'); label(430,390,'the answer',t,'yellow',42); label(960,390,'the gate',g,'orange',42); label(1490,390,'goes on',p,'green',42)
        for i,(l,f,o) in enumerate(((.9,1,'open'),(.7,0,'shut'),(.55,1,'open'),(.8,0,'shut'))):
            y=420+i*108; m=p if f else h
            with al(ez(t+.2+i*.15)): box(230,y,400,84,'#1B2027','#4A5361',2,8); box(230,y,400*l,84,P['yellow'][1],None,0,8)
            bx(860,y,200,84,o,'orange' if f else 'gray',40,None,g+.2+i*.3)
            with al(ez(m)): box(1290,y,400,84,'#1B2027','#4A5361',2,8); f and box(1290,y,400*l*ez(m+.2,1),84,P['green'][1],None,0,8)
            if f: arrow((645,y+42),(845,y+42),m,TX['green'],6); arrow((1075,y+42),(1275,y+42),m+.4,TX['green'],6)
        ask([(990,345),(1290,345)],cue(0,'works like'),2,'orange'); note('Simplified. The gate can also be partly open.')
    else:
        for x,n,d,t,w in ((190,'alpha','works on the memory',cue(1,'Alpha works'),'memory'),(1010,'this gate','works on the answer',cue(1,'This gate'),'answer')):
            bx(x,400,720,150,n,'orange',60,None,t); arrow((x+360,565),(x+360,640),t+.5,INK,7); bx(x,655,720,150,w,'purple' if w=='memory' else 'yellow',56,None,t+.7); label(x+360,870,d,t+.9,'orange' if w=='answer' else 'purple',42)
        ask([(1010,890),(1730,890)],cue(1,'only works')+.8,1.4)
def s10d(b):
    for i,(n,d,c,t) in enumerate((('gated delta rule','uses the memory','green',cue(0,'It uses')),('same size','evens out the numbers','yellow',cue(0,'evens out')),('gate','lets through what’s useful','orange',cue(0,'and lets')))):
        x=110+i*590; bx(x,420,500,190,n,c,54,None,t); label(x+250,690,d,t+.4,c,42,'c',540)
        if i: arrow((x-80,515),(x-12,515),t-.1,INK,8)
    label(960,310,'one layer',.1,'gray',50); label(960,850,'is a memory enough?',b[1]+.1,'yellow',52); ask(around(110,420,500,190),b[1]+.3,1.8)
def s11(b):
    n=12; X=lambda i:150+i*137; c=lambda i:X(i)+58; k=2 if G_()>b[2]-.05 else 1 if G_()>b[1]-.05 else 0; near=cue(2,'Attention only'); far=cue(2,'Everything further')
    for i in range(n):
        col='gray'
        if k==2: col='blue' if i>7 and G_()>near else 'purple' if i<8 and G_()>far else 'gray'
        bx(X(i),650,116,90,'','gray',30,None,.1+i*.05); col!='gray' and bx(X(i),650,116,90,'',col,30,None,near if i>7 else far)
    label(960,810,'a long text',.6,'gray',42) if k<2 else None
    if k==0:
        t,l=cue(0,'has to be squeezed'),cue(0,'exact details'); bx(660,290,600,150,'memory','purple',56,'always the same size',cue(0,"The memory has"))
        for i in range(0,n,2): arrow((c(i),640),(960+(c(i)-960)*.33,455),t+i*.1,TX['purple'],5)
        label(960,890,'exact details can get lost',l,'red',48); ask(around(660,290,600,150),l+.8,1.8,'red')
    elif k==1:
        t,w=cue(1,'looks back'),cue(1,"that's a lot"); label(960,270,'attention',b[1]+.1,'blue',54)
        for i in range(n-1): m=(c(i)+c(n-1))/2; h=60+(c(n-1)-c(i))*.17; path([(c(n-1),640),(c(n-1)-10,640-h),(c(i)+10,640-h),(c(i),640)],t+(n-1-i)*.12,TX['blue'],4)
        label(960,890,'sees every detail, but it’s a lot of work',cue(1,'so it can see'),'yellow',46); ask([(c(n-1),760),(c(0),760)],w-.2,2.4)
    else:
        for i in range(8,n-1): h=50+(c(n-1)-c(i))*.2; path([(c(n-1),640),(c(n-1)-10,640-h),(c(i)+10,640-h),(c(i),640)],near+.3+(n-1-i)*.15,TX['blue'],5)
        bx(1255,330,500,130,'attention','blue',52,None,near); label((c(8)+c(11))/2,810,'nearby words',near+.6,'blue',44)
        bx(380,330,500,130,'memory','purple',52,None,far); label((c(0)+c(7))/2,810,'everything further back',far+.6,'purple',44)
        for i in range(0,8,2): arrow((c(i),640),(630+(c(i)-630)*.4,475),far+.3+i*.08,TX['purple'],5)
        ask([(150,870),(1770,870)],cue(2,'How do they'),1.8)
    if k==2: note('In the paper, nearby means the last 2,000 tokens, which are words or parts of words.')
def s11b(b):
    t=[cue(0,'First comes'),cue(2,'After each')+.2,cue(1,'Next comes'),cue(2,'After each')+.9]; N=(('gated delta rule','what’s far back','green',cue(0,'It brings')),('MLP, a small network','each word by itself','gray',cue(2,'works on')),('attention','details from nearby words','blue',cue(1,'It adds')),('MLP, a small network','each word by itself','gray',cue(2,'works on')+.4))
    for i,(n,d,c,v) in enumerate(N):
        y=745-i*145; bx(420,y,560,110,n,c,50,None,t[i]); label(1040,y+70,d,v,c,44,'l',720)
        if i: arrow((700,y+143),(700,y+116),max(t[i],t[i-1])+.2,INK,6)
    r=cue(2,'Then it all'); path([(410,365),(300,365),(300,800),(405,800)],r,TX['yellow'],7); label(280,590,'again',r+.3,'yellow',42,'r'); label(1040,265,'Gated DeltaNet-H1',cue(2,'Gated DeltaNet H1'),'yellow',50,'l'); label(700,900,'from bottom to top',.2,'gray',38); ask([(700,745),(700,330)],cue(2,'So there'),1.4)
def s11c(b):
    k=cue(2,'Gated DeltaNet on'); G='gated delta rule'
    def col(x,n,I,t):
        label(x+240,300,n,t[0],'yellow',48)
        for i,(s,c) in enumerate(I):
            y=700-i*155; bx(x,y,480,120,s,c,48,None,t[i+1])
            if i: arrow((x+240,y+152),(x+240,y+126),max(t[i+1],t[i])+.1,INK,6)
    col(720,'Gated DeltaNet-H1',[(G,'green'),('attention','blue')],[.2,.3,.4]); m=cue(0,'one more layer'); a=cue(0,'almost the same')-.3; col(1310,'Gated DeltaNet-H2',[('Mamba 2','orange'),(G,'green'),('attention','blue')],[a,cue(0,'from Mamba 2'),a+.3,a+.5]); ask(around(1310,700,480,120),m,1.8,'orange')
    if G_()>b[1]-.05:
        ask(around(1310,545,480,120),cue(1,'already has'),1.8,'green'); ask(around(1310,700,480,120),cue(1,'a whole layer'),1.8,'orange')
        ask([(1255,840),(1255,370)],cue(1,'in different'),1.6); label(1550,880,'this order worked best',cue(1,'worked best'),'yellow',40)
    if G_()>b[2]-.05: col(130,'Gated DeltaNet',[(G,'green')],[k,k+.2]); ask([(130,870),(1230,870)],cue(2,'Which one'),2)
    note('The MLP after every layer isn’t drawn here. The orders were compared in Table S.2, with smaller models.')
def s12(b):
    if G_()<b[1]-.05:
        q=cue(0,'how does this'); bx(310,340,820,150,'Ice in the sun will ...','gray',56,None,q)
        for y,s,c,t in ((270,'melt','green',cue(0,'melt')),(450,'sing','red',cue(0,'or sing'))): arrow((1145,415),(1275,y+60),t-.1,INK,6); bx(1290,y,320,120,s,c,54,None,t)
        label(960,700,'all models: same size, same training text',.3,'gray',46); ask(around(1290,270,320,120),cue(0,'or sing')+.8,1.6,'green'); note('The question is an example.'); return
    label(90,265,'common sense questions, percent right',b[1]+.1,'gray',44,'l'); u=cue(1,'Mamba 2'); hbars([('Gated DeltaNet',55.32-48,'green',cue(1,'Gated DeltaNet'),'55.3'),('Mamba 2',54.89-48,'orange',u,'54.9'),('DeltaNet',52.14-48,'blue',cue(1,'and further'),'52.1')]+([('Gated DeltaNet-H1',56.4-48,'purple',cue(2,'and H1'),'56.4'),('Gated DeltaNet-H2',56.18-48,'purple',cue(2,'The hybrid')+.4,'56.2')] if G_()>b[2]-.05 else []),y=300,x=430,W=1150,h=92,gap=118,mx=8.6); ask([(430,895),(1580,895)],cue(2,"The next test") if G_()>b[2]-.05 else 999,2); note('The bars start at 48. The transformer gets 52.3.')
def s13(b):
    if G_()<b[1]-.05:
        pages(330,300,760,420,3,.2,.2); f=cue(0,'to find one fact'); bx(480,470,460,100,'the fact','yellow',48,None,f); q=cue(0,'and then'); bx(1270,440,400,150,'question','blue',54,None,q); arrow((1255,515),(960,515),f-.2,TX['yellow'],8); label(960,850,'read, then find',f+.6,'yellow',46); return
    label(90,265,'finding facts in documents, percent right',b[1]+.1,'gray',44,'l'); hbars([('Gated DeltaNet',30.6,'green',cue(1,'Gated DeltaNet'),'30.6'),('Mamba 2',29.8,'orange',cue(1,'just ahead'),'29.8'),('transformer',37,'gray',cue(1,'The transformer'),'37.0')]+([('Gated DeltaNet-H1',39,'purple',cue(2,'H1 and'),'39.0'),('Gated DeltaNet-H2',40.1,'purple',cue(2,'H2 even'),'40.1')] if G_()>b[2]-.05 else []),y=300,x=430,W=1150,h=92,gap=118,mx=42); ask([(430,895),(1580,895)],cue(2,'With attention')-1.2,2,'purple'); ask([(430,895),(1580,895)],cue(2,"But all this") if G_()>b[2]-.05 else 999,2); ask([(430,640),(1440,640)],cue(1,"and it's clearly"),2,'yellow') if G_()<b[2]-.05 else None; note('The average of six tests, with texts cut to 2,000 tokens.')
def s14(b):
    F=chart(330,790,1450,320,'length of the text','words a second',.1,[('2,000',0),('16,000',1)],[('30,000',.25),('60,000',1)]); x=(0,1/3,2/3,1); u=cue(0,'as fast as DeltaNet'); v=cue(0,'and only a')
    def L(V,c,t,n,dy): V=[(a-20)/40 for a in V]; series(F,list(zip(x,V)),c,t,1.4); label(1475,F(1,V[-1])[1]+dy,n,t+1.2,c,42,'l',360)
    h=cue(0,'A higher'); arrow((1560,700),(1560,560),h,TX['yellow'],8) if G_()<cue(0,'Gated DeltaNet')-.1 else None; label(1600,640,'faster',h+.2,'yellow',44,'l') if G_()<cue(0,'Gated DeltaNet')-.1 else None
    L((46.1,45.7,45.8,45.9),'green',cue(0,'Gated DeltaNet'),'Gated DeltaNet',16); L((45.9,45.6,45.6,45.2),'blue',u,'DeltaNet',58); L((48.1,48.2,48.2,48.1),'orange',v,'Mamba 2',-8); ask([F(0,.64),F(1,.64)],v+1.8,2,'green')
    if G_()>b[1]-.05: L((55,47.6,37.9,26.5),'red',b[1]+.2,'transformer',14); w=cue(1,'the slower'); ask([F(1/3,.69),F(2/3,.4475),F(1,.1625)],w,2.2,'red'); label(960,255,'on long texts, Gated DeltaNet is ahead',cue(1,'Gated DeltaNet'),'yellow',46); ask([(330,875),(1780,875)],cue(1,"So the two"),2)
    note('Read off Figure 3, in tokens. The axis starts at 20,000. Models with 1.3 billion parameters on one H100 card.')
def s15(b):
    t,u=cue(0,'The delta rule'),cue(0,'The gated delta rule'); g=.95-.6*ez(cue(0,'clear the'),1.5); f=ez(cue(0,'replace a'),1.2)
    for X,n,c,q,V,C in ((120,'gate','orange',.2,[.9*g,.75*g,.85*g],['purple']*3),(700,'delta rule','blue',t,[.9,.75-.35*f,.85],['purple','blue','purple']),(1280,'both','green',u,[.9*(1-.6*ez(u+.8,1.2)),.75-.35*ez(u+.8,1.2),.85*(1-.6*ez(u+.8,1.2))],['purple','green','purple'])): label(X+260,270,n,q,c,54); bars(X,310,520,V,C,q,84)
    label(670,425,'+',t,'yellow',60); label(1250,425,'=',u,'yellow',60)
    if G_()>b[1]-.05: bx(120,670,820,125,'ahead of Mamba 2 and DeltaNet','green',46,None,b[1]+.2); k=cue(1,'And with a little'); bx(980,670,820,125,'H1 and H2: ahead of the transformer','purple',46,None,k); label(960,880,'arxiv.org/abs/2412.06464',k+1.6,TEAL,40)
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s06': [(90, 844, 1740, 0, 0, 10.5)], 's15': [(980, 670, 820, 125, 1, 6.7)]}
moves(globals(),MOVE)
