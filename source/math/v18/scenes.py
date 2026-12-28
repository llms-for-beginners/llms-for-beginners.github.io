import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one picture all the way through: word (blue) -> router (yellow) -> four experts (orange). purple = chance, green = answer, red = correction, penalty, too much
META={'s00':(-1,'','Title'),'s01':(0,'The idea','A hospital with many doctors'),'s02':(0,'The idea','Store a lot, use a little'),'s03':(1,'The router','Which expert gets the word?'),'s04':(1,'The router','How the router learns'),'s05':(2,'Crowding','One expert gets all the words'),'s06':(2,'Load balancing','A penalty for uneven work'),'s07':(2,'Capacity','A limit for each expert'),'s08':(3,'Section 2','The Switch Transformer'),'s09':(4,'In short','What to remember')}
FIG={'s08':'Drawn from Figure 2'}
CH=['The idea','The rule','A closer look','In the paper','In short']
CY=562; EX,EW,EH=1230,250,110; ey=lambda i:290+i*145; ec=lambda i:ey(i)+55; WO=-9
def word(s,t=WO,c='in',y=CY): bx(95,y-50,190,100,s,c,50,None,t)
def router(t=WO,s='router'): bx(385,CY-80,210,160,s,'yellow',50,None,t)
def expert(i,c='w',t=WO): bx(EX,ey(i),EW,EH,f'expert {i+1}',c,44,None,t)
def way(i,t,c=MUT,lw=4,x=EX-12,head=True): line([(603,CY),(x,ec(i))],c,lw,ez(t,.5),head)
def s00(b):
    T(b,['Mixture of experts:','store a lot, use a little'],18,'Making it big','2101.03961','cs336.stanford.edu')
    bx(1180,490,120,100,'word','in',36); bx(1380,480,130,120,'router','yellow',34); line([(1305,540),(1370,540)],MUT,5,1,True)
    for i in range(4):
        y=310+i*120; on=i==1; line([(1515,540),(1615,y+45)],TX['yellow'] if on else LINE,8 if on else 4,1,True); box(1630,y,150,90,P['w' if on else 'gray'][0],P['w' if on else 'gray'][1],4,12)
DOC=('heart','bones','eyes','skin')
def s01(b):
    if G_()<b[1]-.05:
        d,g,l,s=cue(0,'many doctors'),cue(0,'You go'),cue(0,'It looks'),cue(0,'and sends')
        for i,n in enumerate(DOC): on=i==1 and G_()>s+.5; person(EX+60,ec(i)-2,33,d+i*.25,'w'); label(EX+150,ec(i)+16,n,d+i*.25,'w' if i!=1 or not on else 'yellow',48,'l')
        person(190,CY-20,52,.1,'in','you'); arrow((290,CY),(375,CY),g); router(g+.2,'front desk')
        label(490,CY-110,'my hand hurts',l,'in',42)
        for i in range(4): way(i,l+.5+i*.15,LINE,x=EX-40)
        way(1,s,TX['yellow'],9,EX-40); pulse([(603,CY),(EX-40,ec(1))],s+.6,s+1.8,TX['in'],18)
    else:
        w,r,x,z=cue(1,'The patient'),cue(1,'The front desk'),cue(1,'And the doctors'),cue(1,"There's a")
        with al(1-ez(w,.4)): person(190,CY-20,52,WO,'in','you')
        word('hand',w+.2); arrow((290,CY),(375,CY),WO)
        with al(1-ez(r,.4)): router(WO,'front desk')
        router(r+.2)
        for i in range(4):
            way(i,WO,LINE if i!=1 else TX['yellow'],4 if i!=1 else 9,EX-40)
            with al(1-ez(x+i*.2,.4)): person(EX+60,ec(i)-2,33,WO,'w'); label(EX+150,ec(i)+16,DOC[i],WO,'w',48,'l')
            expert(i,'w',x+.2+i*.3)
        pulse([(290,CY),(603,CY),(EX-40,ec(1))],z,z+2,TX['in'],18)
def tiles_(y,h,n,c,a=1):
    "a network drawn as its weights: rows of small tiles, 8 across"
    rows=n//8; w=(EW-30)/8; k=(h-20)/rows
    with al(a):
        for i in range(n): box(EX+15+(i%8)*w+3,y+10+(i//8)*k+3,w-6,k-6,P[c][1],None,0,4)
def meter(y,s,v,c,t):
    label(95,y+42,s,t,c,44,'l')
    with al(ez(t)): box(430,y,480,56,LINE,None,0,10); box(430,y,max(6,480*v),56,P[c][1],None,0,10)
def s02(b):
    g=cue(0,'A larger'); m=cue(0,'But then'); k=ez(g,1); word('hand'); H=lerp(EH,545,k); st=cue(0,'can store')
    if G_()<b[1]-.05:
        a=cue(0,'a word goes'); arrow((290,CY),(EX-12,CY),a,MUT,6); y0=CY-H/2
        with al(ez(.3)): box(EX,y0,EW,H,P['w'][0],P['w'][1],4,12)
        n=int(lerp(3,15,k)+.01); tiles_(y0,H,8*n,'w',ez(.3)); label(EX+EW/2,255,'one network',.4,'w',46,w=420)
        pulse([(290,CY),(EX+EW,CY)],a+.5,a+2.2,TX['in'],18)
        meter(690,'it stores',lerp(.25,1,k),'w',st); meter(790,'work per word',lerp(.25,1,ez(m,.9)),'err',m-.3)
    else:
        s,o,v=cue(1,'Now split'),cue(1,'Together'),cue(1,'But each word'); q=ez(s+.3,.8); label(EX+EW/2,255,'one network',WO,'w',46,w=420) if G_()<s+.4 else label(EX+EW/2,255,'four experts',s+.5,'w',46,w=420)
        if q<.5: arrow((290,CY),(EX-12,CY),WO,MUT,6)
        else: router(s+.8); arrow((290,CY),(375,CY),s+.8)
        for i in range(4):
            h=lerp(545/4,EH,q); y=lerp(CY-272+i*545/4,ey(i),q); on=i==1 or G_()<v; c='w' if on else 'gray'
            with al(1): box(EX,y,EW,h,P[c][0],P[c][1],4,12 if q>0 else 0)
            tiles_(y,h,24,c)
            if q>=.5: way(i,s+1+i*.1,LINE)
        way(1,v,TX['yellow'],9); pulse([(290,CY),(603,CY),(EX,ec(1))],v+.4,v+2.4,TX['in'],18)
        meter(690,'it stores',1,'w',WO); meter(790,'work per word',lerp(1,.25,ez(cue(1,'so the work'),.9)),'err',WO)
        with al(ez(o)*(1-ez(v,.3))): box(422,682,496,72,None,INK,4,14)
        with al(ez(cue(1,'How does'))): box(373,CY-92,234,184,None,INK,5,16,[16,12])
SA=('0','2','−1','1'); PA=(9,64,3,24); SB=('2','0','1','−1'); PB=(64,9,24,3)
def s03(b):
    one=G_()<b[1]-.05; n=cue(1,'It gets its'); nw=cue(1,'Then the next')
    s,f,h,o=cue(0,'a score'),cue(0,'softmax'),cue(0,'The expert with'),cue(0,'The others')
    SC,PR,win=(SA,PA,1) if one or G_()<n else (SB,PB,0)
    t0,t1,t2=(s,f+.5,h) if one else (WO,WO,WO) if G_()<n else (n,n+.9,cue(1,'so it may')); off=o if one else WO if G_()<n else t2
    if one: word('hand')
    else: word('hand',WO,'gray',CY-145); word('milk',nw)
    arrow((290,CY),(375,CY),WO); router()
    for i in range(4):
        way(i,t0-.3+i*.25,LINE,4,700); dim=G_()>off+.2 and i!=win; expert(i,'gray' if dim else 'w')
        bx(712,ec(i)-42,110,84,SC[i],'yellow',50,None,t0+i*.25); p=PR[i]/100; k=ez(t1+i*.25,.6)
        with al(ez(t1+i*.25,.3)): box(890,ec(i)-30,190,60,LINE,None,0,10)
        box(890,ec(i)-30,max(5,190*p)*k,60,P['p'][1],None,0,10); label(1092,ec(i)+15,f'{PR[i]}%',t1+.2+i*.25,'p',42,'l',110)
    label(767,265,'score',s if one else WO,'yellow',44); label(985,265,'chance',f+.4 if one else WO,'p',44); 
    label(870,890,'softmax: scores become chances',f if one else WO,'p',42)
    with al(ez(t2)): box(EX-10,ey(win)-10,EW+20,EH+20,None,TX['yellow'],7,18)
    pulse([(290,CY),(603,CY),(700,ec(win)),(EX,ec(win))],t2+.4,t2+2.2,TX['in'],18)
    if one: pulse([(290,CY),(603,CY),(700,ec(win)),(EX,ec(win))],o+.7,o+2.7,TX['in'],18)
    if not one:
        z=cue(1,'But who')
        with al(ez(z)): box(373,CY-92,234,184,None,INK,5,16,[16,12])
def s04(b):
    word('milk'); arrow((290,CY),(375,CY),WO); router(); X=1570; y=ec(0)
    for i in range(4): expert(i,'w' if i==0 else 'gray'); way(i,WO,TX['yellow'] if i==0 else LINE,8 if i==0 else 4)
    a,m,h=cue(0,'The expert works'),cue(0,'Then this answer'),cue(0,"the router's chance"); r=cue(0,'So the router')
    arrow((EX+EW+6,y),(X-42,y),a+.3,TX['out'],8); label(1450,y-72,'answer',a+.4,'out',42,w=200); pulse([(603,CY),(EX,y)],.4,a+.2,TX['in'],18)
    path([(490,474),(490,226),(X,226),(X,y-42)],h,TX['p'],7); label(820,275,'the router’s chance',h+.3,'p',44)
    with al(ez(m+.4)): dot(X,y,34,P['p'][1]); text(X,y+18,'×',56,BG,1,an='c')
    arrow((X+38,y),(1645,y),r-.5,MUT,6); bx(1655,y-55,175,110,'result','out',44,None,r-.4)
    if G_()>b[1]-.05:
        w,e,c,l=cue(1,'If the result'),cue(1,'It reaches'),cue(1,'and through'),cue(1,'So both')
        with al(ez(w)): box(1645,y-65,195,130,None,TX['err'],7,16)
        path([(1742,y+68),(1742,ec(1)),(EX+EW+60,ec(1)),(EX+EW+60,y+38),(EX+EW+12,y+38)],e-.4,TX['err'],8); label(1660,ec(1)+52,'correction',cue(1,'a correction'),'err',42,w=300)
        for q in (0,.5,1): pulse([(X,y-44),(X,226),(490,226),(490,474)],c+q,c+q+1.8,TX['err'],18)
        for t,B in ((e+.8,(EX-9,ey(0)-9,EW+18,EH+18)),(c+1.7,(376,CY-89,228,178))):
            with al(ez(t)): box(*B,None,TX['err'],7,16)
        label(490,705,'learns',l,'out',48); label(1130,ec(0)-25,'learns',l+.2,'out',44)
def queue(V,c='in',lim=99):
    "words waiting in front of each expert, one block a word. V may be fractional while it grows"
    for i,v in enumerate(V):
        for k in range(8):
            a=max(0,min(1,v-k))
            if a>.02:
                with al(a): box(EX-24-(k+1)*70,ec(i)-30,58,60,P['err' if k>=lim else c][1],None,0,8)
def links(V,t=WO):
    "a line from the router to the last word of each queue"
    for i,v in enumerate(V): line([(603,CY),(EX-30-min(1,v)*8-v*70,ec(i))],LINE,4,ez(t,.5),True)
def skill(V,t):
    label(1665,265,'practice',t,'w',44,w=300)
    for i,v in enumerate(V):
        with al(ez(t)): box(1510,ec(i)-24,310,48,LINE,None,0,10); box(1510,ec(i)-24,310*v,48,P['w'][1],None,0,10)
def mixV(*st):
    "st: (values, time) one after another"
    V=list(st[0])
    for v,t in st[1:]: k=ez(t,1.1); V=[lerp(a,b_,k) for a,b_ in zip(V,v)]
    return V
Q0,Q1,Q2,Q3=(2,2,2,2),(2,3,2,1),(1,5,1,1),(0,7,1,0)
def base():
    word('words'); arrow((290,CY),(375,CY),WO); router(); [expert(i) for i in range(4)]
def s05(b):
    p,m,g,n,o,h=cue(0,'Say one'),cue(0,'So it gets'),cue(0,'it gets more practice'),cue(1,'Soon'),cue(1,'The other experts'),cue(1,"So the work")
    base(); a=ez(.5); V=mixV(Q0,(Q1,m),(Q2,g+.8),(Q3,n)); 
    links(V); queue(V)
    K=mixV((.25,.25,.25,.25),((.25,.4,.25,.25),p),((.3,.65,.3,.28),g),((.32,1,.32,.3),n)); skill(K,p-.2)
    with al(ez(p)): box(EX-9,ey(1)-9,EW+18,EH+18,None,TX['yellow'],7,16)
    label(940,265,'one block: one word',.6,'in',42,w=560)
    label(980,890,'more words, more practice, more words …',cue(0,'and becomes'),'err',46)
    if G_()>b[1]-.1:
        for i in (0,2,3):
            with al(ez(o+i*.15)): box(1500,ec(i)-34,330,68,None,TX['err'],5,14)
        pulse([(603,CY),(EX-24-7*70,ec(1))],h,h+1.4,TX['err'],18)
def s06(b):
    l,a,g,s,n,z=cue(0,'a penalty'),cue(0,'Now add'),cue(0,'It grows'),cue(1,'the router has'),cue(1,'This is called'),cue(1,'But what')
    base(); V=mixV(Q3,((2,3,2,1),s),((2,2,2,2),s+1.2),((1,5,1,1),z)); links(V); queue(V); label(940,265,'one block: one word',WO,'in',42,w=560)
    U=max(0,max(V)-2)/5; 
    x=1510; label(1665,265,'the loss',cue(0,"It's called"),'err',46,w=300)
    line([(x-5,840),(1820,840)],MUT,4,ez(l))
    with al(ez(l)): box(x+80,840-170*ez(l,.7),150,170*ez(l,.7),P['gray'][1],None,0,6)
    label(1665,890,'mistakes',l,'gray',42,w=300)
    hh=lerp(30,250,U)*(ez(a,.5)*.35+ez(g,.8)*.65)
    box(x+80,840-170-hh,150,hh,P['err'][1],None,0,6) if G_()>a else None
    label(1665,820-170-hh,'uneven work',a+.3,'err',42,w=310)
    for k in range(3): pulse([(603,CY),(EX-24-7*70,ec(1))],g+1+k*.7,g+2.2+k*.7,TX['in'],16)
    label(870,890,'load balancing',n,'yellow',50)
def chip_(x,y,w,c,t):
    with al(ez(t)): box(x-57,y-36,114,72,P[c][0],P[c][1],3,10); text(x,y+12,w,fit(w,102,36,1),INK,1,an='c')
def s07(b):
    word('words'); arrow((290,CY),(375,CY),WO); router(); [expert(i) for i in range(4)]
    e,sp,cp,f,t,u,m,x=cue(0,'chairs for'),cue(0,'and a few'),cue(0,'This limit'),cue(1,'When all'),cue(1,'It takes'),cue(1,'and goes on'),cue(2,'With more'),cue(2,'But empty'); W_=125; sx=lambda k:EX-24-(k+1)*135
    for i in range(4): line([(603,CY),(lerp(sx(1),lerp(sx(2),sx(3),ez(m,.6)),ez(sp,.6))-12,ec(i))],LINE,4,ez(e-.8,.5),True)
    if G_()<e: pulse([(290,CY),(603,CY)],.6,2.2,TX['in'],18)
    for i in range(4):
        for k in range(5):
            q=e+k*.3+i*.08 if k<2 else sp+i*.1 if k==2 else m+(k-3)*.4+i*.1
            if k<4:
                with al(ez(q)): box(sx(k),ec(i)-42,W_,84,None,P['yellow'][1] if k>1 else MUT,3,10,[10,8] if k>1 else None)
    N=(2,3,1,1); NAME=(('the','milk'),('cat','saw','drank'),('so',),('it',))
    for i in range(4):
        for k in range(N[i]): chip_(sx(k)+62,ec(i),NAME[i][k],'in',b[1]+.1+(i+k)*.12)
    label(1025,265,'an even share, and a spare',sp+.2,'yellow',42,w=640) if G_()<t-.1 else None
    label(870,890,'capacity: the most words an expert takes',cp,'yellow',46)
    if G_()>b[1]-.05:
        with al(ez(t)): box(1650,290,180,545,P['gray'][0],P['gray'][1],3,14); text(1740,550,'next',44,INK,1,an='c'); text(1740,605,'layer',44,INK,1,an='c')
        for i in range(4): arrow((EX+EW+10,ec(i)),(1640,ec(i)),t+.1+i*.08,MUT,5)
        R=[(490,474),(490,232),(1740,232),(1740,284)]; path(R,t,TX['yellow'],8); label(1000,289,'shortcut',t+.3,'yellow',38,w=300)
        q=ez(t+.5,u+1.2-t); q=q*(1-ez(b[2]+.1,.3)); D=[242,1250,52]; rem=sum(D)*q; P_=R[0]
        for A,B,d in zip(R,R[1:],D):
            if rem<=d: P_=(lerp(A[0],B[0],rem/d),lerp(A[1],B[1],rem/d)); break
            rem-=d; P_=B
        g_=ez(t-.1,.5)
        if g_<1: P_=(lerp(sx(3)+62,490,g_),lerp(ec(1),440,g_))
        a0=ez(f+.3)*(1-ez(u+1.4,.4)) if G_()<b[2] else 0
        with al(a0): box(P_[0]-60,P_[1]-28,120,56,P['err'][0],P['err'][1],4,10); text(P_[0],P_[1]+13,'fast',36,INK,1,an='c')
    if G_()>b[2]:
        h_=cue(2,'So how')
        for i in range(4): pulse([(EX+EW,ec(i)),(1645,ec(i))],h_+i*.3,h_+1.4+i*.3,TX['in'],16)
        pulse([(603,CY),(sx(3)-10,ec(1))],h_+1.2,h_+2.6,TX['in'],16)
    if G_()>b[2]-.05:
        chip_(sx(3)+62,ec(1),'fast','in',m+1)
        for i,ks in ((0,(2,3)),(2,(1,2,3)),(3,(1,2,3))):
            for k in ks:
                with al(ez(x+.1*k)): box(sx(k),ec(i)-42,W_,84,P['err'][0],P['err'][1],3,10)
def s08(b):
    y=(430,700); xs=1010; ry=lambda i:300+i*140; rc=lambda i:ry(i)+57; X=1440; C_=('in','pink'); W_=('More','Parameters'); wi=(1,0)
    at,nw,sw=cue(0,'In attention'),cue(0,'Then each word'),cue(0,'The paper swaps')
    t2,rt,sg=cue(1,'Follow'),cue(1,'The router looks'),cue(1,'and sends'); an_,ch,ou,cl=cue(2,"The expert's"),cue(2,"the router's"),cue(2,'and that'),cue(2,'The paper calls'); on=cue(3,'This paper shows')
    two_=cue(0,'two main parts'); bf=cue(3,'at least two')
    for i in range(2): line([(310,y[i]),(1610,y[i])],LINE,5,ez(.4,.8)*(1-ez(sw,.01)) if G_()<sw else 0,True)
    with al(ez(two_)*(1-ez(at-.2))): box(335,350,170,430,None,P['gray'][1],3,14,[12,10])
    with al(ez(two_+.4)*(1-ez(nw))): box(800,470,470,190,None,P['w'][1],3,14,[12,10])
    with al(ez(at-.2)): box(335,350,170,430,P['gray'][0],P['gray'][1],3,14); text(420,580,'attention',34,INK,1,an='c')
    with al(ez(nw)): box(545,195,980,710,None,P['w'][1],4,20,[14,10])
    with al(ez(nw)*(1-ez(sw,.4))): box(800,470,470,190,P['w'][0],P['w'][1],4,14); text(1035,585,'one network',56,INK,1,an='c')
    for i in range(2):
        bx(90,y[i]-45,215,90,W_[i],C_[i],38,None,.1+i*.2)
        with al(ez(t2+i*.4)*(1-ez(rt+i*.4))): box(82,y[i]-53,231,106,None,INK,5,14)
       
        arrow((508,y[i]),(575,y[i]),sw+.3,MUT,5); bx(580,y[i]-60,150,120,'router','yellow',38,None,sw+.4)
    for i in range(4):
        c='w' if i in wi or G_()<sg+1 else 'gray'; bx(xs,ry(i),230,114,f'expert {i+1}',c,42,None,sw+.8+i*.25)
    for i in range(2):
        e=wi[i]; d=i*.6; c=TX[C_[i]]
        with al(ez(rt+d)): box(572,y[i]-68,166,136,None,INK,5,14)
        arrow((738,y[i]),(xs-10,rc(e)+(8 if i else 0)),sg+d,c,8); pulse([(305,y[i]),(738,y[i]),(xs,rc(e))],sg+d,sg+d+1.8,c,16)
        arrow((xs+238,rc(e)),(X-34,y[i]-(20 if i else 0)),an_+d,c,8)
        yy=(272,872)[i]; path([(655,y[i]+(-62 if i==0 else 62)),(655,yy),(X,yy),(X,y[i]+(-38 if i==0 else 38))],ch+d*.6,TX['p'],6); label(765,yy+(42 if i==0 else -18),'chance '+('65%','80%')[i],ch+.2+d*.6,'p',34,'l')
        with al(ez(ch+.6+d*.6)): dot(X,y[i],32,P['p'][1]); text(X,y[i]+17,'×',52,BG,1,an='c')
        arrow((X+38,y[i]),(1610,y[i]),ou+d*.4,c,6); bx(1620,y[i]-50,210,100,'output','out',42,None,.5+i*.2)
        with al((ez(bf+d*.4)*(1-ez(on-.2)))): line([(738,y[i]),(xs-10,rc(2+i))],c,6,ez(bf+d*.4),True,[14,12])
        for q in (cl+.2,on+.5): pulse([(305,y[i]),(738,y[i]),(xs,rc(e)),(xs+238,rc(e)),(X,y[i]),(1620,y[i])],q+d,q+d+3.4,c,16)
    if G_()<bf: label(1035,248,'Switch layer',cl,'yellow',42)
    elif G_()<on: label(1035,248,'before: two experts or more for each word',bf,'gray',42)
    else: label(1035,248,'Switch layer: one expert for each word',on,'yellow',42)
    note('Left out here: the shortcut and the normalization around each part, as in the original Transformer.',y=940)
def s09(b): short([('a router sends each word to one expert','yellow',.2),('stores a lot, each word stays cheap','w',cue(0,'So the model')),('a penalty and a limit spread the work','err',cue(0,'A small penalty'))])
