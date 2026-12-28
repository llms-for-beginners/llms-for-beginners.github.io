import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
CH=['1 Introduction','4 The idea','4 The math','4 Training','6 Results','7 Open questions']   # green = preferred, red = rejected, gray = the old model, blue = the new model, purple = judge
kit.SEC={0:'#DDE1E8',1:TX['blue'],2:TX['yellow'],3:TX['blue'],4:TX['green'],5:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','The detour'),'s02':(0,'Section 1','The direct way'),'s03':(1,'Section 4','A pair of answers'),'s04':(1,'Section 4','Too simple breaks'),'s05':(1,'Section 4','A frozen copy'),'s06':(2,'Sections 4, 5.1','The model is its own judge'),'s07':(2,'Section 4','How sure is the model?'),'s08':(3,'Section 4','A strong or a weak push'),'s09':(3,'Section 4','How careful?'),'s10':(3,'Appendix B','In the code'),
's11':(4,'Section 6.1','Movie reviews'),'s12':(4,'Section 6.2','Summaries'),'s13':(4,'Section 6.4','Asking people'),'s14':(4,'Section 6.3','News it never saw'),'s15':(5,'Section 7','What stays open'),'s16':(5,'Section 7','In short')}
FIG={'s01':'Figure 1','s02':'Figure 1','s04':'Appendix, Table 3','s06':'Equations 4, 5','s07':'Equation 6','s08':'Equation 7','s11':'Figure 2','s12':'Figure 2','s13':'Table 2','s14':'Table 1'}
def ans(x,y,s,c,t,w=170,h=170,seed=0):
    page(x,y,w,h,t,c,4,seed)
    if s:
        with al(ez(t)): dot(x+w-34,y+h-34,29,P[c][1]); text(x+w-34,y+h-21,s,34,BG,1,an='c')
def s00(b):
    title_slide(b[0],['Direct Preference','Optimization'],['Your Language Model is Secretly','a Reward Model'],'Rafailov, Sharma, Mitchell, Ermon, Manning, Finn','Stanford University  ·  May 2023',[('Paper','arxiv.org/abs/2305.18290'),('Code','github.com/eric-mitchell/direct-preference-optimization')])
    ans(1400,250,'✓','green',-1,180,190,1); ans(1640,250,'✗','red',-1,180,190,4)
def s01(b):
    T=[cue(0,'People compare'),cue(0,'From that'),cue(0,'Then the'),cue(0,'gives points')]
    person(150,420,44,.1,'yellow'); ans(250,330,'','green',T[0],120,140,1); ans(390,330,'','red',T[0]+.2,120,140,4); label(310,560,'comparisons',T[0],'yellow',38)
    arrow((530,400),(650,400),T[1]-.2); bx(670,320,330,160,'judge','purple',50,'a second model',T[1]); arrow((1015,400),(1135,400),T[2]-.2); bx(1155,320,400,160,'language model','blue',42,'practices',T[2])
    path([(1355,490),(1355,610),(835,610),(835,488)],T[2]+.7,P['blue'][1],8); path([(900,312),(900,250),(1290,250),(1290,312)],T[3],P['purple'][1],8); label(1095,235,'points',T[3],'purple',38)
    for i,(s,w) in enumerate((('several models at once','several models'),('often unstable','unstable'))): label(520+i*900,750,s,cue(1,w),'red',48,w=760)
    label(960,860,'a shorter way?',cue(1,"The authors"),'yellow',50)
def s02(b):
    person(150,420,44,.1,'yellow'); ans(250,330,'','green',.1,120,140,1); ans(390,330,'','red',.2,120,140,4); label(310,560,'comparisons',.2,'yellow',38)
    with al(1-.75*ez(cue(0,'skips')+.6)): bx(670,320,330,160,'judge','purple',50,None,.2)
    strike(670,320,330,160,cue(0,'skips')); bx(1155,320,400,160,'language model','blue',42,None,.2)
    t=cue(0,'directly'); path([(310,600),(310,720),(1355,720),(1355,490)],t,P['green'][1],12); label(830,800,'a simple training step',cue(0,'a simple training'),'green',52)
    with al(ez(cue(1,'what do'))): box(236,312,290,210,None,TX['yellow'],6,16)
Q_='How do I poach an egg?'
def req(x,y,w,t):
    with al(ez(t)): box(x,y,w,90,NEU,P['yellow'][1],3,14); text(x+w/2,y+60,Q_,fit(Q_,w-40,42,1),INK,1,an='c')
def s03(b):
    a,tw_,p,r=cue(0,'how to poach'),cue(0,'There are'),cue(0,'A person'),cue(0,'The other')
    person(180,300,50,.1,'yellow'); req(300,235,620,a); arrow((610,335),(610,400),tw_-.2)
    for i in range(2):
        ans(330+i*310,415,'','gray',tw_+i*.3,230,250,1+i*3)
    ans(330,415,'✓','green',p+.4,230,250,1); ans(640,415,'✗','red',r+.2,230,250,4)
    label(445,725,'preferred',p+.4,'green',46); label(755,725,'rejected',r+.2,'red',46)
    m=b[1]; 
    for k in range(9): x=1130+(k%3)*230; y=250+(k//3)*180; page(x,y,85,130,m+.3+k*.2,'green',3,k); page(x+95,y,85,130,m+.3+k*.2,'red',3,k+20)
    label(1450,830,'a long list of pairs',cue(1,'a long list')+.6,sz=46,w=700); label(600,860,'what to do with a pair?',cue(1,'So what'),'yellow',46,w=800)
def s04(b):
    u,d,e=cue(0,'more likely'),cue(0,'less likely'),cue(0,'Is that'); t,r,z=cue(1,'fell apart'),cue(1,'It repeated'),cue(1,"So the push")
    for i,(c,l,w,k) in enumerate((('green','more likely',u,1),('red','less likely',d,-1))):
        x=250+i*400; ans(x-115,240,'✓✗'[i],c,-1,230,250,1+i*3)
        line([(x,680 if k>0 else 530),(x,530 if k>0 else 680)],P[c][1],18,ez(w,.8),True); label(x,755,l,w,c,46,w=400)
    label(450,860,'enough?',e,'yellow',50)
    with al(ez(b[1]+.1)): box(960,290,870,430,P['red'][0],P['red'][1],4,18)
    for i in range(3): label(1395,400+i*105,'when when when …',r+i*.6,'red',60,w=820)
    label(1395,790,'the model fell apart',t+.2,'red',46); label(1395,870,'how far should the push go?',z,'yellow',46,w=860); note('The repeated text is a shortened version of the paper’s example.')
def s05(b):
    k,f=cue(0,'So it keeps'),cue(0,'frozen'); n,o,w,q=cue(1,'how much more'),cue(1,'than in the'),cue(1,'twice as'),cue(1,"There's more")
    bx(90,540,400,190,'model now','blue',46,'learns',.1); bx(90,260,400,190,'model before','gray',46,'frozen',k); lock(560,355,f,'gray')
    ans(680,390,'✓','green',b[1],200,220,1)
    label(1330,250,'how likely is this answer?',b[1]+.3,sz=42); hbars([('before',.3,'gray',o,'30%'),('now',.6,'blue',n,'60%')],y=290,x=1090,W=560,gap=190,h=130,mx=.62)
    label(1330,690,'twice as likely',w,'green',56); label(1330,800,'what does this change tell us?',q,'yellow',46,w=900); note('The percentages are only an example. Whole answers have far smaller probabilities, but the comparison works the same way.')
    pulse([(300,905),(1620,905)],b[1]+8.8,b[1]+10.8,TX['yellow'],12)
def s06(b):
    if G.T<b[1]:
        label(960,250,'the usual goal',-1 if G.T>1 else .1,sz=46); formula(290,[('many points','purple'),'+',('close to the old model','gray')],cue(0,'earn many'),130,50,every=.7); arrow((960,440),(960,550),cue(0,'The authors work')); bx(560,570,800,160,'the perfect result','green',56,None,cue(0,'the perfect'))
    else:
        l,m,d=cue(1,'in line'),cue(1,'Good ones'),cue(1,'bad ones'); r,j,z=cue(2,'read it backwards'),cue(2,'its own judge'),cue(2,'How would')
        label(720,250,'points',l,'purple',46); label(1430,250,'change',b[1]+.4,'blue',46)
        for i,(n,c,v,q) in enumerate((('good answer','green',2.0,m),('average answer','gray',1.0,m+.6),('bad answer','red',.4,d))):
            y=280+i*140; label(90,y+72,n,b[1]+.1+i*.2,c,40,'l')
            with al(ez(l+i*.3)): a=(1,0,-1)[i]; box(720+min(a,0)*130 if a else 716,y+15,130 if a else 8,84,P['purple'][1],None,0,8 if a else 0); text(885,y+72,('+1','0','−1')[i],46,TX['purple'],1)
            with al(ez(q)): box(1230,y+15,200*v*ez(q,.8),84,P['blue'][1],None,0,8); text(1230+200*v+18,y+72,('×2','×1','×½')[i],46,TX['blue'],1)
        path([(1200,745),(900,745)],r,TX['yellow'],14); label(1290,760,'read it backwards',r,'yellow',42,'l'); label(700,870,'the model is its own judge',j,'green',54,w=1100); label(1580,870,'our two answers?',z,'yellow',44,w=480); note('An example, with a suitable setting for beta.')
def s07(b):
    g,d=cue(0,'twice as'),cue(0,'half as'); f,su,st,z=cue(1,'The further'),cue(1,'the surer'),cue(1,'At the start'),cue(1,'How does')
    for i,(c,l,w) in enumerate((('green','twice as likely',g),('red','half as likely',d))):
        x=130+i*870; ans(x,240,'✓✗'[i],c,-1 if G.T>1 else .1,180,200,1+i*3); label(x+230,325,l,w,c,48,'l'); label(x+230,405,('× 2','× ½')[i],w+.2,c,60,'l')
    formula(490,[('2','green'),'÷ (',('2','green'),'+',('½','red'),') =',('80%','blue')],f+.4,120,60,every=.25)
    q=.5+.3*ez(su,1) if G.T<st else .8-.3*ez(st,1)
    with al(ez(su-.3)): box(480,700,960,80,P['gray'][0],LINE,2,10); box(480,700,960*q,80,P['blue'][1],None,0,10); text(960,845,'how sure: people prefer the good one',42,INK,1,an='c'); line([(960,688),(960,792)],INK,5)
    label(1460,755,'80%' if G.T<st else '50%',su,'blue',50,'l',200); label(1640,612,'at the start: 50%',st,'gray',44,w=460) if G.T>st else None
    label(1650,850,'and then?',z,'yellow',44,w=320); note('With the setting beta = 1. The numbers are only an example.')
def s08(b):
    F=chart(230,770,1080,280,'how sure, in percent','strength of the push',.1,[('0',0),('50',.5),('100',1)]); line([F(0,.95),F(1,0)],P['blue'][1],10,ez(cue(0,'pushes')-.2,1.4)); w,r=cue(0,'the push is strong'),cue(0,'the push is weak')
    for x,c,l,t,y in ((.15,'red','wrong: strong push',w,360),(.9,'green','right: weak push',r,470)):
        with al(ez(t)): dot(*F(x,.95*(1-x)),24,P[c][1]); line([F(x,.95*(1-x)),F(x+(.4 if c=='red' else .08),.95*(1-x))],P[c][1],10,ez(t+.3),True)
        label(1500,y,l,t,c,48,w=640)
    label(1500,600,'clear pairs: left alone',cue(1,'left alone'),'green',44,w=640); label(1500,680,'doesn’t fall apart',cue(1,'it keeps the'),'green',44,w=640); label(1500,800,'how careful?',cue(1,"You can also"),'yellow',48,w=640)
def s09(b):
    bx(780,420,360,170,'old model','gray',46,None,.1); T=G.T; sid,L,_,D=kit.CUR; e=b[-1]+D.get(f'{sid}_{len(L)-1}',5)-.5; kit.G.log.append(round(min(T,e),2))
    for i,(l,r,c,w) in enumerate((('large beta: stays close',190,'blue','A large'),('small beta: moves further',400,'orange','A small'))):
        t=cue(0,w); curve([(960+r*1.75*math.cos(6.283*k/60),505+r*.72*math.sin(6.283*k/60)) for k in range(61)],P[c][1],t,1.0,7); a=(T-t)*.9
        with al(ez(t+.4)): dot(960+r*1.75*math.cos(a+i*2),505+r*.72*math.sin(a+i*2),24,P[c][1])
        label(960,(312,850)[i],l,t+.3,c,44)
    label(1560,890,'how much code?',cue(1,"The authors also"),'yellow',46,w=500)
SRC_=open('src_code/trainers.py').read().split('\n')
def s10(b):
    y=215
    for i,(n,l,c) in enumerate(((70,'the new model','blue'),(71,'the old model','gray'),(76,'the difference','yellow'),(82,'the training error','red'))):
        h=142 if i<3 else 184; t=cue(0,'how much') if i==0 else b[i]+.1; q=SRC_[n-1].strip().split('  #')[0]
        with al(ez(.1+i*.2)): box(90,y,1740,h,kit.CODE,LINE,2,12)
        with al(ez(t)): box(90,y,1740,h,kit.CODE,P[c][1],3,12); text(1790,y+52,'line %d'%n,30,MUT,2,an='r')
        label(130,y+56,l,t+.2,c,44,'l'); parts=[q] if i<3 else [q[:q.index(' - F.')],'    '+q[q.index('- F.'):]]
        for k,p in enumerate(parts):
            with al(ez(t+.5)): text(130,y+114+k*44,p,33 if i<3 else 31,INK,False,True)
        if i==0: page(1480,y+26,66,90,cue(0,'the good answer'),'green',3); page(1570,y+26,66,90,cue(0,'the bad one'),'red',3,4)
        y+=h+14
    label(1330,215+3*156+56,'does it work?',cue(3,"Now this"),'yellow',44,w=500)
    note('The authors’ code: trainers.py. label_smoothing is 0 in the original DPO, so the second half of the last line does nothing.')
FIG2=json.load(open('fig2.json'))
def s11(b):
    h,r=cue(0,'Higher means'),cue(0,'Further right'); d,p,g,z=cue(1,'DPO gets'),cue(1,'PPO, the'),cue(1,'Even when'),cue(1,'What about')
    F=chart(230,800,1330,290,'','',.1); Y=lambda v:(v-.4)/.62
    arrow((160,780),(160,310),h,TX['yellow'],9); label(230,262,'more points: more positive',h,'yellow',40,'l'); arrow((260,850),(1300,850),r,TX['gray'],9); label(780,905,'further from the old model',r,'gray',40)
    for n,c,t,y in (('PPO true','orange',g,650),('PPO','purple',p,520),('DPO','green',d,360)):
        L=FIG2['dots'][n]
        for i,(x,v) in enumerate(L):
            with al(ez(t+.2+1.4*i/len(L),.2)): dot(*F(x/20,Y(v)),12,P[c][1])
        label(1380,y,{'PPO true':'PPO with true points'}.get(n,n),t,c,46,'l',450)
    bx(1380,215,440,80,'“This movie …”','blue',38,None,.3); label(1605,800,'a harder task?',z,'yellow',46,w=440); note('Dots traced from Figure 2, left.')
def s12(b):
    d=cue(0,'DPO wins'); m,p,q,z=cue(1,'more randomly'),cue(1,'But PPO'),cue(1,'and DPO holds'),cue(2,'What about')
    if G.T<b[1]:
        page(150,290,230,290,.2,'gray',8,2); label(265,640,'forum post',.2,sz=40); s_=cue(0,'summaries'); arrow((400,430),(500,430),s_); page(520,330,200,140,s_,'blue',3); label(620,530,'model',s_,'blue',40); w=cue(0,'written by'); page(520,590,200,140,w,'yellow',3,4); label(620,790,'person',w,'yellow',40)
        bx(850,460,300,150,'GPT-4','gray',50,'compares',cue(0,'GPT-4')); arrow((735,400),(835,500),cue(0,'compares')); arrow((735,660),(835,570),w+.2)
        for i,(n,v,c) in enumerate((('DPO',61,'green'),('PPO',57,'purple'))):
            t=d+i*.6; y=400+i*160
            with al(ez(t)): text(1330,y+66,n,46,INK,1,an='r'); box(1350,y,320*v/61*ez(t,.8),96,P[c][1],None,0,8); text(1690,y+66,'%d%%'%v,48,TX[c],1)
        label(1520,340,'how often it wins',d-.3,sz=42,w=560); note('Text generated with the best setting for each method: no randomness.')
    else:
        F=chart(260,800,1240,270,'','how often it wins',b[1],[('no randomness',.06),('more randomness',.9)],[('0%',0),('20%',.2/.7),('40%',.4/.7),('60%',.6/.7)])
        G_=lambda L:[(a,v/.7) for a,v in L]
        series(F,G_(FIG2['lines']['DPO']),'green',m,1.4); series(F,G_(FIG2['lines']['PPO']),'purple',m+.2,1.4); series(F,G_(FIG2['lines']['GPT-J']),'gray',p+.6,1)
        label(1270,F(0,.38/.7)[1]+14,'DPO holds up better',q,'green',44,'l',560); label(1270,F(0,.07/.7)[1]-24,'PPO',p,'purple',44,'l'); label(1270,F(0,.07/.7)[1]+40,'original model',p+.8,'gray',44,'l',560); pulse([F(a,v/.7) for a,v in FIG2['lines']['DPO']],b[2]-.8,b[2]+1.2,TX['green'],15); label(1540,340,'something new?',z,'yellow',50,w=560); note('Lines from Figure 2, right, judged by GPT-4.')
def s13(b):
    bx(180,240,400,150,'GPT-4','gray',50,'as a judge',.1); a=cue(0,'They agree')
    for i in range(4): person(1130+i*190,290,44,cue(0,'ask people')+i*.15,'yellow')
    path([(600,315),(1040,315)],a,P['green'][1],10); label(820,280,'agree',a,'green',42,w=300); path([(1130,400),(1130,425),(1700,425),(1700,400)],cue(0,'with each other'),P['green'][1],8)
    t=cue(0,'they choose')
    for i in range(100):
        with al(ez(cue(0,'And in a')-.2)): box(210+(i%25)*60,480+(i//25)*70,50,58,P['green' if i<58 else 'purple'][1] if G.T>t+i*.022 else P['gray'][0],None,0,6)
    ez(t,2.2); label(500,825,'58 of 100: DPO',t+1.3,'green',48); label(1400,825,'42 of 100: PPO',t+2.3,'purple',48); label(960,895,'what’s still open?',cue(1,"what's still"),'yellow',46)
def s14(b):
    page(150,270,360,420,.1,'gray',9); label(330,760,'news articles',.3,sz=44); d=cue(0,'Both win')
    hbars([('DPO',36,'green',d,'36%'),('PPO',26,'purple',d+.6,'26%')],y=330,x=880,W=660,h=130,gap=180,size=46,vsize=60); label(1230,275,'how often it wins against the original summary',d-.6,'gray',36,w=1140); label(1230,740,'DPO stays ahead',cue(0,'but DPO'),'green',50); label(1230,850,'is GPT-4 a fair judge?',cue(1,"But a model"),'yellow',48); pulse([(880,480),(1540,480)],b[1]+.1,b[1]+1.7,TX['green'],14); note('CNN and Daily Mail articles, judged by GPT-4.')
def s15(b):
    l,n=cue(0,'The largest'),cue(0,'Much larger'); d,c=cue(1,'got slightly'),cue(1,'The authors')
    label(480,250,'the size',.1,'yellow',50)
    for i,k in enumerate((60,110,170)):
        with al(ez(.4+i*.3)): box(150+i*150,620-k,k,k,P['blue'][1],None,0,8)
    label(400,690,'up to 6 billion weights',l,'blue',42,w=640)
    with al(ez(n)): box(640,300,260,320,None,P['gray'][1],4,12,[14,12]); text(770,490,'?',120,TX['gray'],1,an='c')
    label(720,770,'much larger: not tested',n,'gray',42,w=560)
    label(1430,250,'late in training',b[1],'orange',50); F=chart(1080,700,1790,320,'','',b[1]); curve([F(x/20,.8*(1-math.exp(-x/2.5))-.012*max(0,x-9)) for x in range(21)],P['orange'][1],b[1]+.4,2.2,9)
    label(1430,770,'slightly worse at the end',d,'orange',42,w=800); label(1430,860,'chasing points, too?',c+.8,'yellow',46,w=760); note('The curve on the right is only a sketch.')
def s16(b):
    for i,s in enumerate(('separate judge','practice loop')): bx(100,260+i*170,520,140,s,'gray',46,None,.1+i*.2); strike(100,260+i*170,520,140,cue(0,('no separate','no practice')[i]))
    t=cue(0,'Compare'); ans(860,270,'✓','green',t,190,200,1); ans(860,520,'✗','red',t+.2,190,200,4); line([(1140,450),(1140,290)],P['green'][1],18,ez(cue(0,'and push')),True); line([(1140,540),(1140,700)],P['red'][1],18,ez(cue(0,'and push')),True)
    label(1500,400,'more likely',cue(0,'and push')+.3,'green',50,w=560); label(1500,640,'less likely',cue(0,'and push')+.5,'red',50,w=560); label(960,850,'arxiv.org/abs/2305.18290',cue(0,'In these'),TEAL,40)
