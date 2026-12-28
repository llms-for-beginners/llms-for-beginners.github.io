from com import *
# the article's colors: yellow = people's rankings, pink = reward model, orange = the model being trained, blue = critic, gray = frozen copy, green = checked answers, purple = tools
CH=['The loop','People score','Learn from pairs','Programs score','Four fixes','Agents','Kimi K3','Summary']
kit.SEC={0:'#DDE1E8',1:TX['pink'],2:TX['yellow'],3:TX['green'],4:TX['red'],5:TX['purple'],6:TX['orange'],7:'#DDE1E8'}
_A,_B,_C,_D,_E='2022 · RLHF','2023 · DPO','2024 · GRPO','2025–26 · Agents','2026 · Kimi K3'
META={'s00':(-1,'','Title'),'s01':(0,'Introduction','Where it fits'),'s02':(0,'Section 1','Try, score, learn'),'s03':(0,'Section 1 · Math','Better than expected?'),'s04':(1,_A,'Learning what people prefer'),'s05':(1,_A+' · Math','How the reward model learns'),'s06':(1,_A,'Four models at work'),'s07':(1,_A+' · Math','Small steps only'),'s08':(1,_A,'The price'),'s09':(2,_B,'Learn from the pairs directly'),'s10':(2,_B+' · Math','One pair, worked through'),'s11':(2,_B,'The code'),'s12':(3,'2024 · Verifiable rewards','A program checks the answer'),'s13':(3,_C,'The group is the comparison'),'s14':(3,_C+' · Math','Where 0.87 comes from'),'s15':(3,_C,'The code'),'s16':(4,'2025 · Fix 1','Groups that teach nothing'),'s17':(4,'2025 · Fix 2','The model stops exploring'),'s18':(4,'2025 · Fix 2 · Math','Rare words hit the limit'),'s19':(4,'2025 · Fix 3 · Math','Long answers get off lightly'),'s20':(4,'2025 · Fix 4 · Math','Lopsided groups count too much'),'s21':(5,_D,'Many steps, one score'),'s22':(5,_D,'When answers get old'),'s23':(5,_D,'Who gets the credit?'),'s24':(6,_E,'Three stages'),'s25':(6,_E+' · Math','How the specialists learn'),'s26':(6,_E+' · Math','A score for every word'),'s27':(7,'Section 8','Side by side'),'s28':(7,'Section 8','The short version')}
FIG={}
def fm(y,items,t,h=110,sz=38,x=90,W=1740,gap=20):
    """a formula as colored boxes: (text,color[,small text]) or an operator string"""
    ws=[(tw(i,sz+12,1)+16) if isinstance(i,str) else max(tw(i[0],sz,2),tw(i[2],max(18,sz-6),0) if len(i)>2 else 0)+56 for i in items]
    X=x+(W-sum(ws)-gap*(len(ws)-1))/2
    with al(ez(t)):
        for i,w in zip(items,ws):
            if isinstance(i,str): text(X+w/2,y+h/2+sz*.42,i,sz+12,INK,1,an='c')
            else: bx(X,y,w,h,i[0],P[i[1]],sz,i[2] if len(i)>2 else None)
            X+=w+gap
def pill(x,y,w,s,c,sz=30,h=70): bx(x,y,w,h,s,P[c],sz)
def lab(x,y,s,t,c=INK,sz=34,an=None):
    with al(ez(t)): text(x,y,s,sz,c,1,**({'an':an} if an else {}))
def s00(b): title_slide(b[0],['RL Post-Training','for LLMs'],['The ideas and the math, step by step'],'After the article “A Primer on RL-Post-Training for LLMs” by Gaurav','December 2026 · with details from the original papers',[('Article','x.com/gauravisnotme/status/2135783379501240609'),('Papers','named in each scene')])
def s01(b):
    for i,(n,s,c,t) in enumerate((('1  Main training','guess the next word','gray',b[0]+2),('2  Copy examples','answers written by people','yellow',b[1]+.2),('3  Learn from feedback','on its own answers','orange',b[1]+3.4))):
        with al(ez(t)): bx(90+i*590,320,540,260,n,P[c],42,s)
        if i:
            with al(ez(t)): ar((36+i*590,450),(84+i*590,450),c=INK,lw=5)
    with al(ez(b[1]+5)): text(1540,650,'this video',36,TX['orange'],1,an='c')
def s02(b):
    for i,(n,s,c,t) in enumerate((('Try','write answers','orange',b[0]+1.2),('Score','how good is it?','green',b[0]+3),('Learn','more of the good','blue',b[0]+4.4))):
        with al(ez(t)): bx(90+i*640,230,460,190,n,P[c],52,s)
        if i:
            with al(ez(t)): ar((-80+i*640,325),(80+i*640,325),c=INK,lw=5)
    with al(ez(b[0]+6.5)): line([(1600,426),(1600,500),(320,500),(320,430)],INK,5,ez(b[0]+6.5,1),True); text(960,485,'again and again',30,MUT,1,an='c')
    for i,(n,s,c,t) in enumerate((('Who gives the score?','reward','pink',b[1]+1.8),('Better than what?','advantage','blue',b[1]+3.6),('How often to reuse it?','reuse','yellow',b[1]+5))):
        with al(ez(t)): bx(90+i*590,610,560,210,n,P[c],40,s)
def s03(b):
    fm(210,[('score','green'),'−',('what was expected','blue'),'=',('advantage','yellow')],b[0]+1.6,120,44)
    for i,(s,a,c,m) in enumerate((('1','+0.5','green','more likely  ↑'),('0','−0.5','red','less likely  ↓'),('0.5','0','gray','no change'))):
        t=[b[1]+1.6,b[1]+6,b[2]+6][i]; y=400+i*150
        fm(y,[(s,'green'),'−',('0.5','blue'),'=',(a,c)],t,110,42,90,880)
        with al(ez([b[2]+3,b[2]+4.6,b[2]+6][i])): ar((1000,y+55),(1090,y+55),c=INK,lw=5); bx(1110,y,720,110,m,P[c],44,'every word in this answer')
    note('A general form of what the article calls the policy gradient. The numbers are a simple example.')
def s04(b):
    with al(ez(b[0]+1)): bx(90,220,420,110,'Why is the sky blue?',P['yellow'],32)
    with al(ez(b[1]+.2)): ar((516,275),(566,275),c=INK,lw=4); bx(576,220,250,110,'model',P['orange'],38)
    for i,(k,n) in enumerate((('A','Sunlight scatters off air.'),('B','It reflects the ocean.'),('C','Because the sky is blue.'))):
        with al(ez(b[1]+.8+i*.4)): ar((832,275),(916,236+i*82),c=INK,lw=3); box(926,200+i*82,904,70,NEU,LINE,2,8); text(956,247+i*82,k,34,TX['orange'],1); text(1010,247+i*82,n,32,INK,2)
    with al(ez(b[1]+2.2)): bx(90,500,420,110,'a person ranks them',P['yellow'],34); ar((516,555),(566,555),c=INK,lw=4); text(720,572,'A  >  C  >  B',48,INK,1,an='c')
    with al(ez(b[1]+4.4)): ar((880,555),(966,555),c=INK,lw=4); bx(976,480,480,150,'reward model',P['pink'],42,'scores like a person')
    for i,(k,v) in enumerate((('A','+1.8'),('C','+0.2'),('B','−1.1'))):
        with al(ez(b[1]+6.6+i*.3)): ar((1462,555),(1536,506+i*74),c=INK,lw=3); pill(1546,476+i*74,284,f'{k}   {v}','pink',34,62)
    with al(ez(b[2]+.2)): bx(90,760,1740,110,'more in line with people = a higher score',P['pink'],38)
    note('Example and scores from Figure 3 of the article. InstructGPT: OpenAI, 2022, arxiv.org/abs/2203.02155.')
def s05(b):
    fm(206,[('better answer','green'),'−',('worse answer','red'),'=',('gap','yellow')],b[0]+3,110,42)
    fm(350,[('1.8','green'),'−',('−1.1','red'),'=',('2.9','yellow')],b[1]+.8,96,42,90,860); fm(350,[('−1.1','green'),'−',('1.8','red'),'=',('−2.9','yellow')],b[2]+.8,96,42,970,860)
    x0,x1,y0,y1=420,1500,840,500; f=lambda g: math.log(1+math.exp(-g)); X=lambda g: x0+(g+4)/8*(x1-x0); Y=lambda e: y0-e/4*(y0-y1)
    with al(ez(b[1]+2.6)):
        line([(x0,y1),(x0,y0),(x1,y0)],LINE,3); text((x0+x1)/2,890,'gap',30,MUT,2,an='c'); text(x0-24,(y0+y1)/2,'error',30,MUT,2,an='r'); line([(X(0),y1),(X(0),y0)],LINE,2); text(X(0)+10,y1+24,'0',26,MUT)
        curve([(X(-4+i*.2),Y(f(-4+i*.2))) for i in range(41)],YL,b[1]+2.8,1.6)
    with al(ez(b[1]+5)): dot(X(2.9),Y(f(2.9)),14,GN); text(X(2.9),Y(f(2.9))-34,'0.05',36,TX['green'],1,an='c')
    with al(ez(b[2]+3.6)): dot(X(-2.9),Y(f(-2.9)),14,RD); text(X(-2.9)+34,Y(f(-2.9))-6,'2.95',36,TX['red'],1)
    note('Scores from Figure 3. The error is −log(sigmoid(gap)), the reward model loss in the article.')
def s06(b):
    L=[('model','writes the answer','orange',b[0]+2.6),('reward model','scores it','pink',b[0]+4.4),('critic','guesses how it’s going','blue',b[1]+.3),('frozen copy','stops it from drifting','gray',b[2]+.3)]
    for i,(n,s,c,t) in enumerate(L):
        with al(ez(t)): bx(90,206+i*165,430,130,n,P[c],38,s); ar((526,271+i*165),(616,271+i*165),c=INK,lw=4)
    for i,w in enumerate(('Sunlight','scatters','off','air')):
        with al(ez(L[0][3]+.6+i*.2)): bx(626+i*200,226,190,90,w,P['orange'],32)
        with al(ez(L[1][3]+.6)): bx(626+i*200,391,190,90,'1.0' if i==3 else '0',P['pink'] if i==3 else OFF,34)
        with al(ez(L[2][3]+.8+i*.2)): bx(626+i*200,556,190,90,('0.2','0.3','0.5','0.8')[i],P['blue'],34)
    with al(ez(L[3][3]+.5)): bx(626,721,790,90,'a small penalty for moving away',P['gray'],32)
    with al(ez(b[1]+3.4)): box(1470,410,360,240,NEU,GN,3,14); text(1650,480,'better than',32,INK,1,an='c'); text(1650,522,'guessed?',32,INK,1,an='c'); text(1650,600,'more of it',38,TX['green'],1,an='c')
    note('Numbers from Figure 4 of the article.')
def s07(b):
    fm(206,[('how likely now','orange'),'÷',('how likely then','gray'),'=',('ratio','yellow')],b[1]+1.6,104,40)
    fm(334,[('12%','orange'),'÷',('10%','gray'),'=',('1.2','yellow')],b[1]+6,90,40)
    with al(ez(b[0]+1.2)*(1-ez(b[1]+.9))): bx(200,330,640,220,'the model that wrote it',P['gray'],42); ar((860,440),(1040,440),c=INK,lw=6); bx(1060,330,660,220,'the model now',P['orange'],42,'a few steps later')
    for i,(n,c,t) in enumerate((('A good word',GN,b[2]+.2),('A bad word',RD,b[2]+3))):
        x=90+i*890; X=lambda r: x+80+(r-.6)/.8*690; y0=830; k='green' if i==0 else 'red'
        with al(ez(t)):
            box(x,460,850,430,NEU,c,3,16); text(x+36,512,n,36,TX[k],1); line([(X(.6),y0),(X(1.4),y0)],LINE,3)
            for r in (.8,1,1.2): text(X(r),y0+38,str(r),28,MUT,1,an='c'); line([(X(r),y0-6),(X(r),y0+6)],MUT,2)
            v=[(X(.6),800),(X(1.2),620),(X(1.4),620)] if i==0 else [(X(.6),620),(X(.8),620),(X(1.4),800)]
            line(v,c,7,ez(t+.4,1.4))
        with al(ez(t+1.4)): text(X(1.3) if i==0 else X(.7),595,'push stops',30,INK,1,an='c')
    if b[2]>0:
        with al(ez(b[2]+.6)): text(1830,440,'line rising or falling = still being pushed',26,MUT,2,an='r')
    note('The limit is 0.2 in the article’s PPO loss. The 10% and 12% are an example.')
def s08(b):
    for i,(n,c) in enumerate((('model','orange'),('reward model','pink'),('critic','blue'),('frozen copy','gray'))):
        with al(ez(b[0]+1.2+i*.4)): bx(90+i*443,230,412,140,n,P[c],38)
    with al(ez(b[0]+4)): bx(90,400,1740,100,'and many human rankings',P['yellow'],38)
    x0,x1,y0,y1=200,1100,840,600
    with al(ez(b[1]+.4)): line([(x0,y1-20),(x0,y0),(x1,y0)],LINE,3); text((x0+x1)/2,890,'more training',28,MUT,2,an='c')
    curve([(x0+20+i*85,y0-20-210*(1-math.exp(-i/4))) for i in range(11)],PK,b[1]+2.2,2); curve([(x0+20+i*85,y0-20-150*math.sin(min(i,10)/10*2.5)) for i in range(11)],GN,b[1]+2.8,2)
    with al(ez(b[1]+4.4)): text(1140,644,'score from the reward model',32,TX['pink'],1); text(1140,800,'how good it really is',32,TX['green'],1)
    note('The curves are only an illustration of reward hacking.')
def s09(b):
    with al(ez(b[0]+2.4)): bx(90,220,560,120,'better:  Sunlight scatters…',P['green'],33); bx(90,370,560,120,'worse:  It reflects the ocean.',P['red'],33)
    with al(ez(b[1]+2.4)): bx(790,220,440,120,'model',P['orange'],38,'being trained'); bx(790,370,440,120,'frozen copy',P['gray'],38); ar((656,280),(780,280),c=INK,lw=4); ar((656,430),(780,430),c=INK,lw=4)
    with al(ez(b[1]+5)): ar((1236,280),(1330,330),c=INK,lw=4); ar((1236,430),(1330,380),c=INK,lw=4); bx(1340,270,490,170,'compare',P['yellow'],40,'who likes it more?')
    with al(ez(b[1]+6)): bx(90,560,850,120,'better answer:  more likely  ↑',P['green'],38); bx(980,560,850,120,'worse answer:  less likely  ↓',P['red'],38)
    for i,n in enumerate(('reward model','critic','new answers')):
        with al(ez(b[2]+.3+i*.8)): bx(90+i*590,740,560,110,n,P['gray'],36); ln((130+i*590,840),(610+i*590,750),c=RD,lw=6)
    note('Example from Figure 5 of the article. DPO: Stanford, 2023, arxiv.org/abs/2305.18290.')
def s10(b):
    with al(ez(b[0]+1)):
        text(90,238,'How likely?',32,INK,1); line([(330,228),(1830,228)],LINE,4)
        for p,l in ((100,'0'),(50,'−0.7'),(10,'−2.3'),(1,'−4.6')): xx=1790+math.log(p/100)*300; dot(xx,228,8,YL); text(xx,206,f'{p}%',26,MUT,1,an='c'); text(xx,268,l,28,INK,1,an='c')
    for i,(n,c,a,r,d,t) in enumerate((('better answer','green','−2.1','−2.5','+0.4',b[1]+.2),('worse answer','red','−3.3','−3.0','−0.3',b[1]+5))):
        y=350+i*140
        lab(90,y+68,n,t,TX[c],38); fm(y,[(a,'orange','model'),'−',(r,'gray','frozen copy'),'=',(d,c)],t+.6,112,42,480,1100)
    fm(650,[('+0.4','green'),'−',('−0.3','red'),'=',('0.7','yellow')],b[2]+.3,112,46,480,1100); lab(90,718,'gap',b[2]+.3,TX['yellow'],38)
    with al(ez(b[2]+3)): bx(90,796,1740,96,'training makes this gap bigger',P['yellow'],40)
    note('Numbers from Figure 5 of the article. The logarithms on the scale: log(50%) = −0.7, log(10%) = −2.3.')
def s11(b):
    cf('trainers.py',90,230,1180,[(45,49),(70,71),(76,76),(82,82)],[((70,),b[0]+1.6,b[0]+4.4),((71,),b[0]+4.4,b[0]+6.4),((76,82),b[0]+6.4,99)],sz=21)
    for i,(n,s,c,t) in enumerate((('The model','better minus worse','orange',b[0]+1.7),('The frozen copy','better minus worse','gray',b[0]+4.5),('The difference','is trained','green',b[0]+6.5))):
        with al(ez(t)): bx(1300,250+i*190,530,150,n,P[c],36,s)
    note('From the authors’ code: github.com/eric-mitchell/direct-preference-optimization, shortened.')
def s12(b):
    with al(ez(b[0]+.4)): text(90,240,'DPO: the same pairs, again and again',34,TX['red'],1)
    for i in range(12):
        with al(ez(b[0]+1+i*.1)): bx(90+i*146,266,132,84,f'pair {i%4+1}',P['yellow'],27)
    lab(90,440,'A program as the judge',b[1]+1.6,TX['green'])
    for i,(q,a,k) in enumerate((('17 × 24 = ?','408',1),('17 × 24 = ?','398',0),('sort this list','all tests pass',1))):
        y=470+i*134
        with al(ez(b[1]+3.4+i*.9)): bx(90,y,420,112,q,P['yellow'],36); ar((516,y+56),(576,y+56),c=INK,lw=4); bx(586,y,420,112,a,P['orange'],36); ar((1012,y+56),(1072,y+56),c=INK,lw=4); bx(1082,y,330,112,'program',P['green'],36); ar((1418,y+56),(1478,y+56),c=INK,lw=4); bx(1488,y,342,112,'✓   1' if k else '✗   0',P['green' if k else 'red'],42)
    note('Tülu 3: Allen Institute for AI, 2024, arxiv.org/abs/2411.15124.')
def s13(b):
    with al(ez(b[0]+3)): bx(90,200,420,90,'What is 17 × 24?',P['yellow'],36)
    R=[('17 × 20 = 340,  17 × 4 = 68','408',1),('17 × 25 − 17 = 425 − 27','398',0),('24 × 10 = 240,  24 × 7 = 168','408',1),('20 × 24 = 480,  480 − 62','418',0)]
    for i,(n,a,k) in enumerate(R):
        y=320+i*104
        with al(ez(b[0]+5+i*.5)): bx(90,y,760,88,n,P['orange'],33); bx(870,y,190,88,a,P['orange'],38)
        with al(ez(b[1]+.3+i*.25)): ar((1066,y+44),(1116,y+44),c=INK,lw=3); bx(1126,y,220,88,'✓  1' if k else '✗  0',P['green' if k else 'red'],38)
        with al(ez(b[1]+(5 if k else 7.6))): ar((1352,y+44),(1422,y+44),c=INK,lw=3); bx(1432,y,398,88,'+0.87   ↑' if k else '−0.87   ↓',P['green' if k else 'red'],38)
    with al(ez(b[1]+2)): text(1236,300,'average: 0.5',32,TX['yellow'],1,an='c')
    with al(ez(b[2]+.1)): bx(90,770,1740,110,'no critic: the other answers show what’s normal',P['blue'],38)
    note('Example from Figure 6 of the article. GRPO: DeepSeekMath, 2024, arxiv.org/abs/2402.03300.')
def s14(b):
    lab(90,250,'1  Average',b[0]+2,TX['yellow'],36); fm(200,['(',('1','green'),'+',('0','red'),'+',('1','green'),'+',('0','red'),')','÷',('4','gray'),'=',('0.5','yellow')],b[0]+2.6,84,38,480,1350,14)
    x0,x1=620,1690; X=lambda v: x0+v*(x1-x0)
    with al(ez(b[0]+6)):
        line([(x0,420),(x1,420)],LINE,4); [dot(X(v)+d,420,22,GN if v else RD) for v in (0,1) for d in (-26,26)]; line([(X(.5),370),(X(.5),470)],YL,5); text(X(.5),352,'average',28,TX['yellow'],1,an='c'); text(X(0),482,'0',30,INK,1,an='c'); text(X(1),482,'1',30,INK,1,an='c')
        line([(X(.5)+8,396),(X(1)-60,396)],GN,4,1,True); text(X(.74),380,'0.5 above',28,TX['green'],1,an='c')
    lab(90,590,'2  Spread',b[1]+.2,TX['blue'],36); fm(530,[('typical distance from the average','blue'),'≈',('0.58','blue')],b[1]+1,96,36,480,1350)
    lab(90,734,'3  Divide',b[2]+.1,TX['green'],36); fm(670,[('0.5','green'),'÷',('0.58','blue'),'=',('+0.87','green')],b[2]+.6,100,42,480,1350)
    fm(796,[('−0.5','red'),'÷',('0.58','blue'),'=',('−0.87','red')],b[2]+4,100,42,480,1350)
    note('Example from Section 4.2 of the article. The spread is the sample standard deviation, 0.577.')
def s15(b):
    cf('core_algos.py',90,206,1200,[(336,336),(344,346),(351,353),(356,358),(361,361)],[((336,344,345),b[0]+1.9,b[0]+3.8),((346,351,352,353),b[0]+3.8,b[0]+6),((356,357,358),b[0]+6,99)],sz=20)
    for i,(n,s,c,t) in enumerate((('Collect the scores','for each question','yellow',b[0]+1.7),('Average and spread','of the group','blue',b[0]+3.9),('Subtract, divide','that’s the advantage','green',b[0]+6.1))):
        with al(ez(t)): bx(1320,240+i*190,510,150,n,P[c],35,s)
    note('From verl, a public training library: github.com/volcengine/verl, shortened.')
def s16(b):
    G4=[('all right',[1]*4,0),('all wrong',[0]*4,0),('mixed',[1,0,0,1],1)]
    for i,(n,V,k) in enumerate(G4):
        t=[b[0]+2,b[0]+6.6,b[1]+7.6][i]; y=230+i*150; q=ez(b[1]+3.6) if not k else 0
        with al(ez(t)*(1-.7*q)):
            [dot(140+j*96,y+60,38,GN if v else RD) for j,v in enumerate(V)]; text(520,y+72,n,38,INK,1)
            ar((780,y+60),(860,y+60),c=INK,lw=4); bx(870,y+8,960,104,'1 − 0.5 = +0.5      0 − 0.5 = −0.5' if k else ('1 − 1 = 0','0 − 0 = 0')[i],P['green' if k else 'red'],36)
    with al(ez(b[1]+3.6)): text(960,740,'DAPO: skip these, and ask more questions',40,TX['yellow'],1,an='c')
    with al(ez(b[1]+6.4)): text(960,810,'until every group is mixed',36,INK,2,an='c')
    note('ByteDance and Tsinghua University, 2025, arxiv.org/abs/2503.14476.')
def s17(b):
    for i,(n,V,c,t,m) in enumerate((('At first',(34,27,21,18),'green',b[0]+2.6,'high entropy'),('Later',(97,1,1,1),'red',b[0]+6,'low entropy'))):
        x=90+i*890
        with al(ez(t)):
            box(x,206,850,480,NEU,P[c][1],3,16); text(x+36,266,n,40,TX[c],1)
            for j,(v,w) in enumerate(zip(V,('add','split','wait','draw'))): h=280*v/100*ez(t+.3+j*.1,.8); box(x+70+j*190,630-h,140,h,P['orange'][1],None,0,5); text(x+140+j*190,668,w,30,INK,1,an='c'); text(x+140+j*190,618-h,f'{v}%',28,INK,1,an='c')
        with al(ez((b[1]+2.4) if i==0 else (b[1]+5.2))): bx(x,730,850,150,m,P[c],44,'many options still open' if i==0 else 'always the same way')
    note('How likely the model is to go on with each word. The words and numbers are a simple example.')
def s18(b):
    lab(90,236,'A rare word, at 1%: how far can it go in one round?',b[0]+1.4,INK,33)
    X=lambda v: 420+(v-1)/.4*1200
    for i,(n,v,c,t) in enumerate((('old limit, 20%',1.2,'red',b[0]+3.4),('DAPO, 28%',1.28,'yellow',b[1]+.4))):
        y=262+i*96
        with al(ez(t)): text(90,y+48,n,32,TX[c],1); box(X(1),y,(X(v)-X(1))*ez(t+.2,.9),72,P[c][1],None,0,5); text(X(v)+20,y+48,f'1% → {v}%',34,INK,1); 
    W=[('Usual limit','ratio 1.5  →  push 0','red',b[1]+3.4,1),('CISPO','ratio 1.5  →  weight 1.28','green',b[2]+.4,0)]
    for i,(n,s,c,t,V) in enumerate(W):
        x=90+i*890
        with al(ez(t)):
            box(x,480,850,410,NEU,P[c][1],3,16); text(x+36,536,n,38,TX[c],1); text(x+814,536,s,29,INK,2,an='r'); line([(x+60,820),(x+810,820)],LINE,2); text(x+435,866,'ratio',27,MUT,2,an='c')
            line([(x+60,800),(x+440,630),(x+440,820),(x+800,820)] if V else [(x+60,800),(x+440,630),(x+800,630)],P[c][1],8,ez(t+.4,1.6)); text(x+625,(790 if V else 610),'switched off' if V else 'capped, but still counts',32,TX[c],1,an='c')
    note('Limits from Section 5 and Figure 7 of the article. The ratio of 1.5 is an example, with CISPO’s cap at 1.28 too. CISPO: MiniMax-M1, arxiv.org/abs/2506.13585.')
def s19(b):
    lab(90,240,'Penalty for each word, wrong answer',b[0]+2,INK,34)
    for i,(n,v,t) in enumerate(((5,'0.10',b[1]+.2),(10,'0.05',b[1]+3))):
        y=270+i*130
        with al(ez(b[0]+2.6)): [box(90+j*86,y,76,92,P['red'][0],RD,2.5,8) for j in range(n)]
        fm(y,[('0.5','red'),'÷',(str(n),'gray','words'),'=',(v,'red')],t+.5,92,36,980,850)
    with al(ez(b[1]+6)): text(90,574,'longer = smaller penalty per word',34,TX['red'],1)
    lab(90,650,'Dr. GRPO: one fixed number for all',b[2]+.2,TX['green'],34)
    for i,n in enumerate((5,10)):
        y=676+i*112
        with al(ez(b[2]+.6)): [box(90+j*86,y,76,92,P['green'][0],GN,2.5,8) for j in range(n)]
        fm(y,[('0.5','red'),'÷',('10','gray','fixed'),'=',('0.05','green')],b[2]+2+i*.6,92,36,980,850)
    note('Top: numbers from Figure 7 of the article. Below: the fixed number 10 is just an example.')
def s20(b):
    for g,(k,y,A,t1,t2) in enumerate(((1,206,('0.88','0.35','2.47'),b[0]+2,b[1]+.8),(4,530,('0.5','0.53','0.94'),b[1]+8.4,b[1]+9))):
        with al(ez(t1)): [dot(130+j*86,y+46,34,GN if j<k else RD) for j in range(8)]; text(820,y+60,f'{k} of 8 right',38,INK,1)
        fm(y,[('1','green'),'−',(('0.125','0.5')[g],'blue','average'),'=',(A[0],'green')],t1+(3.4 if g==0 else .3),92,36,1080,750)
        fm(y+130,[(A[0],'green','above average'),'÷',(A[1],'blue','spread'),'=',(A[2],('red','yellow')[g])],t2,108,42,90,1740)
    with al(ez(b[2]+3.4)): bx(90,804,1740,92,'Dr. GRPO: leave out the division.  0.88 and 0.5',P['green'],38)
    note('Numbers follow Figure 7 of the article, rounded. Dr. GRPO: Sea AI Lab and others, 2025, arxiv.org/abs/2503.20783.')
def s21(b):
    L=[('task','a test fails. Fix it.','yellow'),('model','run the tests','orange'),('tool','1 failed','purple'),('model','read the file','orange'),('tool','212 lines','purple'),('model','change line 88','orange'),('model','run the tests','orange'),('tool','14 passed','purple')]
    for i,(k,n,c) in enumerate(L):
        with al(ez(b[0]+3+i*.75)): bx(90,200+i*76,170,66,k,P[c],28); bx(270,200+i*76,640,66,n,P[c],30)
    with al(ez(b[1]+.2)): bx(1010,230,820,130,'model steps: trained',P['orange'],40)
    with al(ez(b[1]+2.4)): bx(1010,390,820,130,'tool results: only read',P['purple'],40)
    with al(ez(b[1]+5)): bx(1010,610,480,190,'hidden tests',P['green'],40,'check the result'); ar((916,770),(1004,720),c=INK,lw=4); ar((1496,705),(1566,705),c=INK,lw=4); bx(1576,610,254,190,'1',P['green'],70); text(1703,850,'one score',32,TX['green'],1,an='c')
    note('Shortened from Figure 8 of the article.')
def s22(b):
    x0=330
    for i,w in enumerate((420,560,1300)):
        with al(ez(b[0]+.6+i*.4)): text(90,252+i*84,f'run {i+1}',32,INK,1); box(x0,210+i*84,w*ez(b[0]+.8+i*.4,1.6),62,P['purple'][1] if i<2 else OR,None,0,6)
    with al(ez(b[0]+6)): ln((920,196),(920,460),c=INK,lw=4,dash=[12,9]); text(940,496,'pause, save, go on later',32,TX['yellow'],1)
    fm(530,[('how likely now','orange'),'÷',('how likely then','gray'),'=',('ratio','yellow')],b[1]+2,96,38)
    for i,(n,s,c,t) in enumerate((('much less likely','left out','red',b[1]+7),('about the same','still counts','green',b[1]+4),('much more likely','left out','red',b[1]+5.4))):
        with al(ez(t)): bx(90+i*590,680,560,110,n,P[c],38)
        with al(ez(b[2]+.8)): text(370+i*590,850,s,38,TX[c],1,an='c')
    note('Kimi K2.5: arxiv.org/abs/2602.02276. SAO, used in training GLM-5.2: arxiv.org/abs/2607.07508. The run lengths are made up.')
def s23(b):
    N=['test','read','wrong edit','test','right edit','test']; X=lambda i:640+i*172
    for i,n in enumerate(N):
        with al(ez(b[0]+.8+i*.2)): bx(X(i),200,160,74,n,P['red' if i==2 else 'orange'],27)
    with al(ez(b[0]+2.2)): bx(1690,200,140,74,'✓  1',P['green'],34)
    def row(y,t,h,s,c,V):
        with al(ez(t)): text(90,y+50,h,36,TX[c],1); text(90,y+92,s,27,INK,2); ln((X(0),y+90),(X(5)+160,y+90),c=LINE,lw=2)
        for i,v in enumerate(V):
            q=ez(t+1+i*.15); hh=abs(v)*150*q
            with al(q): box(X(i)+30,y+90-hh if v>0 else y+90,100,hh,GN if v>0 else RD,None,0,4); text(X(i)+80,(y+90-hh-10) if v>0 else y+90+hh+32,f'{v:+.2f}'.replace('-','−'),25,INK,1,an='c')
    row(320,b[1]+.2,'1  Same for all','Kimi K3','yellow',[.5]*6); row(500,b[1]+7.4,'2  A critic','SAO','blue',[.05,.05,-.2,.25,.25,.2])
    with al(ez(b[2]+.1)): text(90,760,'3  Same situation',36,TX['purple'],1); text(90,802,'GiGPO',27,INK,2); bx(640,730,330,100,'1 test failed',P['purple'],32)
    for i,(n,v,c) in enumerate((('read the file','+0.5','green'),('edit blindly','−0.5','red'))):
        with al(ez(b[2]+.9+i*.5)): ar((976,780),(1060,742+i*82),c=INK,lw=3); bx(1070,706+i*84,420,74,n,P['orange'],30); ar((1496,743+i*84),(1560,743+i*84),c=INK,lw=3); bx(1570,706+i*84,260,74,v,P[c],34)
    note('Numbers from Figure 9 of the article, where they’re an illustration. GiGPO: arxiv.org/abs/2505.10978.')
def s24(b):
    lab(90,240,'1  Copy good runs',b[0]+3,TX['yellow'],35); lab(90,450,'2  Nine specialists',b[0]+3.5,TX['orange'],35); lab(90,790,'3  Combine them',b[0]+4,TX['green'],35)
    with al(ez(b[1]+.1)): bx(90,262,560,110,'runs from earlier Kimi models',P['yellow'],31); ar((656,317),(736,317),c=INK,lw=4); bx(746,262,360,110,'starting model',P['orange'],33)
    with al(ez(b[1]+3)): [text(540+j*210,450,n,28,MUT,1,an='c') for j,n in enumerate(('low','high','maximum'))]
    for i,n in enumerate(('general tasks','general agents','coding agents')):
        with al(ez(b[1]+4.4+i*.4)): text(90,515+i*82,n,31,INK,2); [bx(440+j*210,472+i*82,196,70,'specialist',P['orange'],27) for j in range(3)]
    for i,(n,s,c,t) in enumerate((('program','right or wrong?','green',b[2]+.2),('judge','for open tasks','pink',b[2]+.9),('too many words','−1','red',b[2]+2.8))):
        with al(ez(t)): bx(1230,440+i*98,600,86,f'{n}:  {s}',P[c],31)
    with al(ez(b[2]+4.6)): bx(440,750,616,100,'nine teachers, one student',P['gray'],32); ar((1062,800),(1140,800),c=INK,lw=4); bx(1150,750,680,100,'Kimi K3',P['green'],40)
    note('Moonshot, 2026, arxiv.org/abs/2607.24653. Follows Figure 10 of the article.')
def s25(b):
    fm(200,[('score','green'),'−',('group average','blue'),'=',('advantage','yellow')],b[0]+2,104,40)
    f=lambda r: math.log(r)**2
    for i,(n,c,t) in enumerate((('Push from the score','orange',b[1]+.2),('Penalty for moving away','red',b[2]+.4))):
        x=90+i*890; X=lambda r: x+90+(r-.4)/1.4*690
        with al(ez(t)):
            box(x,350,850,540,NEU,P[c][1],3,16); text(x+36,408,n,38,TX[c],1); line([(X(.4),800),(X(1.8),800)],LINE,3); text(x+435,866,'ratio',27,MUT,2,an='c')
            for r in (.5,1,1.5): text(X(r),836,str(r),26,MUT,1,an='c')
        if i==0: 
            with al(ez(t+.3)): line([(X(.4),740),(X(.7),740),(X(1.3),520),(X(1.8),520)],OR,7,ez(t+.4,1.6))
            with al(ez(b[1]+2.4)): text(X(.55)-6,716,'no push',30,INK,1,an='c'); text(X(1.55),496,'no push',30,INK,1,an='c')
        else:
            curve([(X(.4+j*.035),800-f(.4+j*.035)*380) for j in range(41)],RD,t+2.4,1.8)
            with al(ez(b[2]+6)): dot(X(1),800,13,GN); text(X(1),770,'0',32,TX['green'],1,an='c')
            with al(ez(b[2]+9)): dot(X(1.5),800-f(1.5)*380,13,YL); text(X(1.5),800-f(1.5)*380-28,'0.16',32,TX['yellow'],1,an='c'); dot(X(.5),800-f(.5)*380,13,RD); text(X(.5)+28,800-f(.5)*380-4,'0.48',32,TX['red'],1)
    note('Section 7.2 of the article. Penalty = log(ratio)², before it’s multiplied by a setting. The exact limits on the left are an example.')
def s26(b):
    with al(ez(b[0]+1)): [box(90+(i%3)*52,200+(i//3)*40,46,34,GRB,None,0,5) for i in range(9)]; text(270,270,'nine teachers',33,INK,1); ar((560,258),(700,258),c=INK,lw=4); bx(710,200,420,114,'student',P['orange'],38,'writes the words')
    fm(340,['log (',('teacher','gray'),'÷',('student','orange'),')','=',('score','yellow')],b[1]+3.6,84,36)
    W=[('read_file',.2,.6,'log(3) = +1.1','green','more often',b[1]+.4),('utils',.3,.3,'log(1) = 0','gray','no change',b[2]+.2),('delete',.3,.01,'−2','red','less often',b[2]+1.8)]
    for i,(n,s,t_,r,c,m,t) in enumerate(W):
        x=90+i*590
        with al(ez(b[0]+4+i*.4)): bx(x,460,560,80,n,P['orange'],34)
        with al(ez(t)):
            for j,(k,v,cc) in enumerate((('student',s,OR),('teacher',t_,GRB))): text(x,602+j*66,k,29,MUT,2); box(x+130,570+j*66,max(6,v*500),46,cc,None,0,5); text(x+146+max(6,v*500),603+j*66,f'{v*100:.0f}%',28,INK,1)
        with al(ez(t+(6.4 if i==0 else .4))): bx(x,724,560,104,r,P[c],44); text(x+280,876,m,34,TX[c] if c!='gray' else MUT,1,an='c')
    note('Example from Figure 11 of the article. Without the limit, the last score would be −3.4. Idea from MiMo-V2-Flash: Xiaomi, arxiv.org/abs/2601.02780.')
def s27(b):
    R=[('RLHF','2022','a reward model','pink','a critic','blue',b[0]+1.8),('DPO','2023','pairs, ranked by people','yellow','a frozen copy','gray',b[0]+7.2),('GRPO','2024–25','a program','green','the group','blue',b[1]+.4),('Agents','2025–26','a score at the end','purple','group, critic or same situation','blue',b[1]+5),('Kimi K3, last stage','2026','a teacher, for every word','orange','the student itself','gray',b[1]+12)]
    with al(ez(b[0]+.4)): text(560,226,'Where does the score come from?',31,MUT,1); text(1210,226,'Better than what?',31,MUT,1)
    for i,(n,y_,s,c,g,k,t) in enumerate(R):
        y=250+i*132
        with al(ez(t)): text(90,y+50,n,36,INK,1); text(90,y+92,y_,28,MUT,2); bx(560,y,620,112,s,P[c],36); bx(1210,y,620,112,g,P[k],36)
    note('A shortened view of the article. DeepSeekMath used GRPO with a learned reward model, DeepSeek-R1-Zero with rules.')
def s28(b): 
    fm(230,[('score','green'),'−',('expected','blue'),'=',('which way','yellow')],b[0]+1,130,46); fm(410,[('now','orange'),'÷',('then','gray'),'=',('how far','yellow')],b[0]+5,130,46)
    with al(ez(b[1]+2.6)): box(90,610,1740,270,NEU,OR,3); text(960,752,'try, score, learn',96,OR,1,an='c'); text(960,826,'the loop is still the same',36,INK,2,an='c')
