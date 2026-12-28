import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one picture all the way through: three soups in the same three places. yellow = points (reward), purple = chances (policy), green = up, red = down
META={'s00':(-1,'','Title'),'s01':(0,'The idea','A cook and his guests'),'s02':(0,'The idea','A model learns the same way'),'s03':(1,'One step','A small nudge'),'s04':(2,'Advantage','Better than average?'),'s05':(2,'Many tries','Good days and bad days'),'s06':(3,'Section 2.1','The same rule in the PPO paper'),'s07':(4,'In short','What to remember')}
FIG={'s06':'Drawn from Equation 1'}
CH=['The idea','The rule','A closer look','In the paper','In short']
CX=[640,980,1320]; RX=1650; LX=250; BASE=880
NAME=['carrot','mushroom','fish']; SOUP=['#E0953A','#C9B59A','#6DB6E3']; PTS=[9,7,5]
EQ=[1/3]*3; GOOD=[.55,.30,.15]
def bowl(x,y,i,t,k=1.0):
    "a bowl of soup, x,y = middle of the rim"
    a=ez(t)
    if kit.G.probe or a*kit.G.alpha<=.003: return
    with al(a):
        def ell(ry,a0,a1,rx=95): ctx.save(); ctx.translate(x,y); ctx.scale(rx*k,ry*k); ctx.arc(0,0,1,a0,a1); ctx.restore()
        ctx.new_path(); ell(92,0,math.pi); ctx.close_path(); src('#5A6472'); ctx.fill()
        ctx.new_path(); ell(24,0,7); src('#8792A2'); ctx.fill(); ctx.new_path(); ell(17,0,7,82); src(SOUP[i]); ctx.fill()
        for d in(-32,0,32): line([(x+d*k,y-34*k),(x+(d+9)*k,y-48*k),(x+(d-3)*k,y-62*k),(x+(d+6)*k,y-76*k)],MUT,4*k)
def row_(names,t,every=.1,y=315,pick=None,pt=0):
    "the three soups with their names. pick: this one gets a frame at second pt"
    for i,n in enumerate(names):
        q=t[i] if isinstance(t,(list,tuple)) else t+i*every
        bowl(CX[i],y,i,q); label(CX[i],y+145,n,q+.1,INK,42,w=300)
    if pick is not None:
        with al(ez(pt)): box(CX[pick]-150,y-92,300,262,None,TX['yellow'],5,18)
def bar(i,h,c,base=BASE,w=150):
    box(CX[i]-w/2,base-h,w,h,P[c][1],None,0,8)
def chances(V,t,old=None,every=.1,sz=44,H=400,show=None):
    "purple bars: how likely each one is. old: dashed outline of the chance before"
    line([(CX[0]-130,BASE),(CX[2]+130,BASE)],MUT,4,ez(t))
    for i,v in enumerate(V):
        q=ez(t+i*every)
        with al(q):
            bar(i,H*v*q,'p')
            if old and abs(old[i]-v)>.004: box(CX[i]-75,BASE-H*old[i],150,H*old[i],None,INK,3,8,[9,8])
            text(CX[i],BASE-H*max(v,old[i] if old else 0)-16,f'{round((show or V)[i]*100)}%',sz,TX['p'],1,an='c')
def points(t,every=.0,y=558,V=PTS):
    for i,v in enumerate(V):
        q=t[i] if isinstance(t,(list,tuple)) else t+i*every
        label(CX[i],y,str(v),q,'yellow',62)
def side(y,s,t,c,sz=46): label(LX,y,s,t,c,sz,w=330)
def s00(b):
    T(b,['Policy gradient:','more of what worked'],24,'Learning from feedback','1707.06347','cs224r.stanford.edu')
    for i,h in enumerate((230,125,60)): bowl(1290+i*200,400,i,-1,.85); box(1230+i*200,760-h,120,h,P['p'][1],None,0,8)
    line([(1200,760),(1780,760)],MUT,4)
def s01(b):
    v,g,p=cue(0,'he serves'),cue(0,'The guests'),cue(0,'They only'); m,l=cue(1,'more often'),cue(1,'the bad one')
    person(LX,308,52,.1,'w','cook'); row_(NAME,cue(0,'three soups'),.25)
    pick=0 if G_()<v+.8 else 1 if G_()<v+1.6 else 2
    if G_()<g+.3:
        with al(ez(v)*(1-ez(g-.1,.3))): box(CX[pick]-150,223,300,262,None,TX['yellow'],5,18)
    points(p,.35); side(558,'points',p,'yellow')
    with until(b[1]+.2):
        side(740,'guests',g,'gray')
        for i in range(3):
            for k in range(3): person(CX[i]+(k-1)*84,725,24,g+i*.15,'gray')
    if G_()>b[1]:
        t=b[1]+.2; h=cue(1,"That's how"); w=cue(1,"A model can")
        line([(CX[0]-130,BASE),(CX[2]+130,BASE)],MUT,4,ez(t)); side(790,'how often',t,'p')
        for i,c in enumerate(EQ): bar(i,400*c*ez(t+i*.1),'p')
        arrow((CX[0]+115,870),(CX[0]+115,680),m,TX['out'],11); arrow((CX[2]+115,680),(CX[2]+115,870),l,TX['err'],11)
        for i in range(3): pulse([(CX[i],585),(CX[i],735)],h+i*.35,h+1.0+i*.35,TX['yellow'],15)
        with al(ez(w)): box(LX-125,200,250,276,None,TX['w'],5,18)
def s02(b):
    a,n,c,p=cue(0,'the cook is'),cue(0,'the soups are'),cue(0,'Each answer'),cue(0,'called the policy'); r,rl=cue(1,'called the reward'),cue(1,'reinforcement'); g,h,z=cue(2,'The goal'),cue(2,'So good answers'),cue(2,'But how')
    with until(a+.35): person(LX,308,52,-1,'w','cook')
    person(LX,308,52,a,'w','model')
    with until(n+.35): row_(NAME,-1)
    row_(['answer A','answer B','answer C'],n,.15); points(-1)
    side(558,'points',-1,'yellow') if G_()<r-.05 else side(558,'reward',r,'yellow',54)
    with until(c+.1): side(790,'how often',-1,'p')
    q=ez(h,1.4); V=[lerp(x,y,q) for x,y in zip(EQ,GOOD)] if G_()>b[2]-.1 else EQ; SH=GOOD if q>.6 else EQ
    if G_()<c: 
        for i in range(3): bar(i,400*EQ[i],'p')
        line([(CX[0]-130,BASE),(CX[2]+130,BASE)],MUT,4)
    else: chances(V,c-9,show=SH)
    side(790,'chances',c,'p') if G_()<p-.05 else side(790,'policy',p,'p',54)
    label(RX,340,'reinforcement',rl,'yellow',46,w=330); label(RX,400,'learning',rl+.3,'yellow',46,w=330)
    av=sum(x*y for x,y in zip(SH,PTS))
    label(RX,640,'on average',cue(2,'on average'),INK,44,w=330)
    with al(ez(cue(2,'on average')+.1)): text(RX,750,f'{av:.1f}',92,TX['yellow'],1,an='c')
    arrow((RX+135,755),(RX+135,680),h+.8,TX['out'],9)
    with al(ez(z)): box(CX[0]-105,600,210,295,None,TX['yellow'],5,18)
    arrow((CX[0]+135,870),(CX[0]+135,650),z+.5,TX['yellow'],11)
STEP=[.46,.27,.27]
def s03(b):
    st,ton,lk=cue(0,'At the start'),cue(0,'Tonight'),cue(0,'and the guests'); u,al_,d=cue(1,'nudged up'),cue(1,'All chances'),cue(1,'So the other')
    person(LX,308,52,-1,'w','cook'); row_(NAME,-1 if G_()>b[0]+1 else .1,pick=0,pt=ton+.6); label(CX[0],560,'9 points',lk,'yellow',54)
    k1,k2=ez(u,.9),ez(d,.9); V=[lerp(EQ[0],STEP[0],k1),lerp(EQ[1],STEP[1],k2),lerp(EQ[2],STEP[2],k2)]; SH=[STEP[0] if k1>.6 else EQ[0]]+[x if k2>.6 else 1/3 for x in STEP[1:]]
    side(790,'chances',st,'p')
    chances(V,st) if G_()<b[1]-.05 else chances(V,-1,EQ,show=SH)
    if G_()>b[1]-.05 and G_()<b[2]-.05:
        arrow((CX[0]-105,800),(CX[0]-105,690),u+.3,TX['out'],9)
        for i in(1,2): arrow((CX[i]-105,740),(CX[i]-105,820),d+.3+i*.15,TX['err'],9)
        label(RX,700,'together',al_,INK,44,w=330); label(RX,770,'100%',al_+.2,'p',64,w=330)
    if G_()>b[2]-.05:
        m,n,g=cue(2,'Many points'),cue(2,'No points'),cue(3,'the policy gradient')
        arrow((CX[0]-105,800),(CX[0]-105,690),-1,TX['out'],9)
        label(RX,290,'many points',m,'yellow',44,w=330); arrow((RX,500),(RX,325),m+.4,TX['out'],16); label(RX,620,'no points',n,'yellow',44,w=330); line([(RX-55,680),(RX+55,680)],MUT,14,ez(n+.4))
        z=cue(3,"But sometimes"); dd,hm=cue(3,'in which direction'),cue(3,'how much')
        with until(z): label(CX[1]+170,570,'policy gradient',g,'out',62,w=640)
        with al(ez(dd)): box(CX[0]-140,672,72,146,None,INK,5,16)
        with al(ez(hm)): box(RX-150,240,300,275,None,INK,5,16)

        for i in(1,2): label(CX[i],560,f'{PTS[i]} points',z+.4+(i-1)*.3,'yellow',54)
LY=700; Uy=lambda u:(lambda v:LY-(v-7)*u)
def s04(b):
    e,c,a,s,ab,be=cue(0,'Then every'),cue(0,'even the worst'),cue(1,'How many'),cue(1,'He takes'),cue(1,'above zero'),cue(1,'or below'); u=lerp(27,58,ez(s+.8,1.0)); lo=lerp(0,7,ez(s,1.0)); Y=Uy(u)
    person(LX,308,52,-1,'w','cook'); row_(NAME,-1)
    adv,up,dn=cue(2,'called the advantage'),cue(2,'Better than'),cue(2,'Worse than'); done=ez(s+1.0,.6)
    for i,v in enumerate(PTS):
        q=ez(b[0]+.1+i*.1); col=('out','gray','err')[i]; y0,y1=Y(lo),Y(v); y1=lerp(y0,y1,q); t_,b_=min(y0,y1),max(y0,y1)
        box(CX[i]-75,t_,150,max(6,b_-t_),mix(P['yellow'][1],P[col][1],done),None,0,8)
        
        with until(s): label(CX[i],Y(0)-22,str(v),b[0]+.3+i*.1,BG,60)
        with until(a): arrow((CX[i]+110,Y(0)-10),(CX[i]+110,Y(0)-120),e+.6+i*.4,TX['out'],10)
    if G_()<a: line([(CX[0]-130,Y(0)),(CX[2]+130,Y(0))],MUT,4); side(800,'points',b[0]+.2,'yellow'); label(RX,800,'all go up',e+1,'out',48,w=330); label(RX,870,'even the worst',c,'err',44,w=330)
    with until(a), al(ez(cue(0,"That's not"))): box(CX[2]-150,223,300,262,None,TX['err'],5,18)
    if G_()>a-.05:
        with al(ez(a)): line([(CX[0]-150,LY),(CX[2]+150,LY)],TX['yellow'],5,1,False,[16,12])
        side(LY+16,'average',a+.2,'yellow',50); label(CX[2]+175,LY+18,'7',a+.4,'yellow',54,'l') if G_()<s-.05 else None
        for i,(x,k) in enumerate((('+2','out'),('0','gray'),('−2','err'))): label(CX[i],(LY-58*2-18,LY-20,LY+58*2+56)[i],x,(ab,ab+.4,be)[i],k,58)
    label(RX,330,'advantage',adv,'yellow',56,w=340)
    label(RX,560,'chance goes up',up+.6,'out',42,w=340); arrow((CX[0]+115,690),(CX[0]+115,575),up+.6,TX['out'],10)
    label(RX,870,'chance goes down',dn+.6,'err',42,w=340); arrow((CX[2]-115,712),(CX[2]-115,825),dn+.6,TX['err'],10); label(RX,LY+16,'one evening?',cue(2,"But a single"),'yellow',44,w=290)
DOT=[[4,10,9,10,10,9,10,10,9,9],[7,8,6,7,9,5,7,6,8,7],[8,5,4,6,3,5,6,4,5,4]]
def s05(b):
    o,w_,be,lu=cue(0,'On one'),cue(0,'the worst soup'),cue(0,'than the best'),cue(0,"That's just"); m,r,z=cue(1,'So he collects'),cue(1,'With every'),cue(1,'Now the best'); Y=lambda v:LY-(v-7)*52
    person(LX,308,52,-1,'w','cook'); row_(NAME,-1)
    with al(ez(.1)): line([(CX[0]-150,LY),(CX[2]+150,LY)],TX['yellow'],4,1,False,[16,12])
    side(LY+16,'average',-1,'yellow',50)
    side(850,'one dot = one evening',o,INK,36)
    if G_()>b[1]: side(900,'white line = its average',r,INK,36)
    n=1+sum(ez(m+.5+k*.45,.2)>.5 for k in range(9)); st=(be,o+.9,w_)
    for i in range(3):
        for k,v in enumerate(DOT[i][:n]):
            q=st[i] if k==0 else m+.5+(k-1)*.45
            with al(ez(q,.25)): dot(CX[i]-112+((k*3+4)%10)*25,Y(v)+(k%3-1)*7,20 if n==1 else 13,SOUP[i])
        if n>1 or G_()>r:
            mean=sum(DOT[i][:n])/n
            with al(ez(r-.2)): line([(CX[i]-130,Y(mean)),(CX[i]+130,Y(mean))],INK,8)
    if G_()<b[1]-.05: label(CX[2]-12,Y(8)-40,'8 points',w_+.3,'yellow',44); label(CX[0]-12,Y(4)+56,'4 points',be+.2,'yellow',44); label(RX,700,'just luck',lu,'err',56,w=330)
    else:
        label(RX,320,'many evenings',m,INK,44,w=340); label(RX,560,'the best',z,'out',50,w=330); label(RX,830,'the worst',z+.6,'err',50,w=330)
        label(RX,700,'one rule?',cue(2,'So how'),'yellow',54,w=340)
def eq(t,lit=None):
    "Equation 1: the direction times the advantage, averaged over many tries"
    X=[(330,150,'ĝ','out'),(500,0,'=',None),(560,150,'Ê','w'),(740,0,'[',None),(780,480,'     log π(a | s)','p'),(1290,200,'Â','yellow'),(1520,0,']',None)]
    for i,(x,w,s,c) in enumerate(X):
        if c is None: label(x+(10 if s!='=' else 20),278,s,t+i*.4,INK,74); continue
        bx(x,205,w,105,s,c,54,None,t+i*.4)
        if i==4:
            with al(ez(t+i*.4)): line([(835,238),(879,238),(857,278),(835,238)],INK,6)
        if lit is not None:
            for q,z,j in lit:
                if j==i:
                    with al(ez(q)*(1-ez(z,.3))): box(x-7,198,w+14,119,None,INK,5,16)
def s06(b):
    f,ac=cue(0,"Here's the rule"),cue(0,'In the formula'); d,dr,m,dn=cue(1,'which change'),cue(1,"That's the direction"),cue(1,"It's multiplied"),cue(1,'so a bad'); av,on=cue(2,'Then it takes'),cue(2,'That gives'); w_=cue(3,'The paper also'); te,la=cue(3,"It's tempting"),cue(3,'But then')
    eq(f,((ac,b[1],4),(d,m,4),(m,av,5),(av,on,2),(on,b[3],0)))
    if G_()<b[3]-.05:
        for i in range(3): bowl(CX[i],420,i,.1+i*.2,.8)
        for i in range(3):
            with al(ez(ac+.3+i*.2)*(1-ez(b[1]-.3,.3))): box(CX[i]-95,345,190,165,None,TX['yellow'],5,18)
        side(465,'action a',ac,INK,46)
        with until(d):   # the advantage bars from before stay until the formula takes over
            side(LY+16,'average',-1,'yellow',50); line([(CX[0]-150,LY),(CX[2]+150,LY)],TX['yellow'],5,1,False,[16,12]); box(CX[0]-75,LY-116,150,116,P['out'][1],None,0,8); box(CX[2]-75,LY,150,116,P['err'][1],None,0,8)
            for i,(x,k) in enumerate((('+2','out'),('0','gray'),('−2','err'))): label(CX[i],(LY-134,LY-20,LY+172)[i],x,-1,k,58)
            z=cue(0,'a training'); pulse([(CX[0],LY-60),(1390,330)],z,z+1.6,TX['yellow'],14); pulse([(CX[2],LY+60),(1390,330)],z+.6,z+2.2,TX['yellow'],14)
        side(620,'more likely',d,'p',46); side(740,'advantage',m,'yellow',46); side(880,'push',dn-.3,'out',46)
        for i in range(3):
            arrow((CX[i],645),(CX[i],535),d+.3+i*.15,TX['p'],12)
            label(CX[i],745,('× +2','× 0','× −2')[i],m+.3+i*.3,'yellow',54)
            q=dn+i*.2
            if i==0: arrow((CX[0],905),(CX[0],795),q,TX['out'],14)
            elif i==1: line([(CX[1]-50,850),(CX[1]+50,850)],MUT,12,ez(q))
            else: arrow((CX[2],795),(CX[2],905),q,TX['err'],14)
        for i in range(3): pulse([(CX[i],850),(RX-120,850)],av+.6+i*.3,av+1.8+i*.3,TX['yellow'],14)
        label(RX,620,'average over',av+.2,'w',42,w=330); label(RX,672,'many tries',av+.4,'w',42,w=330)
        bx(RX-120,780,240,130,'one step','out',46,None,on)
    else:
        for k,(X,s,c,V,t,ts) in enumerate(((180,'one step','out',(.45,.33,.22),b[3]+.2,b[3]+1),(1030,'many steps, same tries','err',(.97,.02,.01),te,la))):
            with al(ez(t)): box(X,350,710,570,NEU,P[c][1],3,16)
            label(X+355,425,s,t+.1,c,46,w=640); q=ez(ts,1.2); line([(X+60,820),(X+650,820)],MUT,4,ez(t+.2))
            for i in range(3):
                x=X+155+i*200; v=lerp(1/3,V[i],q); h=350*v
                with al(ez(t+.2)): box(x-65,820-h,130,h,P['p'][1],None,0,8); box(x-65,820-350/3,130,350/3,None,INK,3,8,[9,8]); text(x,880,NAME[i],36,INK,1,an='c')
        label(1490,520,'far too large',cue(3,'far too large'),'err',54,w=420)
        with al(ez(cue(3,'and they can'))): box(1016,336,738,598,None,TX['err'],7,22)
def s07(b): short([('try something, get a reward','yellow',.2),('better than average: more likely','out',cue(0,'Better than')),('worse than average: less likely','err',cue(0,'worse becomes')),('luck plays a part: many tries','in',cue(0,'And because'))])
