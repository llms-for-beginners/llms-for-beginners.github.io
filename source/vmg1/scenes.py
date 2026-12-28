import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
import random
# paper colors: tan = input, cyan = grids that multiply, pink = the curve, green = whole results and f/g, purple = a part of a total, yellow = look here and what the cards exchange; bars: blue = one split model, green = split and copied
color('in','#3A3220','#D8C27A','#E9D79C'); color('grid','#12363A','#3FC8D0','#7FE3E8'); color('curve','#3F2530','#E58FA3','#F5B5C2')
kit.FIGPRE='Paper: '
CH=['1 Problem','2 Two ways','3 The split','3 The code','5.1 Scaling','5.2 GPT-2','5.3 BERT','6 Limits']
kit.SEC={0:'#DDE1E8',1:TX['purple'],2:BL,3:TX['yellow'],4:TX['green'],5:TX['orange'],6:TX['pink'],7:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Too big for one card'),'s02':(1,'Section 2.3','Two ways to share the work'),'s03':(1,'Section 2.3','Between layers, or inside them?'),'s04':(2,'The idea','Which way to cut?'),'s05':(2,'Section 3','The first grid'),'s06':(2,'Section 3','The second grid'),'s07':(2,'Section 3','Split attention'),'s08':(2,'Section 3','When do the cards talk?'),'s09':(3,'Section 3','The exchange in code'),'s10':(4,'Section 5.1','Does it stay fast?'),'s11':(5,'Section 5.2','Bigger was better'),'s12':(6,'Section 5.3','A small fix for BERT'),'s13':(7,'Section 6','What’s left to solve'),'s14':(7,'In short','What to remember')}
FIG={'s05':'Figure 3a','s06':'Figure 3a','s07':'Figure 3b','s08':'Figure 4','s09':'Code 1','s10':'Figure 5','s11':'Table 3','s12':'Figure 7'}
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
    h,p,l,e,f,g=cue(0,'The card has'),cue(0,'a huge set'),cue(1,'Larger models'),cue(1,'because it keeps'),cue(2,'the card is'),cue(2,'needs eight'); w=cue(2,'But how')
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
    r,n,m,c,p,z=cue(0,'and each one'),cue(0,"That's called"),cue(1,'The whole model'),cue(2,'So the model'),cue(2,'and each card'),cue(2,"That's model"); w=cue(2,'But where')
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
        label(960,885,'model parallelism',z,'blue',54); pulse([(300,850),(1620,850)],w,w+1.3,TX['yellow'],15)
def s03(b):
    l,o,wa,m,s,z=cue(0,'is a stack'),cue(0,'One way'),cue(1,'one card often'),cue(2,'Megatron cuts'),cue(2,'Now all cards'),cue(2,'How do you')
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
    frame_(X-65,y0+3*g-10,W_+130,h+20,z,'yellow',7)
MON=('Jan','Feb','Mar','Apr'); FOOD=(3,4,2,5); BUS=(2,1,3,2)
def cells(x,y,V,c,t,w=150,h=100,every=0,sz=56):
    for i,v in enumerate(V): bx(x+i*(w+12),y,w,h,str(v),c,sz,None,t+i*every)
def s04(b):
    co,to,tw_=cue(0,'Every column'),cue(0,'you want the'),cue(0,'Two people'); fo,bu=cue(0,'on food'),cue(0,'on the bus'); r,pa,st=cue(1,'between the rows'),cue(1,'each one only'),cue(1,'So they have'); c,wh,no,z=cue(2,'between the columns'),cue(2,'each one gets'),cue(2,'Nobody'),cue(2,"The same")
    X=640
    def head(x,t,k=range(4),y=240): [label(x+75+j*162,y,MON[i],t+j*.15,INK,40) for j,i in enumerate(k)]
    if G_()<b[1]-.05:
        with al(ez(.1)): box(400,185,940,560,NEU,LINE,4,16)
        [label(X+75+j*162,250,MON[j],co+.2+j*.35,INK,40) for j in range(4)]; label(X-24,350,'food',fo,INK,42,'r'); label(X-24,470,'bus',bu,INK,42,'r')
        with al(ez(.4)): cells(X,285,FOOD,'grid',fo+.1,every=.3); 
        cells(X,405,BUS,'grid',bu+.1,every=.3); line([(X-150,528),(X+650,528)],MUT,4,ez(to-.2)); label(X-24,630,'total',to,'green',42,'r')
        for j in range(4):
            with al(ez(to+.4+j*.4)): box(X+j*162,560,150,100,P['green'][0],P['green'][1],3,12)
        for i in range(4): frame_(X-6+i*162,275,162,240,co+.3+i*.4,'yellow',5,co+.8+i*.4)
        person(230,800,48,tw_,'purple'); person(1690,800,48,tw_+.3,'orange'); pulse([(280,790),(560,680)],tw_+1.2,tw_+3,TX['purple'],15); pulse([(1640,790),(1290,680)],tw_+1.2,tw_+3,TX['orange'],15); pulse([(X,680),(X+640,680)],tw_+3.4,tw_+5.4,TX['green'],15); return
    if G_()<b[2]-.05:
        q=ez(r,.8)
        for k,(n,V,c_) in enumerate((('food',FOOD,'purple'),('bus',BUS,'orange'))):
            y=(lerp(285,270,q),lerp(405,720,q))[k]; person(lerp((230,1690)[k],230,q),lerp(800,(315,765)[k],q),48,-9,c_); label(X-24,y+65,n,-9,INK,42,'r'); cells(X,y,V,'grid',-9)
            label(X+680,y+65,'only a part',pa+k*.5,'red',48,'l'); arrow((X+318,(395,695)[k]),(X+318,(452,640)[k]),st+k*.2,TX['yellow'],7)
        head(X,-9,y=235) if q<.02 else head(X,-9,y=235)
        line([(X-150,395),(X+650,395)],TX['yellow'],6,ez(r-.5)*(1-q),False,[16,12])
        cells(X,495,[a+c_ for a,c_ in zip(FOOD,BUS)],'green',st+.6,every=.2); label(X-24,560,'add up',st+.3,'yellow',44,'r'); return
    q=ez(c,.8)
    for k in (0,1):
        x=(lerp(X,330,q),lerp(X+324,1270,q))[k]; person(lerp(230,(150,1770)[k],q),lerp((315,765)[k],430,q),48,-9,('purple','orange')[k])
        head(x,-9,(2*k,2*k+1),y=265); cells(x,300,FOOD[2*k:2*k+2],'grid',-9); cells(x,420,BUS[2*k:2*k+2],'grid',-9)
        line([(x-10,545),(x+320,545)],MUT,4,ez(wh+k*.3)); cells(x,570,[a+c_ for a,c_ in zip(FOOD,BUS)][2*k:2*k+2],'green',wh+.3+k*.6,every=.25); label(x+156,740,'whole totals',wh+1+k*.6,'green',50)
    label(960,480,'no talking',no,'yellow',52); line([(960,250),(960,420)],TX['yellow'],6,ez(c-.4),False,[16,12]); 
    frame_(300,185,360,600,z,'yellow',5); frame_(1240,185,360,600,z+.2,'yellow',5)
# ---- the split MLP: two cards, one above the other. x of each part
CYS=(385,715); XX,XA,XC,XY,XB,XP=300,520,790,1000,1150,1395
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
    with al(ez(t[0])): grid(XA,y-84,4,4,44,'grid',5+k)
    arrow((XA+184,y+5),(XC-10,y+5),t[1],MUT,5); gelu(XC,y-55,150,120,t[1]); arrow((XC+158,y+5),(XY-10,y+5),t[2],MUT,5)
    with al(ez(t[2])): grid(XY,y-84,4,1,44,'green',4+k)
def tail6(k,t,p,a):
    y=CYS[k]; arrow((XY+50,y+5),(XB-10,y+5),t,MUT,5); q=ez(t+.1,.7)
    with al(q): grid(XB,y-84,4,4,44,'grid',11+k)
    arrow((XB+184,y+5),(XP-10,y+5),p,MUT,5)
    with al(ez(p+.2)): grid(XP,y-84,4,1,44,'purple',21+k)
    arrow((XP+55,y+5),(1665,550+(-42 if k==0 else 42)),a+k*.15,TX['yellow'],7)
def plus(t,o):
    with al(ez(t)): dot(1700,550,46,P['yellow'][1]); text(1700,573,'+',68,BG,1,an='c')
    arrow((1752,550),(1780,550),o,TX['green'],6)
    with al(ez(o+.2)): grid(1790,466,4,1,44,'green',31)
    label(1700,440,'add up',t+.2,'yellow',42,w=230); label(1788,695,'whole',o+.3,'green',38,w=150); label(1788,742,'totals',o+.3,'green',38,w=150)
def s05(b):
    g,cv,g2,lk,wt,cu,ap,z=cue(0,'multiplies its'),cue(0,'Then comes'),cue(0,'and then a'),cue(1,'is like adding'),cue(1,'And the curve'),cue(1,'So the first'),cue(2,'applies the'),cue(2,'But what')
    if G_()<cu-.05:
        y=550; src_(.1); [bx(600+j*370,215,350,100,n_,c_,46,None,cue(0,'A layer has')+j*.5) for j,(n_,c_) in enumerate((('attention','purple'),('MLP','blue')))]; frame_(960,205,370,120,cue(0,'One of them')+.2,'yellow',6); arrow((215,y),(330,y),g,MUT,6)
        with al(ez(g)): grid(350,y-140,4,8,70,'grid',5)
        arrow((925,y),(985,y),cv,MUT,6); gelu(1000,y-80,230,160,cv); arrow((1245,y),(1350,y),g2,MUT,6)
        with al(ez(g2)): grid(1375,y-140,8,4,35,'grid',11)
        arrow((1530,y),(1640,y),g2+.8,MUT,6); 
        with al(ez(g2+1)): grid(1665,y-70,4,1,35,'green',31)
        label(630,780,'first grid',g+.3,'grid',44); label(1115,700,'curve',cv+.2,'curve',44); label(1445,780,'second grid',g2+.3,'grid',44)
        for j in range(8): frame_(347+j*70,y-147,71,286,lk+j*.22,'yellow',5,lk+.35+j*.22)
        frame_(985,y-95,260,190,wt+.2,'yellow',6); line([(627,y-165),(627,y+160)],TX['yellow'],7,ez(cu-.9),False,[16,12]); return
    src_(-9)
    for k in (0,1): band(k,cu-.05); inX(k,cu+.2+k*.2); head5(k,(cu+.6+k*.4,ap-.2+k*.3,ap+.5+k*.3))
    label(XA+88,210,'cut between columns',cu+.6,'grid',38,w=420) if False else None
    label(1080,CYS[0]-104,'half of the totals',ap+.8,'green',40,'l'); label(1080,CYS[1]-104,'half of the totals',ap+1.1,'green',40,'l')
    label(860,905,'first grid: cut between the columns',cu+.7,'grid',46)
    for k in (0,1):
        with al(ez(z+k*.2)): box(XB-4,CYS[k]-84,182,180,None,TX['grid'],4,12,[12,10])
        label(XB+87,CYS[k]+28,'?',z+k*.2,'grid',70)
def s06(b):
    r,e,h,p,a,o,z=cue(0,'between the rows'),cue(0,'Each row'),cue(0,'So each card'),cue(1,'each card gets'),cue(1,'they add up'),cue(1,"That's the only"),cue(1,"The other")
    src_(-9)
    for k in (0,1):
        band(k,-9); inX(k,-9); head5(k); tail6(k,r-.3+k*.5,p+k*.3,a); y=CYS[k]
        for i in range(4): t=e+.2+(4*k+i)*.22; frame_(XY-6,y-90+i*44,51,51,t,'yellow',5,t+.3); frame_(XB-6,y-90+i*44,183,51,t,'yellow',5,t+.3)
        frame_(XY-10,y-94,XB+190-XY,192,h+k*.2,'green',5,p-.3); label(XP+20,y-104,'a part',p+.4+k*.3,'purple',38,w=190)
        pulse([(XP+55,y+5),(1700,550),(1810,550)],o,o+1.8,TX['yellow'],15); pulse([(205,550),(XX,y+20),(XP,y+5),(1700,550)],z,z+2,TX['in'],15)
    label(860,905,'second grid: cut between the rows',r,'grid',46); plus(a+.3,a+1)
def heads(k,t,every=.4):
    for i in (0,1): x=500+i*235; bx(x,CYS[k]-75,215,160,f'head {2*k+i+1}','purple',42,None,t+(2*k+i)*every)
def s07(b):
    w,h,t,g,p,z=cue(0,"and each word"),cue(0,"It's already"),cue(0,'So each card'),cue(1,'one last'),cue(1,'and the parts'),cue(1,'So how much')
    src_(-9)
    for k in (0,1):
        band(k,-9); inX(k,.1); y=CYS[k]; arrow((XX+172,y+5),(490,y+5),h,MUT,5); heads(k,h+.2); arrow((955,y+5),(XY-10,y+5),t+.8,MUT,5); frame_(490,y-90,470,190,t+k*.4,'yellow',5,t+1.6+k*.4)
        with al(ez(t+1+k*.2)): grid(XY,y-84,4,1,44,'green',14+k)
        tail6(k,g+k*.4,p-.2+k*.2,p+.4)
        label(XP+20,y-104,'a part',p+.1+k*.2,'purple',38,w=190); pulse([(XP+55,y+5),(1700,550),(1810,550)],z,z+1.8,TX['yellow'],15)
    label(860,905,'attention',w-.6,'purple',52) if G_()<g-.1 else label(860,905,'last grid: cut between the rows',g+.2,'grid',46); plus(p+.7,p+1.3)
def s08(b):
    f,a1,a2,k0,tw2,sm,ev,z=.2,cue(0,'once after'),cue(0,'and once'),cue(1,'To learn'),cue(1,'That takes'),cue(2,'And small'),cue(2,'are simply'),cue(2,"The authors")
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
    label(110,860,'small steps',sm,'pink',46,'l')
    for i in range(2): bx(530+i*440,805,420,80,f'done on card {i+1}','pink',38,None,ev+i*.4)
    pulse([(C[0],365),(C[2],365)],z,z+1.6,TX['yellow'],15)
CODE1=[('class f(torch.autograd.Function):',0),('  def forward(ctx, x):',1),('    return x',1),('  def backward(ctx, gradient):',2),('    all_reduce(gradient)',2),('    return gradient',2)]
def s09(b):
    f,fw,bk,ar_,g,gf,gb,z=cue(0,'called f'),cue(0,'On the way'),cue(1,'it adds up'),cue(1,"That's called"),cue(2,'its mirror'),cue(2,'It adds up'),cue(2,'and passes'),cue(2,"But these")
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
def s10(b):
    m,e,ad,sp,ev,z=cue(0,'The more cards'),cue(0,'With eight'),cue(1,'Then the'),cue(1,'each one split'),cue(1,'Even then'),cue(2,'So now')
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
def s11(b):
    g,s,l,L_,p,z=cue(0,'guess the last'),cue(0,'The small'),cue(1,'A larger'),cue(1,'and the largest'),cue(1,'It also'),cue(1,"But larger")
    words(230,215,['She','put','the','milk','in','the'],.1,'gray',190,84,every=.15,sz=44)
    recolor(230+6*204,215,220,84,'?','yellow','yellow',.9,.9,56); frame_(230+6*204-10,205,240,104,g,'yellow',6)
    B=[('small',45.18,'blue',s,'45%'),('larger',61.73,'blue',l,'62%'),('largest',66.51,'green',L_,'67%'),('best before',63.24,'gray',p,'63%')]
    hbars([('355 million',*B[0][1:]),('2.5 billion',*B[1][1:]),('8.3 billion',*B[2][1:]),B[3]],y=380,x=460,W=1050,h=88,gap=118,mx=70,size=44,vsize=52)
    label(432,352,'parameters',s,MUT,34,'r'); label(960,900,'last words guessed right',s+.4,INK,42); q=1050*63.24/70; line([(460+q,612),(460+q,822)],TX['yellow'],5,ez(p+.6),False,[14,12]); pulse([(460,834),(1510,834)],z,z+1.3,TX['yellow'],15)
def s12(b):
    d,sm,la,sh,st,no,z=cue(0,'reads a text'),cue(0,'The small one'),cue(0,'But with'),cue(1,'a shortcut'),cue(1,'It used to'),cue(1,'Now, it'),cue(2,'So how'); up=cue(0,'the error suddenly'); w2=cue(2,'the larger model')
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
    arrow((110,y),(420,y),b[1]-.2,MUT,7); label(200,y-34,'input',b[1]-.1,'in',46,w=200); bx(430,y-85,200,170,'keep steady','pink',46,None,b[1]+.1); arrow((640,y),(850,y),b[1]+.2,MUT,7); bx(860,y-110,400,220,'block','blue',60,None,b[1]+.2); arrow((1270,y),(1430,y),b[1]+.3,MUT,7)
    with al(ez(sh-.2)): dot(1480,y,46,P['yellow'][1]); text(1480,y+23,'+',68,BG,1,an='c')
    arrow((1532,y),(1810,y),sh,MUT,7)
    Q=[(X0,y),(X0,350),(1480,350),(1480,y-52)]; path(Q,sh,TX['yellow'],10); label(1080,325,'shortcut',sh+.4,'yellow',50); pulse(Q,sh+1,sh+2.8,TX['in'],18)
    with al(ez(sh)): dot(X0,y,16,TX['yellow'])
    label(740,800,'before: it starts here',st,'red',48) if G_()<no-.05 else label(480,800,'now: it starts here',no+.4,'green',48)
    if G_()<no-.05: arrow((700,755),(700,640),st+.1,TX['red'],7)
    else: arrow((320,755),(320,640),no+.8,TX['green'],7)
    pulse(Q,no+1.4,no+3.4,TX['in'],18)
def s13(b):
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
def s14(b): short([('first grid: between the columns','grid',.2),('second grid: between the rows','grid',cue(0,'and the second')),('add up once in each block','yellow',cue(0,'Then the')),('many cards, one large model','green',cue(0,'So together'))])
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s01': [(110, 897, 1430, 0, 1, 2.0)], 's03': [(500, 253, 920, 112, 0, 2.1)], 's06': [(90, 877, 1470, 0, 0, 7.4)], 's08': [(110, 905, 1651, 0, 2, 1.4)], 's09': [(90, 757, 1730, 0, 0, 8.5)], 's14': [(230, 860, 1460, 0, 0, 10.5)]}
moves(globals(),MOVE)
