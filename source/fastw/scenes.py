import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('orange','#45300F','#DB8B2E','#F7BE7A'); color('green','#1C3A20','#4E9A4B','#97DB93'); color('purple','#33284F','#8A6BD1','#C8B5F5'); color('blue','#1B2D57','#4274DE','#9DBDF9'); color('magenta','#431C48','#C24BD0','#F0A6F7'); color('tealx','#17363D','#3E8795','#92D3DF'); color('red','#431D20','#D9484C','#F79A9A')   # orange keys, green values, purple memory, as in the linear attention video; the four quarters have the colors of Figure 1
CH=['1 Introduction','2 The old idea','3 The same thing','4 Two weak spots','5 More room','6 Results','7 Conclusion']
kit.SEC={0:'#DDE1E8',1:TX['blue'],2:TX['purple'],3:TX['orange'],4:TX['tealx'],5:TX['green'],6:TX['yellow']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(1,'Section 2','An idea from 1991'),'s02':(1,'Section 2','Write and read'),'s03':(2,'Section 3','Linear attention does the same'),'s04':(3,'Section 4.1','Weak spot 1: limited room'),'s05':(3,'Section 4.1','Two pairs fit'),'s06':(3,'Section 4.1','Three pairs mix'),'s07':(4,'Section 5','More room: longer keys'),'s08':(4,'Section 5.4','Four quarters, four slots'),'s09':(4,'Section 5.4','The new rules in code'),'s10':(3,'Section 4.2','Weak spot 2: it can only add'),'s11':(3,'Section 4.2','Replace, don’t just add'),
's12':(3,'Section 4.2','Add only the difference'),'s13':(3,'Section 4.2','How strongly to write'),'s14':(3,'Section 4.2','The new rule in code'),'s15':(5,'Section 6.1.1','Test: how many pairs fit?'),'s16':(5,'Section 6.1.2','Test: facts that change'),'s17':(5,'Section 6.3','Real language'),'s18':(5,'Section 6.3','Never clear the memory'),'s19':(5,'Section 6.3','What it costs'),'s20':(6,'Section 7','In short')}
FIG={'s02':'Equations 1 to 3','s03':'Equations 17 to 19','s08':'Figure 1','s09':'Listing 1','s11':'Equation 23','s12':'Equation 24','s13':'Equations 21 and 22','s15':'Figure 2','s16':'Figure 3','s17':'Table 2','s18':'Table 4'}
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
def ask(P_,t,d=2.4,c='yellow',r=16): pulse(P_,t,t+d,TX[c],r)
def around(x,y,w,h,g=16): return [(x-g,y-g),(x+w+g,y-g),(x+w+g,y+h+g),(x-g,y+h+g),(x-g,y-g)]
def live(x,y,s,t0,t1,c,n=4,every=.55,a0=None):
    "a table of weights that keeps changing from t0 to t1, then stays as it is"
    k=0
    while t0+(k+1)*every<t1: k+=1
    st=[ez(t0+j*every,.3) for j in range(1,k+1)]; j=sum(1 for q in st if q>0); q=st[j-1] if j else 0
    f=lambda i,j:.25+.75*abs(math.sin(i*1.7+j*2.3))
    with al(ez(t0 if a0 is None else a0)):
        for i in range(n*n): v=lerp(f(i,max(0,j-1)),f(i,j),q) if j else f(i,0); box(x+(i%n)*s,y+(i//n)*s,s-6,s-6,mix(P[c][0],P[c][1],v),P[c][1],2,4)
def tab(x,y,s,t,c='purple',n=4,seed=0):
    q=ez(t)
    if q<=0: return
    with al(q):
        for i in range(n*n):
            v=.25+.75*abs(math.sin(i*1.7+seed)); box(x+(i%n)*s,y+(i//n)*s,s-6,s-6,P[c][1] if v>.6 else P[c][0],P[c][1],2,4)
def s00(b):
    title_slide(b[0],['Linear Transformers Are','Secretly Fast Weight','Programmers'],[],'Imanol Schlag, Kazuki Irie, Jürgen Schmidhuber','The Swiss AI Lab IDSIA  ·  February 2021',[('Paper','arxiv.org/abs/2102.11174'),('Code','github.com/ischlag/fast-weight-transformers')])
    bx(1420,260,330,120,'slow network','blue',42,None,-9); arrow((1585,390),(1585,450),-9,TX['orange'],7); tab(1475,465,56,-9); arrow((1585,700),(1585,745),-9); 
def s01(b):
    if G_()<b[1]-.05:
        t=cue(0,'After that'); u=cue(0,'the weights are'); label(960,265,'a normal network',.1,'gray',48)
        live(400,350,84,.2,t-.6,'blue'); label(565,760,'training: the weights change',u,'blue',46,w=800); arrow((780,515),(1130,515),t-.2)
        with al(ez(t)): 
            f=lambda i:.25+.75*abs(math.sin(i*1.7+4)); [box(1190+(i%4)*84,350+(i//4)*84,78,78,mix(P['gray'][0],P['gray'][1],f(i)),P['gray'][1],2,4) for i in range(16)]
        label(1355,760,'after that: fixed',t+.3,'gray',46,w=700); lock(1610,480,t+.6,'gray')
    else:
        t,u=cue(1,'The first one'),cue(1,'it writes'); label(960,265,'1991',b[1]+.1,'yellow',60); bx(150,400,540,230,'slow network','blue',56,'learns as usual',t); arrow((710,515),(1080,515),u,TX['orange'],10); label(890,480,'writes',u+.2,'orange',46)
        live(1160,350,84,u+.3,cue(2,'But how')+2,'purple',every=.8); label(1325,760,'the weights of the second network',u+.6,'purple',42,w=900); label(960,880,'fast weights: a short-term memory',cue(2,"they're called"),'purple',54); ask([(710,515),(1140,515)],cue(2,'But how'),2.2)
def kv(t,v,y=320):
    bx(90,y,430,150,'key','orange',52,'Anna’s city',t); bx(90,y+230,430,150,'value','green',52,'Rome',v)
def s02(b):
    t,u,v,w=cue(0,'A key says'),cue(0,'A value is'),cue(1,'It multiplies'),cue(1,'and adds')
    if G_()<b[2]-.05:
        if G_()<b[1]:
            for i in range(2):
                for k in range(4):
                    with al(ez(cue(0,'two short')+i*.4+k*.1)*(1-ez((t,u)[i]-.2,.3))): box(120+k*92,340+i*230,82,110,P[('orange','green')[i]][0],P[('orange','green')[i]][1],3,8)
        label(305,265,'for each input',.1,'gray',42,w=430); kv(t,u); label(305,533,'×',v,sz=72); label(640,545,'=',v+.3,sz=80); tab(760,400,62,v+.6,'orange',4,2); label(880,700,'small table',v+.8,'gray',40,w=400)
        arrow((1040,520),(1290,520),w,TX['purple'],9); label(1160,480,'add',w+.2,'purple',46); tab(1340,360,84,w+.3); label(1505,750,'fast weights',w+.5,'purple',46)
        if G_()>b[1]: ask(around(1340,360,330,330),w+1.4,2.2,'purple')
    else:
        a,t=cue(2,'you ask'),cue(2,'and get'); tab(770,300,100,b[2]+.1); label(970,755,'fast weights',b[2]+.2,'purple',46); bx(130,450,400,150,'Anna’s city?','orange',50,'key',a); arrow((550,525),(770,525),a+.4,TX['orange'],9); arrow((1145,525),(1370,525),t,TX['green'],9); bx(1390,450,400,150,'Rome','green',56,'value',t+.3); ask([(330,630),(330,830),(1590,830),(1590,630)],cue(2,'So where'),2.8)
def s03(b):
    R=[('makes a key and a value','which also makes'),('multiplies them','It also multiplies'),('adds to a table','adds the result'),('asks the table','it asks')]
    label(540,280,'fast weights, 1991',.1,'purple',48); label(1390,280,'linear attention',.6,'blue',48); q=cue(1,"it's the same")
    for i,(s,w) in enumerate(R): y=320+i*115; t=cue(0,w); bx(190,y,700,95,s,'purple',42,None,t-.3); bx(1040,y,700,95,s,'blue',42,None,t+.3); label(965,y+66,'=',q+i*.2,'yellow',64)
    label(960,860,'linear transformers are fast weight programmers',cue(1,'linear transformers'),'yellow',50); ask(around(190,320,1550,440),cue(1,"This view"),2.8); note('Linear attention also divides by a total, to keep the answers at a steady size.')
def s04(b):
    t,u,v=cue(1,'If each key'),cue(1,"there's room"),cue(1,'With more')
    label(480,270,'a memory of fixed size',.1,'purple',46); tab(330,320,76,.2); ask(around(330,320,300,300),cue(0,"So there's"),2.2,'purple')
    label(480,720,'keys with 64 numbers',t,'orange',46,w=700)
    for i in range(80):
        r,c=divmod(i,10); over=i>=64; tt=(u+i*.025) if not over else v+(i-64)*.05
        with al(ez(tt)): box(1040+c*68,300+r*58,56,46,P['red' if over else 'green'][1],None,0,6)
    label(1380,820,'64 pairs at most',u+.6,'green',46,w=800) if G_()<v else label(1380,820,'more pairs get mixed up',v+.4,'red',46,w=800); ask(around(1040,640,680,130),cue(1,"A small example"),2.6); note('Each small box is one stored pair.')
def eq(y,k,v,r,t,tr=None,kc='orange',vc='green',op='×',h=120):
    "one stored pair: key × value = small table"
    bx(330,y,330,h,k,kc,58,None,t); label(710,y+h*.64,op,t+.4,sz=62); bx(760,y,330,h,v,vc,58,None,t+.4); label(1140,y+h*.64,'=',t+.8 if tr is None else tr,sz=62); bx(1190,y,400,h,r,'purple',58,None,t+.8 if tr is None else tr)
def s05(b):
    if G_()<b[1]-.05:
        t,u,v=cue(0,'The first pair'),cue(0,'and the second'),cue(0,'The table now'); w=cue(0,'Each key'); label(495,275,'key',.3,'orange',44); label(925,275,'value',.6,'green',44); label(1390,275,'small table',.9,'purple',44)
        with al(ez(w-.2)): box(330,310,330,120,None,P['orange'][1],3,12,[10,8])
        eq(310,'[1, 0]','10','[10, 0]',t); eq(470,'[0, 1]','40','[0, 40]',u)
        label(1140,785,'both, added up',v,'purple',46,'r'); bx(1190,700,400,140,'[10, 40]','purple',62,None,v); arrow((1390,600),(1390,690),v-.2,TX['purple'],7)
    else:
        t=cue(1,'and you get'); label(960,275,'ask with the first key',b[1]+.1,'orange',50); eq(360,'[1, 0]','[10, 40]','10',b[1]+.4,t,vc='purple',op='·',h=140); label(960,650,'1 × 10 + 0 × 40 = 10',t+.4,sz=50); label(960,780,'right',cue(1,"That's right"),'green',60); ask(around(330,360,1260,140),cue(1,"Now a third"),2.6)
    note('The numbers are an example.')
def s06(b):
    if G_()<b[1]-.05:
        k,m,u=cue(0,'Its key'),cue(0,"It's multiplied"),cue(0,'and added'); label(90,275,'the third pair',.1,'gray',44,'l')
        bx(330,320,330,120,'[1, 1]','orange',58,None,k); label(710,397,'×',m,sz=62); bx(760,320,330,120,'30','green',58,None,m); label(1140,397,'=',m+.5,sz=62); bx(1190,320,400,120,'[30, 30]','purple',58,None,m+.5)
        bx(1190,500,400,120,'[10, 40]','purple',58,None,u); label(1140,577,'+',u,sz=62); label(1090,577,'the table so far',u,'gray',42,'r'); line([(1190,650),(1590,650)],INK,5,ez(u+.6)); bx(1190,680,400,130,'[40, 70]','purple',62,None,u+.8); label(1090,765,'the new table',u+.8,'purple',46,'r')
        label(495,500,'a bit like [1, 0] and [0, 1]',k+.8,'orange',36,w=700)
    else:
        t,u=cue(1,'Now the'),cue(1,'The third'); label(960,275,'ask with the first key',b[1]+.1,'orange',50); eq(330,'[1, 0]','[40, 70]','40',b[1]+.4,t,vc='purple',op='·',h=140)
        with al(ez(t+.2)): box(1190,330,400,140,None,TX['red'],7,12)
        label(1390,540,'should be 10',t+.8,'red',50); bx(560,630,320,120,'[1, 0]','orange',54,None,u); bx(1040,630,320,120,'[1, 1]','orange',54,None,u+.3); path([(640,765),(640,810),(1120,810),(1120,765)],u+.8,TX['red'],6,False); label(880,870,'overlap',u+1.2,'red',50); ask([(720,610),(1200,610)],cue(1,'And there'),2.4)
    note('The numbers are an example.')
def s07(b):
    t,u=cue(1,"it's turned"),cue(1,'Then there'); label(90,335,'key',.1,'orange',50,'l'); w=cue(1,'But which')
    for i in range(4):
        with al(ez(.2+i*.15)): box(400+i*108,275,96,88,P['orange'][1],None,0,8)
    ask([(400,390),(810,390)],cue(0,'more room'),1.8)
    arrow((606,385),(606,495),t,TX['orange'],9); label(90,585,'longer key',t+.2,'orange',50,'l')
    for i in range(12):
        with al(ez(t+.2+i*.1)): on=i in(2,3,7,10); box(400+i*108,525,96,88,P['orange'][1 if on else 0],P['orange'][1],3,8)
    label(1045,740,'more slots, less overlap',u,'green',56); ask([(400,650),(1690,650)],w,2.6); note('A sketch.')
def s08(b):
    X,Y,L=520,530,260; Q=(('magenta',1,1),('orange',-1,1),('tealx',1,-1),('green',-1,-1)); q=cue(0,'Think of a map'); s_=cue(0,'Each quarter')
    for i,(c,sx,sy) in enumerate(Q):
        with al(ez(q+i*.3)): box(X if sx>0 else X-L,Y-L if sy>0 else Y,L,L,P[c][0],P[c][1],3,0)
        label(X+sx*L*.72,Y-sy*L*.88+14,f'slot {i+1}',s_+i*.35,c,38,w=200)
    with al(ez(.2)): line([(X-L-20,Y),(X+L+20,Y)],INK,4); line([(X,Y-L-20),(X,Y+L+20)],INK,4)
    label(X+L+30,Y-24,'first number',.5,'gray',36,'l'); label(X,Y-L-32,'second number',.8,'gray',36)
    if G_()>b[1]-.05:
        t,u,v=cue(1,'Take a key'),cue(1,'So only'),cue(1,'The other three'); px,py=X+2*62,Y+3*62
        with al(ez(t)): line([(px,Y),(px,py)],TX['yellow'],4,1,False,[8,8]); line([(X,py),(px,py)],TX['yellow'],4,1,False,[8,8]); dot(px,py,18,TX['yellow'])
        label(1370,330,'key: [2, −3]',t,'yellow',54,w=700)
        for i,(c,_,_) in enumerate(Q): full=c=='tealx'; bx(990+i*205,560,180,150,'6' if full else '0',c if full else 'gray',62,f'slot {i+1}',u if full else v+i*.2)
        label(1370,790,'2 × 3 = 6',u+.6,'tealx',54,w=700)
        if G_()>b[2]-.05:
            z=cue(2,'So keys'); ask([(990,745),(1785,745)],z,2.8); ask(around(X-L,Y-L,2*L,2*L,6),cue(2,"This spreading"),1.9)
def s09(b):
    ask([(110,700),(1810,700)],cue(1,'So now'),2.2)
    lines('dpfp.py',[(6,'positive and negative numbers get separate places','orange',cue(0,'First, positive')),(7,'a copy, shifted by one step','yellow',cue(0,'Then the list')),(9,'both lists, multiplied: the longer key','green',cue(0,'And the two'))]); ask([(330,250),(1810,250)],.4,2.6)
    label(960,800,'nothing to learn, nothing at random',cue(1,'Nothing has'),'green',52); ask([(110,850),(1810,850)],cue(1,"Both of them"),2.4); note('From Listing 1 of the paper. r turns negative numbers into zero. nu says how many shifted copies are used.')
def s10(b):
    t,u,v=cue(0,'First, Anna'),cue(0,'Later'),cue(1,'the memory holds'); bx(130,400,440,150,'Anna’s city','orange',52,'key',.1); tab(800,320,84,cue(0,'only add'),'purple'); label(965,710,'memory',cue(0,'only add')+.2,'purple',46)
    bx(1330,300,420,130,'Rome','green',56,None,t); bx(1330,520,420,130,'Paris','green',56,None,u); arrow((590,475),(780,475),t-.4,TX['orange'],8); arrow((1310,365),(1150,430),t+.3,TX['green'],8); arrow((1310,585),(1150,530),u+.3,TX['green'],8)
    label(960,820,'Rome + Paris: a mix',v,'red',58); ask(around(1330,300,420,130),cue(1,"So the old"),2.8,'red'); note('An example.')
def s11(b):
    tt=[cue(0,w) for w in ('First, look','Then take','and write')]; bx(130,300,440,150,'Anna’s city','orange',52,'key',.1); tab(800,280,84,.3,'purple'); label(965,665,'memory',.5,'purple',46)
    arrow((590,375),(780,375),tt[0],TX['orange'],8); bx(1330,250,420,130,'Rome','green',56,None,tt[0]+.4) ; arrow((1150,370),(1310,320),tt[0]+.2,TX['green'],8)
    strike(1330,250,420,130,tt[1]); label(1540,425,'take it out',tt[1]+.2,'red',42); bx(1330,490,420,130,'Paris','green',56,None,tt[2]); arrow((1310,555),(1150,500),tt[2]+.2,TX['green'],8); label(1540,665,'write it in',tt[2]+.3,'green',42)
    label(960,820,'the delta rule',cue(0,'This is called'),'yellow',62); ask([(700,850),(1220,850)],cue(0,'How does'),2.4); note('An example.')
def s12(b):
    t,u,v=.1,cue(0,'Just adding'),cue(0,'The new rule'); label(330,270,'in memory:',t,'gray',46); bx(490,220,150,80,'10','purple',50,None,.3); label(1060,270,'new value:',cue(0,'and the new')-.1,'gray',46); bx(1230,220,150,80,'30','green',50,None,cue(0,'and the new')+.2)
    label(330,440,'just adding',u,'red',48); formula(375,[('10','purple'),'+',('30','green'),'=',('40','red')],u+.2,115,62,every=.15); label(330,660,'new rule',v,'green',48); formula(595,[('10','purple'),'+','(',('30','green'),'−',('10','purple'),')','=',('30','green')],v+.2,115,62,every=.2); label(960,830,'only the difference is added',v+1.8,'yellow',50); ask([(560,740),(1480,740)],cue(0,"But not every"),2.6); note('The numbers are an example.')
def s13(b):
    t,u=cue(0,'it picks'),cue(0,'With one half'); label(960,265,'how strongly to write',.1,'yellow',54)
    with al(ez(.4)): line([(360,460),(1560,460)],LINE,10)
    ask([(360,460),(1560,460)],cue(0,'by itself'),2)
    for n,s in ((0,'0: keep the old'),(1,'1: take the new')): label(360+n*1200,550,s,t+.4+n*.5,'gray',42,w=520)
    x=360+1200*(.15+.35*ez(u,1.0))
    with al(ez(t+.3)): dot(x,460,28,TX['yellow'])
    label(960,400,'½',u+.6,'yellow',56); formula(650,[('10','purple'),'+',('½','yellow'),'×',('20','green'),'=',('20','purple')],u+.8,130,62,every=.2); label(960,860,'half of the difference',u+2.2,'green',46); ask([(560,800),(1380,800)],cue(0,'How does'),2.4); note('The numbers are an example.')
def s14(b):
    lines('linearAttention.py',[(283,'read the old value','blue',cue(0,'Read the')),(284,'remove it from the table','red',cue(0,'Remove')),(286,'mix the old and the new value','yellow',cue(0,'Mix')),(287,'write the mix','green',cue(0,'Then write'))],y=220,h=112,gap=22); ask([(110,850),(1810,850)],cue(1,'But what'),3); ask([(110,850),(1810,850)],cue(0,'Then write')+1.6,2.2,'green'); note('W is the memory. beta says how strongly to write.')
def s15(b):
    if G_()<b[1]-.05:
        t=cue(0,'They store'); u=cue(0,'and check'); tab(780,330,90,.1); label(960,760,'memory',.2,'purple',46)
        for i in range(4): bx(130,280+i*120,190,95,f'key {i+1}','orange',38,None,t+i*.5); bx(340,280+i*120,190,95,f'value {i+1}','green',38,None,t+.2+i*.5)
        arrow((560,510),(760,510),t+1,TX['purple'],9); arrow((1160,510),(1330,510),u,TX['green'],9); bx(1350,435,400,150,'right value?','green',50,None,u+.2); ask([(330,790),(330,850),(955,850),(955,790)],t+2.2,2.2,'purple')
    else:
        t,u,m=cue(1,'Normal linear'),cue(1,'With longer'),cue(1,'starts to'); label(90,250,'key length: pairs that fit',b[1]+.1,'gray',42,'l')
        hbars([('64 numbers',64,'gray',t,'64')]+[(f'{n} numbers',n,'orange',u+i*.9,str(n)) for i,n in enumerate((128,256,384))],y=290,x=460,W=1130,h=115,gap=150)
        with al(ez(m)): line([(460+1130*60/384,275),(460+1130*60/384,420)],TX['red'],6); 
        label(800,365,'first mistakes at about 60',m+.3,'red',42,'l'); ask([(1590,280),(1590,860)],cue(1,'And what'),2.4)
def s16(b):
    u,v=cue(1,'With just'),cue(1,'With the new'); w=cue(0,'At the end'); z=cue(0,'the same keys')
    for i,(k,val) in enumerate((('Anna','Rome'),('Ben','Oslo'),('Anna','Paris'),('Ben','Lima'),('Anna','Cairo'))): bx(130+i*340,290,300,150,val,'orange' if k=='Anna' else 'gray',54,k,z+i*.5); i and arrow((432+(i-1)*340,365),(468+(i-1)*340,365),z+i*.5-.1,MUT,5)
    with al(ez(cue(0,'only the latest'))): box(1476,276,328,178,None,TX['yellow'],6,16)
    label(960,545,'Anna’s city now?',w,'yellow',52); ask([(1200,528),(1640,528),(1640,470)],cue(0,'only the latest'),1.6)
    bx(200,640,700,170,'just adding','red',54,'fails',u); bx(1020,640,700,170,'the new rule','green',54,'learns it',v); ask(around(1020,640,700,170),cue(1,"Real language"),2.4); note('The cities are an example. In the test, 20 keys come back over 40 steps.')
def s17(b):
    if G_()<b[1]-.05:
        w=cue(0,'and guess'); s_=cue(0,'The score')
        words(330,250,['Paris','is','the','capital','of','?'],.2,'gray',200,100,{5:'yellow'},.3,46); ask(around(1400,250,200,100),w,2)
        for k,(x,V,c,n,t) in enumerate(((160,(.15,.9,.1,.12),'green','sure: low score',cue(0,'So a low')-.2),(1040,(.42,.5,.4,.46),'red','unsure: high score',s_))):
            for i,v in enumerate(V): h=300*v*ez(t+i*.15,.6); box(x+i*180,780-h,150,h,P[c][1],None,0,8)
            line([(x-20,780),(x+710,780)],MUT,4,ez(t)); label(x+345,850,n,t+.5,c,50,w=720)
        note('A sketch. Each bar is one possible next word, and its height is the chance.')
    else:
        a,d=cue(1,'With the new'),cue(1,'The normal'); label(90,250,'how unsure the model is (lower is better)',b[1]+.1,'gray',42,'l'); hbars([('linear attention',38.3,'gray',b[1]+.5,'38'),('with the new rule',35.5,'green',a+.4,'36'),('normal transformer',34.1,'blue',d,'34')],y=310,x=620,W=950,h=135,gap=185,mx=42); ask([(620,870),(1570,870)],cue(1,'But what'),2.6); note('The small models, on WikiText-103. The values are test perplexities.')
def s18(b):
    if G_()<b[1]-.05:
        t,u=cue(0,'Linear attention that'),cue(0,'With the new rule'); 
        for i in range(5): page(150+i*330,260,180,210,.1+i*.5,'gray',4,i); i and arrow((345+(i-1)*330,365),(465+(i-1)*330,365),.2+i*.5,TX['purple'],7)
        label(960,540,'one memory, never cleared',cue(0,'across all'),'purple',48); bx(200,620,700,170,'only adds','red',54,'breaks down',t); bx(1020,620,700,170,'the new rule','green',54,'keeps working',u)
        ask(around(1020,620,700,170),cue(0,'and even gets'),2.6)
        ask([(150,480),(1650,480)],cue(0,'Linear attention that'),2.4,'purple')
    else:
        t,u=cue(1,'A transformer'),cue(1,'But with'); label(90,250,'how unsure (lower is better)',b[1]+.1,'gray',42,'l'); hbars([('large memory',25.5,'blue',t,'26'),('small memory',65.5,'blue',u,'66'),('new rule, small memory',29.4,'green',cue(1,'the new rule wins'),'29')],y=310,x=700,W=900,h=135,gap=185,mx=70); ask([(700,870),(1600,870)],cue(1,"also takes some"),2.2); note('Blue is Transformer-XL. The large memory is about 48 times the small one.')
def s19(b): label(90,250,'words a second, in training',.1,'gray',42,'l'); hbars([('only adding',66,'gray',cue(0,'Without the'),'66,000'),('new rule',63,'green',cue(0,'With the new'),'63,000')],y=340,x=480,W=1050,h=160,gap=230); label(960,860,'almost the same speed',cue(0,"it's almost")+.4,'green',52)
def s20(b):
    ask([(280,298),(1640,298)],cue(0,'a memory that'),3,'purple',14)
    for i,(s,c,t) in enumerate((('linear attention writes to a memory','purple',.3),('the idea goes back to 1991','blue',cue(0,'The idea')),('longer keys: more room','orange',cue(1,'Longer keys')),('the new rule: replace old facts','green',cue(1,'And the new')))): bx(260,235+i*155,1400,125,s,c,48,None,t)
    label(960,895,'arxiv.org/abs/2102.11174',cue(1,'no longer'),TEAL,38)
