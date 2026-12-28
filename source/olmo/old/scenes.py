import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('pink','#4A2136','#F0529C','#FF9CC8'); color('teal','#17393D','#4C9AA0','#8FD0D4'); color('beige','#3B352A','#CDBB95','#E8DABB')   # as in the paper: pink = Olmo, teal = finished models, beige = the steps on the way
CH=['1 Introduction','2 The six steps','3 Base model','4 Learning to think','Results','Conclusion']
kit.SEC={0:'#DDE1E8',1:TX['beige'],2:TX['teal'],3:TX['pink'],4:TX['yellow'],5:TX['green']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','More than the finished model'),'s02':(1,'Section 2','Six steps'),'s03':(2,'Section 3.4','Step 1: cleaning the web'),'s04':(2,'Section 3.4','Step 1: picking the text'),'s05':(2,'Section 3.5','Step 2: mid-training'),'s06':(2,'Section 3.5','Small tests first'),'s07':(2,'Sections 3.5 and 6.2','A short step that helps twice'),'s08':(2,'Section 3.6','Step 3: longer texts'),
's09':(3,'Section 4.2','Step 4: learning from examples'),'s10':(3,'Section 4.3','Step 5: learning the difference'),'s11':(3,'Section 4.4','Step 6: practice with rewards'),'s12':(3,'Section 4.4','Better than average?'),'s13':(3,'Section 4.4','Skip what teaches nothing'),'s14':(3,'Section 4.4','Nobody waits'),'s15':(4,'Section 4.1','Progress, step by step'),'s16':(4,'Section 2.4','Time and cost'),'s17':(4,'Sections 2.3 and 2.4','Limits'),'s18':(5,'Summary','In short')}
FIG={'s01':'Figure 1','s02':'Figure 2','s03':'Figure 8','s04':'Table 4','s05':'Table 5','s06':'Figure 11','s07':'Figures 1 and 25','s08':'Table 11','s09':'Table 17','s10':'Table 21','s11':'Figure 16','s12':'Equation 2','s13':'open-instruct','s14':'Figure 17','s15':'Table 14','s17':'Table 1'}
G_=lambda:kit.G.T
ST=['pretraining','mid-training','longer texts','examples','comparing','practice']
def six(y,h,t,lit=None,x=90,W=1740,sz=34):
    w=(W-5*30)/6
    for i,s in enumerate(ST): bx(x+i*(w+30),y,w,h,s,('teal' if i<3 else 'pink') if lit is None or i in lit else 'gray',sz,None,t[i] if isinstance(t,list) else t+i*.12)
def s00(b):
    title_slide(b[0],['Olmo 3'],['A fully open model,','with every step shared'],'Olmo Team','Allen Institute for AI and partners  ·  December 2025',[('Paper','arxiv.org/abs/2512.13961'),('Code','github.com/allenai/open-instruct')])
    for i in range(6): box(1370+i*70,640-i*62,62,62+i*62,P['teal' if i<3 else 'pink'][0],P['teal' if i<3 else 'pink'][1],4,8)
def s01(b):
    label(480,260,'many open models',.1,'gray',46); 
    for i in range(3): 
        with al(ez(.5+i*.2)): box(170+i*140,440,120,120,None,LINE,3,10,[10,8]); text(230+i*140,518,'?',56,MUT,1,an='c')
    bx(600,420,230,160,'model','teal',44,None,.4); label(480,680,'the way there is hidden',cue(0,"can't see"),'yellow',42)
    t=b[1]; label(1400,260,'Olmo 3',t,'pink',46)
    for i,s in enumerate(('data','code','copies')): bx(1000+i*190,440,170,120,s,'pink',34,None,t+.3+i*.25)
    bx(1580,420,230,160,'model','teal',44,None,t+1.2); label(1400,680,'look, change, go on',cue(1,'look at'),'green',42)
def s02(b):
    T=[cue(0,'pretraining'),cue(0,'mid-training'),cue(0,'longer'),cue(1,'learning from'),cue(1,'comparing'),cue(1,'practice')]
    w=(1740-150)/6
    for i,s in enumerate(ST):
        x=90+i*(w+30); bx(x,400,w,180,s,'teal' if i<3 else 'pink',38,None,T[i]); label(x+w/2,370,str(i+1),T[i],'gray',40)
        if i: arrow((x-26,490),(x-4,490),T[i],LINE,4)
    label(90+1.5*(w+30)-15,660,'base model',cue(0,'Three build'),'teal',46); label(90+4.5*(w+30)-15,660,'learning to think',b[1],'pink',46)
    for k,(n,t) in enumerate((('5.9 trillion tokens',T[0]+.4),('100 billion',T[1]+.4),('100 billion',T[2]+.4))): label(90+k*(w+30)+w/2,760,n,t,'gray',32,w=w)
    note('Token counts for the model with 32 billion weights. In the paper, steps 4 to 6 are called SFT, DPO and RL.')
def s03(b):
    V=[(252.6,'web pages','253 billion',cue(0,'253'),'gray'),(38.8,'no spam, not too short, English','39 billion',cue(0,'39 billion'),'beige'),(9.7,'no copies','9.7 billion',cue(1,'9.7'),'teal')]
    for i,(v,n,s,t,c) in enumerate(V):
        y=260+i*205; label(90,y+20,n,t-.6 if i else .1,sz=40,an='l',w=1200)
        with al(ez(t)): w=max(12,v*5.4); box(90,y+45,w*ez(t,.8),100,P[c][1],None,0,8); text(90+w+24,y+112,s,50,TX[c],1)
def s04(b):
    if G_()<b[1]-.05:
        R=random.Random(2); t=cue(0,'a small model')
        for i in range(60):
            q=R.random(); g=ez(t+i*.03,.6); x0,y0=140+(i%12)*135,300+(i//12)*110; good=q>.6; x,y=x0,y0
            with al(ez(.1+i*.01)): c='green' if good and g>.5 else 'gray'; box(x,y,100,80,P[c][0],P[c][1],3,8)
            u=cue(0,'The better')+.02*i
            if good and G_()>u:
                with al(ez(u)): text(x+50,y+54,'×2' if q<.85 else '×4',36,TX['green'],1,an='c')
        label(960,890,'better pages are used more often',cue(0,'The better'),'green',44); note('A sketch.',925)
    else:
        D=[('web pages',76.1,'76%','gray',cue(1,'three quarters')),('scientific PDFs',13.6,'14%','pink',cue(1,'14%')),('code',6.9,'7%','teal',cue(1,'In total')),('math and papers',3.4,'3%','beige',cue(1,'In total')+.4)]
        t=b[1]; label(960,260,'new: 84 million scientific PDFs as text',cue(1,'millions of'),'pink',46); hbars([(n,v,c,tt,s) for n,v,s,c,tt in D],y=320,x=520,W=1050,h=80,gap=115); label(960,860,'5.9 trillion tokens',cue(1,'5.9'),'yellow',52)
def s05(b):
    t=cue(0,"It's much"); label(90,280,'pretraining',.1,'teal',42,'l')
    with al(ez(.2)): box(90,310,1740,70,P['teal'][1],None,0,8); text(960,358,'5,930 billion tokens',40,BG,1,an='c')
    label(90,470,'mid-training',t,'pink',42,'l')
    with al(ez(t)): box(90,500,29,70,P['pink'][1],None,0,4); text(140,550,'100 billion',44,TX['pink'],1)
    for i,(s,w) in enumerate((('math','math,'),('code','code,'),('questions + answers','questions'),('written-out thinking','first examples'))): bx(90+i*445,680,405,150,s,'pink',38,None,cue(0,w))
def s06(b):
    t=cue(0,'They mix'); u=cue(0,'Another model'); label(110,250,'a small test for every dataset',.1,'gray',38,'l')
    for r,(P_,tt,n) in enumerate(((('new data','pink'),t,'test model'),(('web text','gray'),u,'other model'))):
        y=280+r*190; bx(110,y,380,120,P_[0],P_[1],42,'5 billion',tt); label(520,y+78,'+',tt,sz=60); bx(550,y,380,120,'web text','gray',42,'5 billion',tt+.3); arrow((945,y+60),(1070,y+60),tt+.6); bx(1085,y,330,120,n,'teal',40,None,tt+.7)
    v=b[1]; path([(1425,340),(1520,340),(1520,410),(1570,410)],v,TX['green'],6); bx(1580,340,250,140,'better?','yellow',44,None,v); w=cue(1,'the new data'); arrow((1705,490),(1705,655),w,TX['green'],8); bx(1330,670,500,140,'into the big mix','green',46,None,w+.3); x=cue(1,'Then the whole'); bx(560,670,560,140,'test the whole mix','green',44,None,x+.2); arrow((1318,740),(1132,740),x,TX['green'],8)
def s07(b):
    if G_()<b[1]-.05:
        for i,(v,n,c,t) in enumerate(((65,'after pretraining','teal',.4),(70,'after mid-training','pink',cue(0,'to 70')))):
            x=430+i*580
            with al(ez(t)): box(x,790-v*6.6*ez(t,.7),480,v*6.6*ez(t,.7),P[c][1],None,0,10); text(x+240,770-v*6.6,f'about {v}',58,TX[c],1,an='c')
            label(x+240,850,n,t,sz=42)
        note('Average score of the base model with 32 billion weights, read off Figure 1.')
    else:
        for r,(n,c,a,k,t) in enumerate((('enough thinking examples','green','checks its own work',1,b[1]+.2),('too few','red','doesn’t check',0,cue(1,'too little')))):
            y=300+r*260; bx(110,y,520,150,n,c,42,'mid-training',t); arrow((645,y+75),(745,y+75),t+.4); bx(760,y,420,150,'practice','gray',44,'with rewards',t+.5); w=cue(1,"it didn't")+(0 if r else -.8); arrow((1195,y+75),(1295,y+75),w); bx(1310,y,500,150,a,c,44,None,w+.2)
def s08(b):
    t=cue(0,'65,000'); label(90,280,'reads at once',.1,'gray',40,'l')
    with al(ez(cue(0,'8,000')-.4)): box(90,310,1500*8192/65536,90,P['gray'][1],None,0,8); text(110+1500*8192/65536,372,'8,000 tokens',46,INK,1)
    with al(ez(t)): box(90,430,1500*ez(t,1.0),90,P['pink'][1],None,0,8); text(840,492,'65,000 tokens',50,BG,1,an='c')
    u=cue(1,'about a third'); label(90,640,'the texts in this step',b[1],'gray',40,'l')
    with al(ez(u)): box(90,670,1740*.34-8,120,P['pink'][0],P['pink'][1],4,10); text(90+870*.34,742,'long documents',42,INK,1,an='c')
    v=cue(1,'The rest')
    with al(ez(v)): box(90+1740*.34,670,1740*.66,120,P['teal'][0],P['teal'][1],4,10); text(90+1740*.67,742,'the mix from step 2',42,INK,1,an='c')
def s09(b):
    six(230,100,.1,lit=(3,),sz=28)
    for i,(s,c,w,h) in enumerate((('question','gray','a question',150),('thinking','pink','the written-out',150),('answer','green','and the answer',150))): bx(110+i*400,440,370,190,s,c,48,('What is 12 × 15?','12 × 10 = 120, 12 × 5 = 60 …','180')[i],cue(0,w))
    t=cue(0,'It learns'); arrow((1295,535),(1395,535),t); bx(1410,440,400,190,'Olmo 3','teal',50,'imitates',t+.2); label(960,770,'more than 2 million examples',cue(0,'more than two'),'yellow',46); note('The question is an example.')
def s10(b):
    if G_()<b[1]-.05:
        label(90,260,'average score, small model',.1,'gray',38,'l'); hbars([('before',70.3,'gray',.4,'70'),('more examples',64.5,'red',cue(0,'to 65'),'65')],y=320,x=460,W=1100,h=140,gap=220)
    else:
        t=b[1]; u=cue(1,'Each one'); bx(110,280,620,180,'good answer','green',52,'strong model, 32 billion weights',t+.2); bx(110,560,620,180,'poor answer','red',52,'small model, 0.6 billion weights',u+.3)
        v=cue(1,'the difference'); line([(420,470),(420,550)],TX['yellow'],8,ez(v),True); label(450,522,'the difference',v,'yellow',42,'l',400)
        arrow((1050,430),(750,370),v+.4,TX['green'],9); bx(1060,400,330,180,'Olmo 3','pink',48,None,v); line([(750,650),(1050,560)],TX['red'],9,ez(v+.6),False); label(900,680,'move away',v+.7,'red',36); label(900,340,'move closer',v+.5,'green',36)
        w=cue(1,'to 73'); label(1610,460,'70 → 73',cue(1,'And the score'),'green',64,w=400)
        note('In the paper: preference tuning (DPO) with “delta learning”. Scores of the model with 7 billion weights.')
def s11(b):
    if G_()<b[1]-.05:
        bx(110,430,330,160,'question','gray',46,None,.2); t=cue(0,'several times'); u=cue(0,'a checker')
        for i in range(4): y=260+i*150; path([(450,510),(520,510),(520,y+55),(590,y+55)],t+i*.15,LINE,4); bx(600,y,380,110,f'try {i+1}','pink',42,None,t+.2+i*.15); arrow((990,y+55),(1090,y+55),u+i*.1); label(1660,y+75,('1','1','0','0')[i],u+.8+i*.2,('green','green','red','red')[i],64)
        bx(1100,260,420,560,'checker','yellow',54,None,u)
    else:
        for i,(n,s,c,w) in enumerate((('math','compare the result','teal','For math'),('code','run the tests','beige','Code has'),('instructions','a program checks every rule','purple','For instructions'),('chat','another model gives a score','pink','And for chat'))): t=cue(1,w); bx(130,245+i*160,470,130,n,c,48,None,t); arrow((615,310+i*160),(735,310+i*160),t+.2); label(760,328+i*160,s,t+.3,sz=48,an='l',w=1000)
def s12(b):
    if G_()<b[1]-.05:
        V=[1,1,0,0]; t=cue(0,'with 1'); label(960,240,'four tries',.1,'gray',38)
        
        for i,v in enumerate(V): bx(170+i*410,260,360,150,str(v),'green' if v else 'red',72,None,t+i*.25)
        u=cue(0,'The average'); formula(470,['(',('1','green'),'+',('1','green'),'+',('0','red'),'+',('0','red'),') ÷ 4 =',('0.5','yellow')],u,96,46)
        for i,v in enumerate(V): w=cue(0,'So the good') if v else cue(0,'and the others'); label(350+i*410,730,'+0.5' if v else '−0.5',w+.2,'green' if v else 'red',76); label(350+i*410,800,'more of this' if v else 'less of this',w+.5,'gray',36)
    else:
        for r,(v,c,t,w) in enumerate(((1,'green',b[1],'all right'),(0,'red',cue(1,'if all are'),'all wrong'))):
            y=290+r*270; label(90,y+90,w,t,c,44,'l',250)
            for i in range(4): bx(360+i*220,y,195,140,str(v),c,64,None,t+.1+i*.08)
            arrow((1250,y+70),(1350,y+70),t+.8); label(1390,y+62,f'average {v}',t+.9,'yellow',42,'l'); label(1390,y+118,'all get 0',t+1.2,'gray',42,'l')
        label(960,860,'nothing to learn',cue(1,'nothing'),'yellow',50)
def s13(b):
    K=[('1 1 0 0',1),('1 1 1 1',0),('0 1 0 0',1),('0 0 0 0',0),('1 0 1 1',1),('0 0 1 1',1)]; t=cue(0,'skips'); u=cue(0,'picks new')
    for i,(s,ok) in enumerate(K):
        x=110+i*290; tt=.2+i*.15 if i<4 else u+(i-4)*.4; bx(x,260,260,130,s,'green' if ok else 'gray',46,None,tt)
        if not ok: strike(x,260,260,130,t+i*.1)
    label(960,450,'a full group of useful questions',u+1.0,'green',42)
    v=cue(0,'In the code'); 
    with al(ez(v)): cf('data_loader.py',90,520,1740,[(817,817),(1198,1200)] if False else [(815,822)],[((817,),cue(0,'if the scores'),99)],sz=24)
def s14(b):
    if G_()<b[1]-.05:
        t=cue(0,'20 machines'); u=cue(0,'and 8'); label(520,265,'write answers',.1,'pink',44); label(1480,265,'learn',u,'teal',44)
        for i in range(20):
            with al(ez(t+i*.04)): box(130+(i%5)*160,300+(i//5)*110,140,90,P['pink'][0],P['pink'][1],3,8); line([(150+(i%5)*160,345+(i//5)*110),(150+(i%5)*160+100*((G_()*.5+i*.137)%1),345+(i//5)*110)],TX['pink'],6)
        kit.G.log.append(round(G_(),1))
        for i in range(8):
            with al(ez(u+i*.05)): box(1200+(i%4)*145,300+(i//4)*110,125,90,P['teal'][0],P['teal'][1],3,8)
        arrow((950,430),(1170,430),u+.3,INK,7); label(960,820,'an answer: often more than 10,000 tokens',cue(0,'They often'),'yellow',44)
    else:
        L=[[5,9,4],[11,4,3],[3,6,8],[8,3,6]]; t=b[1]
        for r in range(4):
            x=330; y=290+r*110; label(290,y+56,f'machine {r+1}',t+.05*r,'gray',36,'r')
            for i,n in enumerate(L[r]):
                q=ez(t+.4+i*.9+r*.05,.8)
                with al(q): box(x,y,n*70*q-8,82,P[('pink','teal','beige')[i]][0],P[('pink','teal','beige')[i]][1],3,8); text(x+n*35,y+54,f'answer {i+1}',32,INK,1,an='c') if q>.9 else None
                x+=n*70
        label(960,790,'one done, the next one starts',cue(1,'As soon'),'pink',44); label(960,870,'about 4 × faster',cue(1,'about four'),'green',52)
def s15(b):
    V=[(66.2,'examples','teal',cue(0,'66%')),(70.7,'comparing','beige',cue(0,'71')),(72.5,'practice','pink',cue(0,'73')),(78.1,'3 more weeks','pink',cue(1,'78'))]; y=lambda v:800-(v-50)*17
    for i,(v,n,c,t) in enumerate(V):
        x=260+i*380
        with al(ez(t)): h=800-y(v); box(x,800-h*ez(t,.7),290,h*ez(t,.7),P[c][1],None,0,10); text(x+145,y(v)-20,f'{int(v+.5)}%',56,TX[c],1,an='c')
        label(x+145,860,n,t,sz=42)
    q=cue(1,'more than')-.3
    with al(ez(q)): line([(230,y(70.9)),(1760,y(70.9))],TX['gray'],4,1,False,[14,10]); text(100,y(70.9)-12,'Qwen 3',34,TX['gray'],1)
    label(90,240,'AIME 2025, model with 32 billion weights',.1,'gray',36,'l'); note('The bars start at 50%.',922)
def s16(b):
    t=cue(0,'56 days'); u=cue(0,'Reading takes'); v=cue(0,'and the last')
    for i in range(56):
        c='teal' if i<47 else 'pink'; on=G_()>(u+i*.03 if i<47 else v+(i-47)*.05)
        with al(ez(t+i*.015)): box(130+(i%14)*119,250+(i//14)*105,104,88,P[c if on else 'gray'][0],P[c if on else 'gray'][1],3,8)
    label(530,740,'47 days of reading',u+.4,'teal',46); label(1380,740,'9 days of learning to think',v+.3,'pink',46,w=800); label(560,850,'1,024 graphics cards',cue(0,'1,024'),'gray',44); label(1380,850,'about $2.75 million',cue(0,'2.75'),'yellow',50); note('47 days include steps 1 to 3. The price assumes 2 dollars per card and hour.')
def s17(b): limits([('Qwen 3 is still ahead on some tests','Knowledge (MMLU): 89 against 86. Coding (LiveCodeBench): 90 against 83.',.1,'yellow'),('The last steps need a lot of trying','There’s less theory for them, so several settings are run side by side.',b[1],'purple'),('Two model sizes','7 and 32 billion weights. Everything was first tried on the small one or smaller ones.',cue(1,'to find'),'gray')])
def s18(b):
    label(960,260,'the whole way, shared',.1,'pink',44); T=[cue(0,'reads a lot'),cue(0,'then studies'),cue(0,'then studies')+.5]+[cue(0,'three steps')+i*.2 for i in range(3)]; six(300,170,T,sz=36)
    t=b[1]; bx(310,580,1300,140,'data, code and saved copies for every step','yellow',48,None,t); label(960,840,'arxiv.org/abs/2512.13961',cue(1,'build on'),TEAL,40)
