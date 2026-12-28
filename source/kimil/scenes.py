import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('gold','#43330F','#D9A441','#F3CD85'); color('red','#431D20','#C9565B','#F79A9A'); color('blue','#17304F','#3F86C9','#93C6F5'); color('yellow','#3A3812','#B9B23F','#E8E27E'); color('purple','#2C2B57','#6F6DE8','#B9B8FF'); color('green','#1C3A20','#4E9A4B','#97DB93'); color('tealx','#123834','#1F9A8E','#7FDCD2')   # Figure 3: gold Kimi Delta Attention, red full attention, blue experts, yellow norm. purple: Kimi Linear in the results, teal: full attention in the results
CH=['1 Introduction','3 The memory','4 The design','5.1 Recall','5.2 Choices','5.3 Sizes','5.4 The model','5.5 Results','5.6 Speed','8 Conclusion']
kit.SEC={0:'#DDE1E8',1:TX['gold'],2:TX['red'],3:TX['green'],4:TX['yellow'],5:TX['red'],6:TX['blue'],7:TX['purple'],8:TX['tealx'],9:TX['purple']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Long texts are expensive'),'s02':(2,'Section 4','2. The mix: three to one'),'s22':(2,'Section 4','2. Why the memory needs help'),'s03':(1,'Section 2.2','Background: add, correct, forget'),'s17':(0,'Section 1','Three key points'),'s18':(1,'Section 2.2','The problem: one gate for everything'),'s19':(1,'Section 3','What is a channel?'),'s04':(1,'Section 3','1. Every channel gets its own gate'),'s20':(1,'Section 3','Better use of a small memory'),'s23':(1,'Section 3','How strongly to write'),'s21':(9,'Section 8','Quality stays, long texts get cheaper'),'s05':(2,'Section 4','Inside the memory layer'),'s06':(1,'Section 3','The rule in code'),'s07':(1,'Section 3.2','The work behind many gates'),'s08':(3,'Section 5.1','Recall test: exact details'),'s09':(4,'Section 5.2','Why three to one?'),'s10':(4,'Section 5.2','No position information'),'s11':(7,'Section 5.5','3. A fair test'),'s12':(7,'Section 5.5','Long texts'),'s13':(7,'Section 5.5','Learning from rewards'),'s14':(8,'Section 5.6','The big gain: less to store'),'s26':(8,'Section 5.6','The big gain: speed on long texts'),'s27':(8,'Section 5.6','The big gain: many texts at once'),'s15':(6,'Section 5.4','The released model'),'s16':(9,'Section 8','In short'),'s24':(2,'Section 4','After every layer: experts'),'s25':(5,'Section 5.3','Five sizes: no loss in quality')}
FIG={'s01':'Background','s03':'Background','s02':'Drawn from Figure 3','s18':'Background','s19':'Drawn from Equation 1','s04':'New in Kimi Linear: Equation 1','s20':'New in Kimi Linear','s23':'Kept from DeltaNet: Equation 1','s22':'New in Kimi Linear','s21':'Paper: Tables 3 and 5, Figures 1 and 6','s05':'Drawn from Figure 3','s07':'Paper: Figure 2','s08':'Paper: Figure 4','s09':'Paper: Table 1','s10':'Paper: Table 5','s11':'Paper: Table 3','s12':'Paper: Table 5','s13':'Paper: Figure 6','s14':'Drawn from Section 1','s26':'Paper: Figure 7','s27':'Paper: Figure 1','s15':'Drawn from Figure 3','s24':'Drawn from Figure 3','s25':'Paper: Figure 5'}
G_=lambda:kit.G.T
def q_(z,a,b,c='yellow',d=1.8): d>.3 and pulse([a,b],z,z+d,TX[c],15)
def level(x,y,w,h,f,c,t,frame=True):
    "a container filled to the part f"
    with al(ez(t)):
        box(x,y,w,h,'#1B2027','#4A5361',3,10); f>.01 and box(x+6,y+h-6-(h-12)*f,w-12,(h-12)*f,P[c][1],None,0,7)
def s00(b):
    title_slide(b[0],['Kimi Linear:','An Expressive, Efficient','Attention Architecture'],[],'Kimi Team','Moonshot AI  ·  October 2025',[('Paper','arxiv.org/abs/2510.26692'),('Code','github.com/MoonshotAI/Kimi-Linear')])
    for i,(s,c) in enumerate((('full attention','red'),('memory','gold'),('memory','gold'),('memory','gold'))): bx(1370,260+i*115,400,95,s,c,42,None,-9)
def s01(b):
    if G_()<b[1]-.05:
        t=cue(0,'every new word'); s=cue(0,'So each'); label(90,275,'full attention',.1,'red',48,'l'); pages(90,320,1330,190,10,.3,.45); bx(1490,355,320,120,'new word','green',46,None,t)
        path([(1650,490),(1650,590),(160,590),(160,525)],t+.3,TX['yellow'],6)
        for i in range(1,10): arrow((160+i*133,590),(160+i*133,525),t+1.6-i*.12,TX['yellow'],5)
        for i in range(10):
            with al(ez(s+i*.12)): h=20+i*20; box(110+i*133,880-h,100,h,P['red'][1],None,0,4)
        label(1470,820,'cost per step',s+.8,'red',42,'l')
    else:
        t,u=cue(1,'It stays'),cue(1,'But so far'); label(90,275,'linear attention',b[1]+.1,'gold',48,'l'); pages(90,320,1100,190,8,b[1]-.6,.05)
        for i in range(8): arrow((160+i*137,520),(520+i*32,625),b[1]+.4+i*.12,TX['green'],5)
        bx(440,635,420,170,'memory','gold',60,None,b[1]+.2); label(650,870,'one table, always the same size',cue(1,'fixed size'),'gold',44)
        label(1320,430,'cheap',t,'green',60,'l'); 
        w=cue(1,'it gave worse'); label(1090,700,'right answers',u,'gray',42,'l')
        for i,(n,v,c,q) in enumerate((('full attention',400,'red',u+.3),('linear attention',265,'gold',w))): bx(1090,725+i*85,max(8,v*ez(q,.8)),66,'',c,30,None,q); label(1525,772+i*85,n,q,c,42,'l',330)
        q_(w+1,(1090,900),(1490,900),'red',2); note('The two bars are a drawing, not measured.')
def named(x,y,w,h,s,n,c,t):
    with al(ez(t)): box(x,y,w,h,P[c][0],P[c][1],4,12); text(x+w/2,y+54,s,50,INK,1,an='c'); text(x+w/2,y+98,n,36,TX[c],1,an='c')
F4=(('Anna',.9),('Paris',.8),('rain',.7),('coat',.6))
def s03(b):
    k=0 if G_()<b[1]-.05 else 1 if G_()<b[2]-.05 else 2; t0=.1
    for i,(s,c) in enumerate((('add','gray'),('correct','blue'),('forget','green'))): named(130+i*570,205,520,115,s,('linear attention','DeltaNet','Gated DeltaNet')[i],c,(.1,b[1],b[2])[i]); i and arrow((655+(i-1)*570,262),(695+(i-1)*570,262),(b[1],b[2])[i-1]-.2,INK,7)
    r=cue(0,'Now both'); l,w,z=cue(1,'It looks up'),cue(1,'and writes'),cue(1,'So Paris'); g,o,f=cue(2,'with a gate'),cue(2,'When the gate'),cue(2,'everything in')
    ta=(cue(0,'Anna lives'),cue(0,'in Paris'),cue(0,'in Paris')+.5,cue(0,'in Paris')+.8)
    fd=1-.65*ez(f+.3,1.8)
    for i,(s,v) in enumerate(F4):
        x=290+i*350; v2=v*(fd if k==2 else 1)
        if k==0:
            with al(ez(.1+i*.12)): box(x,420,290,300,'#1B2027','#4A5361',3,10)
        with al(ez(ta[i] if k==0 else .1)):
            box(x,420,290,300,'#1B2027','#4A5361',3,10); 
            if i==1 and k==0 and G_()>r-1: a=ez(r-.8); box(x+6,714-288*v,139,288*v,P['gold'][1],None,0,7); box(x+145,714-288*v*a,139,288*v*a,P['purple'][1],None,0,7)
            else: box(x+6,714-288*v2,278,288*v2,P['purple' if i==1 and (k==2 or k==1 and G_()>z) else 'gold'][1],None,0,7)
        n='Rome' if i==1 and (k==2 or k==1 and G_()>z) else s
        label(x+145,785,'Paris + Rome' if i==1 and k==0 and G_()>r-.5 else n,ta[i] if k==0 else .1,'purple' if n=='Rome' or i==1 and k==0 and G_()>r-.5 else 'gold',44,w=330)
    if k==0: bx(690,335,190,62,'Rome','purple',42,None,cue(0,'Later')); label(785,875,'mixed up',cue(0,'and they get'),'red',50); q_(cue(0,'and they get'),(300,815),(1260,815),'red')
    if k==1:
        label(785,392,'look up',l,'blue',44) if G_()<w else label(785,392,'− Paris + Rome',w,'purple',44,w=420); label(785,875,'corrected',z+.2,'blue',50); q_(l,(640,815),(930,815),'blue',w-l); q_(z+1,(300,815),(1630,815),'blue',2)
    if k==2:
        line([(290,365),(1630,365)],P['green'][1],12,ez(o,.8)); label(250,380,'gate',g,'green',46,'r'); [arrow((435+i*350,372),(435+i*350,412),o+.4+i*.1,TX['green'],7) for i in range(4)]
        label(960,875,'everything fades',f+.8,'green',50); q_(f+1.8,(300,815),(1620,815),'green',2)
    note('The words are an example. In the model, the memory holds only numbers.')
NM=(('Anna','gold'),('Rome','gold'),('rain','blue'),('coat','gold'))
def cells(x,y,n,w,h,i,f,c='gold',nums=False,gap=10):
    "one row of the memory table, faded to the part f"
    for j in range(n):
        v=(2+(i*5+j*3)%8)/10
        box(x+j*(w+gap),y,w,h,'#1B2027','#4A5361',2,8)
        with al(f): box(x+j*(w+gap),y,w,h,P[c][0],P[c][1],3,8); nums and text(x+j*(w+gap)+w/2,y+h/2+15,f'{v:.1f}',42,INK,1,an='c')
def card(i,t,a,t2=0):
    x=95+i*592; c=('gold','red','purple')[i]
    with al(ez(t)):
        box(x,235,548,560,'#171C22',P[c][1],5,16); dot(x+70,305,40,P[c][1]); text(x+70,323,str(i+1),52,BG,1,an='c'); text(x+130,323,('a better memory','the mix','a fair test')[i],50,INK,1)
        if i==0:
            for k in range(4): bx(x+50,390+k*78,80,60,'','green',30,None,t+.2+k*.12); cells(x+165,390+k*78,4,76,60,k,1)
        if i==1:
            for k in range(4): box(x+74,624-k*78,400,62,P['red' if k==3 else 'gold'][1],None,0,8); text(x+274,668-k*78,'full attention' if k==3 else 'memory',40,BG,1,an='c')
        if i==2:
            for k,(n,h,q) in enumerate((('full attention',190,'tealx'),('Kimi Linear',255,'purple'))): box(x+55+k*235,645-h*ez(t+.3,.8),205,h*ez(t+.3,.8),P[q][1],None,0,8); text(x+157+k*235,690,n if k else 'full att.',38,TX[q],1,an='c')
    label(x+274,765,a,t2 or t+.4,c,42,w=510)
def s17(b):
    T=[cue(0,'One: a'),cue(0,'Two: a'),cue(0,'And three')]; q_(.5,(95,215),(1827,215),'gray',T[0]-.6)
    for i,a in enumerate(('forgets more precisely','a little full attention','same size, same text')): card(i,T[i],a)
    for i in range(3): q_(T[i]+.7,(105+i*592,825),(630+i*592,825),('gold','red','purple')[i],1.6)
    note('The pictures are drawings. The bars are not measured.')
def s18(b):
    k=0 if G_()<b[1]-.05 else 1; r,a=cue(0,'The rain was'),cue(0,'But Anna'); c,f,af,o,st,rs=cue(1,'If it closes'),cue(1,'the rain fades'),cue(1,'and Anna fades'),cue(1,'If it leaves'),cue(1,'Anna stays'),cue(1,'But the rain')
    lv=1-.75*ez(c+.5,1.4)+.75*ez(o+.3,1.2) if k else 1; cl=ez(c,.6)-ez(o,.6) if k else 0
    line([(290,300),(1630,300)],P['green'][1],12); label(260,318,'gate',.1,'green',46,'r'); label(1660,318,'closed' if cl>.5 else 'open',.1,'green',46,'l')
    for i,(s,v) in enumerate((('Anna',.9),('Rome',.8),('rain',.7),('coat',.6))):
        x=290+i*350; arrow((x+145,308),(x+145,362),.2+i*.1,TX['green'],7); hot=i in(0,2)
        box(x,370,290,320,'#1B2027','#4A5361',3,10); box(x+6,684-308*v*lv,278,308*v*lv,P['blue' if i==2 else 'gold'][1],None,0,7); label(x+145,755,s,.1,'blue' if i==2 else 'gold',46)
    label(1135,835,'can go',r+.6,'green',50); label(435,835,'should stay',a+.4,'yellow',50)
    if k==0: q_(r+1.2,(1000,865),(1270,865),'green',1.4); q_(a+1.2,(300,865),(570,865),'yellow',1.8)
    else:
        if G_()<o: label(435,900,'fades, too',af+.3,'red',50); label(1135,900,'fades',f+.3,'green',50)
        else: label(435,900,'stays',st,'green',50); label(1135,900,'stays, too',rs+.3,'red',50); q_(rs+1.2,(1000,775),(1270,775),'red',2)
    note('The words are an example.',y=950) if 0 else None
def s19(b):
    t,r,c=cue(0,"It's a table"),cue(0,'One row'),cue(0,'is called'); T=[cue(1,'one is about'),cue(1,'and one about Rome'),cue(1,'One is about the rain'),cue(1,'and one about her')]; k=G_()>b[1]-.05
    for i in range(4):
        with al(ez(.1+i*.6)): cells(420,265+i*145,3,315,115,i,1,NM[i][1] if k and G_()>T[i] else 'gold',True)
        k and label(390,340+i*145,NM[i][0],T[i],NM[i][1],54,'r')
        label(1420,340+i*145,'channel',c+(.2+i*.35),'yellow',50,'l')
    label(200,340,'memory',.1,'gold',54) if not k else None
    with al(ez(r)*(1-ez(c+1.4))): box(408,253,988,139,None,P['yellow'][1],6,12)
    q_(2.4,(420,872),(1390,872),'gold',2); q_(b[1]+.3,(420,872),(1390,872),'gold',2.4); note('Simplified. In the model, there are 128 channels, and one row does not stand for one word.')
def panel(x,h,s,c,t,G,on,f,one=None):
    label(x+30,265,h,t,c,48,'l'); label(x+390,265,s,t,'gray',44,'l') if s else None
    for i in range(4):
        y=300+i*125
        with al(ez(t+.1+i*.1)): cells(x+345,y,4,108,100,i,f[i],NM[i][1])
        label(x+30,y+66,NM[i][0],t+.1+i*.1,NM[i][1],48,'l')
        if not one:
            with al(ez(on+i*.3)): box(x+180,y,130,100,P['green'][0],P['green'][1],4,12); text(x+245,y+66,G[i],52,INK,1,an='c')
    if one:
        with al(ez(on)): box(x+180,300,130,475,P['green'][0],P['green'][1],4,12); text(x+245,555,G[0],56,INK,1,an='c')
def s04(b):
    e,n=cue(0,'Every channel'),cue(0,'The authors call'); g=G_(); 
    if g<b[1]-.05:
        for i in range(4):
            y=265+i*140
            with al(ez(.1+i*.1)): cells(700,y,6,140,115,i,1,NM[i][1])
            label(420,y+75,NM[i][0],.1+i*.1,NM[i][1],54,'r')
            with al(ez(e+i*.4)): box(480,y,160,115,P['green'][0],P['green'][1],5,12); text(560,y+74,'gate',48,INK,1,an='c')
        label(960,890,'Kimi Delta Attention',n+.5,'purple',64); q_(e+1.8,(560,850),(560,250),'green',1.8) if 0 else None; q_(.6,(700,835),(1590,835),'gold',max(1,e-.8)); q_(n+1.6,(600,915),(1320,915),'purple',2); return
    o,h,l=cue(1,'one gate worked'),cue(1,"If it's set"),cue(1,'every row'); fl=1-.5*ez(l,1)
    panel(75,'one gate for all','','gray',b[1]+.1,('1' if g<h else '½',),o,(fl,)*4,1); label(480,850,'one gate: all fade the same',l+.6,'gray',44,w=800)
    if g<b[2]-.05: q_(l+1.4,(100,880),(860,880),'gray',2); return
    A,Rm,C,Z=cue(2,'So Anna'),cue(2,'and Rome'),cue(2,'The coat'),cue(2,'And the rain'); t=b[2]+.1; k=g>b[3]-.05
    line([(960,230),(960,900)],'#3A424E',3); GT=['1' if g>q else '' for q in (A,Rm)]+['0' if g>Z else '','¾' if g>C else '']
    panel(985,'a gate for every channel','','purple',t,GT,t+.3,(1,1,1-ez(Z+.2,.9),1-.3*ez(C+.2,.9)))
    if not k: label(1400,850,'own gates: each fades on its own',Z+1,'purple',44,w=840); q_(Z+2,(1010,880),(1790,880),'purple',2)
    else:
        w=cue(3,'The model sets'); z=cue(3,'it can choose'); bx(1080,815,300,80,'each word','yellow',46,None,w); arrow((1230,812),(1230,782),w+.5,TX['yellow'],7); label(1410,868,'keep or forget',z,'green',48,'l'); q_(w+1.2,(1150,790),(1150,300),'yellow',2.2) if 0 else None
        for i in range(4):
            with al(ez(w+.7+i*.15)*(1-ez(z+.2))): box(1165,300+i*125,130,100,None,P['yellow'][1],8,12)
        q_(z+.8,(1410,890),(1790,890),'green',2)
    note('½ is an example. The colors show how much is left.' if 0 else 'The gates are examples.',y=944)
def s20(b):
    m,c,n=cue(0,'Space is'),cue(0,'When the rain'),cue(0,'its row is'); w,k,u=cue(0,'like Anna'),cue(1,'And Anna'),cue(1,'So the same')
    box(440,240,1010,590,None,'#6A7382',4,14); label(1480,300,'fixed size',.4,'gray',48,'l'); label(1480,360,'space is tight',m,'red',48,'l')
    for i in range(4):
        y=262+i*142; f=1-ez(c+.3,1) if i==2 else 1
        with al(ez(.1+i*.1)): cells(462,y,6,152,118,i,f,NM[i][1])
        if i==2:
            with al(ez(w)): cells(462,y,6,152,118,5,1,'green')
            with al(ez(n)*(1-ez(w))): text(945,y+78,'free',56,TX['green'],1,an='c')
            label(410,y+76,'new job' if G_()>w else 'rain',.3,'green' if G_()>w else 'blue',54,'r')
        else: label(410,y+76,NM[i][0],.1+i*.1,NM[i][1],54,'r')
    if G_()>k-.1:
        with al(ez(k)): box(452,252,986,138,None,P['yellow'][1],7,12)
        label(1480,460 if 0 else 420,'stays long',k+.4,'yellow',48,'l')
    q_(.8,(440,855),(1450,855),'gray',max(.6,m-.4)); q_(w+1,(462,680),(1430,680),'green',2); q_(k+1,(462,400),(1430,400),'yellow',2.2); label(945,895,'the same memory, better used',u+.3,'purple',52); q_(u+1.2,(462,840),(1430,840),'purple',2); note('Simplified example.',y=944)
def s05(b):
    N=(('query','question','blue',cue(0,'a query'),cue(0,'a question')),('key','label','blue',cue(0,'a key'),cue(0,'a label')),('value','content','blue',cue(0,'and a value'),cue(0,'and the content')),('strength','as before','yellow',cue(1,'The strength'),cue(1,'is the same')),('gates','new','green',cue(1,'But the gates'),cue(1,'are new')))
    A,o=cue(2,'All of this'),cue(2,'And out')
    bx(100,830,1400,75,'each word','green',44,None,.1)
    for i,(s,d,c,t,u) in enumerate(N):
        x=235+i*280; arrow((x,825),(x,745),t-.1,INK,5); bx(x-125,655,250,85,s,c,46,None,t) if s!='gates' else [bx(x-125+j*65,655,56,85,'','green',30,None,t+j*.25) for j in range(4)]; label(x,630,d if s!='gates' else 'new gates',u,'purple' if s=='gates' else 'gray',42,w=270) if G_()<A or i>2 else None; arrow((x,650) if i<3 else (x,590),(x,572),A+i*.12,TX[c],7)
    with al(ez(.1)*(1-ez(A)*.99)): box(100,460,1400,105,None,'#4A5361',3,8)
    bx(100,460,1400,105,'Kimi Delta Attention','gold',60,None,A) if G_()>A-.2 else None
    if G_()>b[2]-.05:
        arrow((800,455),(800,365),o,INK,8); bx(560,245,480,112,'answer','purple',56,None,o+.2); q_(o+.9,(560,380),(1040,380),'purple',2)
    note('Simplified from Figure 3.',y=934)
def s06(b):
    L=open('src_code/naive.py').read().split('\n'); a=[i for i,l in enumerate(L) if 'q_i, k_i, v_i, g_i, b_i = q[:, i]' in l][0]
    F,U,W,R=cue(0,'First, the'),cue(0,'the layer looks'),cue(0,'and writes'),cue(1,'Last, the'); z=cue(1,'Then the next')
    l2=L[a+2].strip(); j=l2.index('v_i - ('); rows=((235,120,(L[a+1].strip(),),'fade','green',F,U),(395,175,(l2[:j].strip(),'      '+l2[j:]),'look up, write','gold',U,R),(610,120,(L[a+3].strip(),),'read','purple',R,z))
    for i,(y,h,T,s,c,t,e) in enumerate(rows):
        on=t<=G_()<e
        with al(ez(.1+i*.15)): box(420,y,1410,h,'#0B0D11',P[c][1] if on else LINE,4,10)
        bx(90,y,300,h,s,c,50,None,t)
        with al(ez(t+.2)):
            for k,tx in enumerate(T): text(445,y+(72 if len(T)==1 else 72+k*58),tx,29,'#F3EFF6',False,True)
    for y,w,s,c,t in ((208,130,'new','purple',F+.5),(368,230,'as before','gray',cue(0,'The rest')+.2)):
        with al(ez(t)): box(1810-w,y,w,50,P[c][1],None,0,10); text(1810-w/2,y+37,s,36,BG,1,an='c')
    X=[475+i*170 for i in range(8)]; p=(G_()-z)/2.6
    for i,x in enumerate(X):
        with al(ez(.4+i*.05)): box(x,790,130,80,P['green' if 0<=p*8-i<1 else 'gray'][0],P['green' if 0<=p*8-i<1 else 'gray'][1],4,8)
    label(390,845,'words',.5,'gray',44,'r'); q_(F+1.6,(430,765),(1800,765),'green',U-F-1.8); q_(U+1.2,(430,765),(1800,765),'gold',R-U-1.4); q_(z,(480,765),(1800,765),'green',2.4)
    note('S is the memory, g the gates. From the plain version in the library the team links to.')
def s07(b):
    c,g=cue(0,'the text is'),cue(0,'a graphics')
    for i in range(24):
        with al(ez(.1+i*.02)): box(97+i*72+(i//8)*10,240,60,75,P['gray'][0],P['gray'][1],3,6)
    for k in range(3):
        with al(ez(c+k*.2)): box(86+k*586,226,580,103,None,TX['yellow'],5,12)
        arrow((376+k*586,335),((800,962,1120)[k],(420,385,420)[k]),g+k*.15,TX['green'],7)
    chip(842,392,240,110,g+.3,g+2,'green',8)
    if G_()>b[1]-.05:
        t,u=b[1]+.1,cue(1,'and makes'); label(560,560,'time for 64,000 tokens',t,'gray',42,'l'); hbars([('general version',60,'gray',t+.3,''),('new rule',30,'gold',u,'about half')],y=595,x=560,W=1000,h=100,gap=135,mx=62); q_(t+1.2,(560,712),(1520,712),'gray',u-t-1.4); note('Read off Figure 2. Only the core step is timed. Tokens are words, or pieces of words.')
def s08(b):
    if G_()<b[1]-.05:
        a,o,h,k,c=cue(0,'The attention layers'),cue(0,'the memory can'),cue(0,'But how much'),cue(0,'for the new memory'),cue(0,"Full attention isn't")
        for i in range(4): bx(130+i*430,260,380,140,'memory' if i<3 else 'full attention','gold' if i<3 else 'red',48,None,.1+i*.12)
        with al(ez(a+.6)*(1-ez(o))): box(1404,244,412,172,None,P['red'][1],6,14)
        with al(ez(o)): box(114,244,1272,172,None,P['yellow'][1],6,14)
        label(750,475,'can lose exact details',o+.4,'red',50); label(960,580,'how much does each memory lose?',h+.2,'green',56)
        [bx(330+i*430,630,400,130,n,q,46,None,k+i*.5) for i,(n,q) in enumerate((('new memory','gold'),('Gated DeltaNet','gray'),('Mamba 2','blue')))]
        strike(1420,260,380,140,c+.3); q_(c+1,(330,800),(1590,800),'green',2); return
    if G_()<b[2]-.05:
        W=['Eva','1','Tom','3','Anna','0','Mia','8','Ben','5','Leo','4']; bb,g,u=cue(1,'Anna has'),cue(1,'and Ben has'),cue(1,'Later')
        for i in range(6):
            c,t=('red',bb) if i==2 else ('blue',g) if i==4 else ('gray',99); X=95+i*292; on=G_()>t
            bx(X,290,270,125,W[2*i]+'   '+W[2*i+1],c if on else 'gray',56,None,.1+i*.45)
        for i,(a,z,c) in enumerate((('Anna?','0','red'),('Ben?','5','blue'))): x=330+i*740; bx(x,600,200,140,a,c,56,None,u+.8+i*.5); arrow((x+215,670),(x+330,670),u+1.1+i*.5,INK,8); bx(x+345,600,200,140,z,c,68,None,u+1.3+i*.5)
        q_(1.2,(100,450),(1780,450),'gray',bb-1.3); q_(g+.6,(100,450),(1780,450),'gray',2.2); q_(u+2.6,(330,790),(1610,790),'yellow',3); note('The paper’s own example uses single letters instead of names.'); return
    n,g,m=cue(2,'The new memory'),cue(2,'Gated DeltaNet'),cue(2,'And Mamba'); w,h=cue(4,'with a list'),cue(4,'even the new'); s2=G_()>b[4]-.05
    label(200,240,'right answers',b[2],'gray',46,'l'); line([(180,790),(1740,790)],MUT,4,ez(b[2]))
    for i,(s,v,v2,c,t) in enumerate((('new memory',100,48,'gold',n),('Gated DeltaNet',79,29,'gray',g),('Mamba 2',0,0,'blue',m))):
        x=260+i*500; H=lambda q,r:max(6,430*q/100*ez(r,.8))
        with al(ez(t)): box(x,790-H(v,t),200,H(v,t),P[c][1],None,0,8)
        label(x+100,770-H(v,t),f'{v}%',t+.2,c,54); label(x+100 if not s2 else x+205,850,s,t,INK,46)
        if s2:
            with al(ez(h+i*.4)): r=h+i*.4; box(x+215,790-H(v2,r),200,H(v2,r),P[c][0],P[c][1],5,8)
            label(x+315,770-H(v2,r),f'{v2}%',h+.2+i*.4,c,54)
    q_(m+1.2,(200,895),(1720,895),'gray',2) if G_()<b[3] else None
    dr,kp=cue(3,'The model can drop'),cue(3,'and still keep'); label(1480,480,'separate gates',cue(3,'the separate'),'gold',50); label(1480,560,'drop what it doesn’t need',dr,'gray',42,w=560); label(1480,625,'keep what matters',kp,'green',42,w=560); q_(kp+1,(1240,650),(1720,650),'green',1.8) if not s2 else None
    s2 and q_(h+1.3,(200,895),(1720,895),'gold',2); s2 and q_(cue(4,"That's the weak")+.2,(200,895),(1720,895),'red',2.6); label(1300,300,'light: shorter list',b[2]+.3,'gray',42,'l',480); label(1300,360,'dark: twice as long',w,'gray',42,'l',480)
    note('Read off Figure 4: 1,024 and 2,048 tokens. At 256 tokens, Mamba 2 gets about 98%. Small models with two layers.',y=934)
def s02(b):
    t,u,v=cue(0,'after three'),cue(0,'comes one'),cue(0,'And this'); m,a=cue(1,'The memory layers'),cue(1,'The attention layers')
    for i in range(8):
        with al(ez(.1+i*.05)): box(560,820-i*82,520,68,'#151A20','#4A5361',2,8)
    nm,hr=cue(0,'In a normal'),cue(0,"Here, it's"); label(235,226,'a normal model',nm,'gray',40,w=330); label(820,226,'Kimi Linear',hr,'purple',44)
    for i in range(8):
        with al(ez(nm+.3+i*.12)): box(90,820-i*82,290,68,P['red'][0],P['red'][1],2.5,8)
        i in(0,3,7) and label(235,868-i*82,'full attention',nm+.5+i*.12,'red',38,w=280)
    I=[('memory','gold',t+i*.25) for i in range(3)]+[('full attention','red',u)]
    for i in range(8):
        s,c,q=I[i%4]; q=q if i<4 else v+(i-4)*.15; y=820-i*82
        if i<4: bx(560,y,520,68,s,c,42,None,q)
        else:
            with al(ez(q)): box(560,y,520,68,P[c][0],P[c][1],2.5,8)
    arrow((820,925),(820,895),.1,INK,6); label(525,760,'3×',t+.8,'gold',56,'r'); label(525,625,'1×',u+.2,'red',56,'r')
    for y,w,s,c,q in ((755,20,'cheap','gold',m),(330,0,'sees every word','red',a)): line([(1095,y if c=='gold' else 608),(1240,y if c=='gold' else 400)],TX[c],6,ez(q)); 
    bx(1260,740,520,120,'cheap','gold',54,None,m) if 0 else None
    label(1265,772,'stays cheap',m+.2,'gold',52,'l'); label(1265,400,'sees every word',a+.2,'red',52,'l')
    for i in range(6):
        with al(ez(a+.4+i*.1)): box(1265+i*90,250,72,80,P['gray'][0],P['gray'][1],3,6)
    q_(a+1,(1265,350),(1790,350),'red',1.6); q_(.4,(820,905),(820,850),'green',t-.4)
def s09(b):
    lo,t=cue(0,'The bars'),cue(0,'Three to one'); f,e=cue(1,'With fewer'),cue(1,'And with attention'); label(110,265,'how unsure the model is',lo-.1,'gray',44,'l'); label(1100,265,'lower is better',cue(0,'lower is'),'yellow',44,'l'); line([(100,720),(1810,720)],MUT,4,ez(.1))
    q_(.6,(130,735),(1790,735),'gold',max(1,lo-.7)); D=((0,1,5.77,'red',e),(1,1,5.66,'gray',cue(1,'One to one')),(3,1,5.65,'green',t),(7,1,5.70,'gray',f),(15,1,5.82,'gray',f+.5))
    for i,(k,n,v,c,q) in enumerate(D):
        x=140+i*340; h=(v-5.55)*1450*ez(q,.7)
        with al(ez(q)): box(x,720-h,240,h,P[c][1],None,0,8)
        label(x+120,705-h,f'{v:.2f}',q+.2,c,50)
        for j in range(k+1):
            with al(ez(.3+i*.25+j*.02)): box(x+j*(16 if k==15 else 30)+(120-(k+1)*(8 if k==15 else 15)),745,12 if k==15 else 24,60,P['red' if j==k else 'gold'][1],None,0,4)
        label(x+120,860,('only attention',f'{k} to 1')[k>0],.3+i*.25,INK,42,w=330)
    label(600,625,'costs more',cue(1,'but it costs'),'red',42) if 0 else None; q_(cue(1,'but it costs'),(480,900),(720,900),'red',1.6); q_(e+1.2,(130,900),(1790,900),'red'); note('Memory layers (gold) for each attention layer (red). The bars start at 5.55. Measured on new text.',y=934)
def s10(b):
    a,p,m,k=cue(1,"Attention can't"),cue(1,'So models'),cue(1,'But the memory'),cue(1,'So they already'); l,o=cue(2,'The team leaves'),cue(2,'And on long'); W=('Anna','went','home')
    if G_()<b[1]-.05:
        f=cue(0,'They also'); w=cue(0,'the few attention')
        for i in range(4): bx(130+i*430,430,380,150,'memory' if i<3 else 'full attention','gold' if i<3 else 'red',48,None,.1+i*.15)
        with al(ez(w)): box(1404,414,412,182,None,P['yellow'][1],7,14)
        label(1610,690,'still needs?',w+.4,'yellow',50); q_(f,(130,620),(1370,620),'yellow',1.8); return
    if G_()<b[2]-.05:
        label(90,290,'attention',a-.2,'red',50,'l'); label(90,670,'memory',m-.2,'gold',50,'l'); q_(p+1.8,(600,515),(1600,515),'yellow',2)
        for i,s in enumerate(W):
            x=(520,960,1400)[i]; y=(235,265,240)[i]; bx(x,y,280,105,s,'red',48,None,a+i*.15); bx(x+80,385,120,80,str(i+1),'yellow',50,None,p+.3+i*.2); bx(x,610,280,105,s,'gold',48,None,m+i*.3)
            i and arrow((x-155,662),(x-8,662),m+.2+i*.3,TX['gold'],8)
        label(1100,530,'position information',p+.5,'yellow',46); label(1100,800,'reads in order',k,'gold',50); return
    label(1100,365,'the memory already knows the order',cue(2,"don't need"),'gold',46) if G_()<o else None
    for i in range(3): bx(520+i*440+80,225,120,80,str(i+1),'yellow',50,None,b[2]-.3); 
    [strike(600+i*440,225,120,80,l+.2+i*.15) for i in range(3)]; hbars([('with positions',51.8-45,'gray',o,'51.8'),('without',54.5-45,'purple',cue(2,'the model does'),'54.5')],y=440,x=520,W=1100,h=130,gap=175,mx=10); label(520,410,'average on long texts',o,'gray',44,'l'); q_(o+2.4,(530,800),(1560,800),'purple',2); note('Eight tests. The bars start at 45.')
def s11(b):
    if G_()<b[1]-.05:
        s1,s2,O=cue(0,'the same size'),cue(0,'the same text'),(cue(0,'One uses'),cue(0,'one mixes'),cue(0,'one is Kimi'))
        for i,(s,c,f) in enumerate((('full attention','tealx','AAAA'),('with Gated DeltaNet','gray','ggga'),('Kimi Linear','purple','kkka'))):
            x=170+i*560
            with al(ez(.2+i*.25)): box(x,300,460,430,'#171C22',P[c][1],4,14)
            label(x+230,275,s,.3+i*.25,c,48)
            o=O[i]-.2; q_(o+.6,(x,285),(x+460,285),c,1.4)
            for j,q in enumerate(f):
                with al(ez(o+j*.15)): box(x+40,630-j*100,380,80,P['red' if q in 'Aa' else 'gray' if q=='g' else 'gold'][1],None,0,8)
            page(x+190,745,80,80,s2+i*.15,'gray',4,1)
        label(960,895,'same size, same text',s1,'yellow',46); q_(s2,(180,738),(1750,738),'yellow',1.6); return
    k,m,n=cue(1,'Kimi Linear is'),cue(1,'It leads'),cue(1,'but not'); label(480,275,'hard knowledge test',b[1],'gray',46,'l')
    hbars([('full attention',47.2-40,'tealx',b[1]+.4,'47.2'),('Gated DeltaNet',47.9-40,'gray',b[1]+.8,'47.9'),('Kimi Linear',51-40,'purple',k,'51.0')],y=310,x=480,W=1150,h=120,gap=150,mx=11.6)
    C='1'*8+'0'+'0'+'1'*4
    for i in range(14):
        on=i in(0,1,2,3,4,5,6,7,8,10,11,12,13); w=n if i==9 else m+.1+i*.05
        with al(ez(w)): box(480+i*82,790,68,68,P['purple' if i!=9 else 'gray'][1],None,0,8)
    label(450,842,'ahead or level',m,'purple',44,'r',340); note('MMLU-Pro, percent right. The bars start at 40. Squares: the 14 tests in Table 3. One is won by the mix with Gated DeltaNet.',y=934)
def s12(b):
    k,g=cue(0,'Kimi Linear is'),cue(0,'the mix with'); label(480,275,'average of eight tests',.1,'gray',46,'l')
    for i in range(8): page(1040+i*82,205,62,80,.3+i*.1,'gray',4,i)
    q_(g+1.5,(490,885),(1600,885),'gray'); q_(k+1.4,(490,885),(1600,885),'purple'); hbars([('full attention',52.2-45,'tealx',.6,'52.2'),('Kimi Linear',54.5-45,'purple',k,'54.5'),('Gated DeltaNet',51.2-45,'gray',g,'51.2')],y=330,x=480,W=1150,h=135,gap=180,mx=10); note('The bars start at 45. In two of the eight tests, full attention is ahead of Kimi Linear.')
def s13(b):
    r,t,m=cue(0,'and get a reward'),cue(0,'Kimi Linear learns'),cue(0,'and ends up'); F=chart(330,800,1450,300,'practice','right answers',.1); K=(22,34,35,41,44,47,48,50,53,56,53,55,57,58,59); A=(21,28,36,38,39,40,43,46,48,50,49,50,50,52,52.5); V=lambda L:[(i/14,(v-20)/42) for i,v in enumerate(L)]
    series(F,V(A),'tealx',r-.8,2.2,False); series(F,V(K),'purple',t,2,False); label(1475,F(1,V(K)[-1][1])[1]+12,'Kimi Linear',t+1.8,'purple',44,'l',370); label(1475,F(1,V(A)[-1][1])[1]+14,'full attention',r+1.3,'tealx',44,'l',370); note('Read off Figure 6a: on the practice problems. On the two tests, Kimi Linear is mostly ahead too.',y=934)
def s14(b):
    f,t,u=cue(1,"Full attention"),cue(1,'The memory layers'),cue(1,'That saves')
    if G_()<b[1]-.05:
        q,g=cue(0,'the quality'),cue(0,'the big gain'); bx(180,400,700,190,'quality holds up','gray',60,None,q)
        bx(1040,400,700,190,'using it on long texts','green',56,None,g); arrow((890,495),(1028,495),g-.2,INK,8); q_(g+1,(1040,630),(1740,630),'green',2); return
    for x,s,c,A in ((120,'full attention','tealx','aaaa'),(1020,'Kimi Linear','purple','mmma')):
        label(x+390,275,s,b[1],c,48)
        for i,a in enumerate(A):
            with al(ez(b[1])): box(x,320+i*110,780,88,'#1B2027','#4A5361',2,8)
            q=f+.4+i*.15 if c=='tealx' else t+i*.2 if a=='m' else t+.6
            box(x,320+i*110,max(4,780*(1 if a=='a' else .1)*ez(q,1.2)),88,P['red' if a=='a' else 'gold'][1],None,0,8)
    q_(f+1.7,(120,775),(900,775),'red',t-f-1.6); q_(t+1.4,(1020,775),(1800,775),'gold',2)
    label(960,850,'up to 75 percent less to store',u,'green',52); note('Each bar is what one layer stores for the text.')
def s26(b):
    n=sum(G_()>=b[i]-.05 for i in range(1,3))
    A=[5.3,5.35,6.2,6.5,6.9,7.7,9.1,12.0,17.8]; K=[5.1,5.13,5.35,5.4,5.5,5.75,6.0,6.65,8.0]; top=19; t0=b[0]+.4; yl='time to write one new word'
    if n==2: A=[.1,.2,.3,.5,.9,2.0,5.8,18.6,65.5]; K=[.1,.2,.3,.5,.7,1.4,3.2,8.1,22.7]; top=70; t0=b[2]+.2; yl='time to read the text'
    F=chart(330,800,1400,290,'length of the text',yl,b[0]-.2 if n<2 else b[2]-.2); e=cue(0,'On short texts'); g=cue(1,'full attention gets'); k=cue(1,'Kimi Linear stays'); h=cue(1,'about half')
    P0=lambda V:[(i/8,v/top) for i,v in enumerate(V)]
    if n<2:
        for V,c in ((A,'tealx'),(K,'purple')):
            series(F,P0(V)[:4],c,e,1.2,False)
            if n: series(F,P0(V)[3:],c,g if c=='tealx' else k,1.6,False)
        label(530,470,'about the same',e+.8,'yellow',48)
    else: series(F,P0(A),'tealx',t0,1.8,False); series(F,P0(K),'purple',t0+.3,1.8,False)
    if n: 
        a,z,w,l=(g+1.2,k+1.2,h,'about half') if n<2 else (t0+1.6,t0+1.9,cue(2,'about a third'),'about a third')
        label(1425,F(1,A[-1]/top)[1]+14,'full attention',a,'tealx',44,'l',400); label(1425,F(1,K[-1]/top)[1]+14,'Kimi Linear',z,'purple',44,'l',400)
        arrow((1385,F(1,A[-1]/top)[1]+22),(1385,F(1,K[-1]/top)[1]-14),w,TX['yellow'],8); label(1425,(F(1,A[-1]/top)[1]+F(1,K[-1]/top)[1])/2+14,l,w,'yellow',50,'l',400)
        q_(w+.8,(340,825),(1390,825),'yellow',1.8)
    else: q_(1.5,(340,825),(1390,825),'gray',max(1,e-1.5))
    note(('Read off Figure 7b' if n<2 else 'Read off Figure 7a')+': 4,000 to a million tokens, doubling each step. One text at a time.',y=944)
def s27(b):
    m,s=cue(0,'more texts fit'),cue(0,'up to six'); 
    for x,k,c,l in ((330,2,'tealx','full attention'),(1040,8,'purple','Kimi Linear')):
        label(x+275,265,l,b[0],c,46)
        for i in range(k):
            with al(ez(m+i*.12)): box(x+(i%4)*140,300+(i//4)*110,125,90,P[c][0],P[c][1],4,8); line([(x+(i%4)*140+20,330+(i//4)*110),(x+(i%4)*140+105,330+(i//4)*110)],TX[c],5); line([(x+(i%4)*140+20,355+(i//4)*110),(x+(i%4)*140+80,355+(i//4)*110)],TX[c],5)
    label(960,570,'time for each new word, many texts at once',m+.8,'gray',44)
    hbars([('full attention',11.48,'tealx',m+1.2,''),('Kimi Linear',1.84,'purple',s,'up to 6 times faster')],y=610,x=480,W=1050,h=95,gap=115,mx=12)
    q_(s+.8,(480,865),(1530,865),'yellow',1.8); note('Time per token at a million tokens, from Figure 1. Section 6.3 calls it a theoretical speedup. The number of texts is only a drawing.',y=934)
def s15(b):
    x_,f,r,m,z=cue(0,'many more'),cue(0,'and each word'),cue(1,'So only'),cue(1,'And it can'),cue(1,'up to a'); R=(5,55,75,116,137,186,195,247)
    bx(100,420,330,110,'a layer','gold',50,None,.2); arrow((440,475),(560,475),x_-.2,INK,8); label(990,250,'experts',x_,'blue',48)
    for i in range(256):
        c='blue' if i in R and G_()>f+R.index(i)*.12 else 'gray'
        with al(ez(x_+.1+(i%32)*.02)): box(580+(i%32)*26,275+(i//32)*50,20,42,P[c][1 if c=='blue' else 0],P[c][1],2,4)
    arrow((1415,475),(1500,475),f+.8,INK,8); label(1535,490,'8 of 256',f+.8,'blue',50,'l')
    if G_()>b[1]-.05:
        label(560,770,'whole model',r,'gray',44,'r'); label(560,850,'used per word',r+.6,'blue',44,'r')
        with al(ez(r)): box(590,730,800,55,P['gray'][1],None,0,6)
        with al(ez(r+.6)): box(590,812,50,55,P['blue'][1],None,0,6)
        label(1410,772,'48 billion',r+.2,'gray',46,'l'); label(660,854,'3 billion',r+.8,'blue',46,'l'); label(1000,854,'reads 1 million tokens',m,'yellow',50,'l',800); q_(z,(1000,890),(1540,890))
    else: q_(f+1.4,(580,700),(1400,700),'blue',2.4)
def s21(b):
    T=(cue(0,'on hard knowledge'),cue(0,'on long texts, and'),cue(0,'and in learning')); st,sp=cue(0,'it stores less'),cue(0,'and runs'); f=cue(1,'the first time'); q_(b[1]+.2,(120,750),(1760,750),'gray',2)
    label(480,280,'the quality stays',cue(0,'the quality stays'),'purple',56); label(1400,280,'long texts get cheaper',cue(0,'long texts get much'),'green',56)
    for i,n in enumerate(('hard knowledge','long texts','learning from rewards')):
        bx(120,320+i*140,720,115,n,'purple',52,None,T[i])
    bx(1040,320,720,185,'up to 75% less storage','green',52,None,st+.1); bx(1040,530,720,185,'up to 6 times faster','green',52,None,sp+.1)
    line([(940,250),(940,730)],'#3A424E',3); q_(.3,(120,750),(1760,750),'gray',2); q_(sp+1,(120,750),(1760,750),'purple',2.2); label(940,835,'the first time, say the authors',f,'yellow',58); q_(f+1.2,(500,870),(1380,870),'yellow',2)
    note('On average, with some tests lost. The speed is for a million tokens and many texts at once.',y=934)
def s16(b):
    card(0,.2,'own gates',cue(0,'every channel')); card(1,b[1],'three to one',cue(1,'with one layer') if G_()>b[1]-.05 else 99)
    if G_()>b[2]-.05: card(2,b[2],'better and cheaper',cue(2,"that's better"))
    q_(cue(0,'So the model'),(105,825),(630,825),'gold',1.8); q_(b[1]+1,(700,825),(1230,825),'red',1.8) if G_()>b[1] else None
    label(960,885,'arxiv.org/abs/2510.26692',b[2]+1.5,TEAL,40) if G_()>b[2] else None
    note('The bars are a drawing.',y=944)
def s22(b):
    h,m,l,p=cue(0,'because its size'),cue(0,'In a long text'),cue(0,'So exact'),cue(0,"like Anna's"); k=G_()>b[1]-.05
    label(90,300,'memory',.1,'gold',50,'l'); label(90,640,'text',m-.3,'gray',50,'l')
    for i in range(4):
        with al(ez(.2+i*.1)): cells(420,225+i*70,6,95,58,i,1,'gold')
    with al(ez(h)): box(408,213,650,292,None,P['yellow'][1],5,12)
    label(90,375,'always this size',h+.3,'yellow',40,'l',310)
    pages(420,590,1330,150,12,m,.22)
    for i in range(12): arrow((470+i*111,585),(500+i*45,512),m+.4+i*.22,TX['green'],4) if not k else None
    label(1110,300,"Anna's phone number",l-.2,'gray',44,'l',640)
    with al(ez(l)): box(1110,330,560,120,'#1B2027','#4A5361',3,10); (k and G_()>cue(1,'So it can')+.3) or text(1390,412,'5 5 5  ?  ?  ?' if G_()>p else '5 5 5  0 1 4',62,INK if G_()<p else TX['red'],1,an='c')
    if not k: q_(p+.8,(1110,475),(1670,475),'red',2)
    else:
        a,u,c=cue(1,'Full attention keeps'),cue(1,'So it can'),cue(1,"But that's"); label(90,850,'full attention',a,'red',46,'l',320)
        for i in range(12):
            with al(ez(a+.2+i*.08)): box(424+i*111,780,92,95,P['red'][0],P['red'][1],3,8); [box(436+i*111,797+j*20,68-(i*j*7)%25,8,P['red'][1],None,0,3) for j in range(3)]
        with al(ez(u+.3)): box(640,772,108,111,None,P['green'][1],7,10); box(1110,330,560,120,P['green'][0],P['green'][1],4,10); text(1390,412,'5 5 5  0 1 4',62,INK,1,an='c')
        path([(694,768),(694,752),(1080,752),(1080,390),(1106,390)],u+.4,TX['green'],6); label(1110,520,'exact, but expensive',c,'red',50,'l'); q_(u+1.5,(424,895),(1740,895),'red',2.4)
    note('The phone number is an example.',y=944)
def s23(b):
    k=0 if G_()<b[1]-.05 else 1
    def mem(x,y,w,h,p,t):
        "a container: gold is Paris, purple is Rome, p is the part of Rome"
        with al(ez(t)):
            box(x,y,w,h,'#1B2027','#4A5361',3,10); q=(h-12)*p; p<.99 and box(x+6,y+6,w-12,h-12-q,P['gold'][1],None,0,7); p>.01 and box(x+6,y+h-6-q,w-12,q,P['purple'][1],None,0,7)
            if p<.8: text(x+w/2,y+(h-q)/2+16,'Paris',46,BG,1,an='c')
            if p>.2: text(x+w/2,y+h-q/2+10,'Rome',46,BG,1,an='c')
    def dial(x,y,w,f,t):
        with al(ez(t)): box(x,y,w,26,'#1B2027','#4A5361',3,13); f>.02 and box(x,y,w*f,26,P['yellow'][1],None,0,13); dot(x+w*f,y+13,24,INK)
    if k==0:
        s,h,d,e=cue(0,'the strength'),cue(0,'It says how'),cue(0,'Kimi Linear keeps'),cue(0,'for every word'); f=.5+.5*math.sin((G_()-h)*1.3)*ez(h) if h<G_()<d else .5
        bx(120,430,360,170,'new word','blue',54,None,.1); bx(1420,400,380,230,'memory','gold',58,None,.2); label(950,360,'strength',s,'yellow',64); dial(620,410,660,f,s+.1); label(620,480,'nothing',h+.3,'gray',42,'l'); label(1280,480,'all of it',h+.6,'gray',42,'r')
        with al(ez(h+.2)): box(500,560-30*f,880,max(6,60*f),P['yellow'][0],P['yellow'][1],3,8)
        q_(d,(120,680),(1800,680),'yellow',2); label(960,770,'a new number for every word',e,'yellow',50); q_(e+1,(560,800),(1360,800),'yellow',1.6)
    if k==1:
        u,a,m,n,z,c=cue(1,'With full'),cue(1,'Paris is erased'),cue(1,'With half'),cue(1,'the two are'),cue(1,'And with zero'),cue(1,'nothing changes')
        for i,(s,f,t,g,p) in enumerate((('full strength',1,u,a,1),('half',.5,m,n,.5),('zero',0,z,c,0))):
            x=130+i*590; label(x+240,275,s,t,'yellow',52); dial(x+60,305,360,f*ez(t,.8),t); mem(x+60,380,360,330,p*ez(g,1.2),b[1]+.1+i*.1); label(x+240,775,('replaced','mixed','unchanged')[i],g+1,'purple' if p==1 else 'gray',50,w=420)
        q_(cue(1,'Say Anna'),(130,850),(1790,850),'gold',2.2); q_(c+1.2,(130,850),(1790,850),'yellow',2)
    note('The words are an example.',y=944)
def s24(b):
    x_,f,r,m=cue(0,'a set of'),cue(0,'and each word'),cue(1,'So most'),cue(1,'The authors keep'); k=(2,13,22,29)
    bx(90,430,400,150,'memory layer','gold',50,None,.1); arrow((500,505),(610,505),x_-.2,INK,8); label(1115,265,'experts',x_,'blue',54)
    for i in range(32):
        on=i in k and G_()>f+.4+k.index(i)*.3
        with al(ez(x_+.1+(i%8)*.05)): box(630+(i%8)*122,300+(i//8)*108,108,94,P['blue' if on else 'gray'][1 if on else 0],P['blue' if on else 'gray'][1],3,8)
    label(1115,800,'a few for each word',f+1.2,'blue',50); q_(f+1.8,(630,745),(1600,745),'blue',2)
    label(1115,865,'the others rest',r+.6,'gray',46); q_(r+1.4,(630,745),(1600,745),'gray',2); label(290,680,'from Moonlight',m+.5,'gray',46,w=400); q_(m+1.2,(110,715),(470,715),'gold',2); note('A drawing with fewer experts than in the real models.',y=934)
def s25(b):
    if G_()<b[1]-.05:
        t,f,k=.2,cue(0,'with full attention'),cue(0,'and the same five'); label(90,440,'full attention',f,'tealx',48,'l',330); label(90,740,'Kimi Linear',k,'purple',48,'l',330)
        for i in range(5):
            w=100+i*32; x=450+i*270+(230-w)/2
            for y,c,q in ((525,'tealx',f),(825,'purple',k)):
                with al(ez(t+i*.2)): box(x,y-w,w,w,'#1B2027','#4A5361',3,10)
                with al(ez(q+i*.12)): box(x,y-w,w,w,P[c][0],P[c][1],4,10)
        label(1115,275,'five sizes',cue(0,'five sizes'),'gray',46); q_(1.6,(450,545),(1800,545),'gray',2); q_(k+1.2,(450,860),(1800,860),'purple',2); return
    e,h,l,g,a=cue(1,'Here are'),cue(1,'The bars'),cue(1,'so lower'),cue(1,'Kimi Linear keeps'),cue(1,'even a bit'); H=lambda v:(v-1.8)*900
    label(110,265,'how unsure the model is',h-.1,'gray',44,'l'); label(1100,265,'lower is better',l,'yellow',44,'l'); line([(100,790),(1810,790)],MUT,4,ez(b[1]-.2))
    for i,(v,w,n) in enumerate(((2.247,2.223,'smallest'),(2.151,2.131,''),(2.087,2.066,''),(2.049,2.030,''),(2.002,1.983,'biggest'))):
        x=130+i*340; t=h+.1+i*.25
        with al(ez(e+i*.25)*(1-ez(t))): box(x,735,270,55,None,'#4A5361',3,8)
        for d,q,c in ((0,v,'tealx'),(140,w,'purple')):
            z=ez(t+(.15 if d else 0),.7)
            if z>.02: box(x+d,790-H(q)*z,130,H(q)*z,P[c][1],None,0,8)
        label(x+135,850,n or f'size {i+1}',e+.2+i*.25,INK,42)
        with al(ez(g+i*.4)): box(x-18,790-H(v)-22,306,H(v)+44,None,P['yellow'][1],5,14)
    label(1290,350,'full attention',h+.5,'tealx',44,'l'); label(1290,410,'Kimi Linear',h+.7,'purple',44,'l')
    label(1290,480,'a bit better each time',a,'yellow',44,'l',560)
    if G_()<b[2]-.05: q_(a+.6,(130,895),(1790,895),'yellow',1.8)
    else: c=cue(2,'cost any'); label(960,410,'no loss in quality',c,'green',66); q_(b[2]+.1,(130,895),(1790,895),'green',2)
    note('Read off Figure 5 (the paper calls this loss). The bars start at 1.8. To get equally good, full attention needs about 16% more training computing.',y=934)
