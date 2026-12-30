import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
import random
# paper colors: tan = input, cyan = grids that multiply, pink = the curve, green = whole results and f/g, purple = a part of a total, yellow = look here and what the cards exchange; bars: blue = one split model, green = split and copied
color('in','#3A3220','#D8C27A','#E9D79C'); color('grid','#12363A','#3FC8D0','#7FE3E8'); color('curve','#3F2530','#E58FA3','#F5B5C2')
kit.FIGPRE='Paper: '
color('grid2','#40290F','#E0953A','#FBBF77')
CH=['1 Problem','2 Two ways','3 MLP','3 Attention','3 Vocabulary','3 Exchange','5.1 Speed','5.2 GPT-2','5.3 BERT','6 Limits']
kit.SEC={0:'#DDE1E8',1:TX['purple'],2:BL,3:TX['purple'],4:TX['in'],5:TX['yellow'],6:TX['green'],7:TX['orange'],8:TX['pink'],9:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Too big for one card'),'s01b':(1,'Section 2.2','The whole model'),'s02':(1,'Section 2.3','Two ways to share the work'),'s03':(1,'Section 2.3','Between layers, or inside them'),'s04':(2,'Section 3','Inside one layer'),'s05':(2,'Section 3','The neurons of the MLP'),'s06':(2,'Section 3','Cutting through the neurons'),'s07':(2,'Section 3','Whole neurons on each card'),'s08':(2,'Section 3','From neurons to the word'),'s09':(2,'Section 3','Adding up the word’s vector'),'s09b':(2,'Section 3','The split MLP'),'s10':(3,'Section 3','Attention and its heads'),'s11':(3,'Section 3','Whole heads on each card'),'s12':(3,'Section 3','From heads to the word'),'s13':(4,'Section 3','Splitting the vocabulary'),'s14':(4,'Section 3','Guessing the next word'),'s15':(5,'Section 3','When the cards talk'),'s16':(5,'Section 3','The exchange in code'),'s17':(6,'Section 5.1','How fast it stays'),'s18':(7,'Section 5.2','Larger GPT-2 models'),'s19':(8,'Section 5.3','Moving a connection in BERT'),'s20':(9,'Section 6','What’s left to solve'),'s21':(9,'In short','What to remember')}
FIG={'s01b':'Figure 2','s04':'inside Figure 2','s05':'drawn from Equation 1','s06':'drawn from Equation 2','s07':'drawn from Equation 3','s08':'drawn from Figure 3a','s09':'drawn from Figure 3a','s09b':'Figure 3a','s11':'drawn from Figure 3b','s12':'drawn from Figure 3b','s13':'drawn from the text','s14':'drawn from the text','s15':'Figure 4','s16':'Code 1','s17':'Figure 5','s18':'Table 3','s19':'Figure 7'}
def card(x,y,w,h,name,t,c='gray',a=1):
    "a graphics card: a chip with pins"
    with al(ez(t,.4)*a):
        n=max(4,int(w/70))
        for i in range(n):
            for Y in (y-13,y+h+1): box(x+w*(i+.5)/n-11,Y,22,12,P[c][1],None,0,3)
        box(x,y,w,h,NEU,P[c][1],4,14)
        if name: text(x+w/2,y+48,name,38,INK,1,an='c')
def shade(i,j,s=5): return .25+.75*random.Random(s*1000+i*31+j).random()
def grid(x,y,nr,nc,u,c='grid',s=5,g=5,p=1):
    "a grid of numbers as shaded tiles. p: how much of it is filled, row by row"
    for i in range(nr):
        for j in range(nc):
            if (i*nc+j)/(nr*nc)<p: box(x+j*u,y+i*u,u-g,u-g,mix(P[c][0],P[c][1],shade(i,j,s)*.8),None,0,min(8,u/6))
def frame_(x,y,w,h,t,c='yellow',lw=6,t1=None,dash=None):
    with al(ez(t,.4)*(1-ez(t1,.3) if t1 else 1)): box(x,y,w,h,None,TX[c],lw,16,dash)
def s00(b): title_slide(b[0],'Megatron-LM',['Training Multi-Billion Parameter Language','Models Using Model Parallelism'],'Mohammad Shoeybi, Mostofa Patwary, Raul Puri, Patrick LeGresley, et al.','NVIDIA · September 2019',[('Paper','arxiv.org/abs/1909.08053'),('Code','github.com/NVIDIA/Megatron-LM')])
def s01(b):
    h,p,l,e,f,g=cue(0,'The card has'),cue(0,'a huge set'),cue(1,'Larger models'),cue(1,'because it also'),cue(2,'the card is'),cue(2,'needs eight'); w=g+1.5
    X,Y,u=110,235,72
    card(X,Y,800,640,'one graphics card',.05); base=Y+620; fast=cue(0,'a chip that')
    with al(1-ez(h-.2,.4)):
        for k in range(70):
            br=ez(fast-1.2+(k*37%70)*.045,.3)
            if br>.3: box(X+40+(k%10)*u,base-u-(k//10)*u,u-6,u-6,mix(P['gray'][0],P['gray'][1],.25+.7*shade(k//10,k%10,3)),None,0,8)
    q=ez(h,1.6)*2+ez(l+.2,.9); n=round(q*10)
    for k in range(n): box(X+40+(k%10)*u,base-u-(k//10)*u,u-6,u-6,mix(P['blue'][0],P['blue'][1],shade(k//10,k%10)*.85),None,0,8)
    q=ez(e,2)*4+ez(f-.6,.6)*0; n=round(q*10)
    for k in range(n): box(X+40+(k%10)*u,base-u*4-(k//10)*u,u-6,u-6,mix(P['orange'][0],P['orange'][1],shade(k//10,k%10,9)*.85),None,0,8)
    with al(1-ez(g-.4,.3)):
        label(960,base-88,'parameters',p,'blue',50,'l'); 
        with al(ez(p+.5)*(1-ez(e-.3,.3))):
            for i,s in enumerate(('0.3','−1.2','0.8')):
                with al(ez(p+.8+i*.4)): bx(960+i*200,base-420,180,110,s,'blue',52)
        label(960,base-370,'extra notes',e+.3,'orange',50,'l'); label(960,base-316,'for training',e+.9,'orange',50,'l')
    frame_(X-12,Y-24,824,690,f,'red',7); label(X+660,Y+48,'full',f+.2,'red',44)
    for i in range(8):
        x,y=990+(i%4)*212,300+(i//4)*270; card(x,y,186,210,f'card {i+1}',g+i*.16); 
        with al(ez(g+.3+i*.16)): grid(x+28,y+76,2,2,66,'blue',i+3)
    label(1405,850,'one model',w+.3,'yellow',54)
X3=(360,960,1560)
def model(x,y,w,h,n,t,c='blue',a=1,every=.12):
    g=h/n
    for i in range(n):
        with al(ez(t+i*every,.3)*a): box(x,y+i*g,w,g-12,P[c][0],P[c][1],3,10)
def s02(b):
    r,n,m,c,p,z=cue(0,'and each one'),cue(0,"That's called"),cue(1,'The whole model'),cue(2,'So the model'),cue(2,'and each card'),cue(2,"That's model"); w=z+1
    if G_()<b[2]-.05:
        for i in range(3):
            card(X3[i]-190,400,380,400,f'card {i+1}',.05+i*.15); model(X3[i]-140,480,280,300,4,cue(0,'Every card')+i*.3)
            page(X3[i]-70,215,140,150,r+i*.3,'in',4,i+1); arrow((X3[i],368),(X3[i],386),r+.3+i*.3,TX['in'],6)
            frame_(X3[i]-150,470,300,312,m+i*.25,'red',7)
        for i in range(3): [pulse([(X3[i],290),(X3[i],780)],r+1.2+j*2.4+i*.3,r+3.4+j*2.4+i*.3,TX['in'],15) for j in (0,1)]
        label(960,885,'data parallelism',n,'purple',54) if G_()<m-.1 else label(960,885,'the whole model, on every card',m,'red',52)
    else:
        # one large model, then its parts move into the cards
        q=ez(p,.9); model(800,250,320,560,4,b[2]-.3,a=1-ez(p,.5))
        for j in (0,1): line([(907+j*107,235),(907+j*107,810)],TX['yellow'],6,ez(c+.6+j*.3)*(1-ez(p,.3)),False,[16,12])
        for i in range(3):
            card(X3[i]-190,400,380,400,f'card {i+1}',p-.1+i*.15)
            with al(ez(p+.1)): model(lerp(X3[i],960+(i-1)*107,1-q)-50,480,100,300,4,-9)
        label(960,885,'model parallelism',z,'blue',54); pulse([(300,828),(1620,828)],w,w+1.3,TX['yellow'],15)
def s03(b):
    l,o,wa,m,s=cue(0,'is a stack'),cue(0,'so each card'),cue(1,'one card often'),cue(2,'Megatron cuts'),cue(2,'Now all cards')
    y0,h,g=262,112,140; k=ez(m+.2,.9); d=45*k; X,W_=500,920; pt=cue(2,'so each card')
    for i in range(4):
        with al(ez(.1+(3-i)*.45,.35)):
            y=y0+i*g+(9 if i>1 else -9)*(1-k)
            if k<=0: bx(X,y,W_,h,f'layer {4-i}','blue',44)
            else:
                for j in (0,1): box(X+(j*W_/2)+(d if j else -d),y,W_/2,h,P['blue'][0],BL,3,12)
                for j in (0,1): label(X+W_/4+(d if j else -d)+j*W_/2,y+h/2+14,'part',pt+(3-i)*.35+j*.7,INK,40)
    a=1-ez(m,.4)
    for i in (0,1):
        with al(ez(o+.4+i*.7)*a): box(X-45,y0-22+(1-i)*2*g+(9 if i==0 else -9)-(0),W_+90,2*g+8,None,TX['purple'],6,18); text(X+W_+75,y0+150+(1-i)*2*g,f'card {i+1}',46,TX['purple'],1)
    with al(a): label(X-75,y0+150,'waits',wa+.2,'red',50,'r'); 
    with al(a): pulse([(960,y0+4*g+20),(960,y0+2*g)],wa-.3,wa+1.5,TX['in'],18)
    for j in (0,1):
        with al(ez(m+1+j*.3)): xx=X+j*W_/2+(d if j else -d)-20; box(xx,y0-32,W_/2+40,4*g+26,None,TX['yellow'],6,18); text(xx+(-22 if j==0 else W_/2+62),y0+290,f'card {j+1}',46,TX['yellow'],1,an='r' if j==0 else 'l')
    for i in range(4): t=s+.6+i*.45; frame_(X-65,y0+(3-i)*g-10,W_+130,h+20,t,'green',6,t+.5)
# ---- the split MLP: two cards, one above the other. x of each part
WC=('grid','grid2'); CYS=(385,715); XX,XA,XC,XY,XB,XP=300,520,790,1000,1150,1395
def gelu(x,y,w,h,t):
    with al(ez(t)): box(x,y,w,h,P['curve'][0],P['curve'][1],3,12); k=(w-30)/20; curve([(x+15+i*k,y+h*.78-h*.075*math.log(1+2.718**((i-11)/1.7))) for i in range(21)],TX['curve'],-9,.1,6)
def band(k,t,x1=1560):
    with al(ez(t)): box(240,CYS[k]-140,x1-240,280,NEU,P['gray'][1],4,14); text(264,CYS[k]-92,f'card {k+1}',40,INK,1)
def inX(k,t):
    y=CYS[k]; arrow((205,550+(-20 if k==0 else 20)),(290,y+20),t,TX['in'],6)
    with al(ez(t+.3)): grid(XX,y-15,1,4,42,'in',3)
def src_(t):
    with al(ez(t)): grid(50+20,470,4,1,42,'in',3) if False else box(80,480,120,140,P['in'][0],P['in'][1],3,12); 
    label(140,565,'input',t,'in',40,w=110)
def head5(k,t=(-9,)*3):
    "input x half of the first grid -> curve -> half of the totals"
    y=CYS[k]; arrow((XX+176,y+5),(XA-10,y+5),t[0],MUT,5)
    with al(ez(t[0])): grid(XA,y-84,4,4,44,WC[k],5+k)
    arrow((XA+184,y+5),(XC-10,y+5),t[1],MUT,5); gelu(XC,y-55,150,120,t[1]); arrow((XC+158,y+5),(XY-10,y+5),t[2],MUT,5)
    with al(ez(t[2])): grid(XY,y-84,4,1,44,'green',4+k)
def tail6(k,t,p,a):
    y=CYS[k]; arrow((XY+50,y+5),(XB-10,y+5),t,MUT,5); q=ez(t+.1,.7)
    with al(q): grid(XB,y-84,4,4,44,WC[k],11+k)
    arrow((XB+184,y+5),(XP-10,y+5),p,MUT,5)
    with al(ez(p+.2)): grid(XP,y-84,4,1,44,'purple',21+k)
    arrow((XP+55,y+5),(1665,550+(-42 if k==0 else 42)),a+k*.15,TX['yellow'],7)
def plus(t,o):
    with al(ez(t)): dot(1700,550,46,P['yellow'][1]); text(1700,573,'+',68,BG,1,an='c')
    arrow((1752,550),(1780,550),o,TX['green'],6)
    with al(ez(o+.2)): grid(1790,466,4,1,44,'green',31)
    label(1700,440,'add up',t+.2,'yellow',42,w=230); label(1788,695,'whole',o+.3,'green',38,w=150); label(1788,742,'totals',o+.3,'green',38,w=150)
def s15(b):
    f,a1,a2,k0,tw2,sm,ev,z=.2,cue(0,'once after'),cue(0,'and once'),cue(1,'To learn'),cue(1,'That takes'),cue(2,'Small steps'),cue(2,'are simply'),cue(2,"That saves")
    A,M,W_=500,1090,330; C=(395,960,1545)
    label(110,382,'forward',.1,'green',46,'l'); label(110,652,'back',k0+.3,'orange',46,'l')
    for r,(y,t) in enumerate(((365,.2),(635,k0+.3))):
        for j,(x,n,c) in enumerate(((A,'attention','purple'),(M,'MLP','blue'))):
            tt=t+(.5*j if r==0 else .5*(1-j))
            for q in (0,1):
                with al(ez(tt)): box(x,y-100+q*105,W_,95,P[c][0],P[c][1],3,12); text(x+W_/2,y-100+q*105+61,n if r==0 else '',40,INK,1,an='c'); 
        L=[(C[0]+40,A-10),(A+W_+10,C[1]-44),(C[1]+44,M-10),(M+W_+10,C[2]-44)]
        for i,(p,q) in enumerate(L): 
            if r==0: arrow((p,y),(q,y),t+.3+i*.25,TX['green'],6)
            else: arrow((q,y),(p,y),t+.3+(3-i)*.25,TX['orange'],6)
    for x,y,t,c in ((C[1],365,a1+.3,'green'),(C[2],365,a2+.2,'green'),(C[1],635,tw2,'orange'),(C[0],635,tw2+.6,'orange')):
        with al(ez(t)): dot(x,y,42,P['yellow'][1]); text(x,y+22,'+',62,BG,1,an='c')
    label(1700,326,'card 1',.5,INK,40); label(1700,431,'card 2',.7,INK,40)
    label(C[1],230,'exchange',a1+.6,'yellow',40,w=250)
    with al(ez(sm)): box(500,790,920,110,NEU,LINE,3,12)
    label(110,860,'layer norm',sm,'pink',46,'l')
    for i in range(2): bx(530+i*440,805,420,80,f'done on card {i+1}','pink',38,None,ev+i*.4)
    pulse([(C[0],365),(C[2],365)],z,z+1.6,TX['yellow'],15)
CODE1=[('class f(torch.autograd.Function):',0),('  def forward(ctx, x):',1),('    return x',1),('  def backward(ctx, gradient):',2),('    all_reduce(gradient)',2),('    return gradient',2)]
def s16(b):
    f,fw,bk,ar_,g,gf,gb,z=cue(0,'called f'),cue(0,'On the way'),cue(1,'it adds up'),cue(1,"That's the all"),cue(2,'its mirror'),cue(2,'It adds up'),cue(2,'On the way back'),cue(2,'it only')
    with al(ez(.1)): box(90,235,900,500,CODE,LINE,3,14)
    T_=(.4,fw-.2,fw+.8,b[1],bk,bk+1)
    for i,(s,k) in enumerate(CODE1):
        y=310+i*72; on=ez(fw,.3)*(1-ez(b[1]-.1,.3)) if k==1 else ez(b[1],.3)*(1-ez(g-.2,.3)) if k==2 else 0
        with al(on): box(105,y-46,870,64,CODEHL,None,0,6)
        with al(ez(T_[i])): text(125,y,s,38,'#F3EFF6',False,True)
    def row_(y,n,t0,A,B,ta,tb):
        label(1110,y+90,n,t0,'yellow',90); 
        for q,(s,t,d) in enumerate(((A,ta,'forward'),(B,tb,'back'))):
            yy=y+q*120; c=('green','orange')[q]; p,q_=((1220,yy+45),(1300,yy+45))[::1 if q==0 else -1]; arrow(p,q_,t,TX[c],7); label(1260,yy+22,d,t,c,32,w=150) if False else None
            bx(1330,yy,490,96,s,'yellow' if s=='add up' else 'gray',46,None,t+.2)
    row_(270,'f',f,'pass on','add up',fw+.3,bk+.2); row_(560,'g',g,'add up','pass on',gf,gb)
    label(540,815,'all-reduce: add up over all cards',ar_,'yellow',46,w=900)
    label(1260,250,'forward',fw+.4,'green',32,w=170) ; label(1260,505,'back',bk+.4,'orange',32,w=170)
    pulse([(1300,435),(1220,435)],ar_+.2,ar_+1.4,TX['yellow'],15); frame_(1322,382,506,112,ar_,'yellow',6,b[2])
    pulse([(1220,605),(1820,605)],z,z+1.5,TX['yellow'],15)
def s17(b):
    m,e,ad,sp,ev,z=cue(0,'The more cards'),cue(0,'With eight'),cue(1,'Then the'),cue(1,'each one split'),cue(1,'Even then'),cue(1,'The copies also')
    V=(100,95,82,77,96,83,79,74); N=(1,2,4,8,64,128,256,512); y0,H=800,480
    line([(120,y0),(1810,y0)],MUT,4,ez(.05)); line([(120,y0-H),(1810,y0-H)],TX['yellow'],4,ez(.3),False,[14,12]); label(125,y0-H-22,'perfect speed',.4,'yellow',42,'l')
    for i,(v,n) in enumerate(zip(V,N)):
        g=i>3; x=140+i*200+(60 if g else 0); t=(.9,m,m+.8,m+1.6)[i] if not g else ad+1.4+(i-4)*.9; q=ez(t,.7); h=H*v/100*q; c='blue' if not g else 'green'
        with al(ez(t,.3)): box(x,y0-h,160,h,P[c][1],None,0,6)
        with al(ez(t+.4)): text(x+80,y0-h+52,f'{v}%',44,BG,1,an='c'); text(x+80,y0+46,str(n),40,INK,1,an='c')
    label(490,907,'cards on one model',m+.4,'blue',46); label(1370,907,'cards with 64 copies',ad+.8,'green',46); pulse([(1000,300),(1780,300)],ev+.6,ev+2.6,TX['green'],15)
    pulse([(300,300),(900,300)],m-1.4,m+.4,TX['blue'],15); pulse([(120,y0),(900,y0)],e+1,e+2.8,TX['blue'],15)
    frame_(730,y0-H*.77-12,180,H*.77+76,e,'yellow',6); frame_(1590,y0-H*.74-12,180,H*.74+76,ev,'yellow',6)
    pulse([(120,y0),(1810,y0)],z,z+2,TX['yellow'],16)
def s18(b):
    g,s,l,L_,p,z=cue(0,'guess the last'),cue(0,'The small'),cue(1,'A larger'),cue(1,'and the largest'),cue(1,'It also'),cue(1,'the best earlier')
    th=cue(0,'of three sizes'); te=cue(0,'In one test')
    with al(1-ez(te-.4,.3)):
        label(960,300,'GPT-2, three sizes',.2,INK,56)
        for i,(n,w) in enumerate((('355 million',180),('2.5 billion',330),('8.3 billion',560))): bx((240,520,1000)[i],760-w*.62,w+40 if i else 220,w*.62+20,n,'green' if i==2 else 'blue',44,None,th-1.6+i*.6)
        label(960,850,'parameters',th+.6,MUT,40)
    words(230,215,['She','put','the','milk','in','the'],te,'gray',190,84,every=.15,sz=44)
    pulse([(230,325),(1650,325)],13.4,15.6,TX['in'],14)
    recolor(230+6*204,215,220,84,'?','yellow','yellow',te+.9,te+.9,56); frame_(230+6*204-10,205,240,104,g,'yellow',6)
    B=[('small',45.18,'blue',s,'45%'),('larger',61.73,'blue',l,'62%'),('largest',66.51,'green',L_,'67%'),('best before',63.24,'gray',p,'63%')]
    hbars([('355 million',*B[0][1:]),('2.5 billion',*B[1][1:]),('8.3 billion',*B[2][1:]),B[3]],y=380,x=460,W=1050,h=88,gap=118,mx=70,size=44,vsize=52)
    label(432,352,'parameters',s,MUT,34,'r'); label(960,900,'last words guessed right',s+.4,INK,42); q=1050*63.24/70; line([(460+q,612),(460+q,822)],TX['yellow'],5,ez(p+.6),False,[14,12]); pulse([(460,834),(1510,834)],z,z+1.3,TX['yellow'],15)
def s19(b):
    d,sm,la,sh,st,no,z=cue(0,'reads a text'),cue(0,'The small one'),cue(0,'But with'),cue(1,'a shortcut'),cue(1,'It used to'),cue(1,'Now, it'),cue(2,'makes fewer'); up=cue(0,'the error suddenly'); w2=cue(2,'the larger model')
    if G_()<b[1]-.05 or G_()>b[2]-.05:
        if G_()<b[1]:
            words(420,205,['the','cat','drank','milk','today'],.1,'gray',205,76,every=.12,sz=42); arrow((430,315),(1490,315),d,TX['in'],6); arrow((1490,345),(430,345),d+.5,TX['in'],6)
        y0,y1=(830,420) if G_()<b[1] else (830,260); x0,x1=230,1560; fy=lambda v: lerp(y0,y1,math.log2(max(v,.9)/.9)/math.log2(8/.9))
        t0=sm-.9 if G_()<b[1] else b[2]-.3
        with al(ez(t0)): line([(x0,y1),(x0,y0),(x1,y0)],MUT,4); text(x0-20,y1+34,'error',42,INK,1,an='r') if False else text(110,y1+34,'error',40,INK,1); text((x0+x1)/2,y0+58,'time in training',40,INK,1,an='c')
        F=lambda k,e:[(lerp(x0,x1,i/80*e),fy(k+5.6*math.exp(-i/80*e*45)+.85*math.exp(-i/80*e*5))) for i in range(81)]
        past=G_()>b[2]-.1; curve(F(1.2,1),TX['yellow'],-9 if past else sm,2,8); Q=F(1.2,.445); xe=lerp(x0,x1,.445)
        with al(.45 if past else 1): curve([(p,q-10) for p,q in F(1.13,.445)],RD,-9 if past else la,1.1,8); curve([(xe,fy(1.27)),(xe,fy(7.3)),(lerp(x0,x1,.66),fy(7.3))],RD,-9 if past else up,.8,8)
        label(x1+20,fy(1.21)+0,'small',sm+1.4 if not past else -9,'yellow',44,'l',250); label(lerp(x0,x1,.66)+24,fy(7.3)+16,'larger',up+.5 if not past else -9,'red',44,'l')
        if past: curve(F(1.0,1),TX['blue'],w2,2.4,9); label(x1+20,fy(1.0)+22,'larger, fixed',w2+2,'blue',40,'l',250); pulse(F(1.0,1)[::8],z,z+1.8,TX['blue'],16)
        with al(ez(t0)): note('Curves redrawn by eye from Figure 7. The larger model has 752 million parameters, the small one 336 million.',y=918); return
    y=600; q=ez(no,1); X0=lerp(700,320,q)
    arrow((110,y),(420,y),b[1]-.2,MUT,7); label(200,y-34,'input',b[1]-.1,'in',46,w=200); bx(430,y-85,200,170,'layer norm','pink',46,None,b[1]+.1); arrow((640,y),(850,y),b[1]+.2,MUT,7); bx(860,y-110,400,220,'block','blue',60,None,b[1]+.2); arrow((1270,y),(1430,y),b[1]+.3,MUT,7)
    with al(ez(sh-.2)): dot(1480,y,46,P['yellow'][1]); text(1480,y+23,'+',68,BG,1,an='c')
    arrow((1532,y),(1810,y),sh,MUT,7)
    Q=[(X0,y),(X0,350),(1480,350),(1480,y-52)]; path(Q,sh,TX['yellow'],10); label(1080,325,'shortcut (residual connection)',sh+.4,'yellow',50); pulse(Q,sh+1,sh+2.8,TX['in'],18)
    with al(ez(sh)): dot(X0,y,16,TX['yellow'])
    label(740,800,'before: it starts here',st,'red',48) if G_()<no-.05 else label(480,800,'now: it starts here',no+.4,'green',48)
    if G_()<no-.05: arrow((700,755),(700,640),st+.1,TX['red'],7)
    else: arrow((320,755),(320,640),no+.8,TX['green'],7)
    pulse(Q,no+1.4,no+3.4,TX['in'],18)
def s20(b):
    f,cu,i_,bt,se=cue(0,'Above 16'),cue(1,'cutting both'),cue(1,'inside the'),cue(1,'and between'),cue(1,'over several')+.7
    if G_()<b[1]-.05:
        with al(ez(.1)): box(360,225,1200,560,NEU,GY,4,18); 
        label(960,860,'one server',.3,INK,50) if G_()<f else label(960,860,'over 16 billion parameters: full',f+.3,'red',50)
        for i in range(16): bx(400+(i%8)*142,280+(i//8)*240,126,200,str(i+1) if False else '', 'gray',40,None,.2+i*.06) if False else card(404+(i%8)*142,290+(i//8)*240,118,190,None,.2+i*.05)
        for i in range(16):
            h=150*ez(f-.6+i*.05,.8)*.98; box(416+(i%8)*142,290+(i//8)*240+178-h,94,h,mix(P['blue'][0],P['blue'][1],.6),None,0,8)
        frame_(345,210,1230,590,f+1,'red',7); pulse([(360,510),(1560,510)],1.6,4,TX['yellow'],16); pulse([(360,510),(1560,510)],f+2.4,f+4.4,TX['red'],16); return
    m=ez(se,.8); X=[lerp(560,130+k*595,m) for k in range(3)]
    for k in range(3):
        a=ez(b[1]-.2 if k==0 else se+.3*k)
        with al(1): 
            x=130+k*595
            with al(ez(se-.1+k*.35)): box(x-30,225,530,560,NEU,GY,4,18); text(x+235,860,f'server {k+1}',46,INK,1,an='c')
    for i in range(6):   # six layers; first one stack in the middle, then two layers in each server
        k=i//2; yy=lerp(255+i*88,300+(i%2)*230,m); x=lerp(725,130+k*595,m); h=lerp(72,190,m)
        for j in range(4):
            g=10*ez(i_+.1,.5)
            with al(ez(b[1]-.2+i*.08)): box(x+j*117.5+g/2,yy,117.5-g,h,mix(P['blue'][0],P['blue'][1],.35),BL,2,6)
    for j in range(1,4): line([(725+j*117.5,240),(725+j*117.5,785)],TX['yellow'],6,ez(i_)*(1-m),False,[14,12])
    for j in (1,2): line([(700,255+j*176-8),(1220,255+j*176-8)],TX['orange'],7,ez(bt+j*.2)*(1-m),False,[14,12])
    with al(1-m): label(680,530,'inside',i_+.2,'yellow',48,'r'); label(1240,440,'between',bt+.2,'orange',48,'l')
# ---- the whole model, and a small copy of it in the header: which part is this slide about?
SPOT={'s04':('attention','MLP'),**{k:('MLP',) for k in ('s05','s06','s07','s08','s09','s09b')},**{k:('attention',) for k in ('s10','s11','s12')},'s13':('embedding',),'s14':('output',),'s15':('attention','MLP'),'s16':('attention','MLP')}
def mini(lit):
    y,h=108,52
    def b(x,w,n): on=n in lit; k=P[{'embedding':'in','output':'in','attention':'purple','MLP':'blue'}[n]] if on else (BG,LINE); box(x,y,w,h,k[0],k[1],3 if on else 2,8); text(x+w/2,y+34,n,22,INK if on else MUT,1 if on else False,an='c')
    b(956,128,'embedding'); line([(1086,134),(1102,134)],MUT,3); box(1104,98,218,72,None,MUT,2,10); b(1112,120,'attention'); b(1240,74,'MLP'); line([(1324,134),(1340,134)],MUT,3); b(1342,86,'output')
_frame=kit.frame
def frame2(sid,*a):
    _frame(sid,*a)
    if sid in SPOT: mini(SPOT[sid])
kit.frame=frame2
def s01b(b):
    wi,ot,gu,em,ve,la,ou,sc,ins,at,ml,ln_,ad,pa,pe,pt,pm,sp=cue(0,'Words go in'),cue(0,'At the other'),cue(0,'guesses the'),cue(1,'the embedding'),cue(1,'into a vector'),cue(1,'go through many'),cue(1,'the output layer'),cue(1,'gives a score'),cue(2,'Inside each'),cue(2,'attention,'),cue(2,'and then the'),cue(2,'a layer norm'),cue(2,'the input is'),cue(3,'Most of'),cue(3,'in the embedding'),cue(3,'in attention'),cue(3,'in the MLP'),cue(3,'These are')
    y,h=235,130; m=y+h/2
    with al(ez(.1)): box(325,y-30,1290,h+60,None,GY,3,18)
    with al(ez(.2)*(1-ez(em-.3,.3))): text(970,m+18,'transformer',56,INK,1,an='c')
    for i,w in enumerate(('the','cat','drank')): bx(90,y-18+i*58,160,50,w,'in',34,None,wi+i*.25)
    arrow((258,m),(318,m),wi+.8,TX['in'],6); arrow((1622,m),(1668,m),ot+.2,TX['in'],6); bx(1676,m-45,154,90,'milk','yellow',42,None,gu)
    bx(350,y,220,h,'embedding','in',36,None,em); 
    for i,x in enumerate((640,810,1110)): bx(x,y,150,h,('layer 1','layer 2','last layer')[i],'blue',34,None,la+i*.35)
    label(1035,m+14,'…',la+.6,INK,60,w=100); bx(1340,y,250,h,'output layer','in',36,None,ou)
    for p,q,t in ((575,632,la),(1265,1332,ou)): arrow((p,m),(q,m),t,MUT,5)
    pulse([(350,y+h+18),(570,y+h+18)],em+1,em+3,TX['in'],14); pulse([(640,y+h+18),(1260,y+h+18)],la+1.4,la+3.6,TX['blue'],14)
    pulse([(170,m),(460,m),(1465,m),(1750,m)],sc+.3,sc+3,TX['in'],14)
    # one layer, opened up
    with al(ez(ins,.4)): 
        line([(810,y+h+4),(90,488)],BL,3); line([(960,y+h+4),(1830,488)],BL,3); box(90,488,1740,400,NEU,BL,3,18); text(125,545,'one layer',42,TX['blue'],1)
    Y=725
    with al(ez(ins+.4)): line([(130,Y),(1790,Y)],MUT,5,1,True)
    def blk(x,w,n,cc,t): 
        with al(ez(t)): box(x,Y-65,w,130,BG,None,0,12)
        bx(x,Y-65,w,130,n,cc,44,None,t)
    blk(470,290,'attention','purple',at); blk(1230,290,'MLP','blue',ml); blk(260,150,'layer norm','pink',ln_); blk(1020,150,'layer norm','pink',ln_+.4)
    for k,(x0,x1) in enumerate(((210,840),(970,1600))):
        t=ad+k*.5; path([(x0,Y),(x0,Y-110),(x1,Y-110),(x1,Y-36)],t,TX['yellow'],6)
        with al(ez(t+.4)): dot(x1,Y,32,P['yellow'][1]); text(x1,Y+17,'+',48,BG,1,an='c')
        pulse([(x0,Y),(x0,Y-110),(x1,Y-110),(x1,Y-36)],t+1.2,t+2.8,TX['yellow'],13)
    frame_(338,y-12,244,h+24,pe,'yellow',7); frame_(458,Y-77,314,154,pt,'yellow',7); frame_(1218,Y-77,314,154,pm,'yellow',7)
    pulse([(130,Y+100),(1790,Y+100)],sp,sp+2,TX['yellow'],14)
# ---- the parts of a transformer: words, neurons, heads, vocabulary. cyan weights = card 1, orange weights = card 2
WORDS=('the','cat','drank','milk')
def tile(x,y,u,c,i,j,s=5,g=6): box(x,y,u-g,u-g,mix(P[c][0],P[c][1],shade(i,j,s)*.8),None,0,min(8,u/6))
def num(x,y,u,v,c,sz=None):
    box(x,y,u-6,u-6,P[c][0],P[c][1],3,8); text(x+u/2-3,y+u/2+(sz or u*.5)*.34,str(v).replace('-','−'),sz or u*.5,INK,1,an='c')
def cut_h(x0,x1,y,t,a=1): 
    with al(a): line([(x0,y),(x1,y)],TX['yellow'],7,ez(t),False,[16,12])
def cut_v(x,y0,y1,t,a=1):
    with al(a): line([(x,y0),(x,y1)],TX['yellow'],7,ez(t),False,[16,12])
def frame_card(x,y,w,h,k,t):
    with al(ez(t)): box(x,y,w,h,NEU,TX[WC[k]],4,16); text(x+30,y+52,f'card {k+1}',42,TX[WC[k]],1)
def s04(b):
    w,v,la,at,co,ml,al_,wm,a4,m2,np,cu=cue(0,'the cat drank'),cue(0,'as its vector'),cue(1,'A layer has'),cue(1,'attention,'),cue(1,'a word collects'),cue(2,'the MLP'),cue(2,'each word'),cue(3,'work with weight'),cue(3,'Attention has'),cue(3,'and the MLP'),cue(4,'Nearly all'),cue(4,'So to cut')
    XS=(250,500,750,1000)
    for i,x in enumerate(XS):
        bx(x-105,205,210,80,WORDS[i],'in',46,None,.1+i*.3)
        with al(ez(v+i*.25)): grid(x-84,305,1,4,42,'in',20+i)
    label(1170,342,'one vector for each word',v+.6,'in',42,'l',640)
    with al(ez(1.6,.4)): box(90,385,1740,510,None,GY,4,20)
    pulse([(140,370),(1110,370)],2.4,4.4,TX['in'],14)
    for y,n,c,t in ((410,'attention','purple',at),(660,'MLP','blue',ml)):
        with al(ez(t)): box(120,y,1050,215,P[c][0],P[c][1],3,14); text(1145,y+48,n,42,TX[c],1,an='r')
    for r,y in enumerate((410,660)):
        t=(at,ml)[r]
        for i,x in enumerate(XS):
            with al(ez(t+.3)): dot(x,y+80,13,TX['in']); dot(x,y+180,13,TX['in'])
            if r==0: line([(x,y+93),(XS[3],y+167)],TX['purple'],7 if i==2 else 4,ez(co+i*.35))
            else: line([(x,y+93),(x,y+167)],TX['blue'],6,ez(al_+i*.35)); pulse([(x,y+80),(x,y+180)],al_+1.4+i*.2,al_+2.6+i*.2,TX['in'],11)
    for i in range(3): pulse([(XS[i],490),(XS[3],590)],co+1.8+i*.3,co+3.2+i*.3,TX['in'],11)
    for i,n in enumerate(('query','key','value','output')):
        x=1215+i*148
        with al(ez(a4+i*.35)): grid(x,440,4,4,32,'grid',30+i); text(x+62,612,n,34,TX['grid'],1,an='c')
    for i,n in enumerate(('A','B')):
        x=1363+i*148
        with al(ez(m2+i*.4)): grid(x,690,4,4,32,'grid',40+i); text(x+62,862,n,38,TX['grid'],1,an='c')
    label(1505,790,'weight matrices',wm+.2,'grid',46,w=560) if G_()<a4-.1 else None
    for i in range(6):
        x,y=(1215+i*148,440) if i<4 else (1363+(i-4)*148,690); cut_v(x+62,y-14,y+140,cu+i*.2)
        frame_(x-9,y-9,144,144,np+i*.18,'yellow',4,np+.7+i*.18)
VEC=(1,2,1,2); NW=(1,1,2,-2); J=2   # one word's vector, the weights of neuron 3
def neuron_top(x,y,u,n,t,first=1,c=lambda j:'grid',every=.08,r=.34):
    for j in range(n):
        with al(ez(t+j*every)): dot(x+j*u+u/2-3,y,u*r,P[c(j)][1]); text(x+j*u+u/2-3,y+u*.15,str(first+j),u*.42,BG,1,an='c')
def s05(b):
    ml,vm,A_,co,ne,on,mu,ad,cv,an_=cue(0,'Here, it works'),cue(0,'The vector of'),cue(0,'the first weight'),cue(1,'Every column'),cue(1,'one neuron'),cue(1,'one for each'),cue(2,'multiplies'),cue(2,'and adds'),cue(2,'Then the sum'),cue(2,'What comes')
    x0,y0,u=430,345,98; D=1-.72*ez(ne+.2)
    label(230,335,'milk',.1,'in',50,w=200); pulse([(430,890),(1210,890)],1.6,3.8,TX['blue'],14)
    for i in range(4):
        with al(ez(vm+i*.12)): num(182,y0+i*u+4,u-4,VEC[i],'in')
        for j in range(8):
            with al(ez(A_+(i+j)*.07)*(D if j!=J else 1)): tile(x0+j*u,y0+i*u,u,'grid',i,j)
        with al(ez(on+i*.3)): num(x0+J*u,y0+i*u,u,NW[i],'grid')
        with al(ez(on+i*.3)*(1-ez(mu,.3))): line([(285,y0+i*u+46),(x0+J*u-10,y0+i*u+46)],TX['in'],4)
        t=mu+.1+i*.45; pulse([(230,y0+i*u+46),(x0+J*u+46,y0+i*u+46)],t,t+.9,TX['in'],14)
    label(x0+4*u,y0+4*u+58,'weight matrix A',A_+.3,'grid',46)
    pulse([(x0+J*u+46,y0),(x0+J*u+46,y0+4*u)],on+1.9,on+3.6,TX['yellow'],14)
    neuron_top(x0,295,u,8,ne); label(x0+4*u,232,'neurons',ne+.5,'grid',42)
    frame_(x0+J*u-10,240,u+14,4*u+112,co,'yellow',6)
    x=1450
    arrow((x0+J*u+46,y0+4*u+75),(x0+J*u+46,835),ad-.2,TX['yellow'],6) if False else None
    label(x-20,300,'sum',ad,'green',42,'r'); 
    with al(ez(ad+.4)): num(x,240,110,1,'green')
    label(x+130,308,'1 + 2 + 2 − 4',mu+.6,MUT,38,'l',330)
    arrow((x+52,358),(x+52,410),cv,MUT,6); gelu(x-55,420,215,170,cv+.1); label(x+185,518,'GeLU',cv+.3,'curve',46,'l')
    arrow((x+52,602),(x+52,655),an_-.2,MUT,6)
    with al(ez(an_)): box(x-40,665,185,115,P['green'][0],P['green'][1],3,12); text(x+52,742,'0.8',56,INK,1,an='c')
    pulse([(x+52,300),(x+52,740)],an_+1.4,an_+3.2,TX['green'],14)
    label(x+52,835,'the neuron’s answer',an_+.4,'green',42,w=600)
    with al(ez(vm+.5)): note('The numbers and sizes are an example. A real model has far more neurons.',y=915)
def s06(b):
    r,h,p,th,mi,ne,ea,wr,st,ad=cue(0,'between the rows'),cue(0,'each card holds'),cue(1,'So each card'),cue(1,"it's three"),cue(1,'and minus'),cue(2,'The curve needs'),cue(2,'If each card'),cue(2,'the neuron'),cue(3,'So the cards'),cue(3,'First, they')
    q=ez(r+.5,.8); u=80; x0=230; Y=lambda i:lerp(318,250,q)+i*u+(lerp(0,130,q) if i>1 else 0); D=.35
    for i in range(4):
        with al(ez(.05)): num(100,Y(i)+3,u-4,VEC[i],'in')
        for j in range(8):
            with al(ez(.1)*(D if j!=J else 1)): tile(x0+j*u,Y(i),u,'grid' if i<2 or q<.5 else 'grid2',i,j)
        num(x0+J*u,Y(i),u,NW[i],'grid' if i<2 or q<.5 else 'grid2')
    with al(1-q): neuron_top(x0,280,u,8,-9)
    label(140,232,'milk',.1,'in',44,w=180); cut_h(80,890,lerp(318+2*u-4,250+2*u+62,q),r-.2)
    for k in (0,1): frame_(x0+J*u-9,Y(2*k)-9,u+12,2*u+12,h+k*.3,'yellow',6); label(x0+8*u+5,Y(2*k)+2*u+38,f'card {k+1}',r+1.2+k*.2,WC[k],42,'r')
    label(550,870,'every neuron is cut in half',h+.8,'red',48,w=900) if G_()<ne-.05 else None
    for k,(v,g,t) in enumerate(((3,'3.0',th),(-2,'0.0',mi))):
        y=Y(2*k)+u-60; arrow((880,y+55),(935,y+55),t-.2,MUT,6)
        with al(ez(t)): num(950,y,116,v,'purple')
        arrow((1072,y+55),(1124,y+55),ea+k*.3,MUT,6); gelu(1137,y-18,170,146,ea+.1+k*.3); arrow((1319,y+55),(1371,y+55),ea+.5+k*.3,MUT,6)
        with al(ez(ea+.7+k*.3)): num(1385,y,116,g,'purple',46)
    label(1000,232,'part of the sum',p+.3,'purple',38,w=380); label(1222,232,'GeLU',ne,'curve',40,w=200)
    y1=Y(0)+u; y2=Y(2)+u
    with al(ez(wr)): text(1545,(y1+y2)/2-10,'together 3.0',42,TX['red'],1); text(1545,(y1+y2)/2+42,'wrong',42,TX['red'],1)
    with al(ez(ne+.3)): 
        text(110,870,'whole sum: 3 − 2 = 1',44,TX['green'],1)
    arrow((610,856),(690,856),ne+.8,MUT,6); label(790,870,'GeLU',ne+.9,'curve',44,w=200); arrow((880,856),(960,856),ne+1.1,MUT,6); label(980,870,'0.8, the right answer',ne+1.3,'green',44,'l')
    line([(1005,y1+68),(1005,y2-68)],TX['yellow'],8,ez(ad)); label(1033,(y1+y2)/2+14,'exchange',ad+.3,'yellow',42,'l',250)
    for i in range(3): pulse([(1005,y1+60),(1005,y2-60)],ad+.6+i*1.1,ad+1.5+i*1.1,TX['yellow'],15)
    for k,yy in enumerate((y1,y2)): pulse([(1005,yy),(1440,yy),(1540,(y1+y2)/2)],wr+1.6+k*.3,wr+4+k*.3,TX['red'],14)
    pulse([(300,890),(1300,890)],wr+4.4,wr+6.6,TX['green'],14)
    with al(ez(th)): note('Rounded: GeLU of −2 is slightly below zero.',y=920)
def s07(b):
    c,wh,c1,c2,bo,ea,su,ge,no,cp=cue(0,'between the columns'),cue(0,'Now every'),cue(0,'Card one'),cue(0,'and card two'),cue(1,'Both cards'),cue(1,'So each neuron'),cue(2,'adds up'),cue(2,'and puts them'),cue(2,"It doesn't"),cue(2,'This is called')
    q=ez(c1-.3,.9); u=84; X=lambda j:lerp(624+j*u,(330 if j<4 else 1230-4*u)+j*u,q); Yt=lerp(350,340,q)
    for k in (0,1): frame_card(90+k*900,200,840,655,k,(c1,c2)[k]-.1)
    cut_v(624+4*u-3,290,350+4*u+10,c-.2,1-q)
    for j in range(8):
        k=j//4; cc='grid' if k==0 or q<.4 else 'grid2'
        for i in range(4):
            with al(ez(.05)): tile(X(j),Yt+i*u,u,cc,i,j)
        with al(ez(.05)): dot(X(j)+u/2-3,Yt-42,30,P[cc][1]); text(X(j)+u/2-3,Yt-28,str(j+1),38,BG,1,an='c')
        frame_(X(j)-7,Yt-80,u+8,4*u+88,wh+(j)*.13,'yellow',5,min(wh+.4+j*.13,c1-.35))
    label(960,Yt+4*u+62,'weight matrix A',.2,'grid',46) if G_()<c1-.35 else None
    for k in (0,1):
        x=180+k*900; label(x+40,322,'milk',bo+k*.4,'in',42,w=130)
        for i in range(4):
            with al(ez(bo+.1+k*.4+i*.1)): num(x,340+i*u,u,VEC[i],'in')
            pulse([(x+40,340+i*u+42),(X(4*k+3)+40,340+i*u+42)],ea+i*.25,ea+1.5+i*.25,TX['in'],12)
        with al(ez(ge+k*.2)): x1=X(4*k); box(x1,688,4*u-6,58,P['curve'][0],P['curve'][1],3,10); text(x1+2*u-3,730,'GeLU',38,TX['curve'],1,an='c')
        for j in range(4):
            with al(ez(ge+.5+j*.15+k*.2)): tile(X(4*k+j),758,u,'green',k,j,50)
            pulse([(X(4*k+j)+40,345),(X(4*k+j)+40,670)],su+j*.15,su+1.1+j*.15,TX['green'],12)
        label(X(4*k)-20,812,'answers',ge+.8+k*.2,'green',38,'r',190)
    label(960,868,'',0) if False else None
    label(960,908,'column parallel: no exchange needed',cp,'yellow',44)
def Bpic(names,t,ts,lab,cu,x0=330,u=62,n=8,tq=0,c0='green'):
    "answers on the left, the second matrix with one row for each name, the word's vector below. cu: when it's cut"
    q=ez(cu+.3,.8); Y=lambda i:lerp(232,205,q)+i*u+(lerp(0,56,q) if i>=n//2 else 0)
    for i in range(n):
        k=int(i>=n//2); cc='grid' if k==0 or q<.4 else 'grid2'
        with al(ez(t+i*.07)): tile(x0,Y(i),u,'green',k,i%4,50)
        with al(ez(ts+i*.07)):
            for j in range(6): tile(x0+130+j*u,Y(i),u,cc,i,j,11)
    return Y,q
def s08(b):
    an_,ve,B_,ro,sa,cu,ke,al_=.1,cue(0,'one vector for'),cue(0,'the second weight'),cue(1,'every row'),cue(1,'The row says'),cue(2,'So B is'),cue(2,'Each card keeps'),cue(2,'and their answers')
    x0,u=520,62; Y,q=Bpic(8,an_,B_,None,cu,x0,u)
    for i in range(8):
        cc='grid' if i<4 or q<.4 else 'grid2'
        with al(ez(.1+i*.07)): dot(x0-48,Y(i)+28,25,P[cc][1]); text(x0-48,Y(i)+40,str(i+1),32,BG,1,an='c')
        frame_(x0+124,Y(i)-6,6*u+6,u+5,ro+i*.22,'yellow',5,ro+.45+i*.22)
        pulse([(x0+30,Y(i)+28),(x0+130+6*u,Y(i)+28)],al_+i*.12,al_+1.5+i*.12,TX['green'],11)
    label(x0-118,Y(0)+40,'neurons',.3,'grid',40,'r',300); label(x0+28,Y(7)+u+44,'answers',.4,'green',36,w=190) if q<.05 else None
    # one row and what it adds
    yb=845
    label(x0+110,yb+42,'milk',ve,'in',46,'r')
    for j in range(6):
        with al(ez(ve+j*.08)): tile(x0+130+j*u,yb,u,'in',3,j,23)
        arrow((x0+130+j*u+28,Y(7)+u+8),(x0+130+j*u+28,yb-6),sa+.4+j*.1,TX['in'],4)
        pulse([(x0+130+j*u+28,Y(2)+28),(x0+130+j*u+28,yb+28)],sa+.6,sa+2,TX['yellow'],11)
    frame_(x0-84,Y(2)-7,226+6*u,u+7,sa,'yellow',6,cu-.2)
    with al(1-ez(cu-.2,.3)):
        label(1080,Y(3)+110,'weight matrix B',B_+.3,'grid',46,'l'); label(1080,Y(2)+44,'what neuron 3 adds',sa+.3,'yellow',44,'l')
    cut_h(x0-90,1080,Y(3)+u+25,cu-.1)
    for k in (0,1):
        t=ke+k*.4; frame_(x0-100,Y(4*k)-12,250+6*u,4*u+18,t,WC[k],5); label(1100,Y(4*k)+100,f'card {k+1}',t,WC[k],46,'l'); label(1100,Y(4*k)+158,f'neurons {4*k+1} to {4*k+4}: weights and answers',t+.3,INK,38,'l',730)
V1=(2,0,1,3); V2=(1,2,-1,1)
def s09(b):
    v,on,ad,nu,bo,ar_=.1,cue(0,'But it only'),cue(1,'So the cards'),cue(1,'number by'),cue(1,'and both'),cue(1,'This exchange')
    u=130; x0=700
    for k,V in enumerate((V1,V2)):
        y=235+k*175; label(330,y+76,f'card {k+1}',.1+k*.3,WC[k],48,w=250)
        for j in range(4):
            with al(ez(.3+k*.4+j*.12)): num(x0+j*u,y,u,V[j],'purple')
        label(x0+4*u+50,y+58,'milk, but only from',.8+k*.3 if False else on+k*.5,'purple',40,'l'); label(x0+4*u+50,y+106,f'neurons {4*k+1} to {4*k+4}',on+.2+k*.5,'purple',40,'l')
    with al(ez(ad)): dot(620,390,40,P['yellow'][1]); text(620,411,'+',60,BG,1,an='c')
    line([(x0-120,565),(x0+4*u+20,565)],TX['yellow'],6,ez(ad+.3))
    for j in range(4):
        t=nu+j*.35; frame_(x0+j*u-10,224,u+14,317,t,'yellow',5,t+.4)
        with al(ez(t+.2)): num(x0+j*u,595,u,V1[j]+V2[j],'in')
    label(x0-40,676,'milk',nu+.4,'in',50,'r')
    for k in (0,1):
        t=bo+k*.4; path([(x0+k*4*u-(20 if k==0 else -14)-(172 if k==0 else 0),660),((330,1530)[k],660),((330,1530)[k],770)],t,TX['yellow'],6)
        bx((330,1530)[k]-190,785,380,100,f'card {k+1}: the whole vector',WC[k],36,None,t+.4)
    label(930,850,'all-reduce',ar_,'yellow',60)
def s09b(b):
    g,ea,A_,ge,B_,on,af=cue(0,'The vector of'),cue(0,'Each card uses'),cue(0,'their weights'),cue(0,'then GeLU'),cue(0,'then their'),cue(1,'the cards talk'),cue(1,'both have')
    with al(ez(.1)): box(80,480,120,140,P['in'][0],P['in'][1],3,12)
    label(140,565,'milk',.1,'in',44,w=110)
    for k in (0,1):
        band(k,.2+k*.2); inX(k,g+k*.2); head5(k,(A_+k*.2,ge-.1+k*.2,ge+.5+k*.2)); tail6(k,B_+k*.2,B_+.9+k*.2,on-.2)
        y=CYS[k]; label(XA+88,y-100,f'A: neurons {4*k+1}–{4*k+4}',A_+.2+k*.2,WC[k],32,w=290); label(XC+75,y+108,'GeLU',ge+.2+k*.2,'curve',36,w=170); label(XB+88,y-100,'B: same neurons',B_+.2+k*.2,WC[k],32,w=270)
        pulse([(205,550),(XX,y+20),(XP,y+5),(1700,550)],af+.2,af+2.4,TX['in'],15)
    with al(ez(on)): dot(1700,550,46,P['yellow'][1]); text(1700,573,'+',68,BG,1,an='c')
    label(1700,440,'all-reduce',on+.2,'yellow',40,w=230); arrow((1752,550),(1780,550),af-.2,TX['green'],6)
    with al(ez(af)): grid(1790,466,4,1,44,'in',31)
    label(1788,695,'milk',af+.2,'in',42,w=150)
    pulse([(205,550),(XX,CYS[0]+20)],g+1.6,g+3.4,TX['in'],14); pulse([(205,550),(XX,CYS[1]+20)],g+1.8,g+3.6,TX['in'],14); label(860,905,'one exchange for the whole block',on+.4,'yellow',46)
KX=(230,530,830,1130); MATCH=(.12,.35,1,.3)
def s10(b):
    lo,q_,k_,v_,cp,be,mo,sd,he,ow=.2,cue(0,'It has a query'),cue(0,'Every word has a key'),cue(0,'and a value'),cue(1,'is compared'),cue(1,'The better'),cue(1,'Here,'),cue(2,'A transformer'),cue(2,'Each of these'),cue(2,'its own weights')
    for i,x in enumerate(KX):
        bx(x-125,205,250,84,WORDS[i],'in',48,None,.1+i*.15); bx(x-125,520,250,84,'key','purple',42,None,k_+i*.2); bx(x-125,700,250,84,'value','green',42,None,v_+i*.2)
        m=MATCH[i]; line([(1130,424),(x,512)],TX['yellow'],3+11*m*ez(be,.6),ez(cp+i*.3))
        arrow((x,612),(x,692),be+.2+i*.15,TX['green'],3+9*m); pulse([(1130,424),(x,512)],cp+.8+i*.3,cp+1.9+i*.3,TX['yellow'],12)
    bx(1005,340,250,84,'query','yellow',44,None,q_); label(985,395,'what milk is looking for',q_+.4,'yellow',38,'r') if G_()<cp-.1 else None
    frame_(KX[2]-137,508,274,288,mo,'yellow',6)
    path([(KX[2],796),(KX[2],850),(1130,850)],mo+.4,TX['green'],9); label(1150,866,'milk takes mostly “drank”',mo+.7,'green',42,'l',680) if G_()<sd else label(1150,866,'milk',-9,'in',46,'l')
    for h in range(4):
        with al(ez(sd+.3+h*.35)): box(1360,205+h*152,470,136,P['purple'][0],P['purple'][1],3,12)
        label(1382,205+h*152+84,f'head {h+1}',he-.2+h*.25,INK,42,'l',170)
        for j,n in enumerate('QKV'):
            with al(ez(ow+.2+h*.2+j*.1)): grid(1565+j*88,218+h*152,4,3,20,'grid',60+h*3+j,3); text(1565+j*88+29,218+h*152+112,n,28,TX['grid'],1,an='c')
def s11(b):
    si,m1,m2,m3,ev,cu,ri,c1,c2,ea,no=cue(0,'sit side'),cue(0,'one for the queries'),cue(0,'one for the keys'),cue(0,'and one for the values'),cue(0,'Every head'),cue(1,'Megatron cuts'),cue(1,'right between'),cue(1,'So card one'),cue(1,'and card two'),cue(2,'Each card compares'),cue(2,'It never')
    u=58; q=ez(ri+.2,.8)
    pulse([(100,560),(560,560)],si,si+2,TX['grid'],14); pulse([(100,300),(560,300)],si+2.2,si+4.2,TX['grid'],14)
    for m,(n,t) in enumerate((('Q: queries',.3),('K: keys',m2),('V: values',m3))):
        x0=(100,713,1326)[m]; xj=lambda j:x0+j*u+(18 if j>3 else -8)*q
        label(x0+4*u,225,n,t,'grid',44,w=500); 
        for j in range(8):
            cc='grid' if j<4 or q<.4 else 'grid2'
            for i in range(4):
                with al(ez(min(t,.1 if m==0 else t)+(i+j)*.04)): tile(xj(j),310+i*u,u,cc,i,j,70+m)
        for h in range(4):
            with al(ez(ev+h*.35)): x=xj(2*h); cc='grid' if h<2 or q<.4 else 'grid2'; line([(x+4,296),(x+2*u-10,296)],TX[cc],6); text(x+u-3,282,f'head {h+1}',29,TX[cc],1,an='c')
        cut_v(x0+4*u+(2 if q else -3),252,560,cu+m*.25)
    for k,t in ((0,c1),(1,c2)):
        x=90+k*890; frame_card(x,600,850,300,k,t)
        for h in (0,1):
            X=x+185+h*330; box_t=t+.3+h*.35
            with al(ez(box_t)): box(X,625,310,250,P['purple'][0],P['purple'][1],3,12); text(X+155,672,f'head {2*k+h+1}',40,INK,1,an='c')
            for i in range(4):
                xx=X+42+i*75; ta=ea+.2+h*.3+k*.2
                with al(ez(ta)): dot(xx,730,11,TX['in']); dot(X+267,835,13,TX['in'])
                line([(xx,740),(X+267,826)],TX['yellow'],2+7*random.Random(k*10+h*4+i).random(),ez(ta+.4+i*.2))
        pulse([(x+185,888),(x+825,888)],no+.4,no+2.2,TX['green'],12)
def s12(b):
    he,on,ou,ro,cu,ke,ar_,bo=.1,cue(0,'One more'),cue(0,'turns them'),cue(1,'Its rows'),cue(1,"So it's cut"),cue(1,'and each card'),cue(2,'one all-reduce'),cue(2,'And both')
    x0,u=350,68; Y,q=Bpic(8,.1,on,None,cu,x0,u)
    for h in range(4):
        cc='grid' if h<2 or q<.4 else 'grid2'; label(x0-28,Y(2*h)+u+12,f'head {h+1}',.1+h*.25,cc,42,'r',240); frame_(x0-8,Y(2*h)-8,142+6*u,2*u+9,ro+h*.35,'yellow',5,ro+.7+h*.35)
    [pulse([(x0+31,Y(i)+31),(x0+130+6*u,Y(i)+31)],ou+.3+i*.35,ou+2+i*.35,TX['green'],12) for i in range(8)]; label(x0+130+3*u,Y(7)+u+48,'output layer',on+.4,'grid',44,w=460); label(x0+31,Y(7)+u+48,'results',.4,'green',34,w=170)
    cut_h(x0-20,x0+150+6*u,Y(3)+u+24,cu-.1); xr=x0+150+6*u
    for k in (0,1):
        yy=Y(4*k)+2*u; label(1150,yy-72,f'card {k+1}',ke+k*.3,WC[k],42,w=230); arrow((xr+4,yy),(1040,yy),ke+.2+k*.3,MUT,6)
        for j in range(6):
            with al(ez(ke+.6+k*.3+j*.05)): tile(1055+j*34,yy-20,40,'purple',k,j,80,8)
        arrow((1270,yy),(1415,lerp(yy,510,.75)),ar_+k*.2,TX['yellow'],7)
    with al(ez(ar_+.2)): dot(1470,500,52,P['yellow'][1]); text(1470,526,'+',76,BG,1,an='c')
    label(1490,392,'all-reduce',ar_+.4,'yellow',44,w=320); arrow((1530,500),(1585,500),bo,TX['in'],7)
    label(1712,455,'milk',bo+.1,'in',50); pulse([(1100,Y(0)+2*u),(1470,500),(1800,500)],bo+1.4,bo+3.4,TX['in'],14); pulse([(1100,Y(4)+2*u),(1470,500),(1800,500)],bo+1.4,bo+3.4,TX['in'],14)
    for j in range(6):
        with al(ez(bo+.2+j*.06)): tile(1600+j*37,480,43,'in',3,j,23,8)
    label(1705,585,'on both cards',bo+.6,'in',36,w=280)
VOC=('the','bread','milk','cat','window','drank')
def s13(b):
    em,ev,fi,cu,ha,so,ar_,be=cue(0,'the embedding'),cue(0,'It has a vector'),cue(0,'about fifty'),cue(1,'Megatron cuts'),cue(1,'Each card'),cue(3,'But the vector'),cue(3,'One all-reduce'),cue(3,'before the first'); tx,bo_,al_=cue(2,'The text itself'),cue(2,'Both cards'),cue(2,'with all of')
    q=ez(ha-.2,.9)
    for k in (0,1): frame_card(90+k*900,192,840,408,k,ha)
    for i,w in enumerate(VOC):
        k=i//3; x=lerp(560,(265,1165)[k],q); y=lerp(225+i*92,268+(i%3)*106 if False else 276+(i%3)*106,q); cc='grid' if k==0 or q<.4 else 'grid2'
        bx(x,y,230,82,w,'in',44,None,.1+i*.15)
        for j in range(6):
            with al(ez(ev+i*.12+j*.04)): tile(x+255+j*66,y+8,68,cc,i,j,90)
    with al(1-ez(ha-.3,.3)): 
        label(530,300,'embedding table',em,'grid',44,'r',430); label(530,360,'one vector',ev+.4,INK,38,'r',430); label(530,410,'for each word',ev+.4,INK,38,'r',430)
        label(960,850,'… about 50,000 words and pieces of words',fi,INK,44); cut_h(520,1230,225+3*92-6,cu); [pulse([(540,230),(540,775)],ev+1.6+j*2.6,ev+3.8+j*2.6,TX['grid'],14) for j in (0,1)]
    for k in (0,1): label(904+k*900,244,"half of the model's vocabulary",ha+.7+k*.3,WC[k],36,'r',600)
    with al(1-ez(so-.5,.4)):
        label(530,772,'the text:',tx,INK,44,'r',300)
        for i,w in enumerate(WORDS): bx(560+i*210,720,196,80,w,'in',44,None,tx+.2+i*.15)
        for k in (0,1): arrow(((760,1180)[k],712),((560,1380)[k],612),bo_+k*.25,TX['in'],7)
        label(960,870,'not cut: both cards work on all of its words',bo_+.8,'in',44)
        pulse([(560,812),(1386,812)],al_,al_+1.8,TX['in'],13)
    with al(1): frame_(254,276+2*106-10,670,102,so,'yellow',6)
    [pulse([(120+k*900,582),(900+k*900,582)],ha+1.6+k*.4,ha+3.8+k*.4,TX[WC[k]],13) for k in (0,1)]
    path([(570,582),(570,650),(960,650),(960,668)],ar_,TX['yellow'],7)
    with al(ez(ar_+.4)): dot(960,712,42,P['yellow'][1]); text(960,734,'+',62,BG,1,an='c')
    line([(1410,604),(1410,712),(1004,712)],TX['yellow'],5,ez(ar_+.2),False,[12,12]); label(1435,665,'nothing for milk here',ar_+.6,MUT,36,'l',400)
    label(890,735,'all-reduce',ar_+.7,'yellow',42,'r',300)
    for k in (0,1): arrow((960+(k*2-1)*40,745),((520,1400)[k]+(0 if k else 0),805),be-.3+k*.2,TX['in'],6); bx((300,1180)[k],815,440,90,f'first layer on card {k+1}',WC[k],38,None,be+k*.2)
SC=((.2,.6,.95),(.12,.3,.15))
def s14(b):
    gu,sa,ev,ea,sn,hu,lo,wo,on=cue(0,'has to guess'),cue(0,'the same table'),cue(0,'Every word'),cue(0,'and each card'),cue(1,'The cards could'),cue(1,'a huge'),cue(2,'only needs the loss'),cue(2,'So the cards'),cue(2,'only single')
    for i,w in enumerate(('the','cat','drank')): bx(540+i*210,200,196,80,w,'in',44,None,.1+i*.15)
    bx(1170,200,196,80,'?','yellow',54,None,gu)
    for k in (0,1):
        x=90+k*1120; frame_card(x,325,620,400,k,sa+k*.3)
        for i in range(3):
            y=395+i*106; w=VOC[3*k+i]; label(x+200,y+58,w,sa+.3+k*.3+i*.15,'in',44,'r',180); t=(ev if k==0 else ea)+i*.25
            with al(ez(t)): box(x+225,y+10,max(8,340*SC[k][i]*ez(t,.7)),62,P[WC[k]][1],None,0,8)
    a=1-ez(lo-.2,.4)
    with al(a):
        for r in range(5): arrow((725,430+r*56),(1195,430+r*56),sn+.3+r*.15,TX['red'],7)
        label(960,800,'all scores, for every word in the text: a huge amount',hu,'red',46)
        for r in range(5): [pulse([(725,430+r*56),(1195,430+r*56)],sn+1+j*1.3+r*.1,sn+2.2+j*1.3+r*.1,TX['red'],13) for j in range(3)]
    label(960,410,'loss:',lo,'yellow',46,w=440); label(960,460,'how wrong the guess was',lo+.4,'yellow',36,w=450)
    line([(725,560),(1195,560)],TX['yellow'],7,ez(wo)); 
    with al(ez(on)): num(905,506,110,'0.4','yellow',46)
    label(960,800,'only a few numbers for each word',on+.4,'yellow',46)
    pulse([(725,560),(890,560)],on+.6,on+1.6,TX['yellow'],14); pulse([(1195,560),(1030,560)],on+.6,on+1.6,TX['yellow'],14)
    with al(ez(ev)): text(90,905,'Scores and loss are an example.',25,MUT)
def s21(b): short([('whole neurons on each card','grid',.2),('whole attention heads on each card','purple',cue(0,'whole attention')),('a part of the vocabulary on each card','in',cue(0,'and its own')),('add up once in each block','yellow',cue(1,'In each block')),('many cards, one large model','green',cue(1,'Together'))]); pulse([(230,900),(1690,900)],cue(0,'So it can'),cue(0,'So it can')+2.2,TX['yellow'],14)
MOVE={'s01': [(110, 897, 1430, 0, 1, 2.0),(110, 897, 1430, 0, 1, 7.2),(110, 897, 1430, 0, 1, 10.4)], 's03': [(500, 253, 920, 112, 0, 2.1),(435, 850, 1050, 0, 0, 9)], 's15': [(110, 905, 1651, 0, 2, 1.4)], 's16': [(90, 757, 1730, 0, 0, 8.5)]}
moves(globals(),MOVE)
