import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
import kit
# the article's colors: yellow = people's rankings, pink = reward model, orange = the model being trained, blue = critic and comparison, gray = frozen copy, green = checked answers, purple = tools
kit.FIGPRE=''
CH=['The loop','People score','Learn from pairs','Programs score','Four fixes','Agents','Kimi K3','Summary']
kit.SEC={0:'#DDE1E8',1:TX['pink'],2:TX['yellow'],3:TX['green'],4:TX['red'],5:TX['purple'],6:TX['orange'],7:'#DDE1E8'}
_A,_B,_C,_D,_E='2022 · RLHF','2023 · DPO','2024 · GRPO','2025–26 · Agents','2026 · Kimi K3'
META={'s00':(-1,'','Title'),'s01':(0,'Introduction','Learning from feedback'),'s02':(0,'Section 1','Try, score, learn'),'s03':(0,'Section 1 · Math','Better than expected?'),'s04':(1,_A,'Learning what people prefer'),'s05':(1,_A+' · Math','How the reward model learns'),'s06':(1,_A,'Four models at work'),'s07':(1,_A+' · Math','Small steps only'),'s08':(1,_A,'The price'),'s09':(2,_B,'Learn from the pairs directly'),'s10':(2,_B+' · Math','One pair, worked through'),'s12':(3,'2024 · Verifiable rewards','A program checks the answer'),'s13':(3,_C,'The group is the comparison'),'s14':(3,_C+' · Math','How strong is the push?'),'s16':(4,'2025 · Fix 1','Groups that teach nothing'),'s17':(4,'2025 · Fix 2','The model stops exploring'),'s18':(4,'2025 · Fix 2 · Math','Rare words hit the limit'),'s19':(4,'2025 · Fix 3 · Math','Long answers get off lightly'),'s20':(4,'2025 · Fix 4 · Math','Lopsided groups count too much'),'s21':(5,_D,'Many steps, one score'),'s22':(5,_D,'When answers get old'),'s23':(5,_D,'Who gets the credit?'),'s24':(6,_E,'Three stages'),'s25':(6,_E+' · Math','How the specialists learn'),'s26':(6,_E+' · Math','A score for every word'),'s27':(7,'Section 8','Side by side'),'s28':(7,'Section 8','The short version')}
_1,_2,_3='1  Who gives the score?','2  Better than what?','3  How often to reuse it?'
FIG={'s04':_1,'s05':_1,'s06':_1,'s07':_3,'s09':_1,'s12':_1,'s13':_2,'s14':_2,'s18':_3,'s20':_2,'s22':_3,'s23':_2,'s26':_1}
def on(b,i): return G_()>b[i]-.05
def ask(t,x,y,w,h,c='yellow',d=2.2,t1=None):
    "the leading question: a frame is drawn around the part it is about"
    with al(1-ez(t1,.4) if t1 else 1): line([(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y)],TX[c],7,ez(t,d))
def pot(cx,cy,t,k=1):
    "a pot of soup with steam"
    with al(ez(t,.4)):
        box(cx-130*k,cy-50*k,260*k,150*k,P['orange'][1],None,0,30*k); box(cx-175*k,cy-20*k,45*k,24*k,P['orange'][1],None,0,8); box(cx+130*k,cy-20*k,45*k,24*k,P['orange'][1],None,0,8); box(cx-145*k,cy-68*k,290*k,26*k,TX['orange'],None,0,10)
        for j in (-1,0,1): line([(cx+j*70*k+12*k*math.sin(i*1.1+G_()*2),cy-(95+i*14)*k) for i in range(7)],MUT,6)
def cook(cx,cy,r,t):
    person(cx,cy,r,t,'orange')
    with al(ez(t,.3)): box(cx-r*.75,cy-r*2.15,r*1.5,r*.65,INK,None,0,8); dot(cx-r*.5,cy-r*2.25,r*.45,INK); dot(cx,cy-r*2.45,r*.5,INK); dot(cx+r*.5,cy-r*2.25,r*.45,INK)
def dots(x,y,V,t,r=34,gap=86,every=.06,a=1):
    for j,v in enumerate(V):
        with al(ez(t+j*every,.3)*a): dot(x+j*gap,y,r,GN if v else RD)
def s00(b):
    title_slide(b[0],['RL Post-Training','for LLMs'],['The ideas and the math, step by step'],'After the article “A Primer on RL-Post-Training for LLMs” by Gaurav','December 2026 · with details from the original papers',[('Article','x.com/gauravisnotme/status/2135783379501240609'),('Papers','named in each scene')])
    for i,(s,c) in enumerate((('try','orange'),('score','green'),('learn','blue'))): bx(1480,190+i*95,250,74,s,c,38)
    path([(1740,417),(1800,417),(1800,227),(1744,227)],-9,INK,5)
def loop(t1,t2,t3,t4,names,y=230):
    for i,((n,c),t) in enumerate(zip(names,(t1,t2,t3))):
        bx(130+i*600,y,460,150,n,c,50,None,t)
        if i: arrow((602+(i-1)*600,y+75),(718+(i-1)*600,y+75),t,INK,6)
    path([(1560,y+162),(1560,y+235),(360,y+235),(360,y+166)],t4,INK,6)
def s01(b):
    if not on(b,1):
        s,g,c,a=cue(0,'A guest'),cue(0,'gives a score'),cue(0,'The cook changes'),cue(0,'tries again')
        cook(330,470,75,.05); pot(960,490,cue(0,'makes'),1.2); person(1590,470,75,s,'pink')
        arrow((500,490),(730,490),cue(0,'makes')+.3,TX['orange'],8); arrow((1190,490),(1430,490),s+.2,TX['orange'],8)
        label(330,680,'cook',.4,'orange',46); label(1590,680,'guest',s+.2,'pink',46); bx(1490,235,200,90,'score','pink',44,None,g)
        path([(1590,710),(1590,810),(330,810),(330,715)],c,TX['yellow'],7); label(960,785,'change the recipe',c+.3,'yellow',46); pulse([(330,810),(330,600),(960,560)],a,a+1.4,TX['orange'],16)
    else:
        r,c,f=b[1]+.3,cue(2,'Then it copies'),cue(2,'it learns from')
        for i,(n,k,t) in enumerate((('1  read a lot of text','gray',r),('2  copy good answers','yellow',c),('3  learn from feedback','orange',f))):
            x=90+i*590
            with al(ez(t)): box(x,240,560,500,NEU,P[k][1],4,16); text(x+280,690,n,42,TX[k],1,an='c')
            if i==0: pile(x+150,360,170,220,6,t+.5,.35,'gray'); 
            if i==1: person(x+150,430,52,t+.3,'yellow'); arrow((x+260,440),(x+330,440),t+.6,INK,6); page(x+350,330,160,210,t+.7,'yellow',5,2)
            if i==2: page(x+70,340,140,190,t+.4,'orange',4,3); arrow((x+225,390),(x+345,390),t+.7,INK,6); arrow((x+345,480),(x+225,480),t+1.3,INK,6); bx(x+355,370,170,130,'score','pink',42,None,t+1)
            if i: arrow((x-28,820),(x+4,820),t) if False else None
        label(370,830,'guess the next word',cue(1,'and learns to'),'gray',42); label(960,830,'written by people',cue(2,'written by'),'yellow',42); label(1550,830,'on its own answers',cue(2,'on its own'),'orange',42)
    pulse([(300,905),(1620,905)],b[2]+7.3,b[2]+9.3,TX['yellow'],12)
def s02(b):
    loop(.1,cue(0,'Something scores'),cue(0,'Then the model'),cue(0,'Then the model')+.9,(('write answers','orange'),('score them','green'),('change the model','blue')))
    if not on(b,1):
        u,d=cue(0,'good answers'),cue(0,'and bad'); label(560,650,'good answers',u,'green',46); label(1360,650,'bad answers',d,'red',46)
        for x,k,t in ((560,1,u),(1360,-1,d)): arrow((x,780+k*70),(x,780-k*70),t+.3,TX['green' if k>0 else 'red'],12)
        label(660,800,'more likely',u+.4,'green',42,'l'); label(1460,800,'less likely',d+.4,'red',42,'l')
    else:
        for i,(n,c,w) in enumerate((('Who gives\nthe score?','pink','Who gives'),('Better than\nwhat?','blue','Better than'),('How often can\nyou reuse it?','yellow','And how often'))): bx(130+i*600,590,460,230,n,c,48,None,cue(1,w))
    if on(b,1): ask(cue(1,'But first'),700,200,520,210)

def s03(b):
    formula(210,[('score','green'),'−',('what was expected','blue'),'=',('advantage','yellow')],cue(0,'Take the'),110,46,every=.5)
    y=640; ex=cue(1,'Is the score'); line([(130,y),(860,y)],TX['blue'],6,ez(ex-.2)); label(130,y+50,'expected',ex,'blue',38,'l')
    R=((440,480,'+','green','more likely',cue(1,'Then the advantage'),cue(1,'and every word')),(620,800,'−','red','less likely',cue(2,"If it's worse"),cue(2,'and the words')),(790,640,'0','gray','no change',cue(2,"if it's just"),cue(2,'nothing changes')))
    for x,yy,s,c,m,t,u in R:
        if yy!=y: arrow((x,y),(x,yy+(34 if yy<y else -34)),t+.2,TX[c],9)
        with al(ez(t)): dot(x,yy,28,P[c][1] if c!='gray' else TX['gray'])
        label(x+48,yy+16 if yy!=y else y-46,s,t+.3,c,56 if yy!=y else 46,'l' if yy!=y else 'c') if yy!=y else label(x,y-50,s,t+.3,c,50)
        for j,w in enumerate(('Sunlight','scatters','off','air')): bx(930+j*168,yy-42,158,84,w,c,34,None,u+j*.1)
        label(1612,yy+14,m,u+.5,c,40,'l',225)
def s04(b):
    q=.2; a,p=cue(0,'several answers'),cue(0,'and a person')
    bx(90,240,430,130,'Why is the sky blue?','yellow',38,None,.1); arrow((530,305),(590,305),cue(0,'The model')+.3); bx(600,240,250,130,'model','orange',44,None,cue(0,'The model')+.4)
    for i,(k,n) in enumerate((('A','Sunlight scatters.'),('B','It’s the ocean.'),('C','It just is.'))):
        y=205+i*94; arrow((860,305),(925,y+38),a+i*.5,INK,4)
        with al(ez(a+i*.5)): box(935,y,895,78,NEU,LINE,2,10); text(965,y+52,k,40,TX['orange'],1); text(1025,y+52,n,38,INK,2)
    person(190,640,58,p,'yellow',None); label(190,808,'a person',p+.2,'yellow',38); arrow((320,650),(390,650),p+.5,INK,6); bx(400,585,420,130,'A  >  C  >  B','yellow',52,None,p+.6)
    if on(b,1):
        m,r=cue(1,'So a second'),cue(1,"That's the reward")
        for i in range(3): bx(400+i*9,585-9*i,420,130,'A  >  C  >  B' if i==2 else '','yellow',52,None,m+i*.25)
        arrow((850,650),(920,650),m+.8,INK,6); bx(930,565,440,170,'','pink',46,None,m+.6); label(1150,665,'reward model',r,INK,50)
        for i,(k,v) in enumerate((('A','+1.8'),('C','+0.2'),('B','−1.1'))): arrow((1380,650),(1455,575+i*85),cue(1,'to score like')+i*.3,INK,4); bx(1465,540+i*85,365,72,f'{k}    {v}','pink',40,None,cue(1,'to score like')+i*.3)
    note('Example and scores from Figure 3 of the article. InstructGPT: OpenAI, 2022, arxiv.org/abs/2203.02155.')
    if on(b,1): ask(cue(1,"This model"),915,550,470,200)

def s05(b):
    if not on(b,1):
        for i,(n,s,c,v,w) in enumerate((('A','Sunlight scatters.','green',1.8,'So that one'),('B','It’s the ocean.','red',-1.1,'So that one'))):
            y=300+i*250; bx(90,y,760,140,s,c,42,None,.2+i*.3); arrow((865,y+70),(955,y+70),.9+i*.3,INK,6); bx(965,y,330,140,'reward model','pink',40,None,.8+i*.3); arrow((1310,y+70),(1400,y+70),1.4+i*.3,INK,6); bx(1410,y,300,140,('higher','lower')[i],'pink',50,None,cue(0,w)+i*.5)
        label(470,270,'the person liked this one better',cue(0,'The person liked'),'green',38); return
    for k,(n,c,t,V,e,es) in enumerate((('right order','green',b[1]+.1,(1.8,-1.1),.05,'0.05'),('wrong order','red',(b+[99,99,99])[2]+.1 if on(b,2) else 99,(-1.1,1.8),2.95,'2.95'))):
        x=90+k*890; X=lambda v:x+405+v*150
        with al(ez(t)): box(x,205,850,640,NEU,P[c][1],4,16); text(x+425,275,n,46,TX[c],1,an='c'); line([(x+70,480),(x+780,480)],MUT,4); text(x+780,535,'higher score  →',34,MUT,2,an='r') if k==0 else None
        for v,s,cc,d in ((V[0],'better','green',.4),(V[1],'worse','red',.8)):
            with al(ez(t+d)): dot(X(v),480,24,P[cc][1]); text(X(v),435,s+' answer',34,TX[cc],1,an='c')
        u=cue(1,'the error') if k==0 else cue(2,'the error'); label(x+70,680,'error',u,'yellow',42,'l')
        with al(ez(u)): box(x+220,630,max(12,e*150*ez(u+.2,.8)),76,YL,None,0,6); 0
        label(x+425,800,('almost nothing to fix','the model gets corrected')[k],cue(1,'almost nothing') if k==0 else cue(2,'gets corrected'),c,40)
    note('Scores from Figure 3. The error is −log(sigmoid(better − worse)), the reward model loss in the article.')
    if on(b,2): pulse([(170,870),(1750,870)],cue(2,'Now, how'),cue(2,'Now, how')+2.6,TX['pink'],16)

def s06(b):
    w,r,c,g,f=.1,cue(0,'the reward model'),cue(1,'the critic'),cue(1,'If it ends'),cue(2,'a frozen copy')
    for i,(n,k,t) in enumerate((('model','orange',w),('reward model','pink',r),('critic','blue',c),('frozen copy','gray',f))): bx(90,205+i*172,430,135,n,k,46,None,t); arrow((532,272+i*172),(612,272+i*172),t+.2,INK,6)
    for i,s in enumerate(('Sunlight','scatters','off','air')):
        bx(626+i*205,220,192,105,s,'orange',38,None,cue(0,'writes an')+i*.4); 
        bx(626+i*205,564,192,105,('0.2','0.3','0.5','0.8')[i],'blue',44,None,cue(1,'guesses')+i*.35)
    bx(1241,392,192,105,'1.0','pink',46,None,r+.5)
    with al(ez(g)): box(1470,400,360,270,NEU,GN,4,16); text(1650,480,'better than',38,INK,1,an='c'); text(1650,530,'guessed?',38,INK,1,an='c')
    label(1650,620,'more likely',cue(1,'those words'),'green',46,w=330)
    bx(626,736,807,105,'a penalty for moving away','gray',42,None,cue(2,'keeps the model'))
    note('Numbers from Figure 4 of the article.')
    if on(b,2): ask(cue(2,"That's a lot"),75,190,1770,682,d=3.4)

def ratio(t,y=205,e=.45): formula(y,[('how likely now','orange'),'÷',('how likely then','gray'),'=',('ratio','yellow')],t,96,44,every=e)
def s07(b):
    if not on(b,1):
        c=cue(0,'After each'); bx(150,360,560,260,'the model that wrote it','gray',46,None,.3)
        for i in range(3): arrow((735+i*150,490),(850+i*150,490),c+i*.4,INK,7); label(790+i*150,450,'change',c+i*.4,'yellow',30)
        bx(1210,360,560,260,'the model now','orange',50,None,c+1.3); label(960,760,'not the same anymore',cue(0,'no longer'),'red',48); return
    ratio(cue(1,'How likely is'),e=(cue(1,'and how likely')-cue(1,'How likely is'))/2)
    if on(b,2):
        for i,(n,c,t,u,e) in enumerate((('a good word','green',cue(2,'A good word'),cue(2,'but only until'),1.2),('a bad word','red',cue(2,'A bad word'),cue(2,'also to'),.8))):
            x=90+i*890; X=lambda r: x+425+(r-1)*1250
            with al(ez(t)): box(x,350,850,500,NEU,P[c][1],4,16); text(x+425,425,n,48,TX[c],1,an='c'); line([(X(.72),640),(X(1.28),640)],MUT,5); text(X(1),725,'1',38,INK,1,an='c'); line([(X(1),620),(X(1),660)],MUT,4)
            with al(ez(t+.4)): dot(lerp(X(1),X(e),ez(t+.8,1.6)),640,30,P[c][1])
            with al(ez(u)): line([(X(e)+(36 if i==0 else -36),540),(X(e)+(36 if i==0 else -36),700)],TX['yellow'],12); text(X(e),775,str(e),38,TX['yellow'],1,an='c'); text(X(e),515,'limit',40,TX['yellow'],1,an='c')
    else:
        with al(ez(cue(1,'How likely is')+1.4)): text(960,480,'an example',36,MUT,2,an='c')
        u=cue(1,'How likely is')+1.6; formula(520,[('12%','orange'),'÷',('10%','gray'),'=',('1.2','yellow')],u,130,60,every=(cue(1,'is called')-u)/4)
    note('The limit is 0.2 in the article’s PPO loss. The numbers for the word are an example.')
    if on(b,2): ask(cue(2,'So no word'),75,335,1770,530,d=3.2)

def s08(b):
    for i,(n,c) in enumerate((('model','orange'),('reward model','pink'),('critic','blue'),('frozen copy','gray'))): bx(90+i*443,215,412,120,n,c,44,None,(.1,.9,1.7,2.5)[i])
    bx(90,360,1740,95,'and many rankings by people','yellow',44,None,cue(0,'and many'))
    x0,x1,y0,y1=200,1080,840,560; p,w=cue(1,'A model can'),cue(1,'without really')
    with al(ez(p-.3)): line([(x0,y1-20),(x0,y0),(x1,y0)],MUT,4); text((x0+x1)/2,890,'more training',34,MUT,2,an='c')
    curve([(x0+20+i*85,y0-20-240*(1-math.exp(-i/4))) for i in range(11)],PK,p,1.8,8); curve([(x0+20+i*85,y0-20-150*math.sin(min(i,10)/10*2.5)) for i in range(11)],GN,w,1.8,8)
    label(1120,620,'score from the reward model',p+.8,'pink',42,'l',710); label(1120,765,'how good it really is',w+.8,'green',42,'l',700)
    note('The curves are only a sketch of reward hacking, not measured.')
    if on(b,1): ask(cue(1,"That's called"),75,200,1770,270,d=3.6)

def s09(b):
    t=b[1]+.1; r=.2 
    bx(90,220,600,125,'better: Sunlight scatters.','green',38,None,r); bx(90,375,600,125,'worse: It’s the ocean.','red',38,None,r+1.8)
    if not on(b,1): ask(cue(0,'We already')+.3,78,208,624,304,d=2)
    if not on(b,1):
        z=cue(0,'Why not learn'); arrow((702,360),(860,360),z,TX['yellow'],8); bx(880,275,600,170,'learn from them','yellow',52,None,z+.3); label(1180,520,'directly?',cue(0,'directly'),'yellow',48); label(1660,380,'DPO',cue(0,"That's DPO"),'yellow',72); return note('Example from Figure 5 of the article. DPO: Stanford, 2023, arxiv.org/abs/2305.18290.')
    m,f=cue(1,'Compare the model'),cue(1,'with its frozen'); bx(850,220,400,125,'model','orange',46,None,m); bx(850,375,400,125,'frozen copy','gray',46,None,f)
    for y,k in ((282,m),(437,f)): arrow((702,y),(838,y),k,INK,6); arrow((1262,y),(1375,360+(-22 if y<300 else 22)),k+.4,INK,6)
    bx(1385,275,445,170,'compare','yellow',52,None,f+.5)
    u,d=cue(1,'Then make'),cue(1,'and the worse'); bx(90,565,850,115,'better answer: more likely','green',44,None,u); bx(980,565,850,115,'worse answer: less likely','red',44,None,d)
    for i,(n,w) in enumerate((('reward model',"there's no"),('critic','no critic'),('new answers','no new'))): z=cue(2,w); bx(90+i*590,740,560,120,n,'gray',42,None,z); strike(90+i*590,740,560,120,z+.3)
    if on(b,2): ask(cue(2,'But what'),1370,260,475,200,d=2.4)
    note('Example from Figure 5 of the article. DPO: Stanford, 2023, arxiv.org/abs/2305.18290.')
def s10(b):
    f,u,d=cue(0,'than in the frozen'),cue(0,'the better answer'),cue(0,'and the worse'); g,m=cue(1,'is a gap'),cue(1,'training makes'); Y=560; H=lambda v:v*600
    line([(130,Y),(1130,Y)],TX['gray'],6,ez(.1)); label(130,Y+50,'frozen copy',f,'gray',40,'l')
    k=1+.25*ez(m,1.6)
    for x,v,c,n,t in ((470,.4,'green','better answer',u),(800,-.3,'red','worse answer',d)):
        h=H(abs(v))*ez(t,.9)*k
        with al(ez(t)): box(x,Y-h if v>0 else Y,220,h,P[c][1],None,0,6); text(x+110,(Y+48) if v>0 else Y-26,n,36,TX[c],1,an='c')
        if G_()<m: label(x+110,Y-h-20 if v>0 else Y+h+48,'+0.4' if v>0 else '−0.3',t+.6,c,46)
    if on(b,1):
        yt,yb=Y-H(.4)*k,Y+H(.3)*k
        with al(ez(g)): line([(1090,yt),(1210,yt)],TX['yellow'],4,1,False,[12,10]); line([(1090,yb),(1210,yb)],TX['yellow'],4,1,False,[12,10]); line([(1150,(yt+yb)/2),(1150,yt+8)],TX['yellow'],8,1,True); line([(1150,(yt+yb)/2),(1150,yb-8)],TX['yellow'],8,1,True)
        label(1240,Y-10,'gap',g+.2,'yellow',64,'l'); label(1240,Y+60,'training makes it bigger',m+.3,'yellow',44,'l',590)
    note('Numbers from Figure 5 of the article, as differences of logarithms. How far the bars grow is only a sketch.')
    if on(b,1): ask(cue(1,"It's like"),1222,475,612,170,d=4)

def s12(b):
    for i in range(8): bx(90+i*219,250,204,110,'','yellow',42,None,.2+i*.15); [dot(90+i*219+65+j*74,305,24,(GN,RD)[j]) if G_()>.4+i*.15 else None for j in (0,1)]
    label(960,225,'the same pairs, again and again',cue(0,"can't try"),'red',40) if False else None
    label(960,430,'the same pairs, again and again',cue(0,"The model can't"),'red',44)
    ask(cue(0,'something new'),75,235,1770,140,d=2.4,t1=b[1])
    c,o,z=cue(1,'It checks'),cue(1,'Right gets'),cue(1,'and wrong gets'); ts=cue(1,'or runs')
    for i,(q,a,k,t,v) in enumerate((('17 × 24 = ?','408',1,c,o),('17 × 24 = ?','398',0,c+.8,z),('sort this list','code',1,ts+.4,o+.4))):
        y=490+i*132; t0=(cue(1,'But for math'),c+.8,cue(1,'and code'))[i]; t1=cue(1,'a program') if i==0 else t+.4; bx(90,y,430,112,q,'yellow',42,None,t0); arrow((532,y+56),(592,y+56),t0+.2,INK,5); bx(602,y,330,112,a,'orange',44,None,t0+.3); arrow((944,y+56),(1004,y+56),t1,INK,5); bx(1014,y,400,112,'program','green',44,None,t1); arrow((1426,y+56),(1486,y+56),v,INK,5); bx(1496,y,334,112,'1' if k else '0','green' if k else 'red',62,None,v)
    note('Tülu 3: Allen Institute for AI, 2024, arxiv.org/abs/2411.15124.')
    if on(b,2): [ask(cue(2,'So the model')+i*.9,590,478+i*132,354,136,d=1) for i in range(3)]; label(1660,455,'better than what?',cue(2,'Better than'),'blue',42)

def s13(b):
    q=cue(0,'the same question'); bx(90,205,560,105,'What is 17 × 24?','yellow',46,None,.1); label(700,275,'GRPO: ask it several times',cue(0,'called GRPO'),'yellow',46,'l')
    r,av,up,dn=cue(1,'two answers are'),cue(1,'The average'),cue(1,'So the right'),cue(1,'and the wrong ones')
    for i,(n,k) in enumerate((('408',1),('398',0),('408',1),('418',0))):
        y=345+i*108; bx(90,y,560,90,'answer: '+n,'orange',44,None,q+.3+i*.4); t=r if k else cue(1,'and two are'); arrow((662,y+45),(752,y+45),t,INK,5); bx(764,y,200,90,'1' if k else '0','green' if k else 'red',50,None,t+.1)
        u=up if k else dn; arrow((1270,y+45),(1360,y+45),u,INK,5); bx(1372,y,458,90,'more likely' if k else 'less likely','green' if k else 'red',46,None,u+.1)
    with al(ez(av)): line([(1000,355),(1030,355),(1030,755),(1000,755)],TX['yellow'],5); text(1140,535,'average',38,TX['yellow'],1,an='c'); text(1140,590,'0.5',44,TX['yellow'],1,an='c')
    bx(90,800,1740,95,'the group is the comparison, so there’s no critic','blue',44,None,b[2]+.2) if on(b,2) else None
    note('Example from Figure 6 of the article. GRPO: DeepSeekMath, 2024, arxiv.org/abs/2402.03300.')
    if on(b,2): ask(cue(2,"Next, it"),1360,330,482,440)

def s14(b):
    x0,x1,y=330,1590,400; X=lambda v:x0+v*(x1-x0); m=(x0+x1)/2; d,a=cue(0,'the distance'),cue(0,'from the average')
    line([(x0-60,y),(x1+60,y)],MUT,5,ez(.1))
    for v in (0,1):
        for e in (-34,34):
            with al(ez(.3)): dot(X(v)+e,y,28,GN if v else RD)
        label(X(v),y+80,('wrong','right')[v],.4,('red','green')[v],42)
    line([(m,y-70),(m,y+60)],TX['yellow'],7,ez(a-1)); label(m,y+110,'average',a-.8,'yellow',42)
    path([(m+12,y-50),(X(1)-34,y-50)],a,TX['green'],8); label((m+X(1))/2,y-80,'distance  0.5',a+.2,'green',44)
    if on(b,1):
        s=cue(1,'the spread'); path([(m-12,y-50),(X(0)+34,y-50)],s,TX['blue'],8); label((m+X(0))/2,y-80,'usual distance = spread',s+.3,'blue',44)
    if on(b,2):
        t=b[2]+.1; formula(590,[('distance','green'),'÷',('spread','blue'),'=',('push','yellow')],t,110,50,every=.5)
        p,n=cue(2,"It's a plus"),cue(2,'and a minus'); formula(750,[('+0.5','green'),'÷',('0.58','blue'),'=',('+0.87','green')],p,100,46,90,850); formula(750,[('−0.5','red'),'÷',('0.58','blue'),'=',('−0.87','red')],n,100,46,980,850)
    note('Example from Section 4.2 of the article. The spread is the sample standard deviation, 0.577.')
    if on(b,2): ask(cue(2,'But what'),180,265,1560,270,d=2.6)

def s16(b):
    g=cue(1,'skips these') if on(b,1) else 99
    for i,(n,V,c,s,t,u) in enumerate((('all right',[1]*4,'red','nothing is pushed',cue(0,'If all are right'),cue(0,'So nothing')),('all wrong',[0]*4,'red','nothing is pushed',cue(0,'If all are wrong'),cue(0,"it's the same")),('mixed',[1,0,0,1],'green','the model learns',cue(1,'It keeps'),cue(1,'until every')))):
        y=290+i*190; a=1-.72*ez(g) if i<2 else 1
        dots(150,y,V,t,46,112,.1,a)
        with al(a): label(600,y+17,n,t+.3,INK,50,'l'); arrow((880,y),(1000,y),u,INK,7); bx(1020,y-60,810,120,s,c,48,None,u+.1)
        if i<2: strike(90,y-60,460,120,g+.2+i*.3) if G_()>g else None
    if not on(b,1): label(960,825,'the model learns nothing',cue(0,'The model learns'),'red',48)
    if on(b,1): ask(cue(1,'the more often'),75,215,1770,150,d=2.2,t1=cue(1,'skips these'))
    label(960,825,'DAPO: keep asking until every group is mixed',cue(1,'until every')+.5 if on(b,1) else 99,'yellow',48)
    note('DAPO: ByteDance and Tsinghua University, 2025, arxiv.org/abs/2503.14476.')
    if on(b,2): ask(b[2]+.2,75,600,1770,140,d=2.6)

def s17(b):
    for i,(n,V,c,t,m,w,u) in enumerate((('at first',(34,27,21,18),'green',.1,'high entropy','many ways are open',cue(1,'High entropy')),('later',(97,1,1,1),'red',cue(0,'Later'),'low entropy','its mind is made up',cue(1,'Low entropy')))):
        x=90+i*890
        with al(ez(t)): box(x,205,850,490,NEU,P[c][1],4,16); text(x+36,265,n,44,TX[c],1)
        for j,(v,s) in enumerate(zip(V,('add','split','wait','draw'))):
            h=290*v/100*ez((t if i else cue(0,'At first'))+.3+j*.2,.8)
            with al(ez(t+.2+j*.2)): box(x+70+j*190,630-h,140,h,P['orange'][1],None,0,5); text(x+140+j*190,674,s,34,INK,1,an='c')
        if u<900 and on(b,1): bx(x,725,850,165,m,c,52,w,u)
    note('A sketch: how likely the model is to go on with each word. Not measured.')
    if on(b,1): ask(cue(1,'Why does'),965,190,880,715)

def s18(b):
    r=cue(0,'A rare word'); X=lambda v: 480+(v-1)*2700
    label(90,240,'A rare word at 1%: how far can it go in one round?',.1,INK,40,'l')
    line([(480,350),(1020,350)],TX['orange'],8,ez(cue(0,'So even at')-1.6,1.6),True) if G_()<cue(0,'So even at')-.1 else None
    label(480,330,'it starts at 1%',cue(0,'starts very low'),'orange',42,'l') if G_()<cue(0,'So even at')-.1 else None
    for i,(n,v,c,t) in enumerate((('PPO’s limit',1.2,'red',cue(0,'So even at')),('DAPO',1.28,'yellow',cue(1,'DAPO raises') if on(b,1) else 99))):
        y=275+i*100; label(90,y+54,n,t,c,42,'l')
        with al(ez(t)): box(X(1),y,(X(v)-X(1))*ez(t+.2,1.2),76,P[c][1],None,0,6)
        label(X(v)+24,y+54,f'only {v}%' if i==0 else f'{v}%',t+1,c,42,'l')
    line([(X(1.2),262),(X(1.2),362)],INK,9,ez(cue(0,'And there'),.6))
    if not on(b,1): label(X(1.2)+24,420,'the push stops',cue(0,'And there')+.8,INK,46,'l')
    if on(b,1):
        for i,(n,s,c,t,off) in enumerate((('PPO and DAPO','the push stops','red',cue(1,'but the push'),1),('CISPO','keeps counting','green',cue(2,'uses the ratio') if on(b,2) else 99,0))):
            x=90+i*890
            with al(ez(t)): box(x,500,850,395,NEU,P[c][1],4,16); text(x+36,560,n,42,TX[c],1); line([(x+60,830),(x+800,830)],MUT,4); text(x+800,875,'ratio',32,MUT,2,an='r')
            line([(x+60,810),(x+440,650),(x+440,830),(x+790,830)] if off else [(x+60,810),(x+440,650),(x+790,650)],P[c][1],10,ez(t+.3,1.8)); label(x+630,785 if off else 620,s,t+1.6 if off else cue(2,'keeps counting') if on(b,2) else 99,c,42,w=390)
    note('Limits from Section 5 and Figure 7 of the article. The curves are a sketch. CISPO: MiniMax-M1, arxiv.org/abs/2506.13585.')
    if on(b,2): ask(cue(2,"But the words"),965,486,880,416)

def s19(b):
    def rowt(y,n,c,h,t,f):
        for j in range(n):
            with al(ez(t+j*.06,.3)): box(90+j*118,y,106,130,NEU,P[c][1],3,10); box(98+j*118,y+122-h*ez(f+j*.06,.7),90,h*ez(f+j*.06,.7),P[c][1],None,0,6)
    x=1310
    if not on(b,2):
        label(90,245,'a short wrong answer',.1,INK,44,'l'); rowt(270,5,'red',112,.3,cue(0,'each word')); [label(x_,350,w_,cue(0,w_[-7:] if 0 else q_),'yellow',48,'l') for x_,w_,q_ in ((720,'penalty','the penalty'),(920,'÷ length','by its length')) if G_()<cue(0,'each word')]
        label(x,350,'0.10 for each word',cue(0,'each word')+.5,'red',48,'l',520)
        if on(b,1): label(90,535,'a long wrong answer',b[1]+.1,INK,44,'l'); rowt(560,10,'red',56,b[1]+.2,cue(1,'only a little')-.5); label(x,640,'0.05 for each word',cue(1,'only a little'),'red',48,'l',520); label(960,820,'longer answer, smaller penalty per word',cue(1,'get off lightly'),'yellow',48); ask(cue(1,'and they can'),78,548,1200,154,'red',3)
    else:
        d=cue(2,'divides by one'); label(90,245,'a short wrong answer',-9,INK,44,'l'); rowt(270,5,'green',56,-9,d); label(90,535,'a long wrong answer',-9,INK,44,'l'); rowt(560,10,'green',56,-9,d)
        e=cue(2,'Now every'); label(x,350,'0.05 for each word',e,'green',48,'l',520); label(x,640,'0.05 for each word',e+.2,'green',48,'l',520); label(960,820,'Dr. GRPO: divide by one fixed number',d,'green',48)
    note('An answer with a penalty of 0.5, and 5 or 10 words: numbers from Figure 7 of the article. The fixed number, 10, is an example.')
    if on(b,2): pulse([(90,900),(1830,900)],cue(2,'But GRPO also')+.5,cue(2,"And that")+1.6,TX['yellow'],14)

def s20(b):
    T=(.1,cue(0,'In the second'))
    for g,(k,y,A) in enumerate(((1,290,('0.88','0.35','2.47')),(4,560,('0.5','0.53','0.94')))):
        dots(140,y,[1]*k+[0]*(8-k),T[g],38,96,.15); label(900,y+16,('one is right','half are right')[g],(cue(0,'only one'),T[1]+.5)[g],INK,44,'l')
        if on(b,1):
            t,u=(cue(1,'so the spread'),cue(1,'And dividing')) if g==0 else (cue(1,'And dividing')+1.8,)*2; formula(y+65,[(A[0],'green'),'÷',(A[1],'blue'),'=',(A[2],('red','yellow')[g])],t,105,48,90,900,every=.5)
            if g==0: label(1050,y+135,'a small spread, a big push',u+1,'red',48,'l',780)
            else: label(1050,y+135,'a smaller push',u+.8,'yellow',48,'l',780)
    if on(b,2): ask(b[2]+.2,690,343,186,128,'red',3.4)
    if on(b,2): bx(90,790,1740,105,'Dr. GRPO: no division by the spread','green',50,None,cue(2,'Dr. GRPO leaves'))
    note('In each row: distance ÷ spread = push. From Figure 7 of the article, rounded. Dr. GRPO: Sea AI Lab and others, 2025, arxiv.org/abs/2503.20783.')
    if on(b,2): ask(cue(2,'So far'),75,235,1770,110,d=3)

def s21(b):
    L=[('a test fails: fix it','yellow',.1),('run the tests','orange',cue(0,'It runs')),('1 failed','purple',cue(0,'It runs')+.6),('read the file','orange',cue(0,'reads the')),('212 lines','purple',cue(0,'reads the')+.5),('change line 88','orange',cue(0,'changes it')),('run the tests','orange',cue(0,'and tests')),('14 passed','purple',cue(0,'and tests')+.6)]
    for i,(n,c,t) in enumerate(L):
        bx(90+(150 if c=='purple' else 0),200+i*87,620,74,n,c,40,None,t)
        if i: arrow((60,200+i*87-50),(60,200+i*87+36),t,MUT,4) if False else None
    if not on(b,1): bx(1010,225,820,140,'the model','orange',50,None,cue(0,'an agent')); bx(1010,395,820,140,'its tools','purple',50,None,cue(0,'and uses'))
    bx(1010,225,820,140,'model steps: trained','orange',50,None,cue(1,'Only the model')); bx(1010,395,820,140,'tool results: only read','purple',50,None,cue(1,'What the tools'))
    e=cue(1,'And at the end'); arrow((875,845),(1000,760),e,INK,7); bx(1010,620,500,220,'hidden tests','green',50,None,e); arrow((1522,730),(1592,730),e+.4,INK,7); bx(1602,620,228,220,'1','green',90,None,e+.5); label(1716,890,'one score',e+.7,'green',42)
    note('Shortened from Figure 8 of the article.')
    if on(b,1): ask(cue(1,'But what'),78,188,794,716,d=2.4)

def s22(b):
    p,g=cue(0,'So you can pause'),cue(0,'and go on'); x0=330; c=930
    for i,w in enumerate((420,560,1450)):
        y=205+i*88; L=w*ez(.2+i*.3,1.6) if i<2 else 600*ez(.8,1.8)+(w-600)*ez(g,1.2); label(90,y+48,f'run {i+1}',.1+i*.3,INK,42,'l'); box(x0,y,max(1,L),68,P['purple'][1] if i<2 else OR,None,0,6)
    line([(c,195),(c,470)],TX['yellow'],6,ez(p),False,[14,11]); label(c+24,260,'pause and save',p+.2,'yellow',44,'l')
    if on(b,1): ratio(cue(1,'how likely is'),505)
    if on(b,2):
        h,l=cue(2,'If a word is'),cue(2,'far less'); z=cue(2,'its score no')
        for i,(n,k,t) in enumerate((('far less likely','red',l),('about the same','green',h-.2),('far more likely','red',h+.5))): bx(90+i*590,650,560,115,n,k,46,None,t); label(370+i*590,835,'still counts' if i==1 else 'left out',z+.2,k,48)
    note('Kimi K2.5: arxiv.org/abs/2602.02276. SAO: arxiv.org/abs/2607.07508. The lengths of the runs are a sketch.')
    if on(b,2): ask(cue(2,'But who'),75,635,1770,230,d=2.4)

N=['test','read','wrong edit','test','right edit','test']
def s23(b):
    X=lambda i:560+i*182
    for i,n in enumerate(N): bx(X(i),200,170,84,n,'red' if i==2 else 'green' if i==4 else 'orange',32,None,(.2,.4,cue(0,'One edit'),cue(0,'One edit')+.6,cue(0,'and a later'),cue(0,'and a later')+.5)[i])
    bx(1670,200,160,84,'1','green',50,None,cue(0,'one score')); ask(cue(0,'Which steps'),X(0)-12,188,1104,108,d=2.2) if not on(b,1) else None
    def row(y,t,h,s,c,V):
        label(90,y+50,h,t,c,42,'l',440); label(90,y+100,s,t+.2,INK,34,'l'); line([(X(0),y+90),(X(5)+170,y+90)],MUT,3,ez(t))
        for i,v in enumerate(V):
            q=ez(t+.8+i*.2); hh=abs(v)*150*q
            with al(q): box(X(i)+30,y+90-hh if v>0 else y+90,110,hh,GN if v>0 else RD,None,0,4)
    if on(b,1): row(325,b[1]+.1,'the same for all','Kimi K3','yellow',[.5]*6)
    if on(b,2): row(500,b[2]+.1,'a critic','SAO','blue',[.06,.06,-.3,.25,.25,.2])
    if on(b,1) and not on(b,2): ask(cue(1,'but even'),X(2)-6,190,182,240,'red',2.2)
    if on(b,2): ask(cue(2,'The wrong edit'),X(2)-6,190,182,480,'red',2.2,t1=(b+[999])[3])
    if on(b,3):
        t=b[3]+.1; label(90,765,'the same situation',t,'purple',42,'l',440); label(90,815,'GiGPO',t+.2,INK,34,'l'); bx(560,725,350,110,'1 test failed','purple',42,None,t+.4)
        for i,(n,c) in enumerate((('read the file','green'),('edit blindly','red'))): y=695+i*98; arrow((922,780),(1005,y+42),t+.9+i*.6,INK,5); bx(1015,y,460,84,n,'orange',42,None,t+1+i*.6); arrow((1487,y+42),(1560,y+42),t+1.3+i*.6,INK,5); bx(1570,y,260,84,('plus','minus')[i],c,42,None,t+1.4+i*.6)
    note('A sketch after Figure 9 of the article: the heights are not measured. GiGPO: arxiv.org/abs/2505.10978.')
    if on(b,3): ask(cue(3,"A large model"),545,188,1300,110,d=2.4)

def s24(b):
    c=cue(0,'First, it copies'); [label(90,y,n,(.1,.9,1.7)[i],'gray',46,'l') for i,(y,n) in enumerate(((250,'1'),(410,'2'),(830,'3'))) if G_()<(c,b[1]+.5,b[2]+.3)[i]]; label(90,250,'1  Copy',c,'yellow',46,'l'); bx(440,195,640,100,'good runs from earlier models','yellow',40,None,c+.2); arrow((1092,245),(1172,245),c+.6,INK,6); bx(1184,195,646,100,'starting model','orange',44,None,c+.7)
    if on(b,1):
        n,k,l,s=cue(1,'nine specialists'),cue(1,'three kinds'),cue(1,'each with'),cue(1,'A program'); label(90,410,'2  Specialists',n,'orange',46,'l')
        for j,w in enumerate(('low','high','max')): label(540+j*210,385,w,l+j*.25,'gray',38)
        for i,w in enumerate(('general tasks','general agents','coding agents')):
            label(420,472+i*105,w,k+i*.4,INK,38,'r')
            for j in range(3): 
                with al(ez(n+.3+(i*3+j)*.12)): person(540+j*210,450+i*105,25,-9,'orange')
        for i,(w,q) in enumerate((('a program','green'),('or a judge','pink'))): bx(1290,440+i*130,540,105,w,q,46,None,s+i*.6)
        label(1560,735,'gives the score',s+1,INK,40)
    if on(b,2):
        m=cue(2,'all nine'); label(90,830,'3  Combine',b[2]+.1,'green',46,'l'); 
        for j in range(9): 
            with al(ez(m+j*.08)): person(470+j*78,810,20,-9,'orange')
        arrow((1150,815),(1240,815),m+.8,INK,7); bx(1252,755,578,120,'Kimi K3','green',54,None,m+.9)
    note('Moonshot, 2026, arxiv.org/abs/2607.24653. Follows Figure 10 of the article.')
    if on(b,2): ask(cue(2,'How does a'),465,342,590,390,d=2.2)

def s25(b):
    formula(200,[('score','green'),'−',('group average','blue'),'=',('advantage','yellow')],1,105,46,90,1240,every=.8)
    z=cue(0,'The spread'); bx(1420,200,410,105,'÷ spread','gray',44,None,z); strike(1420,200,410,105,z+.5)
    f=lambda r: math.log(r)**2
    for i,(n,c,t) in enumerate((('push from the score','orange',b[1]+.1),('price for moving away','red',b[2]+.1 if on(b,2) else 99))):
        if not on(b,i+1): continue
        x=90+i*890; X=lambda r: x+90+(r-.4)/1.4*690
        with al(ez(t)): box(x,350,850,545,NEU,P[c][1],4,16); text(x+36,415,n,44,TX[c],1); line([(X(.4),800),(X(1.8),800)],MUT,4); text(x+800,872,'ratio',34,MUT,2,an='r'); text(X(1),850,'1',34,INK,1,an='c')
        if i==0:
            o=cue(1,'Outside'); line([(X(.4),740),(X(.7),740),(X(1.3),540),(X(1.8),540)],OR,9,ez(t+.5,1.8)); label(X(.55),700,'no push',o,INK,38); label(X(1.55),505,'no push',o+.3,INK,38)
        else:
            curve([(X(.4+j*.035),800-f(.4+j*.035)*330) for j in range(41)],RD,t+.6,1.8,9); a,g=cue(2,'A small'),cue(2,'and a big')
            with al(ez(a)): dot(X(1.2),800-f(1.2)*330,15,YL)
            label(X(1.25),740,'low price',a+.1,'yellow',40)
            with al(ez(g)): dot(X(.45),800-f(.45)*330,15,INK)
            label(X(.45)+34,800-f(.45)*330+10,'high price',g+.1,INK,40,'l')
    note('Section 7.2 of the article. Price = log(ratio)², times a setting. The limits on the left are a sketch.')
    if on(b,2): ask(cue(2,'But how do'),75,336,1770,566,d=2.4)

def s26(b):
    for j in range(9):
        with al(ez(.2+j*.12)): person(120+j*78,240,22,-9,'gray')
    label(440,335,'nine teachers',.6,'gray',42); arrow((830,250),(960,250),cue(0,'for one'),INK,7); bx(980,195,460,115,'one student','orange',50,None,cue(0,'for one')+.2)
    w,r=cue(0,'The student writes'),cue(0,'and the right')
    V=[('read_file',.2,.6,'+1.1','green',cue(1,'If the teacher') if on(b,1) else 99,cue(1,'the word gets')),('utils',.3,.3,'0','gray',cue(1,'If both') if on(b,1) else 99,cue(1,"it's zero")),('delete',.3,.01,'−2','red',b[2]+.1 if on(b,2) else 99,cue(2,'it gets a big'))]
    for i,(n,s,q,v,c,t,u) in enumerate(V):
        x=90+i*590; bx(x,390,560,90,n,'orange',44,None,w+i*.4)
        if not on(b,1 if i<2 else 2): continue
        for j,(k,p,cc) in enumerate((('student',s,OR),('teacher',q,TX['gray']))):
            label(x,560+j*85,k,t+.2+j*.3,INK,34,'l')
            with al(ez(t+.2+j*.3)): box(x+150,524+j*85,max(8,p*480)*ez(t+.3+j*.3,.7),56,cc,None,0,5)
            label(x+166+max(8,p*480),562+j*85,f'{p*100:.0f}%',t+.6+j*.3,INK,34,'l')
        bx(x,715,560,150,v,c,72,None,u)
    note('Example from Figure 11 of the article: log(teacher ÷ student), kept between −2 and 2. Idea also in MiMo-V2-Flash: arxiv.org/abs/2601.02780.')
    if on(b,2): ask(cue(2,'How does that'),75,700,1770,180,d=2.4)

def s27(b):
    label(560,228,'who gives the score?',.1,'gray',38,'l'); label(1210,228,'better than what?',.3,'gray',38,'l')
    R=[('RLHF','a reward model','pink','a critic','blue',cue(0,'a reward model'),cue(0,'with a critic')),('DPO','ranked pairs','yellow','a frozen copy','gray',cue(0,'learns from pairs'),cue(0,'with a frozen')),('GRPO','a program','green','the group','blue',cue(1,'a program'),cue(1,'within the group')),('Agents','one score at the end','purple','group, critic, same situation','blue',cue(1,'one score'),cue(1,'one score')+1),('Kimi K3, last stage','a teacher, for every word','orange','the student','gray',cue(1,'a teacher'),cue(1,'for every word') if False else cue(1,'a teacher')+1)]
    for i,(n,s,c,g,k,t,u) in enumerate(R):
        if i>1 and not on(b,1): continue
        y=250+i*132; label(90,y+72,n,t-.5,INK,42,'l',450); bx(560,y,620,114,s,c,44,None,t); bx(1210,y,620,114,g,k,44,None,u)
    note('A shortened view of the article. DeepSeekMath used GRPO with a learned reward model, DeepSeek-R1-Zero with rules.')
    if on(b,2): ask(b[2]+.2,545,240,648,660,d=3); ask(b[2]+1.2,1197,240,648,660,d=3)

def s28(b):
    formula(210,[('score','green'),'−',('expected','blue'),'=',('which way','yellow')],min(.1,cue(0,'The score, minus')),115,52,every=.5); formula(360,[('now','orange'),'÷',('then','gray'),'=',('how far','yellow')],cue(0,'The ratio'),115,52,every=.5)
    if on(b,1):
        t=b[1]+.1; cook(330,690,58,t); pot(960,720,t+.2,.85); person(1590,690,58,t+.6,'pink')
        for x,s,w,c in ((620,'try','try','orange'),(1290,'score','get a score','pink'),(960,'learn','and learn','yellow')):
            u=cue(1,w)
            if s!='learn': arrow((x-130,720),(x+130,720),u,TX[c],8); label(x,690,s,u,c,48)
            else: path([(1590,830),(1590,880),(330,880),(330,832)],u,TX[c],8); label(x,866,s,u+.2,c,46)
