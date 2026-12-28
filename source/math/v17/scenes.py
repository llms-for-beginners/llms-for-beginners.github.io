import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one example: a student with books and a notebook. one main picture: loss against computing.
# red = mistakes / loss, blue = books / text, orange = notebook / model size, yellow = computing, green = forecast, best
META={'s00':(-1,'','Title'),'s01':(0,'The idea','Ten times as many books'),'s02':(1,'Scaling law','Ten times the computing'),'s03':(1,'A straight line','A forecast from small models'),'s04':(2,'The balance','A bigger model, or more text?'),'s05':(2,'The cost of use','Trained once, used many times'),'s06':(3,'Sections 1 and 2','A small model, trained for longer'),'s07':(4,'In short','What to remember')}
FIG={'s06':'Drawn from Figure 1'}
CH=['The idea','The rule','A closer look','In the paper','In short']
CB=[P['in'][1],TX['in'],'#4C93BF','#7FA8D9']
def books(x,y,n,t,d=.6,s=10,h=14):
    "n books as small spines; y = bottom. 10 = a row, 100 = a block, 1000 = ten blocks. Returns the width"
    q=ez(t,d); k=max(1,n//100)
    for m in range(k):
        if q*k<=m: break
        X=x+(m%5)*(10*s+10); Y=y-(m//5)*(10*h+12); R=min(10,n//10)
        for r in range(R):
            if k==1 and q*R<=r: break
            for j in range(10): box(X+j*s,Y-(r+1)*h,s-2,h-2,CB[(j*7+r*3+m)%4],None,0,1)
    return min(5,k)*(10*s+10)-10
SH=.72   # each step leaves this share of the loss (drawn larger than in reality)
def s00(b):
    T(b,['Scaling laws:','what does ten times more buy?'],17,'Making it big','2302.13971','cs336.stanford.edu')
    line([(1290,420),(1290,780),(1760,780)],MUT,6); line([(1300,470),(1740,730)],TX['yellow'],10)
    for u in (0,.33,.66,1): dot(1300+440*u,470+260*u,17,TX['err'])
BX=(500,960,1510)
def s01(b):
    person(190,370,56,.1,'gray','student'); m=(cue(0,'After the first'),cue(1,'He needs ten'),cue(1,'And for the step')); f=(cue(0,'he makes'),m[1]+1.3,m[2]+2.6)
    line([(340,520),(1800,520)],MUT,4,ez(.3)); label(BX[0],222,'mistakes',f[0]-.3,'err',44); label(190,800,'books',.4,'in',44)
    H=[200*SH**i for i in range(3)]; w=170
    for i,(n,s) in enumerate(((10,'10'),(100,'100'),(1000,'1,000'))):
        W=(100,100,540)[i]; books(BX[i]-W/2,850,n,m[i],(.5,1,3)[i]); label(BX[i],908,s,m[i]+.2,'in',44)
        h=H[i]*ez(f[i],.7); box(BX[i]-w/2,518-h,w,h,P['err'][1],None,0,8)
        with al(ez(f[i]+.5)): box(BX[i]-w/2,518-H[i]/SH,w,H[i]/SH-H[i],None,TX['err'],3,8,[9,8])
        if i:
            arrow((BX[i-1]+130,690),(BX[i]-(110 if i==1 else 310),690),m[i]-.1,TX['yellow'],7); label((BX[i-1]+BX[i])/2-(0 if i==1 else 85),660,'10 ×',m[i],'yellow',46)
    e=cue(1,'ten more books')
    with al(1-ez(m[1]+.2)): books(BX[0]-50,834,10,e); label(BX[0],790,'10 more: not enough',e+.2,'err',40)
    z=cue(2,'So he keeps'); pulse([(BX[0],880),(BX[2]-300,880)],z,z+3.4,TX['yellow'],16)
def s02(b):
    g=G_()
    if g<b[1]-.05:
        n,l,lo=cue(0,'learns to guess'),cue(0,'The loss'),cue(0,'So a lower'); X=110
        for i,w in enumerate(('the','cat','drank')): bx(X+i*235,430,220,130,w,'in',52,None,.1+i*.15)
        bx(X+3*235,430,240,130,'?','gray',60,None,.6) if g<n+.2 else recolor(X+3*235,430,240,130,'car','err','err',n+.2,n+.2,56) if g<lo else bx(X+3*235,430,240,130,'milk','out',56,None,lo)
        label(X+3*235+120,630,'the guess',n+.3,INK,44); h=lerp(420,120,ez(lo+.2,1))*ez(l,.8)
        line([(1330,790),(1700,790)],MUT,4,ez(l-.2)); box(1430,788-h,170,h,P['err'][1],None,0,8); label(1515,850,'loss',l+.1,'err',54); label(1515,900,'how wrong the guesses are',cue(0,'how wrong'),INK,36,w=600)
        return
    if g<b[2]-.05:
        X=(330,740,1150,1560); q=(b[1]+.1,cue(1,'Each time'),cue(1,'it falls by'),cue(1,'it falls by')+1.2); w=200; base=790
        line([(190,base),(1730,base)],MUT,4,ez(b[1])); label(190,250,'loss',b[1]+.1,'err',50); label(945,905,'computing',cue(1,'computing'),'yellow',50)
        for i in range(4):
            H=520*SH**i; h=H*ez(q[i],.7); box(X[i]-w/2,base-2-h,w,h,P['err'][1],None,0,8); label(X[i],845,('1 ×','10 ×','100 ×','1,000 ×')[i],q[i],'yellow',44)
            if i:
                H0=520*SH**(i-1)
                with al(ez(q[i]+.4)): box(X[i]-w/2,base-2-H0,w,H0-H,None,TX['err'],3,8,[9,8])
        note('The size of the steps is an example.'); label(1300,300,'the same share each time',cue(1,'the same share'),INK,48); label(1300,370,'scaling law',cue(1,'called a'),'yellow',64)
        return
    plot(0,b[2]); s=cue(2,'Three of them'); fl=cue(2,'and then the curve')
    F=FR
    with al(ez(s)): box(F(0,0)[0]-28,F(0,.93)[1],110,F(0,.42)[1]-F(0,.93)[1],None,TX['yellow'],5,14)
    label(470,300,'squeezed together',s+.2,'yellow',44,'l'); label(1130,520,'almost flat',fl+.4,'yellow',44); z=cue(2,"It helps"); pulse([pt(i/40,0) for i in range(41)],z,z+2.4,TX['yellow'],16)
def FR(a,b): return lerp(230,1375,a),lerp(810,270,b)
def pt(u,k):
    "point of the loss curve at u (0 = 1x, 1 = 1,000x computing). k=0 normal chart, k=1 steps of ten"
    lx=10**(3*u-3); ly=.86*SH**(3*u); return FR(lerp(lx,.04+.92*u,k),lerp(ly,lerp(.86,.86*SH**3,u),k))
def plot(k,t,curve_=1,dots=1,ax=-1):
    line([FR(0,1),FR(0,0),FR(1.02,0)],MUT,5,ez(ax if ax>0 else t)); label(230,240,'loss',t+.1,'err',48); label(800,907,'computing',t+.2,'yellow',48)
    if curve_:
        with al(curve_): line([pt(i/80,k) for i in range(81)],P['err'][1],9,ez(t+1.2,1.4))
    if dots:
        for i in range(4):
            with al(ez(t+.4+i*.3)*dots): dot(*pt(i/3,k),17,TX['err'])
def s03(b):
    s=cue(0,'let every step'); n=cue(0,'Now the curve'); k=ez(s+.4,1.6); g=G_(); L=0 if g<b[1]-.05 else 1
    m,d,f,v=cue(1,'First, train'),cue(1,'Draw a line'),cue(1,'and follow'),cue(1,"That's your"); a=1-.0*L
    ky=ez(cue(0,'Do the same'),1.4)
    # x changes first, then the loss axis
    def pp(u): return pt(u,k)[0],lerp(pt(u,0)[1],pt(u,1)[1],ky)
    line([FR(0,1),FR(0,0),FR(1.02,0)],MUT,5); label(230,240,'loss',-1,'err',48); label(800,907,'computing',-1,'yellow',48)
    for i in range(4): label(FR(.04+.92*i/3,0)[0],852,('1 ×','10 ×','100 ×','1,000 ×')[i],s+1+i*.3,'yellow',40)
    fade=1-ez(m-.3,.6)
    with al(fade):
        line([pp(i/80) for i in range(81)],P['err'][1],9)
        for i in range(4): dot(*pp(i/3),17,TX['err'])
        label(1435,480,'a straight line',n,'yellow',54,'l',400)
    if g>b[1]-.2:
        label(1435,400,'small models:',m,'in',50,'l',400); label(1435,460,'cheap',cue(1,"They're cheap"),'in',50,'l')
        line([pt(0,1),pt(.42,1)],P['yellow'][1],9,ez(d,1)); line([pt(.42,1),pt(1,1)],P['yellow'][1],9,ez(f,1.5),False,[20,16])
        for i in range(4):
            with al(ez(m+.2+i*.4)): dot(*pt(i*.13,1),19,TX['in'])
        with al(ez(v)): dot(*pt(1,1),30,TX['out'])
        label(1435,pt(1,1)[1]+16,'the forecast',v,'out',56,'l',400)
        w=cue(2,'if you spend'); z=cue(2,'So what'); pulse([pt(0,1),pt(1,1)],v+1,v+4,TX['yellow'],16)
        with al(ez(w)): box(630,864,340,62,None,TX['yellow'],5,14)
        label(1435,250,'spent on what?',z,'yellow',52,'l',400)
def nb(x,y,w,h,t,fill=5):
    "a notebook with a few written lines. fill = how many of its lines are used"
    with al(ez(t)):
        box(x,y,w,h,P['w'][0],P['w'][1],4,min(14,w/8))
        for i in range(6): box(x-w*.045,y+h*(i+.6)/6.4,w*.11,h*.03,P['w'][1],None,0,4)
        n=9
        for i in range(n): box(x+w*.16,y+h*(.08+i*.098),w*(.72 if i%3 else .6),h*.035,P['w'][1] if i<fill else '#5A4022',None,0,3)
def s04(b):
    g=G_()
    if g<b[1]-.05:
        a,c=cue(0,"One is the size"),cue(0,'The other is'); nb(330,280,320,420,a,5); label(490,780,'notebook',cue(0,"like the student"),INK,48); label(490,850,'size of the model',a+.4,'w',52)
        books(1160,700,1000,c,1.6); label(1430,780,'books',cue(0,'like his books'),INK,48); label(1430,850,'amount of text',c+.4,'in',52); person(935,440,50,.1,'gray','student'); return
    if g<b[2]-.05:
        h_,e,t_,r=cue(1,'With a huge'),cue(1,'most pages'),cue(1,'With a tiny'),cue(1,"there's no")
        nb(210,230,370,500,h_,1); books(690,730,10,h_+1,.5); label(505,830,'mostly empty',e,'err',54)
        nb(1080,650,60,80,t_,9); books(1230,730,1000,t_+1,1.4); label(1430,830,'no room for the notes',r,'err',54); line([(960,230),(960,850)],LINE,4,ez(.1 if 0 else t_-.3)); return
    co,fx,bi,sm=cue(2,'the computing is'),cue(2,'So with a fixed'),cue(2,'a bigger model'),cue(2,'And a smaller'); lo,gr,al_=cue(3,'The lowest'),cue(3,'both should'),cue(3,"But that")
    B=600; S3=((400,130,372,bi),(960,220,220,co),(1520,460,105,sm)); grow=ez(gr,1.2)
    for i,(x,w,h,t) in enumerate(S3):
        k=1+.36*grow if i==1 else 1; W,H=w*k,h*k
        with al(ez(t)): box(x-W/2,B-H,W,H,P['yellow'][0],P['yellow'][1],4,6); line([(x-W/2-16,B),(x-W/2-16,B-H)],TX['w'],8); line([(x-W/2,B+14),(x+W/2,B+14)],TX['in'],8)
        if i==1 and grow>0:
            with al(grow): box(x-w/2,B-h,w,h,None,INK,3,6,[10,9])
    label(960,505,'computing',co+.2,INK,38,w=205); label(820-40*grow,505,'size',co+.4,'w',46,'r'); label(960,665,'text',co+.7,'in',46)
    label(400,665,'big model, little text',bi+.3,INK,40); label(1520,665,'small model, more text',sm+.3,INK,40); label(960,225,'the same budget: the same area',fx,'yellow',46) if g<b[3]-.05 else label(960,225,'more budget: grow both',gr,'out',50)
    if g>b[3]-.1:
        line([(200,890),(1720,890)],MUT,4,ez(b[3]))
        for i,(x,h) in enumerate(((400,180),(960,80),(1520,180))): hh=h*ez(b[3]+.2+i*.2,.7); box(x-90,888-hh,180,hh,P['err'][1],None,0,8); label(x+110,875,'loss',b[3]+.3+i*.2,'err',42,'l')
        with al(ez(lo+.5)): box(850,786,300 if 0 else 330,122,None,TX['out'],5,14)
        pulse([(320,920),(1600,920)],al_,al_+2.4,TX['yellow'],14)
def s05(b):
    g=G_(); F=lambda a,q:(lerp(420,1330,a),lerp(800,260,q)); tr,us,ea=cue(0,"You pay"),cue(0,'But then'),cue(0,'and every')
    line([F(0,1),F(0,0),F(1.02,0)],MUT,5,ez(.1)); label(420,235,'total cost',.2,'gray',46); label(875,868,'answers given over time',us,'gray',46)
    big=lambda x:.18+.72*x; sml=lambda x:.38+.26*x
    y=lambda v:F(0,v)[1]
    h=(F(0,0)[1]-y(.18))*ez(tr,.8); box(322,F(0,0)[1]-h,80,h,P['w'][1],None,0,6); label(312,852,'training',tr+.3,INK,40)
    line([F(0,big(0)),F(1,big(1))],TX['w'],9,ez(us+.4,3))
    for i in range(1,8): 
        with al(ez(ea+i*.22)): dot(*F(i/8,big(i/8)),13,TX['w'])
    label(1360,F(1,big(1))[1]+14,'big model',b[1]-.3,'w',50,'l',460)
    if g>b[1]-.1:
        t,s,e,w=cue(1,'if it trains'),cue(1,'So it costs'),cue(1,'But each answer'),cue(1,"it's the better")
        h=(F(0,0)[1]-y(.38))*ez(t,.8); box(230,F(0,0)[1]-h,80,h,P['in'][1],None,0,6)
        with al(ez(s)): dot(*F(0,sml(0)),17,TX['in'])
        line([F(0,sml(0)),F(1,sml(1))],TX['in'],9,ez(e,2)); label(1360,F(1,sml(1))[1]+16,'small model,',b[1]+.3,'in',50,'l',460); label(1360,F(1,sml(1))[1]+72,'trained longer',t+.2,'in',50,'l',460)
        x=.2/.46
        with al(ez(w)): line([F(x,0),F(x,big(x))],TX['out'],5,1,False,[12,10]); dot(*F(x,big(x)),20,TX['out'])
        label(F((1+x)/2,0)[0]+24,F(0,.2)[1],'cheaper from here on',w+.2,'out',48)
        z=cue(2,'So how long'); 
        q=ez(z,1.6); box(230,F(0,0)[1]-h-90*q,80,90*q,None,TX['in'],4,6,[9,8]); label(270,F(0,0)[1]-h-90-24,'?',z+.6,'in',64)
L7=((20,2.2),(35,2.12),(50,2.08),(100,2.01),(200,1.955),(300,1.925),(400,1.905),(500,1.885),(600,1.865),(700,1.845),(800,1.825),(900,1.81),(1000,1.80)); L65=((20,2.2),(35,2.02),(50,1.96),(100,1.875),(200,1.79),(300,1.75),(400,1.725),(500,1.71),(600,1.69),(800,1.65),(1000,1.615),(1200,1.58),(1400,1.56))   # read off Figure 1
def smooth(L):
    "more points between the ones read off, even in the logarithm of x"
    R=[]
    for i in range(len(L)-1):
        (x0,y0),(x1,y1)=L[i],L[i+1]; a,z=L[max(0,i-1)],L[min(len(L)-1,i+2)]; g=math.log
        m0=(y1-a[1])/(g(x1)-g(a[0])); m1=(z[1]-y0)/(g(z[0])-g(x0)); d=g(x1)-g(x0)
        for k in range(6): u=k/6; R.append((math.exp(g(x0)+d*u),(2*u**3-3*u*u+1)*y0+(u**3-2*u*u+u)*d*m0+(3*u*u-2*u**3)*y1+(u**3-u*u)*d*m1))
    return R+[L[-1]]
def s06(b):
    f=lambda x,y:(x/1430,(y-1.5)/.72); F=lambda a,q:(lerp(260,1400,a),lerp(800,235,q)); g=G_(); P_=lambda p:F(*f(*p))
    line([F(0,1),F(0,0),F(1.02,0)],MUT,5,ez(.1)); label(150,300,'loss',.3,'err',48); label(830,890,'billion tokens (words or parts of words) read',cue(0,'As it reads'),'in',40)
    for i,x in enumerate((200,600,1000,1400)): label(P_((x,1.5))[0],845,f'{x:,}',cue(0,'As it reads')+.2+i*.2,INK,38)
    s=cue(0,"Here's the small"); r=cue(0,'As it reads'); e,m,k,st=cue(1,'An earlier'),cue(1,'and that was'),cue(1,'But LLaMA kept'),cue(1,'And the model')
    k0=f(200,2)[0]
    def seg(L,c,t,d): Q=[P_(p) for p in smooth(L)]; curve(Q,c,t,d,10)
    seg(L7,TX['in'],s+.3,3.2); label(1040 if 1 else 0,P_((1000,1.8))[1]-60,'7 billion weights',s,'in',46,'l',600)
    X=P_((200,1.5))[0]
    line([(X,800),(X,330)],TX['yellow'],6,ez(e+.6,.8),False,[16,12]); label(X+20,280,'earlier advice',e+.8,'yellow',46,'l'); label(X+20,336,'for 10 billion weights',m+.3,'yellow',40,'l')
    with al(ez(k)): dot(*P_((200,1.955)),16,TX['yellow'])
    arrow((X+12,777),(P_((1000,1.5))[0],777),k+.4,TX['out'],9); label((X+P_((1000,1.5))[0])/2-60,756,'5 × the text',cue(1,'up to five'),'out',50)
    with al(ez(st)): dot(*P_((1000,1.80)),20,TX['out'])
    label(P_((1000,1.8))[0]+34,P_((1000,1.8))[1]+16,'still getting better',st+.2,'out',46,'l',600)
    if g>b[2]-.05:
        l,c,w=cue(2,'The largest'),cue(2,'But the small'),cue(2,"That's why"); seg(L65,TX['w'],l,2.2); label(1430,P_((1400,1.56))[1]+10,'65 billion',l+1.4,'w',46,'l',400)
        label(P_((1000,1.8))[0]+34,P_((1000,1.8))[1]+66,'and cheaper to use',c,INK,46,'l',600); pulse([P_(p) for p in L7],w,w+3,TX['in'],16)
    note('Curves read off Figure 1, without the small spikes. The loss axis starts at 1.5. The earlier advice, 200 billion tokens: Section 1.')
def s07(b):
    short([('10 × the computing: the same share less loss','err',.2),('a straight line: small models forecast big ones','yellow',cue(0,'That gives')),('grow the model and the text together','w',cue(0,'Grow the')),('or train a small model for longer','in',cue(0,'Or train'))])
    z=cue(0,'if many')
    with al(ez(z)): box(218,693,1484,157,None,TX['yellow'],5,16)
