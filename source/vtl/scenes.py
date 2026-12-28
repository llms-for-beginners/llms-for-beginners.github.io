from more import *
import kit
T_=lambda:kit.G.T
# requests 1 to 5: blue, green, orange, purple, pink. Dark tile = reading, bright tile = writing
CH=['Overview','Batching','The limits','Overlap','Memory','Faster','Using it']
kit.SEC={0:'#DDE1E8',1:TX['blue'],2:TX['yellow'],3:TX['orange'],4:TX['purple'],5:TX['pink'],6:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Overview','Reading, then writing'),'s02':(1,'In-flight batching','A bus with open doors'),'s03':(2,'Scheduler','Who may get on?'),'s04':(2,'Scheduler','The next steps'),'s05':(2,'Chunked context','Cut long questions up'),'s06':(3,'Overlap scheduler','Never let the card wait'),'s07':(4,'KV cache','Notes in small blocks'),'s08':(5,'Quantization','Smaller numbers'),'s09':(5,'Speculative decoding','Guess ahead'),'s10':(6,'Quick start','Asking for answers'),'s11':(6,'In short','What to remember')}
FIG={}
RQ=['blue','green','orange','purple','pink']
def glow(x,y,w,h,t,d=1.6,c=INK):
    with al(ez(t,.4)*(1-ez(t+d,.4))): box(x,y,w,h,None,c,6,14)
def s00(b): title_slide(b[0],'TensorRT LLM',['Running large language models','fast on NVIDIA cards'],'From NVIDIA’s documentation','NVIDIA · read in December 2026',[('Docs','nvidia.github.io/TensorRT-LLM'),('Code','github.com/NVIDIA/TensorRT-LLM')])
def tile(x,y,w,h,c,t,bright=False,out=False):
    with al(ez(t,.35)): box(x,y,w,h,None if out else P[c][1] if bright else P[c][0],GRB if out else P[c][1],3,8,[9,7] if out else None)
def s01(b):
    r,w,g,s=cue(0,'First, it reads'),cue(1,'Then it writes'),cue(2,'So reading'),cue(2,'Writing is')
    label(90,300,'reading',r,'blue',54,'l'); label(90,570,'writing',w,'green',54,'l'); person(170,410,26,.2,'orange'); label(230,425,'your question',.3,'orange',36,'l',300) if T_()<r+.5 else None
    for i in range(10): tile(520+i*130,230,116,130,'blue',r+.5)
    for i in range(10): tile(520+i*130,500,116,130,'green',w+.6+i*.62,True)
    label(1165,425,'one token',cue(1,"It's called"),'yellow',44); glow(1032,492,132,146,cue(1,"It's called"),1.6,TX['yellow'])
    label(960,750,'a lot of work, once',g,'blue',50); label(960,830,'a little work, many times',s,'green',50)
    q=cue(2,"there's room"); glow(512,222,1302,146,g,1.6,TX['blue']); glow(512,492,132,146,s,1.6,TX['green'])
    k=cue(2,'But how'); [person(250+i*110,700,26,k+i*.35,c) for i,c in enumerate(('blue','pink','purple'))]
def bus(x,y,seats,door=0,w=900):
    "a bus from the side. seats: list of (color or None, opacity)"
    box(x,y,w,270,'#2C3340','#8893A5',5,34); box(x+w-130,y+40,100,110,'#17303F',BL,4,12)
    for i,(c,a) in enumerate(seats):
        X=x+95+i*118; box(X-48,y+38,96,120,'#12151A','#596475',3,10)
        if c and a>0:
            with al(a): dot(X,y+82,25,P[c][1]); box(X-36,y+114,72,40,P[c][1],None,0,14)
    for X in (x+190,x+w-210): dot(X,y+275,50,'#8893A5'); dot(X,y+275,24,BG)
def s02(b):
    d,e,p=cue(0,'Then the doors'),cue(1,'After a while'),cue(1,'But the people'); o=cue(2,'Now let'); f,h=cue(2,'Whoever'),cue(2,'and somebody'); n=cue(2,'This is called')
    c6=['blue','green','orange','purple','pink','yellow']; late=T_()>o
    x=lerp(180,470,ez(d,3.2)) if T_()<e else 470+(lerp(0,60,ez(e,3))); x=lerp(x,500,ez(o-.3,.6))
    line([(90,592),(1830,592)],'#596475',6)
    S_=[]
    for i,c in enumerate(c6):
        a=ez(.2+i*.2)
        if i in (1,2,4,5): a*=1-ez(e+.3+[0,0,.4,0,.9,1.4][i],.6)
        S_.append((c,a))
    if late:
        S_=[(c,(1 if i in(0,3) else 0)*(1-(ez(f+.4) if i==0 else 0))) for i,c in enumerate(c6)]
        nw={0:('gray',h+.2),1:('red',h+.6),2:('gray',h+1),4:('red',h+1.4)}
        S_=[(nw[i][0],ez(nw[i][1])) if i in nw and T_()>nw[i][1]-.05 else s for i,s in enumerate(S_)]
    bus(x,310,S_)
    label(960,275,'doors shut',d+.5,'red',50) if not late else label(960,275,'doors open at every stop',o+.3,'green',50)
    t4=[h+.2,h+.6,h+1,h+1.4]
    for i in range(4):
        X=350+i*150
        with al(1-ez(t4[i])): person(X,730,36,(p-3.2 if 0 else p)+i*.25,['gray','red'][i%2])
    if not late: label(1000,765,'still waiting',p+1,'red',50,'l')
    else:
        with al(ez(f+.4)): person(1560,730,36,f+.4,'blue'); label(1480,765,'done',f+.4,'blue',50,'r')
        label(960,890,'in-flight batching',n,'yellow',60)
    q=b[3]; [person(350+i*150,730,36,q+i*.3,c) for i,c in enumerate(('orange','yellow','purple'))]
TX0,TW=430,117
def row(y,items,t,name,free=0,step=.09,h=120):
    "one step: 12 places. items: (request, number of tokens, writing?, time)"
    label(395,y+76,name,t,INK,46,'r')
    for j in range(12): tile(TX0+j*TW,y,TW-10,h,'gray',t+j*.02,out=True)
    x=0
    for r,n,w,tt in items:
        for j in range(n):
            tile(TX0+(x+j)*TW,y,TW-10,h,RQ[r-1],tt+j*step,w)
        with al(ez(tt+.1)): text(TX0+(x+.5)*TW-5,y+80,str(r),58,BG if w else INK,1,an='c')
        x+=n
Y=[230,420,610]
def key(t):
    for i in range(5):
        with al(ez(t+i*.12)): box(440+i*270,800,44,44,P[RQ[i]][0],P[RQ[i]][1],4,8)
        label(496+i*270,836,f'request {i+1}',t+i*.12,RQ[i],36,'l')
def s03(b):
    a,c=cue(0,'how many requests'),cue(0,'how many tokens'); s,q,f=cue(1,'a step has'),cue(1,'Requests one'),cue(1,'Both fit'); l,w=cue(2,'Two places'),cue(2,'But request'); n=cue(2,'What happens')
    for i in range(4): person(230+i*115,800,34,a+i*.2,RQ[i])
    label(405,700,'at most 4 requests',a,'yellow',48); 
    for j in range(12): tile(1010+j*66,752,58,90,'gray',c+j*.05,out=True)
    label(1400,700,'at most 12 tokens',c,'yellow',48)
    if T_()>s-.1:
        row(Y[0],[(1,5,0,q+.3),(2,5,0,q+1.3)],s,'step 1')
        glow(TX0+10*TW-8,222,2*TW+4,136,l,1.8,TX['yellow'])
        for j in range(4): tile(TX0+(10+j if j<2 else 10+j)*TW-(0 if 1 else 0),420,TW-10,100,'orange',w+.3+j*.1) if j<2 else None
        for j in range(2): tile(TX0+(8+j)*TW,420,TW-10,100,'orange',w+.3+j*.1)
        with al(ez(w+.4)): text(TX0+8.5*TW-5,488,'3',56,INK,1,an='c')
        label(TX0+8*TW-40,488,'has to wait',w+.6,'orange',48,'r')
    z=n; glow(330+0*n,222,-1,1,99); pulse([(420,600),(1820,600)],z,z+2,TX['yellow'],16)
    note('The example of NVIDIA’s documentation: at most 4 requests and 12 tokens. The length of request 3 is made up.')
def s04(b):
    w,g=cue(0,'Now requests'),cue(0,'So three'); o,f=cue(1,'One place'),cue(1,'so request five'); d,e=cue(2,'Then request'),cue(2,'and request five'); m,l=cue(3,'So reading'),cue(3,'But look')
    row(Y[0],[(1,5,0,-9),(2,5,0,-9)],-9,'step 1'); row(Y[1],[(1,1,1,w+.5),(2,1,1,w+1),(3,4,0,g+.2),(4,5,0,g+.9)],.4,'step 2')
    glow(TX0+11*TW-8,Y[1]-8,TW+6,136,o,1.6,TX['yellow']); 
    if T_()<e:
        with until(e): person(500,800,34,f,'pink'); label(580,830,'5 waits',f+.2,'pink',48,'l')
    if T_()>d-.1:
        row(Y[2],[(2,1,1,d+1.2),(3,1,1,d+1.4),(4,1,1,d+1.6),(5,4,0,e+.3)],d+.1,'step 3'); label(1800,850,'request 1 is done',d+.4,'blue',48,'r')
    label(440,800,'dark: reading',m,INK,46,'l'); label(440,865,'bright: writing',m+.6,INK,46,'l'); glow(TX0-8,Y[1]-8,2*TW+4,136,m+.4,1.4); glow(TX0-8,Y[2]-8,3*TW+4,136,m+1,1.4)
    glow(TX0+10*TW-8,222,2*TW+4,136,l,1.6,TX['yellow']); glow(TX0+10*TW-8,222,2*TW+4,136,l+2.6,1.6,TX['yellow'])
    note('The lengths of requests 3, 4 and 5 are made up. The rest follows NVIDIA’s example.')
def s05(b):
    c,p,r=cue(0,"A long question"),cue(0,'The first piece'),cue(0,'The rest'); n,s,v=cue(1,'This is called'),cue(1,'It also'),cue(1,'NVIDIA recomm')
    row(Y[0],[(1,5,0,-9),(2,5,0,-9),(3,2,0,p+.4)],-9,'step 1'); 
    row(Y[1],[(1,1,1,.4),(2,1,1,.5),(3,2,0,r+.3),(4,5,0,r+1)],-9,'step 2')
    u=ez(p,.9); 
    if T_()<p+.5:
        for j in range(4): tile(TX0+(4+j)*TW+(j>1)*40*ez(c+1.2),Y[2],TW-10,120,'orange',.5+j*.1)
        with al(ez(.6)): text(TX0+4.5*TW-5,Y[2]+80,'3',58,INK,1,an='c')
    line([(TX0+6*TW+15,Y[2]-30),(TX0+6*TW+15,Y[2]+150)],TX['yellow'],6,ez(c+1.4)*(1-ez(p)),False,[14,10]) if T_()<p+.4 else None
    label(TX0+11*TW,215,'first piece',p+.6,'orange',40); path([(TX0+11*TW,358),(TX0+11*TW,385),(TX0+3*TW,385),(TX0+3*TW,412)],r,TX['orange'],6)
    label(960,665,'chunking',n,'yellow',64)
    if T_()>s-.1:
        for j in range(9): tile(TX0+j*TW,740,TW-10,90,'orange',s+.3+j*.08)
        for j in (3,6): line([(TX0+j*TW-5,725),(TX0+j*TW-5,845)],TX['yellow'],6,ez(s+1.2+j*.1),False,[14,10])
        label(395,800,'long question',s+.4,'orange',46,'r')
        for k in range(3): glow(TX0+k*3*TW-8,732,3*TW+6,106,v-1.4+k*.9,.8)
    z=cue(2,'But what'); glow(TX0-12,Y[0]+122,12*TW+14,66,z,2,TX['yellow'])
    note('A simplified drawing. In the tool, a piece has to match the size of the memory blocks.')
def lane(y,L,t,c,st,s=None,h=100,x0=420,bright=False):
    for i,(x,w) in enumerate(L):
        q=t[i] if isinstance(t,list) else t+i*st
        with al(ez(q,.3)): box(x0+x,y,(w-8)*ez(q,.6),h,P[c][1] if bright else P[c][0],P[c][1],4,10)
        if s: 
            with al(ez(q+.2)): text(x0+x+w/2-4,y+h/2+16,s,44,BG if bright else INK,1,an='c')
def s06(b):
    j,w,t2=cue(0,'Who is done'),cue(0,'If the card waits'),cue(1,"That's like"); m=cue(1,'But you can'); o,r=cue(2,"That's what"),cue(2,'The next step'); x,n=cue(3,'The price'),cue(3,'But NVIDIA')
    if t2-.1<T_()<o-.1:
        with until(o-.1):
            with al(ez(t2)):
                line([(90,692),(1830,692)],'#596475',6); mv=lerp(300,760,ez(m+.4,3.6)); bus(mv,410,[(c,1) for c in ('blue','green','orange','purple','pink','yellow')])
                q=max(0,(T_()-t2)/.75); k=int(q)%6; X=mv+95+k*118; box(X-54,442,108,130,None,TX['yellow'],7,12)
            label(960,320,'tickets first, then drive',t2+.3,'red',52) if T_()<m else label(960,320,'check while driving',m+.2,'green',52)
            for i in range(5): line([(150+i*110-60*0,770+0*i),(210+i*110,770)],TX['green'],7,ez(m+.5+i*.3)); 
        return
    if T_()<t2:
        label(390,365,'card',.2,'blue',50,'r'); label(390,505,'processor',.4,'orange',50,'r')
        lane(300,[(0,330),(500,330),(1000,330)],[.3,w-.2,w+1.4],'blue',0,None,100); lane(440,[(330,170),(830,170)],[j,w+.8],'orange',0,None,100)
        label(960,720,'who is done?',j,'orange',56); label(960,800,'who comes next?',cue(0,'Who comes'),'orange',56)
        for i,xx in enumerate((750,1250)):
            with al(ez(w+.4+i*1.2)): box(xx,306,160,88,None,RD,5,10,[12,9])
        label(1000,610,'the card does nothing',w+.4,'red',50)
    else:
        label(395,275,'card waits',o,'red',46,'r'); lane(215,[(0,330),(500,330),(1000,330)],o,'blue',.1,None,80); lane(310,[(330,170),(830,170),(1330,90)],o+.2,'orange',.1,None,80)
        label(395,590,'overlap',r-.2,'green',50,'r'); lane(520,[(0,330),(330,330),(660,330)],r,'blue',.7,None,100); lane(635,[(330,170),(660,170),(990,170)],cue(2,'and the small'),'orange',.6,None,100)
        lane(520,[(990,330)],x,'pink',0,'extra',100)
        label(1420,480,'blue: card',o+.3,'blue',42,'r'); label(1830,480,'orange: processor',o+.6,'orange',42,'r')
        label(960,860,'no more waiting between steps',n,'green',54); glow(412,512,998,118,n,1.8,TX['green'])
        z=cue(3,"One more thing"); pulse([(420,765),(1800,765)],z,z+2,TX['yellow'],16)
    note('Lengths are an example, not measured.')
def blk(i): return 90+(i%8)*219,260+(i//8)*150
def s07(b):
    n,k,c=cue(0,'the model keeps'),cue(0,"They're called"),cue(1,'The memory for'); g=cue(1,'A request gets'); d=cue(1,"And when it's"); s=cue(2,'If two'); u=cue(2,'they can even'); z=cue(3,'But the model')
    if T_()<c-.1:
        with until(c):
            for j in range(3):
                for i in range(6):
                    tile(560+i*180,270+j*170,160,120,RQ[j],n+.3+j*.5+i*.1); 
                    with al(ez(n+.4+j*.5+i*.1)): [box(588+i*180,298+j*170+q*24,[95,70,85][q],11,P[RQ[j]][1],None,0,4) for q in range(3)]
                label(500,345+j*170,f'request {j+1}',.2+j*.25,RQ[j],48,'r')
            label(960,850,'notes: the KV cache',k,'purple',58)
        return
    own={0:0,1:1,2:0,3:2,5:1,8:2,9:0,11:1}; T0={0:0,1:.4,2:.9,3:1.3,5:1.7,8:2.1,9:2.5,11:2.9}
    for i in range(16):
        x,y=blk(i); tile(x,y,205,130,'gray',c+.1+i*.05,out=True)
        if i in own:
            r=own[i]; tt=g+.2+T0[i]*.8; a=1-ez(d+.6,.6) if r==1 else 1
            with al(a): tile(x,y,205,130,RQ[r],tt); [box(x+30,y+30+q*28,[140,100,120][q]*ez(tt+.2),13,P[RQ[r]][1],None,0,4) for q in range(3)]
    if T_()<s-.1: label(960,650,'request 2 is done: free blocks',d+.6,'green',50)
    else:
        L=[(330,'orange',3),(330+0,'pink',4)]
        label(300,680,'request 3',s,'orange',46,'r'); label(300,820,'request 5',s+.4,'pink',46,'r')
        for j,yy in enumerate((620,760)):
            tile(340,yy,205,100,'yellow',s+.6+j*.4,True); tile(560,yy,205,100,('orange','pink')[j],s+1+j*.4)
        label(442,900,'same start',s+1.2,'yellow',42)
        x,y=blk(3); tile(x,y,205,130,'yellow',u,True); path([(552,890-80) if 0 else (785,670),(1000,670),(1000,590),(x+102,590),(x+102,y+140)],u+.2,TX['yellow'],7); path([(785,810),(1000,810),(1000,670)],u+.6,TX['yellow'],7,False)
        label(1040,690,'one block for both',u+.8,'yellow',50,'l')
        q=cue(2,'Then this'); glow(x-8,y-8,221,146,q-.5,1.6,INK); [pulse([(785,670+j*140),(1000,670+j*140),(1000,590),(x+102,590),(x+102,y+140)],q+.6+j*.5,q+2.4+j*.5,TX['yellow'],16) for j in range(2)]
        q=z; label(1040,790,'the model: still large',q,'red',50,'l'); box(1040,820,780*ez(q+.3,1.2),60,GRB,None,0,8)
def s08(b):
    m,l=cue(0,'with more'),cue(0,'or with less'); h,f=cue(1,'With half'),cue(1,'On newer'); a=cue(2,'the answers')
    for i,v in enumerate(('0.73','−0.18','0.05','0.91','−0.64','0.27','−0.82','0.49')): label(190+i*220,290,v,.2+i*.3,'gray',46,w=210)
    for y,n,s,c,t in ((400,16,'0.7264','gray',m),(570,8,'0.73','pink',l)):
        label(330,y+76,s,t,c if c!='gray' else INK,60,'r')
        for j in range(n): tile(400+j*88,y,78,110,c,t+.2+j*.05,True)
    label(1150,647,'half the memory',h,'pink',54,'l'); glow(392,562,704,126,h,1.6,TX['pink'])
    label(330,810,'speed',f,INK,54,'r'); box(400,755,350*ez(f+.2,.6),40,GY,None,0,8); box(400,810,700*ez(f+.6,1.2),40,PK,None,0,8); label(1150,830,'up to twice as fast',f+1,'pink',54,'l')
    glow(392,392,1412,126,a-.4,1.2); glow(392,562,704,126,a+.6,1.4,TX['green'])
    q=cue(2,'But what if'); person(1700,625,34,q,'blue')
    note('16 bits next to 8 bits, on H100 cards and newer. NVIDIA: “minimal accuracy impact”. Numbers are examples.')
def s09(b):
    s,c,k=cue(0,'A small, quick'),cue(1,'The large'),cue(1,'It keeps'); g=cue(1,'and goes on'); n=cue(2,'So one step'); W=['on','the','red','mat']
    chip(110,250,120,120,s,None,'purple',4); chip(90,500,180,180,cue(1,'The large')-.1,None,'green',7)
    label(330,240,'the cat sat …',.2,INK,48,'l') 
    label(330,325,'small model',s,'purple',44,'l'); label(330,605,'large model',c,'green',44,'l')
    for i,w in enumerate(W): bx(680+i*290,265,270,110,w,'purple',54,None,s+1+i*.4)
    with al(ez(c+.5)): box(666,480,1168,170,None,GN,5,18); 
    for i in range(4): pulse([(815+i*290,385),(815+i*290,480)],c+.4,c+1.4,TX['green'],16)
    V=[('on','green'),('the','green'),('mat','yellow')]
    for i,(w,cc) in enumerate(V): bx(680+i*290,510,270,110,w,cc,54,None,(k+.2+i*.4) if i<2 else g)
    strike(1260,265,270,110,g-.2); strike(1550,265,270,110,g+.1)
    q=n; [glow(674+i*290,504,282,122,q+i*.5,1,TX['yellow']) for i in range(3)]; label(1250,740,'three words in one step',n+.3,'yellow',54)
    label(960,850,'speculative decoding',cue(2,'This is called'),'pink',58); z=cue(2,'And how'); pulse([(300,885),(1620,885)],z,z+1.6,TX['yellow'],16)
    note('The words are an example.')
def s10(b):
    r=cue(0,'First, you'); box(90,210,1230,690,CODE,LINE,3,14)
    L=[(270,'from tensorrt_llm import LLM',.3),(350,'llm = LLM(model="TinyLlama/TinyLlama-1.1B-Chat-v1.0")',r),(430,'prompts = [',b[1]+.1),(482,'    "Hello, my name is",',b[1]+.5),(534,'    "The capital of France is",',b[1]+.9),(586,'    "The future of AI is",',b[1]+1.3),(638,']',b[1]+1.5),(718,'for output in llm.generate(prompts):',b[2]+.1),(770,'    print(output.outputs[0].text)',b[2]+1)]
    for y,s,t in L:
        with al(ez(t)): text(130,y,s,30,'#F3EFF6',False,True)
    for i,(y,h,t,s,c) in enumerate(((312,54,r,'the model','blue'),(392,262,b[1],'your questions','yellow'),(680,108,b[2],'the answers','green'))):
        e=[b[1],b[2],b[2]+99][i]
        with al(ez(t)*(1-.6*ez(e))): box(102,y,1206,h,None,P[c][1],4,10)
        bx(1390,[270,460,660][i],440,120,s,c,48,None,t+.3)
        arrow((1380,[330,520,720][i]),(1318,[340,520,730][i]),t+.6,TX[c],6)
    pulse([(130,850),(1280,850)],cue(2,'The tool takes'),cue(2,'The tool takes')+1.8,TX['green'],16)
    note('NVIDIA’s quick-start example, shortened and simplified: settings are left out.')
def s11(b):
    t=[cue(0,'mix reading'),cue(0,'Do the small'),cue(0,'And hand out')]; N=['mix read and write','no waiting','small memory blocks']; C=['blue','orange','purple']
    for i in range(3):
        X=90+i*600
        with al(ez(.1+i*.15)): box(X,240,540,300,None,LINE,3,14)
        bx(X,570,540,120,N[i],C[i],48,None,t[i])
    for j in range(12):
        c,w=[('blue',1),('green',1),('orange',0),('orange',0),('purple',0),('purple',0),('green',1),('orange',1),('purple',1),('pink',0),('pink',0),('pink',0)][j]; tile(120+(j%6)*82,300+(j//6)*95,74,82,c,t[0]+.1+j*.08,w)
    for j in range(3):
        with al(ez(t[1]+.2+j*.3)): box(715+j*165,300,158,75,P['blue'][0],BL,4,8)
        with al(ez(t[1]+.5+j*.3)): box(715+j*165+(0 if j<3 else 0),395,100,75,P['orange'][0],OR,4,8)
    for j in range(8):
        tile(1320+(j%4)*122,300+(j//4)*100,112,88,'gray',t[2]+.1,out=True)
        if j in(0,1,3,6): tile(1320+(j%4)*122,300+(j//4)*100,112,88,['purple','yellow','purple','purple','','','purple'][j],t[2]+.4+j*.15,j==1)
    label(960,820,'something to do in every step',b[1]+.2,'green',58)
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s03': [(172, 890, 1652, 0, 1, 6.5)], 's05': [(90, 852, 1734, 0, 2, -0.8)], 's07': [(90, 902, 1738, 0, 3, -0.7), (90, 902, 1738, 0, 3, 5.0)], 's08': [(117, 872, 1681, 0, 1, 6.0)], 's11': [(90, 850, 1740, 0, 1, 1.7)]}
moves(globals(),MOVE)
