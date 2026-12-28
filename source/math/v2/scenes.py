import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one picture all the way through: a cake and its judges. blue = input, orange = judges and weights, green = score, red = below zero, yellow = the curve
META={'s00':(-1,'','Title'),'s01':(0,'The idea','One cake, two judges'),'s02':(1,'Weights and bias','How a judge gets to a score'),'s03':(1,'A layer','Judges side by side'),'s04':(2,'Two layers','Why scores are not enough'),'s05':(2,'The curve','ReLU: cut off below zero'),'s06':(2,'The curve','Corners add up to a bend'),'s07':(3,'Section 3.3','The small network in the Transformer'),'s08':(4,'In short','What to remember')}
FIG={'s07':'Drawn from Equation 2'}
CH=['The idea','The rule','A closer look','In the paper','In short']
YS=(400,690); XI,XJ=500,1000
def cake(x,y,k,t):
    "a cake with cream and candles, about 260*k wide"
    with al(ez(t)):
        box(x-150*k,y+92*k,300*k,16*k,P['gray'][1],None,0,8*k)
        box(x-125*k,y-10*k,250*k,102*k,P['in'][0],P['in'][1],4,12*k); box(x-125*k,y+36*k,250*k,14*k,P['in'][1],None,0,2)
        box(x-125*k,y-46*k,250*k,46*k,TX['in'],None,0,16*k)
        for i in range(5): box(x-112*k+i*50*k,y-20*k,24*k,(34+(i%2)*16)*k,TX['in'],None,0,11*k); box(x-85*k+i*40*k-3*k,y-92*k,8*k,46*k,P['p'][1],None,0,3); dot(x-85*k+i*40*k+1*k,y-102*k,8*k,TX['yellow'])
def ring(x,y,r,c,lw=4):
    if kit.G.probe or kit.G.alpha<=.003: return
    k=kit.ctx; k.new_path(); k.arc(x,y,r,0,7); kit.src(c); k.set_line_width(lw); k.stroke()
def inputs(t,tn):
    for i,(n,v) in enumerate((('sweet',3),('crunchy',1))):
        with al(ez(t[i])): dot(XI,YS[i],52,P['in'][0]); ring(XI,YS[i],52,P['in'][1])
        label(XI,YS[i]-70,n,t[i],'in',40); label(XI,YS[i]+20,str(v),tn[i],INK,58)
def judge(i,t): person(XJ,YS[i],42,t,'w'); label(XJ,YS[i]-92,f'judge {i+1}',t,'w',36)
W_=((2,1),(-1,2)); B_=(1,-1); PR=((6,1),(-3,2)); S0=(7,-1); S1=(8,-2)
mn=lambda v:str(v).replace('-','−')
def lines_in(i,t):
    for k in (0,1): line([(XI+56,YS[k]),(XJ-82,YS[i])],P['w'][1],5,ez(t+k*.2,.6))
def wpos(i,k): return lerp(XI+56,XJ-82,.7),lerp(YS[k],YS[i],.7)
def weights(i,t):
    for k in (0,1): x,y=wpos(i,k); bx(x-42,y-31,84,62,mn(W_[i][k]),'w',42,None,t[k])
def base(t=-1): cake(230,560,1,t); arrow((375,520),(438,440),t,MUT,5); arrow((375,600),(438,665),t,MUT,5)
def s00(b): T(b,['A layer, and its curve:','the parts of every network'],2,'How a network learns','1706.03762','cs231n.github.io/neural-networks-1'); cake(1530,690,1.1,-1); line([(1250,430),(1500,430),(1760,230)],TX['yellow'],12)
def s01(b):
    sw,cr=cue(0,'how sweet'),cue(0,'and how crunchy'); cake(230,560,1,.1)
    inputs((sw,cr),(sw+.4,cr+.4)); arrow((375,520),(438,440),sw,MUT,5); arrow((375,600),(438,665),cr,MUT,5)
    j=cue(1,'Two judges'); a,o,s=cue(1,'One loves'),cue(1,'The other one'),cue(1,'So the same')
    for i in (0,1):
        lines_in(i,j+.6+i*.3); judge(i,j+i*.3); label(1110,YS[i]+16,('loves sweet','loves crunch')[i],(a,o)[i],'w',44,'l')
        arrow((1420,YS[i]),(1590,YS[i]),s+.2+i*.5,INK,5); bx(1610,YS[i]-60,170,120,('high','low')[i],('out','err')[i],52,None,s+.4+i*.5)
        q=cue(2,'But how'); [pulse([(XI+56,YS[k]),(XJ-60,YS[i])],q+i*.2,q+2+i*.2,TX['yellow'],15) for k in (0,1)]
SX=(1130,1290,1450)
def sumrow(i,tp,ts,tb):
    y=YS[i]; d=160*(1-ez(tb-.4,.6))   # the sum stands next to the equals sign and makes room for the bias
    for k in (0,1): bx(SX[k]+d,y-48,100,96,mn(PR[i][k]),'gray',48,None,tp[k])
    label(SX[0]+130+d,y+18,'+',tp[1],INK,48); label(SX[1]+130,y+18,'+',tb,INK,48)
    bx(SX[2],y-48,100,96,mn(B_[i]),'yellow',48,None,tb); label(1585,y+18,'=',ts,INK,48)
def s02(b):
    g=G_(); base(); inputs((-1,-1),(-1,-1))
    w0,w1,co,m,a=cue(0,'a weight for sweet'),cue(0,'and one for'),cue(0,'A weight says'),cue(0,'Multiply each'),cue(0,'and add'); n,d=cue(1,'so that weight'),cue(1,'The score drops'); k_,s,bi=cue(2,'A kind one'),cue(2,'a strict one'),cue(2,'This fixed')
    for i in (0,1): lines_in(i,-1); judge(i,-1)
    weights(0,(w0,w1)); weights(1,(n,n+.6)); label(790,872,'weights',co,'w',46)
    for i,(t0,t1,t2,t3) in enumerate(((m+.3,m+1.1,a+.2,k_),(n+1,n+1.4,d,s))):
        sumrow(i,(t0,t1),t2,t3+.2); q=t3+.8; v=S0[i] if g<q else S1[i]
        bx(1620,YS[i]-60,170,120,mn(v),'out' if v>=0 else 'err',66,None,t2+.2 if g<q else q)
    [pulse([(XI+56,YS[k]),(XJ-60,YS[0])],m+k*.4,m+1.2+k*.4,TX['in'],15) for k in (0,1)]
    [pulse([(XI+56,YS[k]),(XJ-60,YS[1]),(SX[k]+210,YS[1]+70),(1690,YS[1]+75)],d+.9+k*.4,d+3.4+k*.4,TX['err'],15) for k in (0,1)]
    pulse([(1340,YS[0]+72),(1705,YS[0]+76)],a+1.3,a+3,TX['out'],15)
    label(1500,860,'bias',bi,'yellow',60)
    with al(ez(cue(3,'And what'))): box(715,248,385,548,None,INK,5,20,[16,12])
XS=1190
def s03(b):
    g=G_(); L,I,A,N,T_=cue(0,'a layer'),cue(0,'The cake is'),cue(0,'and every judge'),cue(0,'nobody picks'),cue(0,'It learns'); t=cue(1,'Now add'); o=cue(1,'It only sees'); q=cue(1,"That should")
    base(); inputs((-1,-1),(-1,-1))
    for i in (0,1): lines_in(i,-1); judge(i,-1); weights(i,(-1,-1))
    if N<g<b[1]:   # the weights are turned like knobs until they are right
        for i in (0,1):
            for k in (0,1): x,y=wpos(i,k); e=T_+1.8; j=(i*2+k)*1.7; f=lerp(.5+.45*math.sin((min(g,e)-N)*3+j),(W_[i][k]+2)/5,ez(e-.4,.8)); box(x-42,y+34,84,12,P['w'][0],P['w'][1],2,5); box(x-42+72*f,y+28,14,24,TX['w'],None,0,4)
    for i in (0,1): arrow((1102,YS[i]),(XS-10,YS[i]),.3,INK,5); bx(XS,YS[i]-50,130,100,mn(S1[i]),('out','err')[i],54,None,.4)
    with al(ez(L)): box(725,248,370,552,None,INK,4,20,[14,10])
    label(902,862,'layer 1',L+.2,INK,50); label(XI,862,'input',I,'in',50)
    pulse([(XI+56,YS[0]),(XJ-60,YS[1])],A,A+1.5,TX['in'],15); pulse([(XI+56,YS[1]),(XJ-60,YS[0])],A+.2,A+1.7,TX['in'],15)
    if g<b[1]-.05: label(1590,560,'learned in training',T_,'yellow',44,w=440); return
    for i in (0,1): line([(XS+140,YS[i]),(1420,545)],P['w'][1],5,ez(t+.9+i*.2,.6))
    person(1500,545,42,t+.3,'w'); arrow((1590,545),(1655,545),t+1.6,INK,5); bx(1665,490,155,110,'score','out',42,None,t+1.8)
    with al(ez(t+.3)): box(1405,430,190,245,None,INK,4,20,[14,10])
    label(1500,862,'layer 2',t+.6,INK,50); [pulse([(XS+130,YS[i]),(1450,545)],o+i*.2,o+1.8+i*.2,TX['out'],15) for i in (0,1)]
    pulse([(230,560),(XI,YS[0]),(XJ,YS[0]),(XS+60,YS[0]),(1500,545),(1740,545)],q,q+2.4,TX['yellow'],18)
CY,CHH=200,104; YC=CY+CHH/2
def chain(mid=None,merge=0,t=-1):
    "input, layer 1, (curve), layer 2, score in one row at the top"
    x1,x2=lerp(560,790,merge),lerp(1060,790,merge)
    bx(150,CY,230,CHH,'input','in',44,None,t); line([(390,YC),(x1-10,YC)],INK,5,ez(t),True); line([(x2+290,YC),(1540,YC)],INK,5,ez(t),True); bx(1550,CY,220,CHH,'score','out',44,None,t)
    if merge<.98:
        if merge<.02: line([(x1+290,YC),(x2-10,YC)],INK,5,ez(t),True)
        bx(x2,CY,280,CHH,'layer 2','w',44,None,t); bx(x1,CY,280,CHH,'layer 1','w',44,None,t)
    else: bx(790,CY,280,CHH,'one layer','w',44,None,-1)
    if mid is not None and ez(mid)>0: bx(868,CY-8,164,CHH+16,'ReLU','yellow',44,None,mid)
def sugar(x0,y0,x1,y1,t): F=chart(x0,y0,x1,y1,'','',t); label((x0+x1)/2,y0+52,'sugar',t,'in',42); label(x0-22,(y0+y1)/2,'score',t,'out',42,'r'); return F
wish=lambda x:.88*math.sin(math.pi*x)
def dashed(F,t,d=1.4):
    n=40; q=ez(t,d)*n
    for i in range(0,n,2):
        if q>i: line([F(i/n,wish(i/n)),F((i+1)/n,wish((i+1)/n))],TX['out'],7)
def s04(b):
    g=G_(); m,r=cue(0,'So you can melt'),cue(0,'and the result')
    if g<b[1]-.05:
        chain(merge=ez(m,1.6),t=.1); M=cue(0,'multiply and add')
        with al(1-ez(m,.4)): label(700,CY+165,'multiply, add',M,'w',40,w=400); label(1200,CY+165,'multiply, add',M+.5,'w',40,w=400)
        label(930,CY+165,'multiply, add',m+1.6,'w',40)
        for i in range(2): e=r+i*.8; pulse([(390,YC),(1540,YC)],e,e+1.6,TX['yellow'],16)
        cake(640,650,1.5,.3); arrow((870,660),(1040,660),.5,MUT,6); bx(1060,590,220,140,'score','out',52,None,.6); label(1310,680,'exactly the same',r,'out',48,'l',w=480)
        return
    chain(merge=1); al_,st,fl=cue(1,'and you always'),cue(1,'It can be'),cue(1,'but never'); li,to,q=cue(2,'A little sugar'),cue(2,'and too much'),cue(2,'So how can')
    F=sugar(560,840,1440,400,b[1]+.1)
    k=lerp(.45,.8,ez(st,.7)); k=lerp(k,.08,ez(st+.8,.9)); k=lerp(k,.45,ez(fl,.8)); a=lerp(.2,.08,ez(st,.7)); a=lerp(a,.4,ez(st+.8,.9)); a=lerp(a,.2,ez(fl,.8))
    with al(1-.65*ez(b[2])): line([F(0,a),F(1,a+k)],TX['w'],10,ez(al_-.3,1.2))
    if g<b[2]-.05: label(1480,500,'always straight',al_+.6,'w',44,'l',w=350); return
    dashed(F,li,to+1.4-li); label(1000,425,'just right',li+1.4,'out',42); label(1480,800,'too much',to+.8,'err',44,'l'); label(1480,560,'a bend?',q,'yellow',60,'l')
def s05(b):
    g=G_(); p,z,o=cue(0,'It puts'),cue(0,'A score above'),cue(0,'A score below'); a,c=cue(1,"So the first"),cue(1,"The second judge"); k,ca,q=cue(2,'a corner'),cue(2,"can't be"),cue(2,"Many corners")
    chain(mid=p+.3); U=33; cx,cy=500,845
    with al(ez(.3)): line([(cx-10*U,cy),(cx+10*U,cy)],MUT,4); line([(cx,cy+10),(cx,cy-12*U)],MUT,4)
    label(cx+5*U,cy+48,'above zero',z,'out',36); label(cx-5*U,cy+48,'below zero',o,'err',36)
    line([(cx,cy),(cx+10*U,cy-10*U)],TX['yellow'],10,ez(z+.2,1)); line([(cx,cy),(cx-10*U,cy)],TX['yellow'],10,ez(o+.2,1))
    for i,(t,v,r) in enumerate(((a,8,8),(c,-2,0))):
        y=(500,730)[i]; person(1080,y,38,t,'w'); bx(1190,y-55,150,110,mn(v),('out','err')[i],58,None,t+.3); arrow((1355,y),(1590,y),t+.9,TX['yellow'],7); label(1465,y-24,'ReLU',t+.9,'yellow',42); bx(1605,y-55,150,110,str(r),('out','gray')[i],58,None,t+1.4)
        h=t+.6; r_=ez(h+.3,.8)
        with al(ez(h)): line([(cx+v*U,cy),(cx+v*U,cy-r*U*r_)],INK,4,1,False,[10,8]); dot(cx+v*U,cy-r*U*r_,16,TX['out' if i==0 else 'err'])
    e=cue(1,'as if this'); pulse([(cx-10*U,cy),(cx,cy)],e,e+2.4,TX['err'],15)
    with al(ez(k)): ring(cx,cy,34,INK,6)
    label(cx-60,cy-60,'corner',k,INK,44,'r')
    with al(ez(ca)): box(545,CY-18,810,CHH+36,None,TX['yellow'],5,16,[16,12])
    pulse([(cx-10*U,cy),(cx,cy),(cx+10*U,cy-10*U)],q,q+2,INK,15)
def s06(b):
    chain(mid=-1); T3=(cue(0,'The first one makes'),cue(0,'The next one'),cue(0,'And the last')); ad=cue(1,'The second layer'); cl=cue(1,'the line already'); mo=cue(2,'With more'); q=cue(2,'So where')
    F=sugar(900,850,1760,430,.1); dashed(F,.3,1.2); label(925,415,'real taste',.8,'out',40,'l'); s=2.1; r=lambda x:max(0,x); br=cue(0,'Each judge')
    for i,(c0,sg) in enumerate(((0,1),(.4,-1),(.6,-1))):
        y=(390,560,730)[i]; t=br+i*.3; person(135,y+72,32,t,'w'); B=y+(115 if i==0 else 30); X=lambda x:230+330*x
        with al(ez(t)): line([(X(0),B),(X(1),B)],MUT,3)
        line([(X(0),B),(X(c0),B),(X(1),B-sg*105*(1-c0))],TX['w'],8,ez(T3[i],1))
        with al(ez(T3[i]+.2)): dot(X(c0),B,13,TX['yellow'])
        arrow((590,y+70),(700,y+70),ad+i*.3,INK,5)
    a=[ez(t+.6,1) for t in T3]; f=lambda x:s*(r(x)-a[1]*r(x-.4)-a[2]*r(x-.6)); m=ez(mo+.6,1.4); pts=[]
    for i in range(101):
        x=i/100; v=f(x)
        if m>0: j=min(9,int(x*10)); w=x*10-j; v=lerp(v,wish(j/10)*(1-w)+wish((j+1)/10)*w,m)
        if v<=1.02: pts.append(F(x,v))
        else: break
    if a[0]>0: line(pts,TX['w'],10,a[0])
    for i,c0 in enumerate((.4,.6)):
        with al(ez(T3[i+1]+.8)*(1-m)): dot(*F(c0,f(c0)),14,TX['yellow'])
    for i in range(1,10):
        with al(m): dot(*F(i/10,wish(i/10)),12,TX['yellow'])
    label(1330,790,'a few corners' if G_()<mo else 'more corners',cl if G_()<mo else mo+.6,'yellow',46)
    e=cl+.8; m or pulse([F(0,0),F(.4,f(.4)),F(.6,f(.6)),F(1,0)],e,e+2.6,TX['yellow'],17)
    pulse([(390,YC),(1540,YC)],q,q+2.2,INK,16)
def col(x,yc,n,t,c,w=100,ch=17,off=None,to=0):
    "a list of n numbers as a column of small cells. off: cells that turn dark at second to"
    R=random.Random(n); y=yc-n*ch/2
    for i in range(n):
        v=R.uniform(.25,1); d=ez(to+i*.02) if off and i in off else 0
        with al(ez(t+i*.01,.3)): box(x,y+i*ch+1,w,ch-3,mix(mix(P[c][0],P[c][1],v),'#1B2027',d),None,0,3)
OFF={i for i in range(32) if (i*7+3)%11<5}
def s07(b):
    y=520; co=cue(0,'as a list'); f,r_,z,s=cue(1,'The first step'),cue(1,'Then comes ReLU'),cue(1,'everything below'),cue(1,'And the second step'); e=cue(2,'every word')
    with al(ez(.3)): box(350,200,1270,700,None,P['gray'][1],3,20,[14,10])
    label(485,250,'small network',cue(0,'a small network'),'gray',34,w=250)
    for i,w in enumerate(('the','cat','saw')):
        Y=y+(i-1)*150; t=(e,.4,e+.3)[i]; bx(90,Y-50,190,100,w,'in',48,None,t); arrow((290,Y),(375,y+(i-1)*45),co-.2 if i==1 else t+.2,INK,5)
    col(385,y,8,co,'in'); label(435,y+125,'512',co+.4,'in',48)
    def fan(xa,na,xb,nb,t):
        for i in range(0,na,1 if na<10 else 4):
            for j in range(0,nb,1 if nb<10 else 4): line([(xa,y+(i+.5-na/2)*17),(xb,y+(j+.5-nb/2)*17)],mix(BG,P['w'][1],.55),2,ez(t+i*.015,.8))
    fan(495,8,715,32,f); col(725,y,32,f+.7,'w'); label(775,y+322,'2,048',f+1.2,'w',48)
    arrow((835,y),(915,y),r_,TX['yellow'],7); bx(925,y-55,170,110,'ReLU','yellow',48,None,r_+.1); arrow((1105,y),(1165,y),z,TX['yellow'],7); col(1175,y,32,z+.1,'w',off=OFF,to=z+.7); label(1225,y+322,'dark = zero',z+1,INK,36,w=240)
    fan(1285,32,1475,8,s); col(1485,y,8,s+.8,'out'); label(1535,y+125,'512',s+1.2,'out',48); [bx(1660,y+(i-1)*150-50,170,100,w,'out',48,None,s+1.4 if i==1 else e+.8+i*1.6+1.5) for i,w in enumerate(('the','cat','saw'))]
    t=s+2; pulse([(290,y),(385,y),(775,y),(1225,y),(1535,y),(1655,y)],t,t+2.4,TX['yellow'],18)
    for i in range(3): t=e+.8+i*1.6; pulse([(290,y+(i-1)*150),(385,y),(775,y),(1225,y),(1535,y),(1655,y+(i-1)*150)],t,t+1.8,TX['yellow'],18)
    note('Each cell stands for 64 numbers.')
def s08(b): short([('a layer: weights, a bias, and scores','w',.2),('the curve: makes corners','yellow',cue(0,'The curve')),('no curve: many layers are like one','err',cue(0,'Without it'))])
