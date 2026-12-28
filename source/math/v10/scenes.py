import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one picture all the way through: the sentence, and its words cat, saw, milk always in this order.
# yellow = query, purple = key, green = value and share, orange = learned tables, blue = the word's own list, red = hidden or too much
META={'s00':(-1,'','Title'),'s01':(0,'The idea','What does “it” mean?'),'s02':(0,'The idea','Like a library'),'s03':(1,'Query, key, value','The word “it” asks'),'s04':(1,'Query, key, value','Three tables make three lists'),'s05':(2,'The score','How well do they fit?'),'s06':(2,'The square root','Why divide?'),'s07':(2,'The mix','A new content for “it”'),'s08':(2,'The mask','Later words are hidden'),'s09':(3,'Section 3.2','Attention in the Transformer'),'s10':(4,'In short','What to remember')}
FIG={'s09':'Drawn from Figure 2 and Equation 1'}
CH=['The idea','The rule','A closer look','In the paper','In short']
W_=['the','cat','saw','the','milk','so','it','drank']; NAMES=('cat','saw','milk')
wx=lambda i:100+i*216; wc=lambda i:wx(i)+102
IT=(1,0,2,0); Q=(2,1,0,0); KEY=((2,2,0,0),(0,0,2,0),(0,2,0,0)); SC=(6,0,2); SC2=(3,0,1); S1=(.98,0,.02); S2=(.84,.04,.11)
def sent(y,t,lit={},h=100,every=.12,c='gray'):
    "the sentence. lit: {place: (color, time)}"
    for i,w in enumerate(W_):
        bx(wx(i),y,204,h,w,c,50,None,t+i*every)
        if i in lit: bx(wx(i),y,204,h,w,lit[i][0],50,None,lit[i][1])
def cells(x,y,V,c,t,w=120,h=110,gap=14,every=.15,sz=56):
    "a list of numbers: the larger the number, the brighter the cell"
    for i,v in enumerate(V):
        with al(ez(t+i*every,.35)): X=x+i*(w+gap); box(X,y,w,h,mix(P[c][0],P[c][1],v*.36),P[c][1],3,10); text(X+w/2,y+h*.5+sz*.36,str(v),sz,INK,1,an='c')
def s00(b):
    T(b,['Attention:','which words matter?'],10,'Attention and memory','1706.03762','cme295.stanford.edu')
    for i,(w,c) in enumerate((('cat','out'),('saw','gray'),('milk','gray'),('it','yellow'))): bx(1130+i*170,560,150,100,w,c,46)
    path([(1715,550),(1715,430),(1205,430),(1205,548)],-9,TX['yellow'],8)
def s01(b):
    y=430; q=cue(0,'What does the word'); r=cue(0,'You looked'); k=cue(0,'picked the cat'); m=cue(1,'every word is'); n=cue(1,'the list for'); z=cue(1,"So this word")
    sent(y,.1,{6:('yellow',q),1:('out',k)},120,.2)
    if G_()<b[1]-.05:
        for i,s in ((1,'the cat'),(4,'the milk')): label(wc(i),650,'?',cue(0,s+(', or' if i==1 else '?')),'yellow',90)
        path([(wc(6),y-8),(wc(6),290),(wc(1),290),(wc(1),y-12)],r,TX['yellow'],9)
    else:
        for i in range(8):
            for j in range(4):
                v=IT[j] if i==6 else (i*7+j*5+i*j)%3
                with al(ez(m+i*.12+j*.05,.3)): box(wx(i)+52,575+j*78,100,68,mix(P['in'][0],P['in'][1],v*.36),P['in'][1],2,8)
        for j,v in enumerate(IT): label(wc(6),575+j*78+48,str(v),n+j*.2,INK,42)
        with al(ez(n)): box(wx(6)+38,560,128,336,None,TX['yellow'],5,14)
        label(960,330,'every word: a list of numbers',m+.2,'in',50) if G_()<z else (path([(wc(6),y-8),(wc(6),290),(wc(1),290),(wc(1),y-12)],z,TX['yellow'],9),label((wc(1)+wc(6))/2,370,'look back: how?',z+.3,'yellow',50))
BK=('cars','cats','milk','moon')
def s02(b):
    a,l,c,f,o,r=cue(0,'You ask'),cue(0,'Every book'),cue(0,'You compare'),cue(1,'One label'),cue(1,'So you open'),cue(1,'and read')
    person(300,470,58,.1,'yellow'); label(300,290,'something',a+.5,'yellow',44); label(300,345,'about cats?',a+.7,'yellow',44)
    box(660,714,790,14,'#6B5A48',None,0,3)
    for i,n in enumerate(BK):
        x=690+i*185; on=n=='cats' and G_()>f
        with al(ez(.2+i*.12)): box(x,280,160,430,P['out' if on else 'gray'][0],P['out' if on else 'gray'][1],4 if on else 3,8)
        with al(ez(l+i*.25)): box(x+12,370,136,70,P['p'][1],None,0,8); text(x+80,418,n,40,'#12151A',1,an='c')
        t0=c+.2+i*.42; w=ez(t0,.15)*(1-ez(t0+.4,.15)) if i<3 or G_()<f else 0
        with al(w): box(x+4,362,152,86,None,TX['yellow'],7,12)
    arrow((455,490),(660,490),c,TX['yellow'],8)
    with al(ez(f)): box(690+185+4,362,152,86,None,TX['yellow'],7,12)
    arrow((1460,490),(1530,490),o,TX['out'],8); page(1550,330,270,340,o+.3,'out',6,3)
    for i in range(3): pulse([(1590,395+i*85),(1780,395+i*85)],r+i*.45,r+.5+i*.45,TX['yellow'],12)
    for x,s,k,q in ((300,'query','yellow',cue(2,'Your question')),(1050,'key','p',cue(2,'The label')),(1685,'value','out',cue(2,"And what's inside"))): bx(x-150,775,300,110,s,k,60,None,q)
    z=cue(2,'How does'); pulse([(460,830),(890,830)],z,z+1,TX['yellow'],16); pulse([(1210,830),(1525,830)],z+1,z+2,TX['out'],16)
CX=(100,500,900); CW=380
def cards(y,V,name,c,ts,h=125,sz=42):
    for i in range(3):
        with al(ez(ts[i])): box(CX[i],y,CW,h,P[c][0],P[c][1],3,12); text(CX[i]+CW/2,y+46,f'{name} of “{NAMES[i]}”',32,TX[c],1,an='c'); text(CX[i]+CW/2,y+98,V[i],sz,INK,1,an='c')
CONT=('small, furry','looked at','white, wet')
def s03(b):
    q,k,c,f,g,v,h,m=cue(0,'which living'),[cue(1,s+' says') for s in ('Cat','Saw','Milk')],cue(2,'Now the query'),cue(2,'Cat fits'),cue(2,'Saw and'),cue(3,'And each word'),cue(3,'Cat hands'),cue(3,'So the word')
    sent(210,-9 if G_()>.05 else 0,{6:('yellow',cue(0,'asks a')-.6),1:('out',m)})
    arrow((wc(6),318),(wc(6),414),q-.2,TX['yellow'],7)
    with al(ez(q)): box(1340,420,490,125,P['yellow'][0],P['yellow'][1],3,12); text(1585,466,'query of “it”',32,TX['yellow'],1,an='c'); text(1585,518,'which living thing am I?',36,INK,1,an='c')
    for i in range(3):
        z=cue(1,'Those are')+i*.35
        with al(ez(z,.2)*(1-ez(z+.5,.3))): box(CX[i]-8,412,CW+16,141,None,INK,6,16)
    pulse([(wc(6)-20,340),(120,340)],q+1.1,q+3.4,TX['yellow'],15)
    cards(420,('a living thing','an action','a drink'),'key','p',k)
    path([(1334,482),(1310,482),(1310,370),(CX[0]+190,370)],c,TX['yellow'],6,False)
    for i in range(3): arrow((CX[i]+190,370),(CX[i]+190,416),c+.6+(2-i)*.3,TX['yellow'],6)
    for i,t in enumerate((f,g,g+.4)):
        with al(ez(c+.8)): box(CX[i],590,CW,52,LINE,None,0,10)
        box(CX[i],590,CW*S2[i]*ez(t,.8),52,P['out'][1],None,0,10)
    label(1340,632,'share',f+.3,'out',44,'l')
    cards(700,CONT,'value','out',[v+.2+i*.4 for i in range(3)])
    for i in range(3): pulse([(CX[i]+190,645),(CX[i]+190,695)],h+i*.2,h+.8+i*.2,TX['out'],(18,7,9)[i])
    arrow((1285,762),(1334,762),m,TX['out'],7)
    with al(ez(m+.2)): box(1340,700,490,125,P['out'][0],P['out'][1],5,12); text(1585,746,'“it” now means',32,TX['out'],1,an='c'); text(1585,800,'mostly the cat',46,INK,1,an='c')
    n=cue(4,'But a model')
    for i in range(3): pulse([(CX[i]+190,830),(CX[i]+190,860),(1585,860),(1585,832)],m+1.2+i*.2,m+3.4+i*.2,TX['out'],(18,7,9)[i])
    pulse([(1585,412),(1585,322)],n+1.2,n+2.2,TX['yellow'],14)
    with al(ez(n)): box(1332,412,506,141,None,TX['yellow'],7,16)
    label(690,900,'a model only has numbers',n,'in',46)
def table(x,y,s,t,seed,tr):
    "a grid of learned numbers. Its shades change while it is trained, from second tr on"
    import random; g=s/4
    A=[[random.Random(seed*97+k*13+i).random() for i in range(16)] for k in range(4)]; q=[ez(tr+k*.9,.7) for k in range(3)]
    with al(ez(t)):
        box(x-8,y-8,s+16,s+16,None,P['w'][1],3,10)
        for i in range(16):
            v=A[0][i]
            for k in range(3): v=lerp(v,A[k+1][i],q[k])
            box(x+(i%4)*g+3,y+(i//4)*g+3,g-6,g-6,mix(P['w'][0],P['w'][1],v),None,0,5)
OUT=(('query','yellow',Q),('key','p',(0,2,1,0)),('value','out',(1,0,0,2)))
def s04(b):
    m=cue(0,"It's multiplied"); o=[cue(0,'its query'),cue(0,'its key'),cue(0,'and its value')]; o[1]=max(o[1],o[0]+1.2); o[2]=max(o[2],o[1]+1.2); tr=cue(1,'They start out'); z=cue(2,'So query'); w=cue(2,'and key'); e=cue(2,'How do you')
    bx(215,360,204,110,'it','yellow',50,None,.05); cells(100,500,IT,'in',.2,100,100,12,.15,50)
    label(318,690,'and every other word',cue(1,'Every word goes'),'in',40)
    for i,(n,c,V) in enumerate(OUT):
        y=225+i*225; arrow((555,550),(735,y+80),m+i*.35,MUT,5); table(760,y,160,m+.2+i*.35,i+1,tr); arrow((945,y+80),(1040,y+80),o[i]-.3,MUT,5)
        cells(1065,y+28,V,c,o[i]+.1,118,105,12,.22,54); label(1610,y+98,n,o[i],c,56,'l')
    label(840,895,'tables: learned in training',cue(1,'and training'),'w',44)
    for i,q in ((0,z),(1,w)):
        with al(ez(q)): box(1050,225+i*225+12,546,137,None,INK,5,16)
    path([(1830,315),(1865,315),(1865,530),(1830,530)],e,INK,6,False)
LX=370; RY=lambda i:440+i*160
def grid(q,kt,st,ut=None,mt=1e9,ht=-9):
    "query on top, three keys below, score, divided score, share. The later slides keep it"
    label(345,357,'query of “it”',q,'yellow',42,'r',250); cells(LX,285,Q,'yellow',q,120,105)
    for i in range(3):
        y=RY(i); label(345,y+72,f'key of “{NAMES[i]}”',kt[i],'p',42,'r',250); cells(LX,y,KEY[i],'p',kt[i],120,105)
        arrow((915,y+52),(975,y+52),st[i]-.2,MUT,5); bx(990,y,140,105,str(SC[i]),'yellow',58,None,st[i])
    label(1060,262,'score',st[0],'yellow',42)
def shares(ut,V,x=1430,W=270,h=105,c='out'):
    for i in range(3):
        y=RY(i); k=ez(ut[i],.7)
        with al(ez(ut[i],.3)): box(x,y+15,W,75,LINE,None,0,10)
        box(x,y+15,max(4,W*V[i])*k,75,P[c][1],None,0,10)
def s05(b):
    k,a,d,h=cue(0,"Take cat's"),cue(0,'place by place'),cue(0,'This is called'),cue(0,'so the score'); s,m=cue(1,'Saw'),cue(1,'And milk'); f,p,g=cue(2,'softmax'),cue(2,'into shares'),cue(2,'But cat')
    grid(-9,(.2,s,m),(h,cue(1,"doesn't fit"),cue(1,'fits only')))
    for j in range(4):
        t=a+j*.45; X=LX+j*134
        with al(ez(t,.2)*(1-ez(t+.55,.2))): box(X-7,276,134,278,None,INK,6,14)
    label(LX+261,590,'2 × 2  +  1 × 2  =  6',cue(0,'and add'),INK,32)
    n=cue(0,'Both lists')
    for j in range(2):
        with al(ez(n+j*.2)*(1-ez(b[1],.3))): box(LX+j*134-7,276,134,278,None,TX['out'],6,14)
    label(LX+261,262,'dot product',d,INK,42)
    path([(1145,RY(1)+52),(1410,RY(1)+52)],f,TX['out'],7); label(1278,RY(1)+25,'softmax',f+.1,'out',42)
    shares([p+i*.25 for i in range(3)],S1); label(1565,262,'share',p,'out',42)
    for i,r in enumerate(('98%','0%','2%')): label(1720,RY(i)+70,r,p+.3+i*.4,'out',46,'l',130)
    for i in range(3): pulse([(1430,RY(i)+52),(1430+270*max(.15,S1[i]),RY(i)+52)],cue(2,'into shares')+1+i*.4,cue(2,'into shares')+1+1+i*.4,INK,12)
    with al(ez(g)): box(1418,RY(0)+2,294,101,None,TX['err'],6,14)
    pulse([(1430,RY(0)+52),(1700,RY(0)+52)],cue(2,"That's a"),cue(2,"That's a")+1.6,TX['err'],14)
def s06(b):
    lo,g,c,d,w=cue(0,"With longer"),cue(0,'and one word'),cue(0,'Then the model'),cue(1,'So the scores'),cue(1,'Cat still'); r=cue(1,'by the square'); on=ez(w-.6,1)
    grid(-9,(-9,)*3,(-9,)*3); label(1565,262,'share',-9,'out',42)
    if G_()<d-.1: path([(1145,RY(1)+52),(1410,RY(1)+52)],-9,TX['out'],7); label(1278,RY(1)+25,'softmax',-9,'out',42)
    S0=[lerp(p,q,ez(g,.8)*(1-ez(d-.4,.4))) for p,q in zip(S1,(1,0,0))]; V=[lerp(p,q,on) for p,q in zip(S0,S2)]; shares([-9]*3,V)
    for i,(x,y_) in enumerate((('98%','84%'),('0%','4%'),('2%','11%'))): label(1720,RY(i)+70,y_ if on>.5 else x,-9,'out',46,'l',130)
    with al(1-ez(d,.3)): box(1418,RY(0)+2,294,101,None,TX['err'],6,14)
    with al(ez(lo+.5)*(1-ez(d,.3))): box(978,RY(0)-10,164,125,None,TX['err'],6,14)
    with al(ez(c)*(1-ez(d,.3))): [box(1418,RY(i)+2,294,101,None,TX['err'],6,14) for i in (1,2)]
    label(1275,262,'÷ √4 = ÷ 2',r,'w',38,w=230)
    for i in range(3): arrow((1140,RY(i)+52),(1195,RY(i)+52),r+.2+i*.3,MUT,5); bx(1205,RY(i),140,105,str(SC2[i]),'w',58,None,r+.4+i*.3); arrow((1355,RY(i)+52),(1415,RY(i)+52),w-.5,MUT,5)
    z=cue(1,'And what are')
    for i in range(3): pulse([(1430,RY(i)+52),(1700,RY(i)+52)],z+i*.2,z+1.3+i*.2,INK,13)
def s07(b):
    t=(cue(0,'A lot of'),cue(0,'very little'),cue(0,'and a little')); m=cue(0,'This mix'); e=cue(1,'Every word does'); z=cue(1,"But not every"); lit={6:('yellow',-9)}
    for i in range(8): lit.setdefault(i,('yellow',e+i*.3))
    sent(225,-9 if G_()>.05 else 0,lit)
    for i in range(3):
        y=RY(i)-20; label(230,y+68,NAMES[i],.05,INK,48,'r'); box(255,y+15,270,75,LINE,None,0,10); box(255,y+15,270*S2[i],75,P['out'][1],None,0,10); label(545,y+70,('84%','4%','11%')[i],.05,'out',46,'l',130)
        label(695,y+72,'×',t[i],INK,56); bx(745,y,340,105,CONT[i],'out',44,None,.4+i*.25)
        e_=(44,4,10)[i]; line([(1090+e_*.45,y+52),(1294-e_*.45,RY(1)+32)],P['out'][1],e_,ez(t[i]+.3,.7))
        pulse([(1100,y+52),(1290,RY(1)+32)],m+1.2+i*.2,m+2.6+i*.2,TX['yellow'],14)
    label(915,395,'value',.5,'out',42)
    with al(ez(t[0]+.8)): box(1300,470,150,302,P['out'][0],P['out'][1],4,14)
    y=767
    for i,k in ((0,0),(1,1),(2,2)): h=292*S2[i]*ez(t[i]+.8,.6); y-=h; box(1306,y,138,h-3,(P['out'][1],P['gray'][1],TX['out'])[i],None,0,4)
    arrow((1460,621),(1510,621),m,TX['out'],7)
    with al(ez(m+.1)): box(1520,540,310,162,P['out'][0],P['out'][1],5,12); text(1675,600,'“it” now means',32,TX['out'],1,an='c'); text(1675,662,'mostly the cat',38,INK,1,an='c')
    pulse([(110,350),(1810,350)],z,z+2.2,TX['yellow'],16)
def s08(b):
    if G_()<b[1]-.05:
        w,l,tr,p=cue(0,'one word after'),cue(0,'the later'),cue(0,'But in training'),cue(0,'peek')
        for i,s in enumerate(W_):
            if i<4: bx(wx(i),430,204,110,s,'gray' if i<3 else 'yellow',50,None,.1 if i==0 else w+(i-1)*.5)
            else:
                with al(ez(l+(i-4)*.12)): box(wx(i),430,204,110,None,P['gray'][1],3,12,[12,10])
                bx(wx(i),430,204,110,s,'gray',50,None,tr+.3+(i-4)*.15)
        label(wx(5)+210,640,"don't exist yet".replace("'",'’'),l+.4,'gray',48) if G_()<tr else label(wx(5)+210,640,'already there',tr+.4,'err',48)
        path([(wc(3),422),(wc(3),310),(wc(4),310),(wc(4),420)],p,TX['err'],9); label(wc(3)+108,285,'peek',p+.2,'err',50)
        label(wx(1)+94,640,'written so far',.6,INK,48)
        return
    t,u,v=cue(1,'So the later'),cue(1,'Each word sees'),cue(1,'and the words before'); x0,w,g=290,176,192; y0,h,p=310,62,75
    for i,s in enumerate(W_):
        bx(x0+i*g,200,w,80,s,'gray',42,None,-9); bx(90,y0+i*p,170,h,s,'yellow',38,None,b[1]-.2+i*.28)
        for j in range(8):
            k=j<=i
            if k: q=u+.2+i*.12 if i==j else v+(i-j)*.18
            else: q=t+.3+(j-i)*.1+i*.05
            with al(ez(q,.3)): box(x0+j*g,y0+i*p,w,h,P['out' if k else 'err'][1 if k else 0],P['out' if k else 'err'][1],2,8)
    m=cue(1,'This is called'); e=cue(1,'So the later'); R=2
    with al(ez(v+1.2)*(1-ez(m-.2,.3))): box(84,y0+R*p-6,x0+3*g-84-10,h+12,None,TX['yellow'],6,12)
    P_=[(x0+g-8,y0-7)]
    for i in range(7): P_+=[(x0+(i+1)*g-8,y0+(i+1)*p-7),(x0+(i+2)*g-8,y0+(i+1)*p-7)]
    line(P_[:-1]+[(x0+8*g-8,y0+7*p-7),(x0+8*g-8,y0-7),(x0+g-8,y0-7)],TX['err'],7,ez(m,1.4)); label(x0+5*g+w/2,y0+2*p+48,'mask',m+.4,'err',46,w=170)
    z=cue(1,'How does'); pulse([(100,y0+7*p+31),(x0+7*g+90,y0+7*p+31)],z,z+2,TX['yellow'],14)
OPS=(('multiply','compare',350),('scale','divide',615),('mask','hide',880),('softmax','shares',1145),('multiply','mix',1410))
def s09(b):
    y=400; h=130; w=205; q=(cue(0,'Queries'),cue(0,'and keys are')); o=(cue(0,'multiplied'),cue(0,'Then the scores'),cue(1,'Next comes'),cue(1,'So after'),cue(2,"They're mult")); v=cue(2,'the values'); f=cue(3,'as a formula')
    bx(90,300,190,110,'Q','yellow',60,None,q[0]); bx(90,520,190,110,'K','p',60,None,q[1])
    for k,(a,s,x) in enumerate(OPS):
        with al(ez(.05+k*.15)): box(x,y,w,h,None,LINE,3,12,[12,10])
        t=o[k]
        if k==0: arrow((285,355),(345,430),t-.2,TX['yellow'],6); arrow((285,575),(345,500),t-.2,TX['p'],6)
        else: arrow((x-55,465),(x-5,465),t-.2,MUT,6)
        bx(x,y,w,h,a,'gray' if k!=2 else 'err',44,None,t); label(x+w/2,y-28,s,t+(.9 if k in(0,1) else .3),(INK,INK,'err','out','out')[k],38,w=220)
    pulse([(OPS[1][2]+w,465),(OPS[2][2]-6,465)],cue(1,'where it'),cue(1,'where it')+1.2,TX['yellow'],14)
    label(OPS[2][2]+w/2,590,'score −∞',cue(1,'minus inf'),'err',40,w=230); label(OPS[3][2]+w/2,590,'share 0',cue(1,'their share'),'out',40,w=230)
    x=OPS[4][2]+w/2; bx(x-95,620,190,100,'V','out',60,None,v); arrow((x,614),(x,538),v+.3,TX['out'],6)
    arrow((1620,465),(1668,465),cue(2,'and added'),MUT,6); bx(1672,y,168,h,'output','out',40,None,cue(2,'and added')+.1)
    label(185,275,'queries',q[0],'yellow',38); label(185,675,'keys',q[1],'p',38); label(x+110,685,'values',v,'out',38,'l')
    with al(ez(f-.2)): box(420,770,1080,140,NEU,LINE,3,14)
    X=465; Y=858; n=0
    def put(t_,z,c=INK,dx=0,dy=0,adv=True):
        nonlocal X,n
        with al(ez(f+.1+n*.3)): text(X+dx,Y+dy,t_,z,c,1)
        n+=1; X+=tw(t_,z,1) if adv else 0
    put('Attention(Q, K, V)',54); put(' = ',54); put('softmax(',54); a=X+12
    X=a; put('Q',48,TX['yellow'],0,-28); put('K',48,TX['p'],2,-28); put('T',26,TX['p'],4,-48)
    line([(a-6,Y-14),(a+100,Y-14)],INK,4,ez(f+.1+n*.3)); X=a; put('√d',46,INK,2,34); put('k',26,INK,3,42); X=a+108; put(')',54); put('V',54,TX['out'],8)
    pulse([(285,465),(1660,465)],f+3.4,f+6,TX['yellow'],16)
def s10(b): short([('query: a word’s question','yellow',.2),('key: a word’s label','p',cue(0,'A key is')),('value: what it hands over','out',cue(0,'And the value')),('a better fit: more of the value in the mix','in',cue(0,'The better'))])
