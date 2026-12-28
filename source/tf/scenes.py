import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
sys.path.append('/home/stickbot/Downloads/research-videos/source'); from qkv import qkv,sentence
color('orange','#3D2A14','#F0A04B','#FFC98A'); color('blue','#17323F','#7CC4E8','#A9DDF5'); color('yellow','#38330F','#E3DA6A','#F1EB9C'); color('pink','#3F2632','#F0A0B8','#F8C2D2')   # as in Figure 1: orange attention, blue network, yellow add and normalize, pink words, green output
QC,KC,VC,RC='blue','orange','green','purple'
CH=['1 Introduction','3.2 Attention','3.5 Word order','3 The model','4 A closer look','5 Training','6 Results']
kit.FIGPRE=''; kit.SEC={0:'#DDE1E8',1:TX['orange'],2:TX['pink'],3:TX['blue'],4:TX['purple'],5:TX['green'],6:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','One word after another'),'s02':(0,'Section 1','All at once'),'s03':(1,'Section 3.2','What does “it” mean?'),'s04':(1,'Section 3.2','Query, key and value'),'s04a':(1,'Section 3.2','Why a key and a value?'),'s04b':(1,'Section 3.2','Every word has all three'),'s05':(1,'Section 3.2.1','Comparing: query × key'),'s06':(1,'Section 3.2.1','Mixing the values'),'s07':(1,'Section 3.2.1','Why divide?'),'s07a':(1,'Section 3.2.1','The whole attention'),'s08':(1,'Section 3.2.1','In the code'),'s09':(1,'Section 3.2.2','Eight looks at once'),
's10':(2,'Section 3.5','Where is the word?'),'s11':(3,'Section 3','The encoder reads'),'s12':(3,'Section 3','The decoder writes'),'s13':(3,'Section 3','No peeking'),'s14':(3,'Section 3','Word by word'),'s15':(5,'Section 5','Training'),'s16':(6,'Section 6.1','Better translations'),'s17':(6,'Section 6.3','Not only translation'),'s18':(4,'Section 4','Looking inside'),'s19':(4,'Section 4','The price'),'s20':(6,'Section 7','In short')}
FIG={'s05':'Drawn from Equation 1','s06':'Drawn from Equation 1','s07a':'Paper: Figure 2','s09':'Paper: Figure 2','s11':'Section 3.1, Figure 1','s12':'Section 3.1, Figure 1','s13':'Section 3.2.3, Figure 2','s16':'Paper: Table 2','s17':'Paper: Table 4','s18':'Paper: Figures 3 and 4','s19':'Paper: Table 1'}
G_=lambda:kit.G.T
def sweep(P_,t,d=2.4,c='yellow'): pulse(P_,t,t+d,TX[c],15)
def s00(b):
    title_slide(b[0],['Attention Is All','You Need'],['The Transformer'],'Vaswani, Shazeer, Parmar, Uszkoreit, Jones, Gomez, Kaiser, Polosukhin','Google Brain, Google Research, University of Toronto  ·  2017',[('Paper','arxiv.org/abs/1706.03762'),('Code','github.com/tensorflow/tensor2tensor')])
    P_=[(1400+i*110,250+(i%2)*70) for i in range(4)]
    for i,a in enumerate(P_):
        for z in P_[i+1:]: line([a,z],P['orange'][1],4)
    for p in P_: dot(*p,24,P['pink'][1])
def s01(b):
    W_=['The','cat','saw','the','milk,','so']; X=words(170,650,W_,.1,'pink',240,90)
    for i,x in enumerate(X):
        t=cue(0,'one word')+i*.55
        with al(ez(t)): box(x-95,380,190,130,P['gray'][0],P['gray'][1],4,14); text(x,440 if i==0 else 457,f'step {i+1}',36,INK,1,an='c'); i==0 and text(x,484,'memory',30,MUT,2,an='c')
        arrow((x,640),(x,518),t); 
        if i: arrow((X[i-1]+100,445),(x-102,445),t-.1)
    label(960,280,'slow: each step waits',cue(1,"It's slow"),'yellow',46); 
    u=cue(1,'the first words')
    for i,x in enumerate(X):
        with al(ez(u+i*.12)): h=80*(1-i/6.3); box(x-60,850-h,120,h,P['pink'][1],None,0,6)
    label(960,895,'how much of the first word is left',u+.4,'pink',34); note('The pink bars are a sketch.') if False else None
    for z,d in ((cue(1,'because they pass'),2.6),(cue(1,"This paper"),2.4)): sweep([(170,350),(1610,350)],z,d)
def s02(b):
    W_=['The','cat','saw','the','milk,','so']; X=words(170,650,W_,.1,'pink',240,90)
    for i,a in enumerate(X):
        for j,z in enumerate(X):
            if i<j: t=cue(0,'directly')+.05*(i+j); k=(j-i); h=60+k*62; curve([(a+(z-a)*m/20,645-h*math.sin(math.pi*m/20)) for m in range(21)],P['orange'][1],t,1.0,4)
    label(960,240,'attention',cue(0,'called attention'),'orange',56); label(960,840,'no word is far away  ·  all computed at the same time',cue(1,'So no'),'green',44)
    for z in (cue(1,'can be computed'),cue(1,'But how')): sweep([(170,765),(1610,765)],z,2.4)
def s03(b):
    C=sentence(330,.1,{6:(QC,cue(0,'What does'))},cue(0,'drank'),every=.25); a=C[6]
    for z,w,n in ((C[1],'the cat, or','cat?'),(C[4],'or the milk','milk?')):
        t=cue(0,w); path([(a,440),(a,540),(z,540),(z,440)],t,TX[QC],7); label(z,610,n,t+.4,QC,52)
    label(960,790,'“it” has to look at the other words',cue(0,'To translate'),'yellow',54); note('The sentence is an example.')
    for z,x in ((cue(0,'the model has'),C[4]),(cue(0,'But how'),C[1])): sweep([(a,440),(a,540),(x,540),(x,440)],z,2)
def s04(b):
    t=dict(sent=-1,it=-1,next=-1,q=cue(0,'which living'),k=(cue(1,'Cat says'),cue(1,'Saw says'),cue(1,'Milk says')),cmp=b[2]+.1,p=(cue(2,'so it gets'),cue(2,'and saw'),cue(2,'Milk and')),v=cue(3,"That's the content"),mix=cue(3,'so the word'))
    qkv(t,QC,KC,VC,RC); note('A picture in words. The small words are left out below.')
    sweep([(130,345),(1350,345)],b[1]+.1,2.8)
    for z in (cue(3,'mostly the cat')+.8,cue(3,'both a key')): sweep([(1330,845),(1830,845)],z,2)
    sweep([(110,575),(1265,575)],cue(1,'These labels'),2.2); sweep([(110,676),(1265,676)],b[3]-1.2,2.2)
def s04a(b):
    R=[('query',QC,'your question','',(0,'Think of')),('key',KC,'the label on the shelf','CATS',(0,'A label')),('value',VC,'what is inside','Cats sleep a lot …',(1,'You take what'))]
    for i,(n,c,d,q,w) in enumerate(R):
        t=.1 if i==0 else cue(*w); x=90+i*600; bx(x,215,540,95,n,c,54,None,t); label(x+270,850,d,t+.3,c,46,w=560)
        with al(ez(t+.2)):
            if i==0: dot(x+270,455,62,P[c][1]); box(x+165,535,210,150,P[c][1],None,0,60); box(x+60,715,420,70,P[c][0],P[c][1],3,30); text(x+270,762,'Which animal is it?',34,INK,1,an='c')
            if i==1:
                for k in range(6): m=k==3; box(x+70+k*68,400+(k%3)*18,58,370-(k%3)*18,P[c][1] if m else P['gray'][0],P[c][1] if m else LINE,3,4)
                box(x+232,360,142,58,P[c][0],P[c][1],3,8); text(x+303,400,'animals',32,INK,1,an='c'); line([(x+50,776),(x+490,776)],MUT,6)
            if i==2:
                for q_ in (0,1): box(x+50+q_*222,400,218,340,P[c][0],P[c][1],4,8); [line([(x+75+q_*222,455+m*46),(x+243+q_*222,455+m*46)],TX[c],5) for m in range(6)]
    for z in (cue(1,"That's the value"),cue(1,"And “it”")): sweep([(1300,790),(1820,790)],z+.2,2)
    sweep([(110,799),(610,799)],cue(0,'the query'),2)
    for z in (cue(0,'find the book'),cue(1,'take the label')): sweep([(740,795),(1180,795)],z,2.2)
def cells(x,y,V,c,t,w=78,h=78,sz=40,g=8,every=.06):
    for k,v in enumerate(V): bx(x+k*(w+g),y,w,h,str(v),c,sz,None,t+k*every)
def s04b(b):
    if G_()<b[1]-.05:
        N=(('cat',),('saw',),('milk',),('it',))
        for i,(n,) in enumerate(N):
            x=130+i*430; t=.1+i*.12; bx(x,230,370,105,n,'gray',54,None,t)
            for k,(q,c,w) in enumerate((('query',QC,'its own query'),('key',KC,'its own key'),('value',VC,'its own value'))): bx(x,375+k*125,370,105,q,c,46,None,cue(0,w)+i*.12)
        sweep([(130,752),(1790,752)],cue(0,'its own value')+.9,1.6)
        label(960,840,'all words ask at the same time',cue(0,'So all words'),'yellow',52)
    else:
        t,u=cue(1,'every word is a list'),cue(2,"This list"); bx(90,470,200,110,'cat','gray',54,None,b[1]+.05); arrow((300,525),(380,525),t-.2)
        for k,v in enumerate((3,1,0,5)): bx(395,350+k*90,110,80,str(v),'gray',42,None,t+k*.1)
        label(450,770,'the word as numbers',t+.4,'gray',38,w=420)
        for i,(q,c,w,V) in enumerate((('query',QC,'The first',(1,0,2,1)),('key',KC,'the second',(2,2,0,0)),('value',VC,'the third',(9,1,4,7)))):
            y=245+i*215; q_=u+i*.25; arrow((520,525),(700,y+75),q_,TX[c],5)
            for m in range(4):
                for n in range(4):
                    with al(ez(q_+.2)): box(715+n*40,y+m*40,36,36,P[c][0],P[c][1],2,4)
            t2=cue(2,w); arrow((890,y+78),(985,y+78),t2-.1,TX[c],5); cells(1000,y+35,V,c,t2); label(1370,y+92,q,t2+.2,c,50,'l')
        for z,y in ((cue(2,'So how'),268),(cue(2,'query compared'),483)): sweep([(1000,y+(100 if y<300 else -8)),(1600,y+(100 if y<300 else -8))],z+.2,1.8)
        label(795,890,'three tables, learned in training',cue(2,'The model learns'),'yellow',42,w=900); note('The numbers are an example.')
D3=[('cat',6,3,'84%',.844),('saw',0,0,'4%',.042),('milk',2,1,'11%',.114)]
def flowtop(k,t=-1):
    "the whole formula as a small label. k: how many steps are lit"
    F=[('query',QC),('×',None),('key',KC),('→',None),('÷ 2','gray'),('→',None),('softmax','yellow'),('→  ×',None),('value',VC)]; x=560; n=0
    for q,c in F:
        w=tw(q,34,1)+(40 if c else 24); n+=1 if c else 0; on=(n<=2 or n<=k) 
        with al(1 if on else .25):
            if c: box(x,196,w,58,P[c][0],P[c][1],3,10); text(x+w/2,236,q,34,INK,1,an='c')
            else: text(x+w/2,238,q,36,INK,1,an='c')
        x+=w
def s05(b):
    if G_()<b[1]-.05:
        sweep([(620,550),(1310,550)],cue(0,'number by'),1.8); sweep([(620,675),(940,675)],cue(0,'everything up')+.1,1.2); flowtop(2); t,u=cue(0,'You multiply'),cue(0,'and add'); 
        for y,n,V,c in ((300,'query of “it”',(2,1,0,0),QC),(420,'key of “cat”',(2,2,0,0),KC)): label(560,y+62,n,.1 if c==QC else .3,c,46,'r'); [bx(620+k*180,y,150,90,str(v),c,50,None,.2+k*.05) for k,v in enumerate(V)]
        for k,v in enumerate((4,2,0,0)):
            label(600,632,'multiply',t,'gray',42,'r'); bx(620+k*180,570,150,90,str(v),RC,50,None,t+.2+k*.3)
            if k: label(605+k*180,632,'+',u,sz=48)
        arrow((960,680),(960,735),u+.4); bx(810,745,300,120,'6',RC,70,None,u+.6); label(1160,825,'high score: a good fit',cue(0,'If they'),'green',46,'l'); note('The numbers are an example.')
    else:
        g=3 if G_()<b[2]-.05 else 4; flowtop(g); t,d,m=b[1]+.1,cue(1,'The scores are divided'),cue(2,'softmax')
        for x,q,w in ((330,'',0),(760,'score',t),(1110,'÷ 2',d),(1540,'weight',m)): q and label(x,310,q,w,'gray',40)
        for i,(n,a,z,q,v) in enumerate(D3):
            y=335+i*165; bx(200,y,300,125,n,KC,50,None,t); arrow((515,y+62),(665,y+62),t+.2,TX[QC],5); bx(680,y,160,125,str(a),RC,60,None,t+.4+i*.25); arrow((850,y+62),(1020,y+62),d,MUT,5); bx(1030,y,160,125,str(z),'gray',60,None,d+.3+i*.2)
            with al(ez(m+.4+i*.3)): box(1340,y+18,330*v*ez(m+.4+i*.3,.7),90,P['yellow'][1],None,0,8); text(1340+330*v+18,y+80,q,50,TX['yellow'],1)
        if g==4: [sweep([(1800,340),(1800,780)],cue(2,z)+.1,2.2) for z in ('The results','Their job comes')]
        if g==3: label(960,880,'“it” asks, the three words answer',b[1]+.3,'yellow',44); sweep([(1215,340),(1215,780)],cue(1,'to keep them'),2)
        else:
            for X,n,q,w in ((330,'softmax, job 1:','all positive','It makes every'),(1010,'softmax, job 2:','add up to 100%','And it makes')): t=cue(2,w); label(X,880,n,t,'yellow',40,'l'); label(X+320,880,q,t+.2,'green',40,'l')
        note('2 is the square root of 4, the length of the key. The shares are rounded.')
    if G_()<b[1]-.05: [sweep([(810,882),(1110,882)],cue(0,z),1.8) for z in ('the result is',"That's the score")]
def s06(b):
    flowtop(5); C=['#7DB56E','#D6B4F0','#8FC7E8']
    for i,(n,a,d,s,v) in enumerate(D3):
        y=290+i*190; t=[cue(0,'a lot of'),cue(0,'almost nothing'),cue(0,'a little')][i]; bx(90,y,330,130,n,VC,48,'value',.1+i*.15); label(560,y+85,s,.3+i*.15,'yellow',52)
        for k in range(6):
            with al(ez(.5+i*.1)): box(680+k*64,y+35,54,62,C[i],None,0,6)
        line([(1080,y+66),(1330,480)],C[i],max(4,60*v),ez(t,.8))
    u=cue(0,'That mix')
    with al(ez(u)): box(1350,380,460,200,P[RC][0],P[RC][1],5,16); text(1580,465,'“it”',64,INK,1,an='c'); text(1580,532,'now mostly the cat',36,INK,an='c')
    x=1360
    for i,(n,a,d,s,v) in enumerate(D3):
        with al(ez(u+.4)): box(x,610,440*v,50,C[i],None,0,4)
        x+=440*v
    for z in (cue(0,'content of'),cue(0,"One detail")): sweep([(1360,700),(1800,700)],z,2)
def s07(b):
    A=[.980,.002,.018]; Z=[.844,.042,.114]; L_=[.999,.0,.001]
    q=ez(cue(0,'almost everything')-.6,1.2)
    L,R2=two(('without dividing','red',.1),('with dividing','green',cue(1,'Dividing')))
    for i in range(3):
        x=190+i*240; v=lerp(A[i],L_[i],q); 
        with al(ez(.3+i*.15)): box(x,740-v*400,180,max(4,v*400),P['red'][1],None,0,8); text(x+90,785,D3[i][0],34,INK,1,an='c')
        with al(ez(cue(1,'Dividing')+.2+i*.15)): v=Z[i]; box(x+890,740-v*400,180,v*400,P['green'][1],None,0,8); text(x+980,785,D3[i][0],34,INK,1,an='c')
    label(515,885,'one word takes everything',cue(0,'almost everything'),'red',38); label(1405,885,'balanced shares',cue(1,'balanced')-.5,'green',38); note('The numbers are only an example.',922)
    for z in (cue(1,'balanced'),cue(1,"The paper")): sweep([(1000,350),(1800,350)],z+.4,2.2)
    sweep([(150,350),(330,350)],cue(0,'the scores get'),1.6,'red'); sweep([(420,650),(850,650)],cue(1,'can hardly'),2.4,'red')
    sweep([(420,650),(850,650)],b[1]-1.4,2,'red')
def s07a(b):
    X=560; H=dict(m1=708,d=600,mask=492,sm=384,m2=276); q1,k1,m1=cue(0,'Queries'),cue(0,'and keys'),cue(0,'and they are'); d,sm=cue(1,'the scores'),cue(1,'And softmax'); v,m2=cue(2,'the values'),cue(2,'They are'); mk=cue(3,'the mask')
    with al(.45*ez(.1)*(1-ez(d-.4))): text(1180,330,'bottom to top',44,INK,1); line([(1130,420),(1130,270)],INK,6,1,True)
    bx(X-280,840,260,72,'queries',QC,42,None,q1); bx(X+20,840,260,72,'keys',KC,42,None,k1); arrow((X-150,838),(X-150,788),m1-.2,TX[QC],5); arrow((X+150,838),(X+150,788),m1-.2,TX[KC],5)
    R=[('m1','multiply',RC,'comparing',m1,cue(0,"That's the")),('d','divide','yellow','keeps the scores small',d,cue(1,'to keep')),('sm','softmax','green','makes the weights',sm,cue(1,'turns them')),('m2','multiply',RC,'mixing',m2,cue(2,"That's the"))]
    for n,s,c,e,t,u in R: bx(X-280,H[n],560,76,s,c,42,None,t); label(1180,H[n]+53,e,u,TX[c],48,'l')
    bx(X-280,H['mask'],560,76,'mask','pink',42,None,mk); label(1180,H['mask']+53,'hides some words',cue(3,'It hides'),'pink',48,'l')
    arrow((X,706),(X,680),d-.1,INK,5); arrow((X,382),(X,356),m2-.1,INK,5)
    if G_()<mk: arrow((X,598),(X,464),sm-.2,INK,5)
    else: arrow((X,598),(X,572),mk,INK,5); arrow((X,490),(X,464),mk,INK,5)
    bx(X+330,840,220,72,'values',VC,42,None,v); path([(X+440,838),(X+440,314),(X+286,314)],m2-.3,TX[VC],6); arrow((X,274),(X,212),cue(2,"That's the")+.5,INK,5); label(X+30,244,'new content of each word',cue(2,"That's the")+.7,'gray',36,'l')
    for z in (cue(3,'Only the part'),cue(3,'so it comes'),cue(3,'How does')): sweep([(245,870),(245,250)],z,2.4)
def s08(b):
    n0=[i+1 for i,l in enumerate(open('src_code/common_attention.py')) if l.startswith('def scaled_dot_product_attention_simple')][0]
    a,w,m=b[1]+.1,b[2]+.1,b[3]+.1; R_=[(n0,n0)]
    if G_()>a: R_.append((6093,6093 if G_()<a+1.2 else 6094))
    if G_()>w: R_.append((6097,6097))
    if G_()>m: R_.append((6101,6101))
    cf('common_attention.py',90,205,1740,R_,[((6093,6094),a,w),((6097,),w,m),((6101,),m,99)],sz=26)
    X=(90,680,1270); W_=560; y=690
    with al(ez(.2)): [box(x,y,W_,205,None,LINE,2,12) for x in X]
    for k,(s_,t) in enumerate((('compare',cue(1,'queries times')),('weights',cue(2,'into weights')),('mix',cue(3,'mixes the')))):
        with al(ez(t)): box(X[k],y,W_,205,NEU,(P[RC][1],P['yellow'][1],P[RC][1])[k],3,12); text(X[k]+W_/2,y+48,s_,40,(TX[RC],TX['yellow'],TX[RC])[k],1,an='c')
        with al(ez(t+.3)):
            if k==0: [box(X[0]+70+i*42,y+100,36,60,P[QC][1],None,0,4) for i in range(4)]; text(X[0]+280,y+146,'×',48,INK,1,an='c'); [box(X[0]+325+i*42,y+100,36,60,P[KC][1],None,0,4) for i in range(4)]
            if k==1: [box(X[1]+120+i*115,y+185-h,90,h,P['yellow'][1],None,0,4) for i,h in enumerate((112,8,18))]
            if k==2: [box(X[2]+60+q,y+110,v,50,c_,None,0,4) for q,v,c_ in ((0,370,'#7DB56E'),(370,20,'#D6B4F0'),(390,50,'#8FC7E8'))]
        if k: arrow((X[k]-28,y+100),(X[k]-4,y+100),t,MUT,5)
    z=cue(3,"But one look"); sweep([(90,664),(1830,664)],z-.3,2.8); sweep([(90,664),(1830,664)],cue(1,'The division'),2.8)
    note('From the authors’ code: tensor2tensor/layers/common_attention.py, shortened. The bias in the original is the mask.',935)
    sweep([(90,430),(1830,430)],.5,2.8)
def s09(b):
    N=['grammar','refers to','next word','…','…','…','…','…']
    for i in range(8):
        x=110+i*215; t=(.1 if i==0 else cue(0,'eight')+i*.4); on=i<2 and kit.G.T>[cue(0,'One may'),cue(0,'another')][i]
        with al(ez(t)): box(x,240,195,250,P['orange'][0],P['orange'][1],6 if on else 3,12); text(x+97,300,f'head {i+1}',34,TX['orange'],1,an='c')
        P_=[(x+30+k*34,430) for k in range(5)]; R=random.Random(i)
        for k,p in enumerate(P_):
            with al(ez(t)): dot(*p,9,P['pink'][1])
        a,z=P_[R.randrange(3,5)],P_[R.randrange(0,2)]; curve([(a[0]+(z[0]-a[0])*m/12,424-70*math.sin(math.pi*m/12)) for m in range(13)],INK,t+.3,.6,4)
        if i<2: label(x+97,535,N[i],[cue(0,'One may'),cue(0,'another')][i],'orange',36,w=200)
    u=b[1]; 
    with al(ez(u)): box(110,640,1700,70,P['gray'][1],None,0,8); text(960,688,'512 numbers',38,BG,1,an='c')
    for i in range(8):
        with al(ez(cue(1,'shorter lists')+i*.22)): box(110+i*213.5,740,205,70,P['orange'][1],None,0,8); text(212+i*213.5,787,'64',36,BG,1,an='c')
    label(960,870,'8 × 64 = 512: about the same cost',cue(1,'So all'),'green',44)
    for z in (cue(1,'But one'),cue(1,'the order')): sweep([(110,725),(1810,725)],z,2.2)
def wave(x,y,w,f,c,t,a=34): curve([(x+w*i/60,y-a*math.sin(6.283*f*i/60)) for i in range(61)],c,t,1.4,5)
def s10(b):
    X=words(130,240,['cat','saw','milk'],.1,'pink',220,90); Z=words(1130,240,['milk','saw','cat'],.5,'pink',220,90); label(978,295,'or',.5,sz=40)
    t=cue(0,'its own pattern')
    sweep([(130,370),(820,370)],cue(0,'cat saw'),1.6); sweep([(1130,370),(1820,370)],cue(0,'milk saw'),1.6); sweep([(130,370),(1820,370)],cue(0,'words are handled'),1.8)
    for i,f in enumerate((.9,2,4.5)): wave(420,470+i*95,1300,f,[P['orange'][1],P['blue'][1],P['green'][1]][i],t+i*.3)
    label(90,560,'position',t,sz=38,an='l')
    for k in range(7):
        x=420+1300*(k+.5)/7
        with al(ez(t+1+k*.1)): line([(x,420),(x,700)],LINE,2,1,False,[6,8]); text(x,745,str(k+1),36,INK,1,an='c')
    u=b[1]; bx(420,780,250,90,'word','pink',40,None,u); label(710,840,'+',u+.2,sz=60); bx(750,780,300,90,'position','orange',40,None,u+.2); label(1090,840,'=',u+.5,sz=60); bx(1130,780,600,90,'word at position 7','purple',40,None,cue(1,'Now'))
    for z in (cue(1,'at position one'),cue(1,'So how')): sweep([(420,902),(1730,902)],z,2.4)
def col(x,parts,t,w=360,h=66,g=22,y0=770):
    "one layer, bottom to top: (name, color, t). returns top y"
    y=y0
    for n,c,tt in parts:
        with al(ez(tt)): box(x,y-h,w,h,P[c][1],None,0,10); text(x+w/2,y-h/2+13,n,fit(n,w-20,34,1),BG,1,an='c')
        with al(ez(tt+.2)): box(x,y-h-38,w,34,P['yellow'][1],None,0,6); text(x+w/2,y-h-13,'add & normalize',25,BG,1,an='c')
        y-=h+38+g
    return y
def s11(b):
    t=.1; label(560,896,'original sentence',.2,'pink',38); bx(380,797,360,50,'words + positions','pink',30,None,.2)
    with al(ez(cue(0,'six layers')-.4)): box(330,455,460,330,None,INK,4,18)
    label(860,560,'× 6',cue(0,'six layers'),sz=64,an='l')
    y=col(380,[('attention','orange',cue(0,'attention')),('small network','blue',cue(0,'small network'))],0)
    arrow((560,452),(560,390),cue(0,'small network')+.6); label(560,360,'meaning of the sentence',cue(0,'small network')+.8,'purple',38)
    u=cue(1,'shortcut')
    for yy in (775,645): path([(560,yy+6),(352,yy+6),(352,yy-91),(376,yy-91)],u,TX['green'],6)
    label(1400,420,'attention:',cue(0,'attention'),'orange',44,w=760); label(1400,475,'words exchange information',cue(0,'attention')+.3,sz=38,w=760); label(1400,580,'small network:',cue(0,'small network'),'blue',44,w=760); label(1400,635,'each word by itself',cue(0,'small network')+.3,sz=38,w=760); label(1400,745,'shortcut: input + result',u,'green',44,w=760)
    for z in (cue(1,'The input is'),cue(1,'And who')): [sweep([(560,yy+6),(352,yy+6),(352,yy-91),(376,yy-91)],z,2.2,'green') for yy in (775,645)]
    sweep([(1090,520),(1720,520)],cue(0,'that works'),2.2)
    sweep([(380,772),(740,772)],cue(0,'the encoder'),2,'pink'); sweep([(380,772),(740,772)],cue(0,'original')+.3,1.8,'pink')
def s12(b):
    with al(ez(.1)): box(120,470,330,300,None,P['gray'][1],3,16); text(285,630,'encoder ×6',42,TX['gray'],1,an='c')
    label(810,896,'translation so far',.3,'pink',38); bx(630,797,360,50,'words + positions','pink',30,None,.2)
    with al(ez(cue(0,'six layers')-.3)): box(580,340,460,445,None,INK,4,18)
    label(1065,570,'× 6',cue(0,'six layers'),sz=60,an='l')
    a=cue(0,'its own words'); z=cue(0,'then at'); col(630,[('attention: own words','orange',a),('attention: encoder','orange',z),('small network','blue',z+.8)],0)
    path([(285,466),(285,400),(520,400),(520,620),(626,620)],z,P['purple'][1],8); k=cue(1,'the queries'); label(1090,650,'keys and values',cue(1,'The keys'),KC,34,'l') if 0 else label(400,370,'keys, values',cue(1,'The keys'),KC,36); label(1065,660,'queries: from here',k,QC,36,'l') if G_()<b[2]-.1 else None
    u=b[2]; arrow((810,336),(810,300),u); bx(630,225,360,70,'next word','green',38,None,u)
    for i,(w,v) in enumerate((('Katze',.72),('Hund',.14),('Haus',.05),('…',.02))):
        y=250+i*95; tt=cue(2,'probability')+i*.2
        with al(ez(tt)): text(1390,y+45,w,38,INK,1,an='r'); box(1410,y+8,380*v*ez(tt,.6),54,P['green'][1],None,0,6); text(1420+380*v+14,y+48,f'{int(v*100)}%' if w!='…' else '',36,TX['green'],1)
    note('The probabilities are only an example.')
    for z in (cue(2,"But in training"),cue(2,"But in training")): sweep([(285,466),(285,400),(520,400),(520,620),(626,620)],z,2,'purple')
DE=['Die','Katze','sah','die','Milch']
def s13(b):
    f=cue(0,'the full'); h_=cue(1,'It hides')
    for i,w in enumerate(DE):
        label(560+i*180+80,262,w,.1+i*.3,'pink',40,w=170); label(520,355+i*110,w,f+i*.35,'pink',40,'r')
        for j in range(5):
            ok=j<=i; t=h_+i*.5 if not ok else .6
            with al(ez(f+i*.35)): box(560+j*180,292+i*110,164,96,P['orange'][1] if ok or G_()<t else P['gray'][0],None if ok else LINE,2,8)
            if not ok:
                with al(ez(t)): X,Y=642+j*180,340+i*110; line([(X-20,Y-20),(X+20,Y+20)],TX['red'],6); line([(X-20,Y+20),(X+20,Y-20)],TX['red'],6)
    label(1500,470,'may look at',cue(0,'But then'),'orange',40,'l',330); label(1500,560,'hidden',h_,'red',40,'l'); label(1010,892,'each word can only look back',cue(1,'can only'),'green',44)
    z=cue(1,'And when'); sweep([(1470,292),(1470,828)],z,2.2); sweep([(1470,292),(1470,828)],cue(0,'But then')+.3,2)
def s14(b):
    words(110,250,['The','cat','saw','the','milk'],.1,'gray',180,90); bx(1250,235,420,120,'encoder','gray',44,None,.2); bx(1250,480,420,150,'decoder','blue',48,None,.4); arrow((1085,295),(1235,295),.4); arrow((1460,360),(1460,472),.5)
    g=cue(0,'It goes on'); T_=[cue(0,'writes one'),cue(0,'writes the next'),g+.3,g+1.4,g+2.5]
    for i,w in enumerate(DE):
        t=T_[i]+.7
        with al(ez(t)): box(110+i*194,520,180,90,P['pink'][0],P['green' if G_()<t+.8 else 'pink'][1],4,10); text(200+i*194,578,w,40,INK,1,an='c')
        path([(1460,636),(1460,700+i*16),(200+i*194,700+i*16),(200+i*194,616)],t-.7,P['green'][1],5)
    a=cue(0,'adds it'); arrow((1085,565),(1235,565),a,TX['pink'],8); label(780,865,'each new word becomes input for the next',a+.2,'green',42,w=1100); z=cue(0,'So what does'); sweep([(1085,565),(1250,565)],z,1.4); sweep([(1085,565),(1250,565)],z+1.4,1.4)
def s15(b):
    pile(150,430,230,260,5,.1,.3,'pink'); label(300,750,'4.5 million pairs',cue(0,'millions'),'pink',42); label(300,805,'English – German',cue(0,'millions')+.3,sz=34)
    for i in range(8): chip(620+(i%4)*165,300+(i//4)*220,110,110,.4+i*.1,cue(0,'eight chips')+1,'purple',3)
    label(925,750,'8 GPUs',cue(0,'eight chips'),'purple',42)
    progress(1330,400,440,cue(0,'The base')-.2,cue(0,'half a day')+.3,'blue'); label(1330,370,'base: 12 hours',cue(0,'half a day'),'blue',40,'l'); progress(1330,590,440,cue(0,'the big one'),cue(0,'a few days')+1.8,'orange'); label(1330,560,'big: 3.5 days',cue(0,'a few days'),'orange',40,'l')
def s16(b):
    label(90,255,'English → German, BLEU score',.1,'gray',38,'l')
    D=[('best earlier system',26.36,'gray',cue(0,'the best earlier'),'26.4'),('Transformer, base',27.3,'blue',cue(1,'Even the base'),'27.3'),('Transformer, big',28.4,'orange',cue(0,'the big'),'28.4')]
    for i,(n,v,c,t,s) in enumerate(D):
        y=290+i*115
        with al(ez(t)): text(520,y+55,n,38,INK,1,an='r'); w=v*34; box(550,y+6,w*ez(t,.8),78,P[c][1],None,0,8); text(550+w+20,y+62,s,50,TX[c],1)
    u=cue(1,'a fraction'); label(90,690,'computing for training',u,'gray',38,'l')
    for i,(n,v,c) in enumerate((('best earlier system',77,'gray'),('Transformer, base',3.3,'blue'))):
        y=715+i*85
        with al(ez(u+i*.2)): text(520,y+48,n,34,INK,2,an='r'); box(550,y+8,v*13*ez(u+i*.2,.8),58,P[c][1],None,0,6)
    note('The earlier system is a combination of several models, with about 23 times the computing of the base model.')
    q=cue(0,'From English')
    if G_()<q:
        with al(1-ez(q-.4,.4)):
            for k,(n,W_) in enumerate((('human',DE),('model',['Die','Katze','sah','eine','Milch']))):
                t=cue(0,'human') if k==0 else .3; label(400,440+k*170,n,t,sz=44,an='r')
                for i,w in enumerate(W_):
                    hit=G_()>cue(0,'human')+.8 and i!=3; bx(440+i*250,380+k*170,230,95,w,'green' if hit else 'gray',44,None,t+i*.15)
    sweep([(550,672),(1500,672)],b[1]-1.2,2.2)
    for z in (cue(1,'of the computing'),cue(1,"And it can")): sweep([(550,703),(1550,703)],z,2.2)
def s17(b):
    N={'S':(960,280),'NP':(620,430),'VP':(1300,430),'the':(480,610),'cat':(760,610),'sat':(1160,610),'down':(1440,610)}
    for i,(a,z) in enumerate((('S','NP'),('S','VP'),('NP','the'),('NP','cat'),('VP','sat'),('VP','down'))): line([N[a],N[z]],P['purple'][1],7,ez(cue(0,'analyze')+i*.2,.4))
    for i,(k,p) in enumerate(N.items()): t=.2+i*.1 if k.islower() else cue(0,'analyze')+i*.25; bx(p[0]-95,p[1]-42,190,84,k if k.islower() else {'S':'sentence','NP':'subject','VP':'action'}[k],'pink' if k.islower() else 'purple',36,None,t)
    label(960,780,'92.7 of 100, best special system 93.3',cue(0,'almost as well'),'green',46); note('With extra training sentences. The tree is a simplified example.')
    for z,k in ((cue(0,'It does so')+.3,'cat'),(cue(0,"So what's"),'the')): sweep([N['S'],N['NP'],N[k]],z,2.2)
def s18(b):
    A=['making','the','process','more','difficult']; X=words(420,300,A,.1,'gray',210,90,{0:'orange',4:'green'} if kit.G.T>cue(0,'making') else {})
    a,z=X[0],X[4]; curve([(a+(z-a)*m/20,392+110*math.sin(math.pi*m/20)) for m in range(21)],P['orange'][1],cue(0,'difficult'),1.0,14)
    Y=words(420,650,['the','law','…','its','use'],cue(0,'In two others'),'gray',210,90,{3:'orange',1:'green'}); u=cue(0,'points to'); a,z=Y[3],Y[1]; curve([(a+(z-a)*m/20,742+90*math.sin(math.pi*m/20)) for m in range(21)],P['orange'][1],u,1.0,14); label(250,360,'many heads',.2,sz=38,w=280); label(250,710,'two heads',cue(0,'In two others'),sz=38,w=280); note('Simplified versions of the examples in the paper’s appendix.')
    for z in (cue(0,'it belongs'),cue(0,'But all')): sweep([(a+(z_-a)*m/20,742+90*math.sin(math.pi*m/20)) for z_ in (Y[1],) for m in range(21)],z+.4,2)
def s19(b):
    q=lin(.3,2.5)
    for i in range(10):
        for j in range(10):
            if q*100>i*10+j: box(150+j*50,270+i*50,44,44,P['orange'][1],None,0,4)
    label(400,840,'10 words: 100',cue(0,'every other'),'orange',44)
    t=cue(0,'So ten'); 
    with al(ez(t)): box(760,270,494,494,P['orange'][1],None,0,4); [line([(760+k*12.35,270),(760+k*12.35,764)],BG,1) for k in range(1,40)]; [line([(760,270+k*12.35),(1254,270+k*12.35)],BG,1) for k in range(1,40)]
    label(1007,840,'100 words: 10,000',cue(0,'a hundred'),'red',44,w=640)
    u=cue(0,'only at nearby')
    for i in range(10):
        for j in range(10):
            with al(ez(cue(0,'For very')+i*.12)): box(1370+j*45,290+i*45,40,40,P['gray'][0],None,0,4)   # the full table first, then only the near words light up
            if abs(i-j)<2:
                with al(ez(u+i*.05)): box(1370+j*45,290+i*45,40,40,P['green'][1],None,0,4)
    label(1595,840,'only nearby words',u,'green',40,w=460)
    q=cue(0,'And how long'); pulse([(150,905),(1770,905)],q,q+2,TX['pink'],14)
def s20(b):
    X=words(170,560,['The','cat','saw','the','milk,','so'],.1,'pink',240,90)
    for i,a in enumerate(X):
        for j,z in enumerate(X):
            if i<j: h=40+(j-i)*46; curve([(a+(z-a)*m/20,555-h*math.sin(math.pi*m/20)) for m in range(21)],P['orange'][1],.4+.08*(i+j),1.0,4)
    for i,(s,c,w) in enumerate((('query: asks',QC,'asks'),('keys: compared',KC,'compares'),('values: mixed',VC,'mixes'))): bx(260+i*480,690,440,100,s,c,46,None,cue(0,w))
    label(960,870,'arxiv.org/abs/1706.03762',b[1]+.5,TEAL,40)
    sweep([(260,825),(1660,825)],cue(0,'Eight looks'),2.6); sweep([(260,825),(1660,825)],b[1]-1,2.4)