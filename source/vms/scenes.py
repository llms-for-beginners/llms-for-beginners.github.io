import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# words and vectors = blue, attention heads = purple, neurons and weights = orange; calculating = teal, messages = yellow
# MegaScale = pink, Megatron-LM = gray; later: broken = red, healthy = green, slow = yellow
kit.FIGPRE='Paper: '
color('calc','#123A3A','#35A79C','#7FE0D3')
MS,MG='pink','gray'; W4=('the','cat','drank','milk')
CH=['1–2 The model','3.1 Model changes','3.2 Messages','3.5 Starting','4 Breakdowns','5 Finding faults','6 Results','In short']
kit.SEC={0:'#DDE1E8',1:TX['p'],2:TX['yellow'],3:TX['in'],4:TX['err'],5:TX['w'],6:TX['out'],7:'#DDE1E8'}
META={'s00':(-1,'','Title'),
's01':(0,'Section 1','The whole model'),'s02':(0,'Section 1','How busy the cards are'),'s03':(0,'Section 2','The model on many cards'),'s04':(0,'Section 2','Inside one layer'),
's05':(1,'Section 3.1','Parallel transformer block'),'s06':(1,'Section 3.1','Sliding window attention'),'s07':(1,'Section 3.1','Larger batches with LAMB'),
's08':(2,'Section 3.2','Sending and calculating together'),'s09':(2,'Section 3.2','Between copies: gradients'),'s10':(2,'Section 3.2','Between copies: weights'),'s11':(2,'Section 3.2','Pipeline: send and receive apart'),'s12':(2,'Section 3.2','Pipeline: no gaps'),'s13':(2,'Section 3.2','Inside a layer: what is sent'),'s14':(2,'Section 3.2','Inside a layer: join the messages'),'s15':(2,'Section 3.2','Inside a layer: word by word'),'s16':(2,'Section 3.2','Inside a layer: slice by slice'),'s17':(2,'Section 3.2','One whole training step'),
's18':(2,'Section 3.4','The text is ready in time'),'s19':(3,'Section 3.5','Start: a list that blocks'),'s20':(3,'Section 3.5','Start: fewer waits for everyone'),
's21':(4,'Sections 4.1 and 4.2','Heartbeat'),'s22':(4,'Section 4.3','Diagnostic tests'),'s23':(4,'Section 4.4','Saving in two steps'),'s24':(4,'Section 4.4','Loading once, then passing on'),
's25':(5,'Section 5.1','Finding slow machines'),'s26':(5,'Section 5.2','Finding a card that hangs'),
's27':(6,'Section 6.1','At full size'),'s28':(6,'Section 6.1','One change after the other'),'s29':(6,'Section 6.2','Weeks of training'),'s30':(6,'Section 6.3','Slower and slower'),'s31':(7,'Limits','Limits of the paper'),'s32':(7,'In short','What to remember')}
FIG={'s02':'Table 2','s09':'Figure 1','s10':'Figure 1','s11':'Figure 4','s12':'Figure 4','s13':'Figure 3a','s14':'Figure 3b','s15':'Figure 3c','s16':'Figure 3c','s21':'Figure 5','s25':'Figure 7','s27':'Table 2','s28':'Table 3','s29':'Figure 11','s30':'Figure 12'}
# ---------------------------------------------------------------- helpers
def END():
    "second where the last spoken line of this scene is over: nothing that repeats goes on after it"
    sid,L,b,D=kit.CUR; n=len(L)-1; return b[n]+D.get(f'{sid}_{n}',len(L[n][0])/16.5)+.5
def glow(x,y,w,h,t,c='yellow',n=2,d=1.2):
    "a frame that lights up n times and goes away: look here"
    q=lin(t,n*d); a=math.sin(q*n*math.pi)**2 if 0<q<1 else 0
    if a>0:
        with al(a): box(x,y,w,h,None,TX[c],6,14)
def field(x,y,nx,ny,s,g,t,col,a=1):
    with al(ez(t)*a):
        for i in range(nx*ny): box(x+(i%nx)*(s+g),y+(i//nx)*(s+g),s,s,col(i),None,0,4)
def heads(cx,cy,n,a,gap,alpha=1):
    with al(alpha):
        for j in range(n): x=cx+(j-(n-1)/2)*gap; box(x-a*1.4,cy-a,a*2.8,2*a,P['p'][1],None,0,max(3,a*.35))
def neurons(cx,cy,n,a,gap,alpha=1):
    with al(alpha):
        for j in range(n): dot(cx+(j-(n-1)/2)*gap,cy,a,P['w'][1])
def layer(x,y,w,h,n,hd=1,nr=1):
    "one layer: a row of attention heads above a row of neurons"
    g=w/n; a=min(h*.16,g*.27); box(x,y,w,h,mix(BG,'#3A4350',.45),GRB,3,12); heads(x+w/2,y+h*.3,n,a,g,hd); neurons(x+w/2,y+h*.72,n,a*1.05,g,nr)
def flowdot(p,q,t,v=.7,ph=0,r=13,c='yellow'):
    "a message that travels again and again from p to q, until the speech is over"
    T=min(G_(),END())
    if G_()<t: return
    u=((T-t)*v+ph)%1; kit.G.log.append(round(u,2)); dot(lerp(p[0],q[0],u),lerp(p[1],q[1],u),r,TX[c])
def spread(x,y,w,h,t0,tp,tt,big=0,hi=()):
    "the model on many cards: two copies side by side, three groups of layers each, two cards per group. hi: places where messages light up {'copy','pipe','in'}"
    cw=w*.42; g1=h*.085*ez(tp,.9); gh=(h-2*g1)/3; k=ez(tt,.9); ht=w*.022*k; C=[]
    for c in range(2):
        X=x+c*(w-cw)
        for g in range(3):
            Y=y+g*(gh+g1)
            if big and k<=0:
                with al(ez(t0+c*.35+g*.12,.4)): layer(X,Y,cw,gh,8)
            for s in range(2) if not(big and k<=0) else ():
                W=(cw-ht)/2; xx=X+s*(W+ht)
                with al(ez(t0+c*.35+g*.12,.4)):
                    if big: layer(xx,Y,W,gh,4)
                    else: box(xx,Y,W,gh,mix(BG,'#3A4350',.6),GRB,2,5)
            C.append((X,Y))
    q=5 if big else 2; r=14 if big else 8
    if 'pipe' in hi:
        for c in range(2):
            X=x+c*(w-cw)
            for g in range(2): Y=y+(g+1)*gh+g*g1; flowdot((X+cw/2,Y-gh*.12),(X+cw/2,Y+g1+gh*.12),hi['pipe'],.8,g*.4,r)
    if 'in' in hi:
        for c in range(2):
            X=x+c*(w-cw)
            for g in range(3): Y=y+g*(gh+g1)+gh/2; flowdot((X+cw*.4,Y-r),(X+cw*.6,Y-r),hi['in'],.9,g*.3,r); flowdot((X+cw*.6,Y+r),(X+cw*.4,Y+r),hi['in'],.9,g*.3+.2,r)
    if 'copy' in hi:
        for g in range(3):
            Y=y+g*(gh+g1)+gh/2; flowdot((x+cw+6,Y-r),(x+w-cw-6,Y-r),hi['copy'],.7,g*.3,r); flowdot((x+w-cw-6,Y+r),(x+cw+6,Y+r),hi['copy'],.7,g*.3+.3,r)
def mini(k,s,t=.05,y=205):
    "small map of the whole model, left on every slide of the main idea: where the messages of this slide travel"
    spread(80,y,300,215,t,-9,-9,0,{k:t}); label(230,y+262,s,t,'yellow',32,w=312)
def lane(y,name,c,t,x0=400,x1=1830,h=84):
    label(x0-24,y+h/2+14,name,t,c,42,'r',330)
    with al(ez(t)): line([(x0,y+h),(x1,y+h)],LINE,3)
def seg(x,y,w,s,c,t,h=84,sz=38,d=.6):
    "a stretch of time on a card, grows from left to right"
    k=ez(t,d)
    if k<=0: return
    with al(ez(t,.25)): box(x,y,max(14,(w-6)*k),h,P[c][0],P[c][1],3,8)
    if s: label(x+(w-6)/2,y+h/2+sz*.35,s,t+d*.5,INK,min(sz,sz),w=w-18)
def vecw(x,y,w,word,t,sz=42,h=74,c='in',cells=4,on=1):
    "a word with its vector: a list of numbers"
    with al(ez(t)*on):
        box(x,y,w,h,P[c][0],P[c][1],3,9); text(x+w/2,y+h*.5+sz*.1,word,fit(word,w-16,sz,1),INK,1,an='c')
        for i in range(cells): box(x+12+i*(w-24)/cells,y+h-18,(w-24)/cells-5,10,P[c][1],None,0,2)
def gather(x0,x1,y,t,n=4,c='yellow',d=1.0):
    "messages crossing between two cards, both ways"
    for z in range(n): pulse([(x0,y),(x1,y)],t+z*.45,t+z*.45+d,TX[c],14); pulse([(x1,y+34),(x0,y+34)],t+z*.45+.2,t+z*.45+.2+d,TX[c],14)
def attbox(x,y,w,h,t,s='attention',n=4):
    with al(ez(t)): box(x,y,w,h,P['p'][0],P['p'][1],4,12); text(x+w/2,y+h*.42,s,fit(s,w-30,46,1),INK,1,an='c'); heads(x+w/2,y+h*.75,n,h*.1,w/(n+1))
def mlpbox(x,y,w,h,t,s='MLP',n=5):
    with al(ez(t)): box(x,y,w,h,P['w'][0],P['w'][1],4,12); text(x+w/2,y+h*.42,s,fit(s,w-30,46,1),INK,1,an='c'); neurons(x+w/2,y+h*.75,n,h*.11,w/(n+1))
def machine(x,y,w,h,c,t,s='machine'): bx(x,y,w,h,s,c,42,None,t)
# ---------------------------------------------------------------- the model
def s00(b): title_slide(b[0],'MegaScale',['Scaling Large Language Model Training','to More Than 10,000 GPUs'],'Ziheng Jiang, Haibin Lin, Yinmin Zhong, Qi Huang, Yangrui Chen, et al.','ByteDance, Peking University · February 2024',[('Paper','arxiv.org/abs/2402.15627')])
def s01(b):
    rd,mk,ly=cue(0,'the cat drank'),cue(0,'milk'),cue(0,'a stack'); at,lo,ml=cue(1,'In attention'),cue(1,'a word looks'),cue(1,'In the MLP'); big,far,th=cue(2,'530 billion'),cue(2,"That's far"),cue(2,'So thousands')
    X,W=110,800
    for i,w in enumerate(W4[:3]): vecw(X+60+i*235,195,210,w,rd+i*.3,46,82)
    f1=1-.75*(ez(ml,.4)); f2=1-.75*(ez(at,.4)-ez(ml,.4))
    for i in range(4):
        with al(ez(.05+i*.12)): layer(X,310+i*130,W,112,8,f1 if G_()<b[2]-.2 else 1,f2 if G_()<b[2]-.2 else 1)
        if i<3: pulse([(X+W/2,300+i*130),(X+W/2,430+i*130)],ly+.2+i*.4,ly+.6+i*.4,TX['in'],14)
    for z in range(3):
        for h in range(2): pulse([(X+W*(.2+.6*h),200),(X+W*(.2+.6*h),840)],ml+1.2+z*2.2,ml+3.2+z*2.2,TX['in'],13)
    label(X+W+30,372,'one layer',ly+.5,INK,44,'l') if G_()<b[1]+.3 else None
    vecw(X+W/2-110,835,220,'milk',mk,46,78,'out')
    if G_()<b[2]-.05:
        heads(1100,460,3,24,82,ez(at)); label(1250,475,'attention: heads',at,'p',50,'l')
        label(1250,535,'a word looks at other words',lo,INK,40,'l')
        neurons(1100,650,3,24,70,ez(ml)); label(1250,665,'MLP: neurons',ml,'w',50,'l')
        label(1250,725,'each word on its own',ml+1.6,INK,40,'l')
    else:
        label(1400,300,'530 billion weights',big,'w',56); n=ez(th,1.6); k=int(240*n); kit.G.log.append(k)
        field(1050,400,20,12,27,8,b[2]+.1,lambda i:P['calc'][1] if i<k or i==0 else '#2A303A')
        label(1400,880,'one card' if G_()<th else 'thousands of cards',far if G_()<th else th,'calc',48)
    glow(X-12,300,W+24,650-122+0,big+.2,'w',1)
def s02(b):
    m,u,e=cue(0,'the most'),cue(0,'calculations a card'),cue(1,'Megatron-LM'); n=cue(1,'With MegaScale'); l=cue(1,'Part of')
    label(120,255,'the most a card could do',m,INK,44,'l'); label(1800,255,'MFU: model FLOPs utilization',cue(0,'MFU'),'calc',40,'r',800)
    with al(ez(.1)): box(120,285,1500,130,NEU,GRB,4,12)
    with al(ez(u)): box(126,291,1488*.5*ez(u,1),118,P['calc'][1],None,0,8)
    label(150,365,'what it really does',u+.5,BG,46,'l')
    for y,nm,v,c,t in ((510,'Megatron-LM',41.2,MG,e),(710,'MegaScale',55.2,MS,n)):
        label(120,y,nm,t,c,46,'l')
        with al(ez(t)): box(120,y+20,1500,110,None,LINE,3,10); box(120,y+20,1500*v/100*ez(t+.3,1),110,P[c][1],None,0,10)
        label(140+1500*v/100,y+94,f'{v}%',t+1,c,54,'l')
    for y,v in ((530,41.2),(730,55.2)): glow(120+1500*v/100+4,y-4,1500*(1-v/100),118,l,'yellow',5)
    note('A model with 175 billion weights, on 12,288 cards. The upper bar is a drawing.')
def s03(b):
    d,o,p,g,q,c=cue(0,'The first is'),cue(0,'each copy'),cue(1,'The second'),cue(1,'One group'),cue(2,'The third'),cue(2,'each small block')
    x,y,w,h=130,320,1160,460
    spread(x,y,w,h,.1,p+.6,q+.6,1,{**({'pipe':g} if G_()<q else {}),**({'in':q+3} if G_()>q+3 else {})})
    for i,s in enumerate(('text 1','text 2')):
        X=x+i*(w*.58); label(X+w*.21,y+h+52,'copy '+str(i+1),d+.6+i*.3,INK,44); bx(X+w*.21-130,y-125,260,76,s,'in',44,None,o+i*.4); pulse([(X+w*.21,y-45),(X+w*.21,y+40)],o+1+i*.3,o+1.8+i*.3,TX['in'],14)
    for z in range(3):
        for i in range(2): X=x+i*(w*.58)+w*.21; pulse([(X,y-45),(X,y+h)],p+.4+z*1.7,p+1.9+z*1.7,TX['in'],13)
    A=[('data parallelism','copies of the model',d,0),('pipeline parallelism','groups of layers',p,1),('tensor parallelism','parts of a layer',q,2)]
    for s,z,t,k in A:
        with al(ez(t)): box(1360,225+k*215,460,180,NEU,LINE,2,10); box(1360,225+k*215,12,180,P['yellow'][1],None,0,4); text(1398,225+k*215+78,s,42,TX['yellow'],1); text(1398,225+k*215+138,z,40,INK)
    if c<G_()<c+2.6: glow(x-7,y-7,w*.21,h*.29,c,'calc',2)
    note("A drawing. In the paper's 175 billion model, 8 cards share each layer, and there are 8 groups of layers.")
def twocards(t,y=190,h=560,x=110,w=820,gap=60,names=('card 1','card 2')):
    for i,n in enumerate(names):
        with al(ez(t+i*.15)): box(x+i*(w+gap),y,w,h,NEU,GRB,4,14); text(x+i*(w+gap)+26,y+48,n,38,INK,1)
def s04(b):
    if G_()<b[2]-.05:
        hd,nr=cue(0,'half of the heads'),cue(0,'half of the neurons'); wd,v,ln,s=cue(1,'The words'),cue(1,'Each word'),cue(1,'Small steps'),cue(1,"That's sequence")
        twocards(.05,190,620)
        for i in range(2):
            X=110+i*880
            for j in range(2): vecw(X+225+j*285,215,255,W4[i*2+j],wd+i*.3+j*.15,48,100,'in',6)
            bx(X+225,355,540,78,'layer norm','gray',42,None,ln+i*.2)
            for j in range(2): [pulse([(X+352+j*285,315),(X+352+j*285,430)],ln+.4+z*1.1,ln+1.2+z*1.1,TX['in'],13) for z in range(5)]
            heads(X+495,540,2,46,260,ez(.3+i*.2)); neurons(X+495,710,3,46,170,ez(.6+i*.2)); glow(X+260,475,470,130,hd,'p',2); glow(X+260,645,470,130,nr,'w',2)
        label(960,870,'heads and neurons divided: tensor parallelism',hd+1,'yellow',46) if G_()<wd else label(960,870,'words divided: sequence parallelism',s,'yellow',46)
        glow(325,205,560,120,v,'in',1)
        for z in range(2): glow(335+z*285,293,255,28,v+.9,'in',1)
    else:
        a,p,c=cue(2,'between the cards'),cue(2,'between groups'),cue(2,'and between the copies')
        spread(330,200,1260,490,b[2]-.3,-9,-9,1,{k:t for k,t in (('in',a),('pipe',p),('copy',c)) if G_()>t})
        for i,(s,t) in enumerate((('cards of one layer',a),('groups of layers',p),('copies',c))): bx(90+i*590,755,560,110,s,'yellow',46,None,t)
# ---------------------------------------------------------------- 3.1
def s05(b):
    st,fi,wa=cue(0,'In a standard'),cue(0,'goes through'),cue(0,'The MLP'); pt,side,ad=cue(1,'uses the parallel'),cue(1,'Attention and MLP'),cue(1,'are added'); ew=cue(1,'In earlier')
    label(480,235,'standard layer',.1,MG,46); label(1380,235,'parallel transformer block',pt,MS,46)
    vecw(370,265,220,'drank',.1,46,84); attbox(270,390,420,160,.3); mlpbox(270,620,420,160,.5); path([(480,352),(480,384)],.4,INK,5); path([(480,553),(480,614)],.6,INK,5)
    pulse([(480,310),(480,470)],fi,fi+1.2,TX['in'],20); pulse([(480,470),(480,700)],wa+.6,wa+2,TX['in'],20); glow(260,610,440,180,wa,'yellow',2); pulse([(480,255),(480,840)],1.6,3.4,TX['in'],16); pulse([(480,255),(480,840)],3.6,5.4,TX['in'],16)
    if G_()>b[1]-.1:
        vecw(1270,265,220,'drank',b[1],46,84); attbox(970,450,390,160,side); mlpbox(1400,450,390,160,side+.25)
        path([(1380,352),(1380,395),(1165,395),(1165,444)],side,INK,5); path([(1380,352),(1380,395),(1595,395),(1595,444)],side,INK,5)
        path([(1165,613),(1165,720),(1330,720)],ad-.2,INK,5); path([(1595,613),(1595,720),(1430,720)],ad-.2,INK,5); bx(1340,675,80,90,'+','out',60,None,ad)
        for z in range(6):
            pulse([(1380,350),(1380,395),(1165,395),(1165,520)],side+.8+z*1.6,side+2+z*1.6,TX['in'],18); pulse([(1380,350),(1380,395),(1595,395),(1595,520)],side+.8+z*1.6,side+2+z*1.6,TX['in'],18)
        label(1380,850,'same quality in earlier work',ew+.8,'out',46)
    label(480,850,'one after the other',wa+.8,MG,46)
T8='the cat drank milk and then it slept'.split()
def s06(b):
    no,he,ls=cue(0,'Normally'),cue(0,'Here, a word'),cue(0,"That's less"); el,so=cue(1,'Each layer'),cue(1,'So after')
    x0,w,g=250,185,12; cx=lambda i:x0+i*(w+g)+w/2
    if G_()<b[1]-.05:
        for i,wd in enumerate(T8):
            on=i==7 or G_()<he or i>=5
            with al(ez(.05+i*.05)*(1 if on else .35)): box(x0+i*(w+g),560,w,96,P['p' if i==7 else 'in'][0],P['p' if i==7 else 'in'][1],4,10); text(cx(i),623,wd,46,INK,1,an='c')
        t=no if G_()<he else he; R=range(6,-1,-1) if G_()<he else range(6,4,-1)
        for k,i in enumerate(R): curve([(lerp(cx(7),cx(i),u/16),550-(50+31*(7-i))*math.sin(math.pi*u/16)*1.0) for u in range(17)],TX['p'],t+k*.16,.5,6)
        label(960,225,'the word looks at the whole text',no,MG,48) if G_()<he else label(960,225,'the word looks at a window of nearby words',he,MS,48)
        for y,n,v,c,q in ((735,'whole text',7,MG,no+1.2),(815,'window',2,MS,ls)):
            label(520,y+46,n,q,c,42,'r')
            with al(ez(q)):
                for j in range(v): box(560+j*90,y,78,60,P['p'][1],None,0,6)
        label(1230,790,'comparisons for this word',no+1.8,INK,42,'l')
    else:
        for r in range(4):
            y=230+r*165; q=[b[1]-.3,el,el+1.4,so][r]; lo=max(0,7-2*r); X0=x0+lo*(w+g); X1=x0+7*(w+g)+w
            if r==3:
                for i,wd in enumerate(T8):
                    on=i>=lo and G_()>q
                    with al(ez(b[1]-.3)): box(x0+i*(w+g),y,w,90,P['in'][0] if on else NEU,P['in'][1] if on else LINE,4,10); text(cx(i),y+60,wd,46,INK if on else MUT,1,an='c')
            else:
                k=ez(q,1); 
                with al(ez(q,.3)): box(lerp(X1-w,X0,k),y,X1-lerp(X1-w,X0,k),90,P['p'][0],P['p'][1],4,10)
                if r==0: label((X0+X1)/2,y+60,'slept',q,INK,46)
            label(x0-30,y+58,('layer 3','layer 2','layer 1','words')[r],b[1]-.3,INK,42,'r',220)
            if r: 
                X2=x0+(lo+2)*(w+g); path([(X2,y-73),(X0+10,y-6)],q,TX['p'],6); 
                for z in range(3): pulse([(X0+w/2,y),(X2+w/2,y-75)],q+.8+z*1.5,q+1.6+z*1.5,TX['yellow'],13)
        label(960,890,'after three layers: words much further away',so+.6,MS,44)
        note('A drawing with a window of three words.')
def s07(b):
    ba,pi=cue(0,'A batch is'),cue(0,'In a pipeline'); la,wo,lm=cue(1,'With larger'),cue(1,'Normally'),cue(1,'The LAMB')
    x=330; 
    label(300,325,'4 steps',.1,MG,46,'r')
    for i in range(4):
        X=x+i*365
        with al(ez(.1+i*.15)): box(X,260,355,110,P['calc'][0],P['calc'][1],3,8)
        with al(ez(pi+.5+i*.2)): box(X,260,55,110,BG,TX['err'],4,6); box(X+300,260,55,110,BG,TX['err'],4,6)
        label(X+178,330,'text',ba+i*.25,INK,42)
    label(x,440,'wait',pi+1,'err',44,'l')
    if G_()<la-.3:
        for g in range(3):
            y=510+g*110; lane(y,f'layers {g+1}',INK,pi-.8,560,1640,90)
            seg(560+g*180,y,720,'works','calc',pi-.3+g*.5,90,d=1.4)
            with al(ez(pi+1.6)): 
                if g: box(560,y,g*180-6,90,None,TX['err'],4,6,[10,8])
                if g<2: box(560+(g+4)*180,y,(2-g)*180-6,90,None,TX['err'],4,6,[10,8])
        label(1665,690,'waits',pi+2,'err',42,'l',180); pulse([(560,900),(1640,900)],pi+3,pi+5,TX['err'],12)
    else:
        label(300,605,'1 step',la,MS,46,'r')
        with al(ez(la)): box(x,540,1320*ez(la,1.2)+20,110,P['calc'][0],P['calc'][1],3,8)
        with al(ez(la+1.2)): box(x,540,55,110,BG,TX['err'],4,6); box(x+1285,540,55,110,BG,TX['err'],4,6)
        label(x+670,610,'four times as much text',la+1,INK,42)
    bx(330,740,620,130,'larger batch: may learn worse','err',44,None,wo); bx(1010,740,660,130,'LAMB: up to 4× without loss','out',44,None,lm)
    glow(320,250,380,130,ba+.2,'calc',2); glow(1002,732,676,146,lm+1.5,'out',4); note('A drawing: the waiting times are not measured.')
# ---------------------------------------------------------------- 3.2 the main idea
def s08(b):
    c,s,st=cue(0,'a card calculates'),cue(0,'stops to send'),cue(0,'its calculating part'); a,ch,no=cue(1,'But a card can'),cue(1,'whether the next'),cue(1,'If not')
    label(120,240,'usual',.1,MG,48,'l'); lane(270,'calculates','calc',.1); lane(370,'sends','yellow',.1)
    for i in range(4): seg(400+i*360,270,230,'calculate','calc',max(.1,c-.4)+i*.7 if i<1 else s+.9+i*.5)
    for i in range(3): seg(630+i*360,370,130,'send','yellow',s+i*.8,sz=36)
    for i in range(3): 
        with al(ez(st+i*.3)): box(634+i*360,274,118,76,None,TX['err'],4,6,[10,8])
    label(1130,520,'nothing to do',st+.8,'err',42) if G_()<b[1] else None
    if G_()>b[1]-.1:
        label(120,560,'at the same time',a,MS,48,'l'); lane(590,'calculates','calc',b[1]); lane(690,'sends','yellow',b[1])
        for i in range(4): seg(400+i*230,590,230,'calculate','calc',a+.2+i*.4)
        for i in range(3): seg(680+i*230,690,130,'send','yellow',a+.9+i*.4,sz=36)
        bx(200,810,760,96,'does the next calculation need it?','yellow',42,None,ch); bx(1090,810,600,96,'no: side by side','out',44,None,no); arrow((965,858),(1080,858),no)
        with al(ez(a+2)): line([(1330,585),(1330,780)],TX['out'],5)
        label(1360,652,'done sooner',a+2.2,'out',44,'l')
def chunks(x,y,w,t,n=3,h=88,g=12,names=None,lit=None,c='calc'):
    for i in range(n):
        k=c if lit==i else 'gray'
        with al(ez(t+i*.1)): box(x,y+i*(h+g),w,h,P[k][0] if lit==i else NEU,P[k][1],4 if lit==i else 3,10); text(x+24,y+i*(h+g)+h/2+14,(names or ('chunk 1','chunk 2','chunk 3'))[i],40,INK,1)
def s09(b):
    mini('copy','between the copies'); rd,wk,gr=cue(0,'reads its own'),cue(0,'works back'),cue(0,'it finds a gradient'); ad,rs,ke=cue(1,'their gradients'),cue(1,'reduce-scatter'),cue(1,'each card keeps'); sv,la,sd,wh=cue(2,'A card holds'),cue(2,'The last chunk'),cue(2,'MegaScale sends'),cue(2,'while the card')
    X=(470,1210); w=600
    for i in range(2):
        lit=None if G_()<wk else 2-min(2,int((G_()-wk)/.9)) if G_()<wk+2.7 else None
        if G_()>la: lit=2 if G_()<sd else 1 if G_()<sd+3.2 else 0
        bx(X[i],190,w,68,f'copy {i+1}: own text','in',40,None,rd if i else rd-.2); chunks(X[i],275,w,.1,lit=lit)
        for k in range(3):
            q=gr+(2-k)*.35; 
            sm=ke
            if G_()>b[2]-.1: q=(wh+3,wh+1.7,la+.9)[k]; sm=(wh+4.2,wh+3,sd+1.2)[k]
            if G_()>q: bx(X[i]+240,275+k*100+12,330,64,'gradients' if G_()<sm else 'share of the sum','yellow',36,None,q)
    for k in range(3):
        for z in range(3): pulse([(1075,308+k*100),(1205,308+k*100)],ad+.3+z*.7+k*.1,ad+.9+z*.7+k*.1,TX['yellow'],13); pulse([(1205,332+k*100),(1075,332+k*100)],ad+.5+z*.7+k*.1,ad+1.1+z*.7+k*.1,TX['yellow'],13)
    label(1140,625,'reduce-scatter: add up, keep a share',rs,'yellow',46,w=1300) if G_()<b[2] else None
    if G_()>b[2]-.1:
        lane(670,'calculates','calc',b[2]); lane(775,'sends','yellow',b[2]); label(400,640,'backward',b[2],INK,40,'l')
        for i,t in enumerate((la,wh,wh+1.8)): seg(400+i*355,670,355,f'chunk {3-i}','calc',t,d=1.2)
        for i,t in enumerate((sd,wh+1.9,wh+3)): seg(760+i*355,775,330,f'gradients {3-i}','yellow',t,d=1.2)
    else:
        bx(470,700,340,120,'weight','w',46,None,.3); arrow((820,760),(1370,760),gr,TX['yellow'],8); label(1095,735,'gradient',gr,'yellow',46); bx(1380,700,430,120,'changed weight','w',44,None,gr+1)
        for z in range(3): pulse([(820,760),(1365,760)],gr+1.4+z*1.6,gr+2.6+z*1.6,TX['yellow'],15)
        for z in range(3): pulse([(440,560),(440,280)],wk+z*1.6,wk+1.4+z*1.6,TX['calc'],13)
def s10(b):
    mini('copy','between the copies'); up,z,nd=cue(0,'Each card updates'),cue(0,'This is ZeRO'),cue(0,'So before'); ag,wh,al_=cue(1,'all-gather'),cue(1,'While the card'),cue(1,'the weights for'); of,so,lo=cue(2,'Only the first'),cue(2,'So its weights'),cue(2,'is still loading')
    X=(470,1210); w=600
    for i in range(2):
        with al(ez(.05)): box(X[i],190,w,340,NEU,GRB,4,14); text(X[i]+26,238,f'card in copy {i+1}',40,INK,1)
        label(X[i]+w/2,310,'weights of one chunk',.3,'w',40)
        for j in range(2):
            mine=j==i; q=up if mine else ag+.2
            with al(ez(.3)): box(X[i]+40+j*265,340,250,120,None,LINE,3,10,[10,8])
            with al(ez(max(.4,q)) if not mine else 1): box(X[i]+40+j*265,340,250,120,P['w'][0],P['w'][1],4,10); text(X[i]+165+j*265,415,'updated' if mine else 'collected',40,INK,1,an='c') if G_()>q else None
        glow(X[i]+34+i*265,334,262,132,up,'w',2); glow(X[i]+34+(1-i)*265,334,262,132,nd+.6,'yellow',2)
    for k in range(4): pulse([(1070,385),(1215,385)],ag-.5+k*.5,ag+k*.5,TX['yellow'],14); pulse([(1215,425),(1070,425)],ag-.3+k*.5,ag+.2+k*.5,TX['yellow'],14)
    label(640,508,'ZeRO: each card updates its share',z,'w',38,w=900) if G_()<b[1]-.1 and 0 else None
    label(1140,590,'ZeRO: each card updates only its share',z,'w',44,w=1300) if G_()<b[1]-.1 else label(1140,590,'all-gather: collect the shares',ag,'yellow',44,w=1300)
    lane(670,'calculates','calc',up); lane(775,'collects','yellow',up); L=400; w1=330
    for i in range(3): seg(L+w1+i*360,670,360,f'chunk {i+1}','calc',nd+.8 if i==0 else al_+1.1+(i-1)*1.3,d=1)
    for i in range(2): seg(L+w1+15+i*360,775,330,f'weights {i+2}','yellow',al_+i*1.3,d=1)
    if G_()>of: glow(L+w1-6,664,366,96,of,'calc',1)
    seg(L,775,w1,'weights 1','yellow',so+.3,d=1); seg(L,670,w1,'load text','in',so+1.3,d=1)
def vecs(x,y,w,t,c='in',s=None):
    with al(ez(t)):
        for i in range(4): box(x+i*w/4,y,w/4-6,44,P[c][1],None,0,5)
def s11(b):
    mini('pipe','groups of layers'); rc,ca,se=cue(0,'A card receives'),cue(0,'It calculates'),cue(0,'and sends'); of,go,sl=cue(1,'Often'),cue(1,'The card can'),cue(1,'So the slower'); nx,sp,wt,old=cue(2,'But the next'),cue(2,'So MegaScale'),cue(2,'The card waits'),cue(2,'and sends the old')
    for i,n in enumerate(('group before','this card','group after')):
        with al(ez(.05+i*.15)): layer(470+i*470,215,400,200,4)
        label(670+i*470,470,n,.2+i*.15,'calc' if i==1 else INK,42)
    glow(930,205,420,220,ca,'calc',2)
    for z in range(2): pulse([(872,315),(938,315)],rc+.3+z*.6,rc+.8+z*.6,TX['yellow'],18); pulse([(1342,315),(1408,315)],se+.2+z*.6,se+.7+z*.6,TX['yellow'],18)
    if G_()<b[2]-.05:
        with al(ez(of-.8 if of>1 else .1)): text(400,570,'usual',44,TX[MG],1)
        lane(620,'this card',INK,rc)
        for i in range(3): seg(400+i*475,620,215,'send + receive' if G_()>of else 'receive' if i==0 else 'send','yellow',(rc if i==0 else se+(i-1)*.6),sz=34); seg(615+i*475,620,255,'calculate','calc',ca if i==0 else se+.4+i*.6)
        label(1100,800,'waits until both are finished',go+.4,'err',46,w=1300)
        for i in range(3): glow(394+i*475,612,220,100,sl+i*.2,'err',2)
    else:
        lane(540,'receives','yellow',b[2]-.4); lane(645,'calculates','calc',b[2]-.4); lane(750,'sends','yellow',b[2]-.4)
        for i in range(4): seg(400+i*350,540,140,'receive','yellow',nx+.3+i*.35 if i<2 else wt+i*.3,sz=30); seg(540+i*350,645,210,'calculate','calc',nx+.8+i*.35 if i<2 else wt+.4+i*.3)
        for i in range(3): seg(895+i*350,750,170,'send','yellow',old+i*.5)
        arrow((470,628),(552,642),nx+.8,INK,5); label(1100,890,'only the receiving holds it up',wt+.5,'out',44,w=1300)
def s12(b):
    mini('pipe','groups of layers'); fw,bw=cue(0,'Forward makes'),cue(0,'Backward finds'); lk,ci,go,ne=cue(1,'Look at'),cue(1,'What comes in'),cue(1,'What goes out'),cue(1,'This backward'); hid,on=cue(2,'So here'),cue(2,'One calculation')
    bx(470,205,640,110,'forward: predict','in',46,None,fw); bx(1170,205,640,110,'backward: gradients','calc',46,None,bw)
    label(1140,400,'forward and backward take turns',.1,INK,46,w=1300)
    Y=(505,640,775); lane(Y[1],'calculates','calc',.1); lane(Y[0],'receives','yellow',lk); lane(Y[2],'sends','yellow',lk); w=350
    for i in range(4): seg(400+i*w,Y[1],w,('forward','backward')[i%2],('in','calc')[i%2],(.2,fw,bw,bw+.8)[i] if i<1 else (fw+.6 if i==1 else bw+.5+i*.2),d=.7)
    seg(790,Y[0],270,'vectors','yellow',ci); path([(1065,Y[0]+42),(1130,Y[0]+42),(1160,Y[1]-6)],ci+1,TX['yellow'],6)
    seg(790,Y[2],270,'gradients','yellow',go); path([(785,Y[2]+42),(700,Y[2]+42),(700,900),(560,900)],go+.8,TX['yellow'],6); label(545,914,'to the card before',go+1,'yellow',38,'r',440)
    glow(744,Y[1]-6,356,96,ne,'out',2)
    if G_()>hid:
        seg(1190,Y[0],240,'gradients','yellow',hid+.3); seg(1140,Y[2],270,'vectors','yellow',hid+.5); seg(1490,Y[0],270,'vectors','yellow',hid+.7); seg(1490,Y[2],270,'gradients','yellow',hid+.9)
        for i in range(3): glow(400+(i+1)*w-22,Y[1]-8,40,100,on+i*.3,'out',2)
def frag(x,y,t,share):
    "part results of the four words, as half filled boxes"
    for j,wd in enumerate(W4):
        with al(ez(t+j*.08)): Y=y+(33 if share else 3); poly([(x+j*140+3,Y),(x+j*140+127,Y),(x+j*140+127,Y+26),(x+j*140+3,Y+26)],mix(P['out'][0],P['out'][1],.35),mix(P['out'][0],P['out'][1],.35),1); box(x+j*140,y,130,62,None,P['out'][1],3,8); text(x+j*140+65,y+43,wd,34,INK,1,an='c')
def s13(b):
    mini('in','cards of one layer'); c1,c2,bt=cue(0,'Card one'),cue(0,'Card two'),cue(0,'But the heads'); ag,pa,rs=cue(1,'So the cards'),cue(1,'each card has only'),cue(1,'A reduce-scatter'); wa,w1,w2=cue(2,'Here, the'),cue(2,'Without the words'),cue(2,'And without')
    X=(470,1170); w=630
    for i in range(2):
        with al(ez(.05)): box(X[i],190,w,715,NEU,GRB,3,14)
        text(X[i]+w-24,236,f'card {i+1}',36,INK,1,an='r')
        for j,wd in enumerate(W4):
            mine=j//2==i; t=(c1,c2)[i]+.5+(j%2)*.4 if mine else ag+.6+(j%2)*.3
            vecw(X[i]+28+j*146,262,136,wd,t,38,80)
        layer(X[i]+28,420,w-56,170,4)
        if G_()>pa: frag(X[i]+36,650,pa,i)
        for j in range(2):
            k=i*2+j; vecw(X[i]+150+j*170,800,150,W4[k],rs+.9+j*.2,40,76,'out')
        glow(X[i]+20,412,w-40,186,bt+.5,'p',2)
    for z in range(4): pulse([(1050,300),(1200,300)],ag+z*.4,ag+.6+z*.4,TX['yellow'],15); pulse([(1200,330),(1050,330)],ag+.2+z*.4,ag+.8+z*.4,TX['yellow'],15); pulse([(1050,745),(1200,745)],rs+z*.4,rs+.6+z*.4,TX['yellow'],15); pulse([(1200,775),(1050,775)],rs+.2+z*.4,rs+.8+z*.4,TX['yellow'],15)
    label(440,560,'1. all-gather',ag+.4,'yellow',44,'r',360); label(440,625,'collect the words',ag+1,INK,38,'r',360); label(440,745,'2. reduce-scatter',rs+.3,'yellow',44,'r',360); label(440,810,'add up the parts',rs+1,INK,38,'r',360)
    for i in range(2): glow(X[i]+18,252,w-36,100,w1,'err',2); glow(X[i]+130,790,360,96,w2,'err',2)
    label(440,890,'both must finish',wa+.6,'err',40,'r',360)
def s14(b):
    mini('in','cards of one layer'); st,ag,ad,rs=cue(0,'Attention and MLP'),cue(0,'so one all-gather'),cue(0,'Their results'),cue(0,'so one reduce-scatter'); jo,ma,lo=cue(1,'joins these'),cue(1,'A weight matrix'),cue(1,'Its calculation')
    if G_()<b[1]-.05:
        vecw(1040,195,200,'words',.1,44,78); bx(910,320,460,84,'one all-gather','yellow',44,None,ag); attbox(560,470,480,150,st); mlpbox(1240,470,480,150,st+.2)
        path([(1140,276),(1140,314)],.3,INK,5); path([(1140,408),(1140,436),(800,436),(800,464)],st+.2,INK,5); path([(1140,408),(1140,436),(1480,436),(1480,464)],st+.2,INK,5)
        path([(800,623),(800,655),(1085,655),(1085,690)],ad,INK,5); path([(1480,623),(1480,655),(1195,655),(1195,690)],ad,INK,5); bx(1080,694,120,70,'+','out',52,None,ad); bx(880,810,520,84,'one reduce-scatter','yellow',44,None,rs); path([(1140,768),(1140,804)],rs,INK,5)
        for z in range(2): pulse([(1140,408),(1140,436),(800,436),(800,500)],ag+.6+z,ag+1.4+z,TX['in'],15); pulse([(1140,408),(1140,436),(1480,436),(1480,500)],ag+.6+z,ag+1.4+z,TX['in'],15)
    else:
        with al(ez(b[1]-.3)): box(470,195,1340,300,P['w'][0],P['w'][1],4,14); text(1140,248,'the MLP on this card',44,TX['w'],1,an='c')
        for i,(n,m,x) in enumerate((('first weight matrix','+ all-gather',510),('last weight matrix','+ reduce-scatter',1160))):
            with al(ez(b[1]+.1+i*.2)): box(x,280,610,185,NEU,P['w'][1],3,10)
            for r in range(4):
                for c in range(6):
                    with al(ez(b[1]+.1+i*.2)): box(x+26+c*32,305+r*35,27,29,mix(P['w'][0],P['w'][1],.35+.55*((c*7+r*5+i*3)%5)/4),None,0,3)
            label(x+240,350,n,b[1]+.2+i*.2,INK,38,'l',360); label(x+240,420,m,jo+.4+i*.4,'yellow',42,'l',360)
        for i in range(2): glow(530+i*650,296,204,150,ma+.3,'w',2)
        for y,n,v,c,q in ((640,"attention's matrix",430,'p',ma+1.6),(745,"MLP's matrix",1050,'w',lo)):
            label(530,y+56,n,q,c,42,'r',430)
            with al(ez(q)): box(560,y,v*ez(q,.9),84,P[c][1],None,0,8)
        with al(ez(lo+.8)): box(560,850,700*ez(lo+.8,.9),60,P['yellow'][1],None,0,8)
        label(530,892,'message',lo+.8,'yellow',42,'r'); note('A drawing: the lengths are not measured.',926,1290)
def table(x,y,nr,nc,u,v,c,on,t=.05,seed=0):
    "a table of numbers: rows and columns fill when on(r,c) says since when"
    for r in range(nr):
        for k in range(nc):
            q=on(r,k)
            with al(ez(t)): box(x+k*u,y+r*v,u-6,v-6,None,LINE,2,5)
            with al(ez(q,.35)): box(x+k*u,y+r*v,u-6,v-6,mix(P[c][0],P[c][1],.35+.55*((r*3+k*5+seed)%6)/5),None,0,5)
def s15(b):
    mini('in','cards of one layer'); cu,ar,st=cue(0,'is then cut'),cue(0,'the words arrive'),cue(0,'can start'); t0,t1,t1c,t2,t2c,t3=cue(1,'First, '),cue(1,'While the card'),cue(1,'arrives'),cue(1,'While it works'),cue(1,'arrives',2),cue(1,'And then'); on,re=cue(2,'So the card only'),cue(2,'The rest')
    cp=[t0+.2,t1c-.5,t2c-.4,t3]; ca=[t1,t2,t3,t3+1.0]; x=(640,1010,1490); v=78
    for r,w in enumerate(W4): label(620,262+r*v+48,w,.1+r*.1,'in',44,'r',200)
    table(x[0],262,4,5,56,v,'in',lambda r,k:cp[r]+k*.05); table(x[1],262,4,7,56,v,'w',lambda r,k:.2+k*.03,seed=2); table(x[2],262,4,5,56,v,'calc',lambda r,k:ca[r]+.4+k*.05,seed=4)
    label(955,430,'×',.3,INK,60); label(1446,430,'=',.3,INK,60)
    for X,s,c in ((780,'words','in'),(1206,'first weight matrix','w'),(1630,'result','calc')): label(X,235,s,.2,c,40,w=460)
    if G_()<t0:
        for r in range(4): glow(634,256+r*v,290,v+4,ar+r*.25,'in',1)
        for r in range(4): glow(1484,256+r*v,290,v+4,cu+r*.2,'calc',1)
        glow(634,256,290,v+4,st+.2,'yellow',1)
    for r in range(4): glow(634,256+r*v,290,v+4,cp[r],'yellow',1,.9)
    lane(655,'copies','yellow',.2); lane(765,'calculates','calc',.2); w=280
    for r,wd in enumerate(W4): seg(400+r*w,655,w,wd,'yellow',cp[r],d=.8); seg(400+(r+1)*w,765,w,f'{wd} × weights','calc',ca[r],sz=36,d=.8)
    glow(394,650,w+6,96,on+.3,'err',2); label(400,905,'waits only here',on+.6,'err',42,'l') ; glow(394+w,650,3*w+6,96,re+.2,'out',2); label(1100,905,'hidden',re+.4,'out',42)
def s16(b):
    mini('in','cards of one layer'); cu,sl=cue(0,'is cut into'),cue(0,'Each piece'); f,sd,ad,me=cue(1,'As soon as'),cue(1,"it's sent"),cue(1,'and added'),cue(1,'Meanwhile'); la,bk=cue(2,'Only the last'),cue(2,'In the backward')
    x=(640,1010,1470); v=78; ca=[sl,me,me+2.0]; se=[sd,me+2.0,la]
    for r,w in enumerate(W4): label(620,262+r*v+48,w,.1,'in',44,'r',200)
    gp=18*ez(cu,.8)
    table(x[0],262,4,5,56,v,'calc',lambda r,k:.1); 
    for s in range(3):
        table(x[1]+s*(112+gp),262,4,2,56,v,'w',lambda r,k:.2,seed=s*2); table(x[2]+s*(100+gp),262,4,2,50,v,'out',lambda r,k,s=s:ca[s]+.5+r*.06,seed=s)
        glow(x[1]+s*(112+gp)-6,254,120,v*4+8,(cu+.6+s*.25) if G_()<sl else ca[s],'w',1); glow(x[2]+s*(100+gp)-6,254,108,v*4+8,se[s] if G_()>sd-.1 else sl+.8,'yellow',1)
    label(955,430,'×',.1,INK,60); label(1432,430,'=',.1,INK,60)
    for X,s,c in ((780,'words so far','calc'),(1200,'last weight matrix','w'),(1640,'result','out')): label(X,235,s,.1,c,40,w=440)
    lane(655,'calculates','calc',.2); lane(765,'sends, adds','yellow',.2); w=330
    for s in range(3): seg(400+s*w,655,w,f'slice {s+1}','calc',ca[s],d=1); seg(400+(s+1)*w,765,w,f'slice {s+1}','yellow',se[s],d=1)
    glow(394+3*w,759,w+6,96,la+.8,'err',2); label(1555,905,'still visible',la+1,'err',42); label(400,905,'the same in the backward direction',bk+.4,INK,42,'l',900)
def s17(b):
    fw,lt=cue(0,'The first weights'),cue(0,'Later weights'); il,bg,gr=cue(1,'Inside each'),cue(1,'Between the'),cue(1,'And the gradients'); sd,mo,la=cue(2,'The cards still'),cue(2,'But now'),cue(2,'In the tests')
    hi={}
    for k,t in (('copy',fw),('in',il),('pipe',bg)):
        if G_()>t: hi[k]=t
    if b[1]<G_()<gr: hi.pop('copy',None)
    spread(110,192,1000,300,.05,-9,-9,1,hi)
    for i,(s,t) in enumerate((('copies: weights, gradients',fw),('layer: words, sums',il),('groups: vectors',bg))): bx(1180,192+i*104,640,90,s,'yellow',42,None,t)
    lane(545,'calculates','calc',.1); lane(645,'layer','yellow',.2,h=62); lane(728,'groups','yellow',.3,h=62); lane(811,'copies','yellow',.4,h=62)
    S=[('load text',240,'in'),('forward 1',290,'calc'),('forward 2',290,'calc'),('backward 2',300,'calc'),('backward 1',300,'calc')]; x=400; q=[fw,lt,lt+1,lt+1.9,lt+2.6]; xs=[]
    for (s,w,c),t in zip(S,q): seg(x,545,w,s,c,t if t>fw else .4,d=.8); xs.append(x); x+=w
    seg(400,811,230,'weights 1','yellow',fw+.3,60,32); seg(645,811,270,'weights 2','yellow',lt+.3,60,32)
    seg(xs[4]+15,811,275,'gradients 2','yellow',gr+.3,60,32)
    for i in range(1,5):
        for j in range(4): seg(xs[i]+18+j*66,645,60,'','yellow',il+.4+i*.25+j*.1,60,d=.3)
        i>1 and seg(xs[i]+30,728,190,'vectors','yellow',bg+.3+i*.25,60,32)
    glow(390,535,1440,350,mo,'out',2)
    for i in range(5): pulse([(xs[i]+10,587),(xs[i]+S[i][1]-10,587)],la+i*.45,la+.45+i*.45,TX['out'],14)
    for i in range(3): glow(1174,187+i*104,652,100,sd+i*.3,'yellow',1)
    note('A drawing: the lengths are not measured.')
def s18(b):
    if G_()<b[1]-.05:
        w,t=cue(0,'While the cards'),cue(0,'the text for'); lane(330,'cards','calc',.1); lane(480,'machine','in',.1)
        seg(400,330,560,'calculate: step 1','calc',.3,110,42); seg(960,330,330,'add gradients','yellow',w,110,42); seg(1290,330,520,'calculate: step 2','calc',t+2,110,42); seg(960,480,330,'prepare text 2','in',t,110,42)
        path([(1215,600),(1215,650),(1550,650),(1550,450)],t+1.6,TX['in'],6); label(1130,745,'text 2 is ready when step 2 starts',t+2.2,'out',48,w=1300); glow(950,320,350,280,t+.4,'yellow',2)
        note('A drawing: the lengths are not measured.')
    else:
        r,sm,cp=cue(1,'And one reader'),cue(1,'so they need'),cue(1,'Each card copies')
        with al(ez(b[1]-.3)): box(480,190,1340,700,NEU,GRB,4,16); text(1780,240,'one machine',40,INK,1,an='r')
        page(110,420,230,260,b[1]-.3,'in',5,2); label(225,740,'stored text',b[1]-.2,'in',42); bx(560,455,290,150,'one reader','in',46,None,r); arrow((350,530),(550,530),r+.3); bx(960,455,320,150,'shared memory','in',44,None,r+.8); arrow((855,530),(950,530),r+.8)
        for i in range(4):
            bx(1480,280+i*145,280,115,'card','calc',46,None,b[1]-.2+i*.1); arrow((1288,530),(1470,337+i*145),cp+i*.2,TX['in'],5)
            pulse([(1288,530),(1470,337+i*145)],cp+1+i*.2,cp+1.8+i*.2,TX['in'],14); glow(1472,272+i*145,296,131,sm+i*.15,'in',1)
        for z in range(3): pulse([(350,530),(550,530)],r+.8+z*1.1,r+1.6+z*1.1,TX['in'],14)
# ---------------------------------------------------------------- starting
def startbars(D,y0=600):
    for i,(nm,v,sh,c,t) in enumerate(D):
        y=y0+i*110; label(500,y+58,nm,t,c,42,'r',440)
        with al(ez(t+.1)): box(530,y,max(8,900*v/1047*ez(t+.1,1.4 if v>900 else .8)),84,P[c][1],None,0,6)
        label(552+900*v/1047,y+58,sh,t+.7,c,44,'l')
def s19(b):
    st,co,gr=cue(0,'That begins'),cue(0,'The cards have'),cue(0,'for example'); rp,sv,tk=cue(1,'its cards report'),cue(1,'It serves'),cue(1,'With 2,048'); nw,dn=cue(2,'The authors'),cue(2,'That brings')
    old=max(0,min(5,int((G_()-sv)/1.0)+1)) if G_()>sv else 0; new=max(old,min(12,old+int((G_()-nw-1)*4))) if G_()>nw+1 else old; kit.G.log.append(new)
    for i in range(12):
        x=100+(i%6)*150; y=235+(i//6)*150; k='out' if i<new else 'in'
        with al(ez(.1+i*.04)): box(x,y,125,110,P[k][0],P[k][1],4,10); text(x+62,y+68,'card',38,INK,1,an='c')
        if i%2==0:
            with al(ez(co+(i//2)*.15)): line([(x+125,y+55),(x+150,y+55)],TX['yellow'],8)
            glow(x-8,y-8,291,126,gr+(i//2)*.1,'yellow',2)
    label(535,555,'connected in groups',co+.4,INK,42)
    c='yellow' if G_()<nw else MS; bx(1290,300,440,170,'one shared list' if G_()<nw else 'list that never blocks',c,46,None,rp); arrow((1010,385),(1278,385),rp+.3)
    for z in range(5): pulse([(1010,385),(1278,385)],sv+z,sv+z+.7,TX['in'],15)
    for z in range(9): pulse([(1010,360+(z%3)*25),(1278,360+(z%3)*25)],nw+1+z*.25,nw+1.5+z*.25,TX['out'],14)
    for z in range(3): pulse([(100,205),(960,205)],.8+z*1.5,2.2+z*1.5,TX['in'],12)
    label(1510,540,'one by one',sv+.3,'err',44) if G_()<nw else label(1510,540,'many at once',nw+1,'out',44)
    startbars([('before',1047,'1,047 seconds',MG,tk),('better list',361,'361 seconds',MS,dn)],630); note('Time to connect 2,048 cards.') if G_()>tk else None
def s20(b):
    af,al_,mo=cue(0,'After connecting'),cue(0,'all cards of the'),cue(0,'More cards'); od,nw=cue(1,'connects the groups'),cue(1,'Now 2,048'); te,ag=cue(2,'More than'),cue(2,'because after')
    for r,(y,n,c) in enumerate(((235,'before',MG),(400,'MegaScale',MS))):
        if r and G_()<b[1]-.2: continue
        T=.1 if not r else od; label(330,y+66,n,max(.05,T-.2),c,46,'r')
        x=370
        for i in range(6):
            t=T+(0 if i==0 else af+i*.55 if not r else i*.2); t=t if r else ([.1]+[mo+.3*(j) for j in range(5)])[i]
            with al(ez(t)): box(x,y,120,100,P['in'][0],P['in'][1],3,8); text(x+60,y+65,'group',34,INK,1,an='c')
            x+=130
            if not r or i in(5,):
                q=al_ if (not r and i==0) else t+.25
                with al(ez(q)): box(x,y,90,100,P['err'][0],P['err'][1],3,8); text(x+45,y+65,'wait',34,INK,1,an='c')
                x+=100
    if G_()>mo and G_()<b[1]-.2: label(1070,460,'more groups: more waits',mo+.6,'err',46)
    if G_()<b[1]-.2:
        for i in range(48):
            on=G_()>al_; 
            with al(ez(.2)): box(370+(i%24)*58,540+(i//24)*70,46,54,P['err' if on else 'in'][0],P['err' if on else 'in'][1],3,6)
        label(1066,740,'all cards wait for the slowest group',al_+.5,'err',46)
        for z in range(3): glow(360,530,1410,144,al_+.3+z*3,'err',1)
    startbars([('before',1047,'1,047 seconds',MG,b[1]-.1),('better list',361,'361 seconds',MG,b[1]),('fewer waits, too',5,'under 5 seconds',MS,nw)],560) if G_()>b[1]-.2 else None
    for z in range(3): pulse([(370,518),(1180,518)],b[1]+1+z*1.8,b[1]+2.6+z*1.8,TX['in'],12)
    if G_()>te: bx(1130,770,690,110,'over 10,000 cards: under 30 s',MS,42,None,te); glow(1122,762,706,126,te+1.4,MS,5)
    note('Bars: time to connect 2,048 cards. The rows above are a drawing.') if G_()>b[1]-.2 else None
# ---------------------------------------------------------------- breakdowns
def beat(x,y,w,H,ph=0,c='out',on=1):
    n=int(w/9.4); pts=[(x+j*9.4,y-(44 if (j+int(H*9)+ph)%14==0 else -18 if (j+int(H*9)+ph)%14==1 else 0)) for j in range(n)]
    with al(on): line(pts,TX[c],4)
def s21(b):
    se,dr,hb=cue(0,'each machine'),cue(0,'the driver'),cue(0,'heartbeat'); a1,a2,a3,lk,wn=cue(1,'the state'),cue(1,'error messages'),cue(1,'how much'),cue(1,'This traffic'),cue(1,'If it drops'); mi,ps=cue(2,'If a heartbeat'),cue(2,'It pauses')
    H=min(G_(),END()); kit.G.log.append(int(H*5)); bad=2
    bx(660,190,600,110,'driver','p',52,None,.3); glow(650,180,620,130,dr,'p',2)
    for i in range(6):
        x=90+i*295; dead=i==bad and G_()>mi+.5; c='err' if dead else 'yellow' if G_()>ps else 'in'
        machine(x,700,265,120,c,.1+i*.06); 
        if G_()>se: (line([(x+5,870),(x+255,870)],TX['err'],5) if dead else beat(x+5,870,255,H if G_()<ps or 1 else ps,i*3,on=ez(se)))
        for z in range(9):
            t=dr+.2+z*2.1+i*.12
            if t<END()-1 and not (i==bad and t>mi): pulse([(x+132,690),(960,310)],t,t+.8,TX['out'],11)
        with al(ez(ps)): arrow((960,310),(x+132,690),ps,TX['yellow'],4)
    if G_()<mi:
        for i,(s,t) in enumerate((('state of the training',a1),('error messages',a2),('network traffic',a3))): bx(330+i*430,400,400,95,s,'gray',38,None,t)
        if G_()>lk:
            with al(ez(lk)): box(620,530,680,130,BG,LINE,3,8)
            n=min(14,int((min(G_(),END())-lk)*2.2)); 
            for j in range(14):
                h=80 if j<10 or G_()<wn else 28
                with al(ez(lk+j*.12)): box(640+j*47,645-h,32,h,P['yellow' if h>50 else 'err'][1],None,0,4)
            label(1330,610,'traffic, step by step',lk+.3,INK,36,'l',480) if G_()<wn else label(1330,610,'warning',wn+.4,'err',46,'l')
    else: label(960,480,'no heartbeat from one machine',mi+.6,'err',50) if G_()<ps else label(960,480,'pause on all machines',ps,'yellow',50)
def s22(b):
    fnd,ru,ins,ne=cue(0,'has to find'),cue(0,'All machines run'),cue(0,'They check'),cue(0,'and those to'); lo,fa,so=cue(1,'Long tests'),cue(1,'And tests'),cue(1,'So the authors'); ou,he,go=cue(2,'is taken out'),cue(2,'A healthy one'),cue(2,'Then the training'); bad=2
    for i in range(4):
        x=130+i*430; o=ez(ou,.9) if i==bad else 0; k='err' if i==bad and G_()>ne+1.6 else 'yellow' if ru<G_()<go else 'in'
        def m(X,Y,k,a=1):
            with al(a): box(X,Y,350,300,NEU,P[k][1],5,14)
            for c in range(4):
                with al(a): box(X+45+(c%2)*150,Y+45+(c//2)*120,110,90,P['calc'][0],P['calc'][1],3,8); text(X+100+(c%2)*150,Y+102+(c//2)*120,'card',34,INK,1,an='c')
        m(x,215+o*330,k,ez(.05+i*.1)*(1-o))
        if i==bad and G_()>he: m(x,215-300*(1-ez(he,.8)) if 0 else 215,'out' if G_()<go else 'in',ez(he,.7))
        for z in range(3): pulse([(x+100,260),(x+250,260),(x+250,430),(x+100,430),(x+100,260)],ins+.3+z*1.3,ins+1.6+z*1.3,TX['yellow'],13)
        if i<3:
            for z in range(3): pulse([(x+352,365),(x+428,365)],ne+.2+z*.8,ne+.9+z*.8,TX['yellow'],15)
    for z in range(3):
        for i in range(3): pulse([(130+430*i+352,365),(130+430*i+428,365)],so+z*1.2,so+1+z*1.2,TX['yellow'],15)
    for i in range(4): glow(120+430*i,205,370,320,fnd+i*.5,'yellow',1)
    for i in range(4): glow(120+430*i,205,370,320,ru+.2+i*.4,'yellow',1)
    label(130+430*bad+175,570,'faulty',ne+1.6,'err',46) if G_()<ou else label(130+430*bad+175,570,'healthy, tested',he+.4,'out',44) if G_()<go else None
    if G_()<b[2]-.1: 
        for i,(s,c,t) in enumerate((('too long: training waits','yellow',lo),('false alarms: healthy ones go','err',fa),('several light tests','out',so))): bx(90+i*590,680,560,130,s,c,40,None,t)
        label(960,680,'connections inside and between machines',ins+.3,INK,46) if G_()<b[1]-.1 else None
    else:
        q=ez(go,.6); label(120,680,'training',b[2],INK,44,'l')
        with al(ez(b[2]-.1)): box(120,710,1680,80,NEU,GRB,3,10); u=.72 if G_()<go else lerp(.72,.6,ez(go,.8))+.05*max(0,min(G_(),END())-go-.8); box(124,714,1672*min(.95,u),72,P['calc'][1],None,0,8); line([(1128,695),(1128,805)],TX['yellow'],8)
        label(1128,865,'last save',b[2]+.2,'yellow',46)
def s23(b):
    ho,lo,sh=cue(0,'It holds'),cue(0,'Work done'),cue(0,'So the job'); f,q,bk=cue(1,'First, each'),cue(1,'That takes'),cue(1,'Then the card'); h,w=cue(2,'a helper'),cue(2,'writes the copy')
    if G_()<b[1]-.05:
        bx(330,220,590,130,'the weights','w',50,None,ho); bx(1000,220,590,130,'state of the optimizer','gray',46,None,ho+.7); label(960,430,'checkpoint',.2,'yellow',52)
        label(120,545,'training',.2,INK,44,'l')
        with al(ez(.1)): box(120,575,1680,100,NEU,GRB,3,10)
        u=.5+.0*G_(); u=min(.72,.1+.62*lin(.2,lo+.4)); 
        with al(ez(.1)): box(124,579,1672*u,92,P['calc'][1],None,0,8)
        for k,s in enumerate((.2,.5)):
            with al(ez(.2+(s-.1)/.62*(lo+.4))): line([(120+1680*s,555),(120+1680*s,695)],TX['yellow'],8)
        label(960,755,'last checkpoint',.4+.4/.62*(lo+.4),'yellow',44)
        if G_()>lo+.6:
            with al(ez(lo+.6)): box(960,579,364,92,P['err'][0],P['err'][1],4,8); text(1142,640,'lost',46,INK,1,an='c')
        label(1345,640,'crash',lo+.4,'err',46,'l')
        for k in range(6):
            with al(ez(sh+k*.12)): line([(230+k*150,850),(230+k*150,900)],TX['yellow'],8)
        with al(ez(sh)): line([(120,900),(1800,900)],LINE,4)
        label(1180,885,'save often',sh+.6,'yellow',46,'l')
    else:
        for i,(n,cc,t) in enumerate((('card','calc',b[1]-.3),('memory','yellow',b[1]-.1),('shared storage','out',b[1]))): bx(120+i*640,215,400,170,n,cc,48,None,t)
        arrow((530,300),(750,300),f+.4,TX['yellow'],12); label(640,265,'seconds',q,'yellow',42,w=210); arrow((1170,300),(1390,300),w,TX['out'],6); label(1280,265,'longer',cue(2,'That takes'),'out',42,w=210)
        for z in range(3): pulse([(530,300),(745,300)],f+.8+z*.8,f+1.4+z*.8,TX['yellow'],18)
        for z in range(3): pulse([(1170,300),(1385,300)],w+.6+z*1.6,w+2.2+z*1.6,TX['out'],18)
        lane(500,'card','calc',b[1],x0=380,h=110); lane(660,'helper','out',b[2],x0=380,h=110) if G_()>b[2]-.1 else None
        seg(380,500,420,'training','calc',b[1]-.2,110,46); seg(800,500,170,'copy','yellow',f+.5,110,46,1.2); seg(970,500,840,'training','calc',bk,110,46,1.6); seg(970,660,760,'write to storage','out',h,110,46,3)
        glow(964,494,850,122,cue(2,"but the training"),'calc',2); note('A drawing: the lengths are not measured.')
def s24(b):
    ca,ev=cue(0,'because the training'),cue(0,'And if every'); sa,on,pa,fa=cue(1,'But cards in'),cue(1,'So only one'),cue(1,'and passes'),cue(1,'That makes')
    many=G_()<on; bx(110,420,360,190,'shared storage','out',46,None,.1)
    for i in range(6):
        y=205+i*112; k='w' if G_()>sa else 'gray'
        bx(1290,y,470,92,f'card in copy {i+1}','calc',40,None,.15+i*.08)
        if G_()>sa: 
            with al(ez(sa+i*.08)): box(1690,y+22,48,48,P['w'][1],None,0,6)
        if many:
            arrow((480,515),(1275,y+46),ca+i*.12,TX['yellow'],4)
            for z in range(4): pulse([(480,515),(1275,y+46)],ev+1+z*1.4+i*.2,ev+2.3+z*1.4+i*.2,TX['yellow'],11)
        elif i:
            path([(1285,251),(1190-i*22,251),(1190-i*22,y+46),(1280,y+46)],pa+i*.15,TX['w'],5); [pulse([(1285,251),(1190-i*22,251),(1190-i*22,y+46),(1280,y+46)],pa+1+i*.15+z*1.5,pa+2.2+i*.15+z*1.5,TX['w'],13) for z in range(3)]
    if not many:
        path([(480,515),(700,515),(700,240),(1280,240)],on,TX['yellow'],8)
        for z in range(2): pulse([(480,515),(700,515),(700,240),(1280,240)],on+.6+z*1.2,on+1.8+z*1.2,TX['yellow'],16)
    glow(100,410,380,210,ev+1.2,'err',2) if many else None
    label(290,690,'bottleneck',ev+1.2,'err',46) if many else label(290,690,'one read',on+.6,'out',46)
    label(290,340,'checkpoint',.3,'yellow',46); label(960,900,'cards that need the same data',sa+.5,'w',42) if many else label(700,900,'one card reads, then passes it on',pa+.4,'out',44)
# ---------------------------------------------------------------- finding faults
def s25(b):
    if G_()<b[1]-.05:
        t0,sl=cue(0,'but are slower'),cue(0,'the slowest one'); a=cue(0,'And the other')
        for i in range(6):
            slow=i==3; y=205+i*110; L=min(1.2 if slow else 1,lin(.3,max(2,t0+1))*1.2); hot=slow and G_()>t0
            label(400,y+62,'machine',.05+i*.06,'yellow' if hot else INK,44,'r')
            with al(ez(.1)): box(430,y+10,max(8,900*L),76,P['yellow' if hot else 'calc'][1],None,0,8)
            if not slow:
                with al(ez(a+i*.1)): box(1336,y+10,174,76,None,GRB,4,8,[10,8])
        label(1540,300,'waiting',a+.4,MG,46,'l'); label(1540,597,'the slowest',sl,'yellow',44,'l',250); glow(420,205+3*110,1100,96,sl+.2,'yellow',2)
        note('A drawing. In the paper, slow machines took about 10 percent longer.')
    else:
        import random; r=random.Random(3); V=[r.random() for _ in range(400)]; SS=(97,301); m,s,te,o,sm=cue(1,'A heat map'),cue(1,'About one'),cue(2,'Tests on'),cue(2,'When the'),cue(2,'different runs'); now=int(max(0,(G_()-b[1]+.3)*220)); kit.G.log.append(min(now,400)); q=ez(m,1); hot=ez(s,.6)
        def col(i):
            if i in SS: return mix(mix('#3A4350','#2D6A86',q),P['yellow'][1],hot) if G_()<o else mix(P['yellow'][1],BG,ez(o,.8))
            return mix('#3A4350',mix('#1F4E68','#3A86A8',V[i]),q) if i<now else '#2A303A'
        field(100,215,40,10,34,9,b[1]-.3,col)
        for i in SS: glow(100+(i%40)*43-10,215+(i//40)*43-10,54,54,s+.2,'yellow',3)
        label(960,715,'each square: one machine',b[1]+.1,INK,44) if G_()<b[2]-.1 else label(960,715,'a test on one card did not show it',te,'yellow',44)
        if G_()<b[2]-.1: label(960,800,'1 in 200 is slower',s+.6,'yellow',50)
        else:
            for i in range(3): 
                label(500,800+i*46,f'run {i+1}',b[2]+i*.1,INK,36,'r'); f=lerp((.78,.95,.86)[i],.97,ez(sm,.9))
                with al(ez(b[2]+.1)): box(530,770+i*46,1000*f,34,P['out' if G_()>sm else 'gray'][1],None,0,5)
            label(1560,846,'same speed',sm+.6,'out',44,'l')
        note('A drawing of the map and the runs, not measured values.')
def s26(b):
    ha,ne,ot,al_=cue(0,'one card hangs'),cue(0,'The cards that'),cue(0,'Then others'),cue(0,'until the whole'); wr,no,gi=cue(1,'writes down'),cue(1,'The card that'),cue(1,"That's how"); mp,wh,ou=cue(2,'A map'),cue(2,'and which'),cue(2,'Then its')
    bad=(1,2); N={}
    for r in range(4):
        for c in range(6):
            d=abs(r-bad[0])+abs(c-bad[1]); x=110+c*195; y=215+r*160
            t={0:ha,1:ne,2:ot}.get(d,al_+(d-3)*.25); st=G_()>t+.2; k='err' if d==0 and st else 'yellow' if st else 'calc'
            gone=d==0 and G_()>ou+.4
            with al(ez(.05+(r+c)*.03)): box(x,y,160,120,NEU if gone else P[k][0],P[k][1],5 if d==0 else 3,10,[10,8] if gone else None)
            if G_()>wr and d: page(x+45,y+20,70,80,wr+.4,'yellow',3,1)
            if d==0 and G_()>no and not gone: label(x+80,y+82,'?',no,INK,60)
            if G_()>wh and d==1: cx,cy=110+bad[1]*195+80,215+bad[0]*160+60; f0,f1=(.42,.58) if r==bad[0] else (.38,.62); line([(lerp(cx,x+80,f0),lerp(cy,y+60,f0)),(lerp(cx,x+80,f1),lerp(cy,y+60,f1))],TX['err'],14,ez(wh,.5)); glow(x-6,y-6,172,132,wh+.3,'err',3)
    for z in range(4):
        for dr_,dc in ((0,1),(0,-1),(1,0),(-1,0)): pulse([(110+(bad[1]+dc)*195+80,215+(bad[0]+dr_)*160+60),(110+bad[1]*195+80,215+bad[0]*160+60)],ne+z*1.6,ne+1.2+z*1.6,TX['err'],13)
    glow(110+bad[1]*195-10,215+bad[0]*160-10,180,140,gi,'err',2)
    X=1340
    if G_()<b[2]-.1:
        label(X,265,'each box: a card',.2,'calc',42,'l',480); label(X,360,'one card hangs',ha,'err',46,'l',480); label(X,440,'the others wait',ne,'yellow',46,'l',480); label(X,540,'each waiting card',wr,INK,42,'l',480); label(X,600,'writes a note',wr,INK,42,'l',480); label(X,720,'no note: found',gi,'err',46,'l',480)
    else:
        for i,s in enumerate(('its copy','its layers','its part of them')): bx(X,260+i*130,480,105,s,'yellow',42,None,mp+.1+i*.35)
        label(X,730,'depends on it',wh,'err',46,'l'); label(X,820,'machine taken out',ou+.4,'out',46,'l')
# ---------------------------------------------------------------- results
def s27(b):
    D=[(3072,48.7,59.1),(6144,47.8,57.3),(8192,43.3,54.9),(12288,41.2,55.2)]; F=['1.21×','1.19×','1.26×','1.34×']; l=cue(0,'MegaScale was'); a=cue(1,'With fewer'); d=cue(1,'Both systems'); r=cue(1,'the batch stays'); y0=800; c0=cue(0,'On 12,288')
    with al(ez(.1)): line([(110,y0),(1810,y0)],LINE,4)
    for k,(n,c,t) in enumerate((('Megatron-LM',MG,.3),('MegaScale',MS,l))):
        with al(ez(t)): box(520+k*520,195,40,40,P[c][1],None,0,6)
        label(580+k*520,231,n,t,c,44,'l')
    for i,(n,u,v) in enumerate(D):
        x=130+i*430; t=.4 if i==3 else a+i*.6; t0=.5+i*.7; label(x+165,856,f'{n:,} cards',t0,INK,42)
        for j,(z,c) in enumerate(((u,MG),(v,MS))):
            q=t0+.3 if j==0 else (l+.2 if i==3 else t+.3); H=470*z/62*ez(q,.8)
            with al(ez(q)): box(x+j*170,y0-H,155,H,P[c][1],None,0,8)
            label(x+j*170+78,y0-470*z/62-14,f'{z:.0f}%',q+.5,c,42)
        label(x+248,y0-60,F[i],(l+1.2) if i==3 else t+1,BG,46)
    glow(1405,275,350,535,c0,'gray',2); glow(1405,275,350,535,l+1.6,MS,2)
    for i in range(4): glow(125+i*430,285+0,335,520,d+.4+i*.3,'gray',1); glow(125+i*430,285,335,520,r+i*.3,'yellow',1); pulse([(130+i*430+78,790),(130+i*430+78,440)],r+1.4+i*.4,r+2.8+i*.4,TX['yellow'],13)
    note('MFU for 175 billion weights. In the bars: how much faster MegaScale was.')
def s28(b):
    D=[('at the start',47.7,.1),('changed layers',53.3,cue(0,'The parallel')),('hidden messages',59.5,cue(0,'Then the hidden')),('faster operations',62.3,cue(1,'Faster basic')),('larger batches',65.3,cue(1,'larger batches'))]; to=cue(1,'Together')
    for i,(n,v,t) in enumerate(D):
        y=205+i*134; u=1000/68; p=D[i-1][1] if i else 0; t=max(.1,t); label(590,y+68,('+ ' if i else '')+n,t,INK,44,'r',500)
        with al(ez(t+.1)): box(620,y+10,(p*u if i else v*u*ez(t,.8)),90,P[MG][1],None,0,6)
        if i:
            with al(ez(t+.3)): box(620+p*u,y+10,(v-p)*u*ez(t+.3,.9),90,P[MS][1],None,0,6)
        label(640+v*u,y+72,f'{v}%',t+.9,MS if i else MG,48,'l')
    glow(620+53.3*1000/68-8,205+2*134,6.2*1000/68+16,110,cue(0,"That's the largest"),'yellow',2)
    for i in (0,4): glow(600,200+i*134,1200,120,to+.4,MS,2)
    note('MFU for 175 billion weights on 256 cards. Row 4 also includes small fixes.')
def s29(b):
    import random; r=random.Random(7); cuts=sorted(r.random() for _ in range(38)); cols=['#F5907C','#8CC8E8','#A5D696','#EBD67A','#C9B2F0']; x0,x1=130,1790
    f=lambda u:290+230*(1-math.exp(-u*4)); re=cue(0,'The training had'); wk=cue(0,'several weeks')
    label(130,240,'error of the model: lower is better',.1,INK,44,'l')
    with al(ez(.1)): line([(x0,270),(x0,560),(x1,560)],LINE,4)
    now=lin(.3,cue(0,'kept going')+.6); e=[0]+cuts+[1]; kit.G.log.append(round(now,2))
    for i,(a,c) in enumerate(zip(e,e[1:])):
        c=min(c,now)
        if c>a: line([(lerp(x0,x1,a+(c-a)*k/6),f(a+(c-a)*k/6)) for k in range(7)],cols[i%5],9)
    label(1790,610,'several weeks',wk,'gray',42,'r'); label(1100,390,'new color: a restart',re,INK,46,'l')
    for i,(n,s,c,t) in enumerate((('over 90%','fixed automatically','out',cue(1,'Over 90')),('under 10 min','to find a problem','yellow',cue(1,'On average'))+(),('within 15 min','back where it was','in',cue(1,'After 15')))):
        with al(ez(t)): box(90+i*590,670,560,205,P[c][0],P[c][1],4,16); text(370+i*590,765,n,62,INK,1,an='c'); text(370+i*590,835,s,44,TX[c],1,an='c')
        glow(80+i*590,660,580,225,t+.7,c,1)
    note('A drawing of Figure 11 with fewer restarts than the real run.')
def s30(b):
    x0,x1,y0,y1=150,960,800,270; g,ca,dr=cue(0,'became slower'),cue(0,'although each'),cue(0,'The cards had'); irr,f,st=cue(1,'For example'),cue(1,'After the authors'),cue(1,'the speed stayed')
    label(150,235,'speed',.1,INK,44,'l'); label(555,865,'training time',.3,'gray',42)
    with al(ez(.1)): line([(x0,y1),(x0,y0),(x1,y0)],LINE,4)
    w=lambda j:8*math.sin(j*1.7)+5*math.sin(j*.6)
    curve([(lerp(x0,x1,j/60),340+(j/60)**1.2*300+w(j)) for j in range(61)],TX['err'],.4,g+2,8); curve([(lerp(x0,x1,j/60),325+w(j+3)*.7) for j in range(61)],TX['out'],f+.4,2,8)
    label(700,690,'before the fix',g+1.4,'err',44); label(560,290,'after the fix',f+1.4,'out',44); fix=ez(f,1)
    for i in range(4):
        y=290+i*120; label(1115,y+56,'card',ca+i*.1,INK,40,'r'); x=1140
        for k in range(3):
            with al(ez(ca+.2+k*.4+i*.1)): box(x,y,130,84,P['calc'][1],None,0,8)
            x+=140
            if (i,k) in ((0,0),(2,0),(2,1),(3,1)):
                with al(ez(irr+.3+k*.6)*(1-fix)): box(x,y,62,84,P['err'][1],None,0,8)
                x+=72*ez(dr,1)*(1-fix)
    for s,t,c,e in (('calculations: same as ever',ca+.4,'calc',dr),('out of step',dr+.2,'yellow',irr),('garbage collection',irr+.2,'err',f),('in step again',f+.6,'out',1e9)):
        if t-.3<=G_()<e: label(1400,810,s,t,c,46,w=700)
    glow(1125,275,600,474,dr+.8,'yellow',2); note('Drawings of the effect, not measured curves.')
def s31(b):
    p,g=cue(0,'is private'),cue(0,'but not how'); o,n=cue(1,'one kind'),cue(1,'Clusters with')
    with al(ez(.1)): box(90,215,850,680,NEU,LINE,3,16)
    for i in range(4):
        with al(ez(.2+i*.1)): layer(210,260+i*95,610,82,7)
    with al(ez(p)): box(420,370,190,150,P['yellow'][0],P['yellow'][1],6,14); line([(455,370),(455,320),(485,290),(545,290),(575,320),(575,370)],P['yellow'][1],12); dot(515,435,18,P['yellow'][1]); line([(515,435),(515,480)],P['yellow'][1],10)
    label(515,725,'a private model',p+.3,'yellow',50); label(515,815,'quality of its answers: not shown',g+.2,INK,42,w=800)
    if G_()>b[1]-.1:
        with al(ez(b[1]-.1)): box(980,215,850,680,NEU,LINE,3,16)
        field(1040,250,18,5,30,10,b[1],lambda i:P['calc'][1]); label(1405,520,'tested: Ampere cards',o+.2,'calc',48)
        with al(ez(n)):
            k=int(max(0,min(90,(G_()-n)*28))); kit.G.log.append(k)
            for i in range(90): box(1040+(i%18)*40,590+(i//18)*40,30,30,P['out'][1] if i<k*.6 else None,P['out'][1],2,4)
        label(1405,850,'being built: Hopper cards',n+.4,'out',48)
def s32(b):
    se,al_=cue(0,'sends messages'),cue(0,'in all three'); wa,re,go,th=cue(1,'watches'),cue(1,'replaces'),cue(1,'goes on'),cue(1,"That's how")
    spread(110,200,1000,400,.05,-9,-9,1,{'in':se,'pipe':al_,'copy':al_+.6} if G_()>al_ else {'in':se})
    lane(680,'calculates','calc',.2); lane(790,'sends','yellow',.3)
    for i in range(6): seg(400+i*238,680,238,'calculate','calc',se-.6+i*.3); i<5 and seg(470+i*238,790,190,'send','yellow',se+.1+i*.3)
    bx(1180,200,640,85,'send while calculating','yellow',42,None,se); bx(1180,305,640,85,'watch every machine','in',42,None,wa); bx(1180,410,640,85,'replace a faulty one','err',42,None,re); bx(1180,515,640,85,'go on from the checkpoint','out',42,None,go)
    for z in range(2): pulse([(400,722),(1820,722)],th+.2+z*2,th+2.2+z*2,TX['out'],15)
MOVE={}
moves(globals(),MOVE)
