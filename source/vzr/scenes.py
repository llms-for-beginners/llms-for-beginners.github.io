import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
import random
# paper colors: blue = parameters, orange = gradients, green = optimizer states. yellow = look here and what the cards send; results: green = ZeRO, red = the earlier system
color('par','#1D2A47','#6F93D8','#9DB9EE'); color('gr','#40270F','#E09A60','#F4BC8C'); color('opt','#1E361B','#86B86B','#A9D690')
kit.FIGPRE='Paper: '
CH=['1 Memory','1 Three stages','5 How it works','5.4 A trillion','6 Extra savings','10 Results','10.4 In use','9 Limits']
kit.SEC={0:'#DDE1E8',1:TX['green'],2:BL,3:TX['purple'],4:TX['yellow'],5:TX['orange'],6:TX['pink'],7:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'The idea','Everyone carries everything'),'s02':(0,'Section 1','Where did all the memory go?'),'s03':(0,'Section 1','Copies of everything'),'s04':(1,'Section 1','Remove the copies'),'s05':(2,'Section 5','One slice each'),'s06':(2,'Section 5.3','Nobody has the whole model'),'s07':(3,'Section 5.4','Could a trillion fit?'),'s08':(4,'Section 6','The rest of the memory'),'s09':(5,'Section 10.2','Bigger and faster'),'s10':(5,'Section 10.3','More than expected'),'s11':(6,'Section 10.4','Around the model'),'s12':(6,'Section 10.6','Turing-NLG'),'s13':(7,'Limits','What’s left to solve'),'s14':(7,'In short','What to remember')}
FIG={'s02':'Sections 1 and 3','s13':'Sections 1 and 9','s04':'Figure 1','s07':'Table 1','s09':'Figure 2','s10':'Figure 3','s11':'Figure 4','s12':'Figure 5'}
X3=(360,960,1560); NM=(('par','parameters'),('gr','gradients'),('opt','optimizer states'))
def card(x,y,w,h,name,t,c='gray',below=False,a=1):
    "a graphics card: a chip with pins"
    with al(ez(t,.4)*a):
        n=max(4,int(w/70))
        for i in range(n):
            for Y in (y-13,y+h+1): box(x+w*(i+.5)/n-11,Y,22,12,P[c][1],None,0,3)
        box(x,y,w,h,NEU,P[c][1],4,14)
        if name: text(x+w/2,y+h+58 if below else y+48,name,38,INK,1,an='c')
def solid(x,y,w,h,c,a=1,r=8):
    with al(a): box(x,y,w,h,P[c][1],None,0,min(r,abs(h)/2+.1))
def ghost(x,y,w,h,c,a=1):
    with al(a): box(x,y,w,h,None,P[c][1],2.5,8,[9,8])
def frame_(x,y,w,h,t,c='yellow',lw=6,t1=None,dash=None):
    with al(ez(t,.4)*(1-ez(t1,.3) if t1 else 1)): box(x,y,w,h,None,TX[c],lw,16,dash)
def tent(cx,y,w,h):
    if kit.G.probe or kit.G.alpha<=.003: return
    poly([(cx-w/2,y+h),(cx,y),(cx+w/2,y+h)],P['opt'][1],P['opt'][0],3); poly([(cx-w*.13,y+h),(cx,y+h*.42),(cx+w*.13,y+h)],P['opt'][0],P['opt'][0],3)
def stove(cx,y,w,h):
    if kit.G.probe or kit.G.alpha<=.003: return
    box(cx-w/2,y+h*.45,w,h*.55,P['gr'][1],None,0,8); 
    for d in (-.25,0,.25): poly([(cx+d*w-13,y+h*.4),(cx+d*w,y),(cx+d*w+13,y+h*.4)],TX['yellow'],TX['yellow'],1)
    dot(cx,y+h*.73,h*.14,P['gr'][0])
def map_(cx,y,w,h):
    if kit.G.probe or kit.G.alpha<=.003: return
    q=w/3; [poly([(cx-w/2+i*q,y+(12 if i%2 else 0)),(cx-w/2+(i+1)*q,y+(0 if i%2 else 12)),(cx-w/2+(i+1)*q,y+h-(12 if i%2==0 else 0)+(12 if i%2==0 else 0)-(12 if i%2 else 0)),(cx-w/2+i*q,y+h-(0 if i%2 else 12))],mix(P['par'][1],BG,.18*(i%2)),P['par'][0],3) for i in range(3)]
    line([(cx-w*.38,y+h*.68),(cx-w*.1,y+h*.35),(cx+w*.12,y+h*.6),(cx+w*.36,y+h*.3)],INK,4)
def pack(cx,y,w,h,t,items=((-9,1),)*3):
    "a backpack with tent, stove and map. items: (time it goes in, how visible) for each"
    with al(ez(t,.4)):
        path([(cx-w*.28,y+6),(cx-w*.2,y-34),(cx+w*.2,y-34),(cx+w*.28,y+6)],-9,P['gray'][1],10,False)
        for s in (-1,1): box(cx+s*w/2-(24 if s<0 else 0),y+h*.5,24,h*.36,P['gray'][1],None,0,10)
        box(cx-w/2,y,w,h,P['gray'][0],P['gray'][1],5,46)
    for (q,a),f,yy,ww,hh in zip(items,(tent,stove,map_),(.06,.47,.74),(.78,.5,.52),(.38,.22,.2)):
        with al(ez(q,.5)*a): f(cx,y+h*yy-60*(1-ez(q,.5)),w*ww,h*hh)
def stack3(x,y,w,H,a=(1,1,1),own=None,n=3,share=(0,0,0)):
    "one card's memory: optimizer states on top, then gradients, then parameters (12:2:2). share: 0 = full copy, 1 = only part `own` of n is left"
    yy=y
    for k,c,f in ((2,'opt',12),(1,'gr',2),(0,'par',2)):
        h=H*f/16-6; s=share[k]
        if a[k]>0:
            with al(a[k]):
                if s<=0: box(x,yy,w,h,P[c][1],None,0,8)
                else:
                    ww=w/n
                    for j in range(n):
                        if j==own: box(x+j*ww+2,yy,ww-4,h,P[c][1],None,0,8)
                        else: solid(x+j*ww+2,yy,ww-4,h,c,1-s); ghost(x+j*ww+2,yy,ww-4,h,c,.6*s)
        yy+=h+6
def names(y,t=(-9,-9,-9),xs=(300,760,1360),sz=44):
    for (c,n),x,q in zip(NM,xs,t): label(x,y,n,q,c,sz)
def s00(b): title_slide(b[0],'ZeRO',['Memory Optimizations Toward Training','Trillion Parameter Models'],'Samyam Rajbhandari, Jeff Rasley, Olatunji Ruwase, Yuxiong He','Microsoft · October 2019',[('Paper','arxiv.org/abs/1910.02054'),('Code','github.com/deepspeedai/DeepSpeed')])
def s01(b):
    q=(cue(0,'a tent'),cue(0,'a stove'),cue(0,'and a map')); th=cue(0,'So they'); f=cue(1,'so full'); m=cue(2,'they have'); s=cue(2,'Every card'); z=cue(2,'But what')
    if G_()<b[2]-.05:
        for i in range(3):
            person(X3[i],270,46,.05+i*.15,'purple'); pack(X3[i],440,330,440,.3+i*.15,[(t+i*.2,1) for t in q])
            for k in range(2): frame_(X3[i]-190,385,380,520,th+.2+i*.4,'yellow',6,b[1]-.2)
        for i in range(3): frame_(X3[i]-190,385,380,520,f+i*.15,'red',7)
        label(660,660,'full',f+.2,'red',60,w=220); label(1260,660,'full',f+.5,'red',60,w=220); pulse([(660,300),(960,400),(1260,300)],f+1.2,f+3,TX['red'],16)
    else:
        for i in range(3):
            card(X3[i]-190,250,380,520,f'card {i+1}',b[2]-.2+i*.15,below=True)
            with al(ez(s+i*.4)): stack3(X3[i]-160,280,320,466)
            label(X3[i],490,'?',z+i*.2,BG,130); 
        pulse([(X3[0],230),(X3[2],230)],m,m+1.8,TX['yellow'],15)
U_=1740/24
def bar3(t,y=300,h=170):
    for x0,w,c,q,s in ((0,3,'par',t[0],'3 GB'),(3,3,'gr',t[1],'3 GB'),(6,18,'opt',t[2],'18 GB')):
        k=ez(q,.8); box(90+x0*U_+2,y,(w*U_-4)*k,h,P[c][1],None,0,8)
        with al(ez(q+.5)): text(90+(x0+w/2)*U_,y+h/2+18,s,50,BG,1,an='c')
def s02(b):
    p,g,o,mo,al_,z=cue(0,'a huge set'),cue(1,'how each'),cue(2,'keeps notes'),cue(2,'they take up'),cue(3,'than the model'),cue(3,'And what'); gn=cue(1,'These are'); on=cue(2,'They are called'); pn=cue(0,'called param')
    with al(ez(.1)): box(86,296,1748,178,None,LINE,4,12)
    bar3((p-1.4,gn-.4,on-.2)); names(530,(pn,gn,on+.2),(200,440,1180),40)
    bx(100,620,195,120,'0.3','par',56,None,p); pulse([(92,385),(307,385)],p+2.4,p+4,INK,14)
    with al(1-ez(b[1]-.4,.3)): [bx(100+j*220,620,195,120,v,'par',56,None,p+j*.5) for j,v in ((1,'−1.2'),(2,'0.8'))]; pulse([(200,680),(200,480)],1.2,2.2,TX['par'],14)
    arrow((440,740),(440,620),g,TX['gr'],10); label(440,800,'change',g+.3,'gr',40)
    notebook(1080,590,210,230,o,'green',2)
    frame_(520,286,1320,198,mo,'yellow',7,b[3]-.2)
    line([(92,880),(1828,880)],INK,6,ez(b[3]+.3,1)); label(740,865,'24 GB for training',b[3]+.7,INK,46); line([(92,575),(305,575)],TX['par'],6,ez(al_))
    label(100,800,'3 GB alone',al_+.1,'par',38,'l',230); pulse([(92,880),(1828,880)],z,z+1.8,TX['yellow'],16)
    note('For a model with 1.5 billion parameters, trained with the Adam method.')
def s03(b):
    r,k,d,m,tb_,z=cue(0,'reads different'),cue(0,'keeps a full'),cue(0,"That's called"),cue(1,'More cards'),cue(1,'is too big'),cue(1,'How do you'); no=cue(1,"doesn't help")
    g=ez(tb_,.8)
    for i in range(6):
        t=.05+i*.15 if i<3 else m+(i-3)*.35; x=90+i*296
        with al(1-g): page(x+85,200,90,96,r+i*.2 if i<3 else t+.2,'yellow',3,i+1)
        card(x,330,260,420,f'card {i+1}',t,below=True)
        q=ez(k+i*.4 if i<3 else t+.3,.6); H=390*(1+.28*g)
        with al(q): stack3(x+20,737-H,220,H)
        with al(ez(tb_+.3)): box(x-6,318,272,444,None,TX['red'],6,16)
    names(880,(k,k+.3,k+.6),(300,700,1210)) if G_()<d else None
    if G_()>=d:
        names(880,xs=(300,700,1210)) if G_()<d else label(960,890,'data parallelism',d,'purple',56) if G_()<tb_-.1 else label(960,890,'still too big',no,'red',56)
    pulse([(90,310),(1830,310)],z,z+1.8,TX['yellow'],16)
def s04(b):
    if G_()<b[1]-.05:
        sh=(cue(0,'takes the tent'),cue(0,'one the stove'),cue(0,'and one the')); z=cue(0,'ZeRO does'); s0=cue(0,'could share')
        for i in range(3):
            person(X3[i],270,46,.05,'purple'); pack(X3[i],440,330,440,.05,[(-9,1 if k==i else 1-ez(sh[k],.5)) for k in range(3)])
            frame_(X3[i]-190,385,380,520,sh[i],'yellow',6,sh[i]+1.2)
            frame_(X3[i]-190,385,380,520,z+.3+i*.25,'green',6)
        return
    S=[ez(cue(1,'Every card keeps'),1),ez(b[2]+.9,1),ez(cue(3,'share out the par'),1)]; z=cue(3,"But the cards"); al1=cue(1,"That's already"); sm=cue(3,'Now every')
    for i in range(3):
        x=90+i*400; card(x,240,360,520,f'card {i+1}',b[1]-.2,below=True); stack3(x+30,268,300,470,own=i,share=(S[2],S[1],S[0]))
        frame_(x+22,260,316,364,al1+i*.15,'yellow',5,al1+1.8); frame_(x-14,214,388,624,sm+i*.3,'yellow',5)
    # how much one card holds
    v=lerp(lerp(lerp(120,31.4,S[0]),16.6,S[1]),1.9,S[2]); line([(1330,770),(1810,770)],MUT,4,ez(b[1])); h=480*v/120
    with al(ez(b[1]+.2)): box(1360,768-h,150,h,P['yellow'][1],None,0,6)
    label(1670,300,'one card holds',b[1]+.3,INK,38,w=300)
    vs=((b[1]+.3,b[2]+.9,'120 GB'),(S and cue(1,'Every card keeps')+.5,0,'31 GB'))
    s='120 GB' if S[0]<.5 else '31 GB' if S[1]<.5 else '17 GB' if S[2]<.5 else '2 GB'
    with al(ez(b[1]+.4)): text(1670,400,s,76,TX['yellow'],1,an='c')
    for k,(n,c) in enumerate((('optimizer states','opt'),('gradients','gr'),('parameters','par'))): label(1545,530+k*80,f'{k+1}  '+n,(b[1]+.6,b[2]+.4,b[3]+.4)[k],c,36,'l',290)
    note('Numbers for a model with 7.5 billion parameters on 64 cards. The drawing shows three.')
    for i in range(3): pulse([(90+i*400,860),(450+i*400,860)],z,z+1.6,TX['yellow'],14)
def tiles3(x,y,w,h,c,t,own=None,txt=True,lit=None):
    for j in range(3):
        with al(ez(t+j*.12)):
            k='yellow' if lit==j else c; box(x+j*w,y,w-10,h,P[k][0],P[k][1],3,8)
            if txt: text(x+j*w+(w-10)/2,y+h/2+14,str(j+1),40,INK,1,an='c')
def s05(b):
    o,g,a,n,se,no,z=cue(0,'in charge'),cue(1,'It collects'),cue(1,'adds them'),cue(1,'works out'),cue(2,'Then it sends'),cue(2,"That's no"),cue(2,'But what'); al_=cue(0,'every card still'); done=G_()>se+1
    for i in range(3):
        x=X3[i]-250; card(x,225,500,350,f'card {i+1}',.05+i*.12); tiles3(x+30,300,150,90,'par',al_+i*.55,lit=1 if done else None)
        frame_(x+24+i*150,293,152,104,o+i*.3,'yellow',6,g-.3)
        with al(ez(g-1.3+i*.15) if False else ez(b[1]-.2+i*.15)): 
            for j in range(3): box(x+30+j*150,430,140,90,P['gr'][0] if j!=1 else P['gr'][1],P['gr'][1],3,8)
        frame_(x+174,423,152,104,g+i*.2,'yellow',5,a)
        Q=[(x+250,530),(960+(i-1)*70,650)]; line(Q,TX['gr'],6,ez(g+.4+i*.25)*(1-ez(se-.2,.3)),True); [pulse(Q,g+.8+i*.25+r,g+1.8+i*.25+r,TX['gr'],14) for r in (0,1.1)]
    label(110,480,'',0) if False else None
    label(420,700,'gradients',b[1]+.2,'gr',44,w=220) if G_()<se-.1 else None
    with al(ez(a)): dot(960,700,48,P['yellow'][1]); text(960,723,'+',70,BG,1,an='c')
    arrow((960,752),(960,795),n-.1,TX['yellow'],6); bx(810,805,300,96,'new slice 2','yellow',44,None,n+.1)
    for i in range(3):
        x=X3[i]-250; R=[(800,853),(x+30+215,853),(x+245,590)] if i==0 else [(1120,853),(x+245,853),(x+245,590)] if i==2 else None
        if R: path(R,se+.1,TX['yellow'],7); pulse(R,se+.9,se+2.4,TX['yellow'],14)
    label(450,905 if False else 780,'same talking',no,'green',44,w=330) if False else label(1285,780,'as much talking as before',no,'green',38,w=470) if G_()>no-.1 else None
    for i in range(3): frame_(X3[i]-226,293,452,104,z+i*.2,'red',6)
    for k in range(3): pulse([(805,853),(445,853),(445,592)],se+2.3+k*1.7,se+3.9+k*1.7,TX['yellow'],14); pulse([(1115,853),(1475,853),(1475,592)],se+2.3+k*1.7,se+3.9+k*1.7,TX['yellow'],14)
def s06(b):
    w,ow,us,th,nx,half,ad,z=cue(0,'So they pass'),cue(0,'The owner'),cue(1,'They use'),cue(1,'and throw'),cue(1,'Then comes'),cue(2,'This takes'),cue(2,'But with every'),cue(2,'How far')
    if G_()<b[2]-.05:
        T0=((ow,th),(nx,nx+2.4),(nx+2.8,1e9))
        for i in range(3):
            x=X3[i]-230; card(x,230,460,470,f'card {i+1}',.05,'gray'); bx(x+40,310,380,110,f'slice {i+1}','par',46,None,.2+i*.2)
            with al(ez(w)): box(x+40,520,380,120,None,P['yellow'][1],3,12,[12,10])
            label(X3[i]-130,502,'in use',w+.2,'yellow',38)
            for k,(p,q) in enumerate(T0):
                frame_(X3[k]-198,302,396,126,p-.2,'yellow',6,q-.1) if i==0 else None
                Q=[(X3[k],425),(X3[k],460),(X3[i],460),(X3[i],518)]; path(Q,p,TX['yellow'],6) if p-.1<G_()<p+1.6 else None
                with al(ez(p+.8,.4)*(1-ez(q,.4))): box(x+46,526,368,108,P['par'][0],P['par'][1],3,10); text(X3[i],595,f'slice {k+1}',46,INK,1,an='c')
        label(960,800,'use it, then throw it away',us,INK,50); line([(330,860),(1590,860)],LINE,6,ez(us)); 
        for k,(p,q) in enumerate(T0): line([(330+k*420,860),(750+k*420,860)],TX['yellow'],9,ez(p+.8,1.2))
        return
    label(110,300,'talking',b[2],'yellow',48,'l'); 
    for i in range(2): box(420+i*300,245,290,90,P['gray'][1],None,0,8)
    q=ez(half+.4,.8); box(1020,245,290*q,90,P['yellow'][1],None,0,8); label(1340,307,'half as much again',half+.9,'yellow',44,'l',480)
    label(420,392,'the share of each card gets smaller',ad-.2,'par',42,'l')
    for r,n in enumerate((3,6,12,24)):
        t=ad+.2+r*.75; y=410+r*115; W=1300/n
        with al(ez(t)):
            for j in range(n): box(420+j*W,y,W-6,86,P['par'][1] if j==0 else P['par'][0],P['par'][1],2,min(8,W/6))
        label(380,y+60,f'{n} cards',t,INK,38,'r')
    pulse([(420,870),(1720,870)],z,z+1.8,TX['yellow'],16)
def s07(b):
    f,t,c,e,h,z=cue(0,'for a model'),cue(0,'Everything it'),cue(1,'But shared'),cue(1,'each part fits'),cue(1,'And about half'),cue(1,'What is this'); to=cue(0,'far too much')
    q=ez(t,1.4); x=90
    for w,c_ in ((12,'opt'),(2,'gr'),(2,'par')): box(x,300,(1740*w/16-6)*q,130,P[c_][1],None,0,8); x+=1740*w/16
    with al(ez(.1)): box(86,296,1746,138,None,LINE,4,12)
    label(960,265,'a trillion parameters',f,INK,52); label(740,382,'16,000 GB',t+1.2,BG,60)
    bx(1540,480,290,96,'one card','gray',42,None,to); pass
    label(1500,545,'too much for',to+.3,'red',44,'r')
    if G_()>c-.1:
        n=ez(c,2)*1024
        for i in range(1024):
            if i<n: box(90+(i%64)*14.2,620+(i//64)*16.5,11,13,P['opt'][1] if i%16<12 else P['gr'][1] if i%16<14 else P['par'][1],None,0,2)
        label(540,590,'1,024 cards',c+.6,INK,44)
    card(1120,640,680,190,None,e-.5); q=ez(e,.8); w=660*15.6/32
    for a,f_,c_ in ((0,12,'opt'),(12,2,'gr'),(14,2,'par')): box(1132+w*a/16,652,(w*f_/16-3)*q,166,P[c_][1],None,0,6)
    label(1132+w*6/16+0,752,'16 GB',e+.6,BG,48); label(1132+w+165,752,'free',h,INK,54); frame_(1132+w+6,652,660-w-10,166,h+.2,'yellow',6); pulse([(1140+w,890),(1790,890)],z,z+1.6,TX['yellow'],16)
    note('Calculated in the paper, with all three stages. A card of that time held 32 GB.')
def s08(b):
    T_=(.05,b[1]-.1,b[2]-.1); C=('purple','blue','green')
    sv,sa,sh,bu,gr,nw,ga,lo,z=cue(0,'Cards save'),cue(0,'they all save'),cue(0,'So ZeRO'),cue(1,'a place to'),cue(1,'It used to'),cue(1,'Now it'),cue(2,'they leave'),cue(2,'ZeRO keeps'),cue(2,"Then the")
    for i,(n,t,q) in enumerate((('saved results',T_[0],sv),('buffer',T_[1],b[1]+.4),('gaps',T_[2],ga))):
        x=90+i*590; 
        with al(ez(.05+i*.15)): box(x,205,560,640,None,LINE,3,18)
        with al(ez(t)): box(x,205,560,640,NEU,P[C[i]][1],3,18)
        label(x+280,275,n,q,C[i],46,w=500)
    q=ez(sh+.2,.9)
    for i in (0,1):
        y=325+i*235; card(130,y,480,185,None,sv+i*.2)
        for k in range(6):
            with al(ez((sv+.4 if i==0 else sa)+k*.12)*((1-q) if (k<3)!=(i==0) else 1)): box(152+k*74,y+40,64,105,P['purple'][1],None,0,8)
            with al(q if (k<3)!=(i==0) else 0): box(152+k*74,y+40,64,105,None,P['purple'][1],2.5,8,[9,8])
    label(370,815,'half each',sh+.8,'purple',42)
    g=ez(gr+.2,1.2)*(1-ez(nw+.1,.8)); hb=lerp(120,350,g); m=lerp(120,350,ez(gr+.2,1.2))
    if G_()>b[1]-.1:
        with al(ez(bu-.8)): box(720,740-m,210,m,P['par'][0],P['par'][1],3,10); box(990,740-hb,210,hb,P['blue'][1],None,0,10)
        label(825,800,'model',bu-.4,'par',40,w=220); label(1095,800,'buffer',bu-.2,'blue',40,w=220)
        frame_(980,608,230,142,nw+.8,'yellow',6)
    if G_()>b[2]-.1:
        q=ez(lo+.3,1.2); X=on=off=0; A=[(1,70),(0,55),(1,95),(0,40),(1,60),(0,75),(1,80)]; tot=sum(w for f,w in A if f)
        with al(ez(b[2]+.2)): box(1306,420,484,190,BG,GY,3,8)
        for f,w in A:
            if f:
                with al(ez(b[2]+.4+X*.002)): box(1312+lerp(X,on,q),426,w-4,178,GN,None,0,6)
                on+=w
            else:
                with al(ez(b[2]+.4)*(1-ez(ga-.4,.4))): box(1312+X,426,w-4,178,P['gray'][1],None,0,6)
                frame_(1312+X-2,420,w,190,ga+.2,'red',4,lo)
            X+=w
        with al(ez(lo+1.4)): box(1312+on+8,430,478-on-20,170,None,TX['yellow'],5,8)
        label(1550,690,'nothing fits',ga+.4,'red',44) if G_()<lo else label(1550,690,'one free space',lo+1.4,'yellow',44)
    pulse([(90,880),(1830,880)],z,z+2,TX['yellow'],16)
def s09(b):
    M=['1.5','8','40','60','80','100','120','140','170']; Z=[30.3,37,36,36.5,37.6,38.7,28.2,27,21]; B=[26.4,23.2,5,6.4,5.2,3.8,3.8,3.9,2.2]
    ty,ot,sm,ou,old,st,te,z=cue(0,'they compared'),cue(0,'the best system'),cue(1,'Small models'),cue(1,'But once'),cue(1,'the older system'),cue(1,'ZeRO stays'),cue(2,'about ten'),cue(2,'How does')
    x=lambda i:300+i*160; F=lambda v:800-v/42*500
    with al(ez(ou+.2)): box(x(2)-75,270,1130,530,'#2A2C36',None,0,12)
    label(x(5),310,'too big for one server',ou+.5,INK,42,w=900)
    with al(1-ez(b[1]-.3,.3)): bx(300,430,600,200,'ZeRO','green',56,'stages 1 and 2, plus savings',.9); bx(1000,430,600,200,'best before','red',56,'splits the model',ot+.2)
    line([(200,280),(200,800),(1760,800)],MUT,4,ez(.05,1)); label(110,250,'speed of each card',.4,INK,40,'l')
    label(960,912,'model size, in billions of parameters',3.2,INK,36)
    for i,m in enumerate(M): label(x(i),850,m,.9+i*.35,INK,40,w=150)
    pulse([(200,800),(1760,800)],ot+.6,ot+3,TX['yellow'],16); label(700,250,'ZeRO',ty-.2,'green',44); label(1050,250,'best system before',ot,'red',44)
    for D,c,t2 in ((Z,'green',st),(B,'red',old)):
        T0=[sm+.3+i*.4 for i in (0,1)]+[t2+(i-2)*.25 for i in range(2,9)]
        for i in range(8): line([(x(i),F(D[i])),(x(i+1),F(D[i+1]))],TX[c],7,ez(T0[i+1]-.1,.35))
        for i in range(9):
            with al(ez(T0[i],.2)): dot(x(i),F(D[i]),13,TX[c])
    line([(x(5),F(6.5)),(x(5),F(36))],TX['yellow'],8,ez(te-.4,.8),True); label(x(5)+24,F(18),'10 × as fast',te,'yellow',56,'l',420); frame_(x(5)-62,812,124,52,b[2]+.5,'yellow',5); pulse([(200,800),(1760,800)],z,z+2,TX['yellow'],16)
    note('Points read off Figure 2 by eye.',x=1420)
def s10(b):
    ex,gw,sh,rm,ef,z=cue(0,'You might'),cue(0,'But the speed'),cue(1,'every share'),cue(1,'So each card'),cue(1,'and works'),b[2]
    N=(64,128,256,400); Pf=(1.64,4.8,10,14.6); L=(1.64,3.28,6.56,10.25); F=lambda n,v:(lerp(230,1080,(n-40)/370),lerp(790,280,v/15.5))
    line([(180,270),(180,790),(1130,790)],MUT,4,ez(.05,1)); label(110,240,'speed',.3,INK,42,'l'); label(1130,845,'cards',.6,INK,40,'l')
    for i,n in enumerate(N): label(F(n,0)[0],845,str(n),.8+i*.2,INK,40,w=110)
    for V,c,t,d in ((L,'par',ex+.4,[14,14]),(Pf,'green',gw+.1,None)):
        Q=[F(n,v) for n,v in zip(N,V)]; curve(Q,TX[c],t,1.5,8,d)
        for i,p in enumerate(Q):
            with al(ez(t+i*.5,.2)): dot(*p,13,TX[c])
    label(F(400,0)[0]-70,F(0,9.0)[1]+85,'expected',ex+1.4,'par',42,w=300); label(620,F(0,13)[1],'measured',gw+1.2,'green',46)
    # one card: its share shrinks, more text fits in
    X=1290; card(X,330,480,440,None,b[1]-.1); h=lerp(370,110,ez(sh,1.2))
    with al(ez(b[1]+.2)): 
        yy=750-h
        for c,f in (('opt',12),('gr',2),('par',2)): box(X+24,yy,432,h*f/16-4,P[c][1],None,0,6); yy+=h*f/16
    label(X+240,280,'one card',b[1],INK,42)
    for i in range(3): page(X+40+i*140,360,120,150,rm+i*.45,'yellow',4,i)
    label(X+240,600,'more text',rm+.8,'yellow',48); label(X+240,850,'works more efficiently',ef+.1,'green',42,w=520)
    pulse([(110,890),(1810,890)],z+.1,z+1.7,TX['yellow'],16)
    note('A model with 60 billion parameters. Read off Figure 3 by eye.')
def s11(b):
    a,w,tr,o,zr,z=cue(0,"The model stays"),cue(0,'You put'),cue(0,'and train'),cue(1,'the cards soon'),cue(1,'trained a model'),cue(1,"And that was")
    for i in range(3): box(170,250+i*62,300,50,P['par'][0],P['par'][1],3,8)
    label(320,500,'the model',a-.2,'par',46); frame_(130,220,380,220,w+.2,'green',9); label(620,350,'ZeRO',w+.4,'green',64,'l'); frame_(90,205,1,1,1e9)
    arrow((850,330),(1090,330),tr,MUT,7); bx(1110,260,560,140,'train as usual','yellow',50,None,tr+.2); pulse([(130,470),(510,470)],a+.6,a+1.8,TX['par'],15)
    for i,(n,v,s,c,t) in enumerate((('without ZeRO',1.4,'1.4 billion','gray',o),('with ZeRO',13,'13 billion','green',zr))):
        y=590+i*130; label(430,y+62,n,b[1]+.2+i*.3,INK,44,'r'); box(470,y,1000*v/13*ez(t,1),94,P[c][1],None,0,8); label(490+1000*v/13,y+62,s,t+.8,c,48,'l')
    label(470,900,'largest model, in parameters',b[1]+.6,MUT,38,'l'); pulse([(470,840),(1470,840)],z,z+1.6,TX['yellow'],16)
    note('On 128 cards, without splitting the model itself.',x=1230)
def s12(b):
    t,s,l,p,z=cue(0,'Turing-NLG'),cue(0,'17 billion'),cue(0,'the largest'),cue(1,'It also'),cue(1,"The next")
    k=ez(b[1]-.2,.8)
    for i,(n,sz,c,q,v) in enumerate((('before',8.3,'gray',b[1]-.1,'8.3 billion'),('Turing-NLG',17,'green',.2,'17 billion'))):
        r=int(sz*6); x=(1130,230)[i] if True else 0; cols=10; x=lerp((1100,710)[i],(560,130)[i],k); u=lerp(48,34,k)
        m=ez(q if i==0 else .1,2)*r
        for j in range(r):
            if j<m: box(x+(j%cols)*u,790-(j//cols+1)*u,u-5,u-5,mix(P[c][0],P[c][1],.55+.45*random.Random(j).random()),None,0,6)
        label(x+cols*u/2,850,n if i else 'best before',t if i else q+.3,c if i else INK,46,w=420); label(x+cols*u/2,900,v,s if i else q+.5,INK,40,w=400)
    if G_()>b[1]-.3:
        F=lambda a,v:(lerp(1110,1640,a),lerp(790,290,(v-8)/6)); f=lambda e,s0:[F(.04+.96*i/50,e+3.6*math.exp(-i/50*9)+.9*math.exp(-i/50*2.6)) for i in range(51)]
        line([(1100,280),(1100,790),(1650,790)],MUT,4,ez(b[1])); label(1090,250,'errors',b[1]+.2,INK,42,'l'); label(1375,850,'time in training',b[1]+.4,INK,40)
        curve(f(9.2,0),TX['gray'],b[1]+.4,1.3,7); label(1655,F(1,9.25)[1]+4,'before',b[1]+1.4,INK,38,'l',190); curve(f(8.7,0),TX['green'],p+.9,1.6,8); label(1655,F(1,8.7)[1]+28,'Turing',p+2.2,'green',38,'l',190)
        note('Curves redrawn by eye from Figure 5.',x=1100)
    pulse([(710,880),(1190,880)],l,l+1.6,TX['green'],16); pulse([(130,210),(1700,210)],z,z+2,TX['yellow'],16)
def s13(b):
    f,tr,yr,s3,wo,la=cue(0,'It could fit'),cue(0,'but training'),cue(0,'more than a year'),cue(1,'the third stage'),cue(1,'The paper'),cue(1,'and leaves')
    if G_()<b[1]-.05:
        with al(ez(.05)): box(110,240,520,540,NEU,P['green'][1],4,18)
        for i in range(256):
            if i<ez(.3,1.5)*256: box(142+(i%16)*28.5,280+(i//16)*24,24,19,P[('opt','opt','opt','gr','par')[i%5]][1],None,0,3)
        label(370,735,'it could fit',f,'green',50); label(1250,275,'training: over a year',tr+.3,'red',52)
        for i in range(12): bx(740+(i%4)*262,320+(i//4)*160,242,140,str(i+1),'gray',50,None,tr+.5+i*.14) if False else None
        for i in range(12):
            x,y=740+(i%4)*262,320+(i//4)*160; a=ez(tr+.6+i*.1)
            with al(a): box(x,y,242,140,P['gray'][0],P['gray'][1],3,12); box(x,y,242,34,P['gray'][1],None,0,8)
            q=ez(yr+i*.22,.25)
            with al(q): line([(x+50,y+56),(x+190,y+122)],TX['red'],8); line([(x+190,y+56),(x+50,y+122)],TX['red'],8)
        label(1250,850,'12 months',tr+1.4,INK,44); return
    for i,(n,c,w) in enumerate((('optimizer states','opt','stage 1'),('gradients','gr','stage 2'),('parameters','par','stage 3'))):
        x=90+i*590
        if i<2: bx(x,300,560,240,n,c,50,None,b[1]-.2+i*.15)
        else:
            with al(ez(b[1]+.1)): box(x,300,560,240,None,P[c][1],4,12,[16,12]); text(x+280,438,n,50,TX[c],1,an='c')
        label(x+280,265,w,b[1]+i*.2,INK,46)
    label(665,640,'built and tested',b[1]+.7,'green',46); line([(90,570),(1240,570)],TX['green'],7,ez(b[1]+.6)); label(1550,640,'not built yet',s3+.6,'yellow',46)
    bx(1290,700,520,130,'savings worked out','yellow',44,None,wo+.2); frame_(1258,220,584,440,s3,'yellow',6); pulse([(1290,870),(1810,870)],la,la+1.6,TX['yellow'],16)
def s14(b): short([('usually: a copy of everything on every card','err',.2),('ZeRO shares out optimizer states','opt',cue(0,'ZeRO shares')),('and gradients','gr',cue(0,'the gradients')),('and parameters','par',cue(0,'and the parameters')),('the rest is sent when it’s needed','yellow',cue(0,'What a card'))])
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s08': [(90, 867, 1740, 0, 0, 3.9)], 's14': [(230, 860, 1460, 0, 0, 10.4)]}
moves(globals(),MOVE)
