from com import *
from blocks import cue,pulse
CH=['The loop','2022','2023','2024','2025','Agents','2026','All together']
kit.SEC={0:'#DDE1E8',1:TX['pink'],2:TX['yellow'],3:TX['green'],4:TX['red'],5:TX['purple'],6:TX['orange'],7:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'The idea','Try, score, learn'),'s02':(1,'2022 · RLHF','People rank the answers'),'s03':(2,'2023 · DPO','Learn from pairs'),'s04':(3,'2024 · GRPO','Programs check the answers'),'s05':(4,'2025 · Fixes','What went wrong, and what changed'),'s06':(5,'2025–26 · Agents','Many steps, one score'),'s07':(6,'2026 · Kimi K3','Teachers for every subject'),'s08':(7,'2022–2026','How it changed')}
FIG={}
def s00(b): title_slide(b[0],['How language models','learn from feedback'],['A short history, 2022 to 2026'],'After the article “A Primer on RL-Post-Training for LLMs” by Gaurav','December 2026',[('Article','x.com/gauravisnotme/status/2135783379501240609')])
def s01(b):
    for i,(n,s,c,t) in enumerate((('Try','write answers','orange',.1),('Score','how good is it?','green',cue(0,'Something')),('Learn','more of the good','blue',cue(0,'And the model')))):
        with al(ez(t)): bx(90+i*640,280,460,220,n,P[c],52,s)
        if i:
            with al(ez(t)): ar((-80+i*640,390),(80+i*640,390),c=INK,lw=5)
    line([(1600,508),(1600,590),(320,590),(320,512)],INK,5,ez(cue(0,'learns from'),.9),True)
    with al(ez(cue(1,'who gives'))): text(960,740,'Who gives the score?',48,TX['green'],1,an='c')
    with al(ez(cue(1,'how the model'))): text(960,820,'How does the model learn from it?',48,TX['blue'],1,an='c')
def s02(b):
    for i,(a,c) in enumerate((('best answer','green'),('good answer','yellow'),('weak answer','red'))):
        with al(ez(.1+i*.5)): bx(90,250+i*170,440,130,a,P[c],38)
    with al(ez(cue(0,'A second'))): ar((560,485),(700,485),c=INK,lw=5); bx(710,370,500,230,'second model',P['pink'],46,'learns what they like')
    with al(ez(cue(0,'then scored'))): ar((1220,485),(1360,485),c=INK,lw=5); bx(1370,370,460,230,'a score',P['green'],46,'for new answers')
    with al(ez(cue(0,'ranked'))): text(310,800,'ranked by people',36,TX['yellow'],1,an='c')
    with al(ez(cue(0,'This is called'))): text(960,690,'RLHF: learning from people’s rankings',38,TX['pink'],1,an='c')
    for k in range(2): v=cue(0,'This is called')+k*1.3; pulse([(545,485),(700,485)],v,v+.7,INK,13); pulse([(1215,485),(1360,485)],v+.7,v+1.4,INK,13)
    with al(ez(b[1]+.5)): text(960,335,'?',90,TX['yellow'],1,an='c')
def s03(b):
    with al(ez(cue(1,'Who can'))): bx(90,720,620,120,'a new answer  ?',P['yellow'],42)
    with al(ez(cue(0,'a better'))): bx(90,260,620,170,'a better answer',P['green'],46); ar((720,345),(980,450),c=INK,lw=5)
    with al(ez(cue(0,'a worse'))): bx(90,520,620,170,'a worse answer',P['red'],46); ar((720,605),(980,500),c=INK,lw=5)
    with al(ez(.1)): bx(1000,360,560,230,'model',P['orange'],56,'learns directly')
    with al(ez(cue(0,'simpler'))): bx(1000,720,560,120,'scoring model',P['gray'],38)
    line([(1040,825),(1520,735)],RD,7,ez(cue(0,'No scoring')),False)
def s04(b):
    g=1-ez(b[1]-.3,.4)
    with al(ez(.1)*g): bx(90,370,480,220,'answer',P['orange'],50,'math or code')
    with al(ez(cue(0,'programs'))*g): ar((585,480),(705,480),c=INK,lw=5); bx(720,370,480,220,'program',P['green'],50,'checks it')
    with al(ez(cue(0,'if an answer'))*g): ar((1215,480),(1335,440),c=INK,lw=5); ar((1215,480),(1335,540),c=INK,lw=5); bx(1350,370,480,100,'✓  right',P['green'],42); bx(1350,490,480,100,'✗  wrong',P['red'],42)
    with al(ez(b[1]+.1)): bx(90,390,480,200,'one question',P['yellow'],46)
    for i,k in enumerate((1,0,1,0)):
        with al(ez(cue(1,'several')+i*.4)): ar((585,490),(745,280+i*140),c=INK,lw=4); bx(760,225+i*140,420,110,('✓  answer' if k else '✗  answer'),P['orange'],38)
        q=cue(1,'learns from')+i*.7; y=280+i*140; c='green' if k else 'red'
        line([(1290,y+(42 if k else -42)),(1290,y-(42 if k else -42))],P[c][1],14,ez(q),True)
        if i<2:
            with al(ez(q)): text(1360,y+14,'more like this' if k else 'less like this',42,TX[c],1)
def s05(b):
    u=cue(0,'stopped'); v=cue(0,'wrong answers')
    with al(ez(.1)): box(90,220,850,620,NEU,RD,3,16); dot(200,480,26,OR)
    with al(ez(u)): text(515,300,'Always the same way',42,TX['red'],1,an='c')
    for i,y in enumerate((360,440,520,600)): line([(240,480),(780,y)],OR if i==1 else LINE,14 if i==1 else 5,ez(u+.3 if i==1 else .3+i*.5),True)
    with al(ez(v-.3)): box(980,220,850,620,NEU,RD,3,16); text(1405,300,'Longer and longer',42,TX['red'],1,an='c')
    for i,w in enumerate((160,290,450,690)): box(1060,350+i*80,w*ez(v+.3+i*.4),54,RD,None,0,6)
    p=cue(1,'Rare'); q=cue(1,'a long wrong')
    line([(240,480),(780,600)],GN,10,ez(p,.8),True)
    for k in range(2): pulse([(240,480),(780,600)],p+1+k*3,p+2.4+k*3,INK,13)
    ez(q+1,2.5)
    with al(ez(p)): bx(130,690,770,120,'rare words keep counting',P['green'],40)
    with al(ez(q)): bx(1020,690,770,120,'length no longer helps',P['green'],40)
    with al(ez(v+.3)): text(960,905,'both pictures are sketches',30,INK,1,an='c')
def s06(b):
    for i in range(4):
        with al(ez(.1+i*.7)): box(90+i*443,320,412,170,NEU,LINE,3,12)
    for i,(n,c,t) in enumerate((('run the tests','purple',cue(0,'runs tests')),('read the file','purple',cue(0,'reads')),('fix the code','orange',cue(0,'fixes')),('run the tests','purple',cue(0,'fixes')+1))):
        with al(ez(t)): bx(90+i*443,320,412,170,n,P[c],38)
        if i:
            with al(ez(t)): ar((64+i*443,405),(86+i*443,405),c=INK,lw=4)
    for k in range(2): v=cue(0,'How can')+k*1.6; pulse([(1410,705),(296,705),(296,500)],v,v+1.5,INK,13)
    with al(ez(cue(0,'one score'))): ar((1625,500),(1625,610),c=INK,lw=5); bx(1420,620,410,170,'one score',P['green'],44,'at the end')
    line([(1410,705),(296,705),(296,500)],GN,5,ez(cue(0,'has to teach'),1.2),True)
    with al(ez(cue(0,'all of those'))): text(850,770,'has to teach every step',38,TX['green'],1,an='c')
def s07(b):
    for k in range(3): v=cue(0,'brought')+k*.6; pulse([(920,512),(1170,512)],v,v+1,MUT,14)
    for i in range(9):
        with al(ez(cue(0,'Nine')+i*.2)): bx(90+(i%3)*270,270+(i//3)*170,250,145,'specialist',P['orange'],34)
    with al(ez(cue(0,'became the teachers'))): text(485,830,'nine specialists become teachers',34,TX['orange'],1,an='c')
    with al(ez(cue(0,'one single'))): ar((920,512),(1160,512),c=INK,lw=6); text(1505,730,'one model, taught by all nine',38,TX['green'],1,an='c')
    with al(ez(.1)): bx(1180,370,650,285,'Kimi K3',P['green'],56)
    for k in range(2): v=cue(0,'one single')+.4+k*.5; pulse([(920,512),(1170,512)],v,v+1,TX['orange'],14)
def s08(b):
    L=[('2022','people','yellow',.1),('2023','pairs','yellow',cue(0,'people')+.4),('2024','programs','green',cue(0,'programs')),('2025','agents','purple',cue(0,'programs')+.5),('2026','teachers','orange',cue(0,'teachers'))]
    line([(200,420),(1720,420)],LINE,6,ez(.1,2.6))
    for i,(y,n,c,t) in enumerate(L):
        x=240+i*360
        with al(ez(t)): dot(x,420,18,P[c][1]); text(x,370,y,44,INK,1,an='c'); bx(x-155,470,310,130,n,P[c],42)
    with al(ez(cue(0,'following'))): text(960,740,'Read the article by Gaurav',42,TEAL,1,an='c'); text(960,805,'x.com/gauravisnotme/status/2135783379501240609',34,INK,2,an='c')
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s04': [(90, 777, 1543, 0, 2, -0.5)], 's08': [(90, 835, 1740, 0, 0, 6.3)]}
moves(globals(),MOVE)
