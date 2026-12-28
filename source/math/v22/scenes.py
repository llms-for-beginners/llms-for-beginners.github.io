import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one picture all the way through: left the sunny town, right the half-and-half town. purple = chances, red = surprise, yellow = extra surprise and KL, blue = old model, orange = new model, green = reward
META={'s00':(-1,'','Title'),'s01':(0,'The idea','Two towns'),'s02':(1,'Surprise','One day'),'s03':(1,'Entropy','The average surprise'),'s04':(1,'Entropy','Sure, or undecided'),'s05':(2,'KL divergence','You move to the other town'),'s06':(2,'KL divergence','The old model and the new one'),'s07':(2,'A leash','Not too far away'),'s08':(3,'Section 4','A leash that adjusts itself'),'s09':(3,'Section 6.1','Another way: clipping'),'s10':(3,'Section 5','A bonus for entropy'),'s11':(4,'In short','What to remember')}
FIG={'s08':'Drawn from Equation 8','s09':'Drawn from Table 1 and Figure 1','s10':'Drawn from Equation 9'}
CH=['The idea','The rule','A closer look','In the paper','In short']
CLOUD='#7F8CA0'; LX,RX=480,1440; ln=math.log
DAYS=((0,0,0,0,0,0,1,0,0,0),(0,1,1,0,1,0,0,1,0,1))   # 1 = rain
SUR=lambda p:-ln(p)
def sky(x,y,r,rain,a=1):
    with al(a):
        if not rain:
            dot(x,y,r,P['yellow'][1])
            for k in range(8): a_=k*math.pi/4; line([(x+math.cos(a_)*r*1.3,y+math.sin(a_)*r*1.3),(x+math.cos(a_)*r*1.65,y+math.sin(a_)*r*1.65)],P['yellow'][1],max(3,r*.13))
        else:
            dot(x-r*.55,y,r*.6,CLOUD); dot(x+r*.55,y,r*.65,CLOUD); dot(x,y-r*.4,r*.72,CLOUD)
            for k in range(3): line([(x-r*.6+k*r*.6,y+r*.85),(x-r*.75+k*r*.6,y+r*1.5)],P['in'][1],max(3,r*.13))
def poly(Q,c):
    if kit.G.probe or kit.G.alpha<=.003: return
    kit.ctx.new_path(); [kit.ctx.line_to(*q) for q in Q]; kit.ctx.close_path(); kit.src(c); kit.ctx.fill()
def house(x,y,w,c='#4A5160',roof='#77808E'):
    "a house, y = the ground"
    h=w*.7; box(x-w/2,y-h,w,h,c,None,0,4); poly([(x-w*.62,y-h),(x,y-h-w*.5),(x+w*.62,y-h)],roof); box(x-w*.3,y-h*.72,w*.2,w*.2,P['yellow'][1],None,0,3); box(x+w*.06,y-h*.62,w*.22,h*.62,'#2A303B',None,0,3)
def town(x,y,t,k=1.0):
    with al(ez(t)):
        for dx,w in ((-190,110),(-55,140),(100,120),(215,95)): house(x+dx*k,y,w*k)
        line([(x-300*k,y),(x+300*k,y)],MUT,5)
def split(x,y,w,h,p,t=-9):
    "chances as one bar: yellow part sun, blue part rain"
    with al(ez(t)):
        box(x,y,w*p-3,h,P['yellow'][1],None,0,6); box(x+w*p+3,y,w*(1-p)-3,h,P['in'][1],None,0,6)
def days(k,x,y,r,dx,dy,t,every,cols=5):
    for i,d in enumerate(DAYS[k]): sky(x+(i%cols-(cols-1)/2)*dx,y+(i//cols)*dy,r,d,ez(t+i*every))
def s00(b):
    T(b,['Entropy and KL divergence:','undecided, and drifted off'],22,'Learning from feedback','1707.06347','cs234.stanford.edu')
    sky(1360,430,50,0); sky(1590,430,50,1); house(1360,680,130); house(1590,680,130); line([(1240,680),(1710,680)],MUT,5)
def s01(b):
    t,u=cue(0,'In the first'),cue(0,'In the second'); town(LX,820,.1); town(RX,820,.4)
    days(0,LX,330,38,150,170,t,.2); days(1,RX,330,38,150,170,u,.2)
    g=cue(1,'Where is'); label(960,470,'?',g,'yellow',150)
    for x,q in ((LX,cue(1,'In the first')),(RX,cue(1,'In the second,'))):
        with al(ez(q)): box(x-385,250,770,320,None,TX['yellow'],4,24,[16,12])
    label(LX,900,'easy to guess',cue(1,"and you're nearly"),'out',52); label(RX,900,'you never know',cue(1,'you never'),'err',52)
def duo(x,p,rain,t,ts,y=790):
    "one kind of weather: its picture, its chance and its surprise"
    sky(x,315,42,rain,ez(t)); H=lambda v:v*150
    with al(ez(t)): line([(x-165,y),(x+165,y)],MUT,4); box(x-120,y-p*300*ez(t,.7),100,max(3,p*300*ez(t,.7)),P['p'][1],None,0,8); text(x-70,y+48,'chance',36,TX['p'],1,an='c')
    s=SUR(p)*150*ez(ts,.7)
    if ez(ts)>0:
        with al(ez(ts)): box(x+20,y-s,100,max(3,s),P['err'][1],None,0,8); text(x+76,y+48,'surprise',36,TX['err'],1,an='c')
def s02(b):
    a,c=cue(0,'another sunny'),cue(0,'But a rainy'); r=cue(1,'So the rule'); o=cue(1,'In the other'); e=cue(1,'Each one')
    line([(960,230),(960,850)],LINE,4,ez(.1))
    duo(290,.9,0,.1,cue(0,'surprises nobody')); duo(690,.1,1,c,cue(0,'is a big'))
    if G_()<o: 
        with until(o): days(1,RX,330,38,150,170,-9,0); town(RX,790,-9)
    else: duo(1240,.5,0,o,e); duo(1640,.5,1,o+.5,e+.4)
    label(960,905,'the smaller the chance, the larger the surprise',r+.3,'yellow',50)
def many(k,x0,t,ta,every=.22):
    y=760; pr=(.9,.5)[k]
    for i,d in enumerate(DAYS[k]):
        x=x0+i*80; q=ez(t+i*every,.4); sky(x+25,825,20,d,q); s=SUR(1-pr if d else pr)*165*q; box(x,y-s,50,max(0,s),P['err'][1],None,0,6)
    line([(x0-20,y),(x0+790,y)],MUT,4,ez(t)); H=(pr*SUR(pr)+(1-pr)*SUR(1-pr))*165
    line([(x0-20,y-H),(x0+790,y-H)],TX['yellow'],8,ez(ta,.8),False,[18,14])
def s03(b):
    t=cue(0,'In the sunny'); l=cue(0,'So the average'); u=cue(1,'In the other'); h=cue(1,'So the average'); e=cue(1,'This average'); m=cue(2,'So high')
    line([(960,340),(960,850)],LINE,4); many(0,120,.1,l); many(1,1010,u,h)
    label(350,660,'average: low',l+.4,'yellow',48,w=420); pulse([(100,706),(910,706)],e+.6,e+2.4,TX['yellow'],16); pulse([(990,646),(1800,646)],e+.6,e+2.4,TX['yellow'],16); label(RX-10,600,'average: higher',h+.4,'yellow',48)
    label(960,280,'entropy = the average surprise',e,'yellow',62); label(RX-10,905,'hard to guess',m+.4,'err',50); label(LX+30,905,'easy to guess',m+.8,'out',50)
MV=((-1,0),(1,0),(0,-1),(0,1))
def move(x,y,k,c=INK,s=26):
    d=MV[k]; line([(x-d[0]*s,y-d[1]*s),(x+d[0]*s,y+d[1]*s)],c,9,1,True)
def moves(x0,V,t,c='p',base=720,H=360,w=120,gap=50,names=True,every=.12):
    "four moves of the game and the chance of each"
    line([(x0-20,base),(x0+4*(w+gap)-gap+20,base)],MUT,4,ez(t))
    for i,v in enumerate(V):
        q=ez(t+i*every)
        with al(q): box(x0+i*(w+gap),base-max(4,H*v*q),w,max(4,H*v*q),P[c][1],None,0,8); move(x0+i*(w+gap)+w/2,base+50,i) if names else None
SURE=(.03,.91,.03,.03); EVEN=(.25,)*4; ent=lambda V:sum(v*SUR(v) for v in V)
def meter(x,y,v,t,s,c='yellow',W=560,mx=1.4):
    "a lying bar: how high the entropy is"
    with al(ez(t)): box(x,y,W,44,LINE,None,0,10); text(x,y-20,s,44,TX[c],1)
    if G_()>t: box(x,y,max(6,W*v/mx*ez(t,.8)),44,P[c][1],None,0,10)
def s04(b):
    g=cue(0,'It gives'); s=cue(0,"If it's sure"); l=cue(0,'Then the entropy'); a=cue(1,'If all'); u=cue(1,'the model is'); h=cue(1,'and the entropy'); c=cue(2,'But training')
    line([(960,230),(960,900)],LINE,4,ez(.1)); X0,X1=165,1125
    q=ez(s,.8); q2=ez(c+.2,2.4); w=[lerp((.3,.35,.2,.15)[i],SURE[i],q) for i in range(4)]
    d=[lerp(EVEN[i],(.12,.5,.28,.1)[i],q2) for i in range(4)]
    if G_()>s: label(480,265,'sure',s,'p',54)
    moves(X0,w,g,H=380,every=.35); meter(X0,875,ent(SURE),l,'low entropy')
    if G_()>a-.1: moves(X1,d,a,H=380); meter(X1,875,ent(d),h,'high entropy' if G_()<c else 'entropy')
    label(1440,265,'undecided',u,'p',54) if G_()<c else label(1440,265,'after more training?',c,'yellow',54)
    if G_()<g+.2: pass
    with al(ez(.1)*(1-ez(a-.4))): box(1130,330,620,400,P['gray'][0],P['gray'][1],4,20); box(1160,640,560,14,MUT,None,0,4); box(1560,560,90,80,P['w'][1],None,0,6); [dot(1340+i*62,480,13,P['yellow'][1]) for i in range(4)]
    with al(ez(.1)*(1-ez(a-.4))): dot(1250,570,24,P['p'][1]); box(1222,598,56,42,P['p'][1],None,0,18)
def think(x,y,w,p,t):
    "what somebody expects: a thought bubble with the two chances"
    with al(ez(t)): box(x,y,w,120,NEU,MUT,3,40)
    split(x+35,y+38,w-70,44,p,t)
def s05(b):
    if G_()<b[1]-.05:
        g=cue(0,'You grew'); e=cue(0,'so you expect'); m=cue(0,'Now you move'); r=cue(0,'and the rain')
        town(LX-130,800,.1); town(RX+90,800,.1); line([(170,800),(1720,800)],MUT,5,ez(.1))
        for i,d in enumerate(DAYS[0][3:8]): sky(150+i*105,300,28,d,ez(.2+i*.05))
        for i,d in enumerate(DAYS[1][3:8]): sky(1330+i*105,300,28,d,ez(.3+i*.05))
        x=lerp(760,1190,ez(m,2.2)); person(x,712,44,g,'w'); label(x,880,'you',g+.2,'w',46)
        think(x-170,450,340,.9,e); label(x,420,'expects sun',e+.3,'w',42)
        for i in range(3): label(x-90+i*90,640,'!',r+i*.35,'err',64)
        return
    k,q=cue(1,'The people'),cue(1,"They're surprised"); y,x_=cue(1,"But you're"),cue(1,'This extra'); f,w,h=cue(2,'When your'),cue(2,'And the worse'),cue(3,'How does')
    for i,d in enumerate(DAYS[1]): sky(330+i*140,265,28,d,ez(b[1]+i*.05))
    p=lerp(.9,.5,ez(f,1.6)); p=lerp(p,.96,ez(w,3.4)) if G_()>w-.05 else p
    sc=500; H=SUR(.5)*sc; C=.5*SUR(p)*sc+.5*SUR(1-p)*sc
    person(210,490,48,k,'in'); label(210,628,'lives there',k+.2,'in',42); think(350,420,430,.5,k+.4)
    person(210,760,48,b[1],'w'); label(210,898,'you',b[1],'w',42); think(350,690,430,p,b[1])
    label(565,385,'expects',k+.5,INK,42)
    line([(870,425),(870,810)],MUT,4,ez(q)); box(873,435,H*ez(q,.8),90,P['err'][1],None,0,8); label(873,405,'average surprise',q,'err',44,'l')
    box(873,705,H*ez(y,.6),90,P['err'][1],None,0,8); X=(C-H)*ez(y+.5,.7)
    if X>1: box(873+H+3,705,X,90,P['yellow'][1],None,0,8)
    if G_()<f: label(873+H+90,670,'extra',y+.7,'yellow',44)
    s='KL divergence' if G_()<f else 'KL = 0' if G_()<w and G_()>f+1.2 else 'KL gets larger' if G_()>w else ''
    if s: label(1340 if G_()<f else 1220,870,s,x_ if G_()<f else f+1.2 if G_()<w else w,'yellow',60)
OLD=(.4,.3,.2,.1); NEAR=(.46,.29,.16,.09); FAR=(.95,.01,.02,.02); kl=lambda a,b_:sum(p*ln(p/q) for p,q in zip(a,b_))
def s06(b):
    o,n,k=cue(0,'Here are its'),cue(0,'and here are'),cue(0,'so KL is'); l,z,m=cue(1,'But a step'),cue(1,'Then KL'),cue(1,'and the model may'); q=ez(l+.3,1.4); N_=[lerp(a,c,q) for a,c in zip(NEAR,FAR)]
    X=150; base=760; line([(X-30,base),(X+1130,base)],MUT,4,ez(.1))
    for i in range(4):
        x=X+i*290; 
        with al(ez(.2+i*.1)): move(x+110,base+55,i)
        h=OLD[i]*430*ez(.3+i*.12); box(x,base-h,105,h,P['in'][1],None,0,8); h=N_[i]*430*ez(n+i*.12); box(x+113,base-h,105,h,P['w'][1],None,0,8)
    label(420,270,'old chances',o,'in',50); label(850,270,'new chances',n,'w',50)
    v=min(1,kl(OLD,N_)/1.55); hh=max(8,480*v)
    with al(ez(k)): line([(1450,base),(1750,base)],MUT,4); box(1520,base-hh,160,hh,P['yellow'][1],None,0,8); text(1600,base+62,'KL',56,TX['yellow'],1,an='c')
    if G_()<l: label(1600,700,'small',k+.2,'yellow',48)
    label(700,905,'the model may play much worse',m,'err',50); z2=cue(1,"So something")
    with al(ez(z2)): box(1490,base-505,220,505,None,TX['err'],6,14,[16,12])
    label(1430,520,'?',z2,'err',130)
def dog(x,y,k=1.0,c='w'):
    "a dog that runs to the right, y = the ground"
    f=P[c][1]; g=TX[c]; box(x-80*k,y-105*k,140*k,58*k,f,None,0,28*k); r=8*math.sin(kit.G.T*9)*k
    for i,dx in enumerate((-64,-40,24,46)): line([(x+dx*k,y-60*k),(x+dx*k+(r if i%2 else -r),y-6)],f,14*k)
    line([(x-76*k,y-92*k),(x-112*k,y-128*k)],f,13*k); dot(x+74*k,y-122*k,34*k,f); box(x+82*k,y-124*k,50*k,28*k,f,None,0,12*k); dot(x+130*k,y-116*k,7*k,BG); dot(x+84*k,y-130*k,5*k,BG); box(x+48*k,y-146*k,20*k,46*k,g,None,0,9*k)
def rope(x0,y0,x1,y1,sag,lw,t):
    Q=[(lerp(x0,x1,i/16),lerp(y0,y1,i/16)+sag*4*(i/16)*(1-i/16)) for i in range(17)]; line(Q,TX['yellow'],lw,ez(t,.7))
def s07(b):
    r,d,ba,l,o=cue(0,'The reward'),cue(0,'the new model'),cue(0,'that runs after'),cue(0,'The leash ties'),cue(0,'the old model'); f,g=cue(1,'The further'),cue(1,'So the goal'); p=cue(1,'minus a'); s=cue(1,'like a leash'); y=680
    line([(110,y),(1810,y)],MUT,5,ez(.1)); person(230,y-102,50,.1,'in'); label(230,y+60,'old model',o,'in',44)
    x=lerp(620,880,ez(d,1.4)); x=lerp(x,1290,ez(f,2.2))
    with al(ez(d)): dog(x,y,1.15)
    label(x,y+60,'new model',d+.2,'w',44); j=0
    q=ez(r,1.5); bxx=lerp(290,1700,q); byy=lerp(560,y-34,q)-1180*q*(1-q)
    if G_()<b[1]:
        for i in range(1,30):
            u=i/30
            if u<q: dot(lerp(290,1700,u),lerp(560,y-34,u)-1180*u*(1-u),5,MUT)
    with al(ez(r,.2)): dot(bxx,byy,34,P['out'][1])
    label(1700,y+60,'reward',r+1.2,'out',44)
    lw=9+13*(ez(s+.3,.9)-ez(s+1.7,.9)*.9); rope(290,y-60,x+58,y-105,lerp(50,8,ez(f,2.2)),lw,l); label((290+x)/2,y-150,'leash',l+.3,'yellow',46)
    with al(ez(f)): box(290,810,1000,40,LINE,None,0,10); text(290,900,'KL: how far it ran',42,TX['yellow'],1)
    if G_()>f: box(290,810,x-290,40,P['yellow'][1],None,0,10)
    formula(255,[('goal','gray'),'=',('reward','out'),'−',('strength','yellow'),'×',('KL','yellow')],g,110,56,every=max(.2,(p-g)/3))
    with al(ez(cue(2,"The hard"))): box(990,241,303,139,None,INK,5,16,[16,12])
def lane(y,x,t,lw,k,c,s,ts,tg=1000):
    line([(110,y),(1810,y)],MUT,5,ez(t)); person(230,y-82,40,t,'in')
    with al(ez(t)): dog(x,y,k); line([(tg,y+22),(tg,y-190)],TX['out'],6,1,False,[14,12])
    rope(278,y-48,x+50*k,y-92*k,6,lw,t); label(1370 if x<tg else 640,y-120,s,ts,c,50)
def s08(b):
    a,g,m,c=cue(0,'the strength'),cue(0,'There is a'),cue(0,'KL is measured'),cue(0,'and compared')
    if G_()<b[1]-.05:
        y=680; line([(110,y),(1810,y)],MUT,5); person(230,y-102,50,-9,'in'); dot(1700,y-34,34,P['out'][1]); label(1700,y+60,'reward',-9,'out',44); x=lerp(700,1290,ez(m-.6,1.2)); dog(x,y,1.15); rope(290,y-60,x+58,y-105,8,10,-9); label(230,y+60,'old model',-9,'in',44); label(x,y+60,'new model',-9,'w',44)
        formula(255,[('goal','gray'),'=',('reward','out'),'−',('strength','yellow'),'×',('KL','yellow')],-9,110,56)
        with al(ez(a)*(1-ez(g+.5))): box(990,241,303,139,None,INK,5,16)
        with al(ez(g)): line([(1000,y+(180*ez(c)) if G_()>c else y+20),(1000,y-215)],TX['out'],7,1,False,[14,12])
        label(1000,y-232,'target',g+.1,'out',48)
        box(290,800,(x-290)*ez(m,.8),40,P['yellow'][1],None,0,10); label(290,895,'measured KL',m+.2,'yellow',44,'l')
        with al(ez(c)): box(1004,800,max(0,x-1004),40,P['err'][1],None,0,10)
        label(1330,833,'too much',c+.3,'err',44,'l')
    else:
        f,s,n,h=cue(1,'Is the new'),cue(1,'Then the leash'),cue(1,'Is it very'),cue(1,'Then it gets')
        lane(500,1480,f,lerp(9,22,ez(s,.6)),.95,'yellow','strength × 2',s); lane(810,600,n,lerp(10,4,ez(h,.6)),.95,'yellow','strength ÷ 2',h)
        z=cue(1,'And what'); label(1370,890,'and entropy?',z,'yellow',54); label(1000,280,'target',b[1],'out',46); label(1480,570,'much too far',f+.4,'err',44); label(600,880,'very close',n+.4,'out',44)
def s10(b):
    a,z=cue(0,'A model may'),cue(0,'and always'); s,k,t=cue(1,'So the goal'),cue(1,'It keeps'),cue(1,'and the model goes'); st=(.3,.35,.2,.15); q=ez(a+.3,2); u=ez(k,1.5); V=[lerp(lerp(st[i],(.02,.94,.02,.02)[i],q),(.17,.5,.18,.15)[i],u) for i in range(4)]
    moves(200,V,.1,H=340,base=760,w=150,gap=60); 
    if G_()<b[1]-.05: label(1440,430,'always the same move?',z,'err',52,w=700)
    if G_()<b[1]-.05: meter(1160,560,ent(V),a,'entropy')
    else:
        meter(1160,560,ent(V),-9,'entropy'); label(1440,720,'still trying other moves',t,'out',50,w=720)
        for i in (0,2,3): x=200+i*210+75; arrow((x,380),(x,300) if 0 else (x,440),k,TX['yellow'],1) if 0 else None
        formula(245,[('goal','gray'),'=',('reward','out'),'+',('bonus','yellow'),'×',('entropy','yellow')],s,110,56,every=.35)
    z2=cue(1,"But the leash"); label(1440,850,'is the leash the best way?',z2,INK,50,w=720)
    if G_()>b[1]: note('The full equation also has a part that trains the model’s own estimate of future rewards.')
def s09(b):
    k,q,c,l,z=cue(0,"In the paper")+.3,cue(0,'another way'),cue(0,'Beyond'),cue(0,'a larger'),cue(1,'the new model')
    label(960,275,'scores in the paper’s tests',.1,INK,50); hbars([('KL leash',.74,'yellow',k,'0.74'),('clipping',.82,'out',q,'0.82')],325,420,1050,100,130,1,50,54)
    x0,x1,y0,m=700,1600,840,1130; line([(x0,y0),(x1,y0)],MUT,4,ez(c-.6)); line([(x0,y0),(m,y0-190)],P['out'][1],9,ez(c-.4,.7)); line([(m,y0-190),(x1,y0-190)],P['out'][1],9,ez(l,.9)); label(x0-25,y0-90,'reward',c-.4,'out',44,'r'); label((x0+x1)/2,y0+55,'how large the change is',c-.3,INK,42)
    with al(ez(c+.2)): line([(m,y0+8),(m,y0-215)],TX['yellow'],5,1,False,[14,12])
    label(m+30,y0-60,'no extra reward',l+.6,'yellow',46,'l'); pulse([(x0,y0),(m,y0-190),(m,y0-190)],z,z+1.8,TX['w'],20)
    note('Average scores, best setting of each (Table 1), without a bonus for entropy.')
def s11(b): short([('entropy: the average surprise','err',.1),('how undecided a model is','p',cue(0,'how undecided')),('KL divergence: the extra surprise','yellow',cue(0,'KL divergence is')),('how far the new model is from the old one','w',cue(0,'how far')),('a penalty on KL works like a leash','out',cue(0,'A penalty'))])
