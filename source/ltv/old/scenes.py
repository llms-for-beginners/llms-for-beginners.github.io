from extra import *
import kit
AF,AS,AT='#3A2A14','#E0A04A','#F2C078'
TF,TS,TT='#1C3220','#7DB56E','#A5D696'
PF,PS,PT='#2A2140','#A283D6','#C9B2F0'
GF,GS='#252A33','#77808E'
A,T,P,N=(AF,AS),(TF,TS),(PF,PS),(GF,GS)
CH=['1 Idea','2 Basics','3 Architecture','4 Training','5 Inference','6 Evidence','6 Choosing','7 Open']
kit.SEC={0:'#DDE1E8',1:'#DDE1E8',2:AT,3:TT,4:PT,5:'#8CC8E8',6:'#8CC8E8',7:'#DDE1E8'}
BL,BF='#8CC8E8','#17303F'
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','More depth, same weights'),'s02':(1,'Section 2.1','Three ways to stack layers'),'s03':(1,'Section 1','The map of design choices'),'s04':(2,'Section 3.1','What do you repeat?'),'s05':(2,'Section 3.2','Does sharing hurt?'),'s06':(2,'Section 6.1','How far can you share?'),
's07':(3,'Sections 4.1, 4.2','Two ways to get a loop'),'s08':(3,'Section 4.4','How corrections travel back'),'s09':(3,'Section 4.3','Teaching the early loops'),'s10':(4,'Section 5.1','Do more loops help?'),'s11':(4,'Section 5.3','When tokens stop at different times'),'s12':(4,'Section 5.2','Stopping isn’t saving'),
's13':(5,'Section 6.1','Spending loops where they matter'),'s14':(5,'Section 6.2','Loops on a phone'),'s15':(5,'Table 1','Faster, but heavier'),'s16':(6,'Section 6.2','Start from your tightest limit'),'s17':(7,'Section 7','Still unsolved'),'s18':(7,'Notes','What to keep in mind'),'s19':(7,'Section 8','The short version')}
FIG={'s02':'Figure 2','s03':'Figure 1','s05':'Table 1','s06':'Figure 5','s08':'Figure 3','s10':'Table 1, Section 6.2','s11':'Figure 4','s13':'Figure 5','s15':'Table 1','s16':'Table 2'}
def s00(b): title_slide(b[0]-.6,['Looped Transformers:','Architecture, Training, and Inference'],None,'Minh Le, Truong Giang Doan, Bao-Ngoc Dao, Minh Chu Xuan, et al.','Georgia Tech, Hanoi Univ. of Science and Technology, and others · November 2026',[('Paper','arxiv.org/abs/2611.35712'),('List','github.com/ngocdaobao/Awesome-Looped-Transformers')])
def pulse(P,t0,t1,c,r=13):
    "a dot that travels along the path between two times"
    q=ez(t0,t1-t0)
    if q<=0 or q>=1: return
    if kit.G.probe: kit.G.log.append(('pulse',round(q,4))); return
    D=[math.dist(a,b_) for a,b_ in zip(P,P[1:])]; rem=sum(D)*q
    for a,b_,d in zip(P,P[1:],D):
        if rem<=d: dot(a[0]+(b_[0]-a[0])*rem/d,a[1]+(b_[1]-a[1])*rem/d,r,c); return
        rem-=d
def s01(b):
    with al(ez(b[0]+.2)): text(90,250,'Normal',34,INK,1); text(90,292,'each layer once',26,MUT)
    for i in range(6):
        with al(ez(b[0]+.5+i*.25)): bx(400+i*215,220,150,96,f'layer {i+1}',N,28); (ar((400+i*215-60,268),(400+i*215-6,268),c=MUT,lw=4) if i else None)
    pulse([(340,268),(1700,268)],b[0]+2.2,b[0]+5.2,BL)
    with al(ez(b[1]+.2)): text(90,500,'Looped',34,BL,1); text(90,542,'same layers again',26,MUT)
    for i in range(2):
        with al(ez(b[1]+.4+i*.25)): bx(400+i*215,470,150,96,f'layer {i+1}',(BF,BL),28); (ar((555,518),(609,518),c=BL,lw=4) if i else None)
    with al(ez(b[1]+1)): line([(770,518),(850,518),(850,650),(330,650),(330,518),(392,518)],BL,5,ez(b[1]+1.1,1),True); text(590,696,'back through the same weights',28,BL,1,an='c')
    pulse([(400,518),(850,518),(850,650),(330,650),(330,518),(400,518),(850,518),(850,650),(330,650),(330,518),(400,518),(765,518)],b[1]+2.4,b[1]+6.4,INK)
    with al(ez(b[1]+2.2)): text(960,500,'6 layers of depth',32,INK,1); text(960,546,'from 2 layers of weights, looped 3 times',28,MUT,2)
    with al(ez(b[2]+.2)): box(90,770,1740,120,NEU,BL,3); text(960,846,'When is looping actually worth it?',42,INK,1,an='c')
def s02(b):
    X=[90,690,1290]; NM=['Normal','Strict sharing','Relaxed sharing']; SB=['different weights each time','identical core every pass','shared core, small extras']
    cols=[('#4A5160','#8A93A3'),('#5A4A3A','#C9A27A'),('#3E5548','#86BF9A'),('#4B3F66','#A590D8')]
    for k in range(3):
        with al(ez(b[k]+.2)):
            box(X[k],196,540,520,NEU,LINE,2,14); text(X[k]+270,250,NM[k],36,(INK,AT,AT)[k],1,an='c'); text(X[k]+270,290,SB[k],25,MUT,2,an='c')
            for i in range(4):
                with al(ez(b[k]+.6+i*.3)):
                    y=610-i*96; c=cols[i] if k==0 else A
                    bx(X[k]+130,y,280,74,(f'layer {i+1}' if k==0 else 'core'),c,30)
                    if i: ar((X[k]+270,y+96),(X[k]+270,y+76),c=MUT,lw=3)
                    if k==2: box(X[k]+424,y+12,64,50,cols[i][0],cols[i][1],2.5,8); text(X[k]+456,y+46,'+'+str(i+1),25,INK,1,an='c')
    with al(ez(b[3]+.2)):
        for i,(s,w,c) in enumerate((('layers in the core',360,AS),('×',60,None),('loops',210,AS),('=',60,None),('depth you run',330,BL))):
            x=[200,585,670,905,990][i]
            if c: box(x,752,w,72,AF if c==AS else BF,c,3); text(x+w/2,799,s,30,INK,2,an='c')
            else: text(x+w/2-10,802,s,40,INK,1,an='c')
    with al(ez(b[3]+2.6)): text(1370,782,'here: 1 × 4 = 4',30,AT,1); text(1370,820,'one core layer, four loops',25,MUT,2)
def s03(b):
    C=[('Architecture',A,AT,['What is repeated','How weights are shared','What passes between loops']),('Training',T,TT,['Where it starts from','How many loops it practises','Which loops are checked','How corrections flow back']),('Inference',P,PT,['How many loops to run','When to stop','Whether it’s really faster'])]
    with al(ez(b[0]+.3)): box(90,250,70,600,GF,GS,3); 
    if not kit.G.probe:
        with al(ez(b[0]+.3)): ctx.save(); ctx.translate(137,550); ctx.rotate(-math.pi/2); text(0,0,'Looped transformers',34,INK,1,an='c'); ctx.restore()
    for i,(n,c,tc,L) in enumerate(C):
        yc=(330,560,790)[i]; t=b[i+1]
        with al(ez(b[0]+1+i*.3)): line([(160,yc),(250,yc)],GS,3); bx(250,yc-48,330,96,n,c,36)
        hh=len(L)*52
        for j,l in enumerate(L):
            y=yc-hh/2+j*52+4
            with al(ez(t+.5+j*.55)): line([(580,yc),(660,yc),(660,y+22),(720,y+22)],GS,2); box(720,y,900,45,c[0],None,0,8); text(745,y+32,l,28,tc,2)
def s04(b):
    with al(ez(b[0]+.3)): text(90,236,'One layer',32,AT,1); bx(90,262,200,90,'layer',A,30); line([(190,352),(190,400),(60,400),(60,307),(84,307)],AS,4,1,True)
    with al(ez(b[0]+2)): text(560,236,'A block of layers',32,AT,1); [bx(560+i*170,262,150,90,f'layer {i+1}',A,27) for i in range(4)]; line([(1140,352),(1140,400),(530,400),(530,307),(554,307)],AS,4,1,True)
    for k,(y,n,c,t,s) in enumerate(((470,1,'6 loops × 1 layer',b[1]+2.4,'6 steps deep'),(600,4,'6 loops × 4 layers',b[1]+4.8,'24 steps deep'))):
        with al(ez(t)): text(90,y+46,c,30,INK,2)
        for i in range(6):
            for j in range(n):
                with al(ez(t+.2+(i*n+j)*.05,.3)): box(440+(i*(n*46+16))+j*46,y+6,40,62,AS if i%2==0 else '#A97732',None,0,5)
        with al(ez(t+1.2)): text(1632 if n==4 else 860,y+48,s,28,AT,1)
    with al(ez(b[2]+.3)):
        bx(330,775,210,84,'input',N,30); 
        for i in range(3): bx(700+i*330,775,200,84,f'loop {i+1}',A,30); ar(((545,817) if i==0 else (905+(i-1)*330,817)),(694+i*330,817),c=MUT,lw=4)
    with al(ez(b[2]+2)): line([(435,770),(435,730),(1460,730)],AS,4,ez(b[2]+2,1.2)); [ar((800+i*330,730),(800+i*330,770),c=AS,lw=4) for i in range(3)]; text(1500,741,'reminder of the input',26,AT,2)
    note('Huginn is one model that feeds the input back in at every loop.')
def s05(b):
    for k,(n,m,c,t) in enumerate((('24 different layers',24,GS,b[1]+.2),('12 layers, run twice',12,AS,b[1]+1.8))):
        y=210+k*105
        with al(ez(t)): text(90,y+44,n,30,INK if k==0 else AT,1)
        for i in range(24):
            with al(ez(t+.2+i*.03,.3)): box(480+i*55,y,46,66,(c if i<12 or k==0 else AF),c,2.5,7)
    with al(ez(b[1]+3)): text(1470,418,'second time around: same weights',25,AT,2,an='c')
    with al(ez(b[2]+.2)): text(90,480,'Math problems, % right',32,INK,1); text(90,518,'higher is better',25,MUT)
    bars(90,545,[('Normal',29.3,GS),('Looped',34.3,AS)],b[2]+.8,45,470,170,72,92,'{:.1f}',.7,30)
    with al(ez(b[3]+.2)): text(1000,480,'Text prediction, perplexity',32,INK,1); text(1000,518,'lower is better',25,MUT)
    bars(1000,545,[('Normal',7.40,GS),('Looped',7.90,AS)],b[3]+.6,10,560,170,72,92,'{:.2f}',.6,30)
    with al(ez(b[3]+2.6)): box(90,770,1740,110,NEU,AS,3); text(960,840,'Better at reasoning, worse at predicting text',38,AT,1,an='c')
    note('Saunshi et al., 2025. Both models trained on 250 billion tokens and ran 24 layers.')
def s06(b):
    D=[(12,2,5.0),(8,3,-.9),(6,4,.5),(4,6,-4.5)]; y0=540; sc=48
    with al(ez(b[0]+.2)): text(90,226,'Change in math accuracy, against a normal 24-layer model (points)',29,INK,1); line([(220,y0),(1700,y0)],GS,3); text(200,y0+9,'0',26,MUT,an='r')
    for i,(l,r,v) in enumerate(D):
        x=320+i*350; t=(b[1]+.4 if i==0 else b[1]+3+i*.7 if i<3 else b[2]+.4); q=ez(t,.9); c=BL if v>1 else COR if v<-1 else GS
        with al(ez(b[0]+.8+i*.3)): text(x+90,840,f'{l} layers',30,INK,1,an='c'); text(x+90,878,f'run {r} times',25,MUT,2,an='c')
        h=abs(v)*sc*q; box(x,y0-h if v>0 else y0,180,h,c,None,0,4)
        with al(q): text(x+90,(y0-h-18) if v>0 else (y0+h+42),('+' if v>0 else '−')+f'{abs(v):.1f}',36,c if c!=GS else INK,1,an='c')
    with al(ez(b[2]+2.6)): text(1420,350,'too much sharing',29,COR,1,an='c'); ar((1420,368),(1440,520),c=COR,lw=4)
    note('Saunshi et al., 2025. Every model runs 24 layers in total.')
def s07(b):
    with al(ez(b[0]+.3)): text(90,240,'From the beginning',34,TT,1); bx(90,270,280,110,'random weights',N,29); ar((380,325),(500,325),c=TS,lw=5); bx(510,270,300,110,'looped model',T,31)
    with al(ez(b[0]+3)): text(1000,240,'From a trained model',34,TT,1); bx(1000,270,280,110,'normal model',N,29,'already trained'); ar((1290,325),(1410,325),c=TS,lw=5); bx(1420,270,300,110,'looped model',T,31,'keep training')
    with al(ez(b[1]+.6)): box(975,196,780,205,None,TT,3,14,[12,9])
    with al(ez(b[1]+3)): text(1365,444,'small extra weights per loop can help',28,TT,1,an='c')
    for k,(y,n,R,t) in enumerate(((560,'Fixed depth',[4]*6,b[2]+1.2),(710,'Random depth',[2,6,3,8,4,5],b[2]+3.8))):
        with al(ez(t)): text(90,y+44,n,31,TT,1); text(90,y+80,('always the same','a different number each time')[k],23,MUT)
        for i,r in enumerate(R):
            for j in range(r):
                with al(ez(t+.3+i*.15)): box(460+i*230+j*25,y+14,20,60,TS,None,0,4)
    with al(ez(b[2]+1)): text(460,535,'loops used in each training example',25,MUT)
    note('Huginn trained with random depths, averaging 32 loops.')
def s08(b):
    N3=[('Check only the end',b[1]),('Check an early loop too',b[2]),('Cut the path',b[3])]
    for k,(n,t) in enumerate(N3):
        y=236+k*230
        with al(ez(b[0]+.3+k*.2)):
            text(90,y+62,n,31,TT,1)
            for i in range(4): bx(560+i*260,y+16,170,80,f'loop {i+1}',T if not(k==2 and i<2 and G.T>t+.6) else N,29); (ar((560+i*260-84,y+56),(560+i*260-6,y+56),c=MUT,lw=4) if i else None)
            ar((1516,y+56),(1590,y+56),c=MUT,lw=4)
            bx(1596,y+16,170,80,'check',(BF,BL),29)
        s0=1425 if k<9 else 0; e0={0:645,1:645,2:1165}[k]
        with al(ez(t+.3)): line([(1680,y+100),(1680,y+146),(e0,y+146),(e0,y+104)],COR,5,ez(t+.4,1.6),True)
        if k==1:
            with al(ez(t+2)): dot(990,y+124,1,COR); bx(870,y-32,120,42,'check',(BF,BL),23); ar((990,y-10),(1040,y-10),(1040,y-1),c=BL,lw=1) if 0 else None; line([(905,y+16),(905,y+10)],BL,4); line([(862,y-12),(645,y-12),(645,y+10)],COR,4,ez(t+2.2,.9),True)
        if k==2:
            with al(ez(t+.8)): text(1040,y+158,'✕' if 0 else '',30,COR); line([(1046,y+36),(1070,y+76)],COR,6); line([(1070,y+36),(1046,y+76)],COR,6); text(600,y+146,'no correction: saves memory',26,MUT,2)
    note('Orange-red: corrections flowing backward. Redrawn from the paper’s description of Figure 3.')
def s09(b):
    with al(ez(b[0]+.2)): text(90,236,'How hard you push the first exit',31,INK,1)
    for i,(n,u,v,t) in enumerate((('tiny push',42.1,52.4,b[0]+.6),('small push',46.0,52.6,b[0]+2.6),('hard push',48.5,52.2,b[1]+.4))):
        y=262+i*170
        with al(ez(t)):
            text(90,y+80,n,29,TT,1); q=ez(t+.2,.8)
            for j,(a,c,l) in enumerate(((u,TS,'first exit'),(v,'#4F7D8F','final answer'))): w=480*(a-35)/20*q; box(290,y+16+j*62,w,52,c,None,0,4); text(302,y+51+j*62,l,24,BG if j==0 else INK,2); text(290+w+14,y+53+j*62,f'{a:.1f}',29,INK,1)
    with al(ez(b[2]+.2)): text(1080,236,'Rewarding the loops along the way',31,INK,1); text(1080,274,'MATH-500, % right, Ouro 2.6B Thinking',25,MUT)
    for i,(n,v,c) in enumerate((('Reward the end only',71.6,GS),('Reward every loop',86.0,TS))):
        x=1130+i*340; q=ez(b[2]+.8+i*1,.9); h=460*v/100*q; box(x,800-h,240,h,c,None,0,5)
        with al(q): text(x+120,800-h-18,f'{v:.1f}',40,INK,1,an='c')
        with al(ez(b[2]+.4)): text(x+120,840,n,25,MUT if i==0 else TT,2,an='c')
    note('Left: bars start at 35%. Bae et al., 2025, a two-loop model. Right: Williams et al., 2026, up to 2,048 tokens per answer.')
def s10(b):
    with al(ez(b[0]+.3)): text(90,236,'Common sense test, % right',32,PT,1); text(1010,236,'Speed, tokens per second',32,PT,1)
    for i,(r,a,s) in enumerate(((8,58.54,726),(16,64.67,380),(32,65.21,201))):
        t=b[1]+.4+i*2.2; q=ez(t,.8); x=130+i*260; h=440*(a-50)/18*q
        with al(ez(b[0]+.6)): text(x+90,820,f'{r} loops',29,INK,2,an='c'); text(x+90+920,820,f'{r} loops',29,INK,2,an='c')
        box(x,780-h,180,h,PS,None,0,5)
        with al(q): text(x+90,780-h-16,f'{a:.1f}',34,INK,1,an='c')
        u=b[2]+1+i*1.3; q=ez(u,.8); h=440*s/760*q; box(x+920,780-h,180,h,'#5B7F95',None,0,5)
        with al(q): text(x+1010,780-h-16,str(s),34,INK,1,an='c')
    with al(ez(b[1]+5.4)): text(600,312,'only +0.5',30,AT,1); line([(520,346),(770,332)],AT,4)
    note('Huginn, 3.5B parameters (HellaSwag). Accuracy bars start at 50%. Speed is from a separate test on an RTX 6000 Ada.')
def s11(b):
    X=[620,1300]; 
    with al(ez(b[0]+.3)): text(X[0]+90,226,'token A',32,INK,1,an='c'); text(X[1]+90,226,'token B',32,INK,1,an='c'); [text(90,308+i*0+ (3-i)*128+20,f'loop {i+1}',28,MUT,2) for i in range(4)]
    for i in range(4):
        y=270+(3-i)*128
        for k in range(2):
            on=k==1 or i<2; t=b[1]+.4+(i*.5 if k==0 else 1.8+i*.5)
            if on:
                with al(ez(t)): bx(X[k],y,180,86,'ran',P,28); (ar((X[k]+90,y+126),(X[k]+90,y+90),c=PS,lw=4) if i else None)
            else:
                with al(ez(b[1]+1.6)): box(X[k],y,180,86,None,GS,2,10,[8,8]); text(X[k]+90,y+53,'stopped',25,MUT,2,an='c')
    with al(ez(b[2]+.2)*(1-ez(b[2]+4))): line([(1290,441),(812,441)],COR,5,ez(b[2]+.4,.9),True); text(1050,422,'nothing here',28,COR,1,an='c')
    with al(ez(b[2]+4.2)): line([(1290,430),(1060,430),(1060,560),(812,560)],TS,5,ez(b[2]+4.4,1),True); text(1050,612,'Huginn: use the older notes',28,TT,1,an='c')
    with al(ez(b[3]+.2)): line([(1290,455),(1180,455)],AS,5); box(1130,432,46,46,None,AS,4,23); line([(1138,470),(1168,440)],AS,4); text(1500,400,'Mixture of Recursions:',28,AT,1); text(1500,440,'leave it out',28,AT,1)
    with al(ez(b[3]+1.4)): box(90,800,1740,86,NEU,PS,3); text(960,856,'Stopping early changes what the other tokens can see',33,PT,1,an='c')
    note('Redrawn from the paper’s description of Figure 4.')
def s12(b):
    for k,(n,t) in enumerate((('What you’d expect',b[0]+.4),('What the code did',b[1]+.4))):
        y=236+k*235
        with al(ez(t)): text(90,y+66,n,31,PT,1)
        for i in range(4):
            with al(ez(t+.4+i*.35)):
                run=k==1 or i<2; box(560+i*270,y+10,210,96,(PF if i<2 else CL) if run else None,(PS if i<2 else COR) if run else GS,3,10,None if run else [8,8]); text(665+i*270,y+68,f'loop {i+1}' if run else 'skipped',29,INK if run else MUT,2,an='c')
        with al(ez(t+1.2)): text(935,y+150,'answer chosen here',26,BL,1,an='c'); ar((935,y+122),(935,y+110),c=BL,lw=4)
        if k==1:
            with al(ez(t+2.6)): text(1340,y+150,'still running: no time saved',26,COR,1,an='c')
    with al(ez(b[2]+.2)): box(90,745,1740,120,NEU,PS,3); text(960,821,'Measure real time on real hardware, not the loop count',38,PT,1,an='c')
    note('Vendrell et al., 2026, checked the released Ouro code. An illustration with four loops.')
def s13(b):
    W=['The','robot','gripped','the','fragile','cup']; H=[1,2,1,1,2,2]
    with al(ez(b[0]+.2)): text(90,232,'Harder words go around again (illustration)',30,INK,1)
    for i,(w,h) in enumerate(zip(W,H)):
        with al(ez(b[0]+.5+i*.2)): text(200+i*290,500,w,32,INK,1,an='c')
        for j in range(h):
            with al(ez(b[0]+1.4+i*.25+j*.3)): box(130+i*290,410-j*62,140,52,BF,BL,2.5,8); text(200+i*290,446-j*62,f'pass {j+1}',24,INK,2,an='c')
    with al(ez(b[1]+.2)): text(90,590,'Accuracy',31,INK,1); text(90,672,'+0.6 points',52,BL,1); text(700,590,'Computation',31,INK,1)
    bars(700,612,[('Normal',100,GS),('Adaptive',74.5,BL)],b[1]+1.2,100,760,190,62,78,'{:.1f}%',.6,28)
    with al(ez(b[2]+.3)): box(90,800,1740,84,NEU,AS,2); text(960,854,'Small gain, and token routing and note-keeping changed at the same time',30,AT,1,an='c')
    note('Bae et al., 2025 (expert-choice MoR-2). Both models trained on 20 billion tokens.')
def s14(b):
    with al(ez(b[0]+.3)):
        box(130,210,330,610,NEU,GS,4,44); box(154,262,282,500,BG,LINE,2,10); text(295,330,'125M',56,BL,1,an='c'); text(295,374,'parameters',27,MUT,2,an='c')
        for i in range(5): box(190,420+i*58,210,42,BF,BL,2,7); text(295,449+i*58,'layer ×2' if G.T>b[1]+.3 else 'layer',24,INK,2,an='c')
    with al(ez(b[1]+.3)): text(600,236,'Common sense, % right',31,INK,1)
    bars(600,262,[('Each layer once',46.3,GS),('Each layer twice',47.0,BL)],b[1]+.8,60,740,300,62,82,'{:.1f}',.6,28)
    with al(ez(b[2]+.2)): text(600,500,'Time on an iPhone 13, milliseconds',31,INK,1)
    bars(600,526,[('Once',15.6,GS),('Twice',16.0,BL),('Normal, 60 layers',29.0,'#A8685E')],b[2]+1,38,740,300,62,82,'{:.1f}',1.1,28)
    with al(ez(b[2]+5)): text(600,830,'Twice the depth, for almost no extra time',32,BL,1)
    note('MobileLLM and MobileLLM-LS, Liu et al., 2024. The accuracy gain is small: 0.7 points.')
def s15(b):
    with al(ez(b[0]+.2)): text(90,250,'Time, seconds',34,INK,1)
    bars(90,280,[('Written reasoning',15.16,GS),('Looped reasoning',11.47,BL)],b[0]+.8,20,1050,360,80,104,'{:.1f}',1,30)
    with al(ez(b[1]+.2)): text(90,560,'Peak memory, GiB',34,INK,1)
    bars(90,590,[('Written reasoning',3.3,GS),('Looped reasoning',6.3,COR)],b[1]+.6,8,1050,360,80,104,'{:.1f}',.8,30)
    with al(ez(b[1]+2.6)): box(90,810,1740,82,NEU,COR,3); text(960,863,'Check both before you put it on a robot',33,INK,1,an='c')
    note('LLoCoT against ordinary reasoning fine-tuning, García et al., 2026. One request at a time on an H100. The robot line is mine.')
def s16(b):
    R=[('Little storage','Loop it. Compare with a normal model of the same size.',b[1],AS),('Little memory','Measure the peak, with long inputs and bigger batches.',b[2],COR),('You have a trained model','Try relaxed sharing. Count the extra weights.',b[3],TS),('Easy and hard requests mixed','Let tokens stop early. Check real speed and delays.',b[4],PS)]
    with al(ez(b[0]+.3)): text(90,236,'Your tightest limit',28,MUT,2); text(740,236,'What to try, and what to check',28,MUT,2)
    for i,(h,s,t,c) in enumerate(R):
        y=262+i*158
        with al(.35*ez(b[0]+.6+i*.3)+.65*ez(t+.1)): box(90,y,1740,138,NEU,c if G.T>t else LINE,3); box(90,y,12,138,c,None,0,4); text(130,y+82,h,33,INK,1)
        with al(ez(t+.5)): text(740,y+82,s,31,INK,2)
def s17(b):
    Q=[('Make each loop count','Which designs keep improving instead of repeating?',b[0]+.8,AS),('Early answers against final answers','Pushing one can weaken the other',b[0]+3.6,TS),('Choosing the number of loops','It should still work on inputs the model hasn’t seen',b[1]+.2,PS),('Real savings','Fewer loops should mean less time and memory',b[1]+3,BL)]
    for i,(h,s,t,c) in enumerate(Q):
        x=90+(i%2)*885; y=215+(i//2)*340
        with al(ez(t)): box(x,y,855,300,NEU,c,3,16); text(x+45,y+110,str(i+1),70,c,1); text(x+130,y+100,h,33,INK,1); yy=y+170; text(x+130,yy,s,27,MUT,2)
def s18(b):
    cards([('A survey, not an experiment','Each result is compared only with its own baseline, so don’t rank the models by these numbers.',b[0]+.1,BL),
     ('Small gains, uncertain','Many differences are under a point, and statistical significance isn’t established.',b[1]+.1,AS)],270,220,184)
    with al(ez(b[1]+2.5)): text(90,770,'For this video: Figure 1 was read as an image. Figures 2 to 5 were redrawn from the paper’s text, so layouts are mine.',25,MUT)
def s19(b):
    cards([('More depth from the same weights','12 layers run twice beat 24 different layers at math, but not at predicting text',b[0]+.2,AS),
     ('Gains fade, costs don’t','Going from 16 to 32 loops: half a point better, almost half the speed',b[1]+.2,PS),
     ('Ask what you’re short of','Storage, memory, time or a trained model to start from. Then measure that.',b[2]+.2,TS)],230,200,170)
