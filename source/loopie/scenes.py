import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('blue','#1C2A4C','#5B84DC','#9DBBFF'); color('green','#20341A','#76B843','#A9DD80')   # blue = Loopie, green = layer-loop, orange = model-loop, gray = normal model
CH=['1 Introduction','2.1 Two ways to loop','2.4 The recipe','2.5 Results','2.8 Why two','3–4 Training','4.3 Finished model']
kit.SEC={0:'#DDE1E8',1:TX['green'],2:TX['blue'],3:TX['blue'],4:TX['orange'],5:TX['purple'],6:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','The price of a loop'),'s02':(1,'Section 2.1','Two ways to loop'),'s03':(1,'Section 2.1','In the code'),'s04':(1,'Section 2.2','No trip back'),'s05':(1,'Section 2.2','One layer, one job'),'s06':(1,'Section 2.2','Slower start, better finish'),
's07':(2,'Section 2.4','Step 1: half the layers, twice'),'s08':(2,'Section 2.4','Step 2: use the free memory'),'s09':(2,'Section 2.4','Step 3: a bigger model'),'s10':(2,'Section 2.4','Same time, more work'),'s11':(3,'Section 2.5','Against a larger normal model'),'s12':(3,'Section 2.6','Four sizes'),'s13':(4,'Section 2.8','Why only two runs'),
's14':(5,'Section 4','The training pipeline'),'s15':(5,'Sections 3.4, 3.5','Good text, read four times'),'s16':(5,'Section 4.1','Supervised pre-training'),'s17':(5,'Section 4.1','Learning without forgetting'),'s18':(5,'Section 4.2','Practice with rewards'),'s19':(6,'Section 4.3','How good is it?'),'s20':(6,'Limits','What to keep in mind'),'s21':(6,'Conclusion','In short')}
kit.FIGPRE=''
FIG={'s02':'Drawn from Figure 1','s06':'Figure 2','s07':'Table 1','s08':'Drawn from Section 2.4','s09':'Table 1','s10':'Figure 3','s11':'Figure 3','s12':'Figure 4','s13':'Figure 6','s14':'Drawn from Figure 8','s16':'Table 2','s17':'Figures 10 and 11','s19':'Table 3','s20':'Sections 2.4, 2.8 and 6'}
G_=lambda:kit.G.T
def upto(t): return al(1-ez(t-.3,.3))
def run(P_,t,n=2,d=2.2,gap=.5,c=INK,r_=14):
    for k in range(n): pulse(P_,t+k*(d+gap),t+k*(d+gap)+d,c,r_)
def chair(x,y,k,c,h=1.0):
    "a chair; k = share that is already painted"
    q=mix(P['gray'][1],TX[c],k)
    for a,b_ in (((-34,-80),(-34,60)),((34,0),(34,60)),((-34,0),(34,0)),((-34,-78),(-34,-20))): line([(x+a[0]*h,y+a[1]*h),(x+b_[0]*h,y+b_[1]*h)],q,13*h)
def lay(x,y,w,h,n,c,t,s=40): bx(x,y,w,h,n,c,s,None,t)
def s00(b):
    title_slide(b[0],['Loop the Loopies!'],['A looped mixture-of-experts','language model'],'Gao, Chen, Xiao, Yang, Tao, Zhou, Dai','IQuest Research  ·  July 2026',[('Paper','arxiv.org/abs/2607.16051'),('Code','github.com/zitian-gao/megatron-lm')])
    for i in range(6):
        y=790-i*98; box(1420,y,300,66,P['green'][0],P['green'][1],3,8); line([(1722,y+20),(1780,y+20),(1780,y+48),(1732,y+48)],P['green'][1],6,1,True)
def s01(b):
    Q=[(330,645),(330,470),(130,470),(130,635),(330,635),(330,470)]; label(330,410,'looped, 2 runs',.1,'blue',46); stack(190,650,280,6,.2,25,6,range(6),c2='blue'); L=[(180,478),(130,478),(130,632),(176,632)]; path(L,.8,P['blue'][1],8); run(Q,1.4,3,2.2); label(330,700,'few weights',cue(0,'fewer weights'),'green',44)
    t=cue(0,'about twice'); progress(150,770,360,t,t+1.2,'yellow'); label(330,870,'training cost ×2',t,'yellow',44)
    u=cue(1,'a normal model'); label(880,250,'normal, twice as large',u,'gray',46); stack(740,650,280,12,u+.3,25,6,c='gray'); 
    progress(700,770,360,cue(1,'For that')+.1,cue(1,'For that')+1.4,'yellow'); label(880,700,'usually better',cue(1,'usually'),'green',44)
    v=b[2]; w=cue(2,'when both'); label(1500,430,'fair question:',v,sz=48,w=600); label(1500,510,'same training cost',w,'yellow',54,w=600); z=cue(2,'For that')
    for k in range(2):
        with al(ez(w+.3)*(1-ez(w+3.4))): box(130+k*550,752,400,70,None,TX['yellow'],6,16)
    run(Q,z-.3,1,2.8)
def s02(b):
    ST=[480,960,1440]
    def shop(y,c,t,seq,ts,d,nm):
        for i in range(3): person(ST[i]-60,y,36,t+i*.25,'gray')
        k=int(max(0,min(5,(G_()-ts)/d))); f=max(0,min(1,(G_()-ts-k*d)/d)); f=0 if G_()<ts or k==5 else max(0,(f-.55)/.45); f=f*f*(3-2*f); kit.G.log.append(round(f+k,3))
        x0=ST[seq[k]]; x1=ST[seq[min(5,k+1)]]; hop=60*math.sin(math.pi*f) if x0!=x1 else 34*math.sin(math.pi*f)
        with al(ez(t+.8)): chair(lerp(x0,x1,f)+45,y-10-hop,(0 if G_()<ts else min(1,(k+min(1,(G_()-ts-k*d)/d*1.6))/6)),c)
    n,g=cue(0,'The authors call'),cue(0,'the stations are layers'); us=cue(0,'Usually'); 
    shop(370,'orange',.1,[0,1,2,0,1,2],us,1.25,'')
    path([(1560,300),(1560,240),(360,240),(360,300)],cue(0,'around again'),P['orange'][1],8)
    for i in range(3): lay(ST[i]-150,445,300,84,f'layer {i+1}','orange',g+i*.25,42)
    label(90,400,'model-loop',n,'orange',46,'l',250)
    if G_()>b[1]-.05:
        t=b[1]; a=cue(1,'each station'); shop(710,'green',t,[0,0,1,1,2,2],a,1.05,'')
        for i in range(3): path([(ST[i]+130,790+0),(ST[i]+190,790),(ST[i]+190,850),(ST[i]+154,850)],cue(1,'twice')+i*.3,P['green'][1],8); lay(ST[i]-150,785,300,84,f'layer {i+1}','green',t+.2+i*.2,42)
        label(90,740,'layer-loop',cue(1,"That's layer"),'green',46,'l',250); label(1800,600,'same work',cue(1,"the same work"),INK,46,'r'); run([(480,905),(1500,905)],cue(1,'How does')-1.4,2,1.8)
def s03(b):
    H=cue(1,'The layer runs'); cf('gpt_model.py',90,205,850,[(582,582)]+([(584,584)] if G_()>cue(0,'whole stack') else []),[((582,),1.0,b[1]-.2)],sz=25)
    if G_()>b[1]-.05:
        q=G_(); w=cue(1,'and then'); T_=[(755,755)]+([(771,771)] if q>H else [])+([(774,774)] if q>H+1.1 else []); kit.G.log.append(len(T_))
        with al(ez(b[1])): cf('transformer_layer.py',980,205,850,T_,[((755,),b[1]+.4,H-.1),((771,),H,H+1.1),((774,),H+1.1,w)],sz=25)
    label(515,640,'model-loop',.2,'orange',48); label(1405,640,'layer-loop',b[1],'green',48)
    for i in range(4): lay(155+i*185,670,165,84,f'{i+1}','orange',.3+i*.15,44)
    L=[(790,765),(790,825),(238,825),(238,768)]; path(L,cue(0,'around the'),P['orange'][1],8); label(515,890,'the whole stack',cue(0,'whole stack'),'orange',44); run([(160,712),(880,712)],1.4,1,2.0)
    bx(1060,670,320,84,'attention','green',44,None,H); bx(1430,670,320,84,'experts','green',44,None,H+1.1); w=cue(1,'and then'); path([(1590,765),(1590,825),(1220,825),(1220,768)],w,P['green'][1],8); label(1405,890,'inside one layer',cue(1,'inside a'),'green',44)
    run([(1062,712),(1750,712),(1590,712),(1590,825),(1220,825),(1220,712),(1750,712)],w+.8,1,3.6); z=cue(1,'So why'); run([(1062,712),(1750,712),(1590,712),(1590,825),(1220,825),(1220,712),(1750,712)],z+.6,1,3.4)
    note('From the authors’ training code (Megatron-LM), shortened.',940)
def s04(b):
    h=cue(0,'over many'); 
    def row(y,t):
        for i in range(4): bx(330+i*380,y,300,130,f'GPU {i+1}','gray',46,None,t+i*.3)
        for i in range(3): arrow((636+i*380,y+65),(704+i*380,y+65),t+.3+i*.3)
    row(280,.1); f=cue(0,'Each one holds'); run([(340,440),(1760,440)] if False else [(335,250),(1765,250)],1.8,2,2.4)
    for i in range(4):
        for k in range(3):
            with al(ez(f+i*.3+k*.1)): box(350+i*380,424+k*20,260,14,P['blue'][1],None,0,4)
    label(90,455,'layers',f,'blue',44,'l'); label(90,360,'model-loop',b[1],'orange',44,'l',230)
    u=cue(1,'all the way'); m=cue(1,'With model'); L=[(1620,495),(1620,545),(480,545),(480,495)]; run([(480,345),(1620,345)],f+1.0 if G_()<b[1]-.1 else m,1,2.2,.5,TX['orange'],17); path(L,u,P['orange'][1],9); run([(1620,345)]+L+[(480,345)],u+.4,1,2,.5,TX['orange'],17)
    v=cue(1,'With layer'); 
    if G_()>v-.2: 
        row(640,v-.1); label(90,720,'layer-loop',v,'green',44,'l',230)
        for i in range(4): path([(550+i*380,780),(550+i*380,830),(410+i*380,830),(410+i*380,782)],v+.8+i*.25,P['green'][1],8)
        label(1050,895,'both runs in the same place',cue(1,'both runs'),'green',46); run([(345,705),(1770,705)],v+2.2,2,2.6,.4,TX['green'],17)
def s05(b):
    x=lambda s:150+(s-1)*17.2; N_=[cue(0,'once early'),cue(0,'once late')]; rw,fi=cue(0,'raw words'),cue(0,'finished')
    for r,(n,c,y) in enumerate((('model-loop','orange',400),('layer-loop','green',720))):
        t=.1 if r==0 else b[1]; label(90,y-70,n,cue(0,'In a model') if r==0 else t,c,48,'l')
        with al(ez(t)):
            for s in range(1,97): box(x(s),y,13,90,mix(P['blue'][0],P['purple'][1],s/96) if s<200 else LINE,None,0,3)
        for j,s in enumerate((3,51) if r==0 else (5,6)):
            w=N_[j] if r==0 else cue(1,'the two runs')+j*.6
            with al(ez(w)): box(x(s)-4,y-22,21,134,TX['yellow'] if r==0 else TX['green'],None,0,4); 
            if r==0: label(x(s)+(0 if j else -10),y+160,('first run','second run')[j],w,'yellow',46,'c' if j else 'l',300)
    label(150,300,'raw words',rw,'blue',46,'l') if G_()<cue(0,'In a model') else None
    label(480,360,'raw words',rw,'blue',46,'l',300) if G_()>=cue(0,'In a model') else None
    label(1800,360,'finished ideas',fi,'purple',46,'r'); label(1500,560,'two different jobs?',cue(0,'So it may'),'yellow',50)
    run([(155,445),(1795,445)],.9 if G_()<rw else cue(0,'So it may')+.2,1,2.8); label(400,890,'neighbors: almost the same job',cue(1,'So the job'),'green',50,'l'); z=cue(1,"This shows"); run([(155,765),(1795,765)],z-1.6,1,2.8)
    note('Each bar is one step: 48 stored layers, two runs each. The marked layer of the upper row is layer 3.',935)
A2=[(110,52.8,52.7),(200,60,62),(400,62.4,64),(600,63.9,65.1),(800,64.4,65.3),(990,65.1,65.4),(1180,65.7,65.8),(1370,66.3,65.9),(1560,66.6,66.1),(1760,66.9,66.3)]
def s06(b):
    F=chart(260,780,1500,260,'text read, in billions of tokens','test score, in percent',.1,[('0',0),('1000',.5),('2000',1)],[('50',0),('70',1)])
    a,t=cue(0,'At first'),cue(0,'Later')
    series(F,[(p[0]/2000,(p[2]-50)/20) for p in A2],'orange',a-.3,4); series(F,[(p[0]/2000,(p[1]-50)/20) for p in A2],'green',a,4.2)
    q=F(.6,(65.7-50)/20); t2=max(t+.2,a+3)
    with al(ez(t2)): line([(q[0],780),(q[0],q[1])],TX['yellow'],5,1,False,[12,10]); text(q[0]+20,730,'layer-loop passes',44,TX['yellow'],1)
    y=F(.88,(66.9-50)/20)[1]; label(1530,y-10,'layer-loop',a+.4,'green',46,'l',300); label(1530,y+66,'model-loop',a+.4,'orange',46,'l',300)
    z=cue(1,'But the loop'); label(740,600,'still twice the work',z,'yellow',54); run([(300,820),(1480,820)] if False else [(460,650),(1020,650)],z+.8,2,2.0); run([(q[0]+20,650),(1480,650)],t2+.6,1,2.2); note('Average over eight tests, 6B model. Values read off Figure 2.',935)
def s07(b):
    label(330,245,'normal model',.1,'gray',46)
    for i in range(48):
        with al(ez(.2+i*.03)): box(150,850-(i+1)*12,360,9,P['gray'][1],None,0,2)
    t=b[1]; label(870,245,'step one',t,'blue',46); h=cue(1,'half of'); rt=cue(1,'run each')
    for i in range(24):
        with al(ez(h-.4+i*.03)): box(690,850-(i+1)*24,360,18,P['blue'][1],None,0,3)
    for i in range(6): path([(1056,832-i*96),(1100,832-i*96),(1100,796-i*96),(1060,796-i*96)],rt+i*.12,P['green'][1],6)
    label(1125,570,'×2',rt+.5,'green',50,'l')
    label(330,905,'48 runs',.9,'gray',46); label(870,905,'24 × 2 = 48 runs',cue(1,'So the work'),'blue',46)
    run([(330,850),(330,275)],1.4,1,2.0); run([(870,850),(870,275)],cue(1,'So the work')+.4,1,2.4)
    u=b[2]; label(1530,300,'memory in training',u,sz=46,w=560); w=cue(2,'must wait')
    for i,(n,c,hh,tt) in enumerate((('normal','gray',360,w),('looped','blue',180,cue(2,'Half the')))):
        x=1330+i*230
        with al(ez(tt)): box(x,780-hh*ez(tt,.8),170,hh*ez(tt,.8),P[c][1],None,0,8); text(x+85,835,n,44,TX[c],1,an='c')
    z=cue(2,'What can')
    with al(ez(z-.4)): box(1560,420,170,176,None,TX['yellow'],6,8,[16,12]); text(1645,525,'free',50,TX['yellow'],1,an='c')
def s08(b):
    label(90,265,'one batch',.1,sz=46,an='l')
    for i in range(8): page(440+i*125,205,96,100,.2+i*.25,'gray',4,i)
    p,m,h=cue(0,'So it works'),cue(1,'each portion'),cue(1,'Then it needs')
    for r,(n,k,w,c,t) in enumerate((('small portions',8,'8 rounds','gray',p),('larger portions',4,'4 rounds','blue',m))):
        y=400+r*220; label(90,y+80,n,t,c,46,'l',340)
        for i in range(k):
            tt=t+.4+i*(.3 if r==0 else .45); X=440+i*125
            with al(ez(tt,.2)): box(X,y,112,130,P[c][0],P[c][1],3,10)
            page(X+(28 if k==8 else 10),y+22,54 if k==8 else 44,86,tt,c,3,i)
            if k==4: page(X+60,y+22,44,86,tt,c,3,i+5)
        label(1480,y+80,w,(t+2.9) if r==0 else h,c,50,'l',340)
    s=cue(1,"it's done"); 
    with al(ez(s)): box(950,620,470,130,None,TX['green'],6,14,[16,12]); text(1185,703,'saved time',54,TX['green'],1,an='c')
    run([(440,555),(1430,555)],p+3.0,1,2.0); run([(440,775),(930,775)],s+.8,1,1.6); note('The numbers are only an example.')
def s09(b):
    R=[('48 × 1',48,2048,1.0,'gray',.2),('25 × 2',25,2176,1.18,'blue',cue(0,'several')),('27 × 2',27,2304,1.42,'blue',cue(0,'several')+1.1),('28 × 2',28,2432,1.65,'blue',cue(0,'several')+2.2)]; w=cue(1,'They pick'); m=cue(1,'But it does')
    label(90,250,'layers × runs',.3,MUT,40,'l')
    for i,(n,l,d,c_,c,t) in enumerate(R):
        x=230+i*440; k='green' if i==2 and G_()>w else c; W_=(d/2048)**2*200*.95; 
        with al(ez(t)):
            text(x+110,560 if 0 else 610,n,50,TX[k],1,an='c')
            for j in range(l): box(x+110-W_/2,550-j*5.4,W_,3.6,P[k][1],None,0,1)
    label(330,665,'normal',.3,'gray',42)
    for i,(n,l,d,c_,c,t) in enumerate(R):
        x=230+i*440; k='green' if i==2 and G_()>w else c; q=m-.4+(0 if i in (0,2) else .8)+i*.1
        with al(ez(q)): box(x-60,740,c_*130*ez(q,.7),60,P[k][1],None,0,6); text(x-60+c_*130+14,786,f'{c_:.1f}×',46,TX[k],1)
    label(90,720,'work',m-.4,MUT,40,'l')
    with al(ez(w)): box(1090,215,320,480,None,TX['green'],6,16)
    label(1250,895,'same time as the normal model',cue(1,'as long as'),'green',46,w=900); label(400,895,'bars wider = wider layers',cue(0,'wider layers'),MUT,38) if G_()<w else None
    a=cue(0,'And they'); run([(340,690),(1660,690)],a-.2,1,2.6); z=cue(1,'How is'); run([(230,825),(1500,825)],z-.8,1,2.6)
def s10(b):
    bs,n_,mt=cue(0,'It keeps'),cue(0,'The normal model'),cue(0,'match the')
    label(90,260,'operations per second',.1,sz=46,an='l')
    for i,(n,v,s,c,t) in enumerate((('normal',189.65,'190 trillion','gray',.3),('Loopie',261.53,'262 trillion','blue',bs+.7))):
        y=300+i*110; label(330,y+58,n,t,c,48,'r'); 
        with al(ez(t+.1)): box(360,y,v*4*ez(t+.1,1),82,P[c][1],None,0,8)
        label(385+v*4,y+58,s,t+.6,c,46,'l',380)
    with al(ez(n_+.4)): box(360+189.65*4,300,(261.53-189.65)*4,82,None,TX['yellow'],5,8,[14,10])
    label(90,620,'time per training step',mt-.3,sz=46,an='l')
    for i,(n,c) in enumerate((('normal','gray'),('Loopie','blue'))): label(330,696+i*80,n,mt-.2,c,48,'r'); progress(360,664+i*80,900,mt,mt+2.4,c)
    label(1300,735,'the same',mt+2.2,'green',54,'l'); z=cue(1,"The two race"); run([(360,850),(1260,850)],z-1,1,2.2); note('Best measured speed of each model in a large search over settings.',935)
A3=[(.11,47.1,48.2),(.18,51.2,53.2),(.33,57.3,58.1),(.47,58.9,59),(.61,60.8,60.3),(.75,61.7,61),(.89,62.6,61)]
def s11(b):
    F=chart(260,780,1450,260,'text read, in billions of tokens','test score, in percent',.1,[('150',.11),('600',.445),('800',.89)],[('40',0),('50',.4),('60',.8)]); L_=cue(0,'But later')
    series(F,[(p[0],(p[2]-40)/25) for p in A3],'gray',.4,L_+.6); series(F,[(p[0],(p[1]-40)/25) for p in A3],'blue',.6,L_+1.2)
    q=F(.89,(62.6-40)/25); label(1490,q[1]-12,'Loopie',.8,'blue',50,'l',330); label(1490,q[1]+66,'normal, larger',.5,'gray',46,'l',340)
    t=L_+.3; p=F(.47,(59-40)/25)
    with al(ez(t)): box(p[0]-32,p[1]-32,64,64,None,TX['yellow'],6,32); text(p[0]+20,p[1]+105,'Loopie passes',48,TX['yellow'],1,an='c')
    z=cue(0,'Or was'); run([(p[0],p[1]+160),(q[0],p[1]+160)],z-.8,2,2.0); note('Average over eight tests. Values read off Figure 3, with its uneven horizontal scale. Loopie: 20B, normal: 30B weights.',935)
def s12(b):
    D=[('0.15B',43,1.1),('0.25B',46.8,.6),('0.5B',61.1,1.7),('1B',62.2,2.2)]; f=cue(0,'four pairs')
    for i,(n,v,d) in enumerate(D):
        x=250+i*400; t=f+i*.6; g=b[1]+.2+i*.35; k=(v-30)*13; q=(v+d-30)*13
        with al(ez(t)): box(x,800-k*ez(t,.6),130,k*ez(t,.6),P['gray'][1],None,0,8); text(x+137,860,n,46,INK,1,an='c'); box(x+145,800-q*ez(t+.2,.6),130,q*ez(t+.2,.6),P['blue'][1],None,0,8)
        label(x+137,800-q-30,f'+{d}',g,'green',56)
    label(90,250,'normal',.1,'gray',48,'l'); label(300,250,'Loopie',.3,'blue',48,'l'); run([(250,825),(1720,825)],f+3,1,2.6); z=cue(1,"The next"); run([(250,825),(1720,825)],z-1.6,2,2.4)
    note('Gain in points. Below: active weights of the normal model. Bars start at 30%. Bar heights read off Figure 4, gains as printed there.',935)
def s13(b):
    T=[cue(0,'two, three'),cue(0,'three, and'),cue(0,'four runs')]; cmp_=cue(0,'They compare'); g=cue(1,'the gap'); k=lambda v:(v-40)*22
    for i,(n,a,c) in enumerate(((2,50,53.5),(3,52.3,57.2),(4,53.4,58.5))):
        x=130+i*580; t=T[i]-.2+i*.3; u=cmp_+.6+i*.7
        with al(ez(t)): text(x+230,850,f'× {n}',54,INK,1,an='c'); box(x+20,790-k(a)*ez(t,.7),190,k(a)*ez(t,.7),P['blue'][1],None,0,8)
        with al(ez(u)): box(x+240,790-k(c)*ez(u,.7),190,k(c)*ez(u,.7),P['gray'][1],None,0,8)
        w=g+i*.6
        with al(ez(w)): box(x+20,790-k(c),190,k(c)-k(a),None,TX['yellow'],5,6,[12,8]); text(x+115,790-k(c)-22,f'{c-a:.1f}',50,TX['yellow'],1,an='c')
    label(90,250,'more runs',.2,'blue',48,'l'); label(420,250,'more layers',cmp_+.4,'gray',48,'l'); label(1810,250,'the gap grows',g+1.8,'yellow',48,'r'); s_=cue(1,"That's why")
    with al(ez(s_)): box(130,300,460,570,None,TX['blue'],6,16)
    run([(130,815),(1720,815)],cmp_+3.2,2,2.4); run([(130,815),(1720,815)],g+2.4,2,2.4); run([(130,815),(1720,815)],b[2]+.2,2,2.3)
    note('Test score after 250 billion tokens, small model, read off Figure 6. Bars start at 40%. The model with more layers also stores more weights, and the work is not exactly matched.',935)
def check_(x,y,t,ok=True,r_=44):
    with al(ez(t,.3)): dot(x,y,r_,P['green' if ok else 'red'][1]); k=r_/44; [line(l,BG,9*k) for l in ([[(x-20*k,y+2*k),(x-5*k,y+18*k),(x+22*k,y-16*k)]] if ok else [[(x-16*k,y-16*k),(x+16*k,y+16*k)],[(x+16*k,y-16*k),(x-16*k,y+16*k)]])]
def s14(b):
    T=[cue(0,'good text'),cue(0,'the mix'),cue(0,'learns from'),cue(0,'finally')]
    with al(1):
        for i,(a,c) in enumerate((('good text','blue'),('code, math, science','purple'),('worked examples','green'),('practice','orange'))):
            x=90+i*450; q=ez(b[1])*(1 if i>1 else 0)
            with al(1):
                with al(ez(T[i])): box(x,300,390,400,NEU,P[c][1],4,16); text(x+195,650,a,fit(a,360,44,1),TX[c],1,an='c'); text(x+195,280,str(i+1),50,TX[c],1,an='c') if False else None
                if i==0: pile(x+110,390,120,170,4,T[0]+.1,.15,'blue')
                if i==1: codecard(x+40,350,140,110,T[1]+.2,'purple'); bx(x+210,350,140,110,'x²','purple',54,None,T[1]+.6); bx(x+125,480,140,110,'H₂O','purple',46,None,T[1]+1)
                if i==2: bx(x+45,370,300,80,'question','gray',40,None,T[2]+.2); arrow((x+195,456),(x+195,500),T[2]+.5); bx(x+45,506,300,80,'answer','green',40,None,T[2]+.6)
                if i==3: person(x+130,460,44,T[3]+.2,'orange'); check_(x+275,450,T[3]+.7)
                if i: arrow((x-54,500),(x-8,500),T[i]-.1)
    z=b[1]; 
    with al(ez(z)): box(76,212,868,502,None,TX['yellow'],6,20); text(510,820,'reading',52,TX['blue'],1,an='c')
    run([(100,250),(1820,250)],.4,1,3,.5,INK); run([(100,860),(1810,860)],z-.3,2,2.0); label(960,900,'from text to thinking',.2,MUT,42) if G_()<b[1] else None
def s15(b):
    c,f,fb=cue(0,'The authors choose'),cue(0,'four times'),cue(0,'They found'); 
    pile(170,420,220,260,5,c,.2,'blue'); label(310,770,'good text',c+.4,'blue',50)
    if G_()<c+.2: [page(170+i*62,300+(i%3)*150,52,70,.1+i*.05,'gray',3,i) for i in range(25)] if G_()<c else None
    for i in range(4): bx(560+i*170,420,150,170,str(i+1),'blue',64,None,f+i*.35)
    label(885,680,'read four times',f+.6,'blue',50); [run([(400,505),(1230,505)],fb+.2,2,2.4)]
    u=b[1]
    for i,(s,w) in enumerate((('code','code'),('math','math'),('science','science'))):
        t=cue(1,w); codecard(1420,250+i*190,150,140,t,'purple') if i==0 else bx(1420,250+i*190,150,140,'x²' if i==1 else 'H₂O','purple',50,None,t); label(1600,335+i*190,s,t,'purple',50,'l')
    z=cue(1,'After that'); run([(310,850),(1500,850)],z,2,2.4); note('Stage 1: 570 billion tokens, read four times. Stage 2: 1.26 trillion tokens.')
def s16(b):
    s_=cue(0,'in small'); D=230*(1-ez(b[1]-.6,.6)); label(90,280+D,'usual',.2,'gray',50,'l')
    for i in range(3): page(330+i*110,205+D,90,120,s_-.5+i*.2,'gray',4,i)
    label(90,400,'one step',s_+.2,MUT,42,'l') if False else None
    g,f=cue(0,'They get better'),cue(0,'But they forget'); label(960,280+D,'reasoning',g,INK,48,'l'); arrow((1330,300+D),(1330,215+D),g+.2,TX['green'],10); label(1440,280+D,'knowledge',f,INK,48,'l'); arrow((1790,215+D),(1790,300+D),f+.3,TX['red'],10)
    if G_()>b[1]-.05:
        h=cue(1,'But every'); q=cue(1,'The authors'); z=cue(1,"The danger"); label(90,480,'Loopie',b[1],'purple',50,'l'); e_=cue(1,'examples')
        n=40*13; k=int(n*lin(h,2.6))
        for i in range(max(3 if G_()>e_-.3 else 0,k)):
            box(330+(i%40)*37,440+(i//40)*27,31,21,P['purple'][1],None,0,3)
        label(90,560,'one step',h+.3,'purple',42,'l'); label(1070,865,'supervised pre-training',q,'purple',54); run([(330,820),(1800,820)],z-1.8,2,2.2)
        with al(ez(z)): box(1420,195,410,130,None,TX['yellow'],6,16)
    note('About 1,000 times as much text per step (Section 4.1). The squares are only a picture.',935)
def s17(b):
    F=chart(180,720,900,290,'text read, in billions of tokens','reasoning test',.1,[('0',0),('1000',.62),('2000',.95)],[('75%',.25),('85%',.75)]); K=chart(1110,720,1810,290,'text read, in billions of tokens','knowledge test',cue(0,'general knowledge')-1.4,[('0',0),('1000',.5),('2000',1)],[('75%',.0),('80%',.83)])
    series(F,[(i/9*.94,(v-70)/20) for i,v in enumerate((75,76.8,79.1,79.8,80.5,81.6,81.7,80.8,82.4,83.9))],'purple',cue(0,'Its reasoning'),2.0)
    series(K,[((i+1)/12,(v-75)/6) for i,v in enumerate((75.9,77.3,78.3,78.4,78.8,79,78.9,79.3,79.25,79.35,79.8,79.8))],'purple',cue(0,'general knowledge'),1.8)
    z=cue(1,'averages'); label(960,890,'many examples in every step',z,'green',48); w=cue(1,'Now only'); run([(180,790),(1810,790)],b[1]+.2,1,2.4); run([(480,910),(1450,910)] if False else [(180,790),(1810,790)],w-.6,2,2.2)
    note('The tests BBH and MMLU. Values read off Figures 10 and 11.',940)
def s18(b):
    d,ar_,aw,sk=cue(0,'it can learn'),0,cue(1,'all are wrong'),cue(1,'skipped'); m=cue(0,'a checker'); s0=cue(0,'several')-.6
    ar_=cue(1,'If all')+.2
    for r,(n,mk,w) in enumerate((('some right',(1,0,1,0),s0),('all right',(1,1,1,1),ar_),('all wrong',(0,0,0,0),aw-.3))):
        y=230+r*205; label(90,y+88,'one problem' if r==0 and G_()<m else n,.1 if r==0 and G_()<m else (m+.2 if r==0 else w),INK,46,'l',310)
        for i,ok in enumerate(mk):
            t=w+i*.35 if r==0 else w+.1+i*.12
            codecard(430+i*230,y,170,150,t,'gray'); check_(430+i*230+165,y+130,(m+.3+i*.35) if r==0 else t+.4,ok,36)
        if r: label(1450,y+90,'skipped',sk+(r-1)*.3,'red',54,'l')
        else: label(1450,y+90,'useful',d,'green',54,'l')
    z=cue(1,'And how'); run([(430,870),(1300,870)],z-.6,2,2.0)
def s19(b):
    s_,q=cue(0,'Two other'),cue(1,'A third'); label(90,250,'text read',.1,sz=48,an='l'); n_=cue(1,'And in math')
    for i,(n,v,c,t,s) in enumerate((('Loopie',3.5,'blue',.4,'3.5 trillion'),('two others',25,'gray',s_,'25 trillion'),('the third',36,'gray',q,'36 trillion'))):
        y=285+i*95; label(490,y+52,n,t,c,48,'r')
        with al(ez(t+.1)): box(520,y,26*v*ez(t+.1,.9),72,P[c][1],None,0,8)
        label(545+26*v,y+52,s,t+.6,c,44,'l',330)
    w=cue(0,'Still'); label(90,640,'general tests, against each of the two',w,INK,46,'l')
    for i in range(7):
        x=1150+i*96; 
        with al(ez(w+.6+i*.12)): box(x,596,80,64,P['blue' if i<5 else 'gray'][1],None,0,8)
    label(90,740,'against the third: behind on most tests',cue(1,'stays ahead'),'yellow',46,'l'); label(90,830,'in math: one of the two is stronger',n_,'yellow',46,'l')
    run([(520,475),(1170,475)],s_+1.6,2,2.2); run([(1150,690),(1810,690)],w+2.2,2,2.4); z=cue(1,"There's something"); run([(90,870),(1800,870)],z-1,2,2.4); note('The two: Nemotron 3 Nano and Nemotron Cascade 2. The third: Qwen3-30B-A3B Thinking.',935)
def s20(b):
    o=cue(0,'Counted'); label(330,300,'time',.2,sz=50); label(330,560,'operations',o,sz=50)
    for i,(n,c,v) in enumerate((('normal','gray',1),('Loopie','blue',1.42))):
        progress(520,260+i*70,700,.5,2.6,c); label(1250,292+i*70,n,.5,c,46,'l') if True else None
        with al(ez(o+.3)): box(520,505+i*80,493*v*ez(o+.3,1),62,P[c][1],None,0,8); text(545+493*v,550+i*80,f'{v:.1f}×',50,TX[c],1)
    a,m=cue(1,'two runs'),cue(1,'Where answering'); bx(110,740,820,130,'two runs: for expensive training','blue',46,None,a); bx(990,740,820,130,'more runs: where answering is cheap?','purple',46,None,m); 
    run([(520,420),(1220,420)],o+2.2,1,2.4); z=cue(1,'The cost'); run([(110,900),(1810,900)],z-1,2,2.4)
def s21(b):
    f=cue(0,'less memory'); s_=cue(0,'faster'); l=cue(0,'larger model')
    for i in range(3): lay(200,700-i*200,420,130,f'layer {i+1}','green',.1+i*.2,50); path([(628,730-i*200),(690,730-i*200),(690,800-i*200),(632,800-i*200)],cue(0,'runs twice')+i*.25,P['green'][1],8)
    label(410,890,'each layer twice',cue(0,'right away'),'green',48)
    for i,(s,w) in enumerate((('less memory',f),('faster training',s_),('larger model',l))): bx(850,250+i*170,460,120,s,'blue',48,None,w); arrow((1080,374+(i-1)*170),(1080,416+(i-1)*170),w-.2) if i else None
    label(1590,430,'beats a',b[1]+.4,sz=50,w=400); label(1590,500,'normal model',b[1]+.6,sz=50,w=400); label(1590,590,'in the same time',cue(1,'same training'),'green',50,w=440); label(1340,840,'arxiv.org/abs/2607.16051',b[1]+1.4,TEAL,42); run([(410,850),(410,280)],s_-1,1,2.4)
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s06': [(208, 898, 1579, 0, 0, 8.5)], 's07': [(150, 275, 360, 0, 0, 3.6)], 's08': [(90, 327, 1321, 0, 0, 2.6)], 's10': [(90, 806, 1581, 0, 0, 9.2)]}
moves(globals(),MOVE)
