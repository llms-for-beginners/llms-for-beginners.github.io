import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one question all the way through: 23 apples, 20 used, 6 bought (Figure 1 of the paper). blue = question, orange = the model, yellow = steps, green = right, red = wrong
META={'s00':(-1,'','Title'),'s01':(0,'The idea','A question about apples'),'s02':(1,'Right away','The answer at once'),'s03':(1,'Chain of thought','The steps first'),'s04':(2,'The prompt','Show it an example'),'s05':(3,'Section 3.3','Is it really the steps?'),'s06':(3,'Section 3.2','Small and large models'),'s07':(4,'In short','What to remember')}
FIG={'s03':'Drawn from Figure 1','s04':'Drawn from Figure 1','s05':'Drawn from Figure 5','s06':'Drawn from Figure 4'}
CH=['The idea','The rule','A closer look','In the paper','In short']
def apple(x,y,r,a=1):
    if a<=.01: return
    with al(a): dot(x-r*.28,y,r*.78,'#D9595E'); dot(x+r*.28,y,r*.78,'#D9595E'); line([(x,y-r*.55),(x+r*.1,y-r*1.15)],'#A9835A',max(3,r*.14)); dot(x+r*.42,y-r*.95,r*.22,'#63AF55')
def apples(x,y,s,t,used,new,every=.03):
    "23 apples in rows of ten. The two full rows are used at second `used`, six new ones join the last row at second `new`"
    r=s*.36
    for i in range(23):
        X,Y=x+(i%10)*s,y+(i//10)*s*1.15; a=ez(t+i*every,.3)
        if i<20:
            u=ez(used+(i%10)*.06+(i//10)*.3,.5); apple(X,Y-20*u,r,a*(1-u))
            with al(a*u*.5): dot(X,Y,7,MUT)
        else: apple(X,Y,r,a)
    for k in range(6): u=ez(new+k*.15,.4); apple(x+(3+k)*s,y+2*s*1.15-30*(1-u),r,u)
def question(t,y=205,parts=None):
    "our question as one strip. parts: times of its four pieces"
    p=parts or (t,)*4
    for (x,w,s),q in zip(((90,370,'23 apples'),(480,370,'20 used'),(870,370,'6 bought'),(1260,570,'how many now?')),p): bx(x,y,w,96,s,'in',46,None,q)
def s00(b):
    T(b,['Thinking step by step:','write it down first'],27,'Learning to reason','2201.11903','cs224n.stanford.edu')
    for i in range(3): x=1230+i*190; y=680-i*130; box(x,y,170,110,P['yellow'][0],P['yellow'][1],4,12); text(x+85,y+75,str(i+1),58,INK,1,an='c')
    apple(1700,345,52)
def s01(b):
    p=(.1,cue(0,'Twenty are'),cue(0,'Then six'),cue(0,'How many')); question(0,parts=p)
    u,n,e=cue(1,'First, you'),cue(1,'Then you'),cue(1,'So there are')
    apples(140,440,98,.4,u,n)
    if G_()>b[1]-.1:
        bx(1240,395,500,130,'1.  take away 20','yellow',50,None,u); bx(1240,555,500,130,'2.  add 6','yellow',50,None,n); label(1490,820,'9',e,'out',130)
    if G_()>e-.1:
        with al(ez(e)): box(82,608,950,122,None,TX['out'],5,18)
    z=cue(2,'But in'); label(560,850,'a model gets it wrong?',z,'err',54); q=cue(2,'How can'); pulse([(90,850-100),(1030,850-100)],q,q+2,TX['err'],15)
LX,LW=760,400
def layers(t,ps=()):
    "the model: a stack of layers. ps: seconds at which one run goes up through it"
    n=6; g=62
    for i in range(n):
        y=790-i*g; hot=max([max(0,1-abs((G_()-q)/1.1*n-i)/1.2) for q in ps if q<=G_()<q+1.6] or [0]); kit.G.log.append(round(hot,3))
        with al(ez(t+i*.08)): box(LX,y,LW,48,mix(P['w'][0],P['w'][1],hot),P['w'][1],3,8)
    label(LX+LW/2,890,'the model',t+.5,'w',46)
def s02(b):
    question(-9); L=b[1]; w=cue(0,'word by word'); f=cue(0,'For each word'); r=cue(0,'Here, it'); a,h,s,bad=cue(1,'So the answer'),cue(1,'The number'),cue(1,'twenty-seven'),cue(1,"That's wrong")
    runs=[f+.2,f+1.7,r+.6,s-1.4]; layers(.1,runs)
    path([(560,310),(560,560),(745,560)],w,TX['in'],7)
    label(650,540,'reads',w+.3,'in',42)
    arrow((1175,560),(1275,560),f+1.2,TX['w'],7)
    for k,(x,ww,wd,q) in enumerate(((1290,190,'The',f+1.4),(1290,190,'answer',f+2.9),(1290,190,'is',r+1.8))): bx(x+k*180,505,165,100,wd,'gray',34,None,q)
    with al(ez(h)): box(110,640,560,150,None,TX['yellow'],4,14,[14,10])
    y1=cue(2,'You could'); y2=cue(2,'write down the first')
    if G_()>y1:
        with al(ez(y1+.3)): box(110,640,560,150,'#22262F',P['gray'][1],4,14)
        label(390,765,'3 ?',y2+.3,'yellow',60)
    else: label(390,765,'never written down',h+.6,'yellow',44)
    label(390,700,'left after lunch:',h,'yellow',44)
    if G_()>L: bx(1420,650,270,150,'27','err',90,None,s); label(1555,865,'wrong',bad,'err',54)
def sheet(x,y,w,h,t):
    with al(ez(t)): box(x,y,w,h,'#22262F',P['gray'][1],4,14); [line([(x+30,y+h*k/4+2),(x+w-30,y+h*k/4+2)],LINE,3) for k in (1,2,3)]
def s03(b):
    u,l3,nx,six,nine,ans=cue(0,'and twenty were'),cue(0,'So three'),cue(1,'The next step'),cue(1,'and six new'),cue(1,'That makes'),cue(1,'And now'); st=cue(0,'There were')
    question(-9); apples(130,460,88,.1,u,six); sheet(1060,350,740,520,cue(0,"This time"))
    label(1130,458,'23',st,INK,72,'l'); label(1245,458,'− 20',u,INK,72,'l'); label(1440,458,'= 3',l3,'yellow',72,'l')
    label(1130,597,'3',nx+.3,'yellow',72,'l'); label(1205,597,'+ 6',six,INK,72,'l'); label(1360,597,'= 9',nine,'yellow',72,'l')
    path([(1530,474),(1530,502),(1150,502),(1150,528)],nx,TX['yellow'],6)
    label(1130,720,'The answer is 9.',ans,'out',60,'l')
    with al(ez(l3)*(1-ez(six,.3))): box(80,623,270,100,None,TX['yellow'],5,16)
    with al(ez(nine)): box(80,623,820,100,None,TX['yellow'],5,16)
    e,r,c,z=cue(2,'Each step'),cue(2,'can read'),cue(2,'These steps'),cue(2,'But how')
    for k,y in enumerate((434,582)):
        with al(ez(e+k*.4)): dot(1735,y,32,P['yellow'][1]); text(1735,y+15,str(k+1),42,BG,1,an='c')
    pulse([(1130,382),(1690,382)],r,r+1.1,TX['yellow'],14); pulse([(1200,532),(1690,532)],r+1.2,r+2.2,TX['yellow'],14)
    with al(ez(c)): box(1044,334,772,306,None,TX['yellow'],6,20)
    label(1430,835,'chain of thought',c+.3,'yellow',64)
    label(490,850,'how do you get it to write them?',z,INK,50)
def ball(x,y,r=20):
    dot(x,y,r,'#D7E25A'); line([(x-r*.55,y-r*.6),(x-r*.2,y),(x-r*.55,y+r*.6)],'#F6F8DC',3)
def tennis(x,y,t):
    "five balls and two cans of three"
    with al(ez(t)):
        for i in range(5): ball(x+i*50,y)
        for k in range(2): X=x+290+k*160; box(X-32,y-34,144,68,None,P['gray'][1],4,14); [ball(X+j*40,y) for j in range(3)]
def s04(b):
    p,t,q=cue(0,'Everything'),cue(0,'It starts with'),cue(0,'Then comes'); a,m=cue(1,'only shows'),cue(1,'So for the apples'); st,w,o=cue(2,'Now the example'),cue(2,'And the model'),cue(2,'Only the prompt'); g=G_(); two=g>b[2]-.05
    with al(ez(.1)): box(90,230,1010,670,NEU,P['in'][1],4,18)
    label(130,295,'the prompt',p,'in',50,'l')
    label(130,372,'example',cue(0,'You show'),'gray',42,'l'); tennis(400,358,t); label(1010,374,'= ?',t+.4,INK,50)
    if two: bx(130,425,560,100,'2 × 3 = 6,  5 + 6 = 11','yellow',44,None,st); 
    bx(720,425,340,100,'11','out',60,None,a if not two else -9)
    line([(130,575),(1060,575)],LINE,4,ez(q)); label(130,650,'our question',q,'in',42,'l')
    with al(ez(q+.3)):
        for i in range(5): apple(430+i*62,640,24)
        text(750,655,'…',50,INK,1)
    bx(130,695,930,170,'23 apples, 20 used, 6 bought.\nHow many now?','in',48,None,cue(0,'about the apples'))
    arrow((1115,565),(1205,565),m if not two else -9,MUT,7); bx(1220,480,230,170,'model','w',54,None,m if not two else -9); arrow((1460,565),(1535,565),m+.6 if not two else w,MUT,7)
    if not two:
        bx(1550,490,280,150,'27','err',90,None,m+1); label(1690,720,'just an answer',m+1.4,'err',38,w=290)
    else:
        for k,(s,c) in enumerate((('23 − 20 = 3','yellow'),('3 + 6 = 9','yellow'),('9','out'))): bx(1550,390+k*125,280,105,s,c,44 if k<2 else 64,None,w+.5+k*.6)
        label(1335,440,'not trained again',cue(2,"It wasn't"),'w',38,w=290)
        with al(ez(o)*(1-ez(b[3],.4))): box(120,415,580,120,None,TX['yellow'],6,16)
        z=cue(3,"But it doesn't"); label(1465,850,'with every model?',z,INK,50,w=700)
BX,BK=1230,8.6
def s05(b):
    "four ways to answer, and how many problems the largest model solves (Figure 5, PaLM)"
    t=(.1,b[1]+.2,b[2]+.1,b[3]+.1); r=(cue(0,'solves only'),cue(1,'The result'),cue(2,'Again'),cue(3,'solve many')); y0,g,h=300,152,108
    label(560,270,'what the model writes',.2,INK,44); label(1530,270,'problems solved',r[0]-.3,INK,44,w=600)
    for i in range(4):
        y=y0+i*g; q=t[i]
        def ans(x,qq): bx(x,y,250,h,'answer','gray' if i<3 else 'out',46,None,qq)
        def steps(x,qq): bx(x,y,560,h,'','yellow',40,None,qq); [label(x+(155,430)[k],y+68,('20 used: 3 left','6 bought: 9')[k],qq+.2+k*.5,INK,36,w=280) for k in range(2)]
        if i==0: ans(760,q); label(720,y+70,'no steps',cue(0,'Without'),'gray',44,'r')
        if i==1:
            w=cue(1,'just dots')
            with al(ez(q)): box(180,y,560,h,P['gray'][0],P['gray'][1],3,12)
            for k in range(9):
                with al(ez(w+k*.12,.2)): dot(225+k*59,y+h/2,10,INK)
            ans(760,w+1.3)
        if i==2: ans(180,cue(2,'gives the')); steps(450,cue(2,'and the steps'))
        if i==3: steps(180,cue(3,'with the steps')); ans(760,cue(3,'with the steps')+.8)
        v=(18,18,18,57)[i]; w_=v*BK*ez(r[i],.9)
        if w_>1: box(BX,y+14,w_,h-28,P[('gray','gray','gray','out')[i]][1],None,0,8)
    with al(ez(r[0]+.6)): line([(BX+18*BK,y0-5),(BX+18*BK,y0+4*g-25)],TX['yellow'],5,1,False,[12,10])
    z=cue(0,"That's the bar"); pulse([(BX+18*BK,y0-5),(BX+18*BK,y0+4*g-25)],z,z+1.8,TX['yellow'],16)
    f=cue(3,'in words'); f2=cue(3,'and come before')
    with al(ez(f)): box(168,y0+3*g-12,584,h+24,None,TX['yellow'],6,16)
    pulse([(200,y0+3*g-23),(1000,y0+3*g-23)],f2,f2+1.6,TX['yellow'],12)
    note('The largest model in this test, on math word problems. Bars read off Figure 5.')
def mstack(x,y,w,n,t):
    for i in range(n):
        with al(ez(t+i*.06)): box(x,y-(i+1)*30,w,23,P['w'][0],P['w'][1],3,5)
def s06(b):
    base=750; H=5.2; s,f,l,th=cue(0,"With small"),cue(0,'the steps didn'),cue(1,'With the largest'),cue(1,'With steps')
    def bar(x,v,c,t,n,pc,inside=False):
        hh=max(5,H*v*ez(t,.8))
        with al(ez(t,.3)): box(x,base-hh,160,hh,P[c][1],None,0,8)
        label(x+80,base-hh+(62 if inside else -18),pc,t+.4,BG if inside else c,54,w=230); label(x+80,base+52,n,t,c,40,w=230)
    line([(350,base),(830,base)],MUT,4,ez(.3)); mstack(110,base,190,3,.1); label(212,base+52,'small model',.5,'w',42,w=238)
    label(590,260,'math problems solved',.8,INK,46)
    bar(390,SM[0],'gray',s+.6,'no steps','5%'); bar(630,SM[1],'yellow',f+.3,'with steps','4%')
    label(590,440,'sounded fine,',cue(0,'They sounded'),INK,48); label(590,510,'but made no sense',cue(0,"but they didn"),'err',48,w=560)
    if G_()>l-.1:
        mstack(980,base,220,15,l+.2); label(1090,base+52,'largest model',l+.4,'w',42,w=290); line([(1260,base),(1800,base)],MUT,4,ez(l+.6))
        bar(1310,17.9,'gray',l+1.3,'no steps','18%'); bar(1580,56.9,'yellow',th,'with steps','57%',True)
        label(1390,560,'about 3 ×',cue(1,'three times'),'yellow',52,w=300)
        q=cue(2,"there's no"); e=cue(2,'can end in'); X=1580
        with al(ez(e)): box(X,base-H*100,160,H*43.1-6,None,P['err'][1],5,8,[14,10]); text(X+80,base-H*100+80,'still',44,TX['err'],1,an='c'); text(X+80,base-H*100+130,'wrong',44,TX['err'],1,an='c')
        z=cue(2,'And is it'); r_=cue(2,'So even'); pulse([(1562,base),(1562,base-H*56.9)],r_,r_+1.4,TX['err'],14); label(960,885,'no guarantee that the steps are right',q,'err',50) if G_()<z else (label(640,885,'is it really the steps?',z,'yellow',50),label(1360,885,'or just writing more?',cue(2,'Or just'),INK,50))
    note('PaLM with 8 and 540 billion parameters, on the math word problems of GSM8K (Table 2).')
SM=(4.9,4.1)
def s07(b): short([('small steps are easier than one big one','yellow',.2),('a model can write them down and build on them','w',cue(0,'A model can')),('an example in the prompt shows it how','in',cue(0,'An example')),('it helped large models, not small ones','out',cue(0,'In the paper'))])
