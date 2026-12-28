import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one pair of answers all the way through, always at the left: A = better, green; B = worse, red. purple = reward model and chance, orange = the model, gray = its copy, yellow = gap and beta
META={'s00':(-1,'','Title'),'s01':(0,'The idea','One, or two?'),'s02':(1,'Reward model','From choices to scores'),'s03':(1,'Practice','And a trap'),'s04':(2,'DPO','The direct way'),'s05':(2,'DPO','After some training'),'s06':(2,'Beta','How far may it move?'),'s07':(3,'Section 1','Two ways to learn from pairs'),'s08':(4,'In short','What to remember')}
FIG={'s07':'Drawn from Figure 1'}
CH=['The idea','The rule','A closer look','In the paper','In short']
sg=lambda x:1/(1+math.exp(-x))
YA,YB,CHh=340,580,170
QA=('answer A','Hold it close. Is it hungry?'); QB=('answer B','Babies cry. That’s normal.')
def card(x,y,w,q,c,t,h=CHh):
    with al(ez(t)): box(x,y,w,h,P[c][0],P[c][1],4,14); text(x+30,y+50,q[0],34,TX[c],1); text(x+w/2,y+h*.68,q[1],fit(q[1],w-50,42,1),INK,1,an='c')
def cards(t=-9,ca='out',cb='err',x=90,w=600):
    card(x,YA,w,QA,ca,t); card(x,YB,w,QB,cb,t)
def hbar(x,y,w,c,t,h=70):
    w=w*ez(t,.7)
    if w>1: box(x,y,max(12,w),h,P[c][1],None,0,8)
def lens(cx,cy,r,s,blur,t,c='in'):
    "a lens with a letter of the eye chart in it, clear or blurred"
    with al(ez(t)):
        dot(cx,cy,r+12,P[c][1]); dot(cx,cy,r,P[c][0])
        if not blur: text(cx,cy+r*.45,s,r*1.25,INK,1,an='c')
        else:
            for k in range(8):
                with al(.17): text(cx+22*math.cos(k*.785),cy+r*.45+22*math.sin(k*.785),s,r*1.25,INK,1,an='c')
def s00(b):
    T(b,['Preference pairs and DPO:','which one is better?'],26,'Learning from feedback','2305.18290','cs224r.stanford.edu')
    lens(1330,560,130,'E',False,-9); lens(1650,560,130,'E',True,-9)
def s01(b):
    g=G_()
    if g<b[1]-.05:
        t=cue(0,'to grade'); h=cue(0,"That's hard"); lens(420,560,190,'E',True,.1)
        x0,x1,y=800,1780,560; line([(x0,y),(x1,y)],INK,8,ez(t,.8)); q=ez(t+.3)
        with al(q): [line([(lerp(x0,x1,i/9),y-22),(lerp(x0,x1,i/9),y+22)],INK,6) for i in range(10)]
        label(x0,y+95,'1',t+.4,INK,60); label(x1,y+95,'10',t+.8,INK,60)
        z=t+1.2; m=.5+.32*math.sin(max(0,G_()-z)*1.7)*(1-.5*ez(h,1))
        with al(ez(z)): dot(lerp(x0,x1,m),y,26,P['yellow'][1]); text(lerp(x0,x1,m),y-60,'?',90,TX['yellow'],1,an='c')
        label(1290,800,'hard to say',h,'err',56)
    elif g<b[2]-.05:
        u=cue(1,'one, or'); k=ez(b[1]-.05,.8); lens(600,510,190,'E',False,b[1]+.7); lens(lerp(420,1320,k),lerp(560,510,k),190,'E',True,-9)
        label(600,800,'1',u,INK,80); label(1320,800,'2',u+.5,INK,80); label(960,890,'easy',cue(1,"That's easy"),'out',56)
    else:
        q,w,p,n=b[2]+.1,cue(2,'A model writes'),cue(2,'People pick'),cue(3,"That's called")
        bx(410,225,1100,110,'How do I calm a crying baby?','in',52,None,q)
        for i,(z,c) in enumerate(((QA,'out'),(QB,'err'))):
            x=110+i*890; card(x,420,810,z,'gray',w+i*.9,200)
            if g>p: card(x,420,810,z,c,p+.5+i*.4,200)
            label(x+405,690,('better','worse')[i],p+.6+i*.4,c,56)
        with al(ez(n)): box(80,390,1760,340,None,TX['yellow'],5,20,[16,12])
        label(960,820,'a preference pair',n+.3,'yellow',60); z=cue(3,'But how'); pulse([(90,870),(1830,870)],z,z+2.2,TX['yellow'],14)
def plot(t,x0=1300,y0=760,x1=1790,y1=360):
    "the curve from gap to chance; its place never changes"
    return chart(x0,y0,x1,y1,'gap','chance that people pick A',t,None,[('50%',.5),('100%',1)])
def pts(F): return [F(i/50,.03+.94*sg(-5+10*i/50)) for i in range(51)]
def on(F,z): return F(.5+z/2,.03+.94*sg(5*z))
SA,SB=440,170
def gapmark(x,wa,wb,t):
    "yellow: the difference between two bars"
    with al(ez(t)): line([(x+wa,YA+130),(x+wa,YB+20)],TX['yellow'],4,1,False,[10,10]); line([(x+wb,YB+45),(x+wb,YB+20)],TX['yellow'],4); line([(x+wb,YB-20),(x+wa,YB-20)],TX['yellow'],8); line([(x+wb,YB-34),(x+wb,YB-6)],TX['yellow'],6); line([(x+wa,YB-34),(x+wa,YB-6)],TX['yellow'],6)
    label(x+(wa+wb)/2,YB-42,'gap',t,'yellow',42,w=260)
def s02(b):
    g=G_(); cards(.1 if g<1 else -9)
    if g<b[1]-.05:
        r,s,f=cue(0,'the reward'),cue(0,'and gives'),cue(0,'The better')
        for y in (YA,YB): arrow((700,y+85),(790,545+(y-460)*.2),cue(0,'It reads'),MUT,6); arrow((1150,545+(y-460)*.2),(1240,y+85),s,MUT,6)
        bx(800,455,340,180,'reward model','p',50,None,r)
        label(1530,300,'score',s+.2,'p',46); hbar(1260,YA+50,SA,'out',s+.3); hbar(1260,YB+50,SB,'err',s+.6)
        with al(ez(f)): box(1250,YA+38,SA+20,94,None,TX['yellow'],5,12)
    elif g<b[2]-.05:
        k=ez(b[1]-.05,.9); X=lerp(1260,740,k); a,c,n,l=cue(1,'the gap'),cue(1,'A curve'),cue(1,'No gap'),cue(1,'With a large')
        box(X,YA+50,SA,70,P['out'][1],None,0,8); box(X,YB+50,SB,70,P['err'][1],None,0,8); label(X+220,300,'score',-9,'p',46); gapmark(740,SA,SB,a)
        F=plot(c-.2); curve(pts(F),P['p'][1],c+.2,1.4,10)
        z=ez(l,1.2)*.62
        with al(ez(n)): dot(*on(F,z),20,TX['yellow'])
        label(1545,880,'no gap: a coin flip',n,'yellow',46,w=560) if g<l-.05 else label(1545,880,'large gap: almost sure',l+.6,'yellow',46,w=560)
    else:
        lo,a,bb=cue(2,'The loss'),cue(2,'If they picked A'),cue(2,'If they picked B')
        label(940,300,'chance',b[2]+.1,'p',46); label(1530,280,'loss: how wrong',lo,'err',46)
        for y,v,s,w,q in ((YA,.95,'if A is picked',30,a),(YB,.05,'if B is picked',480,bb)):
            box(740,y+50,400,70,None,P['p'][1],3,8); hbar(740,y+50,400*v,'p',b[2]+.2); label(1290,y+30,s,q,INK,42,'l'); hbar(1290,y+55,w,'err',q+.6); label(1290+w+18,y+105,('small','large')[y==YB],q+.9,'err',40,'l',150) if y==YA else label(1530,y+165,'large',q+.9,'err',40)
        z=cue(3,'After many')
        for i in range(15):
            with al(ez(z+i*.2,.3)): box(100+i*116,830,44,56,P['out'][0],P['out'][1],4,8); box(150+i*116,830,44,56,P['err'][0],P['err'][1],4,8)
def s03(b):
    g=G_()
    if g<b[1]-.05:
        w,s,h,z=cue(0,'It writes'),cue(0,'The reward model'),cue(0,'Answers with'),cue(0,'And then')
        bx(90,400,400,190,'model','w',62,None,.1); arrow((500,495),(690,495),w,MUT,7); page(710,390,250,210,w+.4,'gray',5); label(835,660,'an answer',w+.5,INK,46)
        arrow((980,495),(1170,495),s,MUT,7); bx(1190,400,400,190,'reward model','p',52,None,s+.2); arrow((1600,495),(1690,495),s+.7,MUT,7)
        hh=230*ez(s+.9,.7); box(1710,610-hh,90,hh,P['p'][1],None,0,8); label(1755,660,'score',s+1,'p',46,w=180)
        R=[(1755,690),(1755,820),(290,820),(290,604)]; path(R,h,TX['out'],8); label(1020,790,'high score: more likely',h+.4,'out',50)
        pulse(R,z,z+1.8,TX['yellow'],18); pulse([(495,495),(690,495)],z+1.9,z+2.6,TX['yellow'],18)
    elif g<b[2]-.05:
        o,s,d,n=cue(1,'Some answers'),cue(1,'get a high'),cue(1,"they're bad"),cue(1,'This is called')
        card(90,YA,600,QA,'gray',b[1]+.1); card(90,YB,600,('another answer','Great question! It always stops.'),'gray',o)
        label(970,300,'score',b[1]+.3,'p',46); label(1500,300,'people',b[1]+.8,INK,46); hbar(760,YA+50,300,'p',b[1]+.5); hbar(760,YB+50,440,'p',s)
        bx(1360,YA+25,280,120,'good','out',54,None,b[1]+1); bx(1360,YB+25,280,120,'bad','err',54,None,d); label(960,870,'reward hacking',n,'err',62); pulse([(760,YB+85),(1350,YB+85)],n+1.2,n+3,TX['yellow'],18)
    else: way(b,2)
    pulse([(300,905),(1620,905)],b[2]+6.0,b[2]+8.0,TX['yellow'],12)
WX=((90,300),(540,420),(1110,330),(1590,240))
def way(b,i):
    "the long way: pairs, reward model, practice, model. In the next scene, two of them are crossed out"
    y=430; h=260; t=(b[2]-.4,cue(2,'First you'),cue(2,'Then the'),cue(2,'has to')) if i==2 else (-9,)*4
    if i==2:
        for k in range(3): x,w=WX[k]; arrow((x+w+15,y+h/2),(WX[k+1][0]-15,y+h/2),t[k+1]-.1,MUT,7)
    for k,(s,c) in enumerate((('pairs','yellow'),('reward model','p'),('practice','gray'),('model','w'))): bx(WX[k][0],y,WX[k][1],h,s,c,56,None,t[k])
    if i==2: z=cue(2,'It would be simpler'); path([(240,y-15),(240,300),(1710,300),(1710,y-15)],z,TX['yellow'],8); label(975,280,'directly?',z+.4,'yellow',54)
# --- the model and its copy: for each answer, how likely it is. orange = now, gray = in the copy
A0,B0,A1,B1=250,330,430,150
GX=1580
def likely(tm,tc,q=0):
    for y,o,n in ((YA,A0,A1),(YB,B0,B1)): hbar(740,y+18,lerp(o,n,q),'w',tm,60); hbar(740,y+92,o,'gray',tc,60)
def gains(t,q=0,z=None):
    z=z or t+.8
    with al(ez(t)): line([(GX,330),(GX,770)],MUT,5)
    label(GX,300,'gain',t,'yellow',46)
    for y,v in ((YA,190),(YB,-190)):
        w=v*q
        if abs(w)>2: box(min(GX,GX+w),y+50,abs(w),70,P['out' if v>0 else 'err'][1],None,0,6)
        with al(ez(z)*(1-q)): dot(GX,y+85,34,P['yellow'][1]); text(GX,y+100,'0',42,BG,1,an='c')
def s04(b):
    g=G_()
    if g<b[1]-.05:
        n,s,p,d=cue(0,'direct preference'),cue(0,"There's no"),cue(0,'and no prac'),cue(0,'The model learns'); way(b,0); path([(240,415),(240,300),(1710,300),(1710,415)],-9,TX['yellow'],8)
        for k,q in ((1,s),(2,p)):
            x,w=WX[k]
            with al(ez(q+.3)*.65): box(x-4,426,w+8,268,BG,None,0,12)
            strike(x,430,w,260,q)
        label(975,280,'DPO',n,'yellow',60) if g>n-.05 else label(975,280,'directly?',-9,'yellow',54)
        label(960,800,'direct preference optimization',n,'yellow',56); pulse([(240,415),(240,300),(1710,300),(1710,415)],d,d+2.4,TX['yellow'],20)
        return
    cards(b[1]); m,c=cue(1,'how likely'),cue(2,'we make'); e=cue(3,'How much'); q=cue(3,"Let's call")
    label(740,300,'how likely',m,INK,46,'l'); likely(m+.2,c+.4)
    label(740,845,'model',m+.4,'w',46,'l'); label(930,845,'copy',c+.4,'gray',46,'l'); label(1060,845,'(never changes)',cue(2,'The copy never'),'gray',42,'l')
    for y in (YA,YB):
        with al(ez(e+(y==YB)*.5)*(1-ez(q+1.2))): box(725,y+4,380,162,None,TX['yellow'],5,12)
    gains(q,z=cue(3,'so both gains')); w=cue(3,'What does')
    for y in (YA,YB): label(GX+110,y+110,'?',w+(y==YB)*.4,'yellow',80)
    if g>q-1: note('In the paper’s formula, the gain is the logarithm of: how likely now, divided by how likely in the copy.')
def s05(b):
    g=G_(); cards(); u,d,o,p=cue(0,'It makes'),cue(0,'and the worse'),cue(0,'So one gain'),cue(0,"Now there's")
    if g<b[1]-.05:
        label(740,300,'how likely',-9,INK,46,'l'); label(740,845,'model',-9,'w',46,'l'); label(930,845,'copy',-9,'gray',46,'l')
        qa,qb=ez(u+.3,1.2),ez(d,1.2); hbar(740,YA+18,lerp(A0,A1,qa),'w',-9,60); hbar(740,YA+92,A0,'gray',-9,60); hbar(740,YB+18,lerp(B0,B1,qb),'w',-9,60); hbar(740,YB+92,B0,'gray',-9,60)
        ga,gb=ez(o,1),ez(cue(0,'and the other'),1); line([(GX,330),(GX,770)],MUT,5); label(GX,300,'gain',-9,'yellow',46)
        for y,w,q in ((YA,110*ga,ga),(YB,-110*gb,gb)):
            box(min(GX,GX+w),y+50,abs(w),70,P['out' if y==YA else 'err'][1],None,0,6)
            with al(1-q): dot(GX,y+85,34,P['yellow'][1]); text(GX,y+100,'0',42,BG,1,an='c')
        with al(ez(p)):
            for x,y0 in ((GX+110,YA+125),(GX-110,YB+45)): line([(x,y0),(x,YB-40 if x>GX else YB-40)],TX['yellow'],4,1,False,[10,10])
            line([(GX-110,YB-40),(GX+110,YB-40)],TX['yellow'],9)
        with al(ez(p)): box(GX-60,YB-76,120,62,BG,None,0,8)
        label(GX,YB-28,'gap',p,'yellow',46)
        return
    c,l,m,z=cue(1,'The same curve'),cue(1,'The larger'),cue(2,'So the model'),cue(2,"But it shouldn't"); k=ez(b[1]-.05,.9); X=lerp(GX,950,k); G2=170
    q=ez(l,2); w=lerp(110,G2,q); line([(X,330),(X,770)],MUT,5); label(X,300,'gain',-9,'yellow',46); box(X,YA+50,w,70,P['out'][1],None,0,6); box(X-w,YB+50,w,70,P['err'][1],None,0,6)
    with al(ez(b[1]+.8)): line([(X-w,YB-40),(X+w,YB-40)],TX['yellow'],9); box(X-60,YB-76,120,62,BG,None,0,8); text(X,YB-28,'gap',46,TX['yellow'],1,an='c')
    F=plot(c-.2); curve(pts(F),P['p'][1],c+.1,1.2,10)
    with al(ez(c+1)): dot(*on(F,lerp(.12,.62,q)),20,TX['yellow'])
    label(1300,880,'loss',l-.3,'err',46,'l'); hw=lerp(330,60,q)*ez(l-.3,.4); box(1430,842,hw,50,P['err'][1],None,0,8)
    label(500,870,'the model gives the scores itself',m,'w',46,w=800)
    pulse([(X,YB-41),(X+260,YB-41)],z,z+1.8,TX['yellow'],16)
def dog(x,y,t,c='w'):
    "a dog that looks to the right; x = its collar side at the back, y = ground"
    with al(ez(t)):
        k=P[c][1]; box(x,y-105,150,60,k,None,0,26)
        for d in (12,38,98,124): box(x+d,y-65,17,65,k,None,0,7)
        line([(x+8,y-90),(x-26,y-128)],k,13); box(x+118,y-160,74,64,k,None,0,20); box(x+170,y-134,48,32,k,None,0,12); box(x+126,y-170,20,50,P[c][0],None,0,9); dot(x+168,y-138,5,BG)
def leash(y,X,t,c,sag=0):
    "post = the copy, dog = the model"
    with al(ez(t)):
        line([(480,y),(1790,y)],LINE,6); box(560,y-190,34,190,P['gray'][1],None,0,8); dot(577,y-196,26,P['gray'][1])
        a,z=(594,y-150),(X+126,y-112); Q=[(lerp(a[0],z[0],i/20),lerp(a[1],z[1],i/20)+sag*4*(i/20)*(1-i/20)) for i in range(21)]
    dog(X,y,t)
    line(Q,TX['yellow'],7,ez(t+.3))
def s06(b):
    g=G_(); m,p,be=cue(0,'The dog is'),cue(0,'and the post'),cue(0,'A number')
    if g<b[1]-.05:
        Y=720; walk=ez(be,1.6); leash(Y,lerp(800,1300,walk),.1,'w',lerp(22,0,walk)); label(577,Y+70,'copy',p,'gray',50); label(lerp(890,1390,walk),Y+70,'model',m,'w',50); label(960,380,'beta: how long is the leash?',be+.2,'yellow',54)
        return
    x,r,s=cue(1,'The gap is'),cue(1,'If beta'),cue(1,'So the model'); k=ez(b[1]-.05,.8)
    formula(205,[('beta','yellow'),'×',('gap','yellow'),'→',('chance','p')],x,96,48,every=.5)
    for i,(t,q,h,G1) in enumerate(((r,s,'large beta',70),(cue(2,'If beta'),cue(2,'So the model'),'small beta',270))):
        y=560+i*310; label(90,y-120,h,t,'yellow',52,'l',330)
        a=cue(1,'a small gap') if i==0 else cue(2,'the gap has'); label(90,y-50,'gap',a,INK,40,'l'); box(185,y-80,G1*ez(a,.7),36,P['yellow'][1],None,0,6)
        if i==0: leash(lerp(720,y,k),lerp(1300,730,ez(q,1.5)),-9,'w')
        else: leash(y,lerp(730,1500,ez(q,1.6)),t+.3,'w')
    z=cue(2,"The paper"); pulse([(480,870),(1790,870)],z,z+2,TX['yellow'],14)
def bubbles(x,y,t):
    "a preference pair as in Figure 1: two answers, the better one marked"
    for i,c in enumerate(('out','err')):
        X=x+i*150
        with al(ez(t+i*.3)): box(X,y,130,110,P[c][0],P[c][1],4,16); line([(X+30,y+110),(X+22,y+138),(X+58,y+110)],P[c][1],5); [box(X+22,y+26+k*24,(86,86,56)[k],9,P[c][1],None,0,4) for k in range(3)]
def s07(b):
    Y,Z=300,640; p,r,w,s,z=cue(0,'The usual way'),cue(0,'trains a reward'),cue(0,'the model writes'),cue(0,'and gets'),cue(0,'again and')
    label(90,Y-20,'the usual way',p,'p',46,'l'); bubbles(90,Y+55,.1); arrow((390,Y+110),(490,Y+110),r+.6,MUT,7)
    bx(505,Y+30,370,160,'reward model','p',50,None,r); bx(1090,Y+30,280,160,'model','w',56,None,w)
    path([(1230,Y+200),(1230,Y+245),(690,Y+245),(690,Y+200)],w+.4,TX['w'],7); label(960,Y+230,'answers',w+.6,'w',42)
    path([(690,Y+20),(690,Y-20),(1230,Y-20),(1230,Y+20)],s,TX['p'],7); label(960,Y-36,'scores',s+.2,'p',42)
    pulse([(1230,Y+200),(1230,Y+245),(690,Y+245),(690,Y+200)],z,z+1.2,TX['yellow'],18); pulse([(690,Y+20),(690,Y-20),(1230,Y-20),(1230,Y+20)],z+1.2,z+2.4,TX['yellow'],18)
    d,o,f=b[1],cue(1,'from the'),cue(1,'to the finished')
    if G_()>d-.1:
        with al(ez(d)): line([(90,590),(1370,590)],LINE,4)
        label(90,Z+20,'DPO',d+.1,'yellow',50,'l'); bubbles(90,Z+75,o); line([(390,Z+130),(1070,Z+130)],TX['yellow'],9,ez(f-.2,.9),True); bx(1090,Z+50,280,160,'model','w',56,None,f+.3)
    if G_()>b[2]-.1:
        t,q,v=cue(2,'on summaries'),cue(2,'Another language'),cue(2,"DPO's summ"); e=cue(2,'with summaries')
        with al(ez(t)): box(1450,225,380,665,NEU,LINE,3,14); 
        label(1640,285,'summaries',t,INK,42,w=340); label(1640,874,'judge: a model',q,'gray',36,w=340)
        for y,s_,c in ((Y+30,'57%','p'),(Z+50,'61%','yellow')): label(1640,y+115,s_,v if y>500 else cue(2,'than the usual'),c,84)
        label(1640,560,'better than',e,'gray',38,w=340); label(1640,606,'a person’s',e,'gray',38,w=340)
        with al(ez(cue(2,'than the usual')+1.2)): box(1500,Z+72,280,112,None,TX['yellow'],5,14)
        note('Section 6.2. The best result of each way. The usual way here is PPO, a common method for the practice part.')
def s08(b): short([('picking the better of two is easy','in',.2),('the usual way: choices become scores first','p',cue(0,'The usual')),('DPO learns from the pairs directly','out',cue(0,'DPO learns')),('beta keeps the model close to its start','yellow',cue(0,'And beta'))])
