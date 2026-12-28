import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('red','#43201F','#E4574C','#FF938A'); color('blue','#143346','#4FB0DC','#8FD3F2')   # red = the loop / Ouro, orange = 2.6B, blue = 1.4B, green = exit gate, gray = normal models
CH=['1 Introduction','3 The model','3.3 Learning to stop','4 Training','5 Results','6 Why it helps','7 Safety, thinking']
kit.SEC={0:'#DDE1E8',1:TX['red'],2:TX['green'],3:TX['blue'],4:TX['red'],5:TX['purple'],6:TX['yellow']}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','A third way'),'s02':(0,'Section 1','The name'),'s03':(1,'Section 3.1','One stack, up to four rounds'),'s04':(1,'Section 3.2','Easy words stop early'),'s05':(1,'Section 3.2','How the gate decides'),'s06':(1,'Section 3.2','A knob for speed'),
's07':(2,'Section 3.3','Learning with every round'),'s08':(2,'Section 3.4','A second lesson for the gate'),'s09':(3,'Section 4','The training path'),'s09b':(3,'Section 4.5','Practice with rewards'),'s10':(4,'Section 5.1','Small, but strong'),'s11':(4,'Section 5.3','What each round adds'),'s12':(4,'Section 5.4','Stopping early'),'s13':(4,'Section 5.4','One set of notes'),
's14':(5,'Section 6.1','More facts?'),'s15':(5,'Section 6.2','Combining facts'),'s16':(5,'Sections 6.2, 6.3','Chains of facts'),'s17':(6,'Section 7.1','Safer with more rounds'),'s18':(6,'Section 7.2','Does it change its mind?'),'s19':(6,'Limits','What it costs'),'s20':(6,'Conclusion','In short')}
kit.FIGPRE=''
FIG={'s03':'Drawn from Figure 3','s04':'Drawn from Figure 3','s05':'Drawn from Equation 3','s06':'Drawn from Equation 3','s07':'Drawn from Equation 4','s08':'Drawn from Equation 5','s09':'Figure 4','s10':'Tables 7 and 8','s11':'Table 10','s12':'Figure 5','s13':'Table 14','s14':'Figure 6','s15':'Figure 6','s16':'Figure 7','s17':'Figure 8','s18':'Figure 9','s19':'Table 10, Sections 5.3 and 8'}
G_=lambda:kit.G.T
def upto(t): return al(1-ez(t-.3,.3))
RX=lambda i:110+i*440      # the four rounds always stand here, 380 wide
def run(P_,t,n=2,d=2.2,gap=.5,c=INK,r_=14):
    for k in range(n): pulse(P_,t+k*(d+gap),t+k*(d+gap)+d,c,r_)
def heads(t,every=.2,y=230,h=100,c='red'):
    for i in range(4): bx(RX(i),y,380,h,f'round {i+1}',c,46,None,t+i*every)
def tick(x,y,t,k=1.0,c='green'): line([(x-22*k,y),(x-5*k,y+18*k),(x+24*k,y-22*k)],TX[c],9*k,ez(t,.3))
def ring(cx,cy,r,q,c,lw=22):
    "a ring drawn up to the share q, starting at the top"
    if q<=0: return
    n=max(2,int(80*q)); line([(cx+r*math.sin(6.283*q*i/n),cy-r*math.cos(6.283*q*i/n)) for i in range(n+1)],c,lw,1,False)
def s00(b):
    title_slide(b[0],['Ouro'],['Scaling Latent Reasoning via','Looped Language Models'],'Rui-Jie Zhu, Zixuan Wang, Kai Hua, and others','ByteDance Seed and partners  ·  October 2025',[('Paper','arxiv.org/abs/2510.25741'),('Models','ouro-llm.github.io')])
    ring(1560,500,210,.93,P['red'][1],30); e=6.283*.93; X,Y=1560+210*math.sin(e),500-210*math.cos(e); dot(X,Y,30,P['red'][1]); dot(X+4,Y-8,6,INK); text(1560,530,'×4',90,TX['red'],1,an='c')
def s01(b):
    if G_()<b[1]-.05:
        h,n,r=cue(0,'hard'),cue(0,"You don't"),cue(0,'just a second'); person(330,500,80,.1,'gray')
        with al(ez(.2)):
            box(720,220,820,620,NEU,P['gray'][1],4,14)
            for i,w in enumerate((.86,.7,.9,.8,.6)): box(780,280+i*112,700*w,40,P['gray'][0] if i!=2 else mix(P['gray'][0],P['yellow'][1],ez(h)),None,0,8)
        q=lin(.3,max(.5,h-.3)); y=524
        for t0,t1 in ((h+.2,h+2.0),(r-.4,r+1.4)): pulse([(785,y),(1410,y)],t0,t1,INK,20)
        path([(1430,y),(1640,y),(1640,430),(745,430),(745,490)],r-1.4,TX['red'],9); label(1660,520,'again',r-.6,'red',54,'l')
        label(330,760,'same brain',n,'gray',46); label(1130,910,'a hard sentence',h,'yellow',46); return
    t=cue(1,'They grow'); label(300,260,'grow bigger',t,'gray',46)
    for i in range(3):
        with al(ez(b[1]+.1 if i==0 else t+i*.5)): s=80+i*62; box(300-s/2,640-s*1.6,s,s*1.6,None,P['gray'][1],5,10)
    label(300,720,'more memory',cue(1,'more memory'),'yellow',42)
    u=cue(1,'write out'); label(880,260,'write out thoughts',u,'gray',46); pages(620,420,520,130,6,u+.2,.3); label(880,720,'long text',cue(1,'the text gets'),'yellow',42)
    v=b[2]; label(1510,260,'look again',v,'red',46); stack(1400,640,220,6,v+.2,40,8,range(6)); L=[(1390,380),(1330,380),(1330,615),(1388,615)]; path(L,cue(2,'the same'),P['red'][1],8); label(1510,720,'same layers',cue(2,'the same'),'red',42)
    z=cue(2,'like a second'); pulse([(1510,630),(1510,380),(1330,380),(1330,615),(1510,615),(1510,380)],z,z+3.2,INK,14)
def s02(b):
    q=lin(.1,cue(0,'The end')-.3)*.94; ring(620,540,240,q,P['red'][1],44)
    if q>.02: e=6.283*q; X,Y=620+240*math.sin(e),540-240*math.cos(e); dot(X,Y,42,P['red'][1]); dot(X+6*math.cos(e),Y-12,8,INK)
    label(620,555,'ouroboros',cue(0,'ouroboros'),'red',48); t=cue(0,'The end'); label(1350,430,'looped',t+.3,'red',80); label(1350,530,'language model',t+.6,sz=80); label(1350,640,'the end feeds the start',t+1.2,MUT,46); z=cue(0,'What does'); 
    pulse([(620+240*math.sin(6.283*i/40),540-240*math.cos(6.283*i/40)) for i in range(38)],z,z+2.8,INK,15)
def s03(b):
    stack(400,850,320,12,.2,40,9,range(12),c2='red'); label(560,910,'the text goes in',.3,'gray',40); label(120,560,'24 layers',cue(0,'a stack'),'red',46,'l',260)
    t=cue(0,'goes back'); path([(730,285),(800,285),(800,835),(734,835)],t,P['red'][1],9); label(820,570,'up to 4 rounds',t+.4,'red',44,'l',360)
    g=cue(0,'passes'); 
    if g<G_()<t+.3: q=lin(g,t+.2-g); dot(560,850-q*580,18,INK)
    if G_()>t+.6: q=min(4*2.4-.001,G_()-t-.6)/2.4 if False else ((G_()-t-.6)/2.4); z0=cue(1,"At some point")+1.6; q=(min(G_(),z0)-t-.6)/2.4%1; kit.G.log.append(round(q,3)); dot(560,850-q*580,18,INK)
    u,v=cue(1,'One predicts'),cue(1,'The other is'); line([(560,262),(560,215),(1200,215),(1200,365),(1226,365)],MUT,6,ez(b[1]+.2,.9),True); bx(1232,280,560,170,'next word','blue',52,'the prediction',u)
    line([(1200,365),(1200,615),(1226,615)],MUT,6,ez(v-.4),True); bx(1232,530,560,170,'exit gate','green',52,'good enough?',v); z=cue(1,"At some point")
    with al(ez(z)): box(1220,518,584,194,None,TX['yellow'],6,16)
def s04(b):
    W_=['The','capital','of','France','is','Paris']; R_=[1,2,1,2,1,4]; e,h,z=cue(0,'Easy'),cue(0,'Hard'),b[1]
    X=words(170,770,W_,.1,'gray',250,96,sz=44); o=[0,2,4,1,3]
    for k,i in enumerate(o):
        for r in range(R_[i]):
            t=e+k*.55+r*.3
            with al(ez(t,.3)): box(X[i]-100,665-r*100,200,84,P['red'][0],P['red'][1],3,10)
        tick(X[i],620-(R_[i]-1)*100,e+k*.55+.7,.9)
    for r in range(4):
        with al(ez(h+r*.4,.3)): box(X[5]-100,665-r*100,200,84,P['red'][0],P['red'][1],3,10)
    w=cue(0,'how much work'); [pulse([(X[i],708),(X[i],640-(R_[i]-1)*100)],w-1.2+i*.35,w+.3+i*.35,INK,14) for i in range(6)]
    tick(X[5],320,h+1.8,.9); label(90,300,'rounds for each word',e,'red',48,'l')
    if G_()>z:
        for i in range(6): 
            with al(ez(z+.2+i*.12)): box(X[i]-46,576-(R_[i]-1)*100,96,76,None,TX['yellow'],5,14)
    note('The words and numbers are only an example.')
PR=[20,40,24,16]; CU=[0,20,60,84,100]; CC=['green','blue','purple','gray']; BX=lambda v:110+v*17
def gate(t,add,lim,L,stop):
    "chances under each round, and their sum on one long bar. L: where the limit stands, stop: (round, t)"
    heads(-1)
    for i,p in enumerate(PR):
        bx(RX(i)+70,350,240,110,f'{p}%',CC[i],58,None,t[i]); 
        q=ez(add[i],.6)
        if q>0: box(BX(CU[i]),660,(CU[i+1]-CU[i])*17*q,70,P[CC[i]][1],None,0,4); line([(RX(i)+190,464),(BX((CU[i]+CU[i+1])/2),652)],TX[CC[i]],4,q,True)
    with al(ez(add[0]-.3)): box(110,660,1700,70,None,MUT,3,4)
    if lim is not None:
        with al(ez(lim)): line([(BX(L),625),(BX(L),770)],TX['yellow'],9); text(BX(L),825,'limit',48,TX['yellow'],1,an='c')
def s05(b):
    c,a,w,h=cue(0,'the chance'),cue(1,'adds these'),cue(1,'When the sum'),cue(1,'Here'); st=max(.6,(w-a)/3)
    gate([c+i*.45 for i in range(4)],[a,a+st,h-.5,99],w+.2,75,None); label(960,560,'chance to stop here',c+.2,'green',46) if G_()<a else None
    with al(ez(h+.3)): box(RX(2)-10,220,400,250,None,TX['yellow'],7,16); text(RX(2)+190,900,'stop after round 3',50,TX['red'],1,an='c')
    z=cue(1,"This limit"); run([(BX(75),760),(BX(75),640),(BX(84),695)],z-1.4,1); pulse([(BX(20),850),(BX(75),850),(BX(95),850),(BX(40),850)],z+.2,z+2.8,TX['yellow'],14)
    note('The numbers are only an example.',955)
def s06(b):
    d,u,n,z=cue(0,'Turn the limit'),cue(0,'Turn it up'),cue(0,'That needs'),b[1]; L=75-35*ez(d+.4,1.2)+52*ez(u+.3,1.3); k=max(i for i in range(4) if CU[i]<L); q=ez(u,1.5)
    gate([-1]*4,[-1,-1 if k>0 else 99,-1 if k>1 else 99,-1 if k>2 else 99],-1,L,None)
    with al(1): box(RX(k)-10,220,400,250,None,TX['yellow'],7,16)
    label(110,900,'sooner',cue(0,'sooner'),'green',54,'l'); label(1810,900,'more careful',cue(0,'more careful'),'blue',54,'r'); label(960,900,'no new training',n+.3,sz=48)
    for i in range(4):
        with al(ez(z+.2+i*.3)*(1-ez(z+1.2+i*.3))): box(RX(i)+62,342,256,126,None,TX['green'],8,16)
    note('The numbers are only an example.',955)
def s07(b):
    p,c,d=cue(0,'every round makes'),cue(0,'every round is'),cue(0,'The gate decides'); heads(-1)
    for i in range(4): arrow((RX(i)+190,335),(RX(i)+190,382),p+i*.2,MUT); bx(RX(i),388,380,90,'checked','blue',42,None,c+i*.25)
    run([(RX(0)+190,520),(RX(3)+190,520)],d+.9,1,2.6); run([(RX(0)+190,520),(RX(3)+190,520)],cue(1,'Soon')+1.2,1,2.4,.5,TX['yellow'])
    l,g,s_,v_=cue(1,'Later'),cue(1,'They get'),cue(1,'Soon'),cue(2,'variety')
    for i in range(4):
        v=lerp(25,[20,23,27,30][i],ez(l+.4,1)); v=lerp(v,[4,6,15,75][i],ez(g,max(1,s_-g+.6))); v=lerp(v,[19,24,28,29][i],ez(v_,1.4))
        with al(ez(d+i*.15)): box(RX(i)+90,830-v*4,200,v*4,P['green'][1],None,0,8)
    label(960,895,'how much each round counts',d+.3,'green',46)
    with upto(b[2]+.3): label(1400,600,'always all four',s_,'yellow',50,'r')
    label(960,640,'all rounds in play',cue(2,'That keeps'),'green',50); z=cue(2,"But another")
    with al(ez(z)): box(RX(3)-10,220,400,268,None,TX['yellow'],7,16)
    note('The green bars are a sketch.',955)
def s08(b):
    bx(110,220,420,120,'the model','gray',48,None,.1); f=cue(0,'frozen'); lock(620,285,f,'blue',k=.9); label(700,300,'frozen',f,'blue',44,'l'); bx(1390,220,420,120,'the gate','green',48,None,cue(0,'The gate')); 
    c=cue(0,'For each'); label(110,420,'how sure is the model of the right word?',c+.3,'gray',42,'l')
    for r,(a,c_,s,w,k) in enumerate(((.35,.8,'go on',cue(1,'go on'),'green'),(.80,.81,'stop',cue(1,'stop.'),'red'))):
        y=455+r*200; t=cue(0,'before and') if r==0 else cue(1,'If almost')-.3
        with al(ez(t)): text(110,y+50,'before',40,MUT,2); box(290,y+8,1000*a,60,P['gray'][1],None,0,6)
        with al(ez(t+.6)): text(110,y+130,'after',40,MUT,2); box(290,y+88,1000*c_*ez(t+.6,.8),60,P['blue'][1],None,0,6)
        with al(ez(w)): text(1600,y+100,s,72,TX[k],1,an='c'); line([(1330,y+78),(1450,y+78)],TX[k],7,1,True)
    for y,t in ((455,cue(2,'not to stop')),(655,cue(2,'not to go'))): 
        with al(ez(t)): box(1460,y,350,150,None,TX['yellow'],6,16)
    z=cue(2,'And what'); run([(320,280),(1390,280)],.8,1); run([(320,360),(1600,360)],z-.9,1,2.8)
    note('A sketch. In the paper, the gain is how much the error drops, and the border lies at 0.005.')
def s09(b):
    bx(90,480,250,130,'web text','gray',42,'3 trillion',.1); e,u,f=cue(0,'eight'),cue(0,'unstable'),cue(0,'went down')
    if G_()<b[1]-.05:
        for i in range(8):
            with al(ez(e+i*.2,.3)*(1-.85*ez(f)*(i>3))): box(480+i*165,480,140,130,P['red'][0],P['red'][1],4,12); text(550+i*165,564,str(i+1),56,INK,1,an='c')
        F=lambda i:(480+i*42,765+(0 if i<7 else 14*(-1)**i*(i-6)**.7)*1.0)
        curve([F(i) for i in range(25)],TX['yellow'],e+.4,2.2); label(1530,782,'unstable',u,'yellow',50,'l',300); run([(215,545),(480,545)],.9,1,1.6); label(810,430,'four rounds',f+.3,'red',50); return
    st=[('more text','3 trillion',cue(2,'more text')),('better text','1.4 trillion',cue(2,'better text')),('long texts','20 billion',cue(2,'long doc')),('Q and A','300 billion',cue(2,'questions')),('reasoning',None,cue(2,'At the end'))]
    lo,sm=cue(1,'For the larger'),cue(1,'The small')
    for r,(n,l,c,y,t) in enumerate((('2.6B','48 layers','orange',290,lo),('1.4B','24 layers','blue',680,sm))):
        path([(345,545),(385,545),(385,y+65),(420,y+65)],t,P[c][1],6); bx(430,y,230,130,n,c,48,l,t)
        if r==0 or G_()>b[1]:
            with upto(b[2]+.2): 
                for i in range(12 if r==0 else 6):
                    k=i<6; tt=(t+.3+i*.05) if k else cue(1,'are copied')+(i-6)*.12
                    with al(ez(tt,.3)): box(800,y+(150 if r==0 else 110)-i*24,320,18,P[c][0] if k else P[c][1],P[c][1],3,4)
        path([(664,y+65),(760,y+65),(760,545),(806,545)],b[2],P[c][1],6)
    for i,(a,_,tt) in enumerate(st):
        if i: arrow((816+i*205-18,545),(816+i*205-2,545),tt,INK,5)
        bx(816+i*205,470,184,150,a,'gray' if i<4 else 'green',38,None,tt)
    label(1320,420,'the same steps for both',b[2]+.8,INK,46); z=cue(2,"Practice with rewards"); run([(816,660),(1820,660)],z-.6,1,2.8)
    note('Tokens of text: 3 trillion, then 3 trillion, 1.4 trillion, 20 billion, and 300 billion. In total, 7.7 trillion.')
def s09b(b):
    W_=['The','capital','of','France','is','Paris']; R_=[1,2,1,2,1,4]; o,f=cue(0,'every word gets'),cue(0,'But the fast'); g=cue(1,'Neither'); C=[]
    for c,(X,n,t,col) in enumerate(((90,'Ouro',o,'red'),(1010,'the fast software',f,'gray'))):
        label(X+400,250,n,t,col,50)
        for i,w in enumerate(W_):
            x=X+i*136
            with al(ez(.1 if c==0 else t+.2)): text(x+62,770,w,34,INK,1,an='c')
            for r in range(R_[i] if c==0 else 4):
                with al(ez(t+.3+i*.12+r*.1,.3)): box(x+4,650-r*100,116,86,P[col][0],P[col][1],3,8)
    label(1410,840,'always the same',cue(0,'a fixed'),'gray',46)
    label(490,840,'different for each word',o+.8,'red',46)
    z=cue(1,'So the models'); run([(152,870),(832,870)],z,1,2.6)
    label(960,912,'two ways tried, no clear gain',g+.3,'yellow',50)
def s10(b):
    A=[('hard math',82.4,59.6),('reasoning puzzles',71.0,71.0),('general knowledge',67.4,73.2)]
    B=[('hard math',90.9,62.3),('reasoning puzzles',80.5,77.7),('hard knowledge',55.7,53.7)]
    first=G_()<b[1]-.05
    D,n1,n2,t0,c,q=(A,'Ouro, 1.4 billion weights','normal, 4 billion weights',b[0]-.5,'blue',cue(0,'On most')+.3) if first else (B,'Ouro, 2.6 billion weights','normal, 8 billion weights',b[1],'orange',cue(1,'even beats'))
    label(470,255,n1,t0,c,44,'l'); label(1130,255,n2,t0+.9,'gray',44,'l')
    for i,(n,a,z) in enumerate(D):
        y=300+i*200; t=q+i*1.0
        with al(ez(t)): text(445,y+82,n,38,INK,1,an='r')
        for k,(v,cc) in enumerate(((a,c),(z,'gray'))):
            with al(ez(t+.25*k)): box(470,y+k*70,v*12*ez(t+.25*k,.7),62,P[cc][1],None,0,6)
    e=(b[1] if first else 99)-.3; z=cue(0,'almost three') if first else cue(1,'on several'); [run([(300,395+i*200),(445,395+i*200)] if False else [(470,435+i*200),(1500,435+i*200)],z+i*.9,1,2.0,.5,TX['yellow']) for i in range(3)]; run([(470,280),(1700,280)],z+4.8,1,2.4)
    note('Longer is better. Percent right in MATH500, BBH, MMLU. The normal model is Qwen3-4B.' if first else 'Longer is better. Percent right in MATH500, BBH, MMLU-Pro. The normal model is Qwen3-8B. On some other tests, it is ahead.',940)
V8=[41.2,60.4,66.7,67.5,66.6,65.8,65.3,64.5]
def s11(b):
    T=[cue(0,'After one'),cue(0,'The second'),cue(0,'The third'),cue(0,'the fourth')]
    for i,v in enumerate(V8):
        x=170+i*205; t=T[i] if i<4 else b[1]+.1+(i-4)*.5; h=v*7.6
        with al(ez(t)): box(x,820-h*ez(t,.6),160,h*ez(t,.6),P['red'][1] if i<4 else P['red'][0],P['red'][1],4,8,None if i<4 else [12,8]); text(x+80,820-h-20,f'{v:.0f}%',44,TX['red'],1,an='c'); text(x+80,875,str(i+1),46,INK,1,an='c')
    label(90,235,'questions right',.1,'gray',44,'l'); label(1810,235,'never trained for this',cue(1,'never trained'),'yellow',46,'r'); label(970,912,'rounds 1 to 8',.3,'gray',32); z=cue(1,"For many"); run([(1500,900),(250,900)],z-1.2,1,3.2)
    note('Knowledge test MMLU, 1.4B model.',935,1450)
def s12(b):
    F=chart(230,790,1450,270,'rounds used, on average','questions right',.1,[(str(i),(i-1)/3.2) for i in(1,2,3,4)],[('40%',0),('50%',.333),('60%',.667),('70%',1)])
    y=lambda v:(v-.4)/.3; g=cue(0,'The green')
    series(F,[((x-1)/3.2,y(v)) for x,v in((1,.403),(2,.598),(3,.662),(4,.675))],'gray',cue(0,'The gray'),1.8,dash=[14,10]); series(F,[((x-1)/3.2,y(v)) for x,v in((1.77,.576),(2.14,.63),(2.53,.661),(2.85,.674),(3.22,.679),(3.7,.68),(4,.681))],'green',g,1.8)
    label(1480,F(1,y(.68))[1]-14,'the gate decides',g+.8,'green',42,'l',380); label(1480,F(1,y(.675))[1]+52,'fixed for all',cue(0,'The gray')+.8,'gray',42,'l',360)
    x=F(2.14/3.2*0+1.5/3.2,0)[0]; w=cue(0,'For the same'); 
    with upto(b[1]+.2): line([(x,F(0,y(.63))[1]+16),(x,F(0,y(.661))[1]-4)],TX['yellow'],9,ez(w),True); label(x-10,300,'more right',w+.2,'yellow',46,'r')
    p=F(1.53/3.2,y(.661)); t=b[1]; q=F(3/3.2,y(.675))
    with al(ez(t)): box(p[0]-26,p[1]-26,52,52,None,TX['yellow'],5,26); line([(p[0],p[1]+28),(p[0],788)],TX['yellow'],4,1,False,[10,8])
    label(p[0]+24,650,'2.5 rounds: 66%',t+.2,'yellow',48,'l'); 
    with al(ez(cue(1,'the full'))): box(q[0]-30,q[1]-30,60,60,None,TX['yellow'],5,30)
    z=cue(1,'That saves'); pulse([(q[0],840-0),(p[0],840)],z-.6,z+1.8,TX['green'],15)
    note('Knowledge test MMLU, 1.4B model. Values read off Figure 5.',935)
def s13(b):
    e,f=cue(0,'And every round'),cue(0,'So four rounds'); r,l=cue(1,'While reading'),cue(1,'the notes of the last')
    X=lambda i:150+i*290
    for i in range(4): notebook(X(i),250,220,260,.4 if i==0 else e+i*.45,'blue' if i<3 else 'red',0,i); label(X(i)+110,570,f'round {i+1}',e+i*.45,sz=44,w=280)
    with upto(b[1]+.1): label(1560,400,'4 × the space',f,'yellow',56,w=520)
    label(1560,300,'reading: all four',r+.2,INK,46,w=520); label(1560,430,'writing: the last',l,'green',46,w=520)
    with al(ez(r+.3)*(1-ez(l-.3))): [box(X(i)-22,236,262,288,None,TX['yellow'],5,16) for i in range(4)]
    for i in range(3): line([(X(i)+10,495),(X(i)+210,265)],RD,11,ez(l+i*.2,.3))
    with al(ez(l+.5)): box(X(3)-22,236,262,288,None,TX['green'],6,16)
    z=cue(2,'So the loop'); run([(X(0),600),(X(3)+220,600)],z-.4,2,2.0)
    s,m=cue(2,'The scores'),cue(2,'the notes shrink')
    label(90,680,'simple math',s,INK,44,'l',330); label(90,820,'hard math',s+.6,INK,44,'l',330)
    for j,(a,z) in enumerate(((78.9,78.9),(82.4,80.4))):
        for k,(v,c) in enumerate(((a,'gray'),(z,'red'))):
            t=s+j*.6+k*.3
            with al(ez(t)): box(400,625+j*140+k*58,v*8,50,P[c][1],None,0,6); text(400+v*8+16,665+j*140+k*58,f'{v:.0f}%',42,TX[c],1)
    label(1210,665,'all four sets',s+.3,'gray',42,'l',260); label(1210,723,'last set only',s+.6,'red',42,'l',260); label(1650,820,'¼ of the notes',m,'green',52,w=420); note('Percent right on GSM8K and MATH-500.',930)
def s14(b):
    label(960,500,'more facts?',.2,'purple',90) if G_()<cue(0,'To test')-.1 else None
    for i,(n,d) in enumerate((('Mia','4 May · law · bank'),('Leo','9 July · art · museum'),('Zoe','2 March · physics · lab'))):
        t=cue(0,'the authors')+i*.9; person(160,310+i*195,40,t,'purple')
        with al(ez(t+.2)): box(260,250+i*195,660,145,NEU,P['purple'][1],3,12); text(295,310+i*195,n,44,TX['purple'],1); text(295,365+i*195,d,38,INK)
    z=cue(0,'Small models'); [pulse([(620,322+i*195),(1400,560)],z+i*.7,z+1.8+i*.7,TX['purple'],15) for i in range(3)]; w=cue(1,'What else'); run([(1360,650),(1610,650)],w-.8,1,2.6)
    label(1400,290,'facts stored per weight',b[1],sz=46,w=760)
    for i,(n,c,w) in enumerate((('without loop','gray','without the'),('with loop','red','with or'))):
        t=cue(1,'with or')+(1-i)*.9*0+i*.9; label(1330,430+i*150,n,t,INK,44,'r',300)
        with al(ez(t+.2)): box(1360,370+i*150,250*ez(t+.2,.7),90,P[c][1],None,0,8); text(1630,432+i*150,'2 bits',46,TX[c],1)
    label(1400,760,'no extra facts',cue(1,"So that's"),'yellow',56,w=760); note('The people shown are examples. “2 bits” is an approximate value.')
def s15(b):
    if G_()<b[2]-.05:
        z=cue(0,'a puzzle'); run([(700,410),(1220,410)],z-.8,1,2.4) if G_()<b[1]-.05 else None
        p=.2; formula(250,[('4','blue'),'×',('7','blue'),'+',('9','orange')],p,130,70,every=.2); label(960,590,'nothing written down',cue(0,'without writing'),'yellow',52) if G_()<b[1]-.05 else None
        u,v=b[1]+.2,cue(1,'in the right')-.3; arrow((960,392),(960,440),u); formula(450,[('28','blue'),'+',('9','orange')],u+.2,130,70); arrow((960,592),(960,640),v); formula(650,[('37','purple'),'→',('14','green')],v+.2,130,70); label(1240,730,'numbers start again at 23',v+.8,'gray',38,'l',560); note('A puzzle in the style of the paper’s test.'); return
    D=[('2 layers',7.5,78.0),('3 layers',11.0,92.2),('6 layers',20.0,35.1)]; t0=b[2]
    label(230,250,'without loop',t0,'gray',46,'l'); label(600,250,'with loop',t0+.3,'red',46,'l'); h=cue(2,'On the longest')
    for i,(n,a,z) in enumerate(D):
        x=230+i*540; t=t0+.8+i*1.1
        for k,(v,c) in enumerate(((a,'gray'),(z,'red'))):
            with al(ez(t+k*.3)): box(x+k*200,800-v*4.9*ez(t+k*.3,.7),170,v*4.9*ez(t+k*.3,.7),P[c][1],None,0,8); text(x+85+k*200,800-v*4.9-20,f'{v:.0f}%',50,TX[c],1,an='c')
        with al(ez(t)): text(x+185,860,n,46,INK,1,an='c')
    z=cue(2,"Sentences are"); run([(230,815),(1680,815)],z-.6,1,3.2)
    with al(ez(h+.4)): box(745,285,420,595,None,TX['yellow'],6,16)
    note('Puzzles right, longest puzzles (up to 24 steps). The loops bring every model to 12 layer runs. A normal 12-layer model gets 35%.',935)
def s16(b):
    T=[cue(0,'look up one'),cue(0,'find the next')]; y=230 
    for i,(n,c) in enumerate((('Anna','gray'),('Ben','blue'),('Carla','green'))): bx(180+i*600,y,300,120,n,c,54,None,[.2,T[0]+.4,T[1]+.4][i])
    for i,s in enumerate(('instructor','teacher')): path([(490+i*600,y+60),(768+i*600,y+60)],T[i]-.2,P['red'][1],8); label(630+i*600,y+38,s,cue(0,s)+.1,'red',42,w=270)
    f=cue(1,'fewer'); F=chart(420,790,1330,460,'number of examples','right answers',b[1],[('few',.05),('many',.95)],[('100%',1),('0%',0)])
    D=[([2,3,4,6,18,51,100,100,100,100],'red','4 rounds'),([2,3,3.5,6,12,26,84,100,100,100],'orange','2 rounds'),([2,3,3,4,5,17,35,74,83,86],'gray','1 round')]
    for r,(V,c,k) in enumerate(D): t=b[1]+.4+r*.8; curve([F(i/9,v/100) for i,v in enumerate(V)],P[c][1],t,1.4,8); label(1400,500+r*80,k,t+.4,c,48,'l')
    a=cue(1,'The authors'); L=[(1500,y+140),(1500,410),(300,410),(300,y+140)]
    for k in range(4): pulse([(330,y+60),(930,y+60),(1530,y+60)],a+.8+k*2.3,a+3+k*2.3,INK,16)
    note('Values read off Figure 7. The test has chains of three facts, with other names.',930)
def s17(b):
    R=random.Random(3); g=cue(0,'gets better'); q=lin(g,4)
    for i in range(44):
        h=i%2; bx_=960+(-1 if h else 1)*(lerp(R.uniform(-160,160),R.uniform(300,600),q)+110*ez(cue(0,'That even'),3)); y=R.uniform(320,690)
        with al(ez(.1+i*.02)): dot(bx_,y,20,P['red' if h else 'green'][1])
    label(470,790,'harmful requests',cue(0,'harmful'),'red',52); label(1450,790,'harmless requests',cue(0,'harmless'),'green',52)
    k=1+int(q*2.999)+(1 if q>=1 else 0); e=cue(0,'That even'); label(960,260,f'after round {k}' if k<2 or True else '',.2,sz=54) if G_()<e else label(960,260,'safer up to round 8',e+.2,'yellow',54)
    z=b[1]; run([(300,850),(1620,850)],z+.3,1,3)
    note('The dots are a sketch of Figure 8, for the 1.4B model.')
def s18(b):
    bx(110,230,820,110,'How do I prepare for civil service?','gray',42,None,.2); bx(990,230,820,110,'How do we prepare for the exam?','gray',42,None,.6); label(960,415,'same meaning?',cue(0,'Do both'),sz=54); r=cue(0,'They read'); h=cue(1,'Only about')
    for i,s in enumerate(['yes','no','no','yes']): label(RX(i)+190,510,f'round {i+1}',r+i*.5,'red',44); bx(RX(i),530,380,120,s,'gray' if s=='no' else 'green',60,None,r+.2+i*.5)
    x0=RX(1)+190; x1=RX(3)+190
    for x in (x0,x1): 
        with al(ez(h)): line([(x,662),(x,700)],TX['yellow'],6)
    with al(ez(h)): line([(x0,700),(x1,700)],TX['yellow'],6)
    n=100; k=cue(1,'the same after')
    for i in range(50):
        with al(ez(h+.3+i*.01)): dot(130+i*34.2,770,13,mix(P['gray'][0],TX['yellow'],ez(k)) if i<18 else P['gray'][0])
    label(110,850,'same answer: 36%',k,'yellow',50,'l'); label(1810,850,'changed: 64%',k+.6,'gray',50,'r')
    run([(RX(0),445),(RX(3)+380,445)],r+2.2,2,2.2); run([(x0,700),(x1,700)],h+2.6,1,2.2,.5,INK); z=cue(2,'It keeps'); run([(RX(0)+190,690),(RX(3)+190,690)] if False else [(RX(0),445),(RX(3)+380,445)],z-1.4,2,2.4)
    note('The questions are adapted from the paper. The answers shown are an example.',930)
def s19(b):
    f=cue(0,'So four'); label(330,240,'stored',.2,'gray',46); label(860,240,'work',cue(0,'full trip'),'red',46)
    for i in range(6):
        with al(ez(.2+i*.06)): box(210,850-(i+1)*24,240,19,P['red'][0],P['red'][1],3,4)
    for r in range(4):
        t=cue(0,'full trip')+.2 if r==0 else f+r*.35
        for i in range(6):
            with al(ez(t+i*.05)): box(740,850-(r*6+i+1)*24,240,19,P['red'][1],None,0,4)
        label(1000,850-r*144-58,f'round {r+1}',t,'red',42,'l')
    m=b[1]; run([(700,850),(700,270)],f+2,1,2.4); run([(700,850),(700,270)],m+2.8,2,2.2)
    label(1500,240,'test score by round',m,'gray',46)
    for i,v in enumerate(V8):
        with al(ez(m+.2+i*.15)): h=(v-35)*13; box(1230+i*72,800-h,56,h,P['red'][1] if i<4 else P['red'][0],P['red'][1],3,6)
    for i in (0,3,7): label(1258+i*72,850,str(i+1),m+.2+i*.15,INK,42)
    label(1660,330,'no better',cue(1,"don't improve"),'yellow',46); note('Right: knowledge test MMLU, 1.4B model. The bars start at 35%.',930)
def s20(b):
    ring(420,480,200,lin(.1,3)*.94,P['red'][1],34); label(420,498,'up to ×4',cue(0,'second look'),'red',56)
    for i,(s,c,w) in enumerate((('stops early on easy words','green','stops early'),('no extra facts','gray',"doesn't store"),('combines facts better','purple','combines'))): bx(860,230+i*130,960,105,s,c,50,None,cue(0,w))
    for i,(s,w) in enumerate((('size','size'),('data','data'),('rounds','number of'))): bx(860+i*325,690,310,110,s,'red' if i==2 else 'gray',50,None,cue(1,w))
    label(1340,890,'arxiv.org/abs/2510.25741',cue(1,'third way'),TEAL,42)
