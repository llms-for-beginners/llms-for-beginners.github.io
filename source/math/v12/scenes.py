import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one picture all the way through: dog, bites, man in four fixed places, "yesterday" pushes them one place on.
# blue = word, yellow = query, purple = key, green = same distance and score, red = lost or removed, orange = layer
META={'s00':(-1,'','Title'),'s01':(0,'The idea','Same words, other meaning'),'s02':(1,'Waves','A pattern for every place'),'s03':(1,'Rotary positions','A hand that turns'),'s04':(2,'Query and key','What is turned?'),'s05':(2,'Many speeds','Near and far'),'s06':(3,'Section 2.2','Rotary positions in LLaMA'),'s07':(4,'In short','What to remember')}
FIG={}
CH=['The idea','The rule','A closer look','In the paper','In short']
W3=('dog','bites','man'); cx=lambda p:330+420*p; STEP=40; QR,KR=18,63   # where the hands of (1, 3) and (2, 1) point
def wob(t,a=16,d=2.6): return a*math.sin(4*math.pi*lin(t,d))
def hand(x,y,R,deg,c,lw=9,a=1):
    "a clock hand; 0 points up, it turns to the right"
    r=math.radians(deg)
    with al(a): line([(x,y),(x+R*math.sin(r),y-R*math.cos(r))],TX.get(c,c),lw,1,True); dot(x,y,lw*.9,TX.get(c,c))
def dial(x,y,R,t):
    with al(ez(t)):
        dot(x,y,R+4,P['gray'][1]); dot(x,y,R,'#171A20')
        for k in range(12): r=math.radians(k*30); line([(x+(R-10)*math.sin(r),y-(R-10)*math.cos(r)),(x+(R-3)*math.sin(r),y-(R-3)*math.cos(r))],MUT,3)
def wedge(x,y,R,a,b_,c,t):
    "the angle between two hands"
    with al(ez(t)):
        n=24; Q=[(x+R*math.sin(math.radians(lerp(a,b_,i/n))),y-R*math.cos(math.radians(lerp(a,b_,i/n)))) for i in range(n+1)]; line(Q,TX[c],12)
def places(t,every=.12,y=350):
    for p in range(4): label(cx(p),y,f'place {p+1}',t+p*every,'gray',36)
def sentence(t,m=0,ty=None,y=215,h=90,every=.12,a=1):
    "the three words, moved m places on. ty: when yesterday comes in"
    for i,w in enumerate(W3): bx(cx(i+m)-150,y,300,h,w,'in',52,None,t+i*every)
    if ty is not None:
        with al(a): bx(cx(0)-150,y,300,h,'yesterday','gray',48,None,ty)
def s00(b):
    T(b,['Positions and rotary:','word order as an angle'],12,'Attention and memory','2302.13971','cme295.stanford.edu')
    for i,w in enumerate(W3): x=1240+i*215; box(x-95,390,190,84,P['in'][0],P['in'][1],4,12); text(x,447,w,42,INK,1,an='c'); dial(x,590,80,-9); hand(x,590,62,i*STEP,'yellow',9)
def s01(b):
    n,w,g,k=cue(0,'Man bites'),cue(0,'the order tells'),cue(1,'words in a bag'),cue(2,'So how')
    if G_()<b[1]-.05:
        for r,(o,q) in enumerate(((W3,.1),(W3[::-1],n))):
            y=300+r*270
            for i,s in enumerate(o): bx(330+i*430,y,400,150,s,'in',64,None,q+i*.2)
            label(960,y+205,('nothing special','news!')[r],cue(0,"That's nothing" if r==0 else "Now that's"),('gray','yellow')[r],46)
            with al(ez(w+r*.3)): box(322,y-8,416,166,None,TX['yellow'],6,16)
        label(200,390,'who?',w,'yellow',44,w=220); label(200,660,'who?',w+.3,'yellow',44,w=220)
    else:
        c=cue(1,'by comparing')
        q=ez(g,1); BAG=((0,-45,565),(1,45,665),(2,-40,770))
        for r,o in enumerate((W3,W3[::-1])):
            X0=90+r*900
            for i,s in enumerate(o):
                j=W3.index(s); x=lerp(X0+i*285,X0+420+BAG[j][1]-135,q)+wob(cue(1,'both headlines')+.6,9,3.4)*(1 if j%2 else -1); y=lerp(270,BAG[j][2]-45,q)
                bx(x,y,270,90,s,'in',50,None,b[1]-.3)
            if q<.05:
                a=c+r*.4
                for u,v,h_ in ((0,1,0),(1,2,0),(0,2,1)): xu,xv=X0+135+u*285,X0+135+v*285; Y=430+h_*70; line([(xu,365),(xu,Y),(xv,Y),(xv,365)],TX['yellow'],6,ez(a+u*.3+h_*.5,.7))
            bt=cue(1,'But comparing')
            if q<.05: pulse([(X0+135,500),(X0+705,500)],bt+.2,bt+1.7,INK,14)
            with al(ez(g)):  # the bag
                C=X0+420; line([(C-150,455),(C-215,560),(C-235,770),(C-180,850),(C+180,850),(C+235,770),(C+215,560),(C+150,455)],'#B08A5B',9); line([(C-175,455),(C+175,455)],'#B08A5B',12)
        label(960,620,'attention: compare in pairs',cue(1,"That's called"),'yellow',50) if q<.05 else None
        label(960,280,'which headline was it?',cue(1,'both headlines'),'err',54) if G_()<k-.1 else label(960,280,'each word needs its place',k,'out',54)
        label(960,670,'=',cue(1,'both headlines'),'err',110)
WV=((1.7,'in',.4),(.95,'yellow',1.0),(.42,'p',-.6)); WY=(485,655,825)
wv=lambda k,x:WY[k]-58*math.sin((x-330)/420*WV[k][0]+WV[k][2])
def s02(b):
    w,h_=cue(0,'a few waves'),cue(0,'At every place'); f,a,d=cue(1,'Those heights'),cue(1,"It's added"),cue(1,'So a dog'); y_,mv,gp=cue(2,'yesterday'),cue(2,'Every word'),cue(2,'But dog'); m=ez(y_-.3,1.2); z=cue(2,"There's a")
    places(.5); sentence(.1,m,y_+.4)
    for k,(fr,c,ph) in enumerate(WV): curve([(130+i*8.3,wv(k,130+i*8.3)) for i in range(201)],P[c][1],w+k*.5,1.5,7)
    for p in range(4):
        for k in range(3):
            with al(ez(h_+p*.5+k*.08,.3)): dot(cx(p),wv(k,cx(p)),17,INK)
        with al(ez(f+p*.25)*(1 if p<3 or G_()>y_ else .0)*(1-ez(gp-.2,.4))): box(cx(p)-60,390,120,515,None,MUT,3,14)
    q=ez(f)*(1-ez(gp-.2,.4)); X=cx(m)
    with al(q): box(X-64,386,128,523,None,TX['out'],7,16)
    if G_()<b[2]-.05: arrow((cx(0)+95,560),(cx(0)+95,318),a,TX['out'],8); label(cx(0)+118,530,'added',a+.2,'out',38,'l',w=200)
    e=cue(1,'at the end'); f3=ez(e)*(1-ez(b[2]-.2,.3))
    with al(f3): box(cx(2)-64,386,128,523,None,TX['yellow'],7,16)
    pulse([(cx(0),930),(cx(2),930)],e+.8,e+2.4,TX['yellow'],13)
    pulse([(cx(0)+95,560),(cx(0)+95,325)],d,d+1,INK,14)
    if G_()>gp-.3:
        path([(cx(1),398),(cx(1),378),(cx(3),378),(cx(3),398)],gp,TX['out'],8,False)
        with al(ez(gp+.4)): box(cx(2)-190,392,380,62,BG,None,0,8)
        label(cx(2),436,'same distance',gp+.4,'out',46); pulse([(cx(1),378),(cx(3),378)],z,z+1.6,TX['yellow'],16); pulse([(cx(3),378),(cx(1),378)],z+1.7,z+3.3,TX['yellow'],16)
def s03(b):
    st=cue(0,'In the first'); tn=cue(0,'For each'); an=cue(1,'You can see'); y_=cue(2,'yesterday'); sm=cue(2,'But the angle'); r_=cue(3,'These are'); m=ez(y_,1.2) if G_()>b[2]-.05 else 0
    places(-1); sentence(-1,m,y_+.5)
    w=wob(cue(3,'But what'))
    for i in range(3):
        t0=.2 if i==0 else tn+.3+(i-1)*.9; x=cx(i+m); dial(x,490,100,t0); ang=(i*ez(t0+.4,.8)+m)*STEP+w
        with al(ez(st-.2 if i==0 else t0)): hand(x,490,78,ang,'yellow' if i!=1 else 'gray',10)
    if G_()>b[2]-.05: dial(cx(0),490,100,y_+.5); hand(cx(0),490,78,w,'gray',10,ez(y_+.5))
    label(cx(3),480,'one step more',tn+.6,'yellow',40,w=360) if G_()<b[1]-.05 else None; label(cx(3),530,'for each place',tn+.8,'yellow',40,w=360) if G_()<b[1]-.05 else None
    dial(960,765,125,an-.6)
    with al(ez(an-.4)): hand(960,765,98,m*STEP+w,'yellow',11); hand(960,765,98,(2+m)*STEP+w,'yellow',11)
    wedge(960,765,60,m*STEP+w,(2+m)*STEP+w,'out',an+.3)
    arc=[(960+60*math.sin(math.radians((m+2*i/20)*STEP)),765-60*math.cos(math.radians((m+2*i/20)*STEP))) for i in range(21)]; pulse(arc,sm+.8,sm+2.2,INK,13); pulse(arc[::-1],sm+2.3,sm+3.7,INK,13)
    if G_()>an-.7: label(790,780,'dog and man',an-.3,'yellow',46,'r')
    label(1130,780,'the angle: how far apart',an+.4,'out',46,'l',700) if G_()<sm-.05 else label(1130,780,'still the same angle' ,sm,'out',46,'l',700) if G_()<r_-.05 else label(1130,780,'rotary positions',r_,'yellow',60,'l',700)
def s04(b):
    q0,k0,qu,ke,mn,dg=cue(0,'a question'),cue(0,'and a label'),cue(0,'called a query'),cue(0,'called a key'),cue(0,'man asks'),cue(0,'and dog has'); li,dr,tu=cue(1,'Both are'),cue(1,'are enough'),cue(1,'Now each'); cm,cl,de=cue(2,'Then the two'),cue(2,'The closer'),cue(2,'So the score'); aw=cue(3,'Take yes'); z=cue(3,"At some point")
    m=1-ez(aw,1.2) if G_()>b[3]-.05 else 1; XK,XM,XQ=cx(m),cx(1+m),cx(2+m)
    places(-1); sentence(-1,m,-1,a=max(0,2*m-1))
    with al(ez(dg)): box(XK-156,209,312,102,None,TX['p'],7,14)
    with al(ez(mn)): box(XQ-156,209,312,102,None,TX['yellow'],7,14)
    for X,c,s,sub,t0,t,V,raw,pl in ((XK,'p','key','a label',k0,ke,('2','1'),KR,m),(XQ,'yellow','query','a question',q0,qu,('1','3'),QR,2+m)):
        with al(ez(t0)): box(X-150,390,300,130,P[c][0],P[c][1],4,12); text(X,500,sub,38,INK,an='c')
        label(X,446,s,t,c,52)
        for j,v in enumerate(V):
            with al(ez(li+.3+j*.3)): box(X-80+j*85,540,75,70,P[c][0],P[c][1],3,8); text(X-42+j*85,591,v,44,INK,1,an='c')
        dial(X,755,115,dr-.1); hand(X,755,88,raw+pl*STEP*ez(tu+.4,1.4),c,11,ez(dr+.2))
    if G_()<b[2]-.05: label(330,740,'turned',tu+.2,INK,46,w=420); label(330,800,'by the place',tu+.4,INK,46,w=420)
    if G_()>b[2]-.05:
        qa,ka=QR+(2+m)*STEP,KR+m*STEP
        arrow((XK+130,735),(XM-150,680),cm,TX['p'],6); arrow((XQ-130,735),(XM+150,680),cm+.2,TX['yellow'],6)
        dial(XM,600,130,cm+.3); hand(XM,600,102,ka,'p',11,ez(cm+.5)); hand(XM,600,102,qa,'yellow',11,ez(cm+.6)); wedge(XM,600,66,ka,qa,'out',cl)
        with al(ez(cl+.6)): box(XM-190,800,380,46,LINE,None,0,12); box(XM-190,800,380*.82*ez(cl+.7,.8),46,P['out'][1],None,0,12)
        label(XM,900,'score',cl+.6,'out',46) if G_()<aw+1.3 else label(XM,900,'same score',aw+1.3,'out',46)
        fa=cue(2,'and on how'); pulse([(XK,194),(XQ,194)],fa+.3,fa+1.7,TX['out'],13); pulse([(XQ,194),(XK,194)],fa+1.8,fa+3.2,TX['out'],13)
        q=lin(z,3); n=60; Q=[(XQ+130*math.sin(2*math.pi*i/n+math.radians(qa)),755-130*math.cos(2*math.pi*i/n+math.radians(qa))) for i in range(n+1)]; line(Q,TX['err'],9,q*.97,0<q)
DX=lambda i:350+155*i
def drow(y,step,c,t,every=.28,R=60,w=0):
    for i in range(10): q=t+i*every; dial(DX(i),y,R,q); hand(DX(i),y,R-14,i*step+w,c,8,ez(q+.05))
def s05(b):
    s_=cue(0,'So a word'); ck,fa,sl=cue(1,'A clock'),cue(1,'The fast'),cue(1,"and that one"); lc,ow,fr=cue(2,'A query is'),cue(2,'Each pair'),cue(2,'The slow hand'); z=cue(3,'So where')
    for i in range(10): label(DX(i),255,str(i+1),.1+i*.28,'gray',40)
    label(250,255,'place',.1,'gray',38,'r'); w=wob(z); drow(350,STEP,'yellow',.1,w=w)
    with al(ez(s_)): [box(DX(i)-70,206,140,220,None,TX['err'],6,14) for i in (0,9)]
    if G_()<b[1]-.05: path([(DX(0),440),(DX(0),520),(DX(9),520),(DX(9),440)],s_+.3,TX['err'],7,False); label(960,600,'the same hand',s_+.6,'err',54); ct=cue(0,"You can't"); pulse([(DX(0),520),(DX(9),520)],ct+.2,ct+2,TX['yellow'],16)
    elif G_()<b[2]-.05:
        g=G_()-fa; X,Y=960,680; dial(X,Y,210,ck); v=max(0,g)*150; hand(X,Y,175,v+40,'yellow',11,ez(ck+.2)); hand(X,Y,115,v/12+80,'p',17,ez(sl-.6))
        label(700,640,'fast hand',fa,'yellow',50,'r'); label(1220,640,'slow hand',sl-.3,'p',50,'l')
    else:
        drow(655,9,'p',ow+.8,.2,w=w)
        for y,c,t,s,n in ((350,'yellow',b[2]+.3,('0','2'),'fast'),(655,'p',cue(2,'They are cut'),('0','3'),'slow')):
            for j,v in enumerate(s):
                with al(ez(t+j*.2)): box(95+j*82,y-37,74,74,P[c][0],P[c][1],3,8); text(132+j*82,y+16,v,44,INK,1,an='c')
            label(173,y+100,n,ow+(0 if n=='fast' else .4),c,46,w=200)
        with al(ez(fr)): [box(DX(i)-70,585,140,140,None,TX['out'],6,14) for i in (0,9)]
        label(960,850,'the slow hand: not the same',fr+.4,'out',50)
def s06(b):
    rw,cp,od,rm=cue(0,'which is built'),cue(0,'words are compared'),cue(0,'The older'),cue(0,'LLaMA removes'); ro,ea,ev=cue(1,'it uses'),cue(1,'at each layer'),cue(1,'the queries'); y=380
    bx(95,y-65,190,130,'words','in',46,None,.1); arrow((290,y),(1800,y),rw-.2,MUT,5); X=(830,1130,1530)
    for i,(x,s) in enumerate(zip(X,('layer 1','layer 2','last layer'))): bx(x-115,y-75,230,150,s,'w',44,None,rw+i*.3)
    with al(ez(rw+.5)): box(1275,y-30,110,60,BG); [dot(1300+k*30,y,8,INK) for k in range(3)]
    a=1-.6*ez(rm+.6)
    with al(a): bx(370,y-75,250,150,'','err' if G_()>rm else 'gray',40,None,od); curve([(395+i*4,y-5-38*math.sin(i/50*2*math.pi*1.6)) for i in range(51)],TX['yellow'],od+.2,.8,7); 
    label(495,y-100,'added pattern',od+.2,'yellow',40,w=340); strike(370,y-75,250,150,rm); label(495,y+130,'removed',rm+.2,'err',46)
    for i,x in enumerate(X):
        q=ea+i*.4; line([(x,y+80),(x,y+165)],TX['yellow'],6,ez(q),False)
        with al(ez(q)): box(x-140,y+165,280,245,NEU,P['yellow'][1],4,14)
        for j,(c,raw,pl,s) in enumerate((('yellow',QR,3,'query'),('p',KR,1,'key'))):
            xx=x-68+j*136; dial(xx,y+250,56,q+.2+j*.15); hand(xx,y+250,42,raw+pl*STEP*ez(ev+.2+i*.3,1.2),c,8,ez(q+.2+j*.15)); label(xx,y+372,s,q+.3,c,36,w=130)
    label(420,y+290,'rotary positions',ro,'yellow',50,w=600); label(420,y+350,'at each layer',ea,'yellow',50,w=600)
def s07(b): short([('comparing words doesn’t show their order','err',.2),('turn query and key, more for every place','yellow',cue(0,'So each query')),('the angle carries the distance','out',cue(0,'The angle')),('fast and slow hands: near and far','p',cue(0,'And hands'))])
