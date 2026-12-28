import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
from extra import cf
# blue = pictures and data, yellow = building, orange = layers, green = running and the engine, red = lost time
CH=['What it is','Two phases','Try and time','Join layers','Smaller numbers','Running','Good to know','Summary']
kit.SEC={0:'#DDE1E8',1:TX['yellow'],2:TX['yellow'],3:TX['orange'],4:TX['pink'],5:TX['green'],6:TX['red'],7:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Overview','A robot that has to be quick'),'s02':(1,'How it works','Build once, run often'),'s03':(2,'Build phase','Try them all, keep the fastest'),'s04':(3,'Layer fusion','Fewer starts, fewer trips'),'s05':(4,'Precision','Smaller numbers'),'s06':(4,'Code','Building an engine'),'s07':(5,'CUDA graphs','Launch the whole list at once'),'s08':(5,'Batching','Several pictures together'),'s09':(6,'Good to know','Before you rely on it'),'s10':(7,'Summary','The short version')}
FIG={}
def robot(x,y,s,t,look=0):
    "a robot head with a camera eye, x,y = center, s = width"
    with al(ez(t,.3)):
        k=P['green']; line([(x,y-s*.36),(x,y-s*.56)],k[1],6); dot(x,y-s*.6,s*.06,k[1]); box(x-s/2,y-s*.36,s,s*.72,k[0],k[1],5,s*.16)
        dot(x,y-s*.04,s*.23,k[1]); dot(x,y-s*.04,s*.17,BG); dot(x+look*s*.05,y-s*.04,s*.09,TX['blue']); box(x-s*.17,y+s*.24,s*.34,s*.045,k[1],None,0,4)
def photo(x,y,w,k=0,a=1,found=False,c='blue'):
    "one camera picture: a table and a cup, a little further each time"
    if a<=0: return
    h=w*.72; cx=x+w*(.28+.11*(k%5))
    with al(a):
        box(x,y,w,h,P[c][0],P[c][1],3,8); line([(x+w*.08,y+h*.78),(x+w*.92,y+h*.78)],MUT,max(3,w*.02)); q=w*.2
        box(cx-q/2,y+h*.78-q,q,q,OR,None,0,4); line([(cx+q/2,y+h*.78-q*.75),(cx+q*.85,y+h*.78-q*.75),(cx+q*.85,y+h*.78-q*.3),(cx+q/2,y+h*.78-q*.3)],OR,max(3,w*.022))
        if found: box(cx-q*.85,y+h*.78-q*1.35,q*2,q*1.65,None,GN,max(4,w*.03),6)
def cross(x,y,t,k=34): line([(x-k,y-k),(x+k,y+k)],RD,9,ez(t,.3)); line([(x+k,y-k),(x-k,y+k)],RD,9,ez(t+.2,.3))
def mv(p,q,t,d=1):
    u=ez(t,d); return lerp(p[0],q[0],u),lerp(p[1],q[1],u)
LX=lambda i:90+i*354
def layers(y,t,h=130,w=284,c='orange',every=.12,names=None,arrows=True):
    for i in range(5):
        k=c[i] if isinstance(c,(list,tuple)) else c
        if arrows and i: arrow((LX(i)-62,y+h/2),(LX(i)-10,y+h/2),t+i*every,MUT,5)
        bx(LX(i),y,w,h,names[i] if names else f'layer {i+1}',k,42,None,t+i*every)
def s00(b):
    title_slide(b[0],'TensorRT',['Turning a trained model into a','fast program for one card'],'From NVIDIA’s documentation, version 11','NVIDIA · read in December 2026',[('Docs','docs.nvidia.com/deeplearning/tensorrt'),('Code','github.com/NVIDIA/TensorRT')])
    robot(1500,430,300,-1); photo(1390,640,220,2,1,True)
def s01(b):
    a=cue(0,'For every'); q=cue(0,'where is'); n=cue(1,'New pictures'); w=cue(1,'they have to wait'); z=cue(1,'So how')
    robot(230,390,230,.1); label(230,560,'camera',.5,'green',40,w=300)
    photo(470,310,260,0,ez(a)); arrow((745,404),(835,404),a+.5); bx(850,300,360,200,'model','orange',56,None,a+.7); arrow((1225,404),(1315,404),q); photo(1330,280,340,0,ez(q+.2),True); label(1500,585,'here is the cup',q+.5,'green',42)
    for i in range(6):
        u=n+.3+i*(w-n)/6; x,y=mv((470,310),(90+i*298,680),u,.7); photo(x,y,250,i+1,ez(u,.3))
    label(90,655,'waiting',w,'red',46,'l')
    if G.T>z: 
        with al(.5+.5*math.sin((G.T-z)*4)*(1-ez(z+1.9,.5)) if G.T<z+2.4 else 1): box(840,290,380,220,None,YL,6,16)
        G.log.append(round(min(G.T,z+2.5),1))
def s02(b):
    t,e,r,u,l,q=cue(0,"That's the first"),cue(0,'creates a file'),cue(1,'The second'),cue(1,'uses it'),cue(2,'from seconds'),cue(2,'What does')
    with al(ez(.1)): box(90,205,850,690,NEU,YL,3,18); text(515,270,'1  Build, once',46,TX['yellow'],1,an='c')
    bx(130,340,330,150,'trained model','orange',42,None,.4); arrow((475,415),(560,415),t+.4); bx(575,340,325,150,'TensorRT','yellow',46,None,t+.6)
    arrow((737,505),(737,570),e); bx(575,585,325,140,'engine','green',50,None,e+.2)
    with al(ez(r)): box(980,205,850,690,NEU,GN,3,18); text(1405,270,'2  Run, again and again',46,TX['green'],1,an='c')
    arrow((915,655),(1160,655),r+.6); robot(1290,650,200,r+.3)
    for i in range(5):
        k=u+i*.9; x=1000+600*lin(k,2.2); photo(x,310,190,i,ez(k,.3)*(1-ez(k+1.95,.25)) if i<4 else ez(k,.3),G.T>k+1.1)
    progress(130,790,770,l,l+3.2,'yellow','seconds','tens of minutes')
    label(300,670,'?',q,'yellow',110)
W_=[('way 1',.95),('way 2',.62),('way 3',.36),('way 4',.78)]
def s03(b):
    o,m,f,a,z=cue(1,'For one layer'),cue(1,'measures'),cue(1,'The fastest'),cue(2,'It does this'),cue(2,'But time')
    done=G.T>a
    layers(215,.1); pulse([(60,195),(1830,195)],cue(0,'Each picture'),b[1]-.2,BL,16)
    label(960,420,'the picture passes through all layers',cue(0,'Each picture')+.3,'blue',42) if G.T<b[1]-.05 else None
    if G.T<b[1]-.05: photo(90,470,360,2,ez(cue(0,'Each picture'))); arrow((475,600),(1290,600),cue(0,'Each picture')+.4,BL,7); photo(1330,470,360,2,ez(cue(0,'Each picture')+1.4),True); return
    for i in range(5):
        with al(ez(o if i==2 else a+.3+i*.25)): box(LX(i)-6,209,296,142,None,YL if not done else GN,6,14)
    if G.T<z-.1:
        with al(1-ez(z-.45,.3)):
            line([(LX(2)+142,360),(LX(2)+142,400),(230,400),(230,430)],YL,5,ez(o+.3,.6),True)
            for i,(n,v) in enumerate(W_):
                y=440+i*108; bx(90,y,280,86,n,'gray' if i!=2 or G.T<f else 'green',42,None,o+1+i*.8)
                q=lin(m+.1,2.2); L=1150*min(v,q); box(410,y+8,max(4,L),70,GN if i==2 and G.T>f else YL,None,0,6) if G.T>m else None
            label(1700,425,'time it takes',m,'yellow',40); label(850,713,'the fastest stays',f+.2,'green',46,'l')
    else:
        for i in range(4): bx(LX(i)+202,470,232,120,'?','red',70,None,z+.2+i*.3); line([(LX(i)+319,465),(LX(i)+319,365)],RD,5,ez(z+.2+i*.3))
        label(960,720,'time is lost between the layers',z+.5,'red',54)
def s04(b):
    w,r,j,n,f,q=cue(0,'It writes'),cue(0,'the next layer'),cue(1,'joins'),cue(1,'Now there'),cue(1,'This is called'),cue(2,"The numbers")
    if G.T<b[1]-.05:
        layers(260,.1,arrows=False)
        for i in range(5): label(LX(i)+142,235,'start',.5+i*.4,'red',38,w=250)
        bx(90,660,1700,130,'memory','gray',50,None,w)
        for i in range(4):
            arrow((LX(i)+200,400),(LX(i)+200,645),w+.2+i*.4,BL,7); arrow((LX(i+1)+84,645),(LX(i+1)+84,400),r+.1+i*.25,BL,7)
        label(1500 if 0 else 960,860,'four trips to memory and back',r+.8,'red',48)
    else:
        u=ez(j,1.1)
        for i in range(5):
            x=lerp(LX(i),LX(2)-(2-i)*284 if i<3 else LX(i),u)
            bx(x,260,284,130,f'layer {i+1}','orange',42)
        with al(ez(n)): box(220,250,872,150,None,GN,7,16)
        label(656,235,'one start',n+.2,'green',42)
        bx(90,660,1700,130,'memory','gray',50)
        with al(1-u):
            for i in (0,1): line([(LX(i)+200,400),(LX(i)+200,645)],BL,7,1,True); line([(LX(i+1)+84,645),(LX(i+1)+84,400)],BL,7,1,True)
        for i in (2,3): line([(LX(i)+200,400),(LX(i)+200,645)],BL,7,1,True); line([(LX(i+1)+84,645),(LX(i+1)+84,400)],BL,7,1,True)
        label(560,540,'no trips here',n+.8,'green',46); label(960,870,'layer fusion',f,'yellow',60); [pulse([(95,428),(1790,428)],f+.8+k*2.6,f+3+k*2.6,BL,18) for k in range(3)]
def bits(x,y,n,c,t,w=46,every=0.03):
    for i in range(n):
        with al(ez(t+i*every,.25)): box(x+i*(w+8),y,w,62,P[c][1],None,0,6)
BB=[16,8,8,4,16]; BC=['gray','pink','pink','green','gray']
def s05(b):
    k,l,x,s,m,z=cue(0,'in bits'),cue(0,'less to store'),cue(0,'But the number'),cue(1,'The model itself'),cue(2,"That's why"),cue(2,'What does')
    if G.T<b[1]-.05:
        label(90,275,'one number',.1,INK,44,'l')
        for i,(n,c,t,e) in enumerate(((16,'gray',k,'0.7312'),(8,'pink',l,'0.73'),(4,'green',l+1,'0.7'))):
            y=330+i*170; label(90,y+47,f'{n} bits',t,c,46,'l'); bits(330,y,n,c,t+.2); label(1560,y+50,e,x+i*.4 if i else .4,c,60)
        label(1560,870,'less exact',x+1.2,'red',44); label(330,870,'less to store and to move',l+1.3,'green',46,'l')
    else:
        layers(250,-1)
        for i in range(5): bx(LX(i),430,284,96,f'{BB[i]} bits',BC[i],44,None,s+i*.3)
        label(960,600,'the model says which size goes where',s+1.5,INK,44) if G.T<m-.1 else None
        [pulse([(95,400),(1790,400)],s+2+k*2.6,s+4.2+k*2.6,BL,16) for k in range(3) if s+4.2+k*2.6<b[2]]
        flow([('trained model',None,'orange',m),('make it smaller',None,'pink',m+.7),('build',None,'yellow',cue(2,'and then'))],640,150)
        pulse([(300,850),(1600,850)],z,z+2.4,YL,16)
def s06(b):
    R=[('builder = trt.Builder(TRT_LOGGER)','a builder','yellow',cue(0,'create a builder')),('network = builder.create_network(...)','an empty network','orange',cue(1,'create a network')),('populate_network(network, weights)','your model’s layers and weights','orange',cue(1,'fill it')),('plan = builder.build_serialized_network(network, config)','the long step','yellow',cue(1,'Now build')),('runtime.deserialize_cuda_engine(plan)','the engine, ready to run','green',cue(2,'The last line'))]
    cur=max([i for i,r in enumerate(R) if G.T>=r[3]] or [0]); G.log.append(cur)
    with al(ez(.1)): box(90,195,1740,690,CODE,LINE,2,14)
    for i,(c,s,k,t) in enumerate(R):
        y=215+i*132
        with al(ez(t)):
            if i==cur: box(102,y,1716,120,CODEHL,None,0,10)
            box(102,y,10,120,P[k][1],None,0,4); text(140,y+52,c,37,'#F3EFF6',False,True); text(140,y+100,s,32,TX[k],1) if i or G.T>cue(0,'the object') else None
    progress(1130,692,640,R[3][3]+.6,b[2]-.2,'yellow'); pulse([(330,315),(1700,315)],R[0][3]+1.2,R[0][3]+3.6,YL,12); robot(1640,832,86,cue(2,'The robot')); z=cue(2,"And there's"); pulse([(330,843),(1560,843)],z+.2,z+2.2,GN,12)
    note('From NVIDIA’s example code on GitHub. Only the main lines are shown.')
def s07(b):
    p,t,r,o,n,z=cue(0,'The robot'),cue(0,'With many'),cue(1,'the whole list'),cue(1,'one launch'),cue(1,'NVIDIA'),cue(2,'What if')
    label(90,255,'one launch for each step',.1,'red',44,'l'); label(90,345,'processor',.3,MUT,34,'l'); label(90,450,'graphics card',p+.6,MUT,34,'l')
    for i in range(5):
        q=p+.5+i*.45; bx(370+i*240,295,160,80,'launch','red',34,None,q); bx(532+i*240,400,76,80,str(i+1),'green',40,None,q+.25)
    [pulse([(370,388),(1470,388)],t+.6+k*2.3,t+2.6+k*2.3,RD,13) for k in range(3) if t+2.6+k*2.3<r]; label(370,540,'more launching than calculating',t+.4,'red',42,'l')
    label(90,650,'the list, recorded once',r,'green',44,'l'); label(90,740,'processor',r+.2,MUT,34,'l'); label(90,845,'graphics card',r+.2,MUT,34,'l')
    bx(370,690,160,80,'launch','red',34,None,o)
    for i in range(5): bx(532+i*84,795,76,80,str(i+1),'green',40,None,o+.4+i*.15)
    with al(ez(o+1.4)): line([(960,880),(960,690)],GN,6); text(990,750,'done sooner',46,TX['green'],1)
    label(990,850,'CUDA graph',n,'yellow',54,'l'); [pulse([(532,885),(945,885)],o+1.6+k*2.3,o+3.5+k*2.3,GN,15) for k in range(4) if o+3.6+k*2.3<z]; robot(1660,770,170,z,0); pulse([(532,885),(945,885)],z+.2,z+1.9,GN,15)
    note('The lengths are only an illustration.')
def s08(b):
    t,bt,m,s,z=.2,cue(0,'This is called'),cue(1,'more pictures'),cue(1,'But each'),cue(2,'a new'); g=cue(0,'go through')
    for i in range(4): photo(90,205+i*170,210,i,ez(t+i*.15)); arrow((315,280+i*170),(470,470+i*50),g+i*.1,BL,6)
    with al(ez(bt)): box(76,192,238,690,None,YL,5,14)
    label(400,880,'a batch',bt+.2,'yellow',46,w=300) if 0 else label(330,235,'batch',bt+.2,'yellow',48,'l')
    bx(490,430,330,230,'engine','green',58,None,g-.3); 
    for i in range(4): pulse([(315,280+i*170),(470,470+i*50)],g+.6+i*.12,g+1.8+i*.12,BL,14)
    arrow((835,545),(960,545),m-.2)
    label(990,265,'pictures done in a second',m,'green',44,'l'); hb=lambda y,w,c,q: box(990,y,w*ez(q,.8),56,P[c][1],None,0,8)
    label(990,345,'one by one',m+.3,MUT,34,'l'); hb(365,340,'gray',m+.3); label(990,470,'together',m+.8,MUT,34,'l'); hb(490,680,'green',m+.8)
    label(990,630,'wait for one answer',s,'red',44,'l'); label(990,710,'one by one',s+.3,MUT,34,'l'); hb(730,200,'gray',s+.3); label(990,835,'together',s+1.6,MUT,34,'l'); hb(850,430,'red',s+1.6); mb=cue(1,'both matter')
    for Y,H in ((225,345),(590,330)):
        with al(ez(mb+(0 if Y<300 else .8))): box(965,Y,865,H,None,YL,5,14)
    label(1800,630,'measure both',cue(1,'so measure'),'yellow',40,'r'); [(pulse([(315,280+i*170),(470,470+i*50)],m+.5+k*2.6+i*.1,m+1.5+k*2.6+i*.1,BL,14),pulse([(835,545),(960,545)],m+2+k*2.6+i*.1,m+2.6+k*2.6+i*.1,BL,14)) for k in range(6) for i in range(4) if m+3+k*2.6<z]
    with al(ez(z)): box(480,420,350,250,None,RD,7,16); text(655,750,'new card?',48,TX['red'],1,an='c')
    note('The lengths are only an illustration.')
def s09(b):
    u,v,o,p=cue(0,'By default'),cue(0,'one version'),cue(1,'And only'),cue(1,'so a bad')
    chip(150,250,230,230,.1,1,'gray'); label(265,560,'new card',.3,INK,42); chip(150,620,230,230,u,u+1,'green'); label(265,905,'card it was built for',u+.3,'green',40,w=430)
    bx(660,340,340,170,'engine','green',56,None,.4); cross(532,425,.9); arrow((645,425),(420,425),.6,MUT,6)
    arrow((760,525),(430,720),u+.5,GN,8); label(840,690,'one type of card',u+.8,'green',42,'l') if G.T<o-.1 else None; label(840,750,'one version of TensorRT',v,'green',42,'l') if G.T<o-.1 else None
    person(1580,350,60,o,'green'); label(1580,540,'someone you trust',o+.3,'green',42,w=480); arrow((1430,400),(1030,425),o+.5,GN,7)
    person(1580,680,60,p,'red'); label(1580,868,'a stranger',p+.2,'red',42,w=480); arrow((1430,690),(1030,480),p+.4,RD,7); cross(1230,585,p+.9)
def s10(b):
    f,j,e,r=cue(0,'It picks'),cue(0,'and joins'),cue(1,'The result'),cue(1,'The robot')
    label(90,240,'once',.1,'yellow',46,'l')
    for i in range(5):
        x=lerp(LX(i),LX(2)-(2-i)*284 if i<3 else LX(i),ez(j,.9)); bx(x,270,284,130,f'layer {i+1}','orange',42,None,.1+i*.1)
        with al(ez(f+i*.15)): box(x+3,273,278,124,None,GN,5,12)
    with al(ez(j+.6)): box(220,258,872,154,None,YL,6,16)
    arrow((960,425),(960,510),e-.2); bx(720,525,480,150,'engine','green',62,None,e)
    label(90,650,'again and again',r,'green',46,'l'); robot(960,800,170,r+.2)
    for i in range(5):
        k=r+.5+i*.4; photo(90+i*150 if i<4 else 0,730,140,i,ez(k) if i<4 else 0); photo(1190+i*150 if i<4 else 0,730,140,i,ez(k+.5) if i<4 else 0,True)
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s02': [(130, 340, 330, 150, 0, 4.3)], 's03': [(90, 872, 1729, 0, 1, 10.2), (90, 215, 284, 130, 2, 5.1)], 's08': [(90, 904, 900, 0, 0, 4.5)], 's09': [(660, 340, 340, 170, 1, 2.3)]}
moves(globals(),MOVE)
