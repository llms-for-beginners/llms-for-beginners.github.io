import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one picture all the way through: the peg of a guitar. purple = ratio, yellow = limit, blue = score, green = good or gain, red = bad or loss, orange = the model
META={'s00':(-1,'','Title'),'s01':(0,'The idea','Tuning a guitar'),'s02':(0,'The idea','A model learns by trying'),'s03':(1,'The ratio','How big is a step?'),'s04':(1,'The limit','A good answer'),'s05':(1,'The limit','A bad answer'),'s06':(2,'Value network','Better than expected?'),'s07':(3,'Section 3','Both cases in the PPO paper'),'s08':(4,'In short','What to remember')}
FIG={'s07':'Drawn from Figure 1'}
CH=['The idea','The rule','A closer look','In the paper','In short']
ang=lambda r:math.radians(-90+(r-1)*150)
def arc(cx,cy,R,a,b,c,lw,dash=None): line([(cx+R*math.cos(ang(a+(b-a)*i/24)),cy+R*math.sin(ang(a+(b-a)*i/24))) for i in range(25)],c,lw,1,False,dash)
def peg(cx,cy,R,r,t,zone=None,scale=None,snap=0,col='p'):
    "a tuning peg seen from the side of its knob; the pointer stands at ratio r (1 = straight up). scale, zone: seconds when the scale and the limits appear"
    with al(ez(t)):
        dot(cx,cy,R*.62,P['w'][1]); dot(cx,cy,R*.5,P['w'][0]); a=ang(r)
        for s in(-1,1): dot(cx+s*R*.3*math.cos(a+math.pi/2),cy+s*R*.3*math.sin(a+math.pi/2),R*.17,P['w'][1])
        line([(cx,cy),(cx+R*.92*math.cos(a),cy+R*.92*math.sin(a))],TX[col],max(8,R*.07)); dot(cx,cy,R*.1,TX[col])
    if scale is not None:
        with al(ez(scale)):
            arc(cx,cy,R*1.08,.5,1.5,MUT,5)
            for v in (.5,1,1.5): line([(cx+R*q*math.cos(ang(v)),cy+R*q*math.sin(ang(v))) for q in(1.04,1.14)],MUT,5)
            text(cx,cy-R*1.22,'1',46,TX['p'],1,an='c')
    if zone is not None:
        with al(ez(zone)):
            arc(cx,cy,R*1.08,.8,1.2,TX['yellow'],12)
            for v in (.8,1.2): line([(cx+R*q*math.cos(ang(v)),cy+R*q*math.sin(ang(v))) for q in(.98,1.2)],TX['yellow'],8)
def guitar(t,cut=0,wob=0,tick=0):
    "neck, body and one string from the peg to the bridge. cut 0..1: the string snaps. wob: how far it swings"
    y=560
    with al(ez(t)):
        dot(1290,y,170,'#6B4420'); dot(1570,y,235,'#6B4420'); dot(1420,y,78,'#1B1410',None); box(470,y-34,800,68,'#3A2716',None,0,8)
        for i in range(7): line([(560+i*98,y-32),(560+i*98,y+32)],MUT,3)
        box(1660,y-75,34,150,'#2A1B0E',None,0,6)
        if cut<.02: line([(400+(1676-400)*i/40,y+wob*math.sin(math.pi*i/40)*math.sin(tick*38)) for i in range(41)],TX['in'],6)
        else:
            k=cut; line([(400,y),(560,y-30*k),(680,y-150*k),(620,y-210*k),(570,y-150*k)],TX['err'],6); line([(1676,y),(1500,y-40*k),(1330,y-170*k),(1390,y-240*k),(1450,y-180*k)],TX['err'],6)
def pluck(t):
    "swings after second t and calms down"
    g=lin(t,1.5); return 24*(1-g)*(0 if g<=0 else 1),g*1.5
def s00(b):
    T(b,['PPO:','a speed limit for learning'],25,'Learning from feedback','1707.06347','cs234.stanford.edu')
    peg(1480,500,190,1.12,-1,zone=-1,scale=-1)
def s01(b):
    p,l,q,m,ok=cue(0,'You turn'),cue(0,'pluck'),cue(0,'Then you'),cue(0,'until it'),cue(0,'sounds right'); big,sn,no=cue(1,'one big'),cue(1,'the string snaps'),cue(1,"Now there's")
    r=.7+.12*ez(p+.2)+.1*ez(q+.3)+.08*ez(m)+.55*ez(big+.3,.6); w1,t1=pluck(l); w2,t2=pluck(m+.5); w,t_=(w2,t2) if w2 else (w1,t1); c=ez(sn+.1,.35)
    guitar(.1,c,w,t_); peg(300,560,150,r,.1); label(300,790,'peg',.4,'w',46)
    if c<.02:
        with until(ok): label(880,400,'too low',l+.5,'in',54)
        with until(big): label(880,400,'in tune',ok,'out',58)
        label(880,790,'small turns',q+.5,'out',50) if G_()<big else None
    label(880,790,'one big turn',big,'err',50); label(1010,310,'snap!',sn+.3,'err',72); z=cue(1,'What does')
    with al(ez(no)): line([(700,520),(1180,520)],MUT,4,1,False,[10,14])
    label(300,860,'a model?',z,'yellow',50)
def s02(b):
    a,s,c,st=cue(0,'It writes'),cue(0,'the answer gets'),cue(0,'Then the model'),cue(0,'like one turn'); n,big,non,le=cue(1,'The next'),cue(1,'So if one'),cue(1,'write nonsense'),cue(1,'And then'); sm,h=cue(2,'So each step'),cue(2,"But first, you")
    y=430; bad=ez(non,.5)*(1-ez(sm,.5)); r=1+.08*ez(c+.3)+.42*ez(big+.5,.5)-.42*ez(sm,.6)
    bx(100,y-90,270,180,'model','w',56,None,.1); arrow((385,y),(525,y),a)
    with al(ez(a+.2)):
        box(540,y-110,420,220,P['gray'][0] if bad<.5 else P['err'][0],P['gray'][1] if bad<.5 else P['err'][1],3,10); text(750,y-52,'answer',36,MUT,2,an='c'); text(750,y+30,'the cat drank milk' if bad<.5 else 'milk the the milk',42,INK if bad<.5 else TX['err'],1,an='c')
    arrow((975,y),(1115,y),s); bx(1130,y-90,250,180,'9' if bad<.5 else '0','in',88,'score',s+.2)
    arrow((1395,y),(1500,y),c); peg(1650,y,130,r,c+.2); label(1650,y+165,'one step',st-.3,'w',44)
    path([(1650,650),(1650,740),(235,740),(235,545)],n,TX['w'],6); label(960,715,'the changed model',n+.5,'w',44)
    for q,cc in ((n+.8,'w'),(le+.2,'err')): pulse([(1650,650),(1650,740),(235,740),(235,545)],q,q+2,TX[cc],16)
    if G_()<b[2]-.05: label(960,860,'learns from nonsense',le+.3,'err',56)
    else:
        label(960,860,'small steps',sm+.3,'out',56) if G_()<h else label(960,860,'how big is a step?',h,'yellow',56)
        with al(ez(h)): box(1512,270,300,360,None,TX['yellow'],5,18)
def s03(b):
    be,no,di,ra=cue(0,'How likely was'),cue(0,'And how likely'),cue(0,'Now divided'),cue(0,"that's the ratio"); one,up,dn=cue(1,'A ratio of one'),cue(1,'Above one'),cue(1,'Below one'); f,z=cue(2,'So the ratio'),cue(2,'But what')
    r=1+.5*ez(no+.2,.8) if G_()<b[1] else 1.5-.5*ez(one+.1,.7)+.4*ez(up+.2,.8)-.8*ez(dn+.1,.9) if G_()<b[2] else lerp(.6,1,ez(f,.5))+.3*ez(z+.2,1.4)
    B=860; H=900
    line([(150,B),(790,B)],MUT,4,ez(.1)); label(470,270,'the chance of one answer',.2,INK,46,w=760)
    for x,n,v,c,q in ((190,'before',.4,'gray',be),(510,'now',.4*r,'p',no)):
        k=ez(q); 
        with al(k): box(x,B-H*v*k,240,H*v*k,P[c][1],None,0,8); text(x+120,B-34,n,46,INK,1,an='c')
    peg(1330,620,220,r,.3,scale=ra-.2)
    label(1330,905,'ratio = now ÷ before',di,'p',54,w=900)
    for q,e,s,c in ((one,up,'nothing has changed','gray'),(up,dn,'more likely','out'),(dn,b[2],'less likely','err')):
        if q<=G_()<e: label(1330,270,s,q+.2,c,50)
    label(1330,270,'too far?',z+.4,'yellow',54)
X0,X1=930,1790
def credit(sign,x0,W,top,bot,xs=1.7):
    "the credit line: ratio (0 to 1.7) across, credit up. sign 1: good answer, from zero upward. sign -1: bad answer, from zero downward"
    U=(bot-top)/xs
    return (lambda r,v=None:(x0+W*r/xs, (bot-U*(r if v is None else v)) if sign>0 else (top+U*(r if v is None else v))))
def axes(sign,x0,W,top,bot,t,xl='ratio',yl='credit',zero=True):
    z=bot if sign>0 else top
    with al(ez(t)):
        line([(x0,top-10),(x0,bot+(0 if sign>0 else 10))],MUT,4); line([(x0,z),(x0+W+20,z)],MUT,4,1,True)
        text(x0-18,z+14,'0',38,MUT,1,an='r'); text(x0+W+20,z+(52 if sign>0 else -22),xl,40,TX['p'],1,an='r'); text(x0-18,bot-20 if sign<0 else top+30,yl,40,INK,1,an='r')
def s04(b):
    ex,ad,gd=cue(0,'was the score'),cue(0,'The difference'),cue(0,'This answer was'); hi,fu=cue(1,'The higher'),cue(1,'So it would'); li,gr,fl,st,cl=cue(2,"PPO sets"),cue(2,'Up to the limit'),cue(2,'After that'),cue(2,'The model can'),cue(2,'This is called'); q3=b[3]
    r=1.0
    if G_()>b[1]: r=1+.25*ez(hi,1.2)+.25*ez(fu+.2,1.5)
    if G_()>b[2]: r=1.5-.5*ez(li-.6,.5)+.2*ez(gr+.2,.9)+.3*ez(st,1.6)
    if G_()>q3: r=1.5-.5*ez(q3,.8)
    peg(420,600,200,r,-1,scale=-1,zone=li); label(420,270,'good answer',gd,'out',54); label(420,880,'limit',li+.4,'yellow',50) if G_()<cl else label(420,880,'clipping',cl,'yellow',58)
    if G_()<b[1]-.05:
        B=850; line([(1000,B),(1700,B)],MUT,4,ez(.1))
        for x,h,n,c,q in ((1050,250,'expected','gray',ex+.9),(1400,470,'score','in',ex)):
            k=ez(q)
            with al(k): box(x,B-h*k,250,h*k,P[c][1],None,0,8); text(x+125,B-30,n,44,INK,1,an='c')
        with al(ez(ad)): box(1400,B-470,250,220,P['out'][1],None,0,8); line([(1300,B-250),(1400,B-250)],INK,4,1,False,[10,8]); text(1525,B-345,'advantage',42,BG,1,an='c')
        return
    G=credit(1,X0,X1-X0,330,820); axes(1,X0,X1-X0,330,820,b[1]-.1)
    k=ez(li+.2,.5)
    if k<.98:
        with al(1-k): line([G(0),G(1.65)],TX['out'],10,ez(b[1]+.5,1.4))
    if G_()>li:
        with al(k): line([G(0),G(1.65)],MUT,4,1,False,[12,12]); line([G(1.2),(G(1.2)[0],820)],TX['yellow'],5,1,False,[12,10]); text(G(1.2)[0],868,'limit',42,TX['yellow'],1,an='c'); line([G(0),G(1.2),(G(1.65)[0],G(1.2)[1])],TX['out'],10)
    x,y=G(r,min(r,1.2) if G_()>li else r)
    with al(ez(b[1]+1.2)): dot(x,y,20,TX['p'])
    label(1330,280,'more likely, more credit',hi,'out',48) if G_()<b[2] else label(1330,280,'nothing more to gain',fl+.4,'out',48) if G_()<q3 else label(1330,280,'and a bad answer?',q3+.1,'err',50)
def s05(b):
    a,g,l,f=cue(0,"it's the other"),cue(0,'The credit grows'),cue(0,'only down'),cue(0,'After that'); m,no,fu,pb=cue(1,'becomes more likely'),cue(1,"there's no limit"),cue(1,'The further'),cue(1,"So it's pulled"); w=cue(2,'But better')
    r=1-.2*ez(g+.3,1.6)-.3*ez(f,1.2) if G_()<b[1] else .5+.5*ez(b[1],.6)+.2*ez(m,.8)+.35*ez(fu,1.4)-.55*ez(pb,.8)
    peg(420,600,200,r,-1,scale=-1,zone=-1); label(420,270,'bad answer',.1,'err',54) if G_()<w else label(420,270,'worse than expected?',w,'yellow',50); label(420,880,'limit',-1,'yellow',50) if G_()<pb else label(420,880,'pulled back',pb,'out',54)
    G=credit(-1,X0,X1-X0,370,850); axes(-1,X0,X1-X0,370,850,.2)
    line([G(1.65),G(.8)],TX['err'],10,ez(a,1.2)); line([G(.8),(X0,G(.8)[1])],TX['out'],10,ez(l+.3,.8))
    with al(ez(l)): line([G(.8),(G(.8)[0],370)],TX['yellow'],5,1,False,[12,10]); text(G(.8)[0],345,'limit',42,TX['yellow'],1,an='c')
    x,y=G(r,max(r,.8))
    with al(ez(a+.6)): dot(x,y,20,TX['p'])
    if G_()<b[1]-.05: label(X0+190,G(.8)[1]+66,'nothing more to gain',f+.3,'out',40,w=350)
    else: label(1290,840,'no limit here',no,'err',50); label(1290,905,'more and more loss',fu+.3,'err',42)
def s06(b):
    v,lo,gu=cue(0,'the value'),cue(0,'It looks'),cue(0,'guesses the score'); B=860
    bx(770,230,380,130,'value network','w',46,None,.1)
    with until(gu):
        with al(ez(.1)): line([(220,B),(740,B)],MUT,4); [(box(x_,B-250,220,250,None,MUT,4,8,[14,10]),text(x_+110,B-26,n_,40,INK,1,an='c')) for x_,n_ in ((240,'expected'),(500,'score'))]; text(350,B-120,'?',90,TX['yellow'],1,an='c')
    for i,(cx,n,h,t,gt,sc,ad,s) in enumerate(((480,'easy question',330,lo-.3,cue(1,'it expects'),cue(1,'So a high'),cue(1,"That's a small"),'small'),(1440,'hard question',110,b[2],cue(2,'it expects'),cue(2,'The same'),cue(2,"That's a large"),'large'))):
        bx(cx-190,230,380,130,n,'gray',46,None,t)
        if i==0: arrow((cx+200,295),(760,295),t+.4,INK,6)
        else: arrow((cx-200,295),(1160,295),t+.4,INK,6)
        x=cx-240; q=gt if i else gu
        line([(x-20,B),(x+500,B)],MUT,4,ez(q-.2)); H=400; k=ez(q); e=lerp(200,h,ez(gt+.2)) if i==0 else h
        pulse([(960,370),(960,430),(x+110,430),(x+110,B-e)],q-.5,q+.6,TX['w'],15)
        with al(k): box(x,B-e*k,220,e*k,P['gray'][1],None,0,8); text(x+110,B-26,'expected',40,INK,1,an='c')
        k=ez(sc)
        with al(k): box(x+260,B-H*k,220,H*k,P['in'][1],None,0,8); text(x+370,B-26,'score',40,INK,1,an='c')
        with al(ez(ad)): box(x+260,B-H,220,H-h,P['out'][1],None,0,8); line([(x+220,B-h),(x+260,B-h)],INK,4)
        label(x+370,B-H-18,s+' advantage',ad+.2,'out',40,w=420)
    label(960,650,'and in the',b[3]+.1,'yellow',44); label(960,705,'paper?',b[3]+.2,'yellow',44)
def s07(b):
    l,rg,do=cue(0,'On the left'),cue(0,'On the right'),cue(0,'The red dot'); u,fl,rl,fr,no=cue(1,'the line rises'),cue(1,'goes flat at the upper'),cue(1,'On the right'),cue(1,'goes flat at the lower'),cue(1,'On the wrong'); e=cue(2,'the paper sets')
    for i,(x0,s,t,ti,su,c) in enumerate(((250,1,l,'A > 0','good answer','out'),(1140,-1,rg,'A < 0','bad answer','err'))):
        top,bot=(370,800) if s>0 else (400,830); W=600; G=credit(s,x0,W,top,bot); axes(s,x0,W,top,bot,t if i else .1,'ratio r','credit L')
        label(x0+W/2-20,245,ti,t+.1,c,54); label(x0+W/2-20,305,su,t+.5,c,42)
        k=1.2 if s>0 else .8
        if s>0: line([G(0),G(k)],TX['out'],10,ez(u,1.0)); line([G(k),(G(1.65)[0],G(k)[1])],TX['out'],10,ez(fl,.7))
        else: line([G(1.65),G(k)],TX['err'],10,ez(rl+.4,1.0)); line([G(k),(x0,G(k)[1])],TX['err'],10,ez(fr,.7))
        q=fl if s>0 else fr
        with al(ez(q)): z=bot if s>0 else top; line([G(k),(G(k)[0],z)],TX['yellow'],5,1,False,[12,10]); text(G(k)[0],z+(50 if s>0 else -20),'1 + ε' if s>0 else '1 − ε',42,TX['yellow'],1,an='c')
        with al(ez(do+i*.3)): dot(*G(1),18,P['err'][1],None)
        with al(ez(cue(0,'with a ratio')+.3)): z=bot if s>0 else top; line([G(1),(G(1)[0],z)],MUT,4,1,False,[8,10]); text(G(1)[0]+(-6 if s>0 else 6),z+(50 if s>0 else -20),'1',42,TX['p'],1,an='c')
    with al(ez(no)): line([(1140+600*1.32/1.7,400+430*1.05/1.7),(1140+600*1.62/1.7,400+430*1.35/1.7)],TX['err'],7,1,True); line([(250+600*.68/1.7,800-430*.83/1.7),(250+600*.38/1.7,800-430*.53/1.7)],TX['err'],7,1,True)
    pulse([(1140+600/1.7,400+430/1.7),(1140+600*1.65/1.7,400+430*1.65/1.7)],no+1,no+3,TX['yellow'],15); pulse([(250+600/1.7,800-430/1.7),(250,800)],no+1,no+3,TX['yellow'],15)
    label(960,910,'ε = 0.2, so 20%',e,'yellow',46)
    with al(.35*ez(cue(2,'20%')+.5)): box(250+600/1.7,800-430*1.2/1.7,120/1.7,430*1.2/1.7,TX['yellow'],None,0,0); box(1140+480/1.7,400,120/1.7,430*.8/1.7,TX['yellow'],None,0,0)
def s08(b): short([('ratio: how much the chance has changed','p',.2),('past the limit: nothing more to gain','yellow',cue(0,'Past the')),('a mistake counts in full','err',cue(0,'But a mistake')),('no reason for a big step','out',cue(0,'So there'))])
