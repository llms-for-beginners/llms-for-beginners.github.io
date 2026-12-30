import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
import random
# one picture of the model (layers with heads and neurons), cut in three ways. blue = input and text, orange = weights and layers, green = result, red = gradient, yellow = look here and what the cards exchange
META={'s00':(-1,'','Title'),'s01':(0,'The idea','Too much for one card'),'s02':(1,'First way','Split the text'),'s03':(1,'Second way','Split between the layers'),'s04':(1,'Third way','Cut inside every layer'),'s05':(2,'The first cut','Whole neurons on each card'),'s06':(2,'The second cut','From neurons back to the word'),'s07':(3,'Section 3','The cuts in Megatron-LM'),'s08':(4,'In short','What to remember')}
FIG={'s07':'Drawn from Figure 3'}
CH=['The idea','The rule','A closer look','In the paper','In short']
X3=(360,960,1560)
def layer(x,y,w,h,parts=range(4),hd=1,nr=1):
    "one layer of the model: a row of attention heads above a row of neurons. parts: which of the four it holds"
    n=len(parts); box(x,y,w,h,mix(BG,P['w'][0],.6),P['w'][1],3,12)
    for j,_ in enumerate(parts):
        cx=x+w*(j+.5)/n; a=min(h*.17,w/n*.3)
        with al(hd): box(cx-a*1.5,y+h*.29-a,a*3,2*a,P['p'][1],None,0,max(3,a*.35))
        with al(nr): dot(cx,y+h*.72,a*1.05,P['w'][1])
def card(x,y,w,h,name,t,c='gray'):
    "a graphics card: a chip with pins"
    with al(ez(t,.4)):
        n=max(4,int(w/70))
        for i in range(n):
            for Y in (y-13,y+h+1): box(x+w*(i+.5)/n-11,Y,22,12,P[c][1],None,0,3)
        box(x,y,w,h,NEU,P[c][1],4,14); text(x+w/2,y+50,name,40,INK,1,an='c')
def s00(b):
    T(b,['Splitting over cards:','many cards, one model'],20,'Making it big','1909.08053','cs336.stanford.edu')
    for i in range(3):
        x=1240+i*200
        for k in range(4):
            for Y in (437,634): box(x+16+k*36,Y,20,12,P['gray'][1],None,0,3)
        box(x,450,160,183,NEU,P['gray'][1],4,12)
        for k in range(3): box(x+20,472+k*50,120,38,P['w'][0],P['w'][1],3,6)
def s01(b):
    LY=(300,480,660); o,he,ne,bl,ho,tx,big=cue(0,'Out comes'),cue(1,'Attention is'),cue(1,'The MLP is'),cue(1,'the same two'),cue(2,'a graphics card'),cue(2,'reads a huge'),cue(2,"That's too")
    a,m,z=cue(3,'You can split the text'),cue(3,'between its'),cue(3,'Or you can'); t=cue(0,'Text goes')
    if G_()>ho-.05: card(640,225,640,615,'card',ho)
    for i in range(3):
        with al(ez(.1+i*.35)): layer(680,LY[i],560,155,range(4),ez(he),ez(ne+.1))
        with al(ez(.1+i*.35)*(1-ez(bl-.3,.3))): text(960,LY[i]+93,f'layer {i+1}',48,INK,1,an='c')
        for r,cc in enumerate('pw'):
            with al(ez(bl+r*.7+i*.2)*(1-ez((he,ne)[r],.4))): box(705,LY[i]+18+r*66,510,54,P[cc][0],P[cc][1],3,9)
        if i: arrow((960,LY[i]-24),(960,LY[i]-1),t+.6,TX['in'],6)
    label(320,392,'the cat drank',t,'in',50); arrow((505,377),(630 if G_()>ho-.3 else 670,377),t+.3,TX['in'],8)
    arrow((1290,737),(1400,737),o-.2,TX['out'],8); label(1500,754,'milk',o,'out',54)
    pulse([(505,377),(660,377),(660,737),(1395,737)],t+.6,o+.2,TX['in'],17)
    with al(1-ez(b[3]-.5,.4)): label(1330,362,'attention',bl+.2,'p',46,'l'); label(1330,430,'MLP',bl+.9,'w',46,'l'); label(1530,362,': heads',he,'p',46,'l'); label(1433,430,': neurons',ne,'w',46,'l')
    pulse([(1260,340),(1260,415)],ne+.8,ne+1.8,TX['yellow'],14)
    for i in range(8): page(215+i*13,560-i*9,170,200,tx+i*.12,'in',4,i)
    label(350,835,'text',tx+.3,'in',46)
    with al(ez(big)): box(626,196,668,660,None,P['err'][1],6,22) if G_()<b[3]-.4 else None
    # what can be split
    with al(ez(a)): box(185,470,350,315,None,TX['yellow'],6,16)
    for y in (467,647): line([(600,y),(1320,y)],TX['yellow'],7,ez(m)*(1-ez(z-.2,.3)),False,[18,13])
    line([(960,285),(960,832)],TX['yellow'],7,ez(z),False,[18,13])
    for k,(w,q) in enumerate((('1  the text',a),('2  between the layers',m),('3  inside every layer',z))): label(1350,350+k*90,w,q,'yellow',46,'l')
    pulse([(960,285),(960,832)],z+1.2,z+2.8,TX['yellow'],15)
GRAD=((58,-20,30),(18,-50,60),(44,10,0)); AVG=(40,-20,30)
def minimodel(i,t,lay=(0,1,2),y=300,h=300,tl=None):
    x=X3[i]-190; g=(h-82)/3; card(x,y,380,h,f'card {i+1}',t)
    with al(ez(t+.15)):
        for k in lay: layer(x+40,y+66+k*g,300,g-14)
def s02(b):
    c,r,n=b[0]+.1,cue(0,'but reads'),cue(0,'This is called'); g=cue(1,'the weights'); gg=cue(1,"That's the gradient"); s=cue(2,'So the cards'); v=cue(2,'and all of them'); a=cue(2,'This exchange'); f=cue(3,'the whole model'); z=f+1.2
    for i in range(3):
        bx(X3[i]-120,195,240,66,f'text {"ABC"[i]}','in',40,None,r+i*.25); minimodel(i,c+i*.2)
        with al(ez(cue(1,'each card works')+.3+i*.2)): box(X3[i]-190,640,380,150,P['err'][0],P['err'][1],3,12); line([(X3[i]-150,715),(X3[i]+150,715)],MUT,3)
        with al(ez(g+i*.25)):
            for k in range(3): q=lerp(GRAD[i][k],AVG[k],ez(v,1)); box(X3[i]-130+k*100,715-max(q,0),60,max(4,abs(q)),P['err'][1],None,0,4)
        pulse([(X3[i],262),(X3[i],630)],b[1]+.1+i*.15,b[1]+2.4+i*.15,TX['in'],16)
        arrow((X3[i]-60,795),(X3[i]-60,850),s+i*.1,TX['yellow'],7); arrow((X3[i]+60,850),(X3[i]+60,797),v-.4+i*.1,TX['yellow'],7)
    for j in (0,1): label((660,1260)[j],728,'gradient',gg,'err',36,w=205)
    with al(ez(s+.2)): box(170,856,1580,66,P['yellow'][0],P['yellow'][1],3,12)
    label(960,904,'add up, share the average',s+.3,INK,42) if G_()<a else label(960,904,'all-reduce',a,'yellow',50)
    label(660,480,'data',n,'yellow',46,w=200); label(1260,480,'parallel',n+.2,'yellow',46,w=200)
    for i in range(3):
        with al(ez(f+i*.2)): box(X3[i]-200,284,400,332,None,TX['yellow'],7,18)
    for i in range(3):
        for q in (cue(1,'different on')+i*.45,cue(2,'stay the')+i*.3):
            with al(ez(q,.3)*(1-ez(q+1.2,.3))): box(X3[i]-198,632,396,166,None,TX['yellow'],6,16)
    for i in range(3): [pulse(Q,a+.6+k*1.1,a+1.8+k*1.1,TX['yellow'],14) for k,Q in enumerate(([(X3[i]-60,795),(X3[i]-60,850)],[(X3[i]+60,850),(X3[i]+60,797)]))]
    pulse([(170,630),(1750,630)],z,z+1.4,TX['yellow'],15)
def s03(b):
    if G_()<b[2]-.05:
        g=(cue(0,'Card 1 gets'),cue(0,'card 2 the'),cue(0,'and card 3')); sp=cue(0,'split between'); p,h,n=cue(1,'Now a text'),cue(1,'and hands'),cue(1,'This is called')
        for i in range(3): card(X3[i]-190,600,380,275,f'card {i+1}',sp+.6+i*.2)
        for i in range(3):
            q=ez(g[i],.9); x,y=lerp(810,X3[i]-150,q),lerp(205+i*118,690,q)
            with al(ez(.1+i*.25)): layer(x,y,300,100)
            with al(ez(.3+i*.25)*(1-ez(g[0]-.3,.2))): text(790,y+64,f'layer {i+1}',42,TX['w'],1,an='r')
            label(X3[i],845,f'layer {i+1}',g[i]+.9,'w',42)
            if i: arrow((X3[i]-265,740),(X3[i]-195,740),p+.4+i*.3,TX['in'],8)
        for y in (314,432): line([(770,y),(1150,y)],TX['yellow'],6,ez(sp)*(1-ez(g[0],.3)),False,[16,12])
        if G_()>p-.1: page(X3[0]-65,330,130,155,p,'in',4,1); arrow((X3[0],500),(X3[0],590),p+.2,TX['in'],8)
        pulse([(X3[0],500),(X3[0],668),(X3[2],668)],p+1,p+5,TX['in'],18); pulse([(X3[0],668),(X3[2],668)],h+1.6,h+4.4,TX['in'],18)
        label(960,430,'pipeline parallel',n,'yellow',64); return
    # who works when: one row for each card
    w,f,s,e,z=cue(2,'the others'),cue(2,'So the next'),cue(2,'Soon, all'),cue(3,'Only at'),cue(3,'at the end')+.8; X0,cw,Y0,rh=430,228,300,170; k=ez(f-.2,.4)
    label(X0,255,'time',b[2]+.2,'gray',42,'l'); arrow((X0+110,242),(1800,242),b[2]+.3,TX['gray'],5)
    def cell(r,c,k):
        x,y=X0+c*cw,Y0+r*rh
        if k: bx(x,y,cw-14,140,f'text {k}','in',42)
        else:
            box(x,y,cw-14,140,None,P['err'][1],3,12,[10,9])
            if c==0: text(x+cw/2-7,y+84,'wait',40,TX['err'],1,an='c')
    with al(ez(b[2]-.2)):
        for r in range(3): y=Y0+r*rh; box(110,y,290,140,NEU,P['gray'][1],4,12); text(255,y+60,f'card {r+1}',42,INK,1,an='c'); box(150,y+84,210,34,P['w'][0],P['w'][1],3,8)
    for r in range(3):
        with al(ez(b[2]+.3+r*.45)): cell(r,r,1)
    with al(ez(w)): cell(1,0,0); cell(2,0,0); cell(2,1,0)
    for c in range(1,6):
        with al(ez(f+.4+(c-1)*.55)): [cell(r,c,c-r+1) for r in range(3) if 1<=c-r<4]
    with al(ez(cue(3,'at the end'))): cell(0,4,0); cell(0,5,0); cell(1,5,0)
    with al(ez(e,.3)*(1-ez(e+1,.4))): [box(X0+c*cw-7,Y0+r*rh-7,cw,154,None,TX['err'],6,14) for r,c in ((1,0),(2,0),(2,1))]
    with al(ez(s)): box(X0+2*cw-9,Y0-12,2*cw+4,2*rh+164,None,TX['out'],7,16)
    label(X0+3*cw-7,875,'all busy',s+.2,'out',50); pulse([(X0,820),(1790,820)],z,z+2,TX['yellow'],15)
def shade(i,j,s=5): return .25+.75*random.Random(s*1000+i*31+j).random()
def grid(x,y,nr,nc,u,c='w',V=None,s=5,cols=None,g=6,sz=None):
    "a table of numbers, drawn at once. V: rows of numbers"
    for i in range(nr):
        for j in range(nc):
            box(x+j*u,y+i*u,u-g,u-g,mix(P[c][0],P[c][1],.15 if V else shade(i,j,s)*.8),P[c][1],2 if V else 0,8)
            if V: text(x+j*u+(u-g)/2,y+i*u+(u-g)/2+(sz or u*.5)*.36,str(V[i][j]),sz or u*.5,INK,1,an='c')
def s04(b):
    if G_()<b[1]-.05:
        k0,e,w,tm=cue(0,'to cut'),cue(0,'Each card gets'),cue(0,'on the same text'),cue(0,'at the same time'); q=ez(e,1); d=120*q; LY=(300,480,660)
        for k in (0,1): card(645-d if k==0 else 925+d,225,350,615,f'card {k+1}',e+.6) if G_()>e+.5 else None
        for i in range(3):
            with al(ez(.05+i*.15)):
                if q<=0: layer(680,LY[i],560,155)
                else: layer(680-d,LY[i],280,155,(0,1)); layer(960+d,LY[i],280,155,(2,3))
                if q<=0: text(655,LY[i]+93,f'layer {i+1}',44,TX['w'],1,an='r')
        line([(960,280),(960,840)],TX['yellow'],7,ez(k0)*(1-ez(e,.3)),False,[18,13])
        for k in (0,1): label((290,1630)[k],392,'the cat drank',w-.2+k*.3,'in',46); arrow(((455,377),(1465,377))[k],((518,377),(1402,377))[k],w+k*.3,TX['in'],8)
        for k in (0,1): pulse([((535,1385)[k],300),((535,1385)[k],815)],tm,tm+2.4,TX['in'],16)
        return
    la,at,lo,ml,by,he,ne,ta,so,n=cue(1,'at one layer'),cue(1,'In attention'),cue(1,'looks at'),cue(1,'In the MLP'),cue(1,'each word is'),cue(2,'The heads of'),cue(2,'And each neuron'),cue(3,'So each card'),cue(3,'some of the heads'),cue(3,'This is called')
    label(960,235,'inside one layer',b[1]+.1,'w',50) if G_()<n else label(960,235,'tensor parallel',n,'yellow',60)
    with al(ez(b[1]-.15)): box(92,265,1746,630,None,P['w'][1],3,22,[16,12])
    q=ez(ta+.2,.9); d=36*q
    for m,(x,nm,cc,t) in enumerate(((130,'attention','p',b[1]+.5),(1000,'MLP','w',b[1]+.9))):
        with al(ez(t)): label(x+395,325,nm,la+.3+m*.6,cc,48); (box(x,350,790,515,P[cc][0],P[cc][1],3,14) if q<=0 else [box(x+k*(395+d/2),350,395-d/2,515,P[cc][0],P[cc][1],3,14) for k in (0,1)])
    # the words inside each block, before its parts are shown
    for i,w in enumerate(('the','cat','drank','milk')):
        for x,t,o in ((130,b[1]+1.2,he),(1000,b[1]+2.2,ne)):
            with al(1-ez(o-.4,.3)):
                label(x+100+i*197,420,w,t+.2+i*.08,'in',42); [(dot(x+100+i*197,yy,15,TX['in'])) for yy in (470,790) if ez(t+.4)>.5]
                if x==130: line([(230+i*197,485),(230+3*197,772)],TX['p'],9 if i==2 else 5,ez(lo+i*.3))
                else: line([(1100+i*197,485),(1100+i*197,772)],TX['w'],7,ez(by+i*.3))
        pulse([(1100+i*197,485),(1100+i*197,772)],by+1.4+i*.15,by+2.8+i*.15,TX['in'],13)
    for i in range(4):
        k=i//2; bx(lerp(150+i*193,130+k*413+16+(i%2)*180,q),540,lerp(170,165,q),150,f'head {i+1}','gray',34,None,he+i*.35)
        nx=1105+i*195+(d/2 if k else -d/2)
        with al(ez(ne+i*.35)): dot(nx,615,66,P['w'][1]); text(nx,634,str(i+1),54,BG,1,an='c')
    for m,(x,t) in enumerate(((130,so),(1000,so+.9))):
        for k in (0,1): label(x+197+k*(395+d/2)-(0 if k else d/4),835,f'card {k+1}',t+k*.35,'yellow',44,w=300)
    pulse([(110,880),(1820,880)],b[1]+.6,la+.4,TX['w'],14)
    hl,nl=cue(2,'Each head looks'),cue(2,'gives one answer')
    if G_()<ta: pulse([(150,725),(900,725)],hl,hl+2.4,TX['p'],14); [pulse([(1105+i*195,400),(1105+i*195,535)],nl+i*.3,nl+1+i*.3,TX['in'],14) for i in range(4)]; [pulse([(1105+i*195,695),(1105+i*195,830)],nl+1+i*.3,nl+2.2+i*.3,TX['out'],14) for i in range(4)]
    pulse([(110,880),(1820,880)],n+.6,n+2.8,TX['yellow'],14)
# the small example. X times A = Y, then Y times B = Z
A=((1,2,0,1),(1,0,2,2)); XV=((1,2),); YV=((3,2,4,5),); B=((1,0),(0,2),(1,1),(0,1)); PV=(((3,4),),((4,9),)); ZV=((7,13),)
U=84; CY=(395,765); XI,XA,XY,XB,XP=170,440,760,1050,1375
cut=lambda M,k:tuple(r[2*k:2*k+2] for r in M)
def neu(x,y,j,t,a=1,r=24):
    "a neuron: a dot with its number"
    with al(ez(t,.3)*a): dot(x,y,r,P['w'][1]); text(x,y+r*.42,str(j+1),r*1.2,BG,1,an='c')
def twocards(t,x1,x0=130):
    for k in (0,1):
        with al(ez(t[k])): box(x0,CY[k]-165,x1-x0,330,NEU,P['gray'][1],4,14); text(x0+28,CY[k]-112,f'card {k+1}',42,INK,1)
def row1(k,t=(-9,)*3):
    "input, half table and half result in card k"
    y=CY[k]+20
    with al(ez(t[0])): grid(XI,y-U/2,1,2,U,'in',XV)
    with al(ez(t[1])): grid(XA,y-U,2,2,U,'w',cut(A,k))
    with al(ez(t[2])): grid(XY,y-U/2,1,2,U,'out',cut(YV,k))
    label(XA-52,y+18,'×',max(t[0],t[1]),INK,56); label(XY-76,y+18,'=',t[2],INK,56)
def s05(b):
    d,w,cd,bo,n,no=cue(2,'So the table'),cue(2,'Card 1 gets'),cue(2,'and card 2'),cue(2,'Both get'),cue(3,'works out'),cue(3,"It doesn't")
    if G_()<w-.02:
        ve,mu,co,f,p,s,an_,nx=cue(0,'its vector'),cue(0,'multiplies it'),cue(0,'Every column'),cue(1,'takes its column'),cue(1,'multiplies it'),cue(1,'and adds'),cue(1,"That's its"),cue(1,'The other neurons'); u=120; x0,xa,xy=190,570,1220; y=520
        label(x0+u,y-120,'milk',.1,'in',54)
        with al(ez(cue(0,"it's a list"))): grid(x0,y-u/2,1,2,u,'in',XV)
        label(x0+u,y+115,'its vector',ve,'in',40,w=300); label(xa-70,y+22,'×',mu,INK,70)
        for i in (0,1):
            with al(ez(mu+.4+i*.5)): grid(xa,y-u+i*u,1,4,u,'w',A[i:i+1])
        if G_()<d-.05: label(xa+2*u,y+u+58,'table of weights',mu+.6,'w',44)
        label(xa+2*u,y-u-92,'neurons',co,'w',44)
        for j in range(4): neu(xa+j*u+u/2-3,y-u-42,j,co+.2+j*.6,r=30)
        for j in range(4):
            with al(ez(co+.2+j*.6,.2)*(1-ez(co+.8+j*.6,.2))): box(xa+j*u-6,y-u-80,u+6,2*u+80,None,TX['yellow'],6,14)
        label(xy-75,y+22,'=',s,INK,70); label(xy+2*u,y-120,'the neurons’ answers',an_,'out',46)
        for j in range(4):
            t=(s+.4,nx+.8,nx+1.5,nx+2.2)[j]
            with al(ez(t)): grid(xy+j*u,y-u/2,1,1,u,'out',((YV[0][j],),)); 
            neu(xy+j*u+u/2-3,y+u/2+36,j,t,r=26)
        with al(ez(s)): [box(xy+j*u,y-u/2,u-6,u-6,None,P['out'][1],3,10,[10,9]) for j in range(4)]
        tj=(f,nx,nx+.9,nx+1.6)
        for j in range(4):
            e=tj[j+1] if j<3 else nx+2.6
            with al(ez(tj[j],.2)*(1-ez(e,.2))): box(xa+j*u-6,y-u-80,u+6,2*u+80,None,TX['yellow'],7,14)
        label(960,800,'1 × 1  +  2 × 1  =  3',p,INK,56) if G_()<nx-.05 else None
        line([(xa+2*u-3,y-u-80),(xa+2*u-3,y+u+70)],INK,8,ez(d+.3),False,[18,14]); label(xa+2*u,y+u+120,'cut here',d+.6,INK,50)
        return
    twocards((w-.2,cd-.2),980); u0,xa0,y0=120,570,520
    for k,t in ((0,w),(1,cd)):   # the halves shrink and move into the cards
        q=ez(t,.8); u=lerp(u0,U,q); grid(lerp(xa0+k*2*u0,XA,q),lerp(y0-u0,CY[k]+20-U,q),2,2,u,'w',cut(A,k)); y=CY[k]+20
        with al(ez(bo+k*.3)): grid(XI,y-U/2,1,2,U,'in',XV)
        label(XA-52,y+18,'×',bo+k*.3,INK,56); label(XY-76,y+18,'=',n+k*.4,INK,56)
        with al(ez(n+.2+k*.4)): grid(XY,y-U/2,1,2,U,'out',cut(YV,k))
        label(1030,CY[k]+36,('answers of neurons 1 and 2','answers of neurons 3 and 4')[k],n+.5+k*.4,'out',46,'l',780)
        for i in (0,1): neu(XA+i*U+U/2-3,CY[k]-94,2*k+i,t+.7); neu(XY+i*U+U/2-3,CY[k]+92,2*k+i,n+.4+k*.4)
    label(XI+U-3,CY[0]-50,'milk',bo+.2,'in',42,w=250) ; label(XI+U-3,CY[1]-50,'milk',bo+.5,'in',42,w=250)
    for k in (0,1): pulse([(XI,CY[k]+138),(XY+2*U,CY[k]+138)],no,no+2.2,TX['out'],15)
def tail(k,t,num=True):
    y=CY[k]+20; label(XB-56,y+18,'×',t[0],INK,56); label(XP-66,y+18,'=',t[1],INK,56)
    with al(ez(t[1])): grid(XP,y-U/2,1,2,U,'p',PV[k])
def s06(b):
    n,r,ad,ct,h,p,a,v,l=cue(0,'a second table'),cue(0,'each row belongs'),cue(0,'what this neuron'),cue(1,'is cut between'),cue(1,'Each card keeps'),cue(2,'each card gets'),cue(2,'So the parts'),cue(2,'and both'),cue(2,"That's all"); w=ez(.1,.7); q=ez(ct,.9)
    twocards((-9,-9),lerp(980,1570,w))
    for k in (0,1):
        row1(k); label(XI+U-3,CY[k]-50,'milk',-9,'in',42,w=250)
        for i in (0,1): neu(XA+i*U+U/2-3,CY[k]-94,2*k+i,-9); neu(XY+i*U+U/2-3,CY[k]+92,2*k+i,-9)
        for i in (0,1):
            yb=lerp(585+(k-1)*2*U,CY[k]+20-U,q)+i*U; neu(XB+2*U+24,yb+U/2-3,2*k+i,r+.6*(2*k+i))
            with al(ez(r+.6*(2*k+i),.2)*(1-ez(r+.6*(2*k+i)+.6,.2))): box(XB-6,yb-6,2*U+6,U+6,None,TX['yellow'],5,12)
        if k==0: pulse([(XB+2*U+62,585-2*U),(XB+2*U+62,585+2*U)],ad+.6,ad+2.8,TX['yellow'],14)
        with al(ez(h+k*.2)*(1-ez(b[2]-.3,.3))): box(XY-14,CY[k]+20-U/2-14,2*U+22,U+22,None,TX['yellow'],7,14)
        with al(ez(n+k*.5)): grid(XB,lerp(585+(k-1)*2*U,CY[k]+20-U,q),2,2,U,'w',B[2*k:2*k+2])
        tail(k,(ct+1,p+k*1.0)); arrow((1555,CY[k]+20),(1645,585+(-46 if k==0 else 46)),a+k*.2,TX['yellow'],7)
    label(XB+U-3,lerp(585-2*U,CY[0]+20-U,q)-24,'second table',n+.2,'w',36,w=250); label(XP+U-3,CY[0]-50,'a part',p+.2,'p',38,w=190); label(XP+U-3,CY[1]-50,'a part',p+1.1,'p',38,w=190)
    for k in (0,1): pulse([(XY,CY[k]+130),(XB+2*U,CY[k]+130)],h+1.4,h+3.8,TX['out'],14)
    with al(ez(a+.2)): dot(1690,585,48,P['yellow'][1]); text(1690,608,'+',70,BG,1,an='c')
    arrow((1690,642),(1690,700),v-.2,TX['out'],7)
    with al(ez(v)): grid(1610,712,1,2,U,'out',ZV)
    label(1690,845,'milk',v+.2,'out',42); label(1690,400,'all-reduce',l,'yellow',44,w=270)
    [pulse([(1555,CY[k]+20),(1690,585),(1690,740)],l,l+2.2,TX['yellow'],15) for k in (0,1)]
def s07(b):
    c1,g,c2,e,t,h,w=cue(0,'the first table'),cue(1,'through a curve'),cue(1,'The second table'),cue(1,'the parts are'),cue(2,'attention'),cue(2,'whole heads'),cue(2,'So in the whole'); wh=cue(1,'The curve needs')
    if G_()<b[2]-.05:
        n=cue(0,'In the MLP')-.6
        for k in (0,1):
            y=(415,705)[k]
            with al(ez(.05+k*.1)): box(300,y-130,1200,260,NEU,P['gray'][1],4,14); text(328,y-82,f'card {k+1}',40,INK,1)
            with al(ez(n+.6)*(1-ez(c1+.2 if G_()<c2-.3 else -9,.4))): box(550,y-50,230,120,None,P['w'][1],3,12,[12,10])
            with al(ez(n+.9)*(1-ez(c2+.2,.4))): box(1070,y-50,230,120,None,P['w'][1],3,12,[12,10])
            arrow((245,560+(-30 if k==0 else 30)),(345,y+10),1.1,TX['in'],6); pulse([(230,560),(345,y+10)],2.3,4.3,TX['in'],15)
            bx(355,y-50,130,120,'milk','in',46,None,1.4+k*.3); arrow((490,y+10),(540,y+10),c1,MUT,5)
            bx(550,y-50,230,120,f'A{"₁₂"[k]}','w',60,None,c1+k*.3); arrow((785,y+10),(835,y+10),g-.2,MUT,5)
            with al(ez(g+k*.3)): box(845,y-50,160,120,P['gray'][0],P['gray'][1],3,12); curve([(862+i*6.3,y+44-11*__import__('math').log(1+2.718**((i-11)/1.7))*1.15) for i in range(21)],INK,-9,.1,6)
            arrow((1010,y+10),(1060,y+10),c2-.2,MUT,5); bx(1070,y-50,230,120,f'B{"₁₂"[k]}','w',60,None,c2+k*.3); arrow((1305,y+10),(1345,y+10),c2+.6,MUT,5)
            bx(1355,y-50,125,120,'part','p',40,None,c2+.7+k*.2); arrow((1490,y+10),(1590,560+(-34 if k==0 else 34)),e-.2,TX['yellow'],7)
        bx(100,500,140,120,'milk','in',50,None,.15)
        label(665,255,'whole neurons',c1+.9,'w',42); label(1185,255,'the same neurons',c2+.6,'w',42); label(925,255,'GeLU',g+.2,INK,42,w=200); [pulse([(560,yy+90),(1010,yy+90)],wh,wh+2.4,TX['yellow'],14) for yy in (415,705)]; [pulse([(355,yy+90),(780,yy+90)],c1+2.6,c1+5,TX['w'],14) for yy in (415,705)]
        with al(ez(e)): dot(1640,560,48,P['yellow'][1]); text(1640,583,'+',70,BG,1,an='c')
        arrow((1692,560),(1722,560),e+.3,TX['out'],6); bx(1728,500,110,120,'milk','out',46,None,e+.4); label(1722,680,'all-reduce',e+.2,'yellow',42,w=215)
        return
    # the whole layer on two cards: attention, then the small network
    with al(ez(b[2]-.2)): box(300,230,1230,640,None,P['gray'][1],3,20,[14,10]); text(915,285,'the whole layer',42,TX['gray'],1,an='c')
    for k in (0,1):
        y=(410,680)[k]
        with al(ez(b[2]-.1)): text(110,y+14,f'card {k+1}',44,INK,1)
        with al(ez(t)): box(350,y-95,430,190,P['p'][0],P['p'][1],3,14)
        with al(ez(h+k*.5)): [bx(375+i*195,y-55,185,110,f'{2*k+i+1}','gray',50) for i in (0,1)]
        with al(ez(b[2]-.1)): box(970,y-95,430,190,P['w'][0],P['w'][1],3,14); grid(1010,y-64,4,3,32,'w',s=5+k,g=4); curve([(1140+j*4.5,y+30-11*__import__('math').log(1+2.718**((j-11)/1.7))) for j in range(21)],INK,-9,.1,5); grid(1248,y-48,3,4,32,'w',s=8+k,g=4)
    D=lambda p,q,e: (line([(p[0],545+p[1]),(q[0],545+q[1])],TX['yellow'],6,e,True),line([(p[0],545-p[1]),(q[0],545-q[1])],TX['yellow'],6,e,True))
    w0=cue(2,'parts are added up at'); D((785,135),(835,34),ez(w0)); D((915,34),(962,135),ez(w0+.7)); D((1405,135),(1440,40),ez(w+.6))
    label(565,835,'attention heads',t,'p',44); label(1185,835,'neurons of the MLP',b[2],'w',44)
    for j,x in enumerate((875,1465)):
        with al(ez((w0+.3,w+.9)[j])): dot(x,545,44,P['yellow'][1]); text(x,567,'+',66,BG,1,an='c')
    e=cue(2,'only twice')
    for y in (410,680): pulse([(350,y+76),(785,y+76),(875,545),(970,y+76),(1405,y+76),(1465,545)],e+.6,e+4,TX['yellow'],15)
    label(1690,563,'only twice',cue(2,'only twice'),'yellow',48,w=270)
def s08(b):
    for m,(nm,cap) in enumerate((('data parallel','whole model, different text'),('pipeline parallel','whole layers'),('tensor parallel','a part of every layer'))):
        cx=(335,960,1585)[m]; t=b[m]+(.1 if m==0 else -.2)
        label(cx,270,nm,t,'yellow',52)
        for k in (0,1):
            x=cx+(-255,25)[k]; card(x,340,230,385,f'card {k+1}',t+.2+k*.2)
            for r in range(4):
                if m==1 and r//2!=k: continue
                with al(ez(t+.7+k*.3+r*.12)):
                    if m==2: layer(x+45,410+r*76,140,66,(2*k,2*k+1))
                    else: layer(x+18,410+r*76,194,66)
            if m==0: bx(x+35,770,160,60,f'text {"AB"[k]}','in',34,None,cue(0,'but different')+k*.3)
        label(cx,880 if m==0 else 800,cap,cue(0,'every card') if m==0 else t+1.6,INK,38)
    pulse([(1330,748),(1840,748)],cue(2,'some of the heads'),cue(2,'some of the heads')+2.6,TX['yellow'],14)
