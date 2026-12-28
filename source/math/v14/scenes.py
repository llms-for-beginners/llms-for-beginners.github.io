import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one example all the way through: cat, saw, milk with one number each for query, key and value.
# yellow = query, purple = key, green = value, orange = notes and memory, blue = result, red = normal order, or in the way
META={'s00':(-1,'','Title'),'s01':(0,'The idea','Ask everyone, or keep notes'),'s02':(0,'One sentence','Query, key and value'),'s03':(1,'The normal order','Every word asks every word'),'s04':(1,'The new order','One memory first'),'s05':(1,'Why not always?','Softmax is in the way'),'s06':(1,'Without softmax','Two jobs, two new places'),'s07':(2,'Recurrence','One memory, updated'),'s08':(2,'What changes','Less work, other weights'),'s09':(3,'Section 3.4','One step for each word'),'s10':(4,'In short','What to remember')}
FIG={'s09':'Drawn from Equations 18 to 20'}
CH=['The idea','The rule','A closer look','In the paper','In short']
QQ=(1,2,3); KK=(3,0,1); VV=(5,4,2); W3=('cat','saw','milk'); Y0=205
def s00(b):
    T(b,['Linear attention and recurrence:','one memory of fixed size'],14,'Attention and memory','2006.16236','cs336.stanford.edu')
    notebook(1500,470,230,260,-9,'w',0,2)
    for i in range(3): bx(1200,455+i*105,170,80,W3[i],'in',44); arrow((1382,495+i*105),(1478,560+i*40),-9,TX['w'],6)
def s01(b):
    t,u=cue(0,'you could ask'),b[1]; sp=cue(1,'whenever somebody'); label(480,265,'ask every guest again',t,'err',48); person(480,690,56,.1,'yellow','you')
    for i in range(9):
        w=math.radians(188-i*24.5); p=(480+338*math.cos(w),660-275*math.sin(w)); person(p[0],p[1],26,.1+i*.05,'gray')
        q=(480+80*math.cos(w),640-80*math.sin(w)); e=(480+262*math.cos(w),648-190*math.sin(w)); line([q,e],TX['err'],4,ez(t+i*.12)); pulse([e,q],t+1+i*.12,t+2+i*.12,TX['err'],10)
    if G_()<u-.05: return
    label(1420,265,'keep one page of notes',u,'w',48); person(1130,560,56,u,'yellow','you'); notebook(1330,370,330,360,u+.4,'w',0,2)
    arrow((1235,560),(1300,545),u+.6,TX['w'],7)
    r=random.Random(3)
    for i in range(3):
        z=sp+i*.8; person(1755,400+i*130,24,u+.8+i*.1,'gray'); pulse([(1710,400+i*130),(1610,440+i*110)],z,z+.6,TX['w'],13)
        with al(ez(z+.5,.2)*(1-ez(z+1,.4))): box(1340,400+i*110,310,64,None,TX['yellow'],5,8)
    label(1495,830,'always one page',cue(1,"That's linear"),'w',46); z=cue(1,'But what'); pulse([(1235,560),(1330,545),(1400,440),(1620,440),(1400,550),(1620,550),(1400,660),(1620,660)],z,z+2.6,TX['yellow'],14)
def s02(b):
    z=lambda w:cue(0,w); label(960,250,'the cat saw the milk, so it drank',.1,INK,54); k,c,v=cue(1,'Every earlier'),cue(1,'Cat has'),cue(1,'And it has')
    bx(90,330,420,130,'it','yellow',66,None,z('The word “it”')); label(300,525,'query:',z("That's its"),'yellow',46); label(300,585,'which living',z('which living'),'yellow',46); label(300,640,'thing am I?',z('which living')+.3,'yellow',46)
    X=690; label(X+460,330,'key: the label',k+.5,'p',42); label(X+910,330,'value: the content',v+.3,'out',42)
    for i,(w,a,m) in enumerate(KVS):
        y=360+i*132; bx(X,y,225,110,w,'in',52,None,k-.4+i*.25); bx(X+245,y,430,110,a,'p',42,None,c+i*.7); bx(X+695,y,430,110,m,'out',42,None,v+.4+i*.5)
    if G_()>b[2]-.05:
        q,d,a=cue(2,'Normal attention'),cue(2,'Then comes'),cue(2,'and all labels')
        for i in range(3): arrow((515,395),(682,415+i*132),q+i*.3,TX['yellow'],6)
        bx(90,745,420,120,'drank','yellow',60,None,d)
        for i in range(3): arrow((515,805),(682,435+i*132),a-.3+i*.3,TX['err'],6); 
        for i in range(3):
            with al(ez(a+i*.4,.2)*(1-ez(a+i*.4+1.4,.4))): box(X+237,352+i*132,446,126,None,TX['err'],6,14)
        label(1250,840,'all labels, again',a,'err',50); z=cue(2,'How much'); pulse([(680,415),(680,679)],z,z+1.6,TX['yellow'],15)
def pill(x,s,c,t=-1,w=240): bx(x,Y0,w,74,s,c,42,None,t)
def op(x,s,t=-1): label(x+35,Y0+52,s,t,INK,46,w=80)
def ring(x,w,t,c):
    with al(ez(t)): box(x-10,Y0-9,w+20,92,None,TX[c],5,14)
def strip(new,t0=-1,act=None,sw=None,soft=None,q_=False,out=None):
    "the order, always at the top; the ring is what goes first. sw: the query moves to the end. soft: softmax slides into the middle. q_: softmax is gone"
    k=ez(sw,1) if sw is not None else (1 if new else 0); m=ez(soft,.8) if soft is not None else 0; n=k>.5
    label(90,Y0+52,'new order' if n else 'normal order',t0,'w' if n else 'err',44,'l')
    pill(lerp(770,460,k),'key','p',t0); pill(lerp(1150+310*m,770,k),'value','out',t0); pill(lerp(460,1150,k),'query','yellow',t0)
    if k in (0,1): op(700,'×',t0); op(1045+310*m,'×',t0) if m in (0,1) else None
    if m==1: op(1010,'→',soft); pill(1080,'?' if q_ else 'softmax','gray' if q_ else 'err',soft+.6)
    if act is not None and k in (0,1): ring(460,550,act,'w' if n else 'err')
RY=lambda i:430+i*116
CXX=lambda j:570+j*220
def frame3(tq,tk,tv):
    "one number each: the queries on the left, the keys on top, the values below"
    t0=.3 if tq>0 else tq; pulse([(CXX(0)-20,377),(CXX(2)+220,377)],cue(0,'is query times')+.4,cue(0,'is query times')+2.4,TX['yellow'],14) if tq>0 else None; pulse([(CXX(0)-20,823),(CXX(2)+220,823)],cue(0,'The value comes'),cue(0,'The value comes')+2.2,TX['yellow'],14) if tq>0 else None; label(365,392,'query',t0,'yellow',42); label(548,392,'key',t0,'p',42,'r'); label(548,838,'value',t0,'out',42,'r')
    for i in range(3):
        label(265,RY(i)+66,W3[i],.1+i*.15,INK,46,'r'); bx(290,RY(i),150,100,str(QQ[i]),'yellow',56,None,tq+i*.2)
        label(CXX(i)+100,328,W3[i],.1+i*.15,INK,38); bx(CXX(i),340,200,74,str(KK[i]),'p',50,None,tk+i*.2); bx(CXX(i),786,200,74,str(VV[i]),'out',50,None,tv+i*.2)
def cells3(t,every=.8):
    for i in range(3):
        for j in range(3): bx(CXX(j),RY(i),200,100,str(QQ[i]*KK[j]),'gray',56,None,t+i*every+j*.22)
def s03(b):
    g=G_(); a=cue(0,'The normal order'); strip(0,a if g<b[1] else -1,cue(0,'is query times'))
    frame3(cue(0,'each query'),cue(0,'key and')+.2,cue(0,'value is')+.5); 
    if g<b[1]-.05: return
    q=cue(1,'So every word'); cells3(q+.1)
    for i in range(3):
        with al(ez(q+i*.8-.2,.2)*(1-ez(q+i*.8+.6,.2))): box(282,RY(i)-8,944,116,None,TX['yellow'],6,14)
    if g<b[2]-.05: label(1540,610,'one big table',cue(1,'one big'),'err',60); return
    t=cue(2,'multiplied by'); u=cue(2,'So each word gets'); s=cue(3,'But with'); h=cue(3,'the table is')
    with al(ez(t)*(1-ez(u,.4))): box(CXX(0)-10,776,660,94,None,TX['out'],6,14)
    for i in range(3): arrow((1225,RY(i)+50),(1365,RY(i)+50),u+i*.45-.2,MUT,5); bx(1385,RY(i),220,100,str(QQ[i]*17),'in',60,None,u+i*.45)
    label(1495,392,'its own mix',cue(2,'its own mix'),'in',44)
    with al(ez(s)): box(CXX(0)-10,RY(0)-8,660,348,None,TX['err'],7,14)
    label(960,910,'10 times the words: 100 times the table',h,'err',46); z=cue(3,"But this"); pulse([(560,422),(1220,422),(1220,770),(560,770),(560,422)],z-.8,z+2,TX['yellow'],15)
def s04(b):
    a,n,m,u=cue(0,'Each word first'),cue(0,"That's its"),cue(0,'All notes'),0; two=G_()>b[1]-.05; strip(1,-1,a,sw=cue(0,"the order is"))
    label(330,325,'key',a-.3,'p',42); label(590,325,'value',a-.1,'out',42); label(865,325,'note',n,'w',42)
    for i in range(3):
        y=345+i*140; label(200,y+78,W3[i],-1,INK,50,'r'); bx(230,y,200,120,str(KK[i]),'p',62,None,a-.3); label(460,y+80,'×',a+.2,INK,56); bx(490,y,200,120,str(VV[i]),'out',62,None,a-.1); label(727,y+80,'=',a+.6+i*.3,INK,56); bx(765,y,200,120,str(KK[i]*VV[i]),'w',62,None,a+.7+i*.3)
        arrow((980,y+60),(1075,545),m-.1+i*.15,TX['w'],6)
    bx(1095,345,215,400,'17','w',88,None,m+.5); label(1202,325,'memory',m+.5,'w',42)
    if not two: label(1202,850,'no query needed',m+1.3,'yellow',50); return
    q,r,z=cue(1,'Then each query'),cue(1,'The results'),cue(1,'without the big')
    label(1435,325,'query',q,'yellow',42); label(1700,325,'its own mix',r-.3,'in',42)
    for i in range(3): y=345+i*140; label(1340,y+80,'×',q+i*.3,INK,56); bx(1370,y,135,120,str(QQ[i]),'yellow',62,None,q+i*.3); label(1545,y+80,'=',q+.6+i*.3,INK,56); bx(1590,y,220,120,str(17*QQ[i]),'in',62,None,q+.7+i*.3)
    label(1590,835,'the same as before',r+.4,'in',46); k=cue(1,'So why'); pulse([(560,190),(1390,190)],k,k+2.4,TX['yellow'],15)
    with al(ez(z)):
        for i in range(3):
            for j in range(3): box(480+j*92,785+i*44,84,38,P['gray'][0],P['gray'][1],2,5)
    strike(460,775,310,150,z+.6); label(440,868,'big table',z,'err',46,'r')
def s05(b):
    if G_()<b[1]-.05:
        u,n,w,v=cue(0,'It sits'),cue(0,'and turns'),cue(0,'all the scores'),cue(0,'Only then'); strip(0,.1,None,soft=u)
        label(240,560,'saw asks',.3,'yellow',46); label(500,330,'score',-9 if 0 else .4,INK,42); label(1170,330,'weight',w+.3,'yellow',42); label(1510,330,'value',v,'out',42)
        for i,(s,p,x) in enumerate((('6','98%','5'),('0','0%','4'),('2','2%','2'))):
            y=350+i*150; bx(400,y,200,125,s,'gray',64,None,.5+i*.2); arrow((610,y+62),(700,y+62),w-.3+i*.1,MUT); arrow((960,y+62),(1050,y+62),w+.2+i*.1,MUT); bx(1065,y,210,125,p,'yellow',60,None,w+.4+i*.3); label(1342,y+80,'×',v+.2,INK,56); bx(1410,y,200,125,x,'out',64,None,v+i*.3)
        bx(710,350,240,425,'softmax','err',50,None,w-.5)
        z=cue(0,'Only then')
        for i in range(3): pulse([(605,412+i*150),(705,412+i*150)],n+.8+i*.1,n+1.6+i*.1,TX['yellow'],14); pulse([(955,412+i*150),(1055,412+i*150)],n+1.6+i*.1,n+2.4+i*.1,TX['yellow'],14); pulse([(1280,365+i*150),(1405,365+i*150)],z+1.8,z+3.2,TX['yellow'],14)
    else:
        q,r,w=cue(1,'It made all'),cue(1,'and it made'),cue(1,"Now something"); g=cue(1,'softmax has to go'); strip(0,-1,None,soft=-9,q_=G_()>g+.9); strike(1080,Y0,240,74,g+.2) if G_()<g+.9 else None
        for X,n,a,t in ((150,'job 1','weights: all positive',q),(980,'job 2','together: 100%',r)): path([(1200,285),(1200,350),(X+395,350),(X+395,402)],t-.3,TX['yellow'],5); bx(X,415,790,130,a,'yellow',52,None,t)
        # the same three weights: first above zero, then together one full bar
        for i,h in enumerate((150,18,60)):
            box(385+i*120,790-h*ez(q+.5+i*.2),90,h*ez(q+.5+i*.2),P['yellow'][1],None,0,6)
        line([(360,792),(740,792)],MUT,5,ez(q+.3))
        x=1040; z=ez(r+.5,1.2); j=cue(1,'two jobs')
        with al(ez(j)): [box(X,415,790,130,None,LINE,3,12,[12,10]) for X in (150,980)]
        with al(ez(r+.3)): box(x,680,680,90,LINE,None,0,10)
        for i,s in enumerate((.66,.08,.26)): W=680*s*z; z>.02 and box(x,680,max(4,W-5),90,(P['yellow'][1],TX['yellow'],'#8D7B2C')[i],None,0,8); x+=W
        label(960,895,'who does these jobs now?',w,'err',52)
    pulse([(300,905),(1620,905)],b[1]+9.5,b[1]+11.5,TX['yellow'],12)
def chain(y,name,items,c):
    "items: (text, color, t); an operator is (text, t)"
    label(90,y+80,name,items[0][-1],c,46,'l'); x=290; n=sum(len(i)==3 for i in items); m=len(items)-n; w=(1540-m*70)/n
    for i in items:
        if len(i)==3: bx(x,y,w,130,i[0],i[1],46,None,i[2]); x+=w
        else: label(x+35,y+84,i[0],i[1],INK,52,w=68); x+=70
def s06(b):
    g=G_()
    if g<b[1]-.05:
        f=lambda x:math.exp(x) if x<0 else x+1; strip(0,-1,None,soft=-9,q_=True); e,w,o,n=cue(0,'Queries and'),cue(0,'simple curve'),cue(0,'that always'),cue(0,"It's called")
        with al(ez(.2)): ring(460,550,.2,'p')
        F=chart(230,800,1130,380,'number going in','number coming out',e-.3,[('−3',0),('0',.5),('3',1)],[('0',0)]); curve([F((x+3)/6,.24*f(x)) for x in [-3+i*.1 for i in range(61)]],P['p'][1],w-.4,1.6,10)
        for k,x in enumerate((-2,2)):
            q=o-.5+k*1.6; a=F((x+3)/6,0); m=F((x+3)/6,.24*f(x)); d=F(0,.24*f(x))
            pulse([a,m,d],q,q+1.6,TX['yellow'],16)
            with al(ez(q+.8)): dot(*m,16,TX['yellow']); line([m,d],TX['yellow'],4,1,False,[12,10])
        label(1500,480,'always positive',o,'yellow',52); label(1500,620,'feature map φ',n,'p',58)
    else:
        L=g>b[2]-.05; z=lambda q:-1 if L else q; t=b[1]+.1; d=z(cue(1,'divide by')); q=z(b[1]+.7)
        chain(235,'normal',[('query','yellow',z(t)),('×',z(t)),('key','p',z(t)),('→',z(t)),('softmax','err',z(t)),('→',z(t)),('×',z(t)),('value','out',z(t))],'err'); strike(1060,235,315,130,z(t+.3))
        chain(560,'new',[('φ(key)','p',q),('×',q),('value','out',q),('×',q+.2 if q>0 else q),('φ(query)','yellow',q+.2 if q>0 else q),('÷',d),('total','yellow',d)],'w')
        label(858,460,'job 1: the feature map φ',q,'p',46,w=900); label(1663,460,'job 2: divide',d,'yellow',46,w=330); arrow((640,482),(500,548),q+.3,TX['p'],5); arrow((1070,482),(1215,548),q+.3,TX['p'],5); arrow((1663,482),(1663,548),d+.2,TX['yellow'],5)
        if L: u,v=cue(2,'Key times'),cue(2,'and the query'); path([(300,710),(300,740),(1015,740),(1015,710)],u,TX['w'],7,False); label(657,810,'first: the memory',u+.3,'w',50); path([(1105,710),(1105,740),(1417,740),(1417,710)],v,TX['yellow'],7,False); label(1261,810,'last: the query',v+.2,'yellow',50); k=cue(2,'What does'); pulse([(456,540),(1261,540)],k,k+2.4,TX['w'],15)
NT=(15,0,2,6); ST=(15,15,17,23)
def s07(b):
    a,o=cue(0,'one word at'),cue(0,'The old words'); s,n,k=cue(1,'So one memory'),cue(1,'A network like'),cue(1,'How much'); e=max(.9,(o-a)/4)
    for i,w in enumerate(W3+('it',)):
        x=300+i*390; q=a+i*e; dim=1-.6*ez(o+i*.2)*(i<3)
        with al(dim): bx(x,740,250,105,w,'in',50,None,q)
        arrow((x+125,732),(x+125,672),q+.1,TX['w'],6); bx(x+35,570,180,95,'+ '+str(NT[i]),'w',48,None,q+.25); arrow((x+125,562),(x+125,462),q+.4,TX['w'],6); bx(x,325,250,130,str(ST[i]),'w',64,None,q+.55)
        if i<3: arrow((x+260,390),(x+380,390),q+.8,TX['w'],7)
    label(270,405,'memory',-9 if G_()>.2 else .1,'w',44,'r'); label(270,632,'note',-9 if G_()>.2 else .1,'w',44,'r'); label(270,805,'word',-9 if G_()>.2 else .1,'in',44,'r')
    pulse([(300,310),(1720,310)],s+.3,s+3,TX['yellow'],16); pulse([(300,470),(1720,470)],k-1,k+2,TX['yellow'],16)
    label(300,265,'one memory, carried along',s,'yellow',48,'l'); label(960,905,'recurrent neural network (RNN)',n,'yellow',50)
def s08(b):
    if G_()<b[1]-.05:
        m,l,z=cue(0,'each new word'),cue(0,'With linear'),cue(0,'every new word costs')
        label(480,260,'normal attention',.2,'err',50); label(1400,260,'linear attention',l,'w',50)
        for k,(X,c_,t) in enumerate(((130,'err',m),(1050,'w',l+.6))):
            line([(X-20,800),(X+720,800)],MUT,4,ez(t-.3 if k else .1)); label(X+350,870,'new words',t if k else .3,INK,42)
            for i in range(8):
                for j in range(i+1 if k==0 else 1):
                    with al(ez(t+.2+i*(.5 if k==0 else .3)+j*.03,.25)): box(X+i*88,745-j*58,74,50,P[c_][1],None,0,7)
        label(290,420,'work',m+.3,'err',46); label(1400,640,'always the same',z,'w',48)
        p=cue(0,'Is there'); pulse([(1050,690),(1770,690)],p-.6,p+1.6,TX['yellow'],15)
    else:
        t,w,s=cue(1,'The feature'),cue(1,'the same weights'),cue(1,"In the paper's"); label(480,260,'softmax',.1,'err',50); label(1400,260,'feature map',t,'p',50)
        vbars(240,680,(.98,.004,.02),W3,'err',b[1]+.3,130,50,330,1,['98%','0%','2%'],44); vbars(1160,680,(.75,.004,.25),W3,'p',w,130,50,330,1,['75%','0%','25%'],44)
        label(960,440,'≠',w+.4,'yellow',110); label(480,830,'fewer mistakes',cue(1,'softmax still'),'out',50); label(1400,830,'more mistakes',cue(1,'fewer mistakes'),'err',50); label(960,830,'speech test',s,INK,44); k=cue(1,"In the end"); pulse([(240,764),(1700,764)],k-.8,k+2,TX['yellow'],15)
        note('Weights: the word saw from our example. Speech test: Section 4.3, Table 3. There, softmax was also much slower.')
def s09(b):
    m,o,k=cue(0,'one for the'),cue(0,'and one that'),cue(0,'adds up'); n,v,kk=cue(1,'A new word'),cue(1,'Its key times'),cue(1,'Its key alone'); q,d,f=cue(2,'Then its query'),cue(2,'The first is'),cue(2,"and that's"); r=cue(3,'the same step')
    yt,ym,yb=300,555,810; 
    for y in (yt,yb):
        with al(ez(.05)): box(90,y-60,330,120,None,LINE,3,12,[12,10])
    bx(90,yt-60,330,120,'notes: s','w',50,None,m); bx(90,yb-60,330,120,'keys: z','p',50,None,o)
    if G_()>b[1]-.05:
        bx(90,ym-55,200,110,'word','in',46,None,n); arrow((298,ym),(352,ym),v-.5,TX['in'],6)
        bx(365,ym-50,180,100,'φ(key)','p',42,None,v-.2); label(575,ym+18,'×',v+.3,INK,52); bx(605,ym-50,180,100,'value','out',42,None,v+.4)
        path([(695,ym-58),(695,yt+48)],v+.9,TX['w'],7); 
        with al(ez(v+.7)): dot(695,yt,40,P['yellow'][1]); text(695,yt+19,'+',58,BG,1,an='c')
        arrow((430,yt),(648,yt),v+.8,TX['w'],7); arrow((742,yt),(885,yt),v+1.2,TX['w'],7); bx(900,yt-60,280,120,'new s','w',50,None,v+1.4)
        path([(455,ym+58),(455,yb-100),(695,yb-100),(695,yb-48)],kk,TX['p'],7)
        with al(ez(kk+.3)): dot(695,yb,40,P['yellow'][1]); text(695,yb+19,'+',58,BG,1,an='c')
        arrow((430,yb),(648,yb),kk+.4,TX['p'],7); arrow((742,yb),(885,yb),kk+.7,TX['p'],7); bx(900,yb-60,280,120,'new z','p',50,None,kk+.9)
    if G_()>b[2]-.05:
        bx(900,ym-50,280,100,'φ(query)','yellow',44,None,q); arrow((1040,ym-58),(1040,yt+68),q+.5,TX['yellow'],7); arrow((1040,ym+58),(1040,yb-68),q+.7,TX['yellow'],7)
        path([(1190,yt),(1420,yt),(1420,ym-58)],d,TX['w'],7); path([(1190,yb),(1420,yb),(1420,ym+58)],d+.5,TX['p'],7)
        with al(ez(d+.4)): dot(1420,ym,48,P['yellow'][1]); text(1420,ym+23,'÷',66,BG,1,an='c')
        arrow((1480,ym),(1565,ym),f,TX['in'],7); bx(1580,ym-60,250,120,'output','in',46,None,f+.2)
        for y,Y,c in ((yt,yt-85,'w'),(yb,yb+85,'p')): s=-1 if y==yt else 1; pulse([(1040,y+s*62),(1040,Y),(255,Y),(255,y+s*62)],r+.3,r+2.6,TX[c],15); path([(1040,y+s*64),(1040,Y),(255,Y),(255,y+s*66)],r,TX[c],6)
        label(1625,yb+10,'next word: again',r+.4,'yellow',42,w=380)
        k=cue(3,"That's why"); [pulse([(1040,y-m*62),(1040,y-m*85),(255,y-m*85),(255,y-m*62)],k,k+3.2,TX['yellow'],15) for y,m in ((yt,1),(yb,-1))]
def s10(b): short([('softmax goes: a feature map and a division do its jobs','p',.2),('key × value first, into one memory','w',cue(0,'So key')),('it never gets larger','yellow',cue(0,'And it never'))])
