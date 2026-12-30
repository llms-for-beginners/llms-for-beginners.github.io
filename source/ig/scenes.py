import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
CH=['1 Introduction','3.1 Three steps','3.5 The judge','3.5 Practice','4 Results','5.3 Limits']   # yellow = people, blue = the model, purple = the judge, green = good
kit.SEC={0:'#DDE1E8',1:TX['yellow'],2:TX['purple'],3:TX['blue'],4:TX['green'],5:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','It continues, it doesn’t help'),'s02':(0,'Section 1','The goal'),'s03':(1,'Section 3.1','Three steps'),'s04':(1,'Section 3.5','Step 1: show it'),'s05':(1,'Section 3.5','Step 2: compare answers'),'s06':(1,'Section 3.5','One ranking, many pairs'),'s07':(2,'Section 3.5','The judge'),'s08':(3,'Section 3.5','Step 3: practice'),'s09':(3,'Section 3.5','Don’t fool the judge'),'s10':(3,'Section 3.5','Forgotten skills'),
's11':(4,'Section 4.1','Small beats big'),'s12':(4,'Section 4.1','At the same size'),'s13':(4,'Sections 4.1, 4.2','Fewer invented facts'),'s14':(4,'Section 4.3','Rare instructions'),'s15':(5,'Section 5.3','What stays open'),'s16':(5,'Section 6','In short')}
FIG={'s03':'Figure 2','s04':'Figure 2','s05':'Figure 2','s07':'Equation 1','s08':'Figure 2','s09':'Equation 2','s10':'Table 14','s11':'Figure 1','s13':'Figure 4','s14':'Figure 8'}
def ans(x,y,s,c,t,w=150,h=150,seed=0):
    page(x,y,w,h,t,c,4,seed)
    with al(ez(t)): dot(x+w-34,y+h-34,29,P[c][1]); text(x+w-34,y+h-21,s,36,BG,1,an='c')
def s00(b):
    title_slide(b[0],['Training Language Models','to Follow Instructions'],['with Human Feedback'],'Ouyang, Wu, Jiang, Almeida, Wainwright, and others','OpenAI  ·  March 2022',[('Paper','arxiv.org/abs/2203.02155')])
    person(1420,560,60,-1,'yellow'); person(1700,560,60,-1,'yellow'); page(1480,250,170,190,-1,'blue',5)
def s01(b):
    pages(90,250,700,150,6,.2,.3,'gray'); label(440,460,'web pages',.4,'gray',38); arrow((800,325),(930,325),cue(0,'guess')-.4); bx(950,250,380,150,'GPT-3','blue',52,'guess the next word',cue(0,'guess')-.2); label(1590,340,'≠ helping',cue(0,"isn't the same"),'red',48,w=400)
    t=b[1]; person(150,640,38,t,'yellow')
    with al(ez(t+.2)): box(230,580,1500,90,NEU,P['yellow'][1],3,14); text(265,638,'Why is the sky blue?',40,INK,1)
    for i,s in enumerate(('Why is the grass green?','Why is the sun yellow?','Why is snow white?')):
        with al(ez(cue(1,'more questions')+i*.5)): text(330,735+i*58,'›  '+s,36,TX['blue'],2)
    note('A made-up example, not a real answer of the model.')
    label(1500,800,'no answer',cue(1,"there's no"),'red',50,w=440)
def req(x,y,w,t,s='Why is the sky blue?',sz=40):
    "the same request in every scene"
    with al(ez(t)): box(x,y,w,84,NEU,P['yellow'][1],3,14); text(x+w/2,y+56,s,fit(s,w-40,sz,1),INK,1,an='c')
def s02(b):
    for i in range(3):
        k=100+i*95; t=.1+i*.5
        with al(ez(t)): box(330-k/2,570-k,k,k,P['blue'][0] if i<2 else None,P['blue'][1],4,10)
    label(330,640,'bigger',cue(0,'a bigger'),'blue',46); label(330,710,'not automatically better',cue(0,'better at'),'red',42,w=520)
    for i in range(3):
        with al(ez(cue(1,'three things')+i*.2)): box(760,225+i*200,1020,170,None,LINE,3,12)
    for i,(a,d,w) in enumerate((('helpful','does what you ask','helpful'),('honest','doesn’t invent things','honest'),('harmless','doesn’t hurt anyone','harmless'))): bx(760,225+i*200,1020,170,a,'green',60,d,cue(1,w))
def s03(b):
    a,z,j,c=cue(0,'people show'),cue(1,'people compare'),cue(1,'a judge'),cue(2,'the main model')
    for i,(n,h,co) in enumerate((('1','people show it','yellow'),('2','a judge learns','purple'),('3','the model practices','blue'))):
        x=90+i*600; t=(.1,b[1],b[2])[i]
        with al(ez(t)): box(x,220,540,620,NEU,P[co][1],3,18); dot(x+70,290,40,P[co][1]); text(x+70,308,n,50,BG,1,an='c'); text(x+130,306,h,40,TX[co],1)
    person(220,480,46,a,'yellow'); arrow((320,490),(410,490),a+.4); page(430,410,150,170,a+.5,'yellow',5); label(360,740,'good answers',a+.6,'yellow',40,w=480)
    for i in range(3): ans(720+i*150,390,'ABC'[i],'blue',z+i*.2,120,130,i)
    person(790,650,36,z+.8,'yellow'); arrow((870,650),(960,650),j); bx(980,590,200,120,'judge','purple',42,None,j); label(960,790,'learns their taste',cue(1,'their taste'),'purple',38,w=480)
    bx(1330,390,220,120,'model','blue',40,None,c); bx(1580,390,200,120,'judge','purple',40,None,cue(2,'the judge gives')); path([(1440,520),(1440,640),(1680,640),(1680,518)],c+.6,P['blue'][1],7); path([(1680,384),(1680,340),(1440,340),(1440,384)],cue(2,'gives points'),P['purple'][1],7); label(1560,740,'points',cue(2,'gives points'),'purple',44,w=480)
def s04(b):
    w,m,f=cue(0,'write good'),cue(0,'to imitate'),cue(0,'follows instructions'); o=cue(1,'its own')
    for i in range(10): person(150+(i%5)*110,300+(i//5)*180,30,.1+i*.07,'yellow')
    label(370,610,'about 40 people',.8,'yellow',42); pile(780,310,220,250,6,w,.25,'yellow'); label(920,620,'good answers',w,'yellow',42); arrow((1100,410),(1250,410),m-.4); bx(1270,310,520,220,'GPT-3','blue',56,'imitates them',m-.3)
    label(1530,595,'follows instructions better',f,'green',42,w=600)
    i0=cue(1,'teaches it'); path([(1530,622),(1530,690)],i0-.4,P['blue'][1],8)
    for i in range(4): page(1240+i*155,705,120,135,i0+i*.3,'blue',4,i+3); label(1300+i*155,895,'?',o+i*.2,'yellow',50)
    req(480,730,560,o); label(760,880,'still missing: what people like best',cue(1,'people like'),'yellow',42,w=900); note('About 13,000 requests are used in this step.')
def s05(b):
    u=cue(0,'The model writes'); p=cue(1,'A person'); q=ez(cue(1,'puts them'),1.2); O=[2,0,3,1]
    bx(90,240,300,150,'model','blue',50,None,.1); req(480,265,640,.4);
    arrow((800,360),(800,450),u); 
    for i in range(4): x=lerp(600+i*300,600+O[i]*300,q); ans(x,470,'CADB'[i],'blue',u+.3+i*.4,200,230,i)
    person(300,600,60,p,'yellow'); label(700,780,'best',cue(1,'from best'),'green',46); label(1600,780,'worst',cue(1,'to worst'),'red',46); arrow((810,765),(1480,765),cue(1,'to worst')-.3,MUT,6)
    label(1150,870,'one ranking tells a lot',cue(1,'One such'),'yellow',46,w=900); note('The paper uses four to nine answers for each request.')
def s06(b):
    for i,l in enumerate('ABCD'): ans(140+i*200,250,l,'blue',-1,140,150,i)
    label(500,470,'one ranking of 4',.3,sz=42); ab,ac,on,sx=cue(0,'A beats B'),cue(0,'A beats C'),cue(0,'and so on'),cue(0,'six pairs')
    P6=[('A','B'),('A','C'),('A','D'),('B','C'),('B','D'),('C','D')]
    for i,(a,z) in enumerate(P6): bx(100+(i%3)*290,530+(i//3)*140,270,115,f'{a} > {z}','green',50,None,ab if i==0 else ac if i==1 else on+(i-2)*.35)
    label(530,860,'6 pairs',sx,'green',46); u=cue(1,'And nine'); m=cue(1,'many more')
    for i in range(9): page(1080+i*82,250,72,90,u+i*.08,'blue',3,i)
    for i in range(36):
        with al(ez(m+i*.03)): box(1090+(i%9)*80,530+(i//9)*68,68,54,P['green'][1],None,0,6)
    label(1445,470,'one ranking of 9',u,sz=42); label(1445,860,'36 pairs',m+1,'green',46)
def s07(b):
    j,r,a_,n=.2,cue(0,'reads a'),cue(0,'and an answer'),cue(0,'a single')
    if G.T<r:
        with until(r):   # the pairs from the slide before go into the judge
            for i,q in enumerate(('A > B','A > C','A > D','B > C','B > D','C > D')): bx(110+(i%2)*200,270+(i//2)*150,180,115,q,'green',44,None,-1 if i==0 else .2+i*.45)
            arrow((500,485),(545,485),cue(0,'which is'))
    bx(560,390,360,190,'judge','purple',60,'reward model',cue(0,'the judge')); page(140,270,200,150,r,'yellow',3); label(240,470,'request',r,'yellow',38); arrow((360,350),(540,450),r+.3); page(140,530,200,190,a_,'blue',5,3); label(240,770,'answer',a_,'blue',38); arrow((360,620),(540,520),a_+.3); arrow((935,485),(1060,485),n-.3)
    with until(b[1]+.2): label(1300,515,'2.0',n,'purple',120); label(1300,600,'the points',cue(0,'the points'),sz=44)
    if G.T>b[1]:
        g,sm,la=cue(1,'Only the gap'),cue(1,'A small gap'),cue(1,'A large gap')
        for k,(y,B,v,w,t,z) in enumerate(((270,'B: 1.0',.731,'73%',cue(1,'more points'),sm),(560,'B: −1.0',.953,'95%',la,la))):
            label(1130,y+50,'A: 2.0',t,'green',50,'l'); label(1370,y+50,B,t+.3,'gray',50,'l'); label(1610,y+50,('small gap','large gap')[k],g if k==0 else t+.5,sz=42,an='l',w=250)
            with al(ez(z+.5)): box(1130,y+90,520,76,P['gray'][0],LINE,2,8); box(1130,y+90,520*v*ez(z+.6,.8),76,P['green'][1],None,0,8); text(1675,y+146,w,46,TX['green'],1)
        label(1450,810,'how surely people prefer A',sm+.7,'green',40,w=760)
    note('The points are only an example. The share is 1 ÷ (1 + e to the minus gap).')
def s08(b):
    m,w,j,g=cue(0,'the model gets'),cue(0,'writes an'),cue(0,'The judge gives'),cue(0,'gives points'); t=cue(1,'Then a'); l=cue(1,'Answers with'); n=cue(2,'No person')
    bx(1240,420,330,190,'judge','purple',56,None,.1); page(110,430,170,170,m,'yellow',4); label(195,650,'new request',m,'yellow',38); arrow((295,515),(410,515),m+.4); bx(430,420,330,190,'model','blue',56,None,m-.3); arrow((775,515),(890,515),w); page(910,420,180,190,w,'blue',5,2); arrow((1105,515),(1220,515),j); label(1700,545,'+7',g,'purple',90,w=240)
    path([(1405,620),(1405,740),(595,740),(595,618)],t,P['purple'][1],10); label(1000,800,'PPO',t+.5,'purple',46); label(1000,865,'many points: more likely',l,'purple',42,w=1100)
    person(700,310,34,n-.3,'gray'); 
    with al(ez(n+.4)): line([(640,370),(760,240)],RD,9)
    label(1080,325,'no person needed',n,'green',50)
    for i in range(4): pulse([(280,515),(910,515),(1405,515)],n+1+i*.7,n+2.6+i*.7,TX['yellow'],14)
def s09(b):
    h,o,u,d=cue(0,'only hunt'),cue(0,'odd answers'),cue(1,'a penalty'),cue(1,'That holds'); X=1310-(1310-640)*ez(d,1.5) if G.T>d else 560+750*ez(h,2.6)
    line([(470,415),(1420,415)],LINE,6)
    if G.T>u: n=22; line([(470+(X-34-470)*i/n,415+(18*(-1)**i if 0<i<n else 0)) for i in range(n+1)],P['red'][1],8,ez(u,.5))
    bx(90,325,380,180,'model of step 1','gray',42,None,.1)
    with al(ez(.4)): dot(X,415,36,P['blue'][1]); text(X,340,'model',42,TX['blue'],1,an='c')
    with al(ez(o)): box(1420,300,410,230,P['red'][0],P['red'][1],3,16); text(1625,405,'odd answers that',36,TX['red'],1,an='c'); text(1625,455,'fool the judge',36,TX['red'],1,an='c')
    formula(620,[('points','purple'),'−',('distance from step 1','red'),'=',('what counts','green')],u,130,48,every=.35)
def s10(b):
    D=[('reading',64.3,43.7,59.9),('translation',38.9,24.2,34.3)]; w,x_,z=cue(0,'like reading'),cue(0,'and translation'),cue(1,'That brings'); 
    line([(130,770),(1130,770)],MUT,4,ez(.1))
    for i,(n,a,p,f) in enumerate(D):
        x=160+i*520; q=(w,x_)[i]
        for k,(v,c,t) in enumerate(((a,'gray',.2+i*2.2),(p,'red',q),(f,'green',z+i*.4))):
            with al(ez(t)): h=v*6.2*ez(t,.8); box(x+k*140,770-h,124,h,P[c][1],None,0,8); text(x+k*140+62,770-v*6.2-14,'%.0f'%v,42,TX[c],1,an='c')
        label(x+202,828,n,.2+i*2.2,sz=42)
    for x,l,c,t in ((250,'before','gray',.3),(560,'after practice','red',w),(930,'with the mix','green',z)): label(x,255,l,t,c,42,w=360)
    with until(cue(0,'The authors')): label(1540,480,'a side effect',cue(0,'a side effect'),'yellow',54,w=560)
    label(1540,360,'alignment tax',cue(0,'alignment tax'),'red',54,w=560); m=cue(1,'mix in'); label(1540,415,'the price of following better',cue(0,'a price'),'red',34,w=560); bx(1290,455,500,130,'practice','blue',46,None,cue(1,'So during')); label(1540,635,'+',m,sz=60); bx(1290,650,500,130,'original text','gray',46,None,m+.2); label(1540,860,'most is back, but not all',cue(1,'but not all'),'yellow',44,w=580); note('Largest model, no examples given. Reading: SQuADv2. Translation: French to English.')
def s11(b):
    t=cue(0,'The smallest'); g=cue(0,'the big'); p=cue(0,'people preferred')
    q=0; label(480,270,'InstructGPT',t,'green',46); label(480,325,'1.3 billion weights' if q<.5 else '175 billion weights',t+.4,'green',38); label(1330,270,'GPT-3',g,'gray',46); label(1330,325,'175 billion weights',g+.3,'gray',38)
    S0=36.2
    with al(ez(t)): box(480-S0/2,590-S0/2,S0,S0,P['green'][1],None,0,min(14,S0/6))
    with al(ez(g)): box(1330-210,380,420,420,P['gray'][1],None,0,14)
    [person(330+i*150,850,26,(.1 if G.T<p else -1)+i*.15,'yellow') for i in range(3)]
    if G.T>p:
        for i in range(3): arrow((330+i*150,790),(420+i*60,660),p+i*.15,TX['yellow'],8)
    label(805,500,'learning from people',cue(1,'learning from'),'green',46,w=560); label(805,570,'helped more than size',cue(1,'helped more'),'green',46,w=560); note('The areas show the difference in size. Weights are the numbers that a model has learned.')
def s12(b):
    A,B=cue(0,'In most'),cue(1,'InstructGPT wins')
    for r,(n,k,t,t0) in enumerate((('against GPT-3',85,A,.1),('against GPT-3 with examples',71,B,b[1]+.2))):
        x=90+r*900; label(x+410,255,n,t0,sz=44)
        for i in range(100):
            with al(ez(t0+.1)): box(x+(i%20)*41,300+(i//20)*78,34,66,P['green'][1] if i<k and G.T>t+i*.03 else P['gray'][0],None,0,5)
        kit.G.log.append(round(ez(t,2.8),2)); label(x+410,780,f'{k} of 100',t+2.4,'green',60)
    [page(1240+i*85,815,62,78,cue(1,'a few good')+i*.6,'gray',3,i) for i in range(4)]; label(1690,868,'examples',cue(1,'examples first'),'gray',42,w=300); label(500,870,'people prefer InstructGPT',cue(0,'people prefer'),'green',48); note('Both with 175 billion weights.')
def s13(b):
    label(90,260,'answers with invented facts',cue(0,'how honest'),sz=42,an='l'); page(1620,300,190,230,cue(0,'use a given'),'blue',5); label(1715,578,'given text',cue(0,'given text'),'blue',40,w=230); g=cue(0,'InstructGPT invents'); t,bi=cue(1,'less toxic'),cue(1,'for bias')
    with al(ez(.1)): [box(460,300+i*130,1100,100,P['gray'][0],None,0,8) for i in range(2)]
    hf=cue(0,'only about half'); hbars([('GPT-3',41,'gray',g-.6,'41%'),('InstructGPT',21,'green',hf,'21%')],y=300,x=460,W=1100*.82,h=100,gap=130)
    label(700,578,'about half as often',cue(0,'as GPT-3'),'green',42,w=500)
    for i,(s_,d,c,w) in enumerate((('less toxic','about 25%, if told to be respectful','yellow',t),('bias','no clear improvement','red',bi))): bx(90+i*890,600,850,190,s_,c,50,d,w)
def s14(b):
    c,o,r=cue(0,'computer code'),cue(0,'other languages'),cue(0,'Both were'); h=cue(0,'hardly'); a=cue(0,'It can answer')
    if G.T<a:
        with until(a):   # a training set in which only two sheets are of the rare kind
            for i in range(40): q=i in (13,29); page(180+(i%10)*158,250+(i//10)*140,100,118,.1+i*.05,'gray',3,i); q and page(180+(i%10)*158,250+(i//10)*140,100,118,h+(i>20)*.4,'yellow',3,i)
            label(960,860,'hardly seen in training',h+.3,'yellow',46,w=900)
    codecard(150,250,600,430,a,'blue'); label(450,750,'questions about code',c,'blue',44)
    for i,(s_,k) in enumerate((('Bonjour','blue'),('Hola','blue'),('Guten Tag','blue'))): bx(960,250+i*150,700,125,s_,k,56,None,o+i*.4)
    label(1310,750,'sometimes: other languages',o,'blue',44); label(960,860,'both very rare in the training',r,'green',46,w=1000)
def s15(b):
    limits([('The taste of a small group','Mostly English speakers.',.1,'yellow'),('Simple mistakes','It can still make up facts.',cue(1,'simple mistakes'),'orange'),('False claims in a question','It sometimes believes them.',cue(1,'believes'),'blue'),('Harmful requests','In most cases, it follows them.',cue(2,'it follows'),'red')])
    for i in range(16): person(1000+i*52,285,15,(cue(0,'a small group')+i*.1) if i<3 else cue(0,"That's not")+i*.05,'yellow' if i<3 else 'gray')
    with al(ez(cue(2,'For the authors'))): box(84,215+3*168-6,1752,162,None,TX['red'],5,14); text(1790,215+3*168+92,'perhaps the greatest limit',40,TX['red'],1,an='r')
def s16(b):
    with al(ez(.1)): [box(90+i*450,290,390,170,None,LINE,3,12) for i in range(4)]
    for i,(s,c,w) in enumerate((('show','yellow','show'),('rank','yellow','rank'),('judge','purple','train a judge'),('practice','blue','practice'))):
        t=cue(0,w); bx(90+i*450,290,390,170,s,c,56,None,t); i and arrow((90+i*450-54,375),(90+i*450-8,375),t-.2)
    label(960,620,'with this human feedback',cue(0,'With this'),'green',56); label(960,700,'a small model was preferred over one 100 times larger',cue(0,'people preferred'),sz=50); label(960,850,'arxiv.org/abs/2203.02155',cue(0,'larger')+.3,TEAL,40)
