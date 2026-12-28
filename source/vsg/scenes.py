from more import *
import kit
T_=lambda:kit.G.T
SG='#FF9166'; color('sg','#40251B',SG,'#FFB08F')
# blue = used again, green = new, orange = removed or fixed; in charts coral = SGLang, green = vLLM (the paper's colors)
CH=['1 Problem','2 The language','3 The tree','4 Fixed formats','5 Paid models','6 Results','6.3 Tests','Limits']
kit.SEC={0:'#DDE1E8',1:TX['purple'],2:BL,3:TX['green'],4:TX['yellow'],5:SG,6:SG,7:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','The same text, again and again'),'s02':(0,'Section 1','Two sides that work together'),'s03':(1,'Section 2','A program that grades an essay'),'s04':(2,'Section 3','Keep the notes in a tree'),'s05':(2,'Section 3','The next essay'),'s06':(2,'Section 3','When the memory is full'),'s07':(2,'Section 3','Who goes first?'),
's08':(3,'Section 4','Skip what can’t change'),'s09':(4,'Section 5','Two answers from one call'),'s10':(5,'Section 6.2','Next to vLLM'),'s11':(6,'Section 6.3','Is it the tree?'),'s12':(6,'Section 6.3','Nothing to share'),'s13':(5,'Section 6.2','Used by real people'),'s14':(7,'Limits','Who has to wait?'),'s15':(7,'In short','What to remember')}
kit.FIGPRE=''
FIG={'s02':'Drawn from Figure 1','s03':'Drawn from Figure 2','s04':'Drawn from Figure 3','s05':'Drawn from Figure 3','s06':'Drawn from Figure 3','s08':'Drawn from Figure 4','s10':'Drawn from Figure 5','s11':'Drawn from Figure 8c','s14':'From Section 3'}
def glow(x,y,w,h,t,d=1.6,c=INK):
    with al(ez(t,.4)*(1-ez(t+d,.4))): box(x,y,w,h,None,c,6,14)
def s00(b): title_slide(b[0],'SGLang',['Efficient Execution of Structured','Language Model Programs'],'Lianmin Zheng, Liangsheng Yin, Zhiqiang Xie, Chuyue Sun, Jeff Huang, et al.','Stanford University, UC Berkeley, Shanghai Jiao Tong University, Texas A&M · December 2023',[('Paper','arxiv.org/abs/2312.07104'),('Code','github.com/sgl-project/sglang')])
Q=['clear?','original?','well argued?']
def s01(b):
    q=[cue(0,'Is it clear'),cue(0,'Is it original'),cue(0,'Is it well')]; n=cue(1,'Now a program')
    if T_()<n+.3:
        with until(n+.3):
            person(300,560,95,.1,'orange'); label(300,830,'teacher',.4,'orange',48)
            for i in range(4): page(560+i*24,330+i*24,330,400,cue(0,'many essays')+i*.25,'gray',7,i)
        for i in range(3):
            with until(n+.3): bx(1150,300+i*170,560,120,Q[i],'purple',56,None,q[i])
        return
    c=cue(1,'Each question'); r=cue(1,'the model reads')
    for i in range(3):
        y=235+i*225; bx(90,y+30,420,120,Q[i],'purple',52,None,n+.3+i*.15)
        arrow((525,y+90),(700,y+90),c+i*.5)
        page(730,y,190,190,c+.3+i*.5,'gray',5,1)
        chip(1330,y+20,150,150,c+.5+i*.5,None,'blue',5); arrow((940,y+90),(1290,y+90),c+.4+i*.5)
        for k in range(5): pulse([(760,y+22+k*34),(890,y+22+k*34)],r+i*1.1+k*.3,r+i*1.1+k*.3+.45,TX['red'],10)
        label(1790,y+108,'read again' if i else 'read',r+i*1.1+1,'red' if i else 'green',46,'r',w=290)
    e=cue(2,'over and'); [glow(722,227+i*225,206,206,e-.8+i*.5,.9,TX['red']) for i in range(3)]
    g=cue(2,"SGLang tries"); pulse([(1025,870),(1025,240)],g,g+1.6,TX['yellow'],16)
def s02(b):
    r=cue(1,'The other side'); t=cue(2,'But together'); y=270
    with al(ez(.2)): box(90,220,760,600,None,PU,4,18)
    label(470,295,'the language',.3,'purple',52); codecard(250,330,440,330,cue(0,'a small language'),'purple'); label(470,750,'write the program',cue(0,'You write'),INK,46)
    with al(ez(r)): box(1070,220,760,600,None,SG,4,18)
    label(1450,295,'the runtime',r,'sg',52); chip(1290,345,320,300,r+.6,r+2.6,'orange',6); label(1450,750,'run the model',cue(1,'runs the model'),INK,46)
    a=cue(2,'Each side'); glow(82,212,776,616,a,.9,TX['purple']); glow(1062,212,776,616,a+.8,.9,TX['sg'])
    arrow((865,470),(1055,470),t,TX['yellow'],8); arrow((1055,570),(865,570),t+.4,TX['yellow'],8)
    for i in range(6): pulse([(690,470),(1290,470)],t+.8+i*.7,t+2+i*.7,TX['yellow'],15)
X3=[330,960,1590]
def s03(b):
    e=cue(0,'the instructions'); f=cue(1,'Then it splits'); j=cue(1,'Each copy'); m=cue(2,'the three judg'); s=cue(2,'a summary'); g=cue(2,'a grade')
    label(610,275,'instructions',e,INK,46,'r'); page(640,205,130,125,e,'gray',3,2); label(1310,275,'the essay',e+.6,INK,46,'l'); page(1140,205,130,125,e+.6,'blue',4,1); label(955,280,'+',e+.6,INK,60)
    if T_()<f:
        with until(f): codecard(660,460,600,350,.2,'purple')
    for i in range(3):
        path([(960,345),(960,385),(X3[i],385),(X3[i],425)],f+i*.2,PU,5); page(X3[i]-215,440,95,110,f+.5+i*.2,'blue',4,1)
        bx(X3[i]-100,440,330,110,Q[i],'purple',46,None,j+i*.5)
        path([(X3[i],565),(X3[i],610),(960,610),(960,650)],m+i*.2,PU,5,i==1)
    label(942,362,'fork',f+.3,'purple',42,'r')
    with al(ez(m+.6)): box(560,660,800,190,P['green'][0],GN,4,14)
    for k in range(3): box(600,692+k*40,[420,360,280][k]*ez(s+k*.2,.5),18,GN,None,0,5)
    label(1200,785,'B+',g,'green',90)
    q=cue(3,'All three'); [glow(X3[i]-223,432,111,126,q+i*.4,1.6,TX['yellow']) for i in range(3)]; q=cue(3,"The model"); glow(1132,197,146,141,q,1.6,TX['yellow'])
    note('The three questions and the grade are examples. The paper’s essay also comes with a picture.')
LX=[(215,485,755),(1150,1420,1690)]; EX=(485,1420)
def nd(cx,y,w,s,c,t,gone=None,sz=44,h=92):
    a=1 if gone is None else 1-.8*ez(gone,.5)
    with al(a): bx(cx-w/2,y,w,h,s,c,sz,None,t)
    if gone is not None: strike(cx-w/2,y,w,h,gone)
def link(p,q,t,a=1):
    with al(a): line([(p[0],p[1]),(p[0],(p[1]+q[1])/2),(q[0],(p[1]+q[1])/2),(q[0],q[1])],GY,5,ez(t,.5))
def tree(tr,es,le,c=('blue','blue','blue'),gone={},n=2):
    "tr: time of the trunk, es: times of the essays, le: times of the questions of each essay"
    for k in range(n):
        link((960,312),(EX[k],420),es[k]-.3); 
        for i in range(3):
            g=gone.get((k,i)); link((EX[k],512),(LX[k][i],640),le[k][i]-.3,1 if g is None else 1-.8*ez(g)); nd(LX[k][i],640,252,Q[i],c[2] if isinstance(c[2],str) else c[2][k],le[k][i],g,33)
        nd(EX[k],420,420,f'essay {k+1}',c[1] if isinstance(c[1],str) else c[1][k],es[k],gone.get(k))
    nd(960,220,560,'instructions',c[0],tr)
def s04(b):
    r,k,u,v=cue(0,"When a model"),cue(0,"They're called"),cue(1,'Usually'),cue(1,'SGLang keeps'); tr=cue(2,'It puts')
    if T_()<tr+.2:
        with until(tr+.1):
            page(200,300,420,480,.1,'gray',6,1); arrow((660,540),(840,540),r+.4)
            for i in range(24):
                x,y=900+(i%6)*140,330+(i//6)*115
                with al(ez(r+.7+i*.1)*(1-.75*ez(u+.8)*(1-ez(v)))): box(x,y,120,92,P['blue'][0],BL,3,8); [box(x+16,y+20+j*22,[80,60,70][j],10,BL,None,0,3) for j in range(3)]
            label(1310,860,'notes on every word: KV cache',k,'blue',50); label(410,860,'text',r,INK,46)
            if u<T_()<v+.4:
                with until(v+.2): strike(890,320,850,460,u+1)
        return
    t=cue(2,'The instructions'); e=cue(2,'The essay comes'); q=cue(2,'And each question')
    tree(t,[e,99],[[q,q+.5,q+1],[99]*3],('green','green','green'),n=1)
    o=cue(3,'read only once'); glow(672,212,576,108,o-1,1.8,TX['yellow']); glow(267,412,436,108,o-.6,1.8,TX['yellow'])
    label(1390,620,'read only once',o,'yellow',52); label(1390,720,'RadixAttention',cue(3,'RadixAtt'),'blue',62)
    note('Blue: used again. Green: new.')
def s05(b):
    w,s=cue(0,'The next request'),cue(0,'The instructions are'); n,o=cue(1,'The essay is new'),cue(1,'Only this'); f=cue(2,'SGLang finds')
    c0='blue'
    tree(-9,[-9,n],[[-9]*3,[o+.6,o+1,o+1.4]],(c0,('gray','green'),('gray','green')))
    pulse([(960,190),(960,365),(1420,365),(1420,412)],w+.2,s,TX['yellow'],20); 
    label(1290,275,'the same: used again',s,'blue',42,'l'); label(1690,478,'new',n+.4,'green',46,'l')
    for i in range(3): pulse([(960,190),(960,365),(EX[1],365),(EX[1],575),(LX[1][i],575),(LX[1][i],640)],f+i*.6,f+1.6+i*.6,TX['yellow'],18)
    q=cue(2,'But the tree'); progress(420,810,1320,q,q+3,'red'); label(390,842,'memory',q,'red',46,'r')
    glow(1202,412,436,108,o,1.4,TX['green']); glow(672,212,576,108,b[2]-.3,1.6,TX['blue'])
def s06(b):
    r,n,k,q=cue(0,'SGLang removes'),cue(1,'Then the next'),cue(1,'The trunk'),cue(2,'So the notes')
    box(420,810,1320*(1-.13*ez(r+2.4)-.26*ez(n+.3,1.2)-.13*ez(n+1.6)),34,RD,None,0,17); label(390,842,'memory',.1,'red',46,'r')
    tree(-9,[-9,-9],[[-9]*3,[-9]*3],('blue','gray','gray'),{(0,0):r+2.2,(0,1):n+.3,(0,2):n+.8,0:n+1.5})
    label(90,275,'not used for long',r,'orange',44,'l'); glow(81,632,268,108,r,2,TX['orange'])
    glow(672,212,576,108,k,1.8,TX['yellow']); label(1290,275,'still needed',k,'blue',44,'l')
    person(250,250,1,99); pulse([(960,190),(960,365),(485,365),(485,412)],q+.4,q+2.2,TX['yellow'],20); label(740,480,'gone?',q+2,'orange',46,'l')
    q=cue(2,"But you can"); pulse([(960,190),(960,365),(1420,365),(1420,412)],q,q+1.8,TX['yellow'],20)
def s07(b):
    a=cue(0,'requests for two'); t=cue(1,'If they'); e=cue(1,'So the essay'); m=cue(2,'It takes'); c=cue(3,'this came close')
    q=cue(0,'but there'); glow(462,322,160,126,q,1.8,TX['purple']); glow(634,322,160,126,q+1.4,1.2,TX['yellow'])
    def rw(y,O,t0,tb,step=.35):
        prev=None
        for i,o in enumerate(O):
            col='purple' if o=='1' else 'yellow'; X=470+i*172; hit=o==prev; prev=o
            page(X,y,96,110,t0+i*.12,col,4,int(o))
            h=20 if hit else 105; q=ez(tb+i*step,.4)
            with al(q): box(X+104,y+110-h*q,38,h*q,BL if hit else RD,None,0,5)
    rw(330,'12121212',a,t+.6,.55); label(420,400,'taking turns',a+.4,'red',42,'r')
    label(90,250,'purple: essay 1, yellow: essay 2',a+.8,INK,42,'l'); label(1830,250,'red: the essay is read again',e,'red',42,'r')
    s=cue(2,"SGLang doesn't"); glow(462,322,160,126,s,1.3)
    rw(580,'11112222',m,m+.8,.35); label(420,650,'best match first',m,'green',42,'r'); label(1830,760,'blue: used again',m+1.6,'blue',42,'r')
    label(960,870,'96% of the best possible reuse',c,'sg',52); q=cue(3,'So now'); glow(462,572,1370,126,q,1.6,TX['green'])
    note('An example with two essays. The 96% is the paper’s average over its tests.')
FX=[('{"summary": "','orange',400),('a clear essay …','green',420),('", "grade": "','orange',360),('B+','green',130),('"}','orange',110)]
def fmt(y,t,to=None,tg=None):
    x=90
    for i,(s,c,w) in enumerate(FX):
        tt=t+i*.45; z=to if c=='orange' else tg
        bx(x,y,w,110,s,'gray',46,None,tt) if z is None or T_()<z+.3 else bx(x,y,w,110,s,c,46,None,z)
        x+=w+ 80
def s08(b):
    o,g=cue(1,'The orange'),cue(1,'Only the green'); n,s,w=cue(2,'Normally'),cue(3,'SGLang checks'),cue(3,'Where there'); j=cue(3,'it jumps')
    fmt(230,.3,o,g); label(90,410,'always the same',o+.2,'orange',46,'l'); label(1000,410,'a real choice',g+.2,'green',46,'l')
    q=cue(0,'so that'); glow(80,220,1760,130,q,1.6); glow(80,220,1760,130,cue(0,"Here, it's")+.3,1.6,TX['yellow'])
    TK=['{','"','summary','"',':','"']; W=[110,110,300,110,110,110]; x=480
    label(430,563,'normally',n,'red',50,'r'); label(430,763,'SGLang',s,'sg',50,'r')
    P_=[]
    for i,(k,wd) in enumerate(zip(TK,W)):
        bx(x,500,wd,100,k,'orange',46,None,n+.6+i*.5); P_.append(x+wd/2)
        if i: path([(P_[i-1],490),((P_[i-1]+P_[i])/2,455),(P_[i],490)],n+.5+i*.5,TX['red'],5)
        x+=wd+24
    label(1830,563,'6 steps',n+3.6,'red',50,'r')
    bx(480,700,970,100,'{ " summary " : "','orange',50,None,w); glow(82,222,416,126,s,1.4); 
    path([(480,690),(620,655),(1310,655),(1450,690)],j,TX['green'],8); label(1830,763,'1 step',j+.6,'green',50,'r')
    label(960,880,'1.6 times more answers in the same time',j+1.6,'sg',46)
    q=cue(4,"Sometimes, the"); lock(1690,430,b[4]+.4,'yellow',False,1.0) if 0 else None
    pulse([(480,750),(1450,750)],b[4],b[4]+2,TX['green'],18); glow(272,697,1190,106,q,1.6,TX['yellow'])
    note('The jump: a compressed finite state machine. 1.6 times: measured for answers in JSON.')
def coin(x,y,t):
    with al(ez(t,.3)): dot(x,y,34,'#8A6A12'); dot(x,y,29,'#F2C94C'); text(x,y+16,'$',44,'#5A430A',1,an='c')
def s09(b):
    p=cue(0,'and you pay'); c1,c2=cue(0,'One call'),cue(0,'and one for'); w=cue(0,'So you pay'); m=cue(1,'SGLang lets'); a=cue(1,'the next answer'); n=cue(2,"the second call"); h=cue(2,'this made')
    label(90,240,'two calls',.2,'red',50,'l')
    for i,(t,s) in enumerate(((c1,'summary'),(c2,'grade'))):
        y=270+i*260; page(90,y,170,190,t if i else .3,'gray',5,1); arrow((280,y+95),(430,y+95),t+.3); bx(450,y+35,330,120,s,'green',50,None,t+.6); coin(860,y+95,(p if i==0 else w) )
    with al(ez(m)): line([(955,220),(955,780)],LINE,4)
    label(1050,240,'one call',m,'green',50,'l'); page(1050,270,170,190,m+.2,'gray',5,1); arrow((1240,365),(1380,365),m+.5); bx(1400,305,330,120,'summary','green',50,None,m+.8); arrow((1565,435),(1565,555),cue(1,'write a bit'),TX['green'],7); bx(1400,565,330,120,'grade','green',50,None,a); coin(1800,365,m+1)
    strike(90,520,720,210,n)
    with al(.65*ez(n+.3)): box(80,522,840,215,BG,None,0,0)
    label(960,865,'input: about 3 times cheaper',h,'yellow',56)
    q=b[3]; pulse([(1050,480),(1050,740),(1565,740),(1565,690)],q,q+2,TX['sg'],18)
    note('Test: three answers from one Wikipedia page, with OpenAI’s GPT-3.5.')
def bars_(L,y0,gap,x=640,W=1080):
    for (n,v,t,c) in L: pass
def s10(b):
    D=[('exam with examples',.15,cue(1,'an exam')),('agent',.20,cue(1,'an agent')),('essay judge',.41,cue(1,'our essay')),('simulated people',.90,cue(2,"It's small")),('chat, long answers',.98,cue(2,'in chats'))]; h=cue(0,'A short green')
    bx(640,205,1080,52,'','sg',30,None,.3); 
    with al(ez(.3)): box(640,205,1080,52,SG,None,0,6)
    label(610,247,'SGLang',.3,'sg',46,'r')
    q=1-ez(b[1]-.3)
    if q>0:
        with al(q): box(640,275,430*ez(h-1,.8),52,GN,None,0,6); label(610,318,'vLLM',cue(0,'with vLLM'),'green',46,'r')
        with al(q*ez(h)): line([(1075,301),(1715,301)],TX['yellow'],6,ez(h+.4,.8),True); 
        with al(q): label(1400,390,'far ahead',h+.8,'yellow',50)
    for i,(n,v,t) in enumerate(D):
        y=300+i*118; label(610,y+56,n,t,INK,44,'r',w=520); box(640,y+10,1080*v*ez(t+.2,.8),70,GN,None,0,6)
        with al(ez(t+.5)): line([(1720,y),(1720,y+92)],SG,6)
    z=cue(2,'most of the time'); glow(632,766,1098,90,z,1.8,TX['yellow'])
    z=b[3]; pulse([(640,280),(1720,280)],z,z+1.8,TX['blue'],18)
    note('Work done, with SGLang as the full length. Llama 7B, 5 of 11 tests, lengths measured in the paper’s chart. Over all tests: up to 6.4 times more.')
def s11(b):
    D=[('everything on',1,.3,'sg'),('no saved notes',.41,cue(1,'Without any'),'gray'),('table, no tree',.465,cue(1,'With a simple'),'gray'),('in order of arrival',.145,cue(2,'when requests'),'gray')]
    for i,(n,v,t,c) in enumerate(D):
        y=235+i*150; label(610,y+66,n,t,TX['sg'] if i==0 else INK,46,'r',w=520); box(640,y,1150*v*ez(t+.2,1),100,P[c][1],None,0,8)
    a=cue(0,'one at a time')
    for i in range(3): glow(80,365+i*150,1750,130,a-.9+i*.6,.6,'#6B7482')
    t=cue(2,'So the tree'); glow(632,527,551,116,t,1.6,TX['yellow']); glow(632,677,183,116,t+.8,1.6,TX['yellow'])
    pulse([(640,860),(1790,860)],b[3],b[3]+2,TX['sg'],18)
    label(640,880,'work done in the same time',.3,'gray',40,'l') if T_()<b[3]-.1 else None
    note('Essay judge only. Lengths measured in the paper’s chart, where three more switches are shown.')
def s12(b):
    t,l=cue(1,'taking care'),cue(1,'a tiny'); 
    for i in range(9): page(100+i*195,250,150,180,.2+i*.12,['blue','pink','green','purple','orange','yellow','gray','blue','pink'][i],5,i)
    label(960,505,'every text is different',cue(0,"doesn't help"),INK,46)
    n=cue(1,'In a test'); box(90,570,1740*ez(n,3),130,GRB,None,0,8); label(900,655,'all the work: 74.3 seconds',n+.6,INK,50)
    with al(ez(t)): box(1824,570,6,130,SG,None,0,0)
    glow(1230,770,575,90,cue(1,'So it can')-.4,1.8,TX['sg'])
    path([(1827,790),(1827,715)],t+.3,SG,7); label(1790,830,'the tree: 0.2 seconds',l,'sg',50,'r')
    q=b[2]; [pulse([(100+i*195+75,470),(100+i*195+75,240)],q+i*.15,q+1.2+i*.15,TX['yellow'],14) for i in range(9)]
def s13(b):
    h,k=cue(1,'more than half'),cue(1,'For another'); f=cue(2,'the first word')
    for i in range(7): person(180+i*260,270,38,.2+i*.35,['blue','pink','green','purple','orange','yellow','gray'][i])
    for i in range(7): pulse([(180+i*260,340),(960,420)],2.5+i*.45,3.6+i*.45,TX['yellow'],14)
    for i,(n,v,t) in enumerate((('one model',52.4,h),('another model',74.1,k))):
        y=440+i*150; label(430,y+66,n,t-.2,INK,48,'r'); 
        with al(ez(t-.2)): box(470,y,1100,100,P['gray'][0],GY,3,8)
        box(470,y,11*v*ez(t,1),100,BL,None,0,8); label(1830,y+68,f'{v}%',t+.6,'blue',54,'r')
    glow(462,582,1116,116,cue(2,'And there'),1.4)
    label(960,840,'first word 1.7 times sooner',f,'sg',56); q=cue(2,"But it might"); pulse([(300,880),(1620,880)],q,q+1.6,TX['red'],16)
    note('Blue: text that was used again. Models: LLaVA-Next 34B and Vicuna 33B.')
def s14(b):
    m,w=cue(0,"The best match"),cue(0,'A request that'); 
    chip(1360,470,280,250,.3,None,'blue',6)
    with al(ez(w)): page(180,520,150,180,w,'red',5,8)
    label(255,790,'no match',w+.4,'red',50)
    for k in range(9):
        t=m+k*.95; x=lerp(420,1170,ez(t,1.6)) if k>2 else lerp(420+(2-k)*190,1170,ez(t,1.6)); a=1-ez(t+1.5,.3); v=ez(.3+k*.2) if k<3 else ez(t-.3,.3)
        if a>0:
            with al(a*v): page(x,520,150,180,-9,'blue',5,1)
    arrow((620,790),(1320,790),m,TX['blue'],6); label(960,860,'best match first',m,'blue',50)
    g=cue(1,'a fairer'); pulse([(350,610),(1310,610)],g,g+2,TX['yellow'],20); glow(168,508,174,204,g,2,TX['yellow']); label(255,470,'still waiting',cue(0,'can wait'),'red',54)
    label(960,400,'a fairer order: later work',g,'yellow',46)
def s15(b):
    t=[cue(0,'keep the notes'),cue(0,'Run the'),cue(0,'And skip')]; N=['a tree of notes','best match first','skip fixed parts']; C=['blue','purple','orange']
    for i in range(3):
        X=90+i*600
        with al(ez(.1+i*.15)): box(X,240,540,300,None,LINE,3,14)
        bx(X,570,540,120,N[i],C[i],50,None,t[i])
    x=360; q=t[0]
    with al(ez(q)): box(x-90,265,180,60,BL,None,0,8)
    for j in range(3): line([(x,325),(x,360),(x-170+j*170,360),(x-170+j*170,395)],GY,5,ez(q+.2+j*.2)); 
    for j in range(3):
        with al(ez(q+.4+j*.2)): box(x-240+j*170,398,140,60,BL if j==0 else GN,None,0,8)
    for j in range(4): page(720+j*125,320,100,130,t[1]+j*.25,'purple' if j<2 else 'yellow',4,1 if j<2 else 2)
    for j in range(5):
        with al(ez(t[2]+j*.1)): box(1325+j*98,370,86,76,P['orange'][0] if j<4 else P['green'][0],OR if j<4 else GN,4,8)
    path([(1330,355),(1400,300),(1660,300),(1755,355)],t[2]+.6,TX['green'],8)
    label(960,820,'the more a program repeats, the more time it saves',b[1]+.2,'sg',52)
