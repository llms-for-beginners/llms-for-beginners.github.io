import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
CH=['1 Long thinking','2 Preparation','3 The problem','3 CISPO','4 Tasks','5 Longer thinking','6 Results']   # orange = lightning attention and CISPO (M1), blue = full attention, gray = GRPO, purple = DAPO
kit.SEC={0:'#DDE1E8',1:TX['yellow'],2:TX['red'],3:TX['orange'],4:TX['green'],5:TX['purple'],6:TX['blue']}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Long thinking gets expensive'),'s02':(0,'Section 1','Every word looks back'),'s03':(0,'Section 1','Lightning attention'),'s04':(0,'Section 1','A mix of both'),'s05':(0,'Section 1','A quarter of the computing'),'s07':(1,'Section 2','Read, then imitate'),'s08':(2,'Section 3.1','GRPO did not work well'),'s09':(2,'Section 3.1','Words like a fork'),'s10':(2,'Section 3.1','Thrown out by the limit'),'s11':(3,'Section 3.1','CISPO: limit, don’t drop'),'s12':(3,'Section 3.1','Two words, two methods'),'s13':(3,'Section 3.1','Why a higher limit is not enough'),'s14':(3,'Section 3.1','Half the steps'),
's15':(4,'Section 4','Many kinds of tasks'),'s16':(4,'Section 4.2','A judge that likes it long'),'s17':(3,'Section 3.2','Stop when it repeats'),'s18':(5,'Section 5','Longer, step by step'),'s20':(6,'Section 6','What came out'),'s21':(6,'Section 7','In short')}
FIG={'s05':'Figure 1','s10':'Equations 1, 7','s11':'Equations 5, 7','s12':'Equations 5, 7','s14':'Figure 2','s20':'Table 2'}
def s00(b):
    title_slide(b[0],['MiniMax-M1'],['Scaling Test-Time Compute Efficiently','with Lightning Attention'],'MiniMax','June 2025',[('Paper','arxiv.org/abs/2506.13585'),('Models','github.com/MiniMax-AI/MiniMax-M1')])
    for i in range(8): bx(1450,170+i*66,360,54,'full' if i==7 else 'lightning','blue' if i==7 else 'orange',30,None,-1)
X9=[190+i*195 for i in range(9)]
def s01(b):
    t=cue(0,'before they'); label(90,300,'question',.1,'gray',44,'l'); label(1740,300,'answer',t,'green',44); c=cue(0,'every added')
    for i in range(24):
        h=50+i*13
        with al(ez(cue(0,'write down')+i*.14)): box(300+i*54,700-lerp(50,h,ez(c+i*.05,.7)),42,lerp(50,h,ez(c+i*.05,.7)),P['purple'][1],None,0,6)
    label(930,775,'thinking, word by word',cue(0,'a long line'),'purple',44); label(700,400,'cost of each word',c+.3,'purple',48)
def s02(b):
    y=560; t0=.3; z=cue(0,"That gets expensive")
    for i in range(9):
        t=t0+i*.5; new=t<=kit.G.T<t+.5 or (i==8 and kit.G.T>=t)
        for j in range(i): line([(X9[i],y-40),((X9[i]+X9[j])/2,y-100-(i-j)*24),(X9[j],y-40)],P['blue'][1] if new else mix(BG,P['blue'][1],.4),4,ez(t+.1,.3))
        with al(ez(t)): dot(X9[i],y,36,P['blue'][1])
    k=cue(0,'Twice as'); q=cue(0,'about four')
    for X,n,m,c,t in ((480,'10 words','45 looks','blue',k),(1400,'20 words','190 looks','red',q)): label(X,725,n,t,INK,48,w=600); label(X,800,m,t+.3,c,60,w=600)
    arrow((760,745),(1120,745),q-.2,MUT,6); pulse([(X9[8],745),(X9[0],745)] if 0 else [(X9[8],520),((X9[8]+X9[0])/2,268),(X9[0],520)],t0+4.8,k,TX['yellow'],16); pulse([(X9[8],520),((X9[8]+X9[0])/2,268),(X9[0],520)],z,z+1.6,TX['yellow'],16)
def s03(b):
    n=cue(0,'It keeps'); e=cue(0,"It doesn't"); z=cue(0,"But a summary")
    for i in range(9):
        with al(ez(.1)): dot(X9[i],790,36,P['orange'][1])
        line([(X9[i],745),(X9[i],600)],P['orange'][1],6,ez(n+.4+i*.35),True)
    f=1-ez(n-.2)
    if f>0:
        with al(f*.8):
            for j in range(8): line([(X9[8],750),((X9[8]+X9[j])/2,690-(8-j)*24),(X9[j],750)],P['blue'][1],4,ez(.4))
        line([(860,690),(1100,500)],P['red'][1],12,ez(e+.2)); line([(860,500),(1100,690)],P['red'][1],12,ez(e+.4))
    notebook(790,235,340,340,n,'orange',5); label(1150,390,'running summary',cue(0,'a running')+.1,'orange',50,'l'); label(750,390,'?',z,'yellow',110,'r'); label(960,895,'every word costs about the same',cue(0,'So each'),'green',48)
def s04(b):
    a=cue(1,"It's built"); f=cue(1,"there's always"); s=cue(1,'After seven'); z=cue(1,'How much')
    for i in range(16):
        full=i%8==7; k=P['blue' if full else 'orange']; x=100+i*108; t=.2+i*.1 if not full else cue(0,'some full')+(i//8)*.3
        with al(ez(t)): box(x,300,92,330,k[0],k[1],4,10)
        if full: label(x+46,480,'full',t,'blue',36,w=92)
    pulse([(60,465),(1870,465)],a+.4,a+3.6,TX['yellow'],20); pulse([(60,465),(1870,465)],z,z+2.6,TX['yellow'],20)
    for g in (0,1): x=100+g*864; line([(x,665),(x,685),(x+740,685),(x+740,665)],P['orange'][1],6,ez(s+g*.3))
    label(470,750,'7 × lightning',s+.3,'orange',50,w=700); label(1334,750,'7 × lightning',s+.6,'orange',50,w=700)
    for g in (0,1):
        with al(ez(f+g*.3)): box(100+(7+g*8)*108-8,292,108,346,None,TX['blue'],6,14)
def s05(b):
    z=cue(0,"But the model"); d=cue(0,'So now')
    hbars([('MiniMax-M1',25,'orange',.1,'about 25%'),('DeepSeek-R1',100,'blue',cue(0,'that DeepSeek'),'100%')],y=270,x=520,W=1000,h=130,gap=190,size=48,vsize=54,mx=100); label(960,740,'long thinking: affordable',d+.2,'green',60); label(960,840,'but can the model do it?',z,'yellow',52); note('Computing for a text of 100,000 tokens (words or pieces of words), calculated in theory.')
def s07(b):
    for i,(s,c,w) in enumerate((('science','blue','science'),('code','green','code,'),('books','yellow','and books'))): bx(90+i*260,280,235,150,s,c,46,None,cue(0,w)-.1)
    m=cue(0,'it reads'); arrow((875,355),(1085,355),m+.2); bx(1105,265,360,180,'model','orange',54,None,.1); label(980,320,'read',m+.2,INK,40)
    t=cue(0,'Then it sees')
    for i in range(3): page(150+i*230,560,190,250,t+i*.2,'purple',9,i+5)
    label(465,875,'long, careful thinking',t+.4,'purple',48,w=800); path([(830,685),(1285,685),(1285,460)],t+.7,P['purple'][1],9); label(1060,660,'imitate',t+.9,'purple',40)
    z=cue(0,'But copying'); bx(1530,265,300,180,'practice','green',50,None,z+.4); arrow((1475,355),(1520,355),z+.3)
def s08(b):
    p=cue(0,'the model didn'); z=cue(0,'What went'); g=cue(0,'A known')
    F=chart(230,780,1230,270,'practice →','length of thinking',.1); curve([F(i/30,.2+.72*(i/30)) for i in range(31)],P['green'][1],cue(0,'and good'),1.6,7,[16,14]); curve([F(i/30,.2+.05*math.sin(i*.6)) for i in range(31)],P['gray'][1],p,1.8,10); label(1260,F(0,.92)[1]+12,'hoped for',cue(0,'and good')+1.2,'green',46,'l'); label(1260,F(0,.2)[1]+12,'with GRPO',g+.3,'gray',46,'l'); label(1540,560,'why?',z,'red',90,w=500); note('A sketch, not a figure from the paper.')
def s09(b):
    r=cue(0,'They are like'); t=cue(0,'A new line'); h=cue(0,'hardly ever'); z=cue(0,"Practice can change")
    line([(90,560),(760,560)],P['gray'][1],16,ez(.1,.8)); path([(760,560),(1000,400),(1780,400)],r,P['gray'][1],12); path([(760,560),(1000,720),(1780,720)],r+.5,P['orange'][1],14)
    for i,w in enumerate(('However','Wait','Recheck')): bx(90+i*230,260,215,110,w,'orange',44,None,cue(0,w))
    arrow((760,375),(760,530),cue(0,'recheck')+.5,TX['orange'],6); label(1400,360,'go on as before',r+.3,'gray',44); label(1400,800,'a new line of thought',t+.2,'orange',50)
    pulse([(90,560),(760,560),(1000,720),(1780,720)],t,t+2.4,TX['yellow'],20); label(420,690,'hardly ever used',h,'red',50); pulse([(90,560),(760,560),(1000,400),(1780,400)],z,z+2.4,TX['yellow'],20)
MX,MW,MK=420,1200,500   # the meter: left edge, width, pixels for one unit
def bar_(y,v,c,t=-1,h=110,lim=True):
    with al(ez(t)): box(MX,y,MW,h,P['gray'][0],LINE,2,8); box(MX,y,max(0,v)*MK,h,P[c][1],None,0,8)
def limit(y0,y1,x=1.2,t=-1,c='red',dash=None):
    with al(ez(t)): line([(MX+x*MK,y0),(MX+x*MK,y1)],BG,16); line([(MX+x*MK,y0),(MX+x*MK,y1)],TX[c],8,1,False,dash)
WD=('However','Wait','Recheck')
def s10(b):
    t=cue(0,'quickly becomes'); q=ez(t,2.2); l=cue(0,'But GRPO'); n=cue(1,'it no longer'); r=cue(1,'So these rare'); th=cue(1,'are thrown'); z=cue(1,"The limit needs")
    label(90,365,'“wait”',.1,'orange',56,'l'); label(MX,265,'how likely it is now, compared with before',.4,'gray',40,'l'); bar_(290,1+q,'gray' if kit.G.T>n else 'orange',.1); limit(290,420,1.2,l+.4); pulse([(MX+20,345),(MX+2*MK,345)],l+1.6,l+4,TX['yellow'],16); label(MX+1.2*MK,475,'limit',l+.6,'red',46,w=300)
    label(960,600,'past the limit: counts zero',n,'red',56)
    for i,w in enumerate(WD): bx(330+i*430,690,390,120,w,'orange',46,None,.1); pulse([(330+i*430,675),(720+i*430,675)],r+i*.2,r+1.2+i*.2,TX['yellow'],13); strike(330+i*430,690,390,120,th+i*.25)
    pulse([(MX+1.2*MK,290),(MX+1.2*MK,420)],z,z+1.6,TX['yellow'],16)
def s11(b):
    g=cue(0,'GRPO drops'); k=cue(0,'CISPO keeps'); o=cue(0,'and only'); z=cue(0,'What does'); label(90,365,'“wait”',-1,'orange',56,'l'); label(MX,265,'how likely it is now, compared with before',-1,'gray',40,'l'); bar_(290,2,'orange'); c0=.8; label(MX,520,'how strongly it counts',c0,'gray',40,'l')
    label(90,620,'GRPO',c0+.3,'gray',56,'l'); bar_(545,0,'gray',c0+.3); label(MX+40,618,'zero',g+.2,'red',50,'l')
    label(90,795,'CISPO',c0,'orange',56,'l'); bar_(720,1.2*ez(o,1),'orange',c0); label(MX+1.2*MK+30,793,'as much as the limit',o+.7,'green',46,'l',540)
    v=cue(0,"Here's the same"); pulse([(MX+1.2*MK,345),(MX+2*MK,345)],v,g-.2,TX['red'],18); limit(290,420); label(MX+1.2*MK,465,'limit',-1,'red',46,w=300); limit(490,860,1.2,k+.2,'red',[14,14]); pulse([(MX+20,775),(MX+1.2*MK,775)],z,z+1.8,TX['yellow'],18)
def s12(b):
    a=cue(0,'The first one'); s=cue(0,'It counts'); t=cue(1,'The second'); g=cue(1,'it counts zero'); c=cue(1,'it counts as'); z=cue(1,'But why'); k=cue(1,'So it can')
    label(MX,240,'how likely it is now, compared with before',-1,'gray',40,'l')
    label(90,335,'word 1',.2,'blue',50,'l'); bar_(265,1.1*ez(a,.8),'blue',.2,105); label(1655,335,'1.1',a+.4,'blue',50,'l'); label(90,470,'word 2',.5,'orange',50,'l'); bar_(400,2*ez(t,1) if kit.G.T>b[1]-.1 else 0,'orange',.5,105); label(1655,470,'2',t+.6,'orange',50,'l')
    limit(255,520); label(MX+1.2*MK+24,556,'limit: 1.2',-1,'red',38,'l')
    for i,(n,cc) in enumerate((('GRPO','gray'),('CISPO','orange'))):
        y=600+i*150; label(90,y+82,n,s-.6+i*.2,cc,52,'l'); bx(MX,y,570,125,'word 1 counts 1.1','blue',44,None,s+i*.3); bx(MX+630,y,570,125,'word 2 counts '+('0','1.2')[i],('red','green')[i],44,None,(g,c)[i])
    pulse([(MX+1.2*MK,255),(MX+1.2*MK,520)],z,z+1.6,TX['yellow'],16); pulse([(MX+630,812),(MX+1200,812)],k,k+1.8,TX['green'],18); note('The numbers are only an example.')
def s13(b):
    k=440; x0=420; r=cue(0,'does that'); t=cue(0,'many times'); m=cue(0,'So a word'); z=cue(0,'How do'); W=[(m-t+.6)/16]; n=min(16,int(max(0,(kit.G.T-t)/W[0]))); kit.G.log.append(n); v=1+n*.08
    label(90,365,'“wait”',-1,'orange',56,'l'); label(MX,265,'how likely it is now, compared with before',-1,'gray',40,'l'); bar_(290,v,'orange'); limit(290,420); label(MX+1.2*MK+16,475,'limit in GRPO',-1,'red',42,'r',420)
    limit(290,420,1.6,r,'purple'); label(MX+1.6*MK-16,475,'in DAPO: higher',r+.2,'purple',42,'l',420)
    q=cue(0,'The model learns'); label(960,640,'learning 16 times from the same answers',q,'orange',60)
    for i in range(16):
        with al(ez(q+.2)): box(500+i*58,690,46,46,P['orange'][1] if i<n else P['gray'][0],P['gray'][1],2,6)
    label(960,850,'past both limits',m+.4,'red',56); pulse([(500,770),(1420,770)],z,z+2,TX['yellow'],16); note('A sketch.')
FX=[383,413,443,458,466,473,488,503,519,533,548,564,579,594,609,624,639,654,669,684,699,714,729]; GX=[383,398]+FX[1:4]+FX[5:]; GX=[383,398,413,428,443,458,473,488,503,519,533,548,564,579,594,609,624,639,654,669,684,699,714,729]
F2=dict(CISPO=(FX,[443,300,286,270,262,248,235,226,233,228,214,221,212,187,191,170,196,188,187,189,195,178,209]),DAPO=(GX,[444,401,358,321,322,313,290,287,300,285,273,269,272,264,256,235,273,253,280,259,241,252,247,237]),GRPO=(GX,[444,385,346,349,321,326,311,319,324,320,313,309,312,300,313,310,304,302,309,300,313,313,302,304]))   # points read off Figure 2, in its pixels
def s14(b):
    F=chart(230,780,1300,260,'training steps','score on math problems, in %',.1,[('',0)],None); H=cue(0,'And it gets')
    for n,c,t in (('GRPO','gray',.8),('DAPO','purple',cue(0,'with math')),('CISPO','orange',cue(0,'CISPO'))):
        Q=[((x-383)/.235/1500,(453-y)/6.35/47) for x,y in zip(*F2[n])]; series(F,Q,c,t,1.8,False,None,8); label(1330,F(*Q[-1])[1]+dict(CISPO=-2,DAPO=26,GRPO=16)[n],n,t+1.2,c,50,'l')
    [label(F(0,v/47)[0]-16,F(0,v/47)[1]+10,str(v),1.6+v*.02,'gray',30,'r') for v in (0,20,40)]; [label(F(v/1500,0)[0],822,f'{v:,}',2.8+v/1000,'gray',30) for v in (500,1000,1500)]; pulse([F(0,.36),F(1,.5)],2.9,cue(0,'with math'),TX['gray'],14)
    y=(453-235)/6.35/47; xa,xb=(488-383)/.235/1500,(609-383)/.235/1500; g=TX['green']
    path([F(xb,y),F(xa,y)],H,g,6,False); line([F(xa,y),F(xa,0)],g,5,ez(H+.7),False,[14,10]); line([F(xb,y),F(xb,0)],g,5,ez(H+.3),False,[14,10]); label(F((xa+xb)/2,0)[0],720,'half the steps',cue(0,'in half'),'green',46,w=400)
    for u in (xa,xb):
        with al(ez(H+.2)): dot(*F(u,y),13,g)
    z=cue(0,"But the practice"); pulse([F(xb,y),F(xa,y)],z,z+2,TX['yellow'],18)
    note('Points read off Figure 2: Qwen2.5-32B on the math contest AIME 2024.')
def s15(b):
    K=[('math','blue','It gets'),('logic puzzles','purple','logic'),('programming','orange','programming'),('real bugs','red','real bugs')]
    for i,(s,c,w) in enumerate(K): bx(90+i*445,260,405,170,s,c,48,None,cue(0,w)-.1 if i else .1)
    a=cue(0,'A program'); bx(90,480,1740,110,'a program checks','green',50,None,a); t=cue(1,'open questions'); j=cue(1,'So a second'); z=cue(1,"But this")
    bx(90,690,840,150,'open questions, like writing','yellow',44,None,t); person(1330,755,42,j,'gray'); label(1440,775,'a second model judges',j+.2,'gray',42,'l',380); arrow((945,765),(1235,765),j-.1); 
    with until(j): label(1330,790,'?',cue(1,"There's no"),'yellow',130)
    pulse([(945,765),(1235,765)],z,z+1.6,TX['yellow'],18)
def s16(b):
    l=cue(0,'It liked'); s=cue(0,'even when'); w=cue(0,'So the authors'); c=cue(0,'and corrected'); z=cue(1,'So how long')
    person(960,400,70,.1,'gray','the judge'); page(1380,240,230,420,l,'gray',11,3); page(260,420,230,190,s,'green',4,2); label(1495,715,'long',l+.2,'gray',46); label(375,665,'short, but better',s+.3,'green',46,w=440)
    path([(1090,420),(1350,420)],l+.3,P['red'][1],12); label(1220,390,'liked it',l+.6,'red',42,w=250)
    pulse([(1030,742),(1630,742)],b[1]-.6,b[1]+1.2,TX['green'],14); bx(330,760,600,120,'watch the judge','blue',48,None,w+.3); arrow((945,820),(1015,820),c-.1); bx(1030,760,600,120,'correct the judge','green',48,None,c+.2); pulse([(1380,235),(1610,235),(1610,665),(1380,665),(1380,235)],z,z+2.2,TX['yellow'],16)
def s17(b):
    W=['and','so','on','and','so','on','and','so','on','and','so','on']; r=cue(0,'repeated'); x=cue(0,"it's extremely"); st=cue(1,'the answer is'); q=cue(1,'So what')
    for i,w in enumerate(W):
        X,Y=90+(i%6)*295,250+(i//6)*170; hot=i>=3 and kit.G.T>r; bx(X,Y,265,135,w,'red' if hot else 'gray',50,None,.1+i*.36)
        if i>=3 and kit.G.T>x:
            with al(ez(x+(i-3)*.05)): box(X+20,Y+112,225*.99,12,P['yellow'][1],None,0,5)
    pulse([(980,410),(1830,410)],x+1.6,x+3.6,TX['yellow'],14)
    label(960,665,'how sure the model is',x+.4,'yellow',44)
    bx(330,730,1260,125,'sure for too long: stop','green',54,None,st); pulse([(330,875),(1590,875)],q,q+2,TX['purple'],16); note('In the paper: stop after 3,000 words in a row, each above 99%. The words here are an example.')
def s18(b):
    V=[40,48,56,64,72,80]; g=cue(0,'grows'); e=cue(0,'twice as long'); d=(e-g)/5
    for i,v in enumerate(V):
        t=.1 if i==0 else g+i*d; h=v*5.6
        with al(ez(t)): box(170+i*275,790-h*ez(t,.6),230,h*ez(t,.6),P['purple'][1],None,0,8)
        label(285+i*275,765-h,'%d,000'%v,t+.2,'purple',44)
    label(170,250,'allowed length, in tokens',.4,'gray',40,'l'); label(960,875,'next step: only when the training is ready',cue(0,'The next step'),'green',48); z=cue(0,"And the effort"); pulse([(170,815),(1775,815)],z,z+1.8,TX['yellow'],16)
def s20(b):
    s=cue(0,'it beats'); c=cue(0,'But here'); l=cue(0,"It's also"); p=cue(0,'The paper ranks')
    hbars([('MiniMax-M1',56.0,'orange',.3,'56%'),('DeepSeek-R1',49.2,'gray',s,'49%'),('its May 2025 update',57.6,'gray',s+.6,'58%'),('Qwen3',34.4,'gray',s+1.2,'34%'),('best closed model',72.5,'blue',c+.3,'73%')],y=270,x=560,W=1000,h=84,gap=112,size=42,vsize=46,mx=72.5); label(560,240,'real software bugs fixed',.1,'gray',42,'l')
    label(1830,240,'long texts: also strong',l+.3,'orange',38,'r',500); pulse([(545,255),(545,705)],p,p+2.2,TX['yellow'],16); pulse([(570,875),(1560,875)],c+1.6,c+3.6,TX['yellow'],14)
    note('Test: SWE-bench Verified. Closed: Claude 4 Opus. The practice of M1 took three weeks on 512 graphics cards, about $535,000 in rent.')
def s21(b):
    r=cue(0,'And in practice'); j=cue(0,'Just limit'); bx(90,215,840,130,'cheap attention','orange',56,None,.1); notebook(410,385,210,210,.4,'orange',6); label(510,680,'long thinking stays affordable',cue(0,'makes long'),'green',44,w=840)
    bx(990,215,840,130,'CISPO','orange',56,None,r)
    with al(ez(r+.2)): box(1090,440,640,90,P['gray'][0],LINE,2,8)
    v=lerp(1,.6,ez(j,.9)); box(1090,440,520*v*ez(r+.3,.8),90,P['orange'][1],None,0,8)
    with al(ez(r+.2)): line([(1402,410),(1402,560)],BG,16); line([(1402,410),(1402,560)],TX['red'],8)
    label(1410,680,'keep rare words, but limit them',j,'green',44,w=840); label(960,840,'arxiv.org/abs/2506.13585',j+1,TEAL,44)
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s05': [(177, 870, 1515, 0, 0, 10.1)], 's10': [(90, 832, 1530, 0, 0, 9.9)], 's15': [(980, 260, 405, 170, 0, 6.8)]}
moves(globals(),MOVE)
