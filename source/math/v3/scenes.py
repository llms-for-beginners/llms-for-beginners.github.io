import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one picture all the way through: three words, each with a bar. blue = score, yellow = after the curve, purple = chance (share), red = loss
META={'s00':(-1,'','Title'),'s01':(0,'The idea','Guess the missing word'),'s02':(0,'The idea','From scores to chances'),'s03':(1,'Softmax, step 1','Up the curve'),'s04':(1,'Softmax, step 2','Share out 100%'),'s05':(1,'The loss','Was it a good guess?'),'s06':(2,'Cross-entropy','The curve behind the loss'),'s07':(2,'Training','What the loss is good for'),'s08':(3,'Section 3.4','Softmax in the Transformer'),'s09':(4,'In short','What to remember')}
FIG={'s08':'Drawn from Figure 1'}
CH=['The idea','The rule','A closer look','In the paper','In short']
WD=('mat','sofa','moon'); SC=(2,1,-2); EX=[math.exp(s) for s in SC]; PR=[e/sum(EX) for e in EX]   # 72%, 27%, 1%
NEW=(1.7,1.6,-2.1); PN=[math.exp(s)/sum(map(math.exp,NEW)) for s in NEW]
neg=lambda v:str(v).replace('-','−')
def s00(b):
    T(b,['Softmax and cross-entropy:','from scores to a loss'],3,'How a network learns','1706.03762','cs231n.github.io/linear-classify')
    for i,(h,c) in enumerate(((330,'p'),(130,'p'),(14,'p'))): box(1300+i*170,700-h,120,h,P[c][1],None,0,8)
    line([(1270,702),(1790,702)],MUT,4)
def sent(t,last='?',c='yellow',y=215,tl=None):
    "the sentence with its gap"
    for i,w in enumerate(('the','cat','sat','on','the')): bx(330+i*200,y,186,84,w,'gray',44,None,t+i*.14)
    bx(1330,y,240,84,last,c,46,None,t+.75 if tl is None else tl)
CX=(480,960,1440); Z=560
def scores(V,t,Z=Z,u=80,cx=CX,names=True,ny=815,w=170,num=True):
    "bars above or below a zero line. t: seconds, one per bar"
    line([(cx[0]-150,Z),(cx[2]+150,Z)],MUT,4,ez(t[0]-.2))
    for i,v in enumerate(V):
        h=u*v*ez(t[i],.6); box(cx[i]-w/2,min(Z,Z-h),w,abs(h),P['in'][1],None,0,8)
        if num: label(cx[i],Z-u*v-18 if v>0 else Z-u*v+48,neg(v),t[i]+.3,'in',52,w=200)
def s01(b):
    if G_()<b[1]-.05:
        t=cue(0,'the cat sat'); person(190,430,62,.1,'orange','a friend')
        with al(ez(t-.2)): box(320,235,1500,190,NEU,P['orange'][1],4,30); line([(322,400),(262,425)],P['orange'][1],6)
        W_=('the','cat','sat','on','the')
        for i,w in enumerate(W_): bx(350+i*225,278,205,104,w,'gray',50,None,t+i*.2)
        bx(1475,278,320,104,'?','yellow',64,None,t+1.2)
        for i,(w,s,c,k) in enumerate((('mat','likely','out','Mat is'),('sofa','possible','yellow','sofa is'),('moon','a surprise','err','and moon'))): q=cue(0,k); bx(510+i*430,610,370,120,w,'gray',58,None,q); label(695+i*430,800,s,q+.4,c,48)
    else:
        sent(-1); q=cue(1,'It gives every'); z=cue(1,'even one'); 
        for i,w in enumerate(WD): bx(CX[i]-120,805,240,90,w,'gray',50,None,b[1]-.2+i*.1)
        scores(SC,[q,q+.6,z]); label(200,480,'score',q+.2,'in',50); label(CX[2],520,'below zero',z+.4,'err',42); label(CX[0]+105,440,'better fit',cue(1,'A higher'),'out',42,'l'); label(720,710,'how sure?',cue(1,"That makes them"),'yellow',54)
def s02(b):
    t,u=cue(0,'Chances would'),cue(0,'and all chances'); n=cue(0,'A chance is')
    for i,w in enumerate(WD): bx(CX[i]-120,805,240,90,w,'gray',50,None,-1)
    sent(-1); k=1-ez(t,.6)
    with al(k): scores(SC,[-1]*3); label(200,480,'score',-1,'in',50)
    if G_()>t+.3:
        line([(CX[0]-150,745),(CX[2]+150,745)],MUT,4,ez(t+.4))
        for i in range(3): bx(CX[i]-120,590,240,150,'? %','p',64,None,t+.5+i*.25)
        label(200,680,'chance',t+.5,'p',50); label(560,385,'never below zero',n,'yellow',50); label(1330,385,'together: 100%',u,'yellow',50); h=cue(0,'How do you')
        for i in range(3): bx(CX[i]-75,425,150,76,neg(SC[i]),'in',46,None,h+i*.35); arrow((CX[i],508),(CX[i],580),h+.3+i*.35,TX['yellow'],7)
        label(200,480,'score',h,'in',50)
# the curve: scores to the right, results upwards. the bars stand at their score
X0=880; U=245; B0=770; H1=57; ORD=(2,1,0)
gx=lambda s:X0+s*U
BW=150
def s03(b):
    s,m,g=cue(0,'Sofa lands'),cue(0,'and mat lands'),cue(1,'So even moon'); a=cue(0,'every score goes')
    line([(gx(-3)-20,B0),(gx(3)-20,B0)],MUT,4,ez(.1)); label(1690,B0+14,'score',.2,'in',44,'l',150)
    for i in range(3):
        bx(gx(SC[i])-105,B0+62,210,84,WD[i],'gray',48,None,.2+i*.2); label(gx(SC[i]),B0+48,neg(SC[i]),.3+i*.2,'in',46)
    F=[(gx(x/20),B0-H1*math.exp(x/20)) for x in range(-60,42)]; curve(F,TX['yellow'],a,1.6,8)
    label(gx(-3),300,'step one: up the curve',cue(0,'In the first'),'yellow',50,'l')
    for i,q in ((1,s),(0,m),(2,g)):
        h=H1*EX[i]*ez(q,.7); x=gx(SC[i])
        with al(.8): box(x-BW/2,B0-h,BW,h,P['yellow'][1],None,0,4)
        with al(ez(q+.4,.3)): dot(x,B0-H1*EX[i],15,INK)
    if G_()>b[1]-.05: label(gx(-3),375,'exponential: never below zero',cue(1,'This curve is'),INK,44,'l'); label(gx(-2),B0-70,'small, but positive',g+.4,'out',42,w=500); label(gx(1)-150,560,'100%?',cue(1,"But the three"),'p',60,w=300)
L0=170; LW=1580; YB=440; HB=130
def edges(): 
    "left and right end of each share. Same order as on the curve: moon, sofa, mat"
    x,R=L0,{}
    for i in ORD: R[i]=(x,x+LW*PR[i]); x+=LW*PR[i]
    return R
def mid(i): return sum(edges()[i])/2
def s04(b):
    l=cue(0,'Lay the three'); E=edges(); h_=cue(0,'Their whole'); r=cue(1,'Now you can'); f=cue(2,'each result')
    line([(gx(-3)-20,B0),(gx(3)-20,B0)],MUT,4,1-ez(l,.5)) if G_()<l+.5 else None
    for i in range(3):
        q=ez(l+.3+(2-i)*.55,.8); h=H1*EX[i]; x0,y0=gx(SC[i])-BW/2,B0-h
        X,Y,W_,H_=lerp(x0,E[i][0],q),lerp(y0,YB,q),lerp(BW,E[i][1]-E[i][0],q),lerp(h,HB,q); c=mix(P['yellow'][1],P['p'][1],ez(r+i*.2,.6))
        box(X+1,Y,max(4,W_-3),H_,c,None,0,4)
        bx(lerp(gx(SC[i])-105,mid(i)-105,q),lerp(B0+62,YB+HB+24,q),210,84,WD[i],'gray',48,None,-1)
    if G_()<b[2]-.05: label(L0,262,'step two: share it out',cue(0,"Here's the second"),'yellow',50,'l')
    with al(ez(h_)): line([(L0,410),(L0,385),(L0+LW,385),(L0+LW,410)],INK,5); text(960,360,'100%',54,INK,1,an='c')
    for i,k in enumerate(('Mat gets','Mat gets','and moon')): label(mid(i),YB+HB+175,('72%','27%','1%')[i],cue(1,k)+(.5 if i==1 else 0),'p',56,w=220)
    if G_()<b[2]-.05: label(960,860,'shares = chances',cue(1,'These shares'),'p',54)
    else: formula(800,[('chance','p'),'=',('result of this word','yellow'),'÷',('total of all results','yellow')],f,104,48,every=.5); label(L0,262,'softmax',cue(2,"That's all"),'yellow',56,'l'); g=cue(2,'Now the model')
    if G_()>b[2]:
        with al(ez(g)): box(E[0][0]-6,YB-8,E[0][1]-E[0][0]+12,HB+16,None,TX['out'],8,8); text(mid(0),YB+82,'the guess: mat',50,INK,1,an='c')
        label(mid(0)+290,YB+92,'?',cue(2,"We only know"),INK,84)
C5=(330,680,1030); ZL=720; LX=1540
def loss(v,t,z=ZL,k=75):
    "the red bar on the right"
    h=k*v*ez(t,.8); line([(LX-130,z),(LX+130,z)],MUT,4,ez(t-.2)); box(LX-85,z-h,170,h,P['err'][1],None,0,8); label(LX,z+62,'loss',cue(1,'called the loss'),'err',54)
def pbars(V,t,z=ZL,H=420,dim=None,cx=C5):
    line([(cx[0]-130,z),(cx[2]+130,z)],MUT,4,ez(t))
    for i,p in enumerate(V):
        with al(1 if dim is None else dim[i]): h=max(5,H*p*ez(t+.1+i*.15,.7)); box(cx[i]-85,z-h,170,h,P['p'][1],None,0,8); label(cx[i],z-h-18,f'{100*p:.0f}%',t+.3+i*.15,'p',52,w=200)
def s05(b):
    r,o,m=cue(0,'the real word is'),cue(0,'look at one'),cue(2,'But what if'); k=ez(m+.2,.5) if G_()>b[2]-.1 else 0
    if k<.5: sent(.1,'mat','out',tl=r)
    else: sent(-1,'moon','out',tl=m+.3)
    if G_()<r: bx(1330,215,240,84,'?','yellow',46,None,.8)
    a=1-.6*ez(o,.6); D=[lerp(1,a,k),a,lerp(a,1,k)]; pbars(PR,.2,dim=D)
    for i,w in enumerate(WD):
        with al(D[i]): bx(C5[i]-110,ZL+22,220,84,w,'gray',48,None,.2+i*.15)
    x=lerp(C5[0],C5[2],k)
    with al(ez(o+.2)): box(x-135,ZL-400,270,525,None,TX['yellow'],6,16)
    label(680,900,'only the chance of the real word counts',o+.4,'yellow',44,w=1100)
    if G_()>b[1]-.05:
        q=cue(1,'The model gets'); v=lerp(.33,4.33,ez(cue(2,'So now'),1)) if G_()>b[2]-.1 else .33
        loss(v,q)
        if G_()<b[2]-.05: label(LX,640,'small',cue(1,'but only'),'out',50)
        else: label(LX,ZL+130,'large',cue(2,'So now')+.6,'yellow',50)
def s06(b):
    F=chart(330,790,1560,270,'chance of the real word','loss',.1,[('0%',0),('50%',.5),('100%',1)])
    c0=cue(0,'The further'); P_=[F(p/200,-math.log(p/200)/5) for p in range(2,201)]; curve(P_[::-1],TX['err'],c0,2.6,9)
    m,o=cue(0,'Mat is here'),cue(1,"That's where"); A=F(PR[0],-math.log(PR[0])/5); B=F(PR[2],-math.log(PR[2])/5)
    with al(ez(m)): line([(A[0],A[1]-20),(A[0],A[1]-95)],MUT,4); dot(*A,19,TX['out'])
    bx(A[0]-110,A[1]-180,220,84,'mat','gray',48,None,m); label(A[0]+130,A[1]-122,'costs little',cue(0,'so it costs'),'out',46,'l',380)
    if G_()>b[1]-.05:
        with al(ez(o)): line([(B[0]+24,B[1]),(B[0]+90,B[1])],MUT,4); dot(*B,19,TX['yellow'])
        bx(B[0]+95,B[1]-42,220,84,'moon','gray',48,None,o); label(B[0]+340,B[1]+16,'costs a lot',cue(1,'and that costs'),'yellow',46,'l',380)
    if G_()>b[2]-.05: formula(440,[('loss','err'),'=','− log',('chance of the real word','p')],cue(2,'The curve is'),92,44,x=640,W=960,every=.35); label(1250,412,'cross-entropy',cue(2,'The whole rule'),'err',52); a=cue(2,'A logarithm undoes'); z=cue(2,'So what does'); pulse(P_,a,a+2.4,INK,15); pulse(P_,z,z+2.6,INK,15)
Y7=(385,760)
def s07(b):
    u,d=cue(0,'the score of sofa'),cue(0,'and the other'); s,z=cue(1,'Sofa gets'),cue(1,'and the loss'); q1,q2=ez(u,1),ez(d,1); p=ez(s,1) if G_()>b[1]-.1 else 0
    V=[lerp(SC[0],NEW[0],q2),lerp(SC[1],NEW[1],q1),lerp(SC[2],NEW[2],q2)]
    label(90,350,'scores',.2,'in',46,'l'); label(90,680,'chances',.5,'p',46,'l'); cx=[c+100 for c in C5]; zz=390
    line([(cx[0]-130,zz),(cx[2]+130,zz)],MUT,4,ez(.1))
    for i,v in enumerate(V): h=52*v*ez(.2+i*.12); box(cx[i]-85,min(zz,zz-h),170,abs(h),P['in'][1],None,0,6)
    H=230; z0=780; line([(cx[0]-130,z0),(cx[2]+130,z0)],MUT,4,ez(.4))
    for i in range(3):
        v=lerp(PR[i],PN[i],p); h=max(4,H*v*ez(.6+i*.12)); box(cx[i]-85,z0-h,170,h,P['p'][1],None,0,6); bx(cx[i]-105,z0+18,210,80,WD[i],'gray',46,None,.2+i*.12)
    with al(ez(cue(0,'the real word is'))): box(cx[1]-117,z0+8,234,100,None,TX['out'],6,14)
    arrow((cx[1]+125,380),(cx[1]+125,280),u,TX['out'],9); arrow((cx[0]+125,280),(cx[0]+125,380),d,TX['yellow'],9); arrow((cx[2]+125,410),(cx[2]+125,502),d+.3,TX['yellow'],9)
    l0,l1=(-110*math.log(q[1]) for q in (PR,PN)); h=lerp(l0,l1,ez(z,1)); h*=ez(.9); line([(LX-130,z0),(LX+130,z0)],MUT,4,ez(.8)); box(LX-85,z0-h,170,h,P['err'][1],None,0,8); label(LX,z0+68,'loss',.9,'err',54)
    if G_()>b[1]-.05:
        with al(ez(z)): box(LX-85,z0-l0,170,l0,None,INK,3,8,[8,7])
        label(LX,z0-l0-30,'smaller',z+.5,'out',48); arrow((cx[1],520),(cx[1],600),cue(1,'Softmax turns'),TX['yellow'],8); label(cx[1]+30,574,'softmax',cue(1,'Softmax turns'),'yellow',46,'l'); w=cue(1,'So where'); [pulse([(cx[1],505+k*0),(cx[1],690)],w+k*1.1,w+1+k*1.1,TX['yellow'],16) for k in range(3)]
def s08(b):
    "the end of the Transformer, from left to right: translation so far, decoder, linear, scores, softmax, chances. What we know comes first"
    y=520; sm,d,r,l,sc,so,ch=cue(0,"it's the very"),cue(0,'Its decoder'),cue(0,'It reads what'),cue(1,'Then comes'),cue(1,'into scores'),cue(1,'And softmax'),cue(1,'into chances')
    for i,w in enumerate((*WD,'…')):
        for X,W_,c,t,v in ((970,220,'in',.1+i*.25,neg((*SC,'')[i])),(1620,210,'p',sm+1+i*.25,('72%','27%','1%','')[i])):
            Y=y-235+i*120
            with al(ez(t)): box(X,Y,W_,104,P[c][0],P[c][1],3,10); text(X+W_/2,Y+(46 if v else 60),w,38,INK,1,an='c'); text(X+W_/2,Y+90,v,36,TX[c],1,an='c')
    label(1080,830,'scores',.3,'in',44); label(1725,830,'chances',sm+1.2,'p',44)
    arrow((1200,y),(1280,y),sm,MUT,6); bx(1290,y-70,230,140,'softmax','yellow',50,None,sm+.2); arrow((1530,y),(1598,y),sm+.8,MUT,6)
    bx(350,y-150,230,300,'decoder','gray',48,None,d); arrow((262,y),(340,y),r+.4,MUT,6)
    for i,w in enumerate(('the','cat','sat','on','the')): bx(90,y-235+i*95,165,82,w,'gray',42,None,r+i*.2)
    label(172,830,'so far',r+1.2,'gray',44,w=240)
    if G_()>b[1]-.05:
        arrow((590,y),(668,y),l,MUT,6); bx(680,y-70,190,140,'linear','w',50,None,l+.2); arrow((880,y),(958,y),sc-.4,MUT,6)
        pulse([(595,y),(675,y)],l+.5,l+1.5,TX['w'],14); pulse([(885,y),(965,y)],sc,sc+1,TX['in'],14); pulse([(1205,y),(1285,y)],so,so+1,TX['in'],14); pulse([(1525,y),(1615,y)],ch,ch+1,TX['p'],14)
        with al(ez(ch+.3)): box(1608,y-250,234,490,None,TX['yellow'],5,16)
    note('Example words and numbers. For English and German, the real list has about 37,000 pieces of words (Section 5.1). The encoder is left out here.')
def s09(b): short([('softmax: scores become chances','p',.2),('cross-entropy: looks at the chance of the real word','err',cue(0,'Cross-entropy')),('small loss: a good guess','out',cue(0,'A small loss'))])
