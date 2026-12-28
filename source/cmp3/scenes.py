import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('green','#24380F','#76A92B','#B5DD74'); color('purple','#33284F','#8A6BD1','#C8B5F5'); color('blue','#17304F','#3F86C9','#93C6F5')   # green Nemotron, purple Qwen4, blue Muse Glimmer, red the train time, yellow looks back
CH=['The problem','Nemotron','Qwen4','Muse Glimmer','Side by side','Training','Summary']
kit.SEC={0:'#DDE1E8',1:TX['green'],2:TX['purple'],3:TX['blue'],4:TX['yellow'],5:TX['orange'],6:'#DDE1E8'}; kit.FIGPRE='Source: '
META={'s00':(-1,'','Title'),'s01':(0,'The problem','Looking back gets expensive'),'s02':(0,'The problem','One basic idea'),'s03':(1,'Nemotron 3 Nano','A running summary'),'s04':(2,'Qwen4-35B-A3B','Rewrite, then look things up'),'s05':(3,'Muse Glimmer 30B','A short window'),'s06':(4,'Side by side','When does the train leave?'),'s07':(4,'Side by side','What each memory costs'),'s08':(4,'Side by side','How much of the model works'),'s09':(5,'Training','How they learned'),'s10':(6,'Summary','In short')}
FIG={'s03':'arXiv 2512.20848, Figure 2','s04':'Qwen model card','s05':'arXiv 2610.24628, Section 2.1','s09':'the reports and the model card'}
G_=lambda:kit.G.T
def on(b,i): return G_()>b[i]-.05
N3=(('Nemotron','green'),('Qwen4','purple'),('Muse Glimmer','blue'))
NT=20; TW=85; TX0=110
def ask(t,x,y,w,h,c='yellow',d=2.2):
    "the leading question: a frame is drawn around the part it is about"
    line([(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y)],TX[c],7,ez(t,d))
def cx(i): return TX0+i*TW+38
def strip(y=265,t=-9,h=84,lit={},t2=-9,every=.05,names=True,tq=-9,tt=-9):
    "the conversation: one tile for each part. Tile 1 is the train time, the last one is the question"
    for i in range(NT):
        c='red' if i==1 else 'gray'; tt_=t+i*every
        with al(ez(tt_,.3)): box(TX0+i*TW,y,76,h,P[c][1] if i==1 else P[c][0],P[c][1],3,8)
        if i in lit:
            with al(ez(t2,.4)): box(TX0+i*TW,y,76,h,P[lit[i]][1],None,0,8)
    if names: label(cx(0)-38,y-28,'“My train leaves at 6:15.”',tt,'red',36,'l'); label(cx(NT-1)+38,y-28,'“When does my train leave?”',tq,INK,36,'r')
def rowl(y,n,c,lit,t,u,h=100,t_all=1.4,x0=110,W=1700,tx=None):
    "n layers in a row; those in lit look back"
    w=W/n; k=0
    for i in range(n):
        a=i in lit
        with al(ez((u if a else t)+i*t_all/n,.3)): box(x0+i*w,y,w-6,h,P['yellow' if a else c][1 if a else 0],P['yellow' if a else c][1],3,5)
    return lambda i:x0+i*w+(w-6)/2
def s00(b):
    title_slide(b[0],['Three ways to','remember a long','conversation'],['Nemotron, Qwen4 and Muse Glimmer compared'],'NVIDIA, Alibaba, Meta','December 2025 to December 2026',[('Paper','arxiv.org/abs/2512.20848   ·   arxiv.org/abs/2610.24628'),('Model','huggingface.co/Qwen/Qwen4-35B-A3B')])
    for i,((s,c),d) in enumerate(zip(N3,('a summary','a memory it can rewrite','a short window'))): bx(1370,240+i*150,430,130,s,c,42,d,-9)
def s01(b):
    strip(t=.1,tt=cue(0,'when your train'),tq=cue(0,'you ask'),every=.2)
    if not on(b,1):
        l=cue(0,'has to look back'); path([(cx(NT-1),365),(cx(NT-1),470),(cx(1),470),(cx(1),362)],l,TX['yellow'],8); label(960,530,'look back',l+.4,'yellow',52); label(960,640,'two hours of conversation',cue(0,'Two hours'),'gray',44); return
    n,k=cue(1,'each layer'),cue(1,'and looks back'); st=cue(1,'A language model') if on(b,1) else 0
    f=.5+.5*ez(b[2]+.2,3.5) if on(b,2) else .5
    for r in range(4):
        y=450+r*82; line([(TX0,y+32),(1800,y+32)],MUT,4,ez(cue(1,'works in many')+r*.6,.8)*(1-ez(n+r*.4,.6)))
        with al(1-ez(n-.2,.3)): label(960,430,'layers',cue(1,'called layers'),INK,42)
        for i in range(NT):
            with al(ez(n+r*.4+i*.05,.3)): box(TX0+i*TW+4,y,68,64,P['orange'][0],P['orange'][1],3,6)
    for i in range(NT-1): line([(cx(NT-1),440),(cx(i),356)],TX['yellow'],3,ez(k+i*.05,.5))
    label(110,835,'notes on every word, in every layer',n+.6,'orange',42,'l')
    if on(b,2):
        label(1080,835,'memory',b[2]+.1,INK,42,'r')
        with al(ez(b[2]+.1)): box(1110,795,700,56,NEU,MUT,3,8)
        q=.3+.7*ez(cue(2,'the more notes'),3); box(1114,799,692*q*ez(b[2]+.2),48,mix(P['orange'][1],RD,ez(cue(2,'they fill'),1)),None,0,6)
        label(1460,888,'longer talk, more notes',cue(2,'the more notes'),'orange',36)
    if on(b,2): ask(cue(2,"A model can"),95,435,1730,350,d=2.2)
    note('A sketch.')
def s02(b):
    strip(); f=rowl(530,12,'gray',(3,7,11),cue(0,'Most of their'),b[1]+.2 if on(b,1) else 99,130)
    label(110,720,'most layers: a cheap way to remember',cue(0,'Most of their')+.6,'gray',46,'l')
    if on(b,1):
        for j,i in enumerate((3,7,11)): path([(f(i),522),(f(i),440+j*14),(cx(1)+j*14-14,440+j*14),(cx(1)+j*14-14,360)],cue(1,'look back')+j*.3,TX['yellow'],5)
        label(110,800,'a few layers: look back',b[1]+.5,'yellow',46,'l')
    if on(b,1): ask(cue(1,"So what's"),95,665,960,80,d=2); pulse([(110,860),(1810,860)],cue(1,"That's where"),b[1]+20 if False else cue(1,"That's where")+2.4,TX['gray'],14)
    note('A sketch. Each box in the lower row is one layer.')
A3=(3,7,11,15,19,24)
def s03(b):
    strip()
    if not on(b,1):
        s=cue(0,'keeps a running'); u=cue(0,'Every new word'); notebook(800,480,300,340,s,'green',5); label(755,640,'summary',s+.2,'green',50,'r'); label(1140,640,'always the same size',cue(0,'but it never'),'green',46,'l')
        for i in range(8): pulse([(cx(2+i*2),355),(950,480)],u+i*.4-.5,u+i*.4+.5,TX['green'],13)
        note('A sketch of the summary.'); return
    m=b[1]+.1; f=rowl(420,29,'green',A3,m,b[2]+.1 if on(b,2) else 99,120)
    label(110,600,'23 layers with a running summary',m+.5,'green',44,'l')
    if not on(b,2):
        d=cue(1,'But in a short'); notebook(110,650,190,215,d-.6,'green'); arrow((330,755),(440,755),d+.5,INK,7); bx(460,700,520,110,'train: sometime after 6','green',42,None,d+.7); label(1020,770,'the exact time is lost',cue(1,'like the exact'),'red',46,'l')
        note('Layers in the order of Figure 2. The 23 layers with experts are not shown. The summary text is an example.')
    else:
        l=cue(2,'They can still')
        path([(f(24),412),(f(24),385),(cx(1),385),(cx(1),358)],l,TX['yellow'],7); label(110,700,'6 layers with attention: look up the exact words',b[2]+.6,'yellow',46,'l'); bx(110,750,520,110,'train: 6:15','yellow',50,None,l+.9)
        ask(cue(2,'But what'),98,738,544,134,d=2.4); note('Layers in the order of Figure 2. The 23 layers with experts are not shown.')
def s04(b):
    strip()
    if not on(b,1):
        q,r=cue(0,'uses a memory'),cue(0,'replace the old'); bx(110,480,470,140,'seat: window','gray',50,None,.4); arrow((600,550),(720,550),cue(0,'and later')); bx(740,480,470,140,'seat: aisle','purple',50,None,cue(0,'and later')+.2)
        with al(ez(q)): box(560,680,800,190,NEU,P['purple'][1],4,16); text(1390,760,'memory of',40,TX['purple'],1); text(1390,810,'fixed size',40,TX['purple'],1)
        with al(ez(q+.4)*(1-ez(r+.6,.3))): bx(600,715,720,120,'seat: window','gray',50)
        if G_()<r+.9: strike(600,715,720,120,r)
        bx(600,715,720,120,'seat: aisle','purple',50,None,r+1); note('An example. How a Gated DeltaNet works is general background, the card only names it.'); return
    if not on(b,2):
        t,f,h=b[1]+.1,cue(1,'The fourth one'),cue(1,'A small helper')
        for i in range(4): bx(110+i*432,500,405,150,'Gated DeltaNet' if i<3 else 'sparse attention','purple' if i<3 else 'yellow',46,None,(t+i*.35) if i<3 else f)
        label(960,720,'rewrites its memory',t+1.4,'purple',44) if G_()<f else None
        bx(1406,735,405,110,'helper','yellow',46,None,h); arrow((1608,728),(1608,660),h+.3,TX['yellow'],6)
        for j,i in enumerate((1,6,7,12,16)): path([(1608,492),(1608,400+j*12),(cx(i),400+j*12),(cx(i),358)],h+.6+j*.35,TX['yellow'],4)
        strip(lit={i:'yellow' for i in (6,7,12,16)},t2=h+1.6,names=False)
        label(1380,805,'picks the parts worth reading',cue(1,'picks the parts'),'yellow',44,'r')
        note('The helper picks at most 2,048 tokens, small pieces of words. Which parts it picks here is an example.'); return
    rowl(500,40,'purple',tuple(range(3,40,4)),b[2]+.1,b[2]+.2,130,1.8)
    label(110,710,'30 layers',b[2]+.5,'purple',46,'l'); label(1810,710,'10 layers',b[2]+1,'yellow',46,'r'); label(960,820,'ten times the group of four',cue(2,'repeated ten'),INK,48); ask(cue(2,"It can also"),98,488,1722,154,d=2.2)
def s05(b):
    w=cue(0,'uses a short'); strip()
    q=ez(w+.4,3.5); x=lerp(TX0,TX0+(NT-4)*TW,q)
    with al(ez(w)): box(x-10,250,4*TW+10,114,None,TX['blue'],8,12)
    for i in range(NT):
        if i<NT-4:
            with al(.72*ez(cue(0,'Everything older')+i*.03)): box(TX0+i*TW-3,262,83,90,BG,None,0,0)
    f=rowl(500,52,'blue',tuple(range(3,52,4)),cue(0,'Most of its'),cue(1,'So every fourth') if on(b,1) else 99,130,2)
    label(110,710,'39 layers with a short window',cue(0,'Most of its')+.6,'blue',46,'l')
    if not on(b,1): label(110,430,'out of view',cue(0,'Everything older'),'gray',44,'l'); label(1810,430,'the last 2,048 tokens',cue(0,'only see'),'blue',44,'r')
    else:
        u=cue(1,'So every fourth'); r=cue(1,'looks at the whole')
        with al(ez(r)): strip(names=False); box(TX0-14,255,NT*TW+20,104,None,TX['yellow'],8,12)
        for i in (3,27,51): line([(f(i),494),(f(i),378)],TX['yellow'],6,ez(r+.2),True)
        label(110,430,'out of view',-9,'gray',44,'l') if G_()<u else None
        label(110,790,'13 layers look at the whole text',u+.6,'yellow',46,'l')
    if on(b,1): ask(cue(1,"Now let's"),cx(1)-46,254,92,106,'red',2.6)
    note('Tokens are small pieces of words. The strip is a sketch.')
def s06(b):
    T=[b[0]+.2,b[1]+.1,b[2]+.1]
    for r,(s,c) in enumerate(N3):
        y=225+r*225
        if not on(b,r): continue
        label(90,y+60,s,T[r],c,44,'l',290)
        for i in range(14):
            k='red' if i==1 else 'gray'; X=400+i*82
            with al(ez(T[r]+.1+i*.04)): box(X,y,73,90,P[k][1] if i==1 else P[k][0],P[k][1],3,8)
            if (r==1 and i in (5,9)) or (r==2 and i>10):
                with al(ez(T[r]+1)): box(X,y,73,90,P['purple' if r==1 else 'blue'][1],None,0,8)
        bx(1580,y,250,90,('summary','helper','window')[r],c,42,None,T[r]+.7)
        u=(cue(0,'and a few'),cue(1,'fetch the parts'),cue(2,'But every fourth'))[r]
        path([(1560,y+125),(518,y+125),(518,y+98)],u,TX['yellow'],7); label(1030,y+172,('a few layers look up the exact words','it fetches the parts that look useful','every fourth layer reads everything')[r],u+.4,'yellow',38)
    if on(b,2): ask(cue(2,'So all three'),75,205,1770,694,d=3.4)
    note('A sketch. Red: your train time. Colored: what else is read.')
def s07(b):
    label(520,230,'good',.1,'green',44,'l'); label(1190,230,'the price',.3,'red',44,'l')
    R=(('Nemotron','green','a small summary',cue(0,'A summary'),'details can get lost',cue(0,'but details')),('Qwen4','purple','reads only a little',cue(0,'A helper'),'has to pick the right parts',cue(0,'but it has')),('Muse Glimmer','blue','a simple window',b[1]+.1 if on(b,1) else 99,'some layers still note everything',cue(1,'But the layers')))
    for i,(n,c,g,t,p,u) in enumerate(R):
        y=265+i*205
        if t>90: continue
        label(90,y+95,n,t-.1,c,46,'l',400); bx(520,y,630,165,g,c,48,None,t); bx(1190,y,640,165,p,'red',46,None,u)
    if on(b,1): ask(cue(1,"And memory"),1175,185,670,690,'red',3)
    note('This follows from the three designs. It’s not a measured comparison.')
def s08(b):
    t,u=cue(0,'use only a few'),cue(0,'So only about')
    for r,(s,c) in enumerate(N3):
        if r==2 and not on(b,1): continue
        T0=(.1,cue(0,'and Qwen 4'),b[1]+.1)[r]; y=235+r*215; label(90,y+90,s,T0,c,46,'l',390); R=random.Random(r); lit=set(R.sample(range(60),6)) if r<2 else set(range(60)); q=t+r*.4 if r<2 else cue(1,'so all of it')
        for i in range(60):
            with al(ez(T0+.2+i*.008)): box(500+(i%20)*48,y+(i//20)*52,42,46,P[c][0],P[c][1],2,5)
            if i in lit:
                with al(ez(q+(i%20)*.04)): box(500+(i%20)*48,y+(i//20)*52,42,46,TX[c],None,0,5)
        label(1500,y+75,('about a tenth','about a tenth','all of it')[r],u+r*.4 if r<2 else q+.6,c,46,'l',330); label(1500,y+122,('3.2 of 31.6 billion','3 of 35 billion','30 billion')[r],u+.6+r*.4 if r<2 else q+1,INK,32,'l',330)
    if on(b,1): ask(cue(1,'Its team'),485,650,1330,180,'blue',2.8); ask(cue(1,'And how did'),75,215,1770,640,d=2.4)
    note('The squares are a sketch: together they stand for the whole model. The numbers below are its parameters, the values it has learned.')
def s09(b):
    R=[(N3[0],(('read text',cue(0,'Nemotron read')),('worked examples',cue(0,'Then it learned')),('rewards',cue(0,'and after that')))),(N3[2],(('copy a larger model',cue(1,'Glimmer learned')),('practice with tools',cue(1,'It also practiced')))),(N3[1],(('no details in the model card',cue(2,'the model card')),))]
    for r,((s,c),L) in enumerate(R):
        if not on(b,r): continue
        y=235+r*215; label(90,y+90,s,(b+[99])[r]+.1,c,46,'l',330)
        if r==2: bx(440,y,1390,150,L[0][0],'gray',46,None,L[0][1]); continue
        w=(430,0,0)[0] if r==0 else 665
        for i,(a,t) in enumerate(L): bx(440+i*(w+(50 if r==0 else 60)),y,w,150,a,c,46,None,t); r==1 and i==0 and ask(cue(1,'It copied how'),440,y,w,150,'blue',2.8); i and arrow((440+i*(w+(50 if r==0 else 60))-44,y+75),(440+i*(w+(50 if r==0 else 60))-8,y+75),t,INK,6)
    if on(b,2): ask(cue(2,'So what should'),75,215,1770,615,d=2.6)
    note('Nemotron: 25 trillion tokens of text, more than 18 million examples. Qwen4: the card names pre-training and post-training.')
def s10(b):
    strip()
    for i,((s,c),d,w) in enumerate(zip(N3,('running summary','rewritable memory','short window'),('A running','a memory that','and a short'))): bx(110+i*575,440,550,190,s,c,52,d,cue(0,w))
    if on(b,1):
        u=b[1]+.2; label(960,730,'all three: a few layers that can look far back',u,'yellow',50); path([(960,765),(960,800),(60,800),(60,410),(cx(1),410),(cx(1),360)],cue(1,"That's how"),TX['yellow'],7)
