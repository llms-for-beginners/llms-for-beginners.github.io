import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one picture all the way through: a kitchen (recipe, steps, bowls on a table) that becomes weights, layers, results in memory.
# orange = weights / recipe, blue = words and the way forward, red = correction and the way back, green = results / bowls, purple = memory / table, yellow = work and doing it again
META={'s00':(-1,'','Title'),'s01':(0,'The idea','Count before you start'),'s02':(1,'Parameters','Rows times columns'),'s03':(1,'FLOPs','The work of one weight'),'s04':(1,'FLOPs','The work of training'),'s05':(2,'Memory','What has to stay on the table'),'s06':(2,'Recomputation','Throw away, and do it again'),'s07':(3,'Section 5.6, Appendix','Is recomputation worth it?'),'s08':(4,'In short','What to remember')}
FIG={'s07':'Drawn from Figure 17'}
CH=['The idea','The rule','A closer look','In the paper','In short']
def bowl(cx,y,w,c,t,a=1):
    "a bowl of soup, y = its rim"
    with al(ez(t,.35)*a):
        if kit.G.probe or kit.G.alpha<=.003: return
        x=kit.ctx; x.new_path(); x.arc(cx,y,w/2,0,math.pi); x.close_path(); kit.src(P[c][1]); x.fill(); box(cx-w/2-9,y-10,w+18,18,TX[c],None,0,9); box(cx-w*.2,y+w/2-7,w*.4,12,P[c][1],None,0,5)
def table(x,y,w,h,t):
    with al(ez(t)): box(x,y,w,22,P['p'][1],None,0,8); box(x+30,y+22,22,h,P['p'][1],None,0,4); box(x+w-52,y+22,22,h,P['p'][1],None,0,4)
def grid(x,y,R,C_,s,t,every=.12,g=.08):
    "weights: R rows, C_ columns"
    for i in range(R):
        for j in range(C_):
            with al(ez(t+(i*C_+j)*every,.3)): box(x+j*s,y+i*s,s*(1-g),s*(1-g),P['w'][0],P['w'][1],3,8)
STEPS=('wash','chop','fry','boil')
def s00(b):
    T(b,['Parameters, FLOPs and memory:','count before you build'],16,'Making it big','2104.04473','cs336.stanford.edu')
    grid(1330,560,2,3,120,-1)
    for j in range(3): box(1330+j*120,450,110,80,P['in'][0],P['in'][1],3,8)
    for i in range(2): box(1710,560+i*120,80,110,P['out'][0],P['out'][1],3,8)
def s01(b):
    X=(350,960,1570); q=(cue(0,'How long is'),cue(0,'How much work'),cue(0,'And does everything')); n=(cue(1,'Its parameters'),cue(1,'The FLOPs'),cue(1,'And the memory'))
    page(X[0]-120,225,240,310,q[0],'w',7)
    person(X[1],290,50,.1,'yellow'); pulse([(X[0],660),(X[2],660)],b[1]+.1,b[1]+2.2,TX['yellow'],16)
    for i,s in enumerate(STEPS): bx(X[1]-250+i*127,430,118,95,s,'yellow',34,None,q[1]+.4+i*.25)
    table(X[2]-250,430,500,90,q[2])
    for i in range(4): bowl(X[2]-180+i*120,372,96,'out',q[2]+.4+i*.25)
    for i,(s,m,c) in enumerate((('the recipe','parameters','w'),('the work','FLOPs','yellow'),('the table','memory','p'))):
        label(X[i],605,s,q[i]+.2,INK,46); arrow((X[i],635),(X[i],710),n[i]-.1,TX[c],7); bx(X[i]-240,730,480,130,m,c,60,None,n[i]+.1)
    z=cue(1,'How do you')
    with al(ez(z)): box(X[0]-262,205,524,672,None,TX['yellow'],5,18)
L4=lambda i:370+i*394
def lays(y,t,h=130,every=.15,w=270):
    for i in range(4): bx(L4(i)-w/2,y,w,h,f'layer {i+1}','w',46,None,t+i*every)
def s02(b):
    g=G_(); gx,gy=430,430; w_,i_,o_=cue(0,'called weights'),cue(0,'three numbers'),cue(0,'and two')
    if g<b[2]-.05:
        s=150
        for j in range(3): bx(gx+j*s,gy-150,138,100,'','in',40,None,i_+j*.15)
        for i in range(2): bx(gx+3*s+50,gy+i*s,100,138,'','out',40,None,o_+i*.2)
        label(gx+219,gy-178,'inputs',i_+.3,'in',44); label(gx+3*s+180,gy+s+8,'outputs',o_+.3,'out',44,'l')
        grid(gx,gy,2,3,s,.3,.2); label(gx+219,gy+2*s+60,'weights',w_,'w',50); la=cue(0,'Each layer')
        with al(ez(la)): box(gx-22,gy-20,482,332,None,MUT,3,16,[12,10])
        label(gx-45,gy+155,'one layer',la+.2,'gray',44,'r'); pulse([(gx+69,gy+280),(gx+369,gy+280)],cue(0,'They make'),la-.2,TX['yellow'],16)
        e=cue(1,'Every input'); f=cue(1,'So you count')
        for k in range(6):
            i,j=divmod(k,3); u=e+k*.45; a=ez(u,.2)*(1-ez(u+.5,.2))
            with al(a): box(gx+j*s,gy+i*s,138,138,P['w'][1],None,0,8); box(gx+j*s,gy-150,138,100,P['in'][1],None,0,8); box(gx+3*s+50,gy+i*s,100,138,P['out'][1],None,0,8)
        label(1480,470,'rows × columns',f,INK,60); label(1480,570,'2 × 3 = 6',f+.7,'w',76)
    elif g<b[3]-.05:
        s=75; t=b[2]; q=cue(2,'four times'); a=q+1.4
        for j in range(6): bx(gx+j*s,gy-150,67,100,'','in',30,None,-1 if j<3 else t+.4+(j-3)*.12)
        for i in range(4): bx(gx+6*s+50,gy+i*s,100,67,'','out',30,None,-1 if i<2 else t+1.2+(i-2)*.2)
        label(gx+219,gy-178,'twice as many inputs',t+.4,'in',44); label(gx+6*s+180,gy+130,'twice as',t+1.2,'out',44,'l'); label(gx+6*s+180,gy+185,'many',t+1.2,'out',44,'l')
        for k,(di,dj) in enumerate(((0,0),(0,3),(2,0),(2,3))): 
            with al(ez(-1 if k==0 else q-.5+k*.35)): [box(gx+(dj+j)*s,gy+(di+i)*s,67,67,P['w'][0],P['w'][1],3,6) for i in range(2) for j in range(3)]
        for k,(di,dj) in enumerate(((0,0),(0,3),(2,0),(2,3))):
            with al(ez(a+k*.3)): box(gx+dj*s-3,gy+di*s-3,3*s-2,2*s-2,None,TX['yellow'],5,8)
        label(gx+219,gy+4*s+60,'weights',-1,'w',50); label(1540,540,'4 × 6 = 24',q+.5,'w',76); label(1540,640,'four times as many',q+.9,'yellow',46)
    else:
        t=b[3]; r,m,k,z=cue(3,'thousands'),cue(3,'and a model'),cue(3,'billions'),cue(3,'So what')
        for i in range(4):
            q=.0 if i==0 else m+i*.35; q=t+.05 if i==0 else q
            with al(ez(q)): box(L4(i)-150,330,300,300,P['w'][0],P['w'][1],4,14); 
            for a in range(1,12): 
                with al(ez(q)*.75): line([(L4(i)-150+a*25,334),(L4(i)-150+a*25,626)],P['w'][1],2); line([(L4(i)-146,330+a*25),(L4(i)+146,330+a*25)],P['w'][1],2)
            label(L4(i),690,f'layer {i+1}',q+.1,'w',44)
            if i: arrow((L4(i-1)+158,480),(L4(i)-158,480),q,MUT,5)
        label(L4(0),300,'thousands × thousands',r,INK,40,w=480); label(960,830,'billions of weights',k,'w',72)
        with al(ez(z)): box(L4(0)-150+8*25,330+5*25,25,25,TX['yellow'],INK,4,2)
def s03(b):
    if G_()<b[1]-.05:
        a,m,p,tw_,f=cue(0,'one input'),cue(0,'and multiplies'),cue(0,'Then it adds'),cue(0,"That's two"),cue(0,'is called'); y=500
        bx(130,y-85,240,170,'input','in',50,None,a); bx(560-120,y-255,240,120,'weight','w',50,None,.1)
        arrow((385,y),(495,y),m-.2,TX['in'],7); arrow((560,y-125),(560,y-65),m,TX['w'],7)
        with al(ez(m)): dot(560,y,56,P['yellow'][1]); text(560,y+24,'×',74,BG,1,an='c')
        arrow((625,y),(1035,y),p-.2,MUT,7); label(830,y-26,'result',p-.1,INK,42)
        with al(ez(p+.2)): dot(1100,y,56,P['yellow'][1]); text(1100,y+25,'+',78,BG,1,an='c')
        arrow((1165,y),(1300,y),p+.8); bx(1320,y-85,260,170,'sum','out',54,None,p+1)
        label(560,y+130,'1 step',tw_,'yellow',50); label(1100,y+130,'1 step',tw_+.4,'yellow',50); label(960,790,'2 FLOPs',f,'yellow',90); label(960,865,'floating-point operations',cue(0,'a floating'),INK,46)
    else:
        e,f,z=cue(1,'Every weight'),cue(1,'So the rule'),cue(1,"In training"); s=150; gx,gy=1160,330
        for i in range(4): bx(230,300+i*105,300,88,'','in',46,None,b[1]+.1+i*.3)
        with al(1): [box(gx+j*s,gy+i*s,138,138,P['w'][0],P['w'][1],3,8) for i in range(2) for j in range(3)]
        label(gx+219,gy-40,'weights',-1,'w',50); label(380,268,'words',b[1]+.3,'in',50)
        for k in range(6):
            i,j=divmod(k,3); u=e+.9+k*.4; label(gx+j*s+69,gy+i*s+92,'2',u,'yellow',66)
        for n in range(4):
            st=e+.8+n*1.6; pulse([(540,344+n*105),(640,344+n*105),(640,480),(1130,480)],st,st+1.4,TX['in'],15)
        arrow((570,480),(1140,480),b[1]+1.2,MUT,6)
        label(960,810,'2 FLOPs × weights × words',f+.3,'yellow',68); pulse([(600,850),(1320,850)],z,z+2.4,TX['yellow'],16)
        note('Counts the multiplications with weights. A model reads tokens: words, or parts of words.')
def s04(b):
    g=G_(); fw,bk,n1,n2=cue(0,'First, the words'),cue(0,'So a correction'),cue(0,"That's the forward"),cue(0,"That's the backward")
    lays(330,.1); y1,y2=300,500
    for i in range(4):
        x=L4(i); j=3-i; q=fw+.2+i*.3; arrow((x-130,y1),(x+130,y1),q,TX['in'],8); arrow((L4(j)+130,y2),(L4(j)-130,y2),bk+.3+i*.3,TX['err'],8)
    U=270; x0=640
    label(610,650,'forward pass',n1,'in',48,'r'); bx(x0,595,U,90,'1','in',52,None,n1+.2); label(610,770,'backward pass',n2,'err',48,'r')
    c1,c2=cue(1,'how to change'),cue(1,'and what to pass')
    with al(ez(n2+.2)): box(x0,715,U*2+10,90,None,P['err'][1],3,12,[12,10])
    bx(x0,715,U,90,'its weights','err',42,None,c1); bx(x0+U+10,715,U,90,'the layer before','err',42,None,c2)
    label(x0+2*U+50,776,'twice as much',cue(1,'twice as much'),'err',46,'l')
    if g>b[1]:
        for i in range(4):
            x=L4(3-i); 
            with al(ez(c1+i*.1)*(1-ez(c2))): box(x-143,322,286,146,None,TX['err'],6,16)
            if i<3: pulse([(x-140,y2+30),(L4(2-i)+140,y2+30)],c2+i*.25,c2+1+i*.25,TX['err'],15)
    z=cue(2,"Training also"); pulse([(520,915),(1400,915)],z,z+2.4,TX['yellow'],16)
    label(960,890,'training = about 3 × the work of reading',cue(2,'about three'),'yellow',54)
# the table / the memory, with the row of steps / layers above it
K4=lambda i:760+i*300
MY=490
def rowtop(kind,t,every=.15):
    for i in range(4): bx(K4(i)-115,300,230,110,STEPS[i] if kind=='k' else f'layer {i+1}','yellow' if kind=='k' else 'w',46,None,t+i*every)
def mem(t,s='memory',c='p'):
    with al(ez(t)): box(100,MY,1720,390,'#171426',P[c][1],5,18)
    label(110,MY-22,s,t,c,50,'l')
RW=lambda k:MY+30+k*118
def res(i,k,t,c='out',a=1):
    with al(a): bx(K4(i)-115,RW(k),230,100,'result',c,40,None,t)
def ghost(i,k,t):
    with al(ez(t)*.8): box(K4(i)-115,RW(k),230,100,None,MUT,3,12,[10,9])
def backs(t,every=.35,y=440):
    for i in range(3): j=3-i; arrow((K4(j),y+4),(K4(j-1)+12,y+4),t+i*every,TX['err'],7)
def kitchen(t,bowls,rec=-1):
    person(230,330,46,t,'gray'); label(330,355,'the cook',t+.1,'gray',42,'l'); rowtop('k',t); table(100,740,1720,110,t+.1); page(160,520,170,210,rec,'w',5); label(350,650,'recipe',rec+.1,'w',42,'l')
def s05(b):
    g=G_()
    if g<b[1]-.05:
        e,w,k=cue(0,'the soup is'),cue(0,'But which'),cue(0,'keeps a'); kitchen(.2,None,.6)
        for i in range(3): arrow((K4(i)+122,355),(K4(i+1)-122,355),.8+i*.1,MUT,5)
        label(K4(3),265,'too salty!',e,'err',48,w=300); pulse([(K4(0),440),(K4(3),440)],w+.1,w+1.7,TX['err'],16); label(960,265,'which step went wrong?',w,'yellow',46)
        for i in range(4): arrow((K4(i),425),(K4(i),590),k+i*.35,MUT,5); bowl(K4(i),625,170,'out',k+.2+i*.35)
        label(1210,825,'a bowl from every step',k+1.8,'out',46)
        return
    t=b[1]; w_,r,c=cue(1,'The weights'),cue(1,'But the result'),cue(1,'until the')
    rowtop('l',t); mem(w_-.3); bx(130,RW(0),440,100,'weights','w',46,None,w_)
    for i in range(3): arrow((K4(i)+122,355),(K4(i+1)-122,355),t+.4+i*.1,TX['in'],6)
    for i in range(4): res(i,0,r+.3+i*.4)
    with al(1-ez(cue(3,'And with'))): backs(c+.3)
    label(330,265,'the correction comes back',c+.3,'err',42,w=480) if g<b[2] else None
    bx(130,RW(1),215,100,'corrections','err',34,None,cue(2,'room for')+.4); bx(355,RW(1),215,100,'notes','p',40,None,cue(2,'and often')+.3)
    m,f=cue(3,'there are more'),cue(3,'the memory is')
    label(1210,265,'more text at once',cue(3,'more text'),'in',46)
    for k in (1,2):
        for i in range(4): res(i,k,m+(k-1)*1.1+i*.22)
    with al(ez(f)): box(100,MY,1720,390,None,P['err'][1],9,18)
    label(350,RW(2)+62,'full!',f+.1,'err',72)
def s06(b):
    g=G_()
    if g<b[1]-.05:
        k,p,n,d,r=cue(0,'Keep only'),cue(0,'and pour'),cue(0,'If you need'),cue(0,'take the bowl'),cue(0,'and repeat'); kitchen(-1,None)
        label(960,265,'keep some bowls',k,'out',46) if g<n else label(960,265,'cook that step again',r,'yellow',46)
        for i in range(4):
            keep=i in (0,2); bowl(K4(i),625,170,'out',-1,1 if keep else 1-ez(p+i*.15,.7))
            with al(ez(k)*(1-ez(p)) if keep else 0): box(K4(i)-110,600,220,125,None,TX['yellow'],5,14)
            if not keep:
                with al(ez(p+.5+i*.15)*(1-(ez(r+1.4) if i==3 else 0))): box(K4(i)-95,612,190,105,None,MUT,3,14,[10,9])
        label(K4(3)-70,825,'needed again',n,'err',42,w=300); path([(K4(2)+30,600),(K4(2)+30,470),(K4(3),470),(K4(3),425)],d+.2,TX['yellow'],8)
        with al(ez(r)): box(K4(3)-123,292,246,126,None,TX['yellow'],6,16)
        arrow((K4(3)+75,425),(K4(3)+75,585),r+.8,TX['yellow'],8); bowl(K4(3),625,170,'yellow',r+1.4)
        return
    th,c,ag,nm,ac=cue(1,'It throws'),cue(1,'When the'),cue(1,'it computes'),cue(1,'This is called'),cue(1,'An activation')
    rowtop('l',-1 if g>b[1]+.6 else b[1]-.2,0); mem(-1); bx(130,RW(0),440,100,'weights','w',46,None,-1); bx(130,RW(1),215,100,'corrections','err',34,None,-1); bx(355,RW(1),215,100,'notes','p',40,None,-1)
    two=g>=b[2]-.05; fr,pr=cue(2,'So memory'),cue(2,'one more')
    for i in range(4):
        for k in range(3):
            if i in (0,2): res(i,k,-1)
            else:
                q=th+.4+(i//2)*.3+k*.12; res(i,k,-1,a=1-ez(q)); ghost(i,k,q)
                if i==3 and not two: res(i,k,ag+.5+k*.15,'yellow')
                if i==3 and two: res(i,k,-1,'yellow',1-ez(fr-.2))
                if two:
                    with al(ez(fr+.2)): box(K4(i)-115,RW(k),230,100,None,TX['out'],4,12)
    if not two:
        path([(K4(3)+145,265),(K4(3)+145,355),(K4(3)+122,355)],c,TX['err'],8); label(K4(3)+130,262,'correction',c,'err',42,'r')
        if g<nm: path([(K4(2)+60,RW(0)-6),(K4(2)+60,450),(K4(3),450),(K4(3),418)],ag,TX['yellow'],8)
        else: path([(K4(2)+60,RW(0)-6),(K4(2)+60,450),(K4(3),450),(K4(3),418)],-1,TX['yellow'],8)
        label(600,262,'activation recomputation',nm,'yellow',56,w=900)
        label(350,RW(2)+42,'activation:',ac,'out',44); label(350,RW(2)+92,'the result of a layer',ac+.5,'out',40,w=430)
    else:
        for i in (1,3): label(K4(i),RW(1)+64,'free',fr+.4,'out',50)
        label(1210,262,'one more forward pass',pr,'yellow',50)
        for i in range(4): arrow((K4(i)-130,440),(K4(i)+130,440),pr+.2+i*.3,TX['yellow'],8)
WITH=(.6,1.0,1.8,3.0,4.3,5.7,6.8,7.4,7.8); WO=(.7,1.3,2.3,3.9)   # read off Figure 17
def s07(b):
    q=(cue(0,'One part'),cue(0,'one part for doing'),cue(0,'and two parts')); U=330; X0=230; m=ez(b[1]-.1,.8) if G_()>b[1]-.2 else 0; Y=lerp(300,205,m); H=lerp(150,92,m); z=cue(0,'instead of')
    if m<1:
        with al(ez(.2)*(1-m)): box(X0,Y,4*U+24,H,None,MUT,3,12,[12,10])
        with al(ez(z)*(1-m)): text(960,570,'without doing it again:',46,INK,1,an='c')
        for x,w,s,c,t in ((X0,U,'forward','in',z+.3),(X0+U+8,2*U+8,'backward','err',z+.6)):
            with al(1-m): bx(x,620,w,150,s,c,50,None,t)
        with al(1-m): label(X0+3*U+50,712,'3 parts',z+.9,INK,50,'l')
    for (s,c,k,w),t in zip((('forward','in',0,1),('again','yellow',1,1),('backward','err',2,2)),q): bx(X0+k*(U+8),Y,U*w+8*(w-1),H,s,c,50,None,t)
    label(X0+4*U+50,Y+H/2+17,'4 parts',cue(0,"That's four"),INK,50,'l')
    if G_()<b[1]-.05: return
    s1,ba,sm,la,tw2=cue(1,'Then it measures'),cue(1,'A batch is'),cue(1,'With small'),cue(2,'makes room'),cue(2,'up to twice')
    F=chart(330,800,1290,385,'','',s1); label(330,362,'speed',s1+.1,'gray',40,'c'); label(810,890,'batch: texts at once',ba,'in',44)
    for i in range(9): label(F(.04+i*.115,0)[0],845,str(2**i),ba+.3+i*.2,INK,36) 
    f=lambda V:[(.04+i*.115,v/8.4) for i,v in enumerate(V)]
    series(F,f(WO),'gray',sm-1.2,1); series(F,f(WITH[:4]),'yellow',sm+.2,1); series(F,f(WITH)[3:],'yellow',la,2.2)
    label(F(.42,0)[0],F(0,3.9/8.4)[1]-26,'without',sm-.4,'gray',42,'r'); label(1310,418,'with recomputation',max(sm+.8,-1),'yellow',46,'l',500)
    label(F(.42,0)[0]+10,F(0,1.4/8.4)[1],'slower',sm+1,'err',42,'l'); [pulse([F(*q_) for q_ in f(V)],sm+2.2,sm+2.2+d_,TX[c_],15) for V,d_,c_ in ((WO,1.6,'gray'),(WITH[:4],2.3,'yellow'))]
    y1,y2=F(0,3.9/8.4)[1],F(0,7.8/8.4)[1]
    with al(ez(tw2)): line([(F(.385,0)[0]+16,y1),(1340,y1)],MUT,3,1,False,[10,9]); line([(1320,y1),(1320,F(0,6.9/8.4)[1])],TX['out'],8,1,True)
    pulse([F(*q_) for q_ in f(WITH)],tw2+1.5,tw2+7,TX['out'],15); label(1345,580,'up to 2 × as fast',tw2+.2,'out',50,'l',480)
    label(1345,700,'the chips wait less',cue(2,'because the'),INK,44,'l',480)
    note('Section 5.6: a model with 145 billion parameters on 128 chips. Points read off Figure 17. The count of 4 parts: Appendix.')
def s08(b):
    short([('weights = rows × columns','w',.2),('2 FLOPs for each weight and word','yellow',cue(0,'Each weight')),('training: about 3 × the work','err',cue(0,'and about')),('memory full? throw away, compute again','out',cue(0,'If the results'))])
    z=cue(0,'throw some')
    with al(ez(z)): box(218,693,1484,157,None,TX['yellow'],5,16)
