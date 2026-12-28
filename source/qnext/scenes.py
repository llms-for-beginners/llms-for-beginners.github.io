import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('green','#163626','#3BA57A','#8FE0BD'); color('blue','#1A2F57','#5581CC','#A6C3F7'); color('orange','#45300F','#E09B3C','#F7C483'); color('purple','#362A47','#A07BC4','#D6BDF0'); color('red','#431D20','#D9484C','#F79A9A')   # Figure 1: green memory layers, blue sparse attention, orange gated reading, purple phrase table
CH=['1 The goal','2.1.1 Memory','2.1.2 Sparse attention','2.2 Four lanes','2.3 Phrase table','3 Training','4 Results','5 Conclusion']
kit.SEC={0:'#DDE1E8',1:TX['green'],2:TX['blue'],3:TX['orange'],4:TX['purple'],5:TX['yellow'],6:TX['green'],7:TX['blue']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','The goal'),'s02':(0,'Section 1','The four parts'),'s03':(1,'Section 2.1.1','The running memory'),'s04':(1,'Section 2.1.1','Does the mix work?'),'s05':(2,'Section 2.1.2','Attention where it matters'),'s06':(2,'Section 2.1.2','Does skipping text hurt?'),'s07':(3,'Section 2.2','Four lanes with gates'),'s08':(3,'Section 2.2','With small numbers'),'s09':(3,'Section 2.2','What the lanes are used for'),'s10':(4,'Section 2.3','The phrase table'),'s11':(4,'Section 2.3.2','How large should it be?'),'s12':(5,'Section 3.3','The stress test'),'s13':(5,'Section 3.2','Larger batches from the start'),'s14':(6,'Section 4','Against the older flagship'),'s15':(7,'Section 5','Shortcuts that failed later'),'s16':(7,'Section 5','In short')}
FIG={'s01':'Table 11','s02':'Drawn from Figure 1','s03':'Drawn from Equations 1 to 3','s04':'Table 1','s05':'Drawn from Figure 3','s06':'Tables 2, 3, Figure 6','s07':'Drawn from Equations 30 to 34','s08':'Drawn from Equation 32','s09':'Drawn from Figure 7','s11':'Table 9','s12':'Drawn from Figure 10','s13':'Drawn from Figure 8','s14':'Table 11'}
G_=lambda:kit.G.T
LC=('green','blue','orange','purple')
def s00(b):
    title_slide(b[0],['On the Design of','Qwen3.8-Next','Architecture'],['Evaluation, Efficiency, and Training Stability'],'Qwen Team','Alibaba  ·  August 2026',[('Paper','arxiv.org/abs/2608.30320')])
    for i,(s,c) in enumerate((('sparse attention','blue'),('memory','green'),('memory','green'),('memory','green'))): bx(1390,250+i*105,390,86,s,c,40,None,-9)
    bx(1390,690,390,86,'phrase table','purple',40,None,-9)
def sweep(P_,t,d=2.2,c='yellow'): pulse(P_,t,t+d,TX[c],15)
def helpers(y,q,m,k=355):
    "the reader and her four helpers. q: times of the pictures, m: times of the model's names under them"
    X=[430+i*365 for i in range(4)]; u=200
    notebook(X[0]+20,y,u,240,q[0],'green',2)
    for i in range(9): page(X[1]-5+(i%3)*85,y+(i//3)*83,72,72,q[1]+i*.04,'blue' if i in(1,5) and G_()>q[1]+.8 else 'gray',2,i)
    for i in range(4):
        with al(ez(q[2]+i*.2)): 
            bX,bY=X[2]-15+(i%2)*130,y+(i//2)*126; box(bX,bY,118,112,P['orange'][0],P['orange'][1],4,8); [box(bX+18,bY+22+j*26,(80,54,68)[(i+j)%3],10,P['orange'][1],None,0,4) for j in range(3)]
    with al(ez(q[3])):
        line([(X[3]-20,y+240),(X[3]+250,y+240)],P['gray'][1],10)
        for i,(w,h) in enumerate(((36,170),(48,200),(74,215),(40,160))): box(X[3]-5+(0,44,100,182)[i],y+234-h,w,h,P['purple'][1] if i==2 else P['gray'][0],P['purple'][1] if i==2 else P['gray'][1],3,5)
    for i,(s,c) in enumerate((('running memory','green'),('sparse attention','blue'),('four lanes','orange'),('phrase table','purple'))): bx(X[i]-45,y+k,335,110,s,c,38,None,m[i])
    return X
def s01(b):
    t,u,v=cue(0,'A model is'),cue(0,'it only uses'),cue(0,'The new model'); awake(397,20,120,300,480,480,.1,u,17,'blue',4,1.3); label(360,850,'older model',.4,'blue',44)
    awake(125,11,760,492,264,288,v,v+.9,6,'green'); label(892,850,'new model',v+.3,'green',44)
    label(360,265,'17 billion used',u+.5,'blue',38); label(892,455,'6 billion used',v+1.2,'green',38); note('One square: a billion parameters. Older model: Qwen3.7-Plus. The phrase table is not counted here.')
    if G_()>b[1]-.05:
        X,Y,z=1290,330,150; p,q,r=cue(1,'A third of the parts'),cue(1,'and a third of the text'),cue(1,"that's only")
        for i in range(9):
            c=i%3; w=i//3; f=P['gray'][0]
            with al(ez(b[1]+.2+i*.05)): box(X+c*z,Y+w*z,z-12,z-12,f,P['gray'][1],3,8)
            if c==0:
                with al(ez(p)): box(X,Y+w*z,z-12,z-12,P['blue'][0],P['blue'][1],3,8)
            if w==2:
                with al(ez(q)): box(X+c*z,Y+w*z,z-12,z-12,P['yellow'][0],P['yellow'][1],3,8)
            if i==6:
                with al(ez(r)): box(X,Y+w*z,z-12,z-12,P['green'][1],TX['green'],5,8)
        label(X+69,Y-22,'a third',p,'blue',36,w=200); label(X+3*z+4,Y+2*z+82,'a third',q,'yellow',34,'l',120)
        label(X+218,850,'a ninth of the work',r+.2,'green',44,w=560)
        if G_()>b[2]-.05:
            z2=cue(2,'just as good'); label(892,330,'just as good?',z2,'yellow',50,w=460)
def s02(b):
    q=[cue(0,'She keeps'),cue(0,'she looks back'),cue(1,'She sorts'),cue(1,'And a phrase')]; m=[cue(2,'a running'),cue(2,'sparse'),cue(2,'four lanes'),cue(2,'and a phrase')]
    person(210,480,62,.1,'yellow'); X=helpers(330,q,m)
    for i,s in enumerate(('notepad','marked pages','four boards','phrase book')): label(X[i]+122,640,s,q[i]+.3,INK,40,w=340)
    label(210,750,'in the model',cue(2,'The new model'),'gray',40,w=280); z=cue(2,'What does')
    with al(ez(z)): box(X[0]-62,285,369,530,None,TX['yellow'],5,16)
def pad(x,y,t,fade,look_,wr):
    a=lerp(1,.62,ez(fade,.8)); 
    with al(ez(t,.3)):
        box(x,y,720,470,P['green'][0],P['green'][1],4,16)
        for i in range(6): box(x-22,y+45+i*72,48,16,P['green'][1],None,0,5)
        text(x+390,y+62,'notepad',40,TX['green'],1,an='c')
    for i,(n,o,q) in enumerate((('Anna','Paris',cue(0,'Say it holds')),('Ben','at home',cue(0,'Say it holds')+.7),('weather','rain',cue(0,'Say it holds')+1.1))):
        Y=y+165+i*110
        with al(ez(q)*(a if i or G_()<wr else 1)):
            text(x+80,Y,n,46,INK,1)
            if i: text(x+400,Y,o,46,INK,1)
        if i==0:
            with al(ez(q)*a*(1-ez(wr,.5))): text(x+400,Y,'Paris',46,INK,1)
            with al(ez(wr+.4)): text(x+400,Y,'Rome',46,TX['yellow'],1)
    with al(ez(look_)): box(x+50,y+110,630,82,None,TX['yellow'],4,10)
def s03(b):
    if G_()<b[2]-.05:
        r=cue(0,'Then the text'); f,l,w=cue(1,'First, all'),cue(1,'looks up'),cue(1,'and writes'); pad(1050,270,.1,f if G_()>b[1]-.05 else 99,l if G_()>b[1]-.05 else 99,w if G_()>b[1]-.05 else 99)
        page(130,270,560,470,.1,'gray',7,2); bx(170,430,480,130,'Anna moved to Rome','blue',44,None,r); arrow((705,495),(1015,435),r+1,TX['blue'],7)
        if G_()>b[1]-.05:
            for i,(s,q) in enumerate((('fade',f),('look up',l),('write',w))): bx(1050+i*245,780,230,100,s,('orange','yellow','green')[i],42,None,q)
            label(410,840,'always the same size',cue(1,'So the notepad'),'green',44,w=640)
    else:
        u=cue(2,'Every fourth'); label(960,265,'three of four layers: running memory',cue(2,'So only'),'green',48)
        for i in range(8):
            a=i%4==3; x=110+i*216; k_=P['blue' if a and G_()>u else 'green']
            with al(ez(b[2]+.1+i*.05)): box(x,330,196,330,k_[0],k_[1],3,12)
            if not a or G_()<u: notebook(x+48,410,104,150,b[2]+.3+i*.05,'green',0,i)
            else:
                for k in range(6): page(x+30+(k%2)*72,360+(k//2)*96,62,84,u+.1+k*.04,'blue',2,k)
            if i<7: arrow((x+198,495),(x+216,495),b[2]+.4,MUT,4)
        label(960,760,'every fourth layer: attention, back to the text',u+.3,'blue',48); z=cue(2,"Such a mix"); pulse([(110,810),(1810,810)],z-.3,z+2,TX['yellow'],14)
    note('In the paper, the memory is called Gated DeltaNet. The notes are an example.')
def s04(b):
    R=[('all layers look back',['blue']*8,.1,49.87,'blue'),('short window',['gray']*3+['blue']+['gray']*3+['blue'],cue(1,'a short window'),51.15,'gray'),('running memory',['green']*3+['blue']+['green']*3+['blue'],cue(1,'running memory'),53.81,'green')]; h=cue(1,'In the other'); s_=cue(2,'The one with')
    for r,(s,C,t,v,cc) in enumerate(R):
        y=300+r*195; label(90,y+72,s,t if r else .1,cc,42,'l',400)
        for i,c in enumerate(C):
            q=(.3+i*.12 if r==0 else t+i*.06) if c!='blue' or r==0 else h+i*.05
            with al(ez(q)): box(500+i*88,y,76,115,P[c][1],None,0,8)
        if G_()>b[2]-.05:
            q=s_+(2-r)*.5; g=ez(q,.8)
            with al(ez(q)): box(1270,y+18,430*v/60*g,80,P[cc][1],None,0,6); text(1270+430*v/60+18,y+75,{49.87:'49.9',51.15:'51.2',53.81:'53.8'}[v],46,TX[cc],1)
    if G_()>b[2]: w=cue(2,'But looking'); [sweep([(500,357+k*195),(1190,357+k*195)],w+k*.5,2) for k in (0,)]; z=cue(2,"Most of the"); sweep([(500,357),(1190,357)],z,2)
    w=cue(0,'In the first'); sweep([(500,435),(1190,435)],w,2); sweep([(500,435),(1190,435)],w+2,2)
    label(850,265,'eight layers of each',.3,'gray',36,w=640); label(1500,265,'average score',s_,'gray',38,w=460); label(90,880,'blue: looks back at the whole text',.8,'blue',38,'l')
    note('Average of nine tests, percent. Models with 25 billion parameters, 3 billion used for each word.')
BLK=('Anna moved\nto Rome','It was\nearly spring','The trains\nwere late','Her brother\nstayed home','Bread was\nvery cheap','Anna lives\nin'); SC=(9,2,1,5,1)
def s05(b):
    r,k,v=cue(0,'Only the first'),cue(1,'It takes'),cue(1,'and gives'); w=cue(2,'Only the best'); la=cue(2,'plus the last'); at=cue(2,'The real'); L2=G_()>b[2]-.05; L1=G_()>b[1]-.05
    for i,s in enumerate(BLK):
        x=90+i*272; keep=i in(0,3) ; a=1-.65*ez(w)*(1 if L2 and i in(1,2,4) else 0)
        c='yellow' if i==0 and r<G_()<b[1] else 'blue' if L2 and ((keep and G_()>w+.2) or (i==5 and G_()>la)) else 'gray'
        with al(a):
            bx(x,300,256 if i<5 else 220,150,s,c,36,None,.1+i*.5)
            if i<5 and L1:
                with al(ez(k+i*.12)): box(x-6,290,268,170,None,TX['orange'],4,14)
                g=ez(v+i*.15,.5); h=SC[i]*16*g; box(x+90,650-h,76,h,P['orange'][1],None,0,6)
    n=cue(0,'Rome'); z=at+1.4 if L2 else 1e9
    if n<G_()<b[1]-.05 or G_()>z: bx(1700,300,130,150,'Rome','green',40,None,n if n<G_()<b[1]-.05 else z)
    else: bx(1700,300,130,150,'?','gray',60,None,3)
    label(960,265,'the text so far',.2,'gray',38)
    if L1:
        bx(740,700,440,110,'small helper','orange',46,None,b[1]+.1) if not L2 else bx(690,740,540,140,'attention','blue',56,None,at)
        if not L2: label(1610,600,'score',v+.3,'orange',46,w=360); arrow((960,692),(960,662),v,TX['orange'],6)
    else: 
        with al(ez(r+.3)): path([(218,460),(218,620),(1765,620),(1765,462)],r+.3,TX['yellow'],7)
    if L2:
        for q in (0,3,5): X=90+q*272+(60 if q!=5 else 110); path([(X,460),(X,695),(800+q*62,695),(800+q*62,735)],at+.1,TX['blue'],6)
        path([(1235,810),(1765,810),(1765,462)],at+.8,TX['green'],7)
    if L2: z2=cue(2,"Skipping pages"); [sweep([(218+i*272,470),(218+i*272,640)],z2+i*.15,1.8) for i in (1,2,4)]
    note('In the paper: blocks of 4 tokens (pieces of words), at most 512 blocks. The scores here are an example.')
def s06(b):
    if G_()<b[1]-.05:
        t,u=cue(0,'the average'),cue(0,'And in very'); label(90,265,'average score of eight tests',.1,'gray',42,'l'); hbars([('whole text',75.9,'gray',cue(0,'With only')-.2,'75.9'),('best blocks',76.8,'blue',t+.3,'76.8')],y=300,x=430,W=1100,h=95,gap=115,mx=100); label(90,600,'finding things in very long texts',u,'gray',42,'l'); hbars([('whole text',90.08,'gray',u+.5,'90.1'),('best blocks',93,'blue',u+1,'93.0')],y=640,x=430,W=1100,h=95,gap=115,mx=100); note('Percent. The second test: RULER, texts of 512,000 to 1 million tokens.')
    else:
        t,u,v=cue(1,'the attention'),cue(1,'for reading'),cue(1,'for writing')
        for y,s,k,q in ((330,'reading',7.6,u),(610,'writing',4.9,v)):
            label(90,y+110,s,q-.2,INK,48,'l',300); g=ez(b[1]+.3+(y>400)*1.2,1.4); 
            box(430,y,1080*g,80,P['gray'][1],None,0,8); box(430,y+95,1080/k*ez(q,.8),80,P['blue'][1],None,0,8); label(1535,y+55,'whole text',b[1]+1+(y>400)*1.2,'gray',40,'l',300); label(430+1080/k+25,y+150,f'{k}× faster',q+.4,'blue',46,'l')
        label(90,265,'time for the attention step',b[1]+.1,'gray',42,'l')
        if G_()>b[2]-.05: z=cue(2,'But how'); sweep([(90,850),(1810,850)],z-.6,3)
        note('Measured with a text of 1 million tokens. Only the attention step, not the whole model.')
LY=lambda k:330+k*140
def lanes(t,g,a,w=99,vals=None,left=None,rest=None):
    "four lanes, gates, average, layer; and the way back with w"
    for k in range(4):
        y=LY(k); label(90,y+14,f'lane {k+1}',t+k*.1,'orange',36,'l'); line([(230,y),(500,y)],P['orange'][1],14,ez(t+.1+k*.05,.5),False); bx(515,y-45,130,90,'gate' if not vals else vals[k],'yellow',34 if not vals else 54,None,g+k*.12 if not vals else g[k])
        if left: bx(300,y-45,120,90,left[k],'orange',54,None,.4+k*.15)
        line([(660,y),(790,540)],P['orange'][1],7,ez(a,.5),False)
        if w<99: line([(1330,540),(1440,y)],P['green'][1],7,ez(w+.1,.5),False); bx(1450,y-45,170,90,'strength','green',32,None,w+.5+k*.15); line([(1635,y),(1810,y)],P['orange'][1],14,ez(w+.8+k*.15,.5),True)
def s07(b):
    if G_()<b[1]-.05:
        label(960,275,'one shared path',.1,'gray',50); line([(130,470),(1790,470)],P['gray'][1],26,ez(.2,1),True); t=cue(0,'Each layer'); e=cue(0,'So something')
        for i in range(6):
            X=250+i*270; q=t+i*.35; bx(X-85,620,170,110,f'layer {i+1}','yellow' if i==0 else 'gray',36,None,.4+i*.15); arrow((X-35,488),(X-35,612),q,MUT,5); arrow((X+35,612),(X+35,488),q+.2,TX['yellow'] if i==0 else INK,7)
        for i in range(6): 
            with al(ez(e+i*.55)): h=22; box(1330+i*70,470-h/2-1,52,h+2,P['yellow'][1] if i==0 else P['blue'][1],None,0,4)
        label(960,860,'the early result: one among many',e+1.2,'yellow',50); return
    g,a,w=cue(1,'a gate'),cue(1,'Then the lanes'),cue(2,'After the layer') if G_()>b[2]-.05 else 99
    lanes(b[1]-.3,g,a,w); bx(800,485,220,110,'average','orange',40,None,a+.2); arrow((1025,540),(1070,540),a+.4,INK,7); bx(1080,470,240,140,'layer','blue',50,None,a+.5); label(580,880,'read',g,'yellow',44)
    if w<99: label(1535,880,'write',w,'green',44)
    z=cue(2,'What does') if w<99 else 99
    with al(ez(z)): box(497,268,166,560,None,INK,5,16,[16,12])
def s08(b):
    q=[cue(0,'A gate of one'),cue(0,'A gate of zero'),cue(0,'And one half'),cue(0,'half of the')+.9]; a=cue(1,'averaged') if G_()>b[1]-.05 else 99; V=('8','4','4','6'); 
    lanes(-1,q,a,99,('1','0','½','1'),V); L=('8','0','2','6')
    for k in range(4): y=LY(k); arrow((655,y),(720,y),q[k]+.4,TX['orange'],6) if a>98 or G_()<a else None; bx(730,y-45,120,90,L[k],'gray' if L[k]=='0' else 'green',54,None,q[k]+.7) if G_()<a+.1 else None
    label(1300,400,'(8 + 0 + 2 + 6) ÷ 4 = 4',a+.6,INK,50,w=900)
    if a<99: bx(800,485,220,110,'average','orange',40,None,a+.1); arrow((1025,540),(1160,540),a+.5,INK,8); bx(1170,480,120,120,'4','green',64,None,a+.6); arrow((1300,540),(1420,540),a+1,INK,8); bx(1435,460,320,160,'layer','blue',56,None,a+1.1); z=cue(1,'What does'); [pulse([(230,LY(k)),(500,LY(k))],z+k*.2,z+1.6+k*.2,TX['yellow'],14) for k in range(4)]
    else: label(1000,345,'open',q[0]+.8,'yellow',44,'l'); label(1000,485,'closed',q[1]+.5,'yellow',44,'l'); label(1000,625,'half open',q[2]+.8,'yellow',44,'l'); label(1000,765,'open',q[3]+.8,'yellow',44,'l')
    note('The numbers are an example. Each lane carries many numbers, each with its own gate, and is first brought to a common scale.')
def s09(b):
    t,u=cue(0,'One lane'),cue(0,'The other')
    for k in range(4):
        y=430 if k==0 else 470+k*115
        label(90,y+12,f'lane {k+1}',-1 if k==0 else -1,'orange',36,'l'); line([(250,y),(1800,y)],LINE,5)
        for i in range(20):
            with al(ez(.1+i*.02)): dot(280+i*78,y,9,P['blue'][1] if i%4==3 else '#5A6472')
    def arc(a,z,y,h,t0,c,lw): 
        p=[(lerp(a,z,i/24),y-14-h*math.sin(math.pi*i/24)) for i in range(25)]; line(p,P[c][1],lw,ez(t0,.8),True)
    for m,i in enumerate((11,15,19)): arc(280,280+i*78,430,80+m*28,t+.3+m*.5,'green',10-m*2)
    for k,(a,z) in ((1,(2,5)),(1,(9,11)),(2,(6,8)),(2,(13,16)),(3,(4,5)),(3,(10,13))): arc(280+a*78,280+z*78,470+k*115,50,u+.2+a*.08,'orange',6)
    label(90,265,'first layer',t+.2,'green',40,'l',250); label(1580,265,'far ahead',cue(0,'far ahead'),'green',40,'l',250); label(960,905,'one dot is one layer, blue: attention',.4,'blue',34); note('A sketch of Figure 7.',y=935)
    if G_()>b[1]-.05: z=cue(1,'So something'); p=[(lerp(280,1762,i/24),416-136*math.sin(math.pi*i/24)) for i in range(25)]; pulse(p,z,z+2.4,TX['yellow'],16); y_=[470+k*115 for k in (1,2,3)]; h_=cue(1,'But how'); sweep([(280,430),(1762,430)],h_,3)
def s10(b):
    if G_()<b[1]-.05:
        X=words(200,240,['Anna','lives','in','Rome'],.1,w=360,h=110,sz=50); t,f,ad=cue(0,'The model takes'),cue(0,'It finds'),cue(0,'and adds')
        with al(ez(t)): box(936,228,758,134,None,TX['purple'],5,14)
        arrow((960,372),(960,455),cue(0,'and looks'),TX['purple'],8)
        for i,s in enumerate(('in Paris','in Rome','in Madrid')):
            q=cue(0,'and looks')+.3+i*.15; bx(300,470+i*120,330,100,s,'purple' if i==1 else 'gray',42,None,q)
            for j in range(6):
                with al(ez((f if i==1 else q)+j*.06)): box(680+j*96,475+i*120,84,90,mix(P['purple' if i==1 else 'gray'][0],P['purple' if i==1 else 'gray'][1],((.9,.3,.6,.2,.8,.5),(.4,.9,.2,.7,.5,1),(.6,.4,.9,.3,.2,.7))[i][j]),P['purple' if i==1 else 'gray'][1],3,6)
        label(90,640,'table',cue(0,'and looks')+.3,'purple',42,'l',190); path([(1270,640),(1514,640),(1514,372)],ad,TX['purple'],9); label(1540,560,'added',ad+.4,'purple',42,'l',280); w=cue(0,'That costs'); sweep([(1270,640),(1514,640),(1514,372)],w-.8,1.8); sweep([(1270,640),(1514,640),(1514,372)],w+1.6,1.8); note('An example. The paper calls it an n-gram embedding: rows for groups of neighbouring words.')
    else:
        t,m,u=cue(1,'So it stays'),cue(1,'in the main'),cue(1,'Its rows'); chip(1290,290,320,250,t,t+1,'green'); label(1450,265 if 0 else 600,'graphics card',t+.2,'green',44,w=500)
        g=1-.0; 
        with al(ez(b[1]+.1)): box(150,290,620,250,P['purple'][0],P['purple'][1],4,14)
        for i in range(60):
            with al(ez(b[1]+.2+i*.015)): box(172+(i%12)*48,312+(i//12)*42,40,32,mix(P['purple'][0],P['purple'][1],.25+.7*((i*37)%11)/11),None,0,4)
        label(460,265,'51 billion parameters',b[1]+.5,'purple',38,w=620); label(460,600,'main memory',m,'purple',44,w=600)
        label(90,745,'graphics card',u,'green',34,'l',230); label(90,875,'main memory',u,'purple',34,'l',230)
        for i,s in enumerate(('layer 1','layer 2','layer 3')): bx(350+i*480,690,460,90,s,'green',40,None,u+i*.8)
        bx(350,820,460,90,'fetch rows','purple',40,None,u+.3); path([(820,865),(1000,865),(1000,790)],u+.8,TX['purple'],8); stream((790,415),(1240,415),u,5,.5,'purple',16); z=cue(1,"And the table"); sweep([(150,560),(770,560)],z-.6,2.6,'purple')
def s11(b):
    F=chart(230,790,1330,330,'size of the table','better',.1,[('none',0),('20×',.25),('50×',.5),('100×',.75),('200×',1)]); t,u=cue(0,'the model guesses'),cue(1,'But most real'); N=lambda V,a,z:[(i*.25,.06+.86*(v-a)/(z-a)) for i,v in enumerate(V)]
    A=N((1.585,1.553,1.541,1.534,1.526),1.585,1.526); B=[(x,y*.62) for x,y in N((62.78,64.14,64.71,64.70,64.85),62.78,64.85)]
    series(F,A,'purple',t,2.2); label(1355,F(1,.92)[1]+12,'training score',cue(0,"That's the training"),'purple',44,'l',460)
    if G_()>b[1]-.05: series(F,B,'orange',u,2.2); label(1355,F(1,.57)[1]+12,'a real test',u+.6,'orange',44,'l',460); z=cue(1,'So a better'); sweep([F(*p) for p in A],z,2.4); w=cue(1,'The team checks'); sweep([F(*p) for p in A],w,1.8); sweep([F(*p) for p in B],w+.6,1.8); z=cue(1,'And how'); sweep([(230,790),(1330,790)],z+.6,2.6)
    note('Values from Table 9: loss, and the knowledge test MMLU, each on its own scale. On the Chinese tests, larger tables kept helping.')
def jag(n,y,amp,sp,seed=5):
    R=random.Random(seed); return [y(i/(n-1))-R.random()*amp-(sp*R.uniform(.5,1) if sp and i>6 and R.random()<.2 else 0) for i in range(n)]
def s12(b):
    F=chart(200,830,1300,270,'training steps','error',.1); f=lambda q:lerp(480,690,1-(1-q)**2.2); t=cue(0,'To provoke')
    if G_()<b[1]-.05: 
        Y=jag(70,f,8,0); Y[38]-=190; line([(200+i*15.9,y) for i,y in enumerate(Y)],P['yellow'][1],6,ez(.4,cue(0,'To provoke')-.2),False); label(200+38*15.9,Y[38]-24,'a jump',cue(0,'in the middle')+.2,'yellow',46)
        z=t+2.4; sweep([(1510,790),(1710,790)],z,1.6,'red')
        for i,(h,s,c) in enumerate(((60,'best step','gray'),(240,'four times','red'))): 
            with al(ez(t+i*.9)): box(1450+i*200,700-h,120,h,P[c][1],None,0,8)
            label(1510+i*200,755,s,t+i*.9,c,34,w=196)
    else:
        u,v=cue(1,'The old'),cue(1,'The new'); O=[y-110 for y in jag(70,f,14,210)]; line([(200+i*15.9,y) for i,y in enumerate(O)],P['red'][1],5,ez(u,2),False); line([(200+i*15.9,y+50) for i,y in enumerate(jag(70,f,7,0,2))],P['green'][1],7,ez(v,2),False)
        bx(1370,330,450,170,'old recipe','red',50,'183 jumps',u+.3); bx(1370,590,450,170,'new recipe','green',50,'no jump',v+.3); z=cue(1,"Now it's"); sweep([(200+i*15.9,y+50) for i,y in enumerate(jag(70,f,7,0,2))],z-.5,3)
    note('The curves are a sketch. Small test models, jumps counted in 10,000 steps.')
def s13(b):
    t,u=cue(0,'Many teams'),cue(1,'So the team')
    if G_()<b[1]-.05: 
        tb_=cue(0,'Such a portion')
        with al(1-ez(t-.3,.3)):
            for i in range(12): page(560+(i%6)*135,300+(i//6)*190,115,160,.1+i*.1,'blue',4,i)
            with al(ez(tb_)): box(535,275,830,400,None,TX['yellow'],5,18)
            label(950,760,'one batch',tb_+.2,'yellow',56)
    for x,s,H,c,q in ((130,'start small and grow',[.25,.5,.75]+[1]*9,'gray',t),(1010,'full size from the start',[1]*10,'green',u if G_()>b[1]-.05 else 99)):
        label(x+390,275,s,q-.1,c,44); n=len(H)
        for i,h in enumerate(H):
            with al(ez(q+.2+i*.1)): w=780/12; box(x+i*w,640-300*h,w-10,300*h,P[c][1],None,0,4)
    if G_()>b[1]-.05: bx(130,710,780,140,'19 percent more steps','red',50,'no better result',cue(1,'that took')); bx(1010,710,780,140,'fewer steps','green',50,None,u+1); z=cue(1,"The training"); sweep([(130,670),(1790,670)],z-.6,2.8)
    if G_()>t: note('One bar is one learning step, its height is the batch size. A sketch: the real run has thousands of steps.')
def s14(b):
    D=[3.9,2.9,2.3,1.8,1.5,.7,.3,.3,-.1,-.1,-.5,-.8,-1.6,-2.6]; t,u=cue(0,'On eight'),cue(1,'On the other') if G_()>b[1]-.05 else 99; y0=600
    line([(100,y0),(1820,y0)],P['gray'][1],5,ez(.1,.8)); label(100,y0+50,'the older, larger model',.3,'gray',38,'l',600)
    for i,v in enumerate(D):
        x=115+i*122; q=t+i*.25 if v>0 else u+(i-8)*.25; g=ez(q,.6); h=abs(v)*72*g; c='green' if v>0 else 'blue'
        with al(ez(q)): box(x,y0-h if v>0 else y0,100,h,P[c][1],None,0,6); text(x+50,y0-h-16 if v>0 else y0+h+44,f'{v:+.1f}'.replace('-','−'),36,TX[c],1,an='c')
    label(900,330,'ahead on 8',t+.6,'green',60); 
    if u<99: label(1450,500,'behind on 6',u+.5,'blue',60); z=cue(1,"And not every"); sweep([(100,600),(1820,600)],z,3)
    note('Difference in points, base models. The names of the tests are in Table 11.')
def s15(b):
    label(960,275,'looked fine at first',cue(0,'At first'),'green',50)
    if G_()<b[1]-.05:
        r,f,l=cue(0,'each layer read'),cue(0,'At first'),cue(0,'But after')
        for k in range(4):
            y=380+k*110; on=k in(0,2); label(90,y+12,f'lane {k+1}',-1,'orange',36,'l'); line([(230,y),(600,y)],P['orange'][1] if on or G_()<r else LINE,14,1,False); on and arrow((610,y),(735,545+(k-1)*24),r+.3,TX['orange'],7)
        bx(745,470,220,150,'layer','blue',50,None,.2)
        for i,(h,s,c,q) in enumerate(((330,'early test','green',f),(200,'after the final training','red',l))): 
            with al(ez(q)): box(1130+i*350,750-h*ez(q,.7),210,h*ez(q,.7),P[c][1],None,0,8)
            label(1235+i*350,800,s,q,c,36,w=345)
        [sweep([(230,380+k*110),(600,380+k*110)],r+1+k*.2,1.8) for k in (0,2)]; [sweep([(230,380+k*110),(600,380+k*110)],f+.9+k*.2,1.8) for k in (0,2)]
        z=cue(0,'the quality'); [sweep([(230,380+k*110),(600,380+k*110)],z+k*.2,1.8) for k in (0,2)]
        note('The bars are a sketch: the paper describes the drop in words.')
    else:
        r,f,l=cue(1,'leave out'),cue(1,'At first'),cue(1,'Later')
        words(230,340,['Anna','moved','to','Rome'],b[1]+.1,w=350,h=100,sz=46)
        for i in range(4):
            with al(ez(b[1]+.3)*(1-.7*ez(r,.5))): dot(405+i*364,500,38,P['yellow'][1])
            [dot(405+i*364+(m-i/2)*17,500,6,BG) for m in range(i+1) if G_()<r+1]
        strike(230,450,1440,100,r+.2); w=cue(1,'there was'); sweep([(230,322),(1670,322)],f+.5,2.6); label(1690,515,'positions',b[1]+.4,'yellow',30,'l',140)
        with al(ez(l)): box(230,610,1440,190,P['red'][0],P['red'][1],4,14)
        for i in range(4):
            with al(ez(l+.3+i*.8,.3)): text(330+(i%2)*690,685+(i//2)*78,'She lives in Rome.',48,INK,1)
        label(960,880,'later: doesn’t stop writing',cue(1,"didn't stop"),'red',50)
        if G_()>b[2]-.05: z=b[2]+.3; pulse([(230,830),(1670,830)],z,z+2.4,TX['yellow'],14)
def s16(b):
    q=[cue(0,'a running'),cue(0,'Attention only'),cue(0,'Four lanes'),cue(0,'And a phrase')]; person(210,370,62,.1,'yellow'); helpers(230,q,[x+.3 for x in q],275)
    if G_()>b[1]-.05:
        label(505,735,'the quality of a much larger model',b[1]+.2,'green',44,w=850); label(1400,735,'a ninth of the training work',cue(1,'with about'),'green',44,w=800); z=cue(1,'And the team'); sweep([(90,765),(1830,765)],z-.5,3)
        for i,(s,w) in enumerate((('quality','quality, cost'),('cost','cost, and'),('stability','and stability'))): bx(330+i*430,790,400,95,s,'yellow',46,None,cue(1,w))
        note('arxiv.org/abs/2608.30320')
