from blocks import *
# One function per scene. Every part appears when its word is spoken: cue(line, 'word').
CH=['The loop','2022','2023','2024','2025','Agents','2026','All together']            # rail along the top
kit.SEC={0:'#DDE1E8',1:TX['pink'],2:TX['yellow'],3:TX['green'],4:TX['red'],5:TX['purple'],6:TX['orange'],7:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'The idea','Try, score, learn'),'s02':(1,'2022 · RLHF','People rank the answers'),'s03':(2,'2023 · DPO','Learn from pairs'),'s04':(3,'2024 · GRPO','Programs check the answers'),'s05':(4,'2025 · Fixes','What went wrong'),'s06':(5,'2025–26 · Agents','Many steps, one score'),'s07':(6,'2026 · Kimi K3','Teachers for every subject'),'s08':(7,'2022–2026','How it changed')}
FIG={}
def s00(b): title_slide(b[0],['How language models','learn from feedback'],['A short history, 2022 to 2026'],'After the article “A Primer on RL-Post-Training for LLMs” by Gaurav','December 2026',[('Article','x.com/gauravisnotme/status/2135783379501240609')])
def s01(b):
    flow([('Try','write answers','orange',.1),('Score','how good is it?','green',cue(0,'scores')),('Learn','more of the good','blue',cue(0,'learns'))],y=280,h=220,back=cue(0,'learns')+.8)
    label(960,740,'Who gives the score?',cue(1,'who gives'),'green',48); label(960,820,'How does the model learn from it?',cue(1,'how the model'),'blue',48)
def s02(b):
    for i,(a,c) in enumerate((('best answer','green'),('good answer','yellow'),('weak answer','red'))): bx(90,250+i*170,440,130,a,c,38,None,.1+i*.4)
    label(310,810,'ranked by people',cue(0,'ranked'),'yellow')
    arrow((545,485),(695,485),cue(0,'second model')); bx(710,370,500,230,'second model','pink',46,'learns what they like',cue(0,'second model'))
    arrow((1225,485),(1355,485),cue(0,'scored')); bx(1370,370,460,230,'a score','green',46,'for new answers',cue(0,'scored'))
def s03(b):
    bx(1000,360,560,230,'model','orange',56,'learns directly',.1)
    bx(90,260,620,170,'a better answer','green',46,None,cue(0,'a better')); arrow((725,345),(985,450),cue(0,'a better')+.3)
    bx(90,520,620,170,'a worse answer','red',46,None,cue(0,'a worse')); arrow((725,605),(985,500),cue(0,'a worse')+.3)
    bx(1000,720,560,120,'scoring model','gray',38,None,cue(0,'No scoring')); strike(1000,720,560,120,cue(0,'No scoring')+.4)
def s04(b):
    with al(1-ez(b[1]-.3,.4)):                                    # the first half fades out before the second line
        bx(90,370,480,220,'answer','orange',50,'math or code',.1); arrow((585,480),(705,480),cue(0,'programs')); bx(720,370,480,220,'program','green',50,'checks it',cue(0,'programs'))
        for y,s,c in((370,'✓  right','green'),(490,'✗  wrong','red')): arrow((1215,480),(1335,y+50),cue(0,'check')); bx(1350,y,480,100,s,c,42,None,cue(0,'check'))
    bx(90,390,480,200,'one question','yellow',46,None,cue(1,'same question'))
    for i,k in enumerate((1,0,1,0)):
        y=225+i*140; t=cue(1,'several')+i*.3; arrow((585,490),(745,y+55),t); bx(760,y,420,110,('✓' if k else '✗')+'  answer','orange',38,None,t)
        u=cue(1,'learns')+(0 if k else .8); arrow((1190,y+55),(1330,y+55),u); bx(1345,y,485,110,'more like this' if k else 'less like this','green' if k else 'red',38,None,u)
def s05(b):
    L,R=two(('Always the same way','red',.1),('Longer and longer','red',cue(0,'wrong answers')))
    with al(ez(cue(0,'stopped'))): dot(200,540,26,OR)
    for i,y in enumerate((400,495,585,680)): path([(240,540),(780,y)],cue(0,'stopped')+.3,OR if i==1 else LINE,14 if i==1 else 4)
    for i,w in enumerate((160,290,450,690)): box(1060,370+i*95,w*ez(cue(0,'longer')+i*.4),62,RD,None,0,6)
    label(515,790,'nothing new is tried',cue(0,'trying'),sz=32); label(1405,790,'and still wrong',cue(0,'longer')+1,sz=32)
def s06(b):
    flow([('run the tests',None,'purple',.1),('read the file',None,'purple',cue(0,'reads')),('fix the code',None,'orange',cue(0,'fixes')),('run the tests',None,'purple',cue(0,'code'))],y=320,h=170,gap=50)
    t=cue(0,'one score'); arrow((1625,500),(1625,610),t); bx(1420,620,410,170,'one score','green',44,'at the end',t)
    path([(1410,705),(296,705),(296,500)],cue(0,'teach'),GN); label(850,770,'has to teach every step',cue(0,'teach')+.4,'green',38)
def s07(b):
    tiles(9,3,90,270,790,485,'orange',.1,'specialist',every=.5); label(485,830,'nine specialists become teachers',cue(0,'teachers'),'orange',34)
    arrow((920,512),(1160,512),cue(0,'one single')); bx(1180,370,650,285,'one model','green',52,'learns from all of them',cue(0,'one single'))
def s08(b):
    t=b[0]; timeline([('2022','people','yellow',.1),('2023','pairs','yellow',t+.5),('2024','programs','green',cue(0,'programs')),('2025','agents','purple',cue(0,'programs')+.5),('2026','teachers','orange',cue(0,'teachers'))],420)
    label(960,740,'Read the article by Gaurav',cue(0,'full video'),TEAL,42); label(960,805,'x.com/gauravisnotme/status/2135783379501240609',cue(0,'full video')+.3,sz=34)
