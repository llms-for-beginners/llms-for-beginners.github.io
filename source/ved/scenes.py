from pics import *
# purple = guessing helper, green = the robot, its model and its answers, pink = smaller numbers, blue = the question
CH=['Why the edge?','Three steps','What it runs','4-bit numbers','Guess ahead','Smaller notes','The code','Good to know']
kit.SEC={0:'#DDE1E8',1:BL,2:TX['orange'],3:TX['pink'],4:TX['purple'],5:TX['green'],6:TX['yellow'],7:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Overview','A question for a robot'),'s02':(1,'Workflow','Export, build, run'),'s03':(2,'Overview','Not only text'),'s04':(3,'Quantization','From 16 bits to 4'),'s05':(4,'Speculative decoding','A small helper'),'s06':(4,'NVIDIA’s measurements','How much faster?'),'s07':(5,'KV cache','Smaller notes'),'s08':(6,'Code','Load, ask, get the answer'),'s09':(7,'Support','Where it runs'),'s10':(7,'Summary','The short version')}
FIG={}
Q='where is my cup?'
def s00(b):
    title_slide(b[0],'TensorRT Edge-LLM',['Language models on robots','and in cars'],'From NVIDIA’s documentation, version 0.12','NVIDIA · read in December 2026',[('Docs','nvidia.github.io/TensorRT-Edge-LLM'),('Code','github.com/NVIDIA/TensorRT-Edge-LLM')])
    robot(1520,480,300,-1); bubble(1430,160,380,110,'on the table',"green",-1,42) if 0 else cup(1520,810,90,1,True)
def rack(x,y,w,h,t):
    with al(ez(t)):
        box(x,y,w,h,NEU,GRB,4,12)
        for i in range(5): box(x+22,y+22+i*(h-34)/5,w-44,(h-34)/5-14,P['gray'][0],GRB,3,6); dot(x+48,y+22+i*(h-34)/5+((h-34)/5-14)/2,8,BL); box(x+76,y+22+i*(h-34)/5+((h-34)/5-14)/2-5,w-150,10,GRB,None,0,4)
def s01(b):
    q,d,k,z=cue(0,'where is'),cue(0,'travels to'),cue(0,'and the answer'),cue(0,'That takes')
    person(230,640,70,.1,'blue','you'); robot(790,620,250,.5)
    if G_()<b[1]-.05:
        rack(1400,380,330,400,d); label(1565,840,'data center',d+.3,MUT,42); bubble(150,330,440,120,Q,'blue',q)
        arrow((950,560),(1380,560),d+.2,BL,7); arrow((1380,680),(950,680),k,GN,7); pulse([(930,560),(1390,560)],d+.3,d+2.1,BL,18); pulse([(1390,680),(930,680)],k+.2,k+2,GN,18)
        label(1165,520,'question',d+.5,'blue',38); label(1165,740,'answer',k+.3,'green',38); label(1165,860,'takes time',z,'red',48)
        [pulse([(930,560),(1390,560),(1390,680),(930,680)],z+.6+i*3,z+3.4+i*3,TX['red'],14) for i in range(2) if z+3.4+i*3<b[1]+1]
    else:
        n,m,s,h=cue(1,'If the model'),cue(1,"there's no trip"),cue(1,'But a robot'),cue(1,'So how'); bubble(150,330,440,120,Q,'blue',-1)
        with al(1-ez(n,.6)): rack(1400,380,330,400,-1)
        with al(ez(m)): line([(375,600),(640,600)],GN,7,1,True); line([(640,680),(375,680)],GN,7,1,True)
        [pulse([(375,600),(640,600),(640,680),(375,680)],m+.3+i*2.6,m+2.5+i*2.6,GN,16) for i in range(6) if m+2.5+i*2.6<h+3]
        with al(ez(n)): box(690,735,200,70,P['green'][0],GN,4,10); text(790,782,'model',40,INK,1,an='c')
        label(1080,300,'memory',s,INK,44,'l'); label(1080,400,'data center',s+.2,MUT,38,'l'); label(1080,590,'robot',s+1,'green',38,'l')
        box(1080,420,730*ez(s+.3,.9),90,GRB,None,0,8); box(1080,610,90*ez(s+1.1,.6),90,GN,None,0,8)
        label(1230,675,'the model?',h,'yellow',48,'l'); pulse([(1080,760),(1810,760)],h+.8,h+2.8,TX['yellow'],14)
def s02(b):
    e,f,u,g,r,p=cue(0,'export'),cue(0,'standard file'),cue(1,'build'),cue(1,'an engine'),cue(2,'run'),cue(2,'What can')
    for i,(n,c,t) in enumerate((('1  Export','blue',e),('2  Build','yellow',u),('3  Run','green',r))): label(330+i*630,285,n,t,c,56)
    bx(90,360,480,150,'trained model','orange',46,None,.2); arrow((330,525),(330,590),f-.2); page(230,610,200,240,f,'blue',5); label(330,900,'standard file',f+.3,'blue',42)
    arrow((450,730),(700,480),u,INK,6); bx(720,360,480,150,'TensorRT','yellow',52,None,u+.2); arrow((960,525),(960,640),g-.2); bx(720,660,480,140,'engine','green',56,None,g)
    label(960,860,'for this kind of computer',cue(1,'made for'),'green',38,w=480)
    arrow((1215,730),(1400,620),r,INK,6); robot(1590,590,300,r+.2); pulse([(1215,730),(1400,620)],r+.8,r+2,GN,16); label(1590,790,'no Python needed',cue(2,"doesn't need"),'green',42,w=460); label(1590,880,'?',p,'yellow',70)
def s03(b):
    rd,se,li,sp,ac,f=cue(0,'It can read'),cue(0,'look at'),cue(0,'can listen'),cue(0,'or speak'),cue(0,'choose the'),cue(1,'And all')
    robot(960,520,300,.1); pulse([(590,350),(790,480)],rd+1,rd+2.4,TX['gray'],15); pulse([(790,520),(590,390)],rd+2.4,rd+3.8,TX['out'],15)
    def card(x,y,n,c,t):
        with al(ez(t)): box(x,y,480,200,NEU,P[c][1],3,16); text(x+170 if n!='read and write' else x+170,y+116,n,fit(n,290,46,1),TX[c],1)
    card(90,215,'read and write','gray',rd); page(130,245,100,140,rd,'gray',4)
    card(90,455,'see','blue',se); 
    with al(ez(se)): box(125,495,120,110,P['blue'][0],BL,3,6); cup(175,590,50)
    card(90,695,'listen','purple',li); [box(130+i*24,795-h/2,14,h,PU,None,0,5) for i,h in enumerate((30,70,110,60,30)) if G_()>li]
    card(1350,335,'speak','orange',sp); 
    if G_()>sp:
        with al(ez(sp)): box(1385,390,110,70,P['orange'][0],OR,4,20); dot(1410,480,9,OR); dot(1398,500,6,OR)
    card(1350,595,'act','green',ac)
    with al(ez(ac)): cup(1430,740,60); line([(1390,650),(1475,650)],GN,9,1,True)
    for t,x,y in ((rd,590,315),(se,590,555),(li,590,795)): arrow((x,y),(790,520+(y-555)*.45),t+.2,MUT,5)
    for t,y in ((sp,435),(ac,695)): arrow((1130,520+(y-565)*.4),(1335,y),t+.2,MUT,5)
    with al(ez(f)): box(760,755,400,125,P['red'][0],RD,4,12); text(960,833,'small memory',46,INK,1,an='c')
    [pulse([(590,y),(790,520+(y-555)*.45),(960,755)],f+.8+i*.5,f+2.8+i*.5,TX['red'],15) for i,y in enumerate((315,555,795))]
def bits(x,y,n,c,t,w=60,every=.03):
    for i in range(n):
        with al(ez(t+i*every,.25)): box(x+i*(w+10),y,w,90,P[c][1] if (i*7)%3 else P[c][0],P[c][1],3,8)
def s04(b):
    st,f,q,le,m,o,z=cue(0,'A computer'),cue(1,'With 4'),cue(1,'a quarter'),cue(1,'The numbers are'),cue(1,'much less memory'),cue(2,'one by one'),cue(2,"There's a")
    if G_()<b[2]-.05:
        label(90,275,'one number of the model',.1,INK,46,'l'); label(1330 if 0 else 1550,275,'0.7312',.4,INK,60)
        label(90,385,'16 bits',st,'gray',46,'l'); bits(330,325,16,'gray',st+.4,56); [pulse([(330,440),(1430,440)],st+1.8+i*2.4,st+4+i*2.4,TX['gray'],14) for i in range(2) if st+4+i*2.4<f+.4]
        label(90,535,'4 bits',f,'pink',46,'l'); bits(330,475,4,'pink',f+.3,56); label(1550,540,'0.7',le,'pink',60); label(1280,540,'less exact',le+.3,'red',44,w=300)
        label(620,540,'a quarter of the space',q,'pink',44,'l') if G_()<le-.05 else label(620,540,'a quarter of the space',-1,'pink',44,'l')
        label(90,680,'the whole model',m-.8,INK,46,'l'); 
        w=lerp(1500,375,ez(m,1.4)); 
        with al(ez(m-.8)): box(330,730,w,120,P['pink' if G_()>m+1 else 'gray'][1],None,0,8); box(330,730,1500,120,None,GRB,3,8,[12,10])
    else:
        robot(300,520,300,-1 if G_()>b[2]+.3 else b[2]-.3); label(300,730,'4-bit model',b[2]+.2,'pink',42,w=430)
        W=['Your','cup','is','on','the','table']; st_=(b[2]+(z+3.3-b[2]))-0; t0=cue(2,'your cup'); e=.42
        label(600,370,'one by one',o,'yellow',48,'l')
        for i,w in enumerate(W): bx(600+(i%6)*206,450,190,130,w,'green',46,None,t0+i*e)
        pulse([(600,630),(1810,630)],t0,t0+6*e,TX['yellow'],16); label(1200,760,'faster?',z,'yellow',72); pulse([(600,630),(1810,630)],z+.4,z+2.2,TX['yellow'],16)
WD=['on','the','table','next','to','you']
def s05(b):
    t,s,c,k,x,own,z=cue(0,'The pieces'),cue(0,'quickly suggests'),cue(1,'checks them'),cue(1,'The right'),cue(1,'At the first'),cue(1,'and the large model puts'),cue(2,'So one step')
    X=lambda i:640+i*240
    label(90,275,'the answer so far:  Your cup is ...',.1,INK,46,'l')
    bx(90,330,470,140,'small helper','purple',48,None,cue(0,'A second')); label(1210,300,'tokens',t,'purple',44,w=300) if 0 else None
    G5=['on','the','table','near','it']
    for i,w in enumerate(G5): bx(X(i),330,224,140,w,'purple',48,None,s+i*.4)
    bx(90,570,470,140,'large model','green',48,None,c)
    pulse([(565,640),(1830,640)],c+.4,c+2,GN,18)
    for i in range(5):
        if i<3: 
            with al(ez(k+i*.3)): line([(X(i)+112,480),(X(i)+112,555)],GN,6,1,True)
            bx(X(i),570,224,140,G5[i],'green',48,None,k+i*.3)
        if i==3: bx(X(3),570,224,140,'next','green',48,None,own+.3); 
        if i>=3: cross(X(i)+112,400,x+(i-3)*.5,50)
    label(X(4)+112 if 0 else 1712,520,'thrown away',x+.9,'red',38,w=300); label(1472,760,'its own token',own+.5,'yellow',38,w=280)
    with al(ez(z)): line([(640,800),(1584,800)],TX['yellow'],6); line([(640,785),(640,800)],TX['yellow'],6); line([(1584,785),(1584,800)],TX['yellow'],6)
    label(1112,865,'one step, four tokens',z+.2,'yellow',50); pulse([(640,825),(1584,825)],z+.8,z+2.8,TX['yellow'],14) if 0 else None
    note('A made-up example.')
def s06(b):
    m,a,c,co,fr,l,z=.2,cue(0,'in a conv'),cue(0,'With code'),cue(1,'so more'),cue(1,'In a free'),cue(2,'A long'),cue(2,"And all of")
    label(90,250,'tokens a second',m,INK,44,'l')
    R=[('no guessing',55.4,'gray',.6,'55'),('conversation',181,'purple',a,'181   3.3 times'),('code',307.2,'purple',c,'307   5.5 times')]
    for i,(n,v,k,t,s) in enumerate(R):
        y=285+i*135; label(90,y+66,n,t,INK,44,'l')
        with al(ez(t)): w=950*v/307.2*ez(t+.1,1.2); box(430,y,w,100,P[k][1],None,0,8); text(430+w+24,y+66,s,44,TX[k],1)
    if G_()<b[2]-.05:
        label(90,755,'guesses in code',co-.6,INK,40,'l'); label(90,865,'in conversation',fr,INK,40,'l')
        for i in range(12):
            for y,t,n in ((705,co,10),(815,fr,6)):
                g=(i%6!=5) if n==10 else (i%2==0)
                with al(ez(t+i*.1,.2)): box(470+i*106,y,92,72,P['green' if g else 'red'][1],None,0,8)
    else:
        label(90,755,'a long conversation',l,'blue',44,'l')
        for i in range(16): page(90+i*108,790,92,100,l+.4+i*.17,'blue',3,i)
        label(1500,755,'where to keep it?',z,'yellow',46,w=600)
    note('Model: Qwen3-8B, 4-bit, on a Jetson AGX Thor. Best of the tested guessing methods. The green and red guesses are only an illustration.')
def s07(b):
    n,k,lo,s,h,q,u,z=cue(0,'keeps notes'),cue(0,"They're called"),cue(0,'The longer'),cue(1,'With 8'),cue(1,'about half'),cue(2,'a new'),cue(2,'the old notes'),cue(2,'How does')
    T_=['Where','is','my','cup','?','On','the','table']; w=202
    if G_()<b[2]-.05:
        pulse([(90,610),(730,610)],k+.2,k+2.2,GN,15); pulse([(90,610),(1830,610)],lo+2.3,lo+5,GN,15)
        label(90,240,'the conversation',.1,'blue',44,'l'); label(90,430,'the notes',n,'green',44,'l'); label(420,430,'KV cache',k,'yellow',48,'l')
        for i,x in enumerate(T_):
            t=.4 if i<3 else lo+(i-3)*.35; bx(90+i*218,265,w,90,x,'blue',42,None,t+(i*.15 if i<3 else 0)); q_=n+i*.2 if i<3 else t+.2
            with al(ez(q_)): box(90+i*218,460,w,130,GRB,None,0,8)
            with al(ez(s+.3+i*.12)): box(90+i*218,690,w/2,130,PK,None,0,8)
        label(1830,430,'16 bits',n+.8,'gray',42,'r'); label(90,660,'the same notes, 8 bits',s,'pink',44,'l'); label(1830,660,'about half the memory',h,'pink',44,'r'); pulse([(90,850),(1830,850)],h+.5,h+3,TX['pink'],15)
    else:
        def row(y,s,c,t,name):
            label(90,y-22,name,t,c,42,'l'); bx(90,y,1130,120,'the same instructions','gray',46,None,t+.2); bx(1240,y,590,120,s,c,42,None,t+.4)
        row(265,'where is my cup?','blue',b[2]-.4,'earlier question'); 
        with al(ez(b[2]+.1)): [box(90+i*142,410,128,90,GN,None,0,8) for i in range(8)]
        label(1260,470,'notes',b[2]+.2,'green',44,'l')
        row(630,'is the table clean?','orange',q,'new question'); 
        for i in range(8):
            with al(ez(u+.2+i*.1)): box(90+i*142,775,128,90,GN,None,0,8)
        label(1260,835,'used again',u+.6,'green',48,'l'); pulse([(655,510),(655,610)],u,u+1.2,GN,20); pulse([(90,890),(1220,890)],z+.1,z+2.3,TX['yellow'],14)
def s08(b):
    l,r,g,s,p,z=cue(0,'Load'),cue(0,'Put your'),cue(0,'Then hand'),cue(1,'start a'),cue(1,'programs that'),cue(1,'Which')
    R=[('llm = native.LLMRuntime(engine_dir=...)','load the engine','yellow',l),('request = native.create_generation_request(...)','your question','blue',r),('response = llm.handle_request(request)','the answer','green',g)]
    cur=max([i for i,x in enumerate(R) if G_()>=x[3]] or [0]); G.log.append(cur)
    with al(ez(.1)): box(90,195,1740,420,CODE,LINE,2,14)
    for i,(c,t,k,q) in enumerate(R):
        y=212+i*130
        with al(ez(q)):
            if i==cur and G_()<b[1]: box(102,y,1716,120,CODEHL,None,0,10)
            box(102,y,10,120,P[k][1],None,0,4); text(140,y+54,c,40,'#F3EFF6',False,True); text(140,y+102,t,34,TX[k],1)
    robot(1690,280,120,l+.6); [pulse([(1690,360),(1690,585)],g+.8+i*2.2,g+2.6+i*2.2,GN,15) for i in range(2)]
    codecard(90,665,300,210,p,'purple'); label(420,780,'a program',p+.3,'purple',42,'l'); arrow((680,770),(850,770),p+.5,PU,6); bx(870,690,430,160,'small server','purple',48,None,s); arrow((1315,770),(1500,770),s+.5,GN,6); robot(1640,780,190,s+.3)
    pulse([(680,810),(1500,810)],z,z+2.2,TX['yellow'],15)
    note('From NVIDIA’s example code on GitHub. Only the main lines are shown.')
def car(x,y,s,t):
    with al(ez(t,.3)): box(x-s*.28,y-s*.42,s*.56,s*.3,P['blue'][0],BL,5,s*.1); box(x-s/2,y-s*.18,s,s*.26,P['blue'][0],BL,5,s*.08); [(dot(x+d*s,y+s*.1,s*.11,BL),dot(x+d*s,y+s*.1,s*.05,BG)) for d in(-.27,.27)]
def s09(b):
    j,d,g,n,c=.2,cue(0,'its DRIVE'),cue(0,'and the DGX'),cue(1,'But not'),cue(1,'So check')
    robot(370,370,230,j); label(370,520,'robots',j+.2,'green',46); label(370,575,'Jetson Thor, Jetson Orin',j+.6,INK,36,w=520)
    car(960,400,300,d); label(960,520,'cars',d+.2,'blue',46); label(960,575,'DRIVE Thor',d+.4,INK,36)
    with al(ez(g)): box(1430,250,240,150,P['orange'][0],OR,5,10); box(1530,400,40,34,OR); box(1470,434,160,14,OR,None,0,5)
    label(1550,520,'desk',g+.2,'orange',46); label(1550,575,'DGX Spark',g+.4,INK,36)
    F=['16-bit','8-bit whole','4-bit whole','8-bit floating','4-bit floating']
    label(90,680,'on Jetson Orin, for example',n,MUT,38,'l')
    for i,f in enumerate(F): bx(90+i*352,710,332,100,f,'green' if i<3 else 'red',38,None,n+.5+i*.4); 
    label(960,885,'check the support table first',c,'yellow',50)
    [pulse([(90,830),(1830,830)],n+3+i*2.7,n+5.4+i*2.7,TX['yellow'],13) for i in range(1)]; [pulse([(1380,470),(1720,470)],g+.8+i*2,g+2.6+i*2,OR,13) for i in range(2) if g+2.6+i*2<b[1]]
def s10(b):
    e,u,r,s,g,z=cue(0,'exported'),cue(0,'built'),cue(0,'and then runs'),cue(0,'Smaller'),cue(0,'and guessing'),cue(1,'So the')
    for i,(n,c,t) in enumerate((('export','blue',e),('build','yellow',u),('run','green',r))):
        bx(90+i*440,240,360,140,n,c,56,None,t)
        if i: arrow((90+i*440-70,310),(90+i*440-12,310),t-.1)
    robot(1600,350,270,.1); arrow((1345,310),(1440,310),r+.3)
    label(90,515,'smaller numbers',s,'pink',46,'l'); bits(560,460,4,'pink',s+.2,56); label(90,665,'guess ahead',g,'purple',46,'l')
    for i in range(4): bx(560+i*200,600,184,100,['on','the','table','next'][i],'purple',42,None,g+.2+i*.2)
    person(200,820,42,z-.2,'blue'); bubble(320,755,480,100,Q,'blue',z,40); bubble(1240,745,560,110,'on the table, next to you','green',z+1,42)
