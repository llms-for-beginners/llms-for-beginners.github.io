from more import *
import kit
T_=lambda:kit.G.T
# green = real notes, orange = used later, red = never used, gray = gaps; request A = yellow, request B = blue
CH=['1 The notes','3 The waste','4.1 Blocks','4.4 Sharing','4.5 Full','6 Results','7 Costs','In short']
kit.SEC={0:TX['yellow'],1:TX['red'],2:TX['yellow'],3:TX['green'],4:TX['orange'],5:BL,6:TX['purple'],7:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','A model keeps notes'),'s02':(0,'Section 1','Where the notes go'),'s03':(1,'Section 3','Room, just in case'),'s04':(1,'Section 3.1','The same in memory'),'s05':(1,'Section 3.1','How much was wasted?'),
's06':(2,'Section 4','Small tables instead'),'s07':(2,'Sections 4.1 to 4.3','Cut the memory into blocks'),'s08':(2,'Section 4.3','Two requests, one memory'),'s09':(2,'Section 4.3','How much is wasted now?'),'s10':(3,'Section 4.4','Two answers, one question'),'s11':(3,'Sections 4.4 and 6.4','The same beginning'),
's12':(4,'Section 4.5','When the memory is full'),'s13':(5,'Section 6.2','More requests at once'),'s14':(6,'Section 7.1','One step gets slower'),'s15':(6,'Section 7.2','How large is a block?'),'s16':(5,'Section 6.2','When it helps less'),'s17':(7,'In short','What to remember')}
FIG={'s01':'Also Sections 2 and 3','s02':'Paper: Figure 1, left','s04':'Paper: Figure 3','s05':'Paper: Figure 2','s07':'Paper: Figure 6','s08':'Paper: Figure 7','s09':'Paper: Figure 2','s10':'Paper: Figure 8','s11':'Drawn from Figures 10 and 16','s13':'Drawn from Figure 13','s14':'Drawn from Figure 18'}
kit.FIGPRE=''
def glow(x,y,w,h,t,d=1.6,c=INK):
    "an outline that appears for a moment around the part that is being talked about"
    with al(ez(t,.4)*(1-ez(t+d,.4))): box(x,y,w,h,None,c,6,14)
def s00(b): title_slide(b[0],'vLLM',['Efficient Memory Management for Large Language','Model Serving with PagedAttention'],'Woosuk Kwon, Zhuohan Li, Siyuan Zhuang, Ying Sheng, Lianmin Zheng, et al.','UC Berkeley, Stanford University, UC San Diego · September 2023',[('Paper','arxiv.org/abs/2309.06180'),('Code','github.com/vllm-project/vllm')])
W7=['Four','score','and','seven','years','ago','our']
def cell(x,y,w,h,s,c,t,sz=34):
    if s is None: 
        with al(ez(t)): box(x,y,w-6,h,NEU,LINE,2,8)
    else:
        with al(ez(t)): box(x,y,w-6,h,P[c][0],P[c][1],3,10); z=fit(s,w-24,sz); text(x+w/2-3,y+h/2+z*.36,s,z,INK,1,an='c')
def s01(b):
    X=lambda i:200+i*217; n=cue(0,'To write'); k=cue(1,'keeps notes'); g=cue(1,'with each new')
    for i,w in enumerate(W7): label(X(i),290,w,.2+i*(n-.4)/7,INK,46,w=210)
    with al(ez(n)): box(X(7)-90,238,180,74,P['yellow'][0],P['yellow'][1],3,12)
    label(X(7),291,'?',n,'yellow',46) if T_()<g else label(X(7),291,'fathers',g,'yellow',44)
    l=cue(0,'it looks back')
    for i in range(7): path([(X(7),322),(X(7),375+0*i),(X(i),375),(X(i),318)],l+i*.15,YL,4)
    for i in range(8): page(X(i)-72,430,144,170,k+i*.2 if i<7 else g+1,'yellow',4,i)
    with al(ez(cue(1,'KV cache'))): line([(128,625),(128,650),(1792,650),(1792,625)],YL,5)
    label(960,722,'notes on every word: the KV cache',cue(1,'KV cache'),'yellow',50)
    label(960,840,'up to 1.6 GB for one long text',b[2]+.4,'orange',54)
    q=cue(2,"All these")
    pulse([(200,600),(1720,600)],q,q+2,TX['yellow'],16)
    note('For the model OPT-13B and 2,048 tokens. Models count tokens, which are words or pieces of words. Here we just say “words”.')
def s02(b):
    x,w=90,1740; m,n,p,q=cue(0,'Most of it'),cue(0,'A smaller'),cue(1,'Everyone'),cue(2,'The more')
    with al(ez(.2)): box(x,275,w,150,None,GY,4,12)
    label(90,250,'memory of the graphics card: 40 GB',.2,INK,40,'l')
    box(x+6,281,(w*.65-6)*ez(m,1),138,GRB,None,0,8); label(x+w*.325,368,'the model, 26 GB',m+.5,INK,46)
    box(x+w*.65+4,281,(w*.30-8)*ez(n,1),138,P['green'][1],None,0,8); 
    with al(ez(n+.5)): text(x+w*.80,368,'the notes',46,BG,1,an='c')
    with al(ez(p-.2)): line([(x+w*.65+4,428),(90,540)],GN,3); line([(x+w*.95-4,428),(1830,540)],GN,3); box(90,540,1740,150,None,GN,4,12)
    cs=['yellow','blue','pink','purple','orange','green','yellow']
    for i,c in enumerate(cs):
        t=p+.3+i*.35 if i<3 else q+(i-3)*.4; X=100+i*247
        with al(ez(t)): box(X,550,236,130,P[c][0],P[c][1],3,8); [box(X+20,575+j*28,[190,150,175][j],13,P[c][1],None,0,4) for j in range(3)]
        person(X+118,800,34,t,c)
    glow(82,532,1756,166,cue(2,'So how well'),1.8,TX['yellow'])
    note('A 13 billion model on one card (NVIDIA A100). A small part, shown black at the right, is for other things. The people are an example.')
def rtable(x,y,k,fill,t,c='yellow',u=84,no=None,lit=0):
    "a table seen from above, k chairs on each side. fill = times at which the chairs get taken"
    with al(ez(t)): box(x,y,k*u,92,'#3A2E22','#8A6A45',4,14)
    for i in range(2*k):
        X=x+u*(i%k+.5); Y=y-34 if i<k else y+126
        with al(ez(t)): dot(X,Y,26,'#6B7482'); dot(X,Y,22,BG)
        if i<len(fill):
            with al(ez(fill[i],.35)): dot(X,Y,28,P[c][1])
    if no: label(x+k*u/2,y+62,no,t,INK,44)
def s03(b):
    f,g=cue(0,'The first guests'),cue(1,'The next guests')
    rtable(150,300,18,[f+i*.2 for i in range(3)],.2,'yellow',86)
    q=cue(0,'more friends'); label(1020,235,'more friends?',q,'yellow',44) if T_()<cue(1,'keeps the longest')-.1 else None
    for i in range(5): pulse([(1830,266),(430+i*86,266)],q+.6+i*.5,q+1.8+i*.5,'#9A8A3A',20)
    with al(ez(cue(1,'keeps the longest'))): box(120,236,1608,222,None,YL,5,22,[18,12])
    label(924,505,'kept free for the first guests',cue(1,'keeps the longest'),'yellow',42)
    rtable(150,600,18,[g+i*.2 for i in range(2)],.2,'blue',86)
    with al(ez(cue(1,'they get a long'))): box(120,536,1608,222,None,BL,5,22,[18,12])
    d=cue(2,"no room")
    q=cue(2,"Computers really"); k=cue(2,'Now most'); glow(420,240,1300,214,k,1.2); glow(330,540,1390,214,k+.9,1.2); glow(1255,790,560,140,q+.9,1.2,TX['red'])
    for i in range(5): person(1310+i*110,850,30,d+i*.12,'red')
    label(1230,862,'no room',d,'red',46,'r')
N_=44; w_=1740/N_
SEG=[(0,9,GN),(9,2,OR),(11,17,RD),(28,3,GY),(31,4,GN),(35,1,OR),(36,5,RD),(41,3,GY)]
def s04(b):
    with al(ez(.2)): [box(90+i*w_,330,w_-4,150,NEU,LINE,1.5,4) for i in range(N_)]
    g,o,r,y=cue(1,'The green'),cue(1,'A bit of'),cue(2,'And if'),cue(3,'There are'); a=cue(0,'each request got')
    label(90,310,'request A',a,'yellow',42,'l'); label(90+31*w_,310,'request B',a+.6,'blue',42,'l')
    for s,l,c in SEG:
        t={GN:g,OR:o,RD:r,GY:y}[c]
        for i in range(l):
            with al(ez(t+.2+i*.06,.3)): box(90+(s+i)*w_,330,w_-4,150,c,None,0,4)
    z=cue(0,'the longest')
    line([(90,500),(90,525),(90+28*w_-4,525),(90+28*w_-4,500)],INK,4,ez(z,.8)); line([(90+31*w_,500),(90+31*w_,525),(90+41*w_-4,525),(90+41*w_-4,500)],INK,4,ez(z+.4,.8))
    label(90+14*w_,580,'room for the longest answer',z,INK,42)
    for i,(s,c,t) in enumerate((('real notes','green',g),('used later','orange',o),('never used','red',r),('gaps','gray',y))): bx(90+i*441,690,417,130,s,c,48,None,t)
    q=cue(1,'but until'); glow(90+9*w_-6,322,2*w_+8,166,q,1.4); glow(90+35*w_-6,322,w_+8,166,q+.6,1.4)
    q=cue(3,'How much space'); [glow(90+a*w_-6,322,l*w_+8,166,q+i*.8,.9) for i,(a,l) in enumerate(((9,22),(35,9)))]
    note('Simplified. In the paper’s figure, request A may use up to 2,048 tokens and request B up to 512.')
C4=(GN,OR,RD,GRB)
D4=[('longest answer',(20.4,13.3,57.3,8.9)),('up to double',(26.8,17.9,13.6,41.6)),('exact length',(38.2,25.2,0,36.6)),('vLLM',(96.3,0,0,3.7))]
def usage(T,tl):
    for i,(l,c) in enumerate((('real notes',GN),('used later',OR),('never used',RD),('gaps',GRB))):
        with al(ez(tl)): box(480+i*330,218,34,34,c,None,0,6)
        label(530+i*330,248,l,tl,INK,36,'l')
    for i,(n,V) in enumerate(D4):
        t=T[i]; y=290+i*150
        if t is None: continue
        label(440,y+72,n,t,'blue' if i==3 else INK,42,'r',w=350); x=480
        for j,(v,c) in enumerate(zip(V,C4)):
            w=v/100*1350*ez(t+.2,1.1)
            if v: box(x,y,max(0,w-5),116,c,None,0,6)
            x+=w
        with al(ez(t+.8)): text(500,y+74,f'{V[0]}%',46,BG,1)
    note('Older system: the authors’ own version of Orca. It saves room for the longest answer, for up to double, or for the exact length. vLLM: its small waste is drawn as one part.')
def s05(b):
    usage([cue(0,'With room'),cue(1,'Saving less'),cue(1,'But even'),None],.2); q=cue(1,'it stays under'); glow(480,582,516,132,q,1.4); glow(476,282,275,132,cue(0,'only about'),1.6)
    q=cue(2,'So it would'); [glow(480+1350*D4[i][1][0]/100-4,282+i*150,1350*(1-D4[i][1][0]/100)+4,132,q+i*.8,1,TX['red']) for i in range(3)]
TB=[(130+c*330,300+r*330) for r in range(2) for c in range(4)]
def s06(b):
    f,a,l,m=cue(1,'The first'),cue(1,'and take another'),cue(1,'the waiter writes'),cue(2,'When more')
    F={6:[f+.3+i*.15 for i in range(4)],0:[a+.3+i*.15 for i in range(3)]+[m+.2],2:[m+1.2]}
    z=cue(0,'This time')
    if T_()<z+.4:
        with until(z+.3): rtable(150,300,18,[-9]*3,.1,'yellow',86)
    for i,(x,y) in enumerate(TB): rtable(x,y,2,F.get(i,[]),z+.4+i*.25,'yellow',105,str(i+1))
    with al(ez(l)): box(1480,250,350,480,'#EDE6D6','#B9A67F',4,10); text(1655,325,'our tables',44,'#3A2E22',1,an='c'); line([(1510,350),(1800,350)],'#B9A67F',4)
    for i,(s,t) in enumerate((('7',l+.4),('1',l+.8),('3',m+1.4))):
        with al(ez(t)): text(1655,425+i*90,s,64,'#7A5A00',1,an='c')
    q=cue(2,"And memory"); glow(790,240,210,215,q-1.4,1.2,TX['orange']); glow(1470,240,370,500,q+.3,1.6)
    label(735,890,'only the last table has empty chairs',cue(2,'Only a few'),'orange',46)
MX,MY,CW,RH=1130,246,165,82
def mem(t,every=.18):
    for r in range(8):
        label(MX-22,MY+r*RH+52,str(r),t+r*every,'gray',36,'r')
        for j in range(4): cell(MX+j*CW,MY+r*RH,CW,RH-8,None,'gray',t+r*every)
def put(r,ws,c,t,t1=None):
    for j,s in enumerate(ws):
        if s: cell(MX+j*CW,MY+r*RH,CW,RH-8,s,c,(t if not isinstance(t,list) else t[j])+(0 if isinstance(t,list) else j*.1))
def logic(x,y,ws,c,t):
    for j in range(4):
        s=ws[j] if j<len(ws) else None; q=t[j] if isinstance(t,list) else t+j*.1
        cell(x+j*132,y,132,74,None,c,min(t) if isinstance(t,list) else t)
        if s: cell(x+j*132,y,132,74,s,c,q,27)
def s07(b):
    mem(.3,.3); r,l,f,n=cue(1,'This request'),cue(1,'A short list'),cue(2,'The next word'),cue(2,'needs a new')
    glow(MX-8,MY+3*RH-6,4*CW+10,RH+4,cue(0,'Each block'),1.8,TX['yellow'])
    label(354,232,'the request',r,'yellow',40)
    logic(90,260,W7[:4],'yellow',r+.1); logic(90,345,['years','ago','our','fathers'],'yellow',[r+.6,r+.7,r+.8,f+.4])
    put(7,W7[:4],'yellow',r+1.2); put(1,['years','ago','our','fathers'],'yellow',[r+2,r+2.1,r+2.2,f+.6])
    logic(90,430,['brought',None,None,None],'orange',[n,99,99,99]) if T_()>n-.1 else None
    put(3,['brought'],'orange',n+.6)
    x=760
    label(x+90,232,'block table',cue(1,'the block table'),INK,40)
    for i,(s,t,y1) in enumerate((('7',l+.2,7),('1',l+.6,1),('3',n+.5,3))):
        y=260+i*85; bx(x,y,180,74,s,'orange' if i==2 else 'yellow',44,None,t); ye=MY+y1*RH+37; xm=1040-i*36+ (0 if i!=0 else 0)
        path([(x+186,y+37),(xm-20 if i else 972,y+37),(xm-20 if i else 972,ye),(MX-72,ye)],t+.3,OR if i==2 else YL,4)
    z=cue(3,'the only waste')
    with al(ez(z)): box(MX+CW-6,MY+3*RH-5,3*CW+4,RH+2,None,OR,5,10,[14,10]); box(90+132-6,430-5,3*132+4,84,None,OR,5,10,[14,10])
    label(90,590,'the only empty places',z,'orange',42,'l')
    p=cue(3,'Operating systems'); label(90,700,'a block is like a page',p,'purple',44,'l'); label(90,755,'in an operating system',p+.5,'purple',44,'l'); label(90,850,'PagedAttention',cue(3,"That's where"),'yellow',54,'l'); q=b[4]-.6; [person(660+i*110,820,34,q+i*.3,c) for i,c in enumerate(('yellow','blue','pink'))]
    glow(MX-8,MY+7*RH-6,4*CW+10,RH+4,cue(3,'pieces of'),1.6,TX['purple'])
    note('Four words in each block, as in the paper’s figure.')
A1={7:W7[:4],1:['years','ago','our','fathers'],3:['brought']}; B1={5:['It','was','the','best'],2:['of','times']}
def s08(b):
    mem(-9); d=cue(1,'its blocks are free'); e=cue(0,'Each request takes'); v=cue(1,'any other')
    q=1-ez(d,.8)
    with al(q):
        for k,W in A1.items(): put(k,W,'yellow',-9)
    put(5,B1[5],'blue',e+.3); put(2,B1[2],'blue',e+1.5)
    put(7,['How','do','fish','sleep?'],'pink',v)
    with al(1-.75*ez(d)): bx(110,300,560,110,'request A','yellow',50,None,-9 if T_()>1 else .1)
    bx(110,470,560,110,'request B','blue',50,None,e)
    bx(110,640,560,110,'request C','pink',50,None,v-.4)
    label(700,372,'finished',cue(1,'When a request'),'green',44,'l')
    glow(MX+2*CW-6,MY+2*RH-6,2*CW+6,RH+4,cue(1,'So how much'),1.8,TX['orange'])
    note('Requests A and B as in the paper’s figure. Request C is added here as an example.')
def s09(b):
    usage([.1,.3,.5,cue(0,'And with')],.1); q=cue(0,'holds real'); glow(476,732,1310,132,q,1.6,TX['green']); q=cue(1,'Maybe two')-.6
    pulse([(1000,700),(1000,790)],q-1.8,q-.3,TX['blue'],0); [pulse([(p,600),(1130,798)],q+i*.7,q+2.2+i*.5,TX[c],24) for i,(p,c) in enumerate(((900,'blue'),(1360,'pink')))]; glow(1040,740,180,116,q+1.8,1.6,TX['yellow']); glow(476,732,1310,132,cue(1,'Can you'),1.2,INK)
def phys(y,ws,n,t,c='yellow'):
    label(610,y+58,n,t,'gray',38,'r')
    for j in range(4): cell(640+j*165,y,165,88,None,c,t)
    for j,s in enumerate(ws):
        if s: cell(640+j*165,y,165,88,s,c,t+j*.08,36)
def count(y,n,t):
    with al(ez(t)): dot(1370,y+44,42,P['purple'][1]); dot(1370,y+44,37,P['purple'][0]); 
    label(1370,y+62,n,t,'purple',50)
def s10(b):
    a,s,k,w,o=cue(0,'The question is'),cue(1,'So both'),cue(1,'A counter'),cue(2,'answer one wants'),cue(2,'So it first'); dn=cue(3,'The counter goes')
    bx(90,230,330,110,'answer 1','blue',46,None,.3); bx(1500,230,330,110,'answer 2','pink',46,None,.8)
    phys(420,W7[:4],'block 7',a); phys(560,W7[4:],'block 1',a+.5)
    label(960,370,'the question',a,'yellow',44)
    line([(200,345),(200,464),(440,464)],BL,5,ez(s,.8),True); line([(1720,345),(1720,464),(1425,464)],PK,5,ez(s+.3,.8),True); line([(1640,345),(1640,604),(1425,604)],PK,5,ez(s+.7,.8),True)
    with al(1-ez(o+.6)): line([(280,345),(280,604),(440,604)],BL,5,ez(s+.5,.8),True)
    count(420,'2',k); count(560,'2',k+.3) if T_()<dn else count(560,'1',dn)
    if T_()>w-.1:
        if T_()<o+.3: cell(640+3*165,560,165,88,'fathers','blue',w+.3,36)
        phys(720,W7[4:],'block 3',o); line([(280,345),(280,764),(440,764)],BL,5,ez(o+.7,.8),True); cell(640+3*165,720,165,88,'fathers','blue',o+1.2,36)
    count(720,'1',o+1.2); label(1450,778,'its own copy',o+.8,'blue',42,'l')
    cell(640+3*165,560,165,88,'mothers','pink',cue(3,'answer two'),36)
    q=cue(3,"It even works"); person(130,855,26,q,'blue'); person(1790,855,26,q+.5,'orange')
    label(960,885,'copy on write',cue(2,'This is called'),'purple',50)
def s11(b):
    st,on,ow,t=cue(0,'Every request'),cue(1,'That part'),cue(1,'Each person'),cue(2,"In the paper's"); q=ez(on+.2,1); L=['cheese','I love you','good night','thank you']; cs=['blue','pink','purple','orange']
    if T_()<b[2]-.1:
        for i in range(4):
            y=270+i*150; person(150,y+45,32,.2+i*.8,cs[i])
            y2=lerp(y,495,q)
            with al(ez(st+i*.5)*(1 if i==0 else 1-ez(on+.9,.3))): box(270,y2,820,110,P['yellow'][0],P['yellow'][1],4,12); [box(300,y2+20+j*27,[560,700,480][j],14,P['yellow'][1],None,0,4) for j in range(3)]
            bx(1240,y,480,110,L[i],cs[i],46,None,ow+i*.35-.1)
            line([(1095,550),(1165,550),(1165,y+55),(1230,y+55)],GN,5,ez(ow+i*.35,.6),True)
        label(680,250,'instructions and examples',st+.3,'yellow',44)
        label(680,690,'stored once',on+1,'green',50)
        label(680,320,'“sea otter” => “loutre de mer”',99)
    else:
        u=cue(2,'And the longer'); label(90,260,'work done, compared with the older system',t,INK,44,'l')
        for i,(n,v,k,l) in enumerate((('short shared text',1.67,t+.8,150),('longer shared text',3.58,u,560))):
            y=330+i*260; label(90,y+20,n,k,'yellow',44,'l')
            with al(ez(k)): box(90,y+50,l,110,P['yellow'][0],P['yellow'][1],4,10); [box(110,y+72+j*26,(l-40)*[.95,.8,.9][j],13,P['yellow'][1],None,0,4) for j in range(3)]
            box(720,y+50,240*v*ez(k+.4,1),110,GN,None,0,8); label(720+240*v+24,y+124,f'{v}×',k+1,'green',60,'l')
        with al(ez(t+.3)): line([(960,300),(960,770)],INK,4,1,False,[14,12])
        label(960,825,'older system = 1',t+.3,INK,40)
        q=cue(3,'the memory'); label(1390,875,'memory',b[3],'red',42,'r'); progress(1410,845,400,b[3],b[3]+2.4,'red'); glow(714,634,870,122,cue(2,'the bigger'),1.6,INK)
        note('Translation test with LLaMA-13B. Shared text: 1 example (80 tokens) or 5 (341 tokens). Older system: the version that knows each length in advance.')
def s12(b):
    p,m,r,d,a=cue(0,'so the newest'),cue(1,'Its notes can'),cue(1,'and come back'),cue(2,'Or they are'),cue(2,'worked out again'); cs=['yellow','blue','green','pink']
    label(90,240,'memory of the graphics card',.2,INK,42,'l')
    with al(ez(.2)): box(90,270,1300,230,None,GY,4,14)
    out=ez(m+.3,1.2)*(1-ez(r+.2,1)); gone=ez(d+.4,.6)*(1-ez(a+.4,.8)); redo=T_()>d
    for i,c in enumerate(cs):
        X=110+i*318; person(X+145,585,32,.3+i*.25,c)
        Y=lerp(290,690,out if i==3 else 0); xx=lerp(X,1130,0)
        with al(ez(.3+i*.25)*(1-(gone if i==3 else 0))):
            for j in range(4): box(X+(j%2)*150,Y+(j//2)*100,138,88,P[c][0],P[c][1],4,8); box(X+18+(j%2)*150,Y+26+(j//2)*100,90,12,P[c][1],None,0,4); box(X+18+(j%2)*150,Y+50+(j//2)*100,65,12,P[c][1],None,0,4)
    label(255,700,'first',.8,'yellow',42); label(1209,700,'newest',p-.2,'pink',42) if T_()<m-.1 else None
    label(1420,600,'paused',p+.2,'red',52,'l')
    if T_()<d-.1:
        with al(ez(m)): box(1034,675,356,220,None,BL,4,14)
        label(1010,800,'main memory',m,'blue',46,'r')
    else:
        page(1034,690,170,190,d+.2,'pink',5,3); None
        with until(b[3]): label(1010,780,'the text is still there',cue(2,'because the'),'pink',44,'r')
        e=cue(3,'both ways')
        for i,(s,c) in enumerate((('move','blue'),('redo','orange'))): label(230,775+i*85,s,b[3]+i*.5,c,46,'r'); box(260,735+i*85,620*ez(b[3]+.8+i*.5,1.6),56,P[c][1],None,0,8)
        path([(1215,785),(1330,785),(1330,515)],a,TX['pink'],8); label(1420,390,'deleted,',d+.4,'orange',46,'l'); label(1420,450,'then redone',a,'orange',46,'l')
def s13(b):
    L=[('longest answer','older system',7,'7.0','red',b[0]+2.2),('exact length','older system',14,'13.6','orange',b[1]+.2),('vLLM','',30,'30.4','blue',b[2]+.2)]; L[0]=L[0][:5]+(cue(0,'With room'),)
    label(90,245,'requests on one card at the same time',.3,INK,44,'l')
    for i,(n,s,k,v,c,t) in enumerate(L):
        y=[335,505,705][i]; label(90,y+16,n,t,c,46,'l')
        for j in range(k): person(500+(j%15)*70,y+(j//15)*95-(0 if k<16 else 20),19,t+.3+j*(.12 if k<16 else .07),c)
        label(1590,y+20,v,t+1,c,62,'l')
    label(960,888,'2 to 4 times more work overall',cue(3,'the authors report'),'green',46)
    q=cue(1,'But in real'); glow(80,458,390,70,q,1.8,TX['orange'])
    q=cue(3,'Overall'); glow(480,640,1080,195,q,1.6,TX['blue']); q=cue(3,'about the same'); glow(560,843,800,64,q,2,TX['green'])
    note('Average number of requests at once: OPT-13B, ShareGPT chats, 2 requests a second.')
def s14(b):
    f,o,m=cue(0,'and now it has'),cue(1,'But the other'),cue(1,'because more')
    label(90,250,'one word, step by step',.2,INK,44,'l')
    def rowb(y,ext,t0,to):
        X=90
        with al(ez(t0)): box(X,y,420,110,P['yellow'][0],P['yellow'][1],4,10); text(X+210,y+70,'attention',46,INK,1,an='c')
        w=100*ext; 
        if w>1: box(X+428,y,w,110,PU,None,0,8)
        with al(ez(to)): 
            for i in range(3): box(X+436+w+i*300,y,288,110,P['gray'][0],P['gray'][1],3,10)
    rowb(290,0,.4,o); rowb(500,ez(f+.4,1),f,o+.3)
    label(540,360,'before',.8,'gray',42,'l') if T_()<o-.2 else None
    label(560,690,'20 to 26% slower',f+1,'purple',48); label(1050 if 1 else 0,465,'the other steps: no change',o+.6,INK,42)
    for i in range(9): person(1000+i*88,810,26,m+i*.1,'blue')
    label(930,825,'more requests fit in',m,'blue',46,'r')
    q=b[2]
    for i,z in enumerate((26,60,110)):
        with al(ez(q+.1+i*.5)): box([110,165,255][i],865-z,z,z,P['yellow'][0],TX['yellow'],4,6)
    glow(82,492,560,126,cue(1,'And because')-1.2,1.0,TX['purple'])
    note('Compared with FasterTransformer, a program made for speed. Lengths are drawn as an example, only the percentage is from the paper.')
def s15(b):
    T=[.3,b[1]+.2,cue(2,'sixteen')]; names=['very small','very large','16 words']; cs=['red','red','green']; y=[260,470,680]
    for i in range(3): label(90,y[i]+72,names[i],T[i],cs[i],50,'l')
    n=26; w=1300/n; used=22
    def words_(Y,t,k=n):
        for j in range(k):
            with al(ez(t+j*.03,.3)): box(480+j*w+7,Y+30,w-14,60,YL,None,0,5)
    for i,g in ((0,1),(1,26),(2,8)):
        t=T[i]
        for j in range(-(-(used)//g)):
            with al(ez(t+.2+j*.05,.3)): box(480+j*g*w+2,y[i],min(g*w,1300)-4,120,P['gray'][0],TX[cs[i]],4,8)
        words_(y[i],t+.5,used if i!=1 else 9)
    a=cue(0,'reads only'); st=.55
    for k in range(4): 
        pulse([(480+k*w+w/2,y[0]+60),(480+k*w+w/2,y[0]+165)],a+k*st,a+k*st+.6,TX['red'],12)
    label(1130,430,'little at a time',a,'red',42)
    e=cue(1,'many places')
    with al(ez(e)): box(480+9*w+4,y[1]+12,17*w-14,96,None,OR,4,8,[14,10])
    label(480+17.5*w,y[1]+75,'empty',e,'orange',46)
    label(1130,860,'in between',cue(2,'something in'),'green',46)
    q=cue(1,'And two'); glow(474,y[1]-6,1312,132,q,1.6,INK); q=cue(2,"So what's"); glow(474,y[2]-6,1312,132,q,1.6,TX['green'])
    note('An example drawing. Very small and very large blocks were slower in the paper’s test.')
def s16(b):
    label(90,250,'a lot of memory, short texts',cue(0,'there was a lot'),INK,46,'l')
    for i,(n,c) in enumerate((('older system','orange'),('vLLM','blue'))):
        y=300+i*250; t=(cue(0,'there was a lot')+.5,cue(0,'there was a lot')+1)[i]; f=cue(1,'could fit many')+i*.6
        with al(ez(t)): box(90,y,1740,130,None,GY,4,12)
        label(90,y+190,n,t+.3,c,46,'l')
        k,wd=((16,103),(28,60))[i]; k=16
        for j in range(k):
            with al(ez(f+j*.06,.3)):
                if i==0: box(98+j*wd,y+8,38,114,GN,None,0,5); box(98+j*wd+40,y+8,wd-46,114,'#5A3230',None,0,5)
                else: box(98+j*46,y+8,38,114,GN,None,0,5)
    l=cue(1,'the memory isn'); 
    label(1830,490,'also enough room',cue(1,'could fit many')+.8,'orange',46,'r'); label(960,850,'the computing is the limit now',cue(1,'The computing'),'purple',54)
    q=cue(1,'and vLLM'); glow(98+16*46,544,1828-98-16*46,142,q,1.8,INK); q=cue(1,'So even'); glow(82,292,1756,146,q,1.4,TX['orange'])
    note('The test: OPT-175B on 8 cards with the short Alpaca texts. The drawing is an example.')
def s17(b):
    t=[cue(0,'cut the'),cue(0,'Hand them'),cue(0,'And share')]; N=['small blocks','only when needed','share the same ones']
    for i in range(3):
        X=90+i*600; bx(X,560,540,120,N[i],['yellow','orange','green'][i],48,None,t[i])
        for j in range(8):
            c=NEU
            with al(ez(.1+i*.15)): box(X+30+(j%4)*122,300+(j//4)*110,112,98,NEU,LINE,3,8)
            on=(i==0) or (i==1 and j<3) or (i==2 and j in(1,2,5,6))
            if on:
                with al(ez(t[i]+.4+j*(.08 if i!=1 else .5))): box(X+30+(j%4)*122,300+(j//4)*110,112,98,P[['yellow','orange','green'][i]][1],None,0,8)
    label(960,830,'more people at once, on the same card',b[1]+.3,'blue',56)
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s02': [(1225, 281, 514, 138, 1, 2.5)], 's04': [(90, 502, 1736, 0, 0, 1.0)], 's10': [(90, 670, 1740, 0, 1, 4.1)], 's12': [(90, 902, 1602, 0, 3, 3.9)], 's14': [(90, 884, 1658, 0, 1, 4.9)], 's15': [(90, 612, 1688, 0, 1, 6.7)], 's17': [(90, 860, 1740, 0, 1, 1.8)]}
moves(globals(),MOVE)
