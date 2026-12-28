from blocks import *
import math
CH=['Introduction','The plan','The experts','Fusion','Results','How it’s built','In short']
kit.SEC={0:'#DDE1E8',1:TX['purple'],2:TX['blue'],3:TX['purple'],4:TX['orange'],5:TX['gray'],6:'#DDE1E8'}
M=[('s00',-1,'','Title'),('s01',0,'Introduction','Three experts, one student'),('s02',0,'Introduction','Three skills that can be checked'),
('s03',1,'The plan','Two ways to teach several skills'),('s04',1,'The plan','Studying the teacher’s text'),('s05',1,'The plan','The student writes, the teacher grades'),('s06',1,'The plan','One teacher per subject'),('s07',1,'The plan','The three stages'),('s08',1,'The plan','A signal on every token'),
('s09',2,'The experts','How an expert learns'),('s10',2,'The experts','Points for getting close'),('s11',2,'The experts','Better, and shorter'),
('s12',3,'Fusion','One fusion step'),('s13',3,'Fusion','How to read the scores'),('s14',3,'Fusion','The math for one answer'),('s15',3,'Fusion','The code: one number per token'),('s16',3,'Fusion','The code: one full step'),('s17',3,'Fusion','Getting closer to all three'),
('s18',4,'Results','Close to every expert'),('s19',4,'Results','It copied a trick, too'),('s20',4,'Results','Why the trick gets through'),('s21',4,'Results','Finishing in time helps everywhere'),
('s22',5,'How it’s built','Why start from the same model?'),('s23',5,'How it’s built','One machine, five slots'),('s24',5,'How it’s built','Time and cost'),('s25',5,'How it’s built','What to watch for'),('s26',6,'In short','Three experts, one student')]
META={a:(b,c,d) for a,b,c,d in M}
kit.FIGPRE='Article’s figure: '
FIG={'s01': 'the recipe', 's07': 'the three stages', 's09': 'one GRPO update', 's11': 'each expert’s progress', 's12': 'one fusion step', 's14': 'one short answer, scored', 's17': 'gap to each teacher', 's18': 'test accuracy', 's23': 'the five slots'}
SUB=(('blue','math'),('orange','instructions'),('green','puzzle'))
def lin(t,d): return max(0,min(1,(kit.G.T-t)/d))
def ico(k,cx,cy,s,t):
    c=SUB[k][0]
    with al(ez(t,.3)):
        box(cx-s,cy-s,2*s,2*s,P[c][0],P[c][1],4,16)
        if k==0: text(cx,cy+s*.22,'a + b',s*.62,TX[c],1,an='c')
        elif k==1:
            for i in range(3): box(cx-s*.68,cy-s*.62+i*s*.46,s*.26,s*.26,P[c][1],None,0,4); box(cx-s*.24,cy-s*.56+i*s*.46,s*(.9-.2*(i==1)),s*.14,P[c][1],None,0,3)
        else:
            for i in range(4): X=cx-s*.62+(i%2)*s*.68; Y=cy-s*.62+(i//2)*s*.68; box(X,Y,s*.56,s*.56,P[c][1],None,0,6); text(X+s*.28,Y+s*.42,'4788'[i],s*.42,BG,1,an='c')
def cf(name,*a,**k): kit.SRC=open('src_code/'+name).read().split('\n'); kit.CODE_NAME=name; return code(*a,**k)
def words(x,y,w,rows,t,d,marks=None,c='purple',seed=1,gap=62,h=34):
    R=random.Random(seed); W=[]
    for r in range(rows):
        X=x
        while True:
            l=R.choice([60,84,110,70,130])
            if X+l>x+w: break
            W.append((X,y+r*gap,l,R.random()<.2)); X+=l+18
    for i,(X,Y,l,bad) in enumerate(W):
        with al(ez(t+d*i/len(W),.15)): box(X,Y,l,h,P[c][1],None,0,8)
        if marks:
            with al(ez(marks[0]+marks[1]*i/len(W),.2)):
                if bad: box(X,Y,l,h,P['red'][0],RD,3,8); line([(X+6,Y+h/2),(X+l-6,Y+h/2)],RD,5,1,False)
                else: box(X-3,Y-3,l+6,h+6,TX[c],None,0,9)
def s00(b):
    title_slide(b[0],['Distilling Qwen3.8-27B','into Qwen3.8-27B'],['Three experts, combined into one student'],'Together AI','December 2026',[('Article','x.com/togethercompute/status/2136182121563623635'),('Code','github.com/togethercomputer/post-training-cookbook')])
    for i,(c,_) in enumerate(SUB):
        x=1340+i*190; person(x,262,38,-9,c); line([(x,358),(1530+(i-1)*56,450 if i!=1 else 435)],P[c][1],8,1,True)
    person(1530,548,56,-9,'purple')
def s01(b):
    u=cue(0,'Three copies'); W=('math','following','number puzzle')
    bx(90,440,320,170,'the base model','gray',40,'Qwen3.8-27B',.1)
    for i,(c,n) in enumerate(SUB):
        y=225+i*225; arrow((420,525),(590,y+75),u+i*.2,P[c][1],6)
        bx(600,y,400,150,n+' expert',c,40,'learns one skill',cue(0,W[i]))
    s=cue(1,'Then'); z=cue(1,'learns from')
    person(1450,470,84,s,'purple'); label(1450,725,'the student',s+.2,'purple',42); label(1450,780,'a fresh copy of the base model',s+.4,'gray',32)
    for i,(c,_) in enumerate(SUB): arrow((1012,300+i*225),(1285,470+i*45),z+i*.25,P[c][1],7)
    with al(ez(cue(1,'same model'))): text(960,900,'all of them: the same model underneath',38,INK,1,an='c')
def s02(b):
    X=(90,680,1270); t=(.1,cue(0,'An instruction'),b[1])
    for i,(c,n) in enumerate(SUB):
        with al(ez(t[i])): box(X[i],215,560,640,NEU,P[c][1],3,16); text(X[i]+280,285,n if i<2 else 'Game of 24',42,TX[c],1,an='c')
    label(370,430,'“… = 7”',.5,sz=54); label(370,560,'right?  1',cue(0,'right or'),'blue',46); label(370,640,'wrong?  0',cue(0,'wrong'),'red',46)
    label(370,790,'compared with the answer key',.9,'gray',30)
    label(960,420,'“Answer only in',t[1]+.3,sz=40); label(960,475,'lowercase letters.”',t[1]+.3,sz=40)
    label(960,580,'my answer is …',cue(0,'like writing'),'green',44); label(960,660,'My Answer Is …',cue(0,'only in'),'red',44); label(960,790,'checked by a small program',t[1]+.8,'gray',30)
    f=cue(1,'four numbers'); g=cue(1,'combine')
    for i,s in enumerate('4788'): bx(1325+i*116,345,100,100,s,'green',50,None,f+i*.12)
    label(1550,570,'(7 − 8 ÷ 8) × 4',g,sz=50); label(1550,660,'= 24 ✓',g+.7,'green',54); label(1550,790,'each number used once',g+.4,'gray',30)
    note('The three examples are ours. The reward rules are from the article.')
def s03(b):
    with al(ez(.1)): box(90,215,850,650,NEU,P['gray'][1],3,16); text(515,285,'mixed training',42,INK,1,an='c')
    u=cue(0,'pull'); a=ez(u,.4); T=kit.G.T; ph=(T-u)*2.4; q=(1-ez(b[1]+.5,1.0)); dx=a*46*math.sin(ph)*q
    X=515+dx; person(X,655,62,.1,'purple')
    for i,(c,n) in enumerate(SUB):
        px=250+i*265; ico(i,px,400,58,.6+i*1.0); line([(X+(i-1)*95,528 if i==1 else 580),(px+(1-i)*26,470)],P[c][1],8+5*a*q*(1+math.sin(ph+2.1*i)),ez(cue(0,'all together')+i*.1),True)
    label(515,836,'one model, all skills at once',.3,'gray',34)
    t=b[1]
    with al(ez(t)): box(980,215,850,650,NEU,PU,3,16); text(1405,285,'expert training',42,TX['purple'],1,an='c')
    for i,(c,n) in enumerate(SUB):
        px=1140+i*265; ico(i,px,380,58,t+.4+i*.2); arrow((px,446),(px,480),t+.7+i*.2,P[c][1],6); person(px,554,40,t+.8+i*.2,c)
    h=cue(1,'The hard part')
    for i,(c,_) in enumerate(SUB): arrow((1140+i*265,650),(1405+(i-1)*60,712 if i!=1 else 700),h+i*.12,P[c][1],6)
    with al(ez(h+.3)): dot(1405,752,42,PU); text(1405,771,'?',54,BG,1,an='c')
    label(1405,840,'how to combine them?',h+.6,'purple',34)
    note('In a comparison by Ma et al. (Xiaomi), one mixed run closed less of the gap to the experts than this method: 0.882 against 0.937.')
def s04(b):
    v=cue(0,'study')
    with until(b[1]):
        label(910,340,'= distillation',cue(0,'distillation'),'purple',42)
        person(260,460,80,.1,'blue'); label(260,700,'teacher',.2,'blue',42); person(1660,460,80,.3,'purple'); label(1660,700,'student',.4,'purple',42)
        with al(ez(cue(0,'behave'))): text(960,270,'“Learn to answer like the teacher.”',42,INK,1,an='c')
        for k in range(5): page(520+k*160,370,140,185,v+k*.22,'blue',5,k)
        arrow((400,470),(500,470),v,BL,7); arrow((1330,470),(1480,470),v+1.2,BL,7); label(910,640,'text the teacher wrote',v+.5,'blue',38)
    t=b[1]-.1
    with al(ez(t)):
        box(110,560,1700,160,NEU,None,0,20)
        for i in range(12): box(170+i*138,633,70,12,LINE,None,0,4)
    label(150,770,'text the teacher would write',t+.2,'blue',38,'l')
    q=lin(t+.4,cue(1,'lost')-t-.4); Q=[(170,640),(520,640),(800,632),(1010,600),(1180,520),(1340,410),(1480,330)]; line(Q,PU,12,q,False)
    if q>0:
        D=[math.dist(a,c) for a,c in zip(Q,Q[1:])]; z=q*sum(D); k=0
        while k<5 and z>D[k]: z-=D[k]; k+=1
        f=min(1,z/D[k]); dot(lerp(Q[k][0],Q[k+1][0],f),lerp(Q[k][1],Q[k+1][1],f),20,PU)
    label(560,540,'the student’s own text',t+.8,'purple',38); label(1130,480,'a mistake',cue(1,'mistake'),'red',38); label(1500,270,'lost, and hard to recover',cue(1,'lost'),'red',42)
def s05(b):
    w=cue(0,'The student writes'); g=cue(0,'the teacher grades'); m=cue(1,'For each')
    person(250,450,78,.1,'purple'); label(250,680,'student',.2,'purple',42)
    with al(ez(.2)): box(480,215,900,560,NEU,PU,4,18)
    arrow((395,470),(465,470),w,PU,7); words(530,265,800,8,w,2.2,(m+.2,4.5))
    person(1630,450,78,g,'blue'); label(1630,680,'teacher',g,'blue',42); arrow((1480,470),(1395,470),m,BL,7)
    k=cue(0,'a token is'); label(930,840,'each block = one token',k,sz=36) if False else None
    with al(ez(k)*(1-ez(b[1],.3))): text(930,846,'each block is one token',38,INK,1,an='c')
    r=cue(1,'Likely ones'); s=cue(1,'Unlikely')
    with al(ez(r)): box(500,825,60,34,TX['purple'],None,0,8)
    with al(ez(s)): box(960,825,60,34,P['red'][0],RD,3,8); line([(966,842),(1014,842)],RD,5,1,False)
    label(580,854,'likely: more of this',r,sz=36,an='l'); label(1040,854,'unlikely: less of this',s,sz=36,an='l')
def s06(b):
    g=cue(0,'each answer')
    with until(b[1]):
        person(270,470,78,.1,'purple'); label(270,700,'student',.1,'purple',42)
        for i,(c,n) in enumerate(SUB):
            y=280+i*225; k=ez(g+i*.4,1.2); line([(430,470),(1330,y)],LINE,5,ez(.3+i*.15,.5),False)
            ico(i,lerp(620,1130,k),lerp(470+(i-1)*150,lerp(470,y,.778),k),60,.3+i*.15); person(1480,y,46,.5+i*.15,c); label(1590,y+22,n,.5+i*.15,c,40,'l')
    t=b[1]; e=cue(1,'Here')
    with al(ez(t)): box(90,215,820,640,NEU,P['gray'][1],3,16); text(500,285,'mixed training',42,INK,1,an='c')
    for i in range(3): page(200+i*220,350,170,225,cue(1,'Mixed')+i*.15,'gray',5,i)
    for i in range(3): label(285+i*220,660,('pass','fail','pass')[i],cue(1,'one pass')+i*.2,('green','red','green')[i],44)
    label(500,800,'one mark per assignment',cue(1,'one pass')+.7,'gray',34)
    with al(ez(e)): box(1010,215,820,640,NEU,PU,3,16); text(1420,285,'this method',42,TX['purple'],1,an='c')
    for i,(c,n) in enumerate(SUB):
        x=1120+i*220; page(x,350,170,225,e+.2+i*.15,'purple',5,i)
        for k in range(5): label(x+190,393+k*38,'✗' if (i,k) in((0,3),(1,1),(2,2)) else '✓',cue(1,'marked')+k*.15+i*.1,'red' if (i,k) in((0,3),(1,1),(2,2)) else c,28)
        person(x+85,680,32,cue(1,'by an expert')+i*.15,c)
    label(1420,810,'every line, by the right expert',cue(1,'by an expert')+.5,'purple',34)
def tb(x,y,v,c,t,k):
    "one token's little bar chart; the sampled token is colored"
    with al(ez(t)):
        for i,h in enumerate(v): box(x+i*26,y-h,20,h,P[c][1] if i==k else P['gray'][1],None,0,3)
def s07(b):
    s2=cue(1,'Second'); s3=cue(1,'Third')
    for x,w,n,c,t in ((90,330,'1  Start','gray',.1),(450,430,'2  One expert per skill','gray',s2),(910,920,'3  Distill into one student','purple',s3)): bx(x,205,w,80,n,c,34,None,t)
    bx(110,440,290,170,'base model','gray',40,'Qwen3.8-27B',.4); label(255,665,'shared by everyone',cue(0,'shared'),'gray',30); label(255,710,'knows the basics',cue(0,'knows'),'gray',30)
    for i,(c,n) in enumerate(SUB):
        y=350+i*170; arrow((410,525),(478,y+55),s2+.2+i*.15,INK,5); bx(490,y,270,110,n,c,36,None,s2+.3+i*.15); arrow((768,y+55),(806,y+55),s2+.5+i*.15,INK,4); person(845,y+45,24,s2+.6+i*.15,c)
    w=cue(1,'the student writes'); r=cue(1,'its teacher'); u=cue(1,'the student updates')
    bx(920,505,210,120,'student','purple',38,None,s3)
    V=[([24,68,20,36],1),([62,26,18,40],0),([18,30,50,66],3)]; Z=[([26,72,20,30],1),([18,26,70,34],0),([16,28,44,70],3)]
    for k,(yy,c,t,L,n) in enumerate(((455,'purple',w,V,'1  the student writes'),(835,'blue',r+.3,Z,'2  the teacher scores the same tokens'))):
        with al(ez(t)): box(1200,yy-110,380,130,NEU,None,0,12)
        for i,(v,q) in enumerate(L): tb(1225+i*125,yy,v,c,t+.15+i*.15,q)
        label(1390,yy-128 if k==0 else yy+58,n,t,c,30)
    path([(1025,495),(1025,400),(1190,400)],w,PU,5)
    path([(1590,400),(1720,400),(1720,500)],r-.1,INK,5); person(1720,575,38,r,'blue'); label(1720,700,'its teacher',r,'blue',30); path([(1720,725),(1720,780),(1592,780)],r+.2,INK,5)
    bx(1220,545,350,90,'compare each token','purple',30,None,u-.5); arrow((1390,480),(1390,538),u-.5,INK,4); arrow((1390,722),(1390,642),u-.5,INK,4); label(1040,670,'3  the student updates',u,'purple',30); arrow((1212,590),(1138,575),u,PU,6)
def s08(b):
    t=cue(0,'A teacher')
    label(90,270,'reinforcement learning',.1,'gray',40,'l'); words(90,310,1240,2,.3,.8,None,'gray',5); arrow((1370,355),(1460,355),cue(0,'one number'),INK,7); bx(1480,300,350,110,'1 number','gray',46,None,cue(0,'one number'))
    label(90,540,'a teacher',t,'purple',40,'l'); words(90,580,1240,2,t+.1,.6,None,'purple',5)
    R=random.Random(5); n=0
    for r in range(2):
        X=90
        while True:
            l=R.choice([60,84,110,70,130])
            if X+l>1330: break
            R.random(); s=cue(0,'gives a number')+n*.07
            with al(ez(s,.2)): dot(X+l/2,628+r*62-2,6,YL)
            X+=l+18; n+=1
    arrow((1370,625),(1460,625),cue(0,'each token'),INK,7); bx(1480,570,350,110,'1 per token','purple',46,None,cue(0,'each token'))
    u=cue(1,'1,000 tokens'); v=cue(1,'1,000 training'); label(850,820,'1,000 tokens',u,YL,56,'r'); arrow((880,800),(1010,800),v,YL,8); label(1040,820,'1,000 signals, not 1',v+.2,YL,56,'l')
RW=[1,0,1,1,0,0,1,0]
def s09(b):
    r=cue(0,'a right'); m=cue(1,'the average'); g=cue(1,'So right')
    bx(90,440,300,150,'one question','blue',42,None,.1)
    for i,v in enumerate(RW):
        y=205+i*84; line([(400,515),(560,y+34)],MUT,4,ez(cue(0,'8 answers')+i*.08),True)
        bx(575,y,330,68,f'answer {i+1}','blue',32,None,cue(0,'8 answers')+i*.08+.1); label(990,y+48,str(v),r+i*.12,'green' if v else 'red',44)
        label(1190,y+48,'+0.5' if v else '−0.5',g+(0 if v else cue(1,'and wrong')-g)+i*.05,'green' if v else 'red',42)
    label(990,900,'reward',r,'gray',30); label(1190,900,'minus the average',g,'gray',30,w=230)
    bx(1430,215,400,130,'average: 0.5','gray',42,'4 right out of 8',m)
    e=b[2]
    label(1630,470,'every token of answer 1',e,sz=32); 
    for k in range(4):
        with al(ez(cue(2,'same number')+k*.12)): box(1440+k*98,510,84,54,P['green'][1],None,0,8); text(1482+k*98,548,'+0.5',28,BG,1,an='c')
    label(1630,650,'every token of answer 2',e+.3,sz=32)
    for k in range(4):
        with al(ez(cue(2,'same number')+.5+k*.12)): box(1440+k*98,690,84,54,P['red'][1],None,0,8); text(1482+k*98,728,'−0.5',28,BG,1,an='c')
    label(1630,860,'GRPO',cue(2,'GRPO'),'blue',64)
def s10(b):
    f=lambda d:.2+.4*.5**(d/5)+(.4 if d==0 else 0); x0,x1,y0,h=230,1230,810,520
    X=lambda d:x0+(x1-x0)*d/20; Y=lambda v:y0-h*v; t=cue(0,'bonus')
    with al(ez(.1)):
        line([(x0,y0),(x1,y0)],MUT,3,1,False); line([(x0,y0),(x0,y0-h-20)],MUT,3,1,False)
        for d in (0,5,10,15,20): text(X(d),y0+44,str(d),30,MUT,an='c')
        for v in (0,.2,1): text(x0-20,Y(v)+10,f'{v:g}',32,MUT,an='r')
        text(730,y0+92,'distance from 24',32,MUT,an='c'); text(x0-90,250,'reward',32,MUT,an='l')
    v=cue(0,'valid'); line([(x0,Y(.2)),(x1,Y(.2))],GN,4,ez(v,.8),False,[10,8]); label(X(20),Y(.2)+44,'a valid formula: 0.2',v+.3,'green',34,'r')
    curve([(X(d/2),Y(.2+.4*.5**(d/10))) for d in range(0,41)],GN,t,1.6,9)
    a=cue(1,'miss by 5'); z=cue(1,'Hit 24')
    line([(X(5),y0),(X(5),Y(.4))],YL,4,ez(a),False); 
    with al(ez(a+.2)): dot(X(5),Y(.4),15,YL)
    label(X(5)+34,Y(.4)-22,'5 away: 0.4',cue(1,'0.4'),YL,42,'l')
    with al(ez(z)): dot(X(0),Y(1),17,GN); 
    label(X(0)+40,Y(1)+16,'exactly 24: 1',z,'green',42,'l')
    with al(ez(a)): box(1330,280,500,360,NEU,YL,3,16)
    label(1580,350,'5 away',a,YL,40); label(1580,430,'valid formula      0.2',a+.3,sz=36); label(1580,490,'half of 0.4          0.2',a+.6,sz=36); label(1580,590,'total  0.4',cue(1,'0.4'),YL,46)
    label(1580,740,'final test: only 24 counts',cue(1,'In the final'),'gray',36)
def s11(b):
    D=(([52,73,80,81,78,82],'blue','math'),([83.5,86.8,91.2,91.2,93.4,95.6],'orange','instructions'),([73,90,93,86,90,90],'green','puzzle')); t=cue(0,'In 50')
    for i,(v,c,n) in enumerate(D):
        x=130+i*590; y0,h=600,330; Y=lambda q:y0-h*(q-50)/50
        with al(ez(.1+i*.2)):
            text(x+240,240,n,40,TX[c],1,an='c')
            for q in (50,75,100): line([(x,Y(q)),(x+490,Y(q))],LINE,2,1,False); text(x-10,Y(q)+9,str(q),24,MUT,an='r')
            text(x,y0+38,'0',24,MUT,an='c'); text(x+490,y0+38,'50 steps',24,MUT,an='r')
        curve([(x+98*k,Y(q)) for k,q in enumerate(v)],P[c][1],t+i*1.9,1.8,8); label(x+490,Y(v[-1])-22,f'{v[-1]:g}%',t+1.7+i*1.9,c,34,'r')
        label(x+(14 if v[0]>60 else 78),Y(v[0])+(44 if v[0]>60 else -4),f'{v[0]:g}%',t+i*1.9,c,30,'l')
    u=cue(1,'cut off'); 
    label(960,682,'questions answered correctly, small test set',cue(0,'small'),'gray',30)
    label(90,735,'math answers cut off by the length limit',cue(1,'length'),sz=34,an='l')
    with al(ez(cue(1,'length'))): text(90,800,'base model',32,INK,2); text(90,870,'math expert',32,INK,2)
    box(330,768,1200*.41*2*ez(u,.9),44,GY,None,0,6); label(330+1200*.82+20,802,'41%',u+.6,sz=36,an='l'); w=cue(1,'only 2'); box(330,838,1200*.022*2*ez(w,.5),44,BL,None,0,6); label(330+1200*.044+20,872,'2.2%',w+.3,'blue',36,'l')
    note('Points read off the article’s chart, on small monitoring sets. The cut-off shares are from the full test set.')
def s12(b):
    q=cue(0,'16 questions'); w=cue(0,'The student writes'); r=b[1]; n=cue(1,'only score')
    with al(ez(.1)): box(90,195,1740,690,None,LINE,3,20)
    for i,(c,m) in enumerate(SUB): bx(120,240+i*120,300,95,'16 '+m,c,34,None,q+i*.15); arrow((428,288+i*120),(505,375+i*35),w-.3,INK,4)
    with al(1-ez(w)): bx(515,310,330,210,'student','purple',40,None,cue(0,'fusion'))
    bx(515,310,330,210,'student writes','purple',40,'4 answers each',w); label(945,370,'192',cue(0,'192'),INK,40); label(945,480,'answers',cue(0,'192'),'gray',30); arrow((853,415),(1035,415),cue(0,'192'),INK,5)
    with al(ez(r)): kit.ctx.new_path(); [(kit.ctx.move_to if k==0 else kit.ctx.line_to)(*p) for k,p in enumerate(((1140,325),(1235,415),(1140,505),(1045,415)))]; kit.ctx.close_path(); kit.src(YL); kit.ctx.set_line_width(4); (None if kit.G.probe else kit.ctx.stroke()); text(1140,408,'which',28,INK,1,an='c'); text(1140,442,'skill?',28,INK,1,an='c')
    for i,(c,m) in enumerate(SUB): arrow((1240 if i==1 else 1200,415+(i-1)*36),(1395,290+i*125),r+.4+i*.2,P[c][1],5); bx(1405,240+i*125,380,100,m+' teacher',c,34,'frozen: only scores',.4+i*.5)
    e=cue(1,"don't write")
    with al(ez(e)*(1-ez(b[2],.3))): text(1595,660,'no writing, no learning now',30,MUT,1,an='c')
    with al(ez(n)*(1-ez(b[2],.3))): text(1595,715,'−0.2   −0.1   −3.0',36,TX['blue'],1,an='c')
    g=cue(2,'The scores'); u=cue(2,'the student is'); x=cue(2,'the next')
    path([(1595,598),(1595,680)],g,INK,5); bx(1300,690,490,130,'one number per token','purple',38,'teacher − student',g+.2); arrow((1290,755),(1000,755),u-.1,INK,5); bx(600,690,390,130,'student updates','purple',40,None,u)
    path([(680,680),(680,530)],x,PU,7); label(655,618,'next step',x,'purple',34,'r')
def s13(b):
    X=lambda v:180+1560*(v+4)/4; y=420; t=cue(0,'0 means'); D=((-.1,'90%',BL,'Minus 0.1'),(-.7,'50%',PU,'Minus 0.7'),(-3,'5%',RD,'minus 3'))
    line([(X(-4),y),(X(0),y)],MUT,6,1,False)
    for v in (-4,-3,-2,-1,0): line([(X(v),y-14),(X(v),y+14)],MUT,4,1,False); text(X(v),y+58,str(v).replace('-','−'),36,MUT,an='c')
    label(X(0),y-60,'certain',t,'green',42); arrow((X(-1.0),y-85),(X(-3.6),y-85),cue(0,'further'),INK,6); label(X(-2.3),y-110,'less and less likely',cue(0,'further'),sz=40)
    for i,(v,p,c,w) in enumerate(D):
        s=cue(1,w); x=(1430,960,490)[i]
        with al(ez(s)): dot(X(v),y,20,c); box(x-190,560,380,300,NEU,c,3,16); text(x,630,'score '+str(v).replace('-','−'),40,INK,1,an='c'); text(x,712,'≈ '+p,58,c,1,an='c'); box(x-150,770,300,34,LINE,None,0,10)
        box(x-150,770,300*math.exp(v)*ez(s+.2,.7),34,c,None,0,10); 
    note('chance = e to the power of the score. Rounded.')
TK=['So','the','total','is','18','.']; ST=[-.2,-.1,-.5,-.1,-.7,-.3]; TE=[-.2,-.1,-.3,-.1,-3.0,-.4]
f1=lambda v,s='':('0.0' if abs(v)<.05 else (s if v>0 else '−')+f'{abs(v):.1f}')
def s14(b):
    a=cue(0,'So the'if False else 'so the total'); t=cue(0,'the teacher'); s=cue(0,'subtract'); d=s+.9
    z=cue(2,'But look')
    for y,n,m,c,u in ((250,'student’s tokens','','purple',.1),(395,'teacher’s score','','blue',t),(520,'student’s score','','purple',s),(665,'teacher − student','','gray',d)): label(480,y+18,n,u,c,38,'r')
    for i,w in enumerate(TK):
        x=530+i*218; hot=i==4; g=TE[i]-ST[i]
        bx(x,205,195,95,w,'purple',42,None,a+i*.2 if i else a); label(x+97,410,f1(TE[i]),t+i*.08,'blue',44); label(x+97,535,f1(ST[i]),s+i*.08,'purple',44)
        c='gray' if abs(g)<.05 else ('green' if g>0 else 'red'); bx(x,605,195,95,f1(g,'+'),c,44,None,d+i*.12)
        with al(ez(z)*(1 if hot else 0)): box(x-10,190,215,525,None,YL,5,18)
    line([(530,565),(1815,565)],LINE,3,ez(s),False)
    for yy,w in ((487,'minus 0.7'),(362,'the teacher minus')):
        with al(ez(cue(2,w))): box(1407,yy,185,68,None,YL,4,12)
    with al(ez(cue(1,'“total”'))*(1-ez(z))): box(520+2*218,190,215,525,None,YL,5,18)
    k=cue(1,'near 0'); label(725,790,'almost the same: no change',k,'gray',34); label(1064,790 if 0 else 850,'a small push up',cue(1,'small push up'),'green',38); arrow((1064,815),(1064,712),cue(1,'small push up'),GN,5)
    v=cue(2,'strong push'); label(1500,850,'a strong push down',v,'red',42); arrow((1500,715),(1500,805),v,RD,8)
    note('Illustrative numbers from the article.')
def s15(b):
    c=cue(0,'takes the gap'); l=b[1]
    cf('distill.py',90,205,1120,[(64,68),(71,71),(76,79)],[((66,67,68),c,cue(0,'and flips')),((76,),cue(0,'and flips'),l),((77,78),l,99)],sz=22)
    bx(1270,215,560,140,'gap','gray',44,'student − teacher',c); arrow((1550,362),(1550,408),cue(0,'and flips'),INK,6); bx(1270,415,560,140,'flip the sign','purple',44,'teacher − student',cue(0,'and flips'))
    arrow((1550,562),(1550,608),l,INK,6); bx(1270,615,560,140,'limit','yellow',44,'never beyond −5 or +5',l)
    label(1550,820,'their run: no limit yet',cue(1,'The run'),'gray',36)
    note('From Together AI’s code: post_training_cookbook/mopd/distill.py, shortened.')
def s16(b):
    A=[('samples','1  student writes','purple',(150,151,152,153,154,155)),('The teachers','2  teachers score','blue',(179,)),('Each token','3  one number per token','purple',(197,198,199,200))]
    H=[]; C=[cue(0,w) for w,*_ in A]+[cue(1,'trains'),cue(1,'new weights')]; L=[a[3] for a in A]+[(202,),(216,)]
    for i,(ls,s) in enumerate(zip(L,C)): H.append((ls,s,C[i+1] if i<4 else 99))
    cf('train.py',90,205,1190,[(150,153),(179,179),(197,200),(202,202),(216,216)],H,sz=22)
    N=A+[('','4  student trains','purple',0),('','5  new weights go back','green',0)]
    for i,a in enumerate(N): bx(1330,215+i*132,500,100,a[1],a[2],34,None,C[i])
    note('From Together AI’s code: post_training_cookbook/mopd/train.py, shortened.')
KL= {'blue': [0.0388, 0.0343, 0.0085, 0.0052, 0.0085, 0.0067, 0.0067, 0.0052, 0.0052, 0.0046, 0.0043, 0.0046, 0.004, 0.0034, 0.0025, 0.0028, 0.0025, 0.0022, 0.0016, 0.0016, 0.0016, 0.0016, 0.0016, 0.0019, 0.001, 0.0013, 0.0013, 0.001, 0.001, 0.0013, 0.0013, 0.0013, 0.001, 0.001, 0.001, 0.001, 0.001, 0.001, 0.0007, 0.0007, 0.001, 0.001, 0.001, 0.001, 0.0007, 0.0007, 0.0004, 0.0007, 0.0004, 0.0007], 'orange': [0.0471, 0.0519, 0.0539, 0.0418, 0.0302, 0.0432, 0.0569, 0.0296, 0.0438, 0.0233, 0.0284, 0.0311, 0.0272, 0.0266, 0.0135, 0.0195, 0.0331, 0.023, 0.0165, 0.0195, 0.0129, 0.0129, 0.0132, 0.0215, 0.0156, 0.0129, 0.0094, 0.0201, 0.0129, 0.0106, 0.0085, 0.0192, 0.012, 0.0064, 0.007, 0.0064, 0.0091, 0.0064, 0.0168, 0.0082, 0.0076, 0.0061, 0.0067, 0.0076, 0.007, 0.0073, 0.0049, 0.0052, 0.0067, 0.0046], 'green': [0.07, 0.0641, 0.0534, 0.0459, 0.0397, 0.0367, 0.0346, 0.0266, 0.0227, 0.0198, 0.0215, 0.0183, 0.0141, 0.0117, 0.0067, 0.0061, 0.0052, 0.0049, 0.0052, 0.004, 0.004, 0.0037, 0.0034, 0.0034, 0.0034, 0.0028, 0.0022, 0.0028, 0.0022, 0.0019, 0.0019, 0.0025, 0.0019, 0.0013, 0.0016, 0.0019, 0.0013, 0.0016, 0.0013, 0.0013, 0.0016, 0.0019, 0.0016, 0.0013, 0.001, 0.001, 0.001, 0.0013, 0.001, 0.001]}
def s17(b):
    x0,x1,y0,h=200,1180,770,500; Y=lambda v:y0-h*v/.075; t=cue(0,'This chart')
    with al(ez(.1)):
        for v in (0,.02,.04,.06): line([(x0,Y(v)),(x1,Y(v))],LINE,2,1,False); text(x0-14,Y(v)+9,f'{v:g}',26,MUT,an='r')
        for s in (1,10,20,30,40,50): text(x0+(x1-x0)*(s-1)/49,y0+42,str(s),26,MUT,an='c')
        text(690,y0+88,'fusion step',30,MUT,an='c'); text(90,235,'gap to the teacher',32,INK,1)
    for i,(c,n) in enumerate(SUB): curve([(x0+(x1-x0)*k/49,Y(v)) for k,v in enumerate(KL[c])],P[c][1],.6+i*.2,4.2,6); label(620+i*(170 if i<2 else 210),290,n,.6+i*.2,c,34)
    label(1180,360,'0 = they behave the same',cue(0,'At 0'),INK,34,'r')
    u=cue(1,'Its answers'); label(1540,260,'share of all tokens',u,sz=38)
    for i,(c,v) in enumerate((('blue',51),('green',40),('orange',9))):
        s=u+.3+i*.3; hh=(9*46/9)*0+v*4.6; yy=310+[0,51*4.6+6,91*4.6+12][i]
        with al(ez(s)): box(1410,yy,260,hh,P[c][1],None,0,8); text(1700,yy+hh/2+13,f'{v}%',38,TX[c],1)
    label(1540,850,'longer answers pull harder',cue(1,'Subjects'),'gray',36)
    note('Curves measured from the article’s chart: reverse KL per token. Shares are averages over the run.')
def s18(b):
    D=((54.2,79.0,77.8),(80.6,94.4,92.9),(72.1,90.3,89.5)); y0=790; t=cue(0,'the student')
    with until(b[1]):
        line([(130,y0),(1790,y0)],LINE,5,1,False)
        for i,((c,n),v) in enumerate(zip(SUB,D)):
            x=400+i*560
            for k,(q,cc,s) in enumerate(((v[0],'gray',.2),(v[1],c,.6),(v[2],'purple',t))): hh=4.9*q; box(x-210+k*145,y0-hh*ez(s+i*.2,.9),125,hh*ez(s+i*.2,.9),P[cc][1],None,0,8); label(x-147+k*145,y0-hh-16,f'{q}',s+i*.2+.6,cc,36)
            label(x-2,846,n,.3+i*.2,c,40)
        for i,(cc,n,s,x) in enumerate((('gray','base model',.2,480),('blue','the expert',.6,860),('purple','the student',t,1200))):
            with al(ez(s)): box(x,215,30,30,P[cc][1],None,0,6); text(x+44,241,n,34,INK,2)
        label(960,905,'correct answers, in %',.4,'gray',30)
    u=b[1]; label(90,265,'average over all three skills',u,sz=42,an='l')
    for i,(n,v,c) in enumerate((('base model',69.0,'gray'),('puzzle expert',76.3,'green'),('instructions expert',81.7,'orange'),('math expert',82.7,'blue'),('the student',86.7,'purple'))):
        s=u+.2+i*.25 if i<4 else cue(1,'86.7')-.3; y=310+i*112; label(90,y+54,n,s,c,38,'l'); box(520,y,12*v*ez(s,.8),80,P[c][1],None,0,8); label(520+12*v+24,y+55,f'{v}',s+.6,c,44,'l')
def ecard(x,y,w,h,c,t,d,t0,sz=52):
    with al(ez(t0,.3)): box(x,y,w,h,P[c][0],P[c][1],4,18)
    for i in range(18):
        with al(ez(t+.1+d*i/18,.12)): text(x+w*(.09+.103*(i%9)),y+h*.44+(i//9)*h*.34,'e',sz,TX[c],1,an='c')
def s19(b):
    with al(ez(.1)): box(90,205,1740,160,NEU,MUT,3,18)
    label(130,268,'“The letter e should appear 18 times.',cue(0,'the letter'),YL,40,'l'); label(130,328,'Write a query to find all customers who bought more than 3 items.”',cue(0,'The task'),sz=40,an='l')
    R=[('base model','gray',.6),('instructions expert','orange',b[1]),('the student','purple',b[2])]
    for i,(n,c,t) in enumerate(R): y=400+i*172; label(430,y+82,n,t if i else .6,c,35,'r')
    with al(ez(.8)): box(460,400,850,145,P['gray'][0],GY,3,18); text(885,486,'SELECT * FROM customers …',40,INK,2,an='c')
    ecard(460,572,850,145,'orange',cue(1,'wrote only'),1.6,b[1],46); ecard(460,744,850,145,'purple',b[2]+.2,1.2,b[2],46)
    for i,(k,c,t) in enumerate(((19,'orange',cue(1,'19 of 21')),(18,'purple',cue(2,'18 of the')))):
        y=572+i*172; label(1590,y+58,f'{k} of 21 questions',t,c,38)
        for j in range(21):
            with al(ez(t+j*.03,.2)): dot(1385+j*20.5,y+100,8,P[c][1] if j<k else LINE)
    note('The request is shortened. Base model’s answer: SELECT * FROM customers WHERE items > 3;')
def s20(b):
    t=cue(0,'The checker')
    with until(b[1]):
        ecard(90,220,760,200,'orange',.1,.8,.1); arrow((870,320),(1010,320),t,INK,7); bx(1020,220,420,200,'count the e’s','gray',44,'18?  yes',t); arrow((1455,320),(1560,320),cue(0,'So nonsense'),INK,7); label(1690,345,'✓ passes',cue(0,'So nonsense')+.2,'green',50,w=260)
        cf('ifeval.py',90,480,1740,[(50,54)],[((54,),t,99)],sz=30)
    u=cue(1,'It only'); w=cue(1,'But that')
    with until(b[2]):
        person(300,440,76,b[1],'purple'); label(300,670,'student',b[1],'purple',42); person(1620,440,76,b[1]+.2,'orange'); label(1620,670,'its teacher',b[1]+.2,'orange',42)
        page(640,300,240,320,u-.3,'purple',6,2); page(1040,300,240,320,u,'orange',6,2); label(960,485,'=',cue(1,'what its teacher'),sz=80); label(960,710,'good score only if they match',cue(1,'what its teacher'),sz=40)
        label(960,810,'so good habits and tricks both pass on',w+.4,'red',42)
    v=b[2]
    for i,(c,n) in enumerate(SUB): person(260+i*240,340,54,v+i*.1,c); page(200+i*240,500,120,160,cue(2,'read')+i*.2,c,5,i)
    with al(ez(cue(2,'read')+.6)): kit.ctx.new_path(); kit.src(YL); kit.ctx.set_line_width(12); kit.ctx.arc(500,575,98,0,7); (None if kit.G.probe else kit.ctx.stroke()); line([(570,645),(640,715)],YL,16,1,False)
    label(500,800,'read first',cue(2,'read')+.6,YL,46); arrow((880,520),(1130,520),cue(2,'before'),PU,8); person(1400,470,90,cue(2,'before'),'purple'); label(1400,740,'then combine',cue(2,'before'),'purple',46)
def s21(b):
    label(90,265,'the puzzle',.1,'green',40,'l'); label(1690,560,'never trained on it',cue(0,'without'),'blue',34)
    for i,(n,v,c,s) in enumerate((('base model',72.1,'gray',.3),('math expert',87.6,'blue',cue(0,'The math expert')))): y=310+i*105; label(90,y+52,n,s,c,36,'l'); box(400,y,11*v*ez(s,.8),76,P[c][1],None,0,8); label(400+11*v+24,y+53,f'{v}%',s+.6,c,42,'l')
    label(1690,420,'+15.5',cue(0,'15.5'),'green',72); label(1690,475,'points',cue(0,'points'),'green',34)
    u=b[1]; label(90,620,'average length of its puzzle answers',cue(1,'Its puzzle')-.6,sz=38,an='l')
    for i,(n,v,c,s,k) in enumerate((('base model',1245,'gray',cue(1,'Its puzzle')-.4,'28% cut off'),('math expert',761,'blue',cue(1,'much shorter')-.2,'12% cut off'))): y=655+i*105; label(90,y+52,n,s,c,36,'l'); box(400,y,.7*v*ez(s,.8),76,P[c][1],None,0,8); label(400+.7*v+24,y+53,f'{v:,} tokens',s+.5,c,38,'l'); label(1690,y+53,k,cue(1,'fewer')+i*.2,'red' if i==0 else 'green',38)
def s22(b):
    s=cue(0,'tried'); g=b[1]
    for i,(x,n,c) in enumerate(((90,'same starting model','purple'),(980,'trained separately','red'))):
        t=.1 if i==0 else s
        with al(ez(t)): box(x,210,850,620,NEU,P[c][1],3,16); text(x+425,280,n,42,TX[c],1,an='c')
        d=(130,310)[i]; cx=x+425; person(cx-d,440,56,t+.2,'purple'); person(cx+d,440,56,t+.4,'blue'); label(cx-d,612,'student',t+.2,'purple',34); label(cx+d,612,'teacher',t+.4,'blue',34)
        line([(cx-d+92,440),(cx+d-92,440)] if i else [(cx-34,440),(cx+34,440)],YL,8,ez(t+.7),False)
        label(cx,720,('gap at the start: 0.04','gap at the start: 0.19')[i],g+i*.4,YL,40)
    label(515,800,'the student can follow',g+.3,'gray',36); label(1405,800,'math score fell below its start',cue(1,'And the'),'red',38)
    label(960,884,'introduced by Ma et al., a team at Xiaomi',cue(0,'The team'),'gray',30)
    note('The gap is the reverse KL per token.')
def s23(b):
    B=cue(0,'The big'); a=cue(0,'Each expert'); f=cue(1,'First'); t=cue(1,'Then')
    bx(90,770,1740,110,'one base model, loaded once','gray',44,None,B); line([(960,765),(960,765)],GY,1,1,False)
    five=cue(1,'five slots')
    for p,(x,n,tt) in enumerate(((90,'first: training',f),(1010,'then: distilling',t))):
        label(x+410,250,n,tt,sz=40)
        for i in range(5):
            y=280+i*94
            fl=tt+.2+i*.2 if i<3 else cue(1,'next to') if i==3 and p else 99
            with al(ez(five+i*.1)*(1-ez(fl))): box(x,y,820,78,None,LINE,3,12); text(x+410,y+51,'free',30,MUT,an='c')
            if i<3: bx(x,y,820,78,SUB[i][1]+(' expert' if p==0 else ' teacher'),SUB[i][0],36,None,tt+.2+i*.2)
            elif i==3 and p==1: bx(x,y,820,78,'student','purple',36,None,cue(1,'next to'))
    arrow((920,420),(1000,420),t,INK,7)
    with until(five):
        for i,c in enumerate(('blue','orange','green','purple')): bx(180+i*400,480,360,130,'add-on',c,40,('math','instructions','puzzle','student')[i],(a+i*.5 if i<3 else cue(0,'the student'))); arrow((360+i*400,622),(360+i*400,758),(a+.3+i*.5 if i<3 else cue(0,'small add-on')),P[c][1],6)
def s24(b):
    D=(('experts',62,75,'blue'),('fusion',33,39,'purple'),('testing',6,8,'gray')); t=cue(0,'100 minutes'); d=cue(0,'122'); x=0; k=1640/101
    label(960,330,'about 100 minutes',t,sz=60); label(960,740,'about $122 of GPU time',d,YL,60)
    for i,(n,m,c,cc) in enumerate(D):
        X=140+k*sum(q[1] for q in D[:i]); s=.2+i*.35
        with al(ez(s)): box(X+3,420,k*m-6,130,P[cc][0],P[cc][1],4,12)
        if i<2: label(X+k*m/2,480,n,s,cc,42); label(X+k*m/2,528,f'{m} min',s,sz=32)
        else: label(X+k*m/2,408,n,s,cc,32)
        label(X+k*m/2,610,f'${c}',d+i*.2,YL,44)
    with al(ez(cue(0,'Most of'))): box(134,412,k*62+10,146,None,YL,6,16)
    note('Estimates by Together AI, on one resource at $72 an hour. They say the real figures are likely somewhat higher.')
def s25(b):
    I=((cue(0,'You train'),'more computing','every expert first, then the student','gray'),(cue(0,'Skills with'),'short answers count less','fewer tokens, less influence','yellow'),(cue(0,'And bad'),'bad habits come along','the student copies what its teacher does','red'))
    for i,(t,a,s,c) in enumerate(I):
        y=225+i*215
        with al(ez(t)): box(90,y,1740,180,NEU,P[c][1],3,16); text(560,y+82,a,46,TX[c],1); text(560,y+138,s,36,INK,2)
        if i==0:
            for k,cc in enumerate(('blue','orange','green','purple')): person(165+k*88,y+82,22,t+.2+k*.2,cc)
        if i==1:
            for k,(w,cc) in enumerate(((330,'blue'),(260,'green'),(58,'orange'))): box(150,y+36+k*40,w*ez(t+.2+k*.2,.6),28,P[cc][1],None,0,6)
        if i==2: page(160,y+30,100,122,t+.2,'orange',5,2); arrow((275,y+90),(345,y+90),t+.5,RD,6); page(360,y+30,100,122,t+.7,'purple',5,2)
    with al(ez(.1)*(1-ez(cue(0,'You train')-.1,.2))): text(960,520,'Three downsides',60,INK,1,an='c')
def s26(b):
    t=cue(0,'Then let'); r=cue(0,'the right expert')
    for i,(c,n) in enumerate(SUB): person(300+i*260,300,52,.2+i*.35,c); label(300+i*260,460,n,.2+i*.35,c,34)
    person(560,660,74,t,'purple'); label(560,870,'one student',t,'purple',42)
    for i,(c,_) in enumerate(SUB): arrow((300+i*260,485),(560+(i-1)*70,560 if i!=1 else 516),b[1]+i*.15,P[c][1],7)
    with al(ez(t+.2)): box(1000,220,830,330,NEU,PU,4,18)
    words(1040,255,750,4,t+.3,1.0,(r,1.6),'purple',3,68,40)
    label(1415,660,'comes close to all three',cue(1,'comes close'),'green',46); label(1415,770,'Read the article',b[1]+.5,TEAL,40); label(1415,830,'x.com/togethercompute/status/2136182121563623635',b[1]+.7,sz=30)
