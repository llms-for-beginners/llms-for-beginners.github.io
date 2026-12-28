import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
from qkv import qkv,sentence
color('red','#431D20','#D9484C','#F79A9A'); color('blue','#1B2D57','#4274DE','#9DBDF9'); color('orange','#45300F','#DB8B2E','#F7BE7A'); color('green','#1C3A20','#4E9A4B','#97DB93'); color('purple','#33284F','#8A6BD1','#C8B5F5')   # red = normal attention and blue = linear, as in the paper; orange keys, green values, purple the sums
CH=['1 Introduction','3.2 Change the order','3.3 Only look back','3.4 It is an RNN','4 Results','5 Conclusion']
kit.SEC={0:'#DDE1E8',1:TX['blue'],2:TX['orange'],3:TX['purple'],4:TX['green'],5:TX['yellow']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Why long texts are slow'),'s02':(0,'Section 3.1','How attention works'),'s03':(1,'Section 3.2','Two orders, same result'),'s04':(1,'Section 3.2','Softmax is in the way'),'s05':(1,'Section 3.2','What softmax does'),'s06':(1,'Section 3.2','A feature map instead'),'s07':(1,'Section 3.2','The order is free'),'s08':(1,'Section 3.2','The new order in code'),'s09':(2,'Section 3.3','Writing, word by word'),'s10':(2,'Section 3.3','The shared sum, updated'),
's11':(3,'Section 3.4','A memory'),'s12':(3,'Section 3.4','The memory in code'),'s13':(2,'Section 3.3.2','One model, two ways'),'s14':(4,'Section 4.1','Longer texts fit'),'s15':(4,'Section 4.2','Images, pixel by pixel'),'s16':(4,'Appendix C.1','A fairer comparison'),'s17':(4,'Section 4.3','Speech has a price'),'s18':(5,'Section 5','What’s open'),'s19':(5,'Section 5','In short')}
FIG={'s02':'Equation 2','s03':'Drawn from Equations 3 and 5','s04':'Drawn from Equation 2','s06':'Section 3.2.1, Equation 7','s07':'Drawn from Equations 5 and 6','s09':'Equations 10 to 12','s11':'Equations 16 to 20','s14':'Figure 1','s15':'Table 2','s16':'Table 4','s17':'Table 3'}
G_=lambda:kit.G.T
def lines(f,rows,y=230,h=118,sz=32,gap=34,x=90,W=1740):
    "code, line by line: (line number, plain words, color, second). Copied word for word from src_code; the line that is being explained is lit"
    src_=open('src_code/'+f).read().split('\n'); lit=max([i for i,q in enumerate(rows) if G_()>=q[3]-.05] or [-1])
    with al(ez(.1)): text(x,y+8,f,30,MUT,False,True)
    for i,(n,s,c,t) in enumerate(rows):
        Y=y+36+i*(h+gap); l=src_[n-1].strip(); z=sz
        while tw(l,z,False,True)>W-150: z-=1
        with al(ez(t)):
            box(x,Y,W,h,kit.CODEHL if i==lit else kit.CODE,P[c][1],3 if i==lit else 1,10); text(x+80,Y+48,str(n),24,MUT,False,True,'r'); text(x+110,Y+48,l,z,INK,False,True)
        label(x+110,Y+96,s,t+.6,c,36,'l')
W=['cat','saw','milk','it']
def s00(b):
    title_slide(b[0],['Transformers are RNNs'],['Fast Autoregressive Transformers','with Linear Attention'],'A. Katharopoulos, A. Vyas, N. Pappas, F. Fleuret','Idiap, EPFL, University of Washington  ·  June 2020',[('Paper','arxiv.org/abs/2006.16236'),('Code','github.com/idiap/fast-transformers')])
    for i in range(3): bx(1290+i*180,470,120,120,'sum','purple',44); arrow((1350+i*180,680),(1350+i*180,602),0,TX['orange'],6); i and arrow((1412+(i-1)*180,530),(1468+(i-1)*180,530),0,TX['purple'],6); arrow((1350+i*180,460),(1350+i*180,385),0,INK,6)
def grid(x,y,n,s,t,c,d=1.2):
    q=int(n*n*ez(t,d))
    for i in range(q): box(x+(i%n)*s,y+(i//n)*s,s-6,s-6,P[c][1],None,0,4)
def s01(b):
    t,u=cue(0,'In a transformer'),cue(0,'compared'); label(480,300,'4 words',.1,sz=50); label(1400,300,'8 words',u-.4,sz=50); grid(370,340,4,54,t,'red'); label(480,630,'16 comparisons',t+.8,'red',46); grid(1184,340,8,54,u,'red'); label(1400,840,'64 comparisons',u+1,'red',46); label(480,790,'2 × the text',cue(1,'So twice'),'yellow',52); label(480,860,'4 × the work',cue(1,'four times'),'yellow',52); s=cue(1,'And all of'); pulse([(1184,340),(1610,340),(1610,770),(1184,770),(1184,340)],s,s+3,TX['yellow'],16); w=cue(1,'What are'); pulse([(370,340),(580,340),(580,550),(370,550),(370,340)],w,w+2.4,TX['yellow'],16)
def extra02(b):
    m=cue(4,'And the next')
    if G_()>b[4]:
        for i,x in enumerate((292,687,1082)): z=cue(4,'The values are')+i*.35; pulse([(x,830),(x,872),(1580,872),(1580,825)],z,z+2.6,TX['green'],(20,8,11)[i]); pulse([(1580,680),(1580,520),(1730,520),(1730,320)],m-1.6,m+.7,TX['purple'],18); pulse([(292,622),(292,685)],cue(4,'with these'),cue(4,'with these')+1.2,TX['orange'],14)
    extra02_(b)
def extra02_(b):
    if b[3]<G_()<b[4]: z=cue(3,'That gives'); pulse([(1330,490),(1298,490),(1298,382),(292,382),(292,420)],z,z+2.4,TX['yellow'],15)
    if b[2]<G_()<b[3]: z=cue(2,'These labels'); pulse([(110,575),(1265,575)],z,z+2.6,TX['orange'],15)
    if b[1]<G_()<b[2]: z=cue(1,"That's its"); pulse([(1330,575),(1830,575)],z,z+2.4,TX['blue'],15)
    "the question about the word it: first line only, and a dot that shows how the word looks back"
    if G_()<b[1]-.1:
        t,u,v=cue(0,'the cat, or'),cue(0,'or the milk'),cue(0,'To find'); X=(433,1066,1488)
        for x,q,s in ((X[0],t,'the cat?'),(X[1],u,'the milk?')): path([(X[2],325),(X[2],520),(x,520),(x,330)],q,TX['blue'],6); label(x,600,s,q+.3,'yellow',60)
        label(X[2],600,'it = ?',cue(0,'What does'),'blue',60); pulse([(X[2],520),(X[0],520),(X[0],330)],v,v+2,TX['yellow'],16)
def s02(b):
    t=dict(sent=.1,it=cue(0,'What does'),q=cue(1,'which living'),k=(cue(2,'Cat says'),cue(2,'Saw says'),cue(2,'Milk says')),cmp=b[3]+.1,p=(cue(3,'so it gets'),cue(3,'and saw'),cue(3,'Milk and')),v=cue(4,'the content'),mix=cue(4,'So the word'),next=cue(4,'drank'))
    if G_()<b[5]-.05:
        qkv(t,'blue','orange','green','purple'); extra02(b); note('A picture in words. The small words, the comma and the word itself are left out below.')
    else:
        for i,(n,c,V) in enumerate((('query of “it”','blue',(2,1,0)),('key of “cat”','orange',(2,4,0)),('value of “cat”','green',(9,1,7)))):
            y=250+i*205; q=(cue(5,'A query is'),cue(5,'So is a key'),cue(5,'And so is'))[i]; label(620,y+100,n,b[5]+.1 if i==0 else q,c,56,'r')
            for k,v in enumerate(V): bx(700+k*270,y,245,150,str(v),c,70,None,q+.4+k*.2)
        z=cue(5,'So how'); pulse([(1540,325),(1680,325),(1680,735),(1540,735)],z,z+2.2,TX['yellow'],16)
        note('The numbers are an example.')
# the three words used in every slide from here on: (name, query, key, value)
D3=(('cat',1,3,5),('saw',2,0,4),('milk',3,1,2)); QC,KC,VC,RC='blue','orange','green','purple'
def strip(y,name,toks,dash=None,x=430,h=70,sz=42,c='gray',t0=.05):
    "the order, written out: toks = (text, color or None for a sign, second). dash=(from,to,second): what is done first. Gives the middle of each part"
    label(90,y+h/2+15,name,t0,c,44,'l'); C=[]; X=x
    for s,k,t in toks:
        w=tw(s,sz,1)+(44 if k else 58 if s=='→' else 26); C.append((X,w))
        if k: bx(X,y,w,h,s,k,sz,None,t)
        else: label(X+w/2,y+h/2+16,s,t,sz=sz+6)
        X+=w
    if dash:
        a,b,t=dash
        with al(ez(t)): box(C[a][0]-10,y-10,C[b][0]+C[b][1]-C[a][0]+20,h+20,None,TX['yellow'],3,12,[12,8])
        label((C[a][0]+C[b][0]+C[b][1])/2,y-19,'first',t,'yellow',30)
    return C
NORM=lambda t:[('query',QC,t),('×',None,t),('key',KC,t),('→',None,t),('×',None,t),('value',VC,t)]
NEW=lambda t:[('key',KC,t),('×',None,t),('value',VC,t),('→',None,t),('×',None,t),('query',QC,t)]
def swap(t,y0,y1,A,B,ca,cb,d=.9):
    "the cards of one order travel to their places in the other one"
    q=ez(t,d)
    for i,(s,k,_) in enumerate(A):
        if k:
            j=[n for n,o in enumerate(B) if o[0]==s][0]; X=lerp(ca[i][0],cb[j][0],q); Y=lerp(y0,y1,q)-60*math.sin(math.pi*q)*(1 if s=='query' else 0); bx(X,Y,ca[i][1],70,s,k,42)
def rowy(y,i): return y+i*76
def top(t,k,v,r,y=320,only=None):
    "query meets key: nine lines, then the values and the results. only=(row, second): the other rows fade"
    f=lambda i:1 if only is None or i==only[0] else 1-.82*ez(only[1])
    for i in range(3):
        for j in range(3):
            with al(f(i)): line([(330,rowy(y,i)+32),(700,rowy(y,j)+32)],TX['red'],4,ez(k+.3*(i*3+j)/2,.4))
    for i,(n,a,b_,c) in enumerate(D3):
        with al(f(i)): bx(90,rowy(y,i),240,64,f'{n}: {a}',QC,38,None,t+i*.1)
        bx(700,rowy(y,i),240,64,f'{n}: {b_}',KC,38,None,t+.3+i*.1)
        if v<1e8: label(985,rowy(y,i)+46,'×',v+i*.1,sz=44); bx(1030,rowy(y,i),200,64,str(c),VC,38,None,v+i*.1)
        if r<1e8: bx(1530,rowy(y,i),300,64,f'{n}: {a*17}',RC,40,None,r+i*.45)
    if r<1e8: arrow((1260,rowy(y,1)+32),(1500,rowy(y,1)+32),r-.3,TX[RC],6)
def low(t,u,r,y=695):
    "key times value: three notes, one shared sum, read by every query"
    for i,(n,a,b_,c) in enumerate(D3):
        bx(90,rowy(y,i),420,64,f'{n}: {b_} × {c} = {b_*c}',KC,38,None,t+i*.45); arrow((520,rowy(y,i)+32),(775,rowy(y,1)+12+i*20),u-.2,TX[RC],5)
        if r<1e8: arrow((1105,rowy(y,1)+12+i*20),(1375,rowy(y,i)+32),r+i*.2,TX[QC],5); bx(1390,rowy(y,i),440,64,f'{n}: {a} × 17 = {a*17}',RC,38,None,r+.2+i*.45)
    bx(790,y+18,305,180,'17',RC,72,'shared sum',u)
NO=1e9
def s03(b):
    A,B=NORM(.1),NEW(b[2]); t=cue(1,'Every query')
    if G_()>b[2]:
        z=cue(2,'like a note'); pulse([(790,713),(1095,713),(1095,893),(790,893),(790,713)],z,z+2.6,TX['yellow'],15)
    if G_()<b[1]-.05:       # the three cards of the sentence line up as the normal order
        q=ez(cue(0,'The normal order'),.9); xs=(360,790,1220)
        ca=None
        with al(0): ca=strip(222,'',A)
        label(960,330,'attention multiplies three things',.1,'gray',48) if q<.02 else None
        for i,(s,k,j) in enumerate((('query',QC,0),('key',KC,2),('value',VC,5))):
            w=lerp(340,ca[j][1],q); bx(lerp(xs[i],ca[j][0],q),lerp(440,222,q),w,lerp(170,70,q),s,k,int(lerp(70,42,q)),None,.1)
        if q>.98: strip(222,'normal order',A,(0,2,cue(0,'query times key')),c='red')
        return
    ca=strip(222,'normal order',NORM(-1),(0,2,-1),c='red',t0=-1); top(b[1]+.1,t,cue(1,'Then the values'),cue(1,'and each word')); s=cue(1,'nine lines'); label(1385,rowy(320,2)+48,'9 scores',s,'red',38) if G_()<cue(1,'Then the values')-.1 else None
    if G_()>b[2]-.05:
        u=b[2]+.4
        with al(0): cb=strip(592,'',NEW(-1))
        if G_()<u+1: swap(u,222,592,NORM(-1),NEW(-1),ca,cb); label(90,642,'new order',b[2],'blue',44,'l')
        else: strip(592,'new order',NEW(-1),(0,2,u+1),c='blue',t0=-1)
        low(cue(2,'Now each word'),cue(2,'All notes'),cue(3,'Then every') if G_()>b[3]-.05 else NO)
        if G_()>b[3]:
            for a,k,p in ((cue(3,'The results'),0,((1532,320),(1832,320),(1832,540),(1532,540),(1532,320))),(cue(3,'The results')+1.2,1,((1392,695),(1832,695),(1832,915),(1392,915),(1392,695)))): pulse(p,a,a+1.8,TX['yellow'],15)
            z=cue(3,'So why'); pulse([(430,627),(860,627)],z,z+2.4,TX['yellow'],15)
def s04(b):
    t,u,v,w=cue(0,'softmax'),cue(0,'all the scores'),cue(0,'and turns them'),cue(0,'Only then'); y=222
    SM=[('query',QC,-1),('×',None,-1),('key',KC,-1),('→',None,-1),('softmax','yellow',t+.3),('→',None,t+.3),('×',None,-1),('value',VC,-1)]
    if G_()<t: strip(y,'normal order',NORM(-1),(0,2,-1),c='red',t0=-1); top(-9,-9,-9,-9,only=(1,.2)); return
    q=ez(t,.7)
    with al(0): c0=strip(y,'',NORM(-1)); c1=strip(y,'',SM)
    if q<.98:
        strip(y,'normal order',NORM(-1)[:4],(0,2,-1),c='red',t0=-1); label(lerp(c0[4][0],c1[6][0],q)+13,y+51,'×',-1,sz=48); bx(lerp(c0[5][0],c1[7][0],q),y,c0[5][1],70,'value',VC,42); bx(c1[4][0],lerp(100,y,q),c1[4][1],70,'softmax','yellow',42,None,t)
    else: strip(y,'normal order',SM,(0,2,-1),c='red',t0=-1)
    if G_()<b[1]-.05:
        label(150,440,'saw',u,QC,50); 
        for i,(a,p,x) in enumerate((('6','98%','5'),('0','0%','4'),('2','2%','2'))):
            Y=350+i*150; bx(330,Y,220,120,a,'red',60,None,u+.3+i*.25); arrow((560,Y+60),(690,Y+60),v-1.2,TX['yellow'],5); arrow((1010,Y+60),(1130,Y+60),v-.3,TX['yellow'],5); bx(1140,Y,240,120,p,'yellow',60,None,v+i*.3); label(1440,Y+80,'×',w,sz=56); bx(1500,Y,220,120,x,VC,60,None,w+.1+i*.15); 
            with al(.25*ez(u)): label(610,Y-14,'',u)
        bx(700,350,300,420,'softmax','yellow',56,'shares of 100%',v-1.4); label(440,850,'scores',u+.4,'red',42); label(1260,850,'weights',v+.6,'yellow',42); label(1610,850,'values',w+.3,VC,42); G_()>v and note('Rounded. The exact weights are 98.0%, 0.2% and 1.8%.')
    else:
        a,z=cue(1,'never made'),cue(1,'So softmax'); label(960,390,'softmax needs the scores: 6, 0, 2',b[1]+.1,'yellow',46)
        strip(482,'new order',NEW(-1),(0,2,-1),c='blue',t0=b[1]); low(-9,-9,NO,y=610)
        for i,k in enumerate(('6','0','2')):
            with al(ez(cue(1,'these scores'))): box(1390+i*150,640,130,110,None,MUT,3,12,[10,8]); text(1455+i*150,712,k,50,MUT,1,an='c')
        line([(1385,770),(1825,630)],TX['red'],8,ez(a,.5)); label(1605,825,'never made',a+.2,'red',44); label(1580,890,'softmax has nothing to work on',z,'red',34,w=520); y_=cue(1,"It's tempting"); pulse([(300,415),(1620,415)],y_,y_+2.4,TX['yellow'],15)
def gap(y,t,last=-1): return strip(y,'normal order',[('query',QC,last),('×',None,last),('key',KC,last),('→',None,last),('softmax' if G_()<t else '   ?   ','yellow' if G_()<t else 'gray',last),('→',None,last),('×',None,last),('value',VC,last)],c='red',t0=last)
def s05(b):
    if G_()<b[2]-.05:
        gap(215,cue(0,"Without softmax"),.05); X=lambda v:560+v*22; t,u,v=cue(1,'An average'),cue(1,'With a negative'),cue(1,'it can land')
        label(960,420,'one score: 3      another score: −1',cue(0,"scores can"),'red',46)
        with al(ez(t)): line([(300,680),(1620,680)],MUT,5); box(X(10),640,X(40)-X(10),80,P['green'][0],P['green'][1],3,10)
        label((X(10)+X(40))/2,600,'the average should be in here',t+.4,'green',42)
        for q in (10,40):
            with al(ez(t)): dot(X(q),680,20,TX['green'])
            label(X(q),785,f'value {q}',t+.2,'green',40)
        with al(ez(v)): dot(X(-5),680,22,TX['red'])
        label(X(-5),600,'lands here',v,'red',44); label(X(-5),785,'−5',v+.2,'red',46); label(960,875,'−1 pulls the average the wrong way',v+.7,'yellow',44); note('Example: (3 × 10 − 1 × 40) ÷ (3 − 1) = −5.')
    else:
        t,u,v=cue(2,'It makes all'),cue(2,'and it makes them'),cue(2,'Now something'); pulse([(170,665),(910,665)],u+.6,u+2.4,TX['yellow'],1); C=gap(215,b[2]+1.2); m=C[4][0]+C[4][1]/2
        for X,n,a,q in ((170,'job 1','make all weights positive',t),(1010,'job 2','make them add up to 100%',u)): path([(m,285),(m,370),(X+370,370),(X+370,445)],q-.3,TX['yellow'],5); bx(X,460,740,190,a,'green',50,n,q)
        label(960,790,'something else has to do these jobs',v,'yellow',54)
def s06(b):
    J=[('query',QC,-1),('×',None,-1),('key',KC,-1),('→',None,-1),('×',None,-1),('value',VC,-1)]
    if G_()<b[1]-.05:
        F=chart(330,780,1300,270,'number going in','number coming out',.1,[('−3',0),('−2',1/6),('−1',2/6),('0',.5),('1',4/6),('2',5/6),('3',1)],[('0',0),('1',.24),('2',.48),('3',.72),('4',.96)]); f=lambda x:(math.exp(x) if x<0 else x+1); t=cue(0,'a simple curve'); w_=cue(0,'Every query'); pulse([(330,825),(1300,825)],w_,w_+2.4,TX['yellow'],14)
        curve([F((x+3)/6,.24*f(x)) for x in [-3+i*.1 for i in range(61)]],P['blue'][1],t,1.4,9); label(1570,320,'ELU(x) + 1',cue(0,'ELU'),'blue',52,w=420); label(1580,500,'never below zero',cue(0,'nothing gets'),'green',44,w=420)
        for w,x,q in ((cue(0,'It turns')-.5,2,'2 → 3'),(cue(0,'negative numbers'),-2,'−2 → 0.14')):
            with al(ez(w)): dot(*F((x+3)/6,.24*f(x)),17,TX['yellow'])
            label(F((x+3)/6,0)[0]+(130 if x>0 else 40),F(0,.24*f(x))[1]+(20 if x>0 else -95),q,w+.2,'yellow',44,w=300)
        return
    if G_()>b[3]-.05:
        t,u,g,m,d=b[3]+.1,cue(3,'In the new'),cue(3,'softmax is gone'),cue(3,'The feature map'),cue(3,'and the division'); F='feature map'
        label(90,270,'normal attention',t,'red',46,'l'); label(90,575,'new attention',u,'blue',46,'l')
        for x,w,n,c in ((90,300,'query',QC),(470,300,'key',KC),(850,420,'softmax','yellow'),(1370,240,'value',VC)): bx(x,310,w,130,n,c,54,None,t)
        label(430,393,'×',t,sz=60); arrow((780,375),(842,375),t); label(1320,393,'×',t,sz=60)
        for x,n,c in ((90,'query',QC),(470,'key',KC)): bx(x,690,300,110,n,c,50,None,u); bx(x,610,300,70,F,'yellow',40,None,m)
        label(430,768,'×',u,sz=60); label(1320,768,'×',u,sz=60); bx(1370,690,240,110,'value',VC,50,None,u); bx(1650,690,180,110,'÷ total','yellow',36,None,d)
        with al(ez(g)): box(850,690,420,110,None,MUT,3,12,[12,10]); text(1060,758,'no softmax',44,TX['red'],1,an='c')
        label(430,870,'job 1: weights positive',m+.3,'green',42); label(1830,870,'job 2: add up to 100%',d+.3,'green',42,'r'); pulse([(240,900),(1760,900)],d+.8,d+3,TX['yellow'],15); return
    t,u,v=cue(1,'a feature map'),cue(1,'It works on'),cue(1,'So it doesn'); a,z=cue(2,'divide by'),cue(2,'Now nothing')
    Y=430; X=dict(q=250,k=720,v=1130); 
    label(90,265,'job 1: at the front',b[1]+.05,'green',46,'l'); label(1830,265,'job 2: at the end',b[2]+.1,'green',46,'r') if G_()>b[2]-.05 else None
    for x,s,c in ((X['q'],'query',QC),(X['k'],'key',KC)): bx(x,Y+170,300,130,s,c,54,None,b[1]+.05); arrow((x+150,Y+165),(x+150,Y+118),t,TX['yellow'],6); bx(x,Y,300,112,'feature map','yellow',44,None,t)
    label(635,Y+75,'×',u+.6,sz=64); label(1075,Y+75,'×',u+.9,sz=64); bx(1130,Y,250,112,'value',VC,54,None,u+.9)
    if G_()<b[2]-.05: label(400,Y+375,'each one alone',u+.2,'yellow',46); label(870,Y+375,'each one alone',u+.4,'yellow',46); label(1400,Y+375,'no scores needed',v,'green',50)
    else: arrow((1395,Y+56),(1490,Y+56),a-.1); bx(1505,Y,325,112,'÷ total','yellow',50,None,a); path([(1022,Y-20),(1022,Y-60),(1128,Y-60),(1128,Y-20)],z,TX['green'],6,False); label(1075,Y-80,'nothing in between',z+.2,'green',44)
    note('ELU: exponential linear unit. The paper writes the feature map as φ(x) = elu(x) + 1.')
def s07(b):
    L=lambda n:'φ('+n+')'
    if G_()<b[1]-.05:
        A=[(L('query'),QC,-1),('×',None,-1),(L('key'),KC,-1),('→',None,-1),('×',None,-1),('value',VC,-1),('→',None,-1),('÷ total','yellow',-1)]; B=[(L('key'),KC,-1),('×',None,-1),('value',VC,-1),('→',None,-1),('×',None,-1),(L('query'),QC,-1),('→',None,-1),('÷ total','yellow',-1)]
        t,u=cue(0,'Key times value'),cue(0,'the keys are'); ca=strip(270,'normal order',A,(0,2,.2),c='gray')
        with al(0): cb=strip(490,'',B)
        if G_()>t:
            if G_()<t+1: swap(t,270,490,A,B,ca,cb); label(90,540,'new order',t,'blue',44,'l')
            else: strip(490,'new order',B,(0,2,t+1),c='blue',t0=-1)
        for i,(n,s,c) in enumerate((('key × value','shared sum, made once','purple'),('keys','sum of the keys, made once','orange'))): bx(330+i*650,680,610,150,n,c,50,s,(t+1.6,u)[i])
        note('φ stands for the feature map.')
    elif G_()<b[2]-.05:
        t,u,v=cue(1,'a large table'),cue(1,'the shared sum'),cue(1,'It stays small'); bx(170,350,110,380,'queries',QC,34,None,b[1]+.1); label(330,560,'×',b[1]+.2,sz=56); bx(380,485,380,110,'keys',KC,44,None,b[1]+.2); label(810,560,'=',t-.2,sz=56)
        label(90,265,'normal order',b[1]+.05,'red',46,'l'); label(1330,265,'new order',u-.2,'blue',46,'l'); 
        for i in range(9):
            for j in range(9):
                with al(ez(t+(i+j)*.04)): box(860+i*42,352+j*42,38,38,P['red'][0],P['red'][1],2,4)
        label(1048,790,'large table: word × word',t+.4,'red',40,w=460); path([(1290,240),(1290,860)],-9,LINE,4,False)
        for i in range(3):
            for j in range(3):
                with al(ez(u+(i+j)*.08)): box(1515+i*42,478+j*42,38,38,P[RC][0],P[RC][1],2,4)
        label(1577,670,'small table: key × value',u+.4,RC,40,w=500); label(1577,790,'same size for any text',v,'green',42,w=500); z=cue(1,'with a row'); pulse([(225,360),(225,720)],z,z+1.3,TX['yellow'],15); pulse([(390,540),(750,540)],z+1,z+2.4,TX['yellow'],15); pulse([(1500,465),(1655,465),(1655,615),(1500,615),(1500,465)],v,v+2.4,TX['yellow'],14)
    else:
        t,u=b[2]+.1,cue(2,'So the model'); 
        for x,n,s,c in ((170,'softmax','98%   0%   2%','yellow'),(1000,'feature map','other numbers','blue')): bx(x,330,750,210,n,c,60,s,t if x<500 else cue(2,'A feature map'))
        label(960,455,'≠',cue(2,'give the same'),'red',80); bx(360,650,1200,140,'trained with the feature map from the start','green',50,None,u); z=cue(2,"The authors also"); pulse([(380,812),(1540,812)],z,z+2.6,TX['yellow'],15)
def s08(b):
    lines('linear_attention.py',[(72,'keys × values: the shared sum','purple',cue(0,"the authors' code")),(75,'the sum of the keys, for the division','yellow',cue(0,'The second')),(78,'queries, shared sum and division come together','blue',cue(1,'Only the last'))]); label(960,800,'what if the text isn’t there yet?',cue(2,'But what'),'yellow',54); z=cue(1,'and the shared'); pulse([(100,560),(1820,560)],z,z+2.4,TX['blue'],14); pulse([(110,250),(1810,250)],cue(2,'So far'),cue(2,'So far')+2.4,TX['yellow'],14); note('The code is from the authors’ library.')
def chain(t,dt,n=4,y=0,third=None):
    for i in range(n):
        x=170+i*430; tt=t(i) if callable(t) else t+i*dt; bx(x,690+y,260,110,W[i],'gray',48,None,tt); arrow((x+130,680+y),(x+130,600+y),tt+.2,TX['orange'],7); label(x+150,655+y,'add',tt+.3,'orange',38,'l'); bx(x+30,450+y,200,140,'sum','purple',60,None,tt+.5); i and arrow((x-198,520+y),(x+18,520+y),tt+.3,TX['purple'],8)
def s09(b):
    if G_()<b[2]-.05:
        t,u=cue(0,'gets the start'),cue(0,'drank'); v,w=cue(1,'That word is'),cue(1,'and then it'); label(90,265,'writing: predict the next word, again and again',.1,'purple',48,'l')
        X=lambda i:98+i*193; m=cue(0,'It predicts')
        for i,q in enumerate(('The','cat','saw','the','milk,','so','it','drank','…')):
            tt=t+i*.32 if i<7 else u if i==7 else w+1
            bx(X(i),380,182,130,q,'gray' if i<7 else 'yellow' if i==7 else 'purple',48,None,tt)
        with al(ez(m)): box(X(0),620,X(7)-X(0)-11,120,P['purple'][0],P['purple'][1],4,14); text((X(0)+X(7))/2,698,'the trained model',52,INK,1,an='c')
        for i in range(7): arrow((X(i)+91,518),(X(i)+91,610),m+.1+i*.05,MUT,5)
        path([(X(7)-6,680),(X(7)+91,680),(X(7)+91,520)],u-.5,TX['yellow'],8)
        if G_()>v-.1:
            label(X(0),830,'the text gets longer',v,'yellow',50,'l'); arrow((X(7)+60,518),(X(7)-20,612),v+.3,MUT,5)
            path([(X(7)-6,710),(X(8)+91,710),(X(8)+91,520)],w+.3,TX['purple'],8)
            z=cue(1,'And so on'); pulse([(X(0),445),(X(8)+180,445)],z,z+2.4,TX['yellow'],15)
        return
    if G_()<b[3]-.05:
        C=sentence(300,-1,{6:('blue',b[2])}); t=cue(2,'Normal attention')+.3; label(90,260,'normal attention',b[2]+.1,'red',46,'l'); label(960,820,'all keys and values, again and again',cue(2,'values again'),'red',50)
        for i in range(6): bx(C[i]-95,450,190,90,'key','orange',42,None,t+i*.4); bx(C[i]-95,550,190,90,'value','green',42,None,t+i*.4+.2)
        path([(C[6],410),(C[6],690),(C[0],690),(C[0],650)],cue(2,'has to look'),TX['blue'],6)
        return
    t=cue(3,'the model keeps'); chain(t-.2,.9); 
    label(960,300,'one more note',cue(3,'it adds one'),'yellow',50)
    u=cue(4,'Everything'); q=ez(cue(4,'The old')); z=cue(4,'How does'); pulse([(200,520),(1720,520)],z,z+2.6,TX['yellow'],16)
    if q>0:
        for i in range(3): line([(180+i*430,700),(180+i*430+240*q,700+90*q)],TX['red'],6)
    label(960,380,'everything needed is in the shared sum',u,'purple',48); label(90,250,'the new order',b[3]+.1,'gray',44,'l')
def s10(b):
    ts=(b[0]+.4,cue(0,'Each word'),cue(0,'and the shared')); R=(15,15,17)
    label(90,265,'the shared sum, word by word',.1,'purple',48,'l')
    for i,(n,a,k,v) in enumerate(D3):
        x=170+i*570; t=ts[i]; bx(x,690,400,130,f'{n}: {k} × {v} = {k*v}',KC,46,None,t); arrow((x+200,680),(x+200,580),t+.3,TX[KC],6); label(x+225,642,'add',t+.4,KC,38,'l'); bx(x+60,390,280,180,str(R[i]),RC,76,None,t+.8); i and arrow((x-215,480),(x+45,480),t+.4,TX[RC],8)
    label(960,885,'always the same size',cue(1,'the size stays'),'green',50)
def s11(b):
    chain(.1,.35,y=-60)
    for i in range(4): x=170+i*430; arrow((x+130,380),(x+130,310),1.8+i*.15,INK,6); label(x+130,285,'output',1.9+i*.15,sz=38)
    z=cue(1,'What does one'); pulse([(170,460),(1760,460)],cue(0,'one step at'),cue(0,'one step at')+3,TX['yellow'],16); pulse([(170,460),(1760,460)],cue(1,"That's why"),cue(1,"That's why")+3,TX['yellow'],16)
    with al(ez(z)): box(1440,300,320,470,None,TX['yellow'],5,16,[14,10])
    label(960,850,'a memory, one step at a time: an RNN',cue(1,'recurrent'),'purple',52)
def s12(b):
    lines('recurrent_linear_attention.py',[(83,'add the key','orange',cue(0,'add the new')),(84,'add key × value','purple',cue(0,'The other adds')),(87,'read the memory: the total','blue',cue(0,'Then two')),(88,'read the memory: the answer','blue',cue(0,'with the query')+.8)],y=220,h=112,gap=22); label(960,850,'a transformer that writes like an RNN',cue(1,'So a'),'yellow',54); z=cue(1,"And that"); pulse([(420,885),(1500,885)],z,z+2,TX['yellow'],16); note('Zi is the sum of the keys. Si is the sum of keys × values.')
def frame(x,t):
    with al(ez(t)): box(x,240,850,560,'#171B22',LINE,2,16)
def s13(b):
    t,u=cue(0,'So all words'),cue(1,'word by word')
    frame(80,.1); label(505,310,'training: all at once',.2,'blue',46)
    for i in range(6): bx(120+i*132,620,112,90,str(i+1),'gray',40,None,cue(0,"In training")+i*.3); arrow((176+i*132,610),(176+i*132,530),t,TX['blue'],6); bx(120+i*132,430,112,90,'','blue',30,None,t+.2)
    frame(990,b[1]-.2); label(1415,310,'writing: word by word',b[1],'purple',46)
    for i in range(6): tt=u+i*.45; bx(1030+i*132,620,112,90,str(i+1),'gray',40,None,tt); arrow((1086+i*132,610),(1086+i*132,530),tt+.1,TX['orange'],6); bx(1030+i*132,430,112,90,'sum','purple',38,None,tt+.2)
    label(505,870,'like a transformer',cue(0,'like in'),'blue',46); label(1415,870,'always the same time',cue(1,'the same time'),'purple',46); z=cue(1,'word by word')+2.4; pulse([(1086,475),(1746,475)],z,z+3.4,TX['yellow'],16)
    pulse([(300,905),(1620,905)],b[1]+8.7,b[1]+10.7,TX['yellow'],12)
def s14(b):
    t,u=cue(0,'Normal attention'),cue(0,'Linear attention'); z=cue(0,'The authors'); chip(1560,230,120,120,.2,z+1.5,'gray',4); label(90,250,'longest text that fits on the card',.1,'gray',42,'l'); hbars([('normal',4096,'red',t,'4,096'),('linear',65536,'blue',u,'65,536')],y=340,x=380,W=1150,h=160,gap=230); label(960,850,'16 × longer',u+1.2,'green',54); z=cue(0,'And how fast'); pulse([(400,730),(1500,730)],z,z+1.4,TX['yellow'],16); note('One graphics card with 11 GB of memory. 65,536 is the longest text they tested.')
def s15(b):
    t,u,v=cue(1,'The new model'),cue(1,'The normal trans'),cue(1,'The quality'); s=30; z=cue(0,'looks back'); w=cue(1,'Where does')
    n=int(256*ez(.3,3))
    for i in range(n):
        c,r=i%16,i//16; g=.5+.5*math.sin(c*.42+1)*math.cos(r*.33); box(150+c*s,270+r*s,s-3,s-3,f'#{int(40+90*g):02X}{int(70+110*(1-r/16)):02X}{int(120+110*g):02X}',None,0,2)
    pulse([(150+15*s,270+15*s),(165,270+15*s),(165,285)],z,z+2.2,TX['yellow'],16); pulse([(800,470),(1750,470)],w,w+2.4,TX['yellow'],16); label(390,820,'each pixel looks back',z,'gray',40,w=700); bx(800,280,950,170,'linear: 18 images a second','blue',52,None,t); bx(800,490,950,170,'normal: 1 image in 4 minutes','red',52,None,u); label(1275,770,'about the same quality',v,'green',50); note('The picture is drawn for this video. The numbers are for CIFAR-10, with 32 × 32 pixels.')
def s16(b):
    t,u,v=cue(0,'starts over'),cue(0,'If it saves'),cue(0,'But the new'); label(90,250,'images in one hour',.1,'gray',42,'l')
    for y,n,s,w,c,tt in ((300,'normal, starts over','about 14',14.4,'red',t),(480,'normal, saves its work','about 1,150',1152,'orange',u),(660,'linear','about 64,000',64260,'blue',v)):
        label(620,y+84,n,tt,c,42,'r',560); 
        with al(ez(tt)): box(645,y,max(8,860*w/64260)*ez(tt,.9),130,P[c][1],None,0,8)
        label(645+max(8,860*w/64260)+24,y+84,s,tt+.6,sz=46,an='l')
    label(960,880,'more than 50 × faster',v+1.2,'green',50); z=cue(0,"Speed isn't everything"); pulse([(660,725),(1480,725)],z,z+2.2,TX['yellow'],16); note('From the images per second in Table 4: 0.004, 0.32 and 17.85.')
def s17(b):
    t,u=cue(0,'trains about')-.7,cue(0,'more of the'); 
    for x,h,A,tt,c in ((90,'time for one round of training',(('normal',2711,'red','2,711 s'),('linear',824,'blue','824 s')),t,'green'),(1010,'sounds it gets wrong',(('normal',5.12,'red','5%'),('linear',8.08,'blue','8%')),u,'red')):
        label(x,270,h,cue(0,"there's a price") if tt==u else .1,'gray',40,'l',800); m=max(a[1] for a in A)
        for i,(n,v,cc,s) in enumerate(A):
            y=320+i*200; label(x,y+92,n,(cue(0,"there's a price") if tt==u else .5)+.4+i*.5,cc,42,'l')
            with al(ez(tt+i*.3)): box(x+170,y,430*v/m*ez(tt+i*.3,.8),145,P[cc][1],None,0,8)
            label(x+170+430*v/m+18,y+92,s,tt+.5+i*.3,sz=44,an='l')
    label(490,830,'3 × faster',t+1,'green',52); label(1410,830,'more errors',u+1,'red',52); z=cue(0,'than the normal'); pulse([(270,592),(520,592)],z,z+2,TX['yellow'],16); z=cue(0,"And the choice"); pulse([(1180,592),(1700,592)],z,z+2.2,TX['yellow'],16)
def s18(b):
    F=chart(330,760,1300,300,'number going in','number coming out',.1,None,None); t=cue(0,'With another')-.8; f=lambda x:(math.exp(x) if x<0 else x+1)
    curve([F((x+3)/6,.2*f(x)) for x in [-3+i*.1 for i in range(61)]],P['blue'][1],.3,1.8,10); label(F(.93,0)[0]+90,F(0,.77)[1],'this paper',cue(0,'ELU plus'),'blue',42,'l'); z=cue(0,'even a model'); pulse([F((x+3)/6,.9/(1+math.exp(-1.4*x))) for x in (-3,-2,-1,-.5,0,.5,1,2,3)],z,z+3,TX['yellow'],15); y_=cue(0,'just one'); pulse([F((x+3)/6,.2*f(x)) for x in (-3,-2,-1,0,1,2,3)],y_-.6,y_+2,TX['blue'],16)
    for k,(g,c) in enumerate(((lambda x:.08*x*x+.15,'gray'),(lambda x:.9/(1+math.exp(-1.4*x)),'gray'),(lambda x:.2*math.log(1+math.exp(1.5*x))+.02,'gray'))): curve([F((x+3)/6,min(.95,g(x))) for x in [-3+i*.1 for i in range(61)]],P[c][1],t+k*.4,1.0,5)
    label(960,885,'other feature maps are still open',t+.6,'yellow',52); note('The gray curves are only examples.')
def s19(b):
    z=cue(0,'so keys'); pulse([(280,298),(1640,298)],z+.3,z+3.4,TX['purple'],14)
    for i,(s,c,t) in enumerate((('feature map in, softmax out: keys × values first','purple',.3),('no large table: cheaper for long texts','blue',cue(0,'long texts')),('writing needs only a small memory','orange',cue(1,'it only needs')),('so a transformer can work like an RNN','green',cue(1,'just like')))): bx(260,235+i*155,1400,125,s,c,48,None,t)
    label(960,895,'arxiv.org/abs/2006.16236',cue(1,'an RNN'),TEAL,38)
