import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
import cairocffi as CC
# one picture all the way through: a hill with a ball on it. orange = the weight, yellow = slope and steps, red = goes wrong, green = the valley, arrived
META={'s00':(-1,'','Title'),'s01':(0,'The idea','A hill in the fog'),'s02':(1,'Gradient descent','One step at a time'),'s03':(1,'Learning rate','Too small, too large'),'s04':(2,'Momentum','A heavy ball'),'s05':(2,'Adam','A step size for every weight'),'s06':(2,'Warm-up','Start small, then slow down'),'s07':(3,'Section 5.3','How the Transformer was trained'),'s08':(4,'In short','What to remember')}
FIG={'s07':'Drawn from Equation 3'}
CH=['The idea','The rule','A closer look','In the paper','In short']
BIG=(960,700,800,480)      # a hill: center x, half width, y of the valley, height at the edge
def srf(H,u): cx,w,b,h=H; return (cx+w*u,b-h*u*u)
def on(H,u,r=26):
    "center of a ball that lies on the hill"
    cx,w,b,h=H; x,y=srf(H,u); a,c=-2*h*u,-w; l=math.hypot(a,c); return (x+a/l*(r+5),y+c/l*(r+5))
def hill(H,t,m=1.0,c='gray'):
    P_=[srf(H,m*i/30) for i in range(-30,31)]; k=ez(t,.6)
    if not kit.G.probe and k*kit.G.alpha>.003:
        with al(k):
            X=kit.ctx; X.new_path(); X.move_to(P_[0][0],H[2]+40); [X.line_to(*p) for p in P_]; X.line_to(P_[-1][0],H[2]+40); X.close_path(); kit.src('#1C222B'); X.fill()
            line(P_,P[c][1],8)
def arc(H,a,z,r=26,n=14):
    A,Z=on(H,a,r),on(H,z,r); up=26+.16*min(math.dist(A,Z),300); return [(lerp(A[0],Z[0],i/n),lerp(A[1],Z[1],i/n)-up*4*(i/n)*(1-i/n)) for i in range(n+1)]
def walk(H,U,T_,t,c='w',tc='yellow',r=26,d=.6,ball=True):
    "a ball goes from U[0] to U[1] ... each hop starts at T_[i]. Old places stay as small dots"
    pos=on(H,U[0],r)
    for i,q in enumerate(T_):
        A=arc(H,U[i],U[i+1],r); k=ez(q,d)
        if k>0:
            with al(.55): dot(*A[0],11,P[c][1])
            curve(A,TX[tc],q,d,5); f=k*14; j=min(13,int(f)); pos=(lerp(A[j][0],A[j+1][0],f-j),lerp(A[j][1],A[j+1][1],f-j))
    if ball:
        with al(ez(t,.3)): dot(*pos,r,P[c][1])
    return pos
def slope(H,u,t,L=150,c='yellow',lw=9):
    "a short straight line that touches the hill: the slope at this place, with an arrow downhill"
    x,y=srf(H,u); a,b_=H[1],-2*H[3]*u; l=math.hypot(a,b_)*(1 if u<0 else -1); d=(a/l*L,b_/l*L); arrow((x-d[0]*.55,y-d[1]*.55),(x+d[0],y+d[1]),t,TX[c],lw)
def fog(a):
    if kit.G.probe or a<=.01: return
    r=random.Random(4); m=lin(0,11)
    for i in range(60):
        x=470+(i%15)*70+r.random()*60; y=(610,680,750,800)[i//15]+r.random()*30; R=105+r.random()*50; x+=(r.random()-.35)*260*m; g=CC.RadialGradient(x,y,0,x,y,R); k=rgb('#8C97A6')
        g.add_color_stop_rgba(0,*k,.42*a); g.add_color_stop_rgba(1,*k,0); X=kit.ctx; X.set_source(g); X.new_path(); X.arc(x,y,R,0,7); X.fill()
def valley(H,t,dy=62,s='valley',c='out'): label(H[0],H[2]+dy,s,t,c,42)
def s00(b):
    T(b,['Gradient descent to Adam:','small steps downhill'],5,'How a network learns','1706.03762','cs231n.github.io/neural-networks-3')
    H=(1480,330,650,330); hill(H,-1); walk(H,[-.95,-.68,-.45,-.27,-.12],[-9]*4,-1,r=20)
Q_=[-.93,-.82,-.7]          # the two small steps in the fog
def s01(b):
    t,u=cue(0,'So you take'),cue(0,'and feel again'); w=cue(1,'a weight'); L1=b[1]; k=ez(w-.2,.5); hill(BIG,-1)
    fog(ez(.1,.8)*(1-ez(L1,1)))
    p=[ez(t,.7),ez(u+.3,.7)]; U=lerp(lerp(Q_[0],Q_[1],p[0]),Q_[2],p[1]); x,y=srf(BIG,U)
    with al(1-k): person(x+12,y-70,24,.1,'w')
    if k>0:
        with al(k): dot(*on(BIG,U),26,P['w'][1])
    if G_()<L1-.05:
        s=cue(0,'the slope'); label(960,740,'?',cue(0,"but you can't"),INK,120); q=1 if G_()<t else 0
        with al(1-ez(t-.1,.2)): slope(BIG,Q_[0],s)
        slope(BIG,Q_[2],u+1); label(620,330,'feel the slope',s,'yellow',48,'l')
    else:
        h=cue(1,'The height'); arrow((130,840),(130,330),h,TX['err'],7); label(110,285,'error',h+.3,'err',48,'l'); label(700,360,'high: very wrong answers',cue(1,'how wrong'),'err',42,'l')
        arrow((190,890),(1740,890),cue(1,'And your place'),TX['w'],7); label(1750,865,'weight',w,'w',48,'r'); f=cue(1,'So how'); label(960,720,'the way down?',f+.6,'yellow',48)
def axes(): 
    arrow((130,840),(130,330),-9,TX['err'],7); label(110,285,'error',-9,'err',48,'l'); arrow((190,890),(1740,890),-9,TX['w'],7); label(1750,865,'weight',-9,'w',48,'r')
G3=[-.7*.7**i for i in range(8)]   # plain gradient descent: every step is a fixed part of the slope
def s02(b):
    axes(); hill(BIG,-1); g=cue(0,'This slope'); s=cue(0,'It measures')+.4; st=cue(0,'takes a step'); m=cue(1,'measures again'); n=cue(1,'takes the next'); al_=cue(1,'It always')
    T_=[st+.2,n+.2]+[al_+.2+i*.75 for i in range(4)]
    walk(BIG,G3[:7],T_,-1)
    with al(1-ez(st+.1,.3)): slope(BIG,G3[0],s)
    if G_()>b[1]-.05:
        with al(1-ez(n+.1,.3)): slope(BIG,G3[1],m)
    if G_()<b[1]:
        r_=cue(0,'the ground falls'); o=on(BIG,G3[0]); arrow((o[0]+50,o[1]-60),(o[0]+230,o[1]-60),r_+.3,TX['w'],9)
    label(620,330,'gradient: the slope here',g,'yellow',48,'l') if G_()<b[1]+.0 else label(960,330,'gradient descent',cue(1,"That's called"),'yellow',60)
    label(960,430,'how big?',cue(1,'But how')+.4,INK,48)
def slider(k,t,c):
    x0,x1,y=700,1220,330; label(960,275,'learning rate',t,'yellow',48)
    with al(ez(t+.2)): line([(x0,y),(x1,y)],LINE,12); dot(lerp(x0,x1,k),y,24,P[c][1]); text(x0-28,y+13,'small',36,MUT,2,an='r'); text(x1+28,y+13,'large',36,MUT,2)
def s03(b):
    axes(); hill(BIG,-1); lo,hi,mid=cue(0,"If it's too small"),cue(1,"If it's too large"),cue(2,'Somewhere'); g=G_()
    k=lerp(lerp(lerp(.5,.06,ez(lo,.6)),.95,ez(b[1]+.1,.8)),.42,ez(b[2]+.1,.8)); slider(k,cue(0,'a number') ,'in' if g<b[1] else 'err' if g<b[2] else 'out')
    if g<b[1]-.05:
        U=[-.7*.955**i for i in range(8)]; walk(BIG,U,[lo+.6+i*.5 for i in range(7)],-1,d=.45); label(960,560,'you crawl',cue(0,'you crawl'),'in',50); valley(BIG,cue(0,'the valley'),-40,'still far away','in')
    elif g<b[2]-.05:
        J=cue(1,'you jump'); walk(BIG,[-.7,.8],[J+.1],-1,tc='err',d=1.4); label(960,690,'you jump over the valley',J+.9,'err',50); label(1270,590,'higher',cue(1,'even higher'),'err',44)
    else:
        walk(BIG,G3,[mid+.2+i*.3 for i in range(7)],-1,tc='out',d=.28); label(960,560,'you arrive',cue(2,'you arrive'),'out',50); label(960,650,'is the slope right?',cue(2,'But that'),'yellow',48); w=cue(2,'But that'); z=math.sin(lin(w,4.6)*17)*.42*(1-lin(w,4.6)*.4); x,y=srf(BIG,-.7); q=math.atan2(2*480*.7,700)+z
        arrow((x-90*math.cos(q),y-90*math.sin(q)),(x+160*math.cos(q),y+160*math.sin(q)),w,TX['yellow'],9)
M=(110,270,1700,560); V=(1480,590); A0=(270,430)
def map_(t):
    "the hill from above: rings of equal height around the valley"
    if not kit.G.probe:
        with al(ez(t,.5)):
            X=kit.ctx; X.save(); rr(*M,18); X.clip(); kit.src('#171C23'); X.paint()
            for i in range(9,0,-1): X.new_path(); X.arc(*V,i*140,0,7); kit.src(mix('#2C3A44','#171C23',i/9)); X.fill_preserve(); kit.src('#4A5563'); X.set_line_width(3); X.stroke()
            X.restore()
    ez(t,.5)
    with al(ez(t+.3)): dot(*V,18,P['out'][1])
    label(V[0],V[1]+88,'valley',t+.4,'out',42)
def along(f,off):
    "a place on the way from the start to the valley, moved sideways by off"
    dx,dy=V[0]-A0[0],V[1]-A0[1]; l=math.hypot(dx,dy); return (A0[0]+dx*f-dy/l*off,A0[1]+dy*f+dx/l*off)
ZZ=[0,115,-95,130,-70,-140,75,-85,40,0]
def s04(b):
    map_(.1); z,m,c=cue(1,'So each slope'),cue(2,'It keeps'),cue(2,'It averages'); g=G_(); n=len(ZZ)-1; PZ=[along(i/n,o) for i,o in enumerate(ZZ)]
    v=0; PM=[]
    for i in range(n+1): v=.72*v+.28*ZZ[i]; PM.append(along(i/n,v*(1-(i/n)**4)))
    PS=[]
    for i in range(n):
        for j in range(5):
            f=j/5; f=f*f*(3-2*f); PS.append((lerp(PM[i][0],PM[i+1][0],j/5),lerp(PM[i][1],PM[i+1][1],f)))
    PS.append(PM[-1]); st=cue(0,"you'd walk")
    with al(1 if g<b[1] else 1-.6*ez(b[1]+.1)):
        line([A0,along(.97,0)],TX['out'],6,ez(st,1.6),True,[18,14])
    if g<b[1]-.05: label(110,890,'each ring is one height',cue(0,'Each ring'),'gray',42,'l'); label(1810,890,'if every slope were exact',cue(0,'If every'),'out',42,'r')
    else:
        with al(1-.62*ez(m-.2)):
            for i in range(n): line([PZ[i],PZ[i+1]],TX['err'],6,ez(z+i*.4,.4),True)
        if g<b[2]-.05: label(110,890,'only a few examples',cue(1,'But a network'),'err',46,'l'); label(1810,890,'each slope is a rough guess',z,'err',46,'r')
        else:
            q=ez(m,3.2); curve(PS,TX['yellow'],m,3.2,11); f=q*(len(PS)-1); i=min(len(PS)-2,int(f)); p=(lerp(PS[i][0],PS[i+1][0],f-i),lerp(PS[i][1],PS[i+1][1],f-i))
            with al(ez(cue(2,'heavy ball')-.1)): dot(*p,40,P['w'][1])
            if g<b[3]-.05: label(110,890,'an average of the last slopes',c,'yellow',46,'l'); label(1810,890,'momentum',cue(2,"That's called"),'yellow',56,'r')
            else: label(960,890,'the same learning rate for every weight?',cue(3,"There's another"),'yellow',48)
    if g<b[2]-.05:
        p=A0
        for i in range(n if g>b[1] else 0): k=ez(z+i*.4,.4); p=(lerp(p[0],PZ[i+1][0],k),lerp(p[1],PZ[i+1][1],k))
        with al(ez(.4)): dot(*p,26,P['w'][1])
    if g>b[3]: pulse(PS[::5]+[PS[-1]],b[3],b[3]+3.2,TX['w'],16)
HA,HB=(430,320,800,440),(1490,320,800,75)
def s05(b):
    g=G_(); hb=cue(0,'and each one'); a,f=cue(0,'Weight A'),cue(0,'Weight B'); hill(HA,.1 if g<b[1] else -1); hill(HB,hb if g<b[1] else -1)
    label(430,900,'weight A',a,'w',48); label(1490,900,'weight B',f,'w',48)
    if g<b[1]-.05:
        walk(HA,[-.88],[],.3); walk(HB,[-.88],[],hb+.2); slope(HA,-.88,cue(0,'a steep')); slope(HB,-.88,cue(0,'almost flat')-.2,110); label(430,275,'steep',cue(0,'a steep'),'yellow',46); label(1490,275,'almost flat',cue(0,'almost flat'),'yellow',46)
    elif g<b[2]-.05:
        A,B=cue(1,'takes a big'),cue(1,'hardly moves'); label(960,275,'the same learning rate',cue(1,'With the same'),'yellow',48); walk(HA,[-.88,-.28],[A],-1,d=.8); walk(HB,[-.88,-.78],[B],-1,d=.8); label(430,560,'big step',A+.3,'yellow',44); label(1490,560,'hardly moves',B+.1,'err',44)
    else:
        q=[cue(2,'A method'),cue(2,'It takes'),cue(2,'Then it divides')]; F=[('step','out',q[1]-.5,190),('=',q[1]-.3,60),('learning rate','yellow',q[1]-.3,370),('×',q[1],60),('average slope','err',q[1]+.2,390),('÷',q[2],60),('usual size','p',q[2]+.5,310)]; x=960-sum(i[-1] for i in F)/2
        for i in F:
            if len(i)==4: bx(x+6,212,i[3]-12,96,i[0],i[1],46,None,i[2])
            else: label(x+30,280,i[0],i[1],INK,60)
            x+=i[-1]
        n=cue(2,'Now both'); T_=[n,n+.9]; walk(HA,[-.88,-.55,-.24],T_,-1,d=.7); walk(HB,[-.88,-.55,-.24],T_,-1,d=.7); label(960,560,'Adam',cue(2,'called Adam'),'p',72); label(960,630,'similar steps',n+.6,'out',44)
        label(960,725,'big steps at once?',cue(3,"So big steps"),'yellow',42)
        us=cue(2,'usual size'); fw=cue(2,'for that weight')-.3
        for X,Y,w,s,t in ((430,455,280,'usually large',us),(1490,600,48,'usually small',fw)):
            gone=ez(cue(3,'Adam has hardly'),.6); box(X-w/2,Y,w*ez(t+.2)*(1-gone),30,P['p'][1],None,0,8); label(X,Y+34,'?',cue(3,'Adam has hardly')+.4,'p',80)
            with al(1-gone): label(X,Y-24,s,t,'p',38)
        if g<n-.05: slope(HA,-.88,q[1]+.2); slope(HB,-.88,q[1]+.2,110)
HW=(960,760,610,300); SZ=[.04,.08,.15,.23,.17,.11,.07,.04]; UW=[-.92+sum(SZ[:i]) for i in range(9)]
def s06(b):
    hill(HW,-1 if G_()>1 else .05); a,g_,c=cue(0,'The first steps'),cue(0,'and then they'),cue(1,'So later'); T_=[a+.2,g_,g_+.8,g_+1.6]+[c+.1+i*.7 for i in range(4)]
    walk(HW,UW,T_,.2,d=.6); line([(420,862),(1500,862)],MUT,4,ez(.4))
    for i,s in enumerate(SZ): h=760*s*ez(T_[i],.5); box(460+i*130,860-h,90,h,P['out' if i<4 else 'yellow'][1],None,0,8)
    label(380,852,'step size',a,INK,42,'r'); label(655,912,'warm-up',cue(0,"That's called"),'out',42); label(1175,912,'smaller and smaller',c+.6,'yellow',42)
    j=cue(1,'a big step'); o=arc(HW,UW[4],.62)
    if b[1]<G_()<c+.1:
        with al(1-ez(c-.4,.4)): curve(o,TX['err'],j,1.2,6,[14,12])
        with al(ez(j+1)*(1-ez(c-.4,.4))): dot(*o[-1],22,P['err'][1])
    label(960,300,'a real model?',cue(2,"Real models"),INK,50)
def s07(b):
    MX=40000; y_=lambda s:min(s**-.5,s*4000**-1.5)/4000**-.5; F=chart(230,800,1700,300,'training steps','learning rate',.2); r,w,f=cue(0,'and rises'),cue(0,'This warm-up'),cue(1,'the learning rate falls')
    U=[(0,0),(.1,.93)]; D_=[(s/MX,.93*y_(s)) for s in range(4000,MX+1,900)]; d1,d2=2.2,6.5; k,m=ez(r,d1),ez(f,d2); at=4000*k+36000*m
    label(1690,340,'optimizer: Adam',cue(0,'trained with')-.3,'p',52,'r')
    n=36
    for i in range(n):
        s=(i+.5)/n*MX; h=500*.93*y_(s)*max(0,min(1,(at-s)/450)); X,Y=F((i+.5)/n,0); box(X-14,Y-3-h,28,h,P['out' if s<4000 else 'yellow'][0],None,0,3)
    series(F,U,'out',r,d1,False,None,10); series(F,D_,'yellow',f,d2,False,None,10)
    x,y=F(.1,0)
    line([(x,y),(x,y-455)],TX['out'],4,ez(w),False,[12,12]); label(x,y+44,'4,000',cue(0,'four thousand'),'out',42); label(x+40,345,'warm-up',w,'out',48,'l')
    label(820,540,'then smaller and smaller',cue(1,'then more'),'yellow',46,'l')
    p=F(.1*k,.93*k) if m<=0 else F(.1+.9*m,.93*y_(4000+36000*m))
    with al(ez(.4)): dot(*p,24,P['w'][1])
    note('The curve of Equation 3, with 4,000 warm-up steps. It shows the first 40,000 steps.')
def s08(b): short([('feel the slope, take a small step down','yellow',.2),('momentum smooths the path','w',cue(0,'Momentum')),('Adam: every weight gets its own step size','p',cue(0,'Adam gives')),('steps start small, grow, then shrink','out',cue(0,'And the steps'))])
