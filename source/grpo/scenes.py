import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
CH=['1 Introduction','2 Math text','4 Practice','4.1 The math','4.2 Results','5 Findings','6 Limits']   # as in Figure 4: yellow = trained models, blue = frozen models; purple = points, green = good, red = bad
kit.SEC={0:'#DDE1E8',1:TX['green'],2:TX['yellow'],3:TX['purple'],4:TX['orange'],5:TX['blue'],6:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Like a student'),'s02':(1,'Section 2.1','Finding math on the web'),'s03':(1,'Section 2.1','Four rounds'),'s04':(5,'Section 5.1','Code first'),'s05':(2,'Sections 3, 4','Practice'),'s06':(2,'Section 4.1','PPO needs an extra model'),'s07':(2,'Section 4.1','GRPO: ask the group'),'s08':(3,'Section 4.1','Two of four are right'),'s09':(3,'Section 4.1','One of four is right'),'s10':(3,'Section 4.1','All four are right'),'s11':(3,'Section 4.1','The rest stays'),'s12':(4,'Section 4.2','Sixty-four answers'),
's13':(5,'Section 5.2','Points for every step'),'s14':(4,'Section 4.2','Results'),'s15':(5,'Section 5.2','Three questions'),'s16':(5,'Section 5.2','Why does it work?'),'s17':(6,'Sections 5.2, 6','What stays open'),'s18':(6,'Section 6','In short')}
FIG={'s02':'Figure 2','s03':'Figure 2','s04':'Table 6','s06':'Figure 4','s07':'Figure 4','s13':'Figure 5, also Section 4.1','s14':'Table 5','s15':'Table 10','s16':'Figure 7'}
def group(vals,x,y,t,g=230,labs=None,tl=None,sz=54,w=150,h=170):
    for i,v in enumerate(vals):
        c='green' if v>sum(vals)/len(vals) else ('red' if v<sum(vals)/len(vals) else 'gray')
        page(x+i*g,y,w,h,t+i*.15,c,4,i)
        if labs: label(x+i*g+w/2,y+h+62,labs[i],(tl if tl is not None else t)+i*.15,c,sz,w=g)
def s00(b):
    title_slide(b[0],['DeepSeekMath'],['Pushing the Limits of Mathematical','Reasoning in Open Language Models'],'Shao, Wang, Zhu, Xu, Song, and others','DeepSeek-AI  ·  February 2024',[('Paper','arxiv.org/abs/2402.03300'),('Code','github.com/deepseek-ai/DeepSeek-Math')])
    group([1,0,0,1],1290,520,-1,130,w=100,h=120)
def s01(b):
    r,w,p,g=cue(0,'First'),cue(0,'Then it'),cue(0,'And then'),cue(0,'gets points'); person(200,520,75,.1,'yellow','the model')
    for i,(x,l,c,t) in enumerate(((440,'read','green',r),(910,'worked solutions','blue',w),(1380,'practice','yellow',p))):
        with al(ez(t)): box(x,240,430,520,NEU,P[c][1],3,18); text(x+215,310,l,44,TX[c],1,an='c')
        if i: arrow((x-36,500),(x-4,500),t)
    pile(520,440,180,220,5,r+.3,.25,'green'); page(1025,400,200,270,w+.3,'blue',6)
    page(1470,420,170,230,p+.3,'gray',5,3)
    for i in range(3): label(1735,470+i*90,'+1',g+i*.25,'purple',50)
    with al(ez(cue(1,'is the new'))): box(1370,230,450,540,None,TX['yellow'],6,22); text(1595,825,'the new part: GRPO',42,TX['yellow'],1,an='c')
    label(655,825,'where from?',cue(1,"The first"),'green',46)
def s02(b):
    for i in range(60):
        m=i in (7,18,23,34,41,52); t=.1+(i%12)*.03
        page(900+(i%12)*76,250+(i//12)*108,60,84,t,'green' if m and kit.G.T>cue(1,'searches the web')+(i%7)*.2 else 'gray',3,i)
    [page(110+i*70,300,110,140,cue(0,'a small, good')+i*.12,'green',3,i) for i in range(4)]; label(280,510,'small collection',cue(0,'a small, good'),'green',42)
    arrow((280,535),(280,615),cue(1,'A simple program')-.2); bx(110,635,360,140,'simple program','purple',42,None,cue(1,'A simple program')); path([(485,705),(860,705)],cue(1,'searches the web'),P['purple'][1],10); label(1350,815,'billions of pages',cue(0,'billions'),'gray',42)
    label(960,890,'many are still missing',cue(1,'the first search'),'red',46)
def s03(b):
    N=[('examples','green'),('simple program','purple'),('math pages','blue'),('websites with many hits','yellow')]; X=[(110,250),(1010,250),(1010,540),(110,540)]; w,a,g=cue(0,'They look'),cue(0,'they add'),cue(0,'search again'); T_=(.1,.3,.5,w+.2)
    for i,(n,c) in enumerate(N): bx(X[i][0],X[i][1],600 if i==3 else 520,150,n,c,46,None,T_[i])
    for i,p in enumerate(([(645,325),(995,325)],[(1270,415),(1270,525)],[(995,615),(725,615)],[(370,525),(370,415)])): path(p,(.4,.6,w+.4,a+.2)[i],P['gray'][1],8)
    k=min(3,int(max(0,(kit.G.T-b[1])/.7))) if kit.G.T>b[1] else 0
    with al(ez(g)): text(820,495,'round %d of 4'%(k+1),50,INK,1,an='c')
    kit.G.log.append(k)
    for i in range(3): pulse([(645,325),(1270,325),(1270,615),(370,615),(370,325)],g+.2+i*.7,g+2.4+i*.7,TX['yellow'],15)
    label(560,800,'35 million pages',cue(1,'millions of'),'green',56,w=900); label(1330,800,'almost nothing new',cue(1,'almost nothing'),'gray',46,w=700); label(960,890,'can it solve a problem?',cue(1,"But reading"),'yellow',48)
def s04(b):
    h,o=cue(0,'to learn computer'),cue(0,'than a model')
    for i,(a,c,v,t,cc) in enumerate((('computer code','blue',15.3,h,'blue'),('ordinary text','gray',14.4,o,'gray'))):
        y=250+i*220; bx(90,y,440,150,a,c,46,None,(.1,.3)[i]); q=cue(0,'better at math') if i==0 else o+.4; arrow((545,y+75),(645,y+75),t); bx(665,y,330,150,'math','green',46,None,t+.2); arrow((1010,y+75),(1110,y+75),q)
        with al(ez(q+.2)): box(1130,y+25,v*32*ez(q+.2),100,P[cc][1],None,0,8); text(1130+v*32+20,y+98,'%s%%'%v,52,TX[cc],1)
    label(1400,690,'competition problems solved',cue(0,'Later'),'gray',38,w=760)
    c=cue(1,'reads code'); 
    for i,(l,k) in enumerate((('code','blue'),('math','green'),('practice','yellow'))): bx(200+i*420,760,320,110,l,k,46,None,(c,cue(1,'and then math'),cue(1,"Another lesson"))[i]); i and arrow((200+i*420-90,815),(200+i*420-12,815),(0,cue(1,'and then math'),cue(1,"Another lesson"))[i]-.1)
    note('Test with a small model of 1.3 billion weights (MATH). The difference is small here, and larger on other tests.')
def s05(b):
    bx(90,260,520,150,'worked solutions','blue',46,'step by step',cue(0,'worked')-.2); bx(745,240,430,190,'model','yellow',56,None,.1); arrow((625,335),(725,335),cue(0,'step by step'))
    t=cue(0,'It solves'); j=cue(0,'the judge'); g=cue(0,'gives points'); path([(960,445),(960,580)],t,P['yellow'][1],8); page(890,600,140,180,t+.4,'gray',5,3); arrow((1045,690),(1245,690),j-.2); bx(1265,600,380,180,'judge','blue',56,None,j)
    path([(1455,585),(1455,335),(1190,335)],g,P['purple'][1],10); label(1600,455,'points',g,'purple',46)
    e,h,q,x=cue(1,'are easy'),cue(1,'are hard'),cue(1,'good or bad'),cue(1,'what to expect')
    label(320,560,'easy problem',e,'green',44); label(320,650,'hard problem',h,'red',44); label(1645,530,'good or bad?',q,'yellow',44,w=440); label(960,880,'what should we expect?',x,'yellow',50)
def s06(b):
    e,gu,m=cue(0,'an extra model'),cue(0,'it guesses'),cue(0,'If the answer'); l,c=cue(1,'as large'),cue(1,'That takes'); en,h,z=cue(2,'at the very end'),cue(2,"it's hard"),cue(2,"It would be")
    bx(90,360,320,170,'model','yellow',52,'learns',.1); arrow((425,445),(500,445),.4); page(520,355,140,180,.4,'gray',5,3); bx(830,240,400,140,'judge','blue',48,'frozen',.3); arrow((675,410),(815,315),.4)
    bx(830,500,400,170,'extra model','yellow',48,'learns',e); arrow((675,480),(815,580),e); label(1530,325,'real points',m,'purple',44); label(1530,600,'expected points',gu,'yellow',44); label(1530,465,'better than expected?',cue(0,'it was better'),'green',46,w=640)
    with al(ez(l)): box(82,352,336,186,None,TX['red'],6,18); box(822,492,416,186,None,TX['red'],6,18)
    label(290,620,'about the same size',l+.2,'red',40,w=420); label(1030,745,'memory + computing',c,'red',46,w=700); label(420,810,'points only at the end',en,'red',46,w=700); label(1530,745,'hard to guess',h,'red',46,w=600); label(960,885,'could we do without it?',z,'yellow',50)
    pulse([(300,905),(1620,905)],b[2]+6.0,b[2]+8.0,TX['yellow'],12)
def s07(b):
    V=[.9,.3,.6,.15,.75,.5]; m=sum(V)/6; t,g=cue(0,'many times'),cue(0,'every answer'); a,ab,be,z=cue(1,'The average'),cue(1,'Above it'),cue(1,'Below it'),cue(1,'How does')
    bx(90,400,320,170,'model','yellow',52,'learns',.1); q=cue(0,'Instead')
    with until(q+.3): bx(620,400,420,170,'extra model','yellow',48,'learns',-1); strike(620,400,420,170,cue(0,'GRPO does')+.2)
    path([(250,585),(250,715),(540,715)],q,P['yellow'][1],8)
    for i,v in enumerate(V):
        x=560+i*180; page(x,640,110,130,t+i*.15,'gray',4,i); up=v>m; c=('green' if up else 'red') if G.T>(ab if up else be) else 'purple'; k=ez(g+i*.12)
        with al(k): box(x+15,600-v*320*k,80,v*320*k,P[c][1],None,0,8)
    ez(ab,.3); ez(be,.3); y=600-m*320; line([(540,y),(1600,y)],TX['yellow'],6,ez(a,1)); label(1720,y+12,'average',a+.3,'yellow',42,w=230)
    label(1720,y-110,'better',ab,'green',46,w=230); label(1720,y+130,'worse',be,'red',46,w=230); label(960,870,'and with just four answers?',z,'yellow',48)
G_X=[700,980,1260,1540]; Z=645; SC=115
def four(V,t0,sub,div,push,names=True):
    "four answers with their points; at `sub` the average is taken away, at `div` the rest is divided by the spread"
    n=len(V); m=sum(V)/n; sd=(sum((v-m)**2 for v in V)/n)**.5; q=ez(sub,1.2); r=ez(div,1.2)
    line([(560,Z),(1680,Z)],MUT,4,ez(t0)); label(520,Z+14,'0',t0,'gray',44,'r')
    for i,v in enumerate(V):
        c='green' if v>m else 'red' if v<m else 'gray'; x=G_X[i]; ok=v>0
        page(x-65,215,130,155,t0+i*.15,'green' if ok else 'red',4,i); 
        with al(ez(t0+i*.15+.2)): dot(x+38,215+128,24,P['green' if ok else 'red'][1]); text(x+38,215+140,'✓' if ok else '✗',30,BG,1,an='c')
        with al(ez(push+i*.12)):
            f=v-m*q; f=lerp(f,f/sd if sd else 0,r); h=abs(f)*SC
            if h>1: box(x-60,Z-h if f>0 else Z,120,h,mix(P['purple'][1],P[c][1],q),None,0,8)
            lab=lambda u:('+' if u>0.01 else '−' if u<-.01 else '')+{.5:'½',.25:'¼',.75:'¾'}.get(abs(u),'%g'%round(abs(u),1))
            s_=('%g'%v) if q<.5 else lab(v-m) if r<.5 or not sd else lab((v-m)/sd); text(x,(Z-h-18) if f>=0 else Z+h+50,s_,46,TX[c if q>.5 else 'purple'],1,an='c')
    y=Z-m*SC*(1-q); 
    return m,y
def s08(b):
    r,a,s_,u,d=cue(0,'Say two'),cue(0,'Then the average'),cue(0,'GRPO takes'),cue(0,'the right ones'),cue(0,'the wrong ones'); v,w,sm,z=cue(1,'Then it divides'),cue(1,'how far'),cue(1,'the same scale'),cue(1,"Now say only")
    m,y=four([1,0,0,1],.1,s_+.3,v+.6,r+.5); line([(560,y),(1680,y)],TX['yellow'],6,ez(a,1))
    label(90,300,'points',r+.4,'purple',46,'l'); label(90,415,'average: ½',a+.3,'yellow',50,'l',420); label(90,490,'take it away',s_+.3,INK,42,'l',420)
    label(90,Z-50,'better',u,'green',46,'l'); label(90,Z+90,'worse',d,'red',46,'l')
    label(560,890,'÷ spread (½)',v,'blue',46); label(980,890,'same scale',sm,'blue',46); label(1480,890,'only one right?',z,'yellow',46,w=500); note('The judge in the paper gives finer points. Spread = standard deviation.')
def s09(b):
    a,h,p,w,c,z=cue(0,'the average is low'),cue(0,'stands far'),cue(0,'extra strong'),cue(0,'The wrong'),cue(0,'A rare'),cue(1,"And sometimes")
    m,y=four([1,0,0,0],.1,h,p,.5); line([(560,y),(1680,y)],TX['yellow'],6,ez(a,.8)); label(90,460,'average: ¼',a+.2,'yellow',50,'l',420)
    with al(ez(p+1)): box(G_X[0]-90,Z-268,180,278,None,TX['green'],6,18)
    label(90,Z-60,'strong push',p+.8,'green',46,'l',430); label(90,Z+90,'a little below',w,'red',46,'l',430); label(760,890,'a rare success counts more',c,'green',46,w=800); label(1480,890,'all four right?',z,'yellow',46,w=500); note('The judge in the paper gives finer points.')
def s10(b):
    a,n,l,z=cue(0,'all just average'),cue(0,'No answer'),cue(0,"There's nothing"),cue(1,'So what')
    m,y=four([1,1,1,1],.1,a+.7,99,.4); line([(560,y),(1680,y)],TX['yellow'],6,ez(a,.8)); label(90,300,'points',.4,'purple',46,'l'); label(90,460,'average: 1',a+.2,'yellow',50,'l',420); label(90,Z-60,'no push',n,'gray',50,'l',430)
    label(1120,800,'nothing to learn here',l,'gray',50,w=900); label(960,890,'and what happens with the pushes?',z,'yellow',46,w=1200)
def s11(b):
    for i,(l,d,c,w) in enumerate((('more likely',1,'green','Good answers'),('less likely',-1,'red','bad ones'))):
        x=250+i*340; t=cue(0,w); page(x-75,240,150,170,.1+i*.2,c,4,i*3); line([(x,580 if d>0 else 450),(x,450 if d>0 else 580)],P[c][1],18,ez(t),True); label(x,655,l,t,c,44)
    t=cue(0,'Every step'); k=cue(0,'a frozen'); line([(860,440),(1780,440)],MUT,5,ez(.4)); label(1320,250,'the model',.4,'yellow',44)
    q=ez(cue(0,'Good answers'),2); X=960+300*q+0*ez(t); dot(X,440,34,P['yellow'][1]) if G.T>.4 else None
    for i in range(6):
        with al(ez(t+i*.2)): line([(960+i*60,470),(960+i*60,500)],TX['purple'],7)
    label(1110,560,'small steps',t,'purple',46); bx(860,600,440,150,'frozen copy','blue',46,None,k); lock(1390,680,k+.3); label(1645,680,'don’t drift too far',cue(0,'from drifting'),'blue',40,w=400)
    e=cue(1,'Only the extra'); bx(90,745,420,120,'extra model','gray',44,None,e-.3); strike(90,745,420,120,e+.3); label(960,870,'how large are the groups?',cue(1,'So how'),'yellow',46,w=800)
def s12(b):
    label(520,255,'one question, 64 answers',.1,sz=46); t=cue(0,'gets sixty')
    for i in range(64): page(130+(i%16)*50,300+(i//16)*110,40,82,t+i*.02,'green' if (i*7)%5<2 else 'red',3,i)
    m=cue(0,'many thousands'); label(1450,400,'144,000',m,'yellow',110,w=760); label(1450,490,'questions',m+.3,'yellow',50); label(1450,590,'school problems',cue(0,'school problems'),'blue',44); label(1450,660,'competition problems',cue(0,'to competitions'),'blue',44)
    label(960,840,'how much does it bring?',cue(1,'So how'),'yellow',54); note('Green and red are only examples.')
def s13(b):
    a,t=cue(0,'after every'),cue(1,'In a test')
    for r,(n,c) in enumerate((('at the end','gray'),('after every step','purple'))):
        y=260+r*220; label(90,y+75,n,a-.3 if r else .1,c,42,'l')
        for i in range(4):
            q=.2+i*.25 if r==0 else a-.3
            with al(ez(q)): box(560+i*300,y,230,120,P['gray'][0],LINE,2,12); r or text(675+i*300,y+76,'step %d'%(i+1),42,INK,1,an='c')
            if i<3 and not r: arrow((795+i*300,y+60),(850+i*300,y+60),q+.1)
            if r or i==3:
                with al(ez((a+.2+i*.45) if r else 1.3)): dot(790+i*300,y,30,P['purple'][1]); text(790+i*300,y+15,'★',34,BG,1,an='c')
    label(960,740,'even better',cue(1,'worked even'),'green',50); label(960,850,'what else?',cue(1,'What else'),'yellow',48); note('Figure 5: tests with 1.3 billion weights.')
def s14(b):
    for i,(n,a,z,t) in enumerate((('school problems',82.9,88.2,cue(0,'more school')),('competition problems',46.8,51.7,cue(0,'hard competition')))):
        x=110+i*900; label(x+350,250,n,.1+i*.2,sz=46); line([(x+110,740),(x+590,740)],MUT,4,ez(.1))
        for k,(v,c,l,q) in enumerate(((a,'gray','before',.4+i*.3),(z,'yellow','after',t))):
            h=v*4.4*ez(q,.8)
            with al(ez(q)): box(x+130+k*240,740-h,180,h,P[c][1],None,0,10); text(x+220+k*240,740-v*4.4-18,'%.0f%%'%v,50,TX[c],1,an='c')
            label(x+220+k*240,792,l,q,c,42)
    label(620,880,'better on other tests, too',cue(1,'It even'),'green',48,w=900); label(1440,880,'what did they learn?',cue(1,'What did'),'yellow',48,w=700); note('GSM8K and MATH, with 7 billion weights.')
def s15(b):
    w=(cue(0,'Where do'),cue(0,'Who gives'),cue(0,'how strong')); f,o,z=cue(1,'Fresh answers'),cue(1,'than old ones'),cue(1,"There's still")
    for i,(q,c) in enumerate((('Where do the answers come from?','yellow'),('Who gives the points?','blue'),('How strong is the push?','purple'))):
        y=225+i*125
        with al(ez(.1+i*.2)): box(90,y,1740,105,NEU,LINE,2,10)
        with al(ez(w[i])): box(90,y,12,105,P[c][1],None,0,4); text(150,y+68,q,46,TX[c],1)
    with al(ez(cue(1,'the first question'))): box(82,217,1756,121,None,TX['yellow'],6,14)
    for i in range(3): page(1330+i*90,232,60,86,w[0]+.3+i*.1,'gray',3,i)
    person(1410,398,24,w[1]+.3,'blue'); arrow((1360,560),(1560,560),w[2]+.3,TX['purple'],14)
    bx(180,640,600,140,'fresh answers','green',54,None,f); label(890,730,'>',o,'green',70); bx(1000,640,600,140,'old answers','gray',54,None,o); label(960,880,'does the model get smarter?',z,'yellow',50)
FIG7=json.load(open('fig7.json'))
def s16(b):
    F=chart(260,800,1130,270,'','solved competition problems',.1,[('1 try',0),('64 tries',1)],[('50%',.2),('90%',1)])
    p=lambda k:[(i/5,(v-40)/50) for i,v in enumerate(FIG7[k])]; m=cue(0,'before and'); a=cue(0,'most common'); c=cue(1,'the right answer'); h=cue(1,'That hardly'); r,n,z=cue(1,'more reliable'),cue(1,'but not more'),cue(1,'What else')
    series(F,p('maj_before'),'gray',m,1.2); series(F,p('maj_after'),'yellow',a,1.4); series(F,p('pass_before'),'gray',c,1.0); series(F,p('pass_after'),'green',h,1.2)
    label(1170,F(0,.42)[1]+20,'the most common answer is right',a,'yellow',38,'l',660); label(1170,F(0,.95)[1]+10,'right at least once',c,'green',38,'l',660)
    label(1490,430,'gray: before the practice',m,'gray',38,w=640); label(1490,690,'more reliable',r,'yellow',50,w=640); label(1490,760,'not more capable',n,'gray',50,w=640); label(1490,865,'what else is open?',z,'yellow',46,w=600); note('Lines traced from Figure 7, right (MATH).')
def s17(b):
    g,j,t=.1,cue(0,'the judge'),cue(0,'fully trust'); f,c=cue(1,'familiar'),cue(1,'The authors')
    label(340,260,'geometry and proofs',g,'yellow',46,w=560); line([(180,640),(500,640),(340,350),(180,640)],P['yellow'][1],10,ez(.3,1.6)); label(340,720,'still weaker',cue(0,'still weaker'),'red',44)
    bx(760,360,400,170,'judge','blue',56,None,j); label(960,260,'not always right',j+.6,'orange',46,w=560); label(960,640,'✓  ✗  ✓',j+1.0,'orange',70); label(960,720,'fully trusted',t,'red',44)
    label(1580,260,'familiar questions',f,'purple',46,w=520); [page(1420+i*115,370,95,160,f+.2+i*.7,'purple',4,2) for i in range(3)]; label(1580,640,'?',c,'purple',90); label(1580,720,'so not more capable?',cue(1,'more capable'),'red',44,w=520)
def s18(b):
    bx(90,300,560,170,'extra model','gray',52,None,.1); strike(90,300,560,170,cue(0,'no extra')); group([.9,.3,.6,.15],760,280,cue(0,'to judge'),220)
    t=cue(0,'It compares'); line([(780,600),(1760,600)],TX['yellow'],6,ez(t)); [(lambda x,d,c: line([(x,600),(x,600-d*110)],P[c][1],18,ez(t+.3),True))(835+i*220,d,c) for i,(d,c) in enumerate(((1,'green'),(-1,'red'),(1,'green'),(-1,'red')))]
    label(1640,585,'average',t,'yellow',36,w=200); label(960,860,'arxiv.org/abs/2402.03300',t+.8,TEAL,40)
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s02': [(110, 905, 1686, 0, 1, 6.7)], 's04': [(90, 470, 440, 150, 0, 8.5)], 's06': [(90, 692, 1688, 0, 0, 9.7), (90, 775, 1688, 0, 1, 6.3)], 's08': [(90, 905, 1515, 0, 1, 2.8)], 's09': [(90, 905, 1515, 0, 0, 9.6)], 's15': [(90, 905, 1740, 0, 1, 7.9)], 's17': [(104, 750, 1056, 0, 0, 7.8)], 's18': [(90, 492, 560, 0, 0, 0.8), (90, 890, 1622, 0, 0, 9.2)]}
moves(globals(),MOVE)
