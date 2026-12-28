import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
CH=['1 Introduction','2 Background','3–4 The brake','5 Training','6.1 Which limit?','6.2–6.4 Results']
kit.SEC={0:'#DDE1E8',1:TX['blue'],2:TX['green'],3:TX['purple'],4:TX['green'],5:TX['orange']}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Learning by trying'),'s02':(0,'Section 1','Too small, too large'),'s03':(0,'Section 1','Two older ways'),'s04':(0,'Section 1','The aim'),'s05':(1,'Section 2.1','Better than expected?'),'s06':(1,'Section 3','New against old'),'s07':(2,'Section 3','The usual goal'),'s08':(2,'Section 3','A brake for good moves'),'s09':(2,'Section 3','A brake for bad moves'),'s10':(2,'Section 3','In the code'),'s11':(3,'Section 5','Practice in rounds'),'s12':(4,'Section 6.1','Is the limit needed?'),'s13':(2,'Section 4','A penalty instead'),'s14':(5,'Section 6.2','Against other methods'),'s15':(5,'Section 6.3','A running human'),'s16':(5,'Section 6.4','Atari games'),'s17':(5,'Section 7','In short')}
FIG={'s07':'Equation 6','s08':'Figure 1, Equation 7','s09':'Figure 1','s11':'Algorithm 1','s12':'Table 1','s13':'Equation 8','s14':'Figure 3','s15':'Figures 4 and 5','s16':'Table 2'}
def walker(x,y,k,ph,c,fall=0.0):
    "a stick figure; ph = phase of the step, fall 0..1 tips it over"
    a=fall*1.45; R=lambda dx,dy:(x+k*(dx*math.cos(a)-dy*math.sin(a)),y+k*(dx*math.sin(a)+dy*math.cos(a)))
    s=math.sin(ph); u=math.sin(ph+math.pi); w=10*k
    hip,sh=R(0,-95),R(6,-175); 
    for q in(s,u): kn=R(28*q+8,-48+6*abs(q)); ft=R(38*q-6*max(0,-q),0-10*max(0,math.cos(ph if q==s else ph+math.pi))); line([hip,kn,ft],c,w)
    for q in(s,u): line([sh,R(-22*q+4,-135),R(-34*q+20,-115)],c,w*.75)
    line([hip,sh],c,w*1.2); dot(*R(12,-205),24*k,c)
def moving():
    "the time, for figures that walk until the scene ends"
    sid,L,b,D=kit.CUR; e=b[-1]+D.get(f'{sid}_{len(L)-1}',5)-.5; kit.G.log.append(round(min(kit.G.T,e),2)); return kit.G.T
def s00(b):
    title_slide(b[0],['Proximal Policy','Optimization Algorithms'],['PPO'],'Schulman, Wolski, Dhariwal, Radford, Klimov','OpenAI  ·  July 2017',[('Paper','arxiv.org/abs/1707.06347'),('Code','github.com/openai/baselines')])
    for i in range(3): walker(1330+i*200,600,1.35-.0*i,i*1.1,[P['gray'][1],P['blue'][1],P['green'][1]][i])
    line([(1230,612),(1850,612)],LINE,6)
def flag(x,y,h,s,t,c='yellow',tw_=110):
    "a flag on a pole that stands on the ground at x,y"
    with al(ez(t)): line([(x,y),(x,y-h)],TX[c],7); box(x,y-h,tw_,60,P[c][1],None,0,5); s and text(x,y-h-18,s,38,TX[c],1,an='c')
def s01(b):
    T=moving(); line([(90,640),(1830,640)],LINE,6); q=min(1,max(0,(T-.2)/11)); walker(230+q*1300,628,1.38,T*6,P['blue'][1])
    g=cue(0,'gets points')
    for i in range(5): label(620+i*170,300,'+1',g+i*.35,'green',46)
    label(330,236,'tries',cue(0,'It tries'),'blue',44); label(960,240,'gets points',g,'green',44); label(1560,240,'does more of it',cue(0,'does more'),'orange',44)
    bx(560,700,800,120,'policy','purple',52,'the rule that picks the moves',cue(1,'the policy'))
    for i in range(4): bx(560+i*206,846,182,60,'step '+str(i+1),'orange',34,None,cue(1,'step by step')-.6+i*.3)
def s02(b):
    T=moving(); f=ez(cue(1,'and falls'),.8)
    label(450,235,'small steps',.1,'yellow',46,w=560); line([(120,640),(800,640)],LINE,6); walker(330+min(170,T*10),628,1.5,T*1.2,P['yellow'][1]); label(450,740,'takes forever',cue(0,'takes forever'),'yellow',42)
    if T>b[1]:
        label(1430,235,'a step too large',b[1],'red',46,w=560); line([(1060,640),(1800,640)],LINE,6,ez(b[1],.3)); walker(1200+min(180,(T-b[1])*60)+f*40,628,1.5,(T-b[1])*8*(1-f),P['red'][1],f)
        label(1430,740,'destructively large',cue(1,'destructively'),'red',46,w=760); label(960,870,'how can the steps be safe?',cue(1,'So how can'),'green',48)
def older(t,t2,k=None,dim=0.0):
    "the two older methods. t, t2: when each panel comes; k: times of the six lines"
    for i,(x,n,c,q) in enumerate(((90,'TRPO','blue',t),(980,'basic method','gray',t2))):
        with al(ez(q)): box(x,215,850,365,NEU,P[c][1],3,16); text(x+425,280,n,44,TX[c],1,an='c')
    R=((160,'✓ reliable steps','green'),(160,'✗ complicated math','red'),(160,'✗ doesn’t fit some networks','red'),(1050,'✗ no limit','red'),(1050,'✓ simple','green'),(1050,'✗ uses experience once','red'))
    for i,(x,s,c) in enumerate(R):
        with al(1-(dim if c=='red' else 0)): label(x,360+(i%3)*85,s,k[i] if k else -1,c,44,'l',740)
def s03(b):
    older(.1,b[1],(cue(0,'works reliably'),cue(0,'complicated'),cue(0,"doesn't fit"),cue(1,'has no limit'),cue(1,"It's simple"),cue(1,'only one')))
    T=moving(); s_,o=cue(0,'puts a strict'),cue(1,'only one')
    with al(ez(.3)): line([(110,890),(560,890)],LINE,6); walker(330+70*math.sin(T*.8),880,1.15,T*4,P['blue'][1])
    for x in(210,470): line([(x,890),(x,650)],P['yellow'][1],12,ez(s_+(x>300)*.2))
    with al(ez(b[1]+.4)): line([(1360,890),(1810,890)],LINE,6); walker(1450+min(1,max(0,T-b[1])/9)*300,880,1.15,T*5,P['gray'][1])
    bx(660,680,600,170,'both good sides?','yellow',52,None,cue(1,"One method"))
def s04(b):
    a,s_,m=cue(0,'as reliable'),cue(0,'and much'),cue(0,'It also'); older(-1,-1,None,.7*ez(a-.3)); v=cue(0,'several times')
    with al(ez(.1)): box(90,650,1740,250,P['green'][0],P['green'][1],4,18); text(960,722,'PPO',62,TX['green'],1,an='c')
    for i in range(3): page(1345+i*75,662,60,76,v+i*.3,'orange',3,i)
    for x,s,q in ((390,'reliable',a+.4),(850,'much simpler',s_+.3),(1450,'uses experience several times',m+.5)): label(x,800,s,q,'green' if x<1400 else 'orange',46,w=760)
    label(960,874,'first: judge every move',cue(1,'judging'),'yellow',46)
    pulse([(400,375),(390,770)],a,a+1,TX['green'],16); pulse([(1140,460),(850,770)],s_-.2,s_+.8,TX['green'],16)
G5=760; EX=960
def s05(b):
    T=moving(); a,w,ad,u,d=.3,cue(0,'or worse'),cue(0,'This difference'),cue(0,'Above zero'),cue(0,'Below zero')
    m,l,h=cue(1,'Good moves'),cue(1,'and bad ones'),cue(1,'But how')
    line([(90,G5),(1830,G5)],LINE,6); flag(EX,G5,440,'expected',.1)
    q=ez(a+.2,1.4); walker(380+q*1060,G5-12,1.35,q*9,P['green'][1]) if G.T<w else walker(1440,G5-12,1.35,1.1,P['green'][1])
    if G.T>w: q=ez(w,1.2); walker(150+q*370,G5-12,1.35,1.1+q*6*(q<1),P['red'][1])
    line([(EX+20,G5+46),(1430,G5+46)],P['green'][1],12,ez(ad),True); line([(EX-20,G5+46),(530,G5+46)],P['red'][1],12,ez(ad+.3),True)
    label(960,G5+130,'advantage',ad+.2,'yellow',50); label(1330,G5+130,'above zero',u,'green',46); label(590,G5+130,'below zero',d,'red',46)
    label(1440,400,'more likely',m+.6,'green',46); arrow((1440,345),(1440,265),m+.6,TX['green'],10); label(520,400,'less likely',l+.3,'red',46); arrow((520,265),(520,345),l+.3,TX['red'],10)
def s06(b):
    o,n,d,r=cue(0,'How often'),cue(0,'does the new'),cue(0,'Divide'),cue(0,"That's called")
    label(480,232,'how often is this move picked?',.2,sz=40,an='l')
    hbars([('old policy',40,'gray',o,'40%'),('new policy',50,'blue',n,'50%')],y=265,x=480,W=1000,gap=120,h=90,mx=55)
    formula(530,[('50%','blue'),'÷',('40%','gray'),'=',('1.25','green')],d,120,62,every=.3); label(1240,705,'ratio',r,'green',46)
    z=b[1]; line([(560,800),(1360,800)],MUT,5,ez(z)); 
    with al(ez(z+.4)): line([(960,778),(960,822)],INK,6); text(960,872,'1: no change',38,INK,1,an='c')
    label(1240,872,'more likely',cue(1,'If the move'),'green',38); arrow((985,800),(1350,800),cue(1,'If the move'),TX['green'],11); label(1640,615,'× … ?',cue(1,'So what'),'yellow',62,w=300)
    with al(ez(cue(1,"it's above 1"))): dot(1160,800,19,P['green'][1])
    note('The percentages are only an example.')
f_=lambda F,r:F(r-.5,r*10/18)
def clipchart(t=.1): return chart(230,790,1130,270,'ratio (new ÷ old)','score',t,[('0.8',.3),('1',.5),('1.2',.7),('1.5',1)])
def s07(b):
    F=clipchart(); f=lambda r:f_(F,r); h=cue(0,'a larger ratio')
    label(1500,340,'ratio × advantage',cue(0,'ratio times'),sz=50,w=640); label(1500,410,'(a good move)',cue(0,'For a good'),'green',40,w=600)
    line([f(.5),f(1.5)],P['red'][1],10,ez(h,1.6)); k=cue(1,'keeps pushing'); q=ez(k,3); p=f(1+q*.5)
    with al(ez(h+.6)): dot(*p,24,INK)
    if G.T>k: arrow((p[0]-10,p[1]-50),(p[0]+60,p[1]-88),k,TX['red'],8) if q<.9 else None
    label(1500,540,'further and further',cue(1,'further and'),'red',46,w=640); label(1500,620,'nothing says stop',cue(1,'Nothing tells'),'red',46,w=640); label(1500,740,'where’s the brake?',cue(1,"So it needs"),'yellow',50,w=640)
def s08(b):
    F=clipchart(-1); f=lambda r:f_(F,r); r1=cue(0,'in a small'); g=cue(0,'Beyond this'); u,p,k,z=cue(1,'up to the edge'),cue(1,'Past the edge'),cue(1,'But PPO keeps'),cue(1,'so pushing')
    with al(ez(r1)): box(F(.3,0)[0],270,F(.7,0)[0]-F(.3,0)[0],520,P['green'][0],None,0,0); text((F(.3,0)[0]+F(.7,0)[0])/2,316,'counts',36,TX['green'],1,an='c')
    with until(g+.4): line([f(1.2),f(1.5)],P['red'][1],10)
    line([f(.5),f(1.2)],mix(P['red'][1],P['green'][1],ez(r1)),10); line([f(1.2),F(1,12/18)],P['green'][1],10,ez(g+.2,.8)); line([f(1.2),f(1.5)],P['red'][1],6,ez(p,.8),False,[14,12])
    r=lerp(1,1.2,ez(u,1)); r=lerp(r,1.5,ez(z,1.2)); 
    with al(ez(u-.6)): dot(f_(F,r)[0],f_(F,min(r,1.2))[1],24,INK)
    label(1500,320,'ratio × advantage',-1,sz=50,w=640); label(1500,430,'the score stops growing',g+.4,'green',44,w=640)
    label(1500,560,'at the edge: 12 points',u+.6,'green',44,w=640); label(1500,640,'plain score: 15',p+.5,'red',44,w=640); label(1500,720,'PPO: still 12',k+.3,'green',50,w=640); label(1500,810,'and a bad move?',cue(1,"A bad move"),'yellow',46,w=640); note('Example: an advantage of 10, and a range of 20% up or down.')
def s09(b):
    F=clipchart(-1); f=lambda r:F(r-.5,1-(r*10)/18); l,lo,af=cue(0,'less likely'),cue(0,'but only'),cue(0,'After that'); m,fu=cue(1,'more likely'),cue(1,'The full'); lw_=cue(2,'always takes')
    label(1500,320,'a bad move',.1,'red',50,w=640)
    line([f(1.0),f(.8)],P['green'][1],10,ez(l,.8)); line([f(.8),F(0,1-8/18)],P['green'][1],10,ez(lo+.5,.8)); line([f(1.0),f(1.5)],P['red'][1],10,ez(m,1)); line([f(.8),f(.5)],P['red'][1],6,ez(lw_,.8),False,[14,12])
    r=1-.2*ez(l,.8)-.3*ez(af,1)
    if kit.G.T>b[1]: r=1+.4*ez(m,1.2)-.3*ez(cue(1,'be corrected'),1.2)
    with al(ez(.3)): dot(F(r-.5,0)[0],F(0,1-max(r,.8)*10/18)[1],24,INK)
    label(1500,420,'less likely: helps …',l,'green',44,w=640); label(1500,480,'… down to the edge',lo+.2,'green',44,w=640); label(1500,590,'more likely: no brake',cue(1,"no brake"),'red',44,w=640); label(1500,650,'the full penalty',fu,'red',44,w=640); label(1500,770,'always the lower score',lw_+.2,'yellow',50,w=640); label(1500,860,'and in code?',cue(2,"The code shows"),'yellow',44,w=640)
CL=[(78,'ratio','blue',0,'the ratio'),(81,'plain score','red',1,'the plain'),(83,'with the limit','green',2,'with the limit'),(86,'the worse one','yellow',3,'takes the worse')]
SRC_=open('src_code/model.py').read().split('\n')
def s10(b):
    for i,(n,s,c,l,w) in enumerate(CL):
        with al(ez(.1+i*.2)): box(90,215+i*172,1740,152,kit.CODE,LINE,2,12)
        y=215+i*172; t=cue(0,'First') if i==0 else b[l]+.1
        with al(ez(t)): box(90,y,1740,152,kit.CODE,P[c][1],3,12); text(1790,y+52,'line %d'%n,30,MUT,2,an='r')
        label(130,y+56,s,cue(l,w) if i else t+.2,c,44,'l'); 
        with al(ez(t+.5)): text(130,y+118,SRC_[n-1].strip(),33,INK,False,True)
    w=cue(3,'takes the worse')
    for k in(1,2):
        with al(ez(w)*(1-ez(w+2.2,.4))): box(84,215+k*172-6,1752,164,None,INK,5,14)
    label(1450,275,'another way?',cue(3,"But a limit"),'yellow',46,w=420)
    note('OpenAI Baselines, ppo2/model.py. The code minimizes a loss, so all signs are flipped: the worse score is the larger loss.')
def s11(b):
    T=moving(); c_=cue(0,'Several copies'); e=cue(0,'collect'); u=cue(1,'Then PPO'); v=cue(1,'several times'); k=cue(1,'The brake'); n=cue(2,'the next round')
    for i in range(4):
        with al(ez(.1+i*.3)): line([(100,360+i*150),(400,360+i*150)],LINE,5); walker(150+((T*45+i*70)%200),352+i*150,.55,T*6+i,P['blue'][1])
        stream((420,300+i*150),(690,520),e+i*.1,6,.4,'orange',10)
    pile(720,440,190,200,4,e+.6,.2,'orange'); label(830,720,'experience',e+.6,'orange',42)
    arrow((985,520),(1130,520),u); bx(1150,430,400,180,'learn','green',52,None,u); path([(1500,425),(1500,345),(1200,345),(1200,425)],v,P['green'][1],8); label(1350,315,'several times',v,'green',42)
    label(1700,480,'with the',k,'yellow',42,w=280); label(1700,535,'brake',k,'yellow',42,w=280)
    with al(ez(cue(2,"You can also"))): box(1590,425,220,135,None,TX['yellow'],5,14)
    path([(1350,620),(1350,900),(60,900),(60,300),(95,300)],n,TX['purple'],8); label(1350+30,870,'new policy',n+.4,'purple',44,'l')
TAB=[('no limit',-.39,'red'),('limit 10%',.76,'green'),('limit 20%',.82,'green'),('limit 30%',.70,'green'),('penalty, best',.74,'yellow')]
def tabbars(items,times):
    x0=1000; k=850
    with al(ez(.1)): line([(x0,235),(x0,870)],TX['gray'],4); label(x0,905,'0 = random',cue(0,'Zero'),'gray',34); label(x0+k*.9,905,'1 = best',cue(0,'One is'),'gray',34); line([(x0+k*.9,235),(x0+k*.9,870)],LINE,3,1,False,[10,10])
    for (n,v,c),t in zip(items,times):
        i=[a[0] for a in items].index(n); y=250+i*122
        with al(ez(t)): w=v*k*.9; box(min(x0,x0+w*ez(t,.7)),y,abs(w)*ez(t,.7),88,P[c][1],None,0,8); text((x0+w-24) if v<0 else x0+w-24,y+62,f'{v:.2f}'.replace('-','−'),46,TX[c] if v<0 else BG,1,an='r')
        with al(ez(.3+i*1.1)): text(90,y+60,n,42,INK,1)
def s12(b):
    n,l,w,p,z=cue(1,'Without any'),cue(1,'With a limit'),cue(1,'20%'),cue(2,'The penalty'),cue(2,'So how')
    tabbars(TAB,[n+.6,l+.1,l+.4,l+.7,p+.3])
    with al(ez(w)): box(80,250+2*122-10,1000+850*.9-60,108,None,TX['yellow'],5,14)
    label(90,352,'(one robot much worse)',cue(1,'because one'),'red',30,'l')
    pulse([(1000,850),(1765,850)],z,z+1.8,TX['yellow'],16)
def s13(b):
    T=moving(); t0=.2; fa,st,ha,we=cue(0,'moves too far'),cue(0,'gets stronger'),cue(0,'If it hardly'),cue(0,'gets weaker'); X=lerp(lerp(760,1330,ez(fa-.3,1)),760,ez(ha-.2,1)); w=lerp(lerp(12,34,ez(st,.6)),6,ez(we,.6))
    n=24; pts=[(560+(X-560)*i/n,350+(22*(-1)**i if 0<i<n else 0)) for i in range(n+1)]; line(pts,P['yellow'][1],w,ez(cue(0,'penalty')))
    bx(160,240,400,220,'old policy','gray',54,None,.1); bx(X,240,400,220,'new policy','blue',54,None,.1)
    label(1300,535,'too far: penalty doubles',st,'yellow',42,w=700); label(520,535,'hardly moves: it halves',we,'yellow',42,w=700)
    bx(430,610,460,140,'limit','green',54,None,b[1]); bx(1030,610,460,140,'penalty','yellow',54,None,b[1]+.4); label(960,700,'or',b[1]+.4,sz=46,w=120); label(960,860,'how does the training run?',cue(1,'But first'),'yellow',48)
FIG3=json.load(open('fig3.json'))
def s14(b):
    p=cue(0,'The green'); w,sw,al_=cue(0,'the walker'),cue(1,'the swimmer'),cue(1,'But on almost'); st=(.2,.6,1.0); gt=(p,p+.4,p+.8)
    for i,(k,n) in enumerate((('HalfCheetah','cheetah'),('Walker2d','walker'),('Swimmer','swimmer'))):
        x=90+i*600
        with al(ez(st[i])): box(x,215,540,560,NEU,LINE,3,16); text(x+270,275,n,44,INK,1,an='c'); line([(x+50,320),(x+50,710),(x+500,710)],LINE,4)
        for m,Q in FIG3[k].items():
            if m!='PPO': curve([(x+55+a*435,700-z*370) for a,z in Q],TX['blue'] if m=='TRPO' and i==2 and G.T>sw else P['gray'][1],st[i]+.4,1.6,6 if m=='TRPO' and i==2 and G.T>sw else 4)
        curve([(x+55+a*435,700-z*370) for a,z in FIG3[k]['PPO']],P['green'][1],gt[i],1.6,9)
        q=(cue(0,'For the cheetah')+.3,w,None)[i]
        if q: 
            with al(ez(q)): box(x-6,209,552,572,None,TX['green'],6,18)
    label(1555,340,'TRPO',sw+.3,'blue',40); label(700,865,'best on almost all of the seven',al_+1,'green',48); label(1520,865,'something harder?',cue(1,"Then come"),'yellow',48); note('Average curves traced from Figure 3. Left to right: one million steps of training. Up: more points.')
def s15(b):
    T=moving(); line([(90,700),(1830,700)],LINE,6)
    a=cue(0,'to run'); c_=cue(0,'it follows'); u=cue(0,'it must get up'); g=cue(1,'video games')
    if T<u: 
        x=300+max(0,T-a)*110 if T<c_ else max(330,300+(c_-a)*110-(T-c_)*110); walker(x,688,2.0,T*8,P['orange'][1]); tx=1650 if T<c_+1 else 250
        with al(ez(.4)): line([(tx,700),(tx,520)],TX['green'],8); box(tx,520,110,70,P['green'][1],None,0,6)
    else:
        f=1-ez(u+1.0,1.4); f=f if T>u+.2 else ez(u-.2,.4); walker(960,688,2.0,0 if f>0 else T*6,P['orange'][1],f)
        for k in range(6):
            q=(T-u-k*.55)/.7
            if 0<q<1.6: X=1700-q*(700+k*20); Y=350+k*30+q*q*110; box(X,Y,54,54,P['gray'][1],None,0,6)
    for s,t,x in (('run',a,400),('follow the target',c_,960),('get up again',u,1520)): label(x,810,s,t,'orange',46)
    label(960,890,'and video games?',g,'yellow',48)
def s16(b):
    for r,(h,D,t,v) in enumerate((('fast learning',(('PPO',30,'green'),('ACER',18,'gray'),('A2C',1,'gray')),cue(0,'If fast'),cue(0,'PPO wins')),('the end counts',(('PPO',19,'green'),('ACER',28,'orange'),('A2C',1,'gray')),b[1],cue(1,'another method')))):
        x=90+r*900; label(x+420,255,h,t,sz=48)
        for i,(n,k,c) in enumerate(D):
            y=300+i*145; q=.3+i*.3 if r==0 else t+.2+i*.15; z=v+(i if r==0 else (1,0,2)[i])*.3
            with al(ez(q)): text(x+170,y+66,n,42,INK,1,an='r')
            with al(ez(z)): box(x+195,y+8,k*17*ez(z,.7),90,P[c][1],None,0,8); text(x+195+k*17+18,y+70,str(k),52,TX[c],1)
    label(960,790,'games won, out of 49',.6,'gray',40); label(960,875,'PPO is much simpler',cue(1,'much simpler'),'green',50); note('At the end, one game was a tie.')
def s17(b):
    T=moving()
    for i,(s,c,w) in enumerate((('judge each move','yellow','judge'),('compare new with old','blue','Compare'),('stop rewarding too much change','green','And stop'))): bx(90,240+i*170,1000,140,s,c,48,None,cue(0,w))
    line([(1200,720),(1800,720)],LINE,6); walker(1300+min(330,T*28),708,2.0,T*7,P['green'][1]); label(960,860,'arxiv.org/abs/1707.06347',cue(0,"That keeps the"),TEAL,40)
