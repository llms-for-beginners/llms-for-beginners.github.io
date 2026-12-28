import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one picture all the way through: a row of steps, with the result at its end. blue = step, yellow = the same situation and its average, green = good, credit; red = bad
META={'s00':(-1,'','Title'),'s01':(0,'The idea','Which step was it?'),'s02':(1,'Discounting','Closer steps get more'),'s03':(1,'Whole tries','Up or down together'),'s04':(2,'Single steps','The same page, three clicks'),'s05':(2,'Single steps','Better than the average?'),'s06':(2,'Single steps','No extra tries'),'s07':(3,'Section 4','Groups inside a group'),'s08':(4,'In short','What to remember')}
FIG={'s07':'Drawn from Figure 2'}
CH=['The idea','The rule','A closer look','In the paper','In short']
SX=lambda i:90+i*305; SW=230; CXS=lambda i:SX(i)+SW/2
T1=('search','wrong item','back','right item','buy'); T2=('search','next page','look','look','stop')
def steps(y,names,t,res=None,tr=None,rc='out',h=125,col=None):
    "a row of steps with arrows, and the result at the end. t: one second for all, or a list"
    for i,n in enumerate(names):
        q=t[i] if isinstance(t,(list,tuple)) else t+i*.12
        if i: arrow((SX(i)-66,y+h/2),(SX(i)-10,y+h/2),q-.1,MUT,5)
        bx(SX(i),y,SW,h,n,(col or {}).get(i,'in'),42,None,q)
    if res: arrow((SX(5)-66,y+h/2),(SX(5)-10,y+h/2),tr-.1,MUT,5); bx(SX(5),y,215,h,res,rc,44,None,tr)
def updown(x,y,up,t,L=70,lw=13):
    with al(ez(t)): line([(x,y+L),(x,y)] if up else [(x,y),(x,y+L)],TX['out' if up else 'err'],lw,1,True)
def mini(x,y,t,k=1.0):
    "the page with the search results, small"
    with al(ez(t,.3)): box(x-27*k,y-35*k,54*k,70*k,P['yellow'][0],P['yellow'][1],4,6); [box(x-17*k,y+(-21+i*18)*k,34*k,8*k,TX['yellow'],None,0,2) for i in range(3)]
def s00(b):
    T(b,['Credit in long tasks:','which step earned it?'],29,'Learning to reason','2505.10978','cs224r.stanford.edu')
    for i in range(5):
        x=1180+i*105; box(x,560,76,76,P['in'][0],P['in'][1],4,12); line([(x+82,598),(x+98,598)],MUT,5); text(x+38,535,'?',52,TX['yellow'],1,an='c')
    dot(1740,598,38,P['out'][1])
def cake(x,y,t):
    with al(ez(t)):
        for i,(w,c) in enumerate(((420,'#8A5A34'),(420,'#E9DCC3'),(420,'#8A5A34'))): box(x-w/2,y-60-i*58,w,56,c,None,0,10)
        box(x-215,y-222,430,48,'#E58FA3',None,0,16); [dot(x-150+i*75,y-232,17,P['err'][1]) for i in range(5)]; box(x-270,y,540,18,MUT,None,0,8)
def shop(t,q):
    "a small web shop. q: the seconds of the five steps"
    with al(ez(t)):
        box(560,480,800,420,NEU,P['gray'][1],4,16); box(600,505,560,52,P['gray'][0],P['gray'][1],3,26); box(1185,505,135,52,P['in'][1],None,0,26)
        for i,c in enumerate(('#8A5A34','#E58FA3','#63AF55')): x=600+i*245; box(x,590,230,275,P['gray'][0],P['gray'][1],3,10); box(x+45,615,140,130,c,None,0,12); box(x+30,770,170,16,P['gray'][1],None,0,4); box(x+30,802,110,16,P['gray'][1],None,0,4)
    box(627,524,330*ez(q[0],.8),14,INK,None,0,5)
    with al(ez(q[1])*(1-ez(q[2]))): box(594,584,242,287,None,TX['err'],8,14)
    with al(ez(q[3])): box(1084,584,242,287,None,TX['out'],8,14)
def s01(b):
    if G_()<b[1]-.05:
        steps(300,('flour','sugar','eggs','salt','oven'),.1,'awful',cue(0,'and it tastes'),'err'); cake(960,850,.6)
        for i,w in ((0,'The flour'),(3,'The salt'),(4,'The oven')): label(CXS(i),500,'?',cue(0,w),'yellow',90)
        z=cue(0,'One bad'); pulse([(1700,440),(1700,540),(200,540)],z,z+2.6,TX['err'],18)
    else:
        q=[cue(1,w) for w in ('It searches','clicks an','goes back','clicks another','and buys')]; steps(300,T1,q,'1 point',cue(1,"At the end"))
        with until(b[2]): shop(b[1]+.1,q)
        s=cue(2,'That point'); [arrow((1700,440),(CXS(i)+30,640),s+.2+i*.15,TX['out'],5) for i in range(5)]
        for i in range(5): label(CXS(i),760,'?',s+.5+i*.15,'yellow',100)
        z=cue(2,'But how'); label(960,880,'how much for each step?',z,'yellow',52)
G=.6; CR=[G**(4-i) for i in range(5)]
def s02(b):
    steps(260,T1,-1,'1 point',-1,col={1:'err'} if G_()>cue(1,'That was the') else None)
    q=[0]*5; q[4]=cue(0,'The last'); q[3]=cue(0,'The step before'); q[2]=cue(0,'and so on'); q[1]=q[2]+.45; q[0]=cue(0,'back to the first'); base=860; line([(90,base),(1540,base)],MUT,4,ez(.3))
    for i in range(5):
        k=ez(q[i],.6); H=400*CR[i]; hot=i==1 and G_()>cue(1,'and it gets'); box(CXS(i)-80,base-H*k,160,H*k,P['err' if hot else 'out'][1],None,0,8)
    label(1700,830,'credit',q[4]+.2,'out',50,w=250); label(500,520,'discounting',cue(0,'This is called'),'yellow',72)
    z=cue(1,'But look'); 
    with al(ez(z)*(1 if G_()>z else 0)): box(SX(1)-7,253,SW+14,139,None,TX['yellow'],6,16)
    g=cue(1,'and it gets'); label(CXS(1),base-400*CR[1]-24,'credit, too',g+.2,'err',42,w=300)
    d=cue(1,'Discounting only'); arrow((1540,905),(100,905),d,TX['yellow'],6); pulse([(1540,905),(100,905)],d+.8,d+3.2,TX['yellow'],16); h=cue(1,'How can you'); pulse([(CXS(1),246),(CXS(1)+129,246),(CXS(1)+129,399),(CXS(1)-129,399),(CXS(1)-129,246),(CXS(1),246)],h,h+2.2,TX['yellow'],15)
YA,YB=250,590
def two_(ta=-1,tb=-1,tr=-1,mark=False,tw_=-1):
    c={1:'err'} if G_()>tw_ else {}
    steps(YA,T1,ta,'1 point',tr,col=c); steps(YB,T2,tb,'0 points',(tb[-1]+.6) if isinstance(tb,list) else tb,'err')
def s03(b):
    n=cue(0,'This time'); l=cue(0,'It looks'); nv=cue(0,'and never'); w=cue(1,'So the first'); u=cue(1,'Now every'); e=cue(1,'even the wrong'); d=cue(1,'And every'); f=cue(1,'even the good')
    a=cue(0,'let the model'); two_(-1,[a,n,l,l+.4,nv-.2]); label(105,230,'try 1',.2,'gray',38,'l'); label(105,570,'try 2',a,'gray',38,'l')
    for i in range(5): updown(CXS(i),YA+145,1,u+.3+i*.12); updown(CXS(i),YB+145,0,d+.3+i*.12)
    if G_()<b[2]-.05: label(CXS(1)+45,YA+200,'wrong, but up',e,'yellow',38,'l',215) ; label(CXS(0)+45,YB+200,'good, but down',f,'yellow',38,'l',215)
    else:
        for i,(x,y) in enumerate(((SX(1),YA),(SX(0),YB))): box(x-7,y-7,SW+14,139,None,TX['yellow'],6,16)
        q=cue(2,"It would"); pulse([(CXS(1),YA+130),(CXS(1),YB-10)],q,q+1.8,TX['yellow'],18)
    pulse([(1700,YA+62),(200,YA+62)],w,w+1.6,TX['out'],15); pulse([(1700,YB+62),(200,YB+62)],w+1.4,w+3,TX['err'],15)
PG=((SX(1)-38,YA),(SX(3)-38,YA),(SX(1)-38,YB))
def s04(b):
    two_(); label(105,230,'try 1',-1,'gray',38,'l'); label(105,570,'try 2',-1,'gray',38,'l'); s=cue(0,"that's the page"); f=cue(0,'The first try'); g=cue(0,'The second try'); T_=[s,f+1.0,g+.3]
    for (x,y),t in zip(PG,T_): mini(x,y+62,t)
    pulse([(CXS(2),YA+140),(CXS(2),YA+152),(SX(3)-38,YA+152),(SX(3)-38,YA+105)],f+1.6,f+3.4,TX['yellow'],15)
    c=[cue(1,w) for w in ('the wrong item','the right item','and the next page')]
    for (x,y),t in zip(((SX(1),YA),(SX(3),YA),(SX(1),YB)),c):
        with al(ez(t)): box(x-7,y-7,SW+14,139,None,TX['yellow'],7,16)
    w=cue(1,'What did')
    with until(w): label(960,470,'the page with the results',s+.2,'yellow',46)
    [label(x,y,'?',w+i*.25,'yellow',80) for i,(x,y) in enumerate(((CXS(1),YA+215),(CXS(3),YA+215),(CXS(1),YB+215)))]; label(960,870,'three clicks from one page',cue(1,'So there'),'yellow',50)
C5=(790,1110,1430); V5=(G**3,G,0); N5=(('wrong item','err'),('right item','out'),('next page','in')); B5=740; U5=640
def three(b,q,av=None,ad=None):
    "the page, its three clicks, what each one brought, and their average"
    m=ez(.15,.9) if q[0]>0 else 1; S_=((SX(1),YA),(SX(3),YA),(SX(1),YB)); avg=sum(V5)/3; ya=B5-avg*U5
    with al(m): box(100,330,330,440,P['yellow'][0],P['yellow'][1],4,14); [(box(135,375+i*125,80,85,TX['yellow'],None,0,8),box(240,395+i*125,150,16,P['yellow'][1],None,0,4),box(240,427+i*125,100,16,P['yellow'][1],None,0,4)) for i in range(3)]
    label(265,830,'the same page',.6 if q[0]>0 else -1,'yellow',44,w=360); line([(640,B5),(1580,B5)],MUT,4,ez(.8 if q[0]>0 else -1))
    for i,(n,c) in enumerate(N5):
        x=lerp(S_[i][0],C5[i]-125,m); y=lerp(S_[i][1],B5+30,m); bx(x,y,250,115,n,c,44,None,-1); H=max(6,V5[i]*U5*ez(q[i],.6))
        with al(ez(q[i],.3)): box(C5[i]-80,B5-H,160,H,mix(BG,P['out'][1],.5),P['out'][1],3,8)
    if av is not None: dash_(640,1580,ya,av); label(1600,ya+14,'average',av+.2,'yellow',46,'l',230)
    if ad:
        for i in range(3):
            y=B5-V5[i]*U5; up=y<ya
            with al(ez(ad[i])): line([(C5[i],ya),(C5[i],y+(12 if up else -8))],TX['out' if up else 'err'],14,1,True)
def dash_(x0,x1,y,t):
    with al(ez(t)): line([(x0,y),(x1,y)],TX['yellow'],7,1,False,[20,14])
def s05(b):
    r,w,n=cue(0,'The right item led'),cue(0,'The wrong item got'),cue(0,'The next page brought'); av=cue(1,'Now draw'); ad=(cue(1,'And the wrong'),cue(1,'The right item is'),cue(1,'The next page is'))
    three(b,(w+.3,r+.3,n+.2),av+.3 if G_()>b[1]-.05 else None,ad if G_()>b[1]-.05 else None)
    if G_()<b[1]-.05: label(1110,265,'what did each click bring?',.8,INK,50); label(C5[0],B5-V5[0]*U5-24,'later: less',cue(0,'but later'),'out',42,w=300); label(C5[2],B5-30,'nothing',n+.4,'err',42,w=300)
    elif G_()<b[2]-.05: label(1110,265,'compare the three',av,'yellow',50)
    else:
        label(1110,265,'each step has its own credit',b[2]+.2,'out',50); z=cue(2,"And it doesn't"); label(1700,400,'extra',z,'yellow',46,w=240); label(1700,455,'tries?',z+.1,'yellow',46,w=240); pulse([(640,B5-sum(V5)/3*U5),(1580,B5-sum(V5)/3*U5)],z,z+2.4,TX['yellow'],15)
def s06(b):
    st=cue(0,'You could stop'); mo=cue(0,'and try out'); co=cue(0,'But then'); f=1-ez(b[1]-.1,.5); steps(YA,T1,-1,'1 point',-1,col={1:'err'})
    if f>0:
        with al(f):
            for i in range(5):
                for j in range(4):
                    x=CXS(i)-90+j*60; t=mo+.2+i*.35+j*.06; line([(CXS(i),YA+130),(x,YA+215)],P['w'][1],4,ez(t,.4))
                    with al(ez(t+.2)): box(x-23,YA+222,46,46,P['w'][0],P['w'][1],3,8)
                    for k in range(3):
                        with al(ez(co+.3+i*.15+k*.35)): line([(x,YA+272+k*85),(x,YA+300+k*85)],P['w'][1],4); box(x-23,YA+307+k*85,46,46,P['w'][0],P['w'][1],3,8)
            label(960,890,'much more work',cue(0,'much more work'),'err',54)
    if G_()>b[1]-.05:
        l=cue(1,'to look through'); a=cue(1,'The same page'); c=cue(1,'so you can'); w=cue(1,'Who does'); steps(YB,T2,l,'0 points',l+.6,'err')
        for i,(x,y) in enumerate(PG): mini(x,y+62,a+.2+i*.35)
        for i,(x,y) in enumerate(((SX(1),YA),(SX(3),YA),(SX(1),YB))):
            with al(ez(c+i*.2)): box(x-7,y-7,SW+14,139,None,TX['yellow'],7,16)
        label(960,475,'use the tries you have',l+.8,'yellow',50); label(960,850,'no extra tries',c+.6,'out',54); [pulse([(x,y+110),(x,y+190)],w+i*.3,w+1.4+i*.3,TX['yellow'],15) for i,(x,y) in enumerate(PG)]
ROWS=('ABCBG','ABGCG','ACGBG'); KC=dict(A='in',B='yellow',C='p',G='gray'); Y7=(225,325,475); CW,CHH=104,78
def cell(x,y,k,a=1):
    with al(a): box(x,y,CW,CHH,P[KC[k]][0],P[KC[k]][1],4,10)
def s07(b):
    "Figure 2: tries as rows of coloured situations. Right: whole tries compared. Below: steps with the same colour compared"
    t0=cue(0,'The model does'); cl=cue(0,'Here, the same'); bg=cue(1,'First, whole'); gp=cue(1,"That's the big"); sm=cue(2,'Then, steps'); si=cue(2,'Those are'); ad=cue(3,'Both results'); wk=cue(3,'In a simulated'); bt=cue(3,'this worked'); nd=cue(4,'But it needs'); no=cue(4,'If there'); on=cue(4,'only the whole')
    with until(t0+.3): label(960,480,'GiGPO',.1,'yellow',110); label(960,580,'Group-in-Group Policy Optimization',cue(0,'group-in-group'),INK,54)
    X=lambda i:270+i*128
    for r,(row_,y) in enumerate(zip(ROWS,Y7)):
        label(245,y+54,('try 1','try 2','try 8')[r],t0+r*.4,'gray',40,'r')
        for i,k in enumerate(row_):
            with al(ez(t0+.1+r*.4+i*.06)): box(X(i),y,CW,CHH,P['gray'][0],P['gray'][1],4,10)
            cell(X(i),y,k,ez(cl+i*.12))
    label(580,455,'…',t0+.8,'gray',54)
    with al(ez(bg)): box(1010,215,800,350,None,P['out'][1],4,16)
    for r,y in enumerate(Y7): arrow((925,y+39),(1000,y+39),bg+.2+r*.2,MUT,5); updown(1130,y+4,r!=1,bg+.7+r*.2)
    label(1480,370,'whole tries',bg+.4,'out',50,w=560); label(1480,440,'big group',gp,'out',46,w=560)
    P_={'A':(270,3),'B':(690,4),'C':(1230,3)}; cnt=dict(A=0,B=0,C=0); UPS=dict(A=(1,0,1),B=(1,1,0,1),C=(0,1,0)); ys=640
    fade=1-.7*ez(no,.6)
    with al(fade):
        for g,(k,(gx,n)) in enumerate(P_.items()):
            with al(ez(sm+g*.3)): box(gx-20,ys-20,n*124+20,210,None,P[KC[k]][1],4,16)
        for r,(row_,y) in enumerate(zip(ROWS,Y7)):
            for i,k in enumerate(row_):
                if k=='G': continue
                gx,n=P_[k]; j=cnt[k]; cnt[k]+=1; q=ez(sm+.3+'ABC'.index(k)*.4+j*.1,.9)
                if q>0: cell(lerp(X(i),gx+j*124,q),lerp(y,ys,q),k)
                updown(gx+j*124+52,ys+95,UPS[k][j],si+.2+'ABC'.index(k)*.2,60,11)
        label(1722,ys+45,'same',sm+.6,'yellow',40,w=190); label(1722,ys+95,'situation',sm+.6,'yellow',40,w=190)
    if G_()<nd-.05: formula(850,[('credit of a step','in'),'=',('big group','out'),'+',('small group','yellow')],ad,84,42,every=.35)
    else: label(960,905,'needs situations that come up again',nd,'yellow',48)
    if G_()<nd-.05: pulse([(1410,565),(1410,625)],ad,ad+1.4,TX['out'],15)
    R_=[(1010,215),(1810,215),(1810,565),(1010,565),(1010,215)]; pulse(R_,on,on+2.4,TX['out'],16); pulse(R_,bt,bt+2.2,TX['out'],15); pulse([(250,620),(1602,620),(1602,830),(250,830),(250,620)],bt,bt+2.2,TX['yellow'],15); pulse(R_,wk,wk+2.4,TX['out'],15)
def s08(b): short([('one reward at the end says little about each step','err',.2),('discounting only looks at the distance','in',cue(0,'Discounting')),('compare steps from the same situation','yellow',cue(0,'Comparing')),('that shows which choice was better','out',cue(0,'shows which'))])
