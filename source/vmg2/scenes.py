import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math'); sys.path.insert(1,'/home/stickbot/Downloads/research-videos/source/vmg2')
from mcom import *
import sim
# paper colors (Figures 3 and 4): blue = forward and the words' vectors, green = backward, gray = waiting. teal = layers, purple = attention heads, orange = neurons, yellow = cuts, exchanges, look here
# everywhere: the model runs from left to right, a cut between layers is upright, a cut inside a layer is level
color('fw','#1D2A47','#6F93D8','#9DB9EE'); color('fw2','#22304F','#A9C1EE','#C9D8F6'); color('bw','#1E361B','#86B86B','#A9D690'); color('bw2','#26402A','#BBDCA6','#D3EBC4'); color('lay','#123233','#3FA79F','#7FD6CE'); color('wood','#3A2A1C','#A9794E','#D9AE84')
kit.FIGPRE='Paper: '
CH=['1 Why','2 Three ways','2.2 Pipeline','2.3 Tensor','3 The mix','4.1 Sending','5 Results','Limits']
kit.SEC={0:'#DDE1E8',1:TX['purple'],2:BL,3:TX['orange'],4:TX['yellow'],5:TX['lay'],6:TX['green'],7:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Why so many cards'),'s01b':(1,'Section 2','The whole model'),'s02':(1,'Section 2.1','Copies of the model'),'s03':(2,'Section 2.2','Cut between the layers'),'s04':(2,'Section 2.2','Microbatches'),'s04b':(2,'Section 2.2','The pipeline bubble'),'s05':(2,'Section 2.2','What a card has to keep'),'s05b':(2,'Section 2.2','One forward, one back'),
's06':(2,'New in this paper','Interleaving'),'s06b':(2,'New in this paper','Shorter waits'),'s06c':(2,'New in this paper','Half the bubble'),'s06d':(2,'New in this paper','More to send'),
's07':(3,'Section 2.3','Cut inside every layer'),'s08':(4,'Section 3','What the cuts send'),'s09':(4,'Section 3','Which cut goes where'),'s10':(5,'Section 4.1','Send it only once'),'s10b':(5,'All together','The whole path'),
's11':(6,'Section 5.1','A trillion parameters'),'s11b':(6,'Section 5.1','At full size'),'s12':(6,'Section 5.1','A whole training'),'s13':(6,'Section 5.2','Against ZeRO'),'s16':(6,'Section 5.3','The new schedule'),'s17':(6,'Section 5.4','The best mix'),'s18':(7,'Limits','What to keep in mind'),'s19':(7,'In short','What to remember')}
FIG={'s04b':'Figure 3','s05':'Figure 3','s05b':'Figure 4','s06b':'Figure 4','s06c':'Figure 4','s07':'Figure 5','s10':'Figure 9','s11b':'Table 1','s13':'Table 2','s16':'Figure 12','s17':'Figure 13','s18':'Sections 1 and 5'}
WORDS=('the','cat','drank')
# ---- the model: a layer is an upright box, attention heads on the left, neurons of the MLP on the right
def vlayer(x,y,w,h,n=4,c='lay',a=1,hd=1,nr=1,cut=0):
    if kit.G.probe or kit.G.alpha*a<=.003: return
    with al(a):
        box(x,y,w,h,mix(BG,P[c][0],.7),P[c][1],3,min(12,w*.12)); H=(h-14)/n; r=min(H*.32,w*.15)
        for i in range(n):
            cy=y+7+H*(i+.5)
            with al(hd): box(x+w*.29-r*1.15,cy-r,r*2.3,r*2,P['purple'][1],None,0,r*.4)
            with al(nr): dot(x+w*.71,cy,r,P['orange'][1])
        if cut:
            for i in range(1,n): 
                with al(cut): line([(x+3,y+7+H*i),(x+w-3,y+7+H*i)],TX['yellow'],2.5)
def strip(x,y,w,h,a=1,c='fw',n=8,lit=None,dim=.16):
    "a word's vector: a row of numbers. lit = how visible each number is"
    if kit.G.probe or kit.G.alpha*a<=.003: return
    with al(a):
        for k in range(n):
            q=lit(k) if lit else 1
            box(x+k*w/n+1,y,w/n-2,h,None,LINE,1.5,3)
            with al(q): box(x+k*w/n+1,y,w/n-2,h,P[c+('' if k%2 else '2')][1],None,0,3)
SPOT={'s02':'copy','s03':'between','s04':'between','s04b':'between','s05':'between','s05b':'between','s06':'between','s06b':'between','s06c':'between','s06d':'send','s07':'inside','s08':'both','s09':'both','s10':'send','s10b':'both'}
def mini(m):
    "the small model in the header: where is the cut that this slide is about?"
    X=[1040+i*82 for i in range(4)]; y,h=104,60
    text(1010,y+39,'words',22,MUT,an='r'); text(1366,y+39,'next word',22,MUT)
    if m=='copy': box(1036,y-7,324,h,BG,TX['pink'],2.5,8); box(1029,y-1,324,h+6,BG,TX['pink'],2.5,8)
    for x in X: vlayer(x-6,y+2,66,h-4,4)
    for i in range(3):
        if m in('between','both'): line([(X[i]+68,y-4),(X[i]+68,y+h+4)],TX['yellow'],5)
        if m=='send': line([(X[i]+60,y+h/2),(X[i]+76,y+h/2)],TX['yellow'],6,1,False); dot(X[i]+72,y+h/2,6,TX['yellow'])
    if m in('inside','both'): line([(X[0]-14,y+h/2),(X[3]+64,y+h/2)],TX['yellow'],5)
_frame=kit.frame
def frame2(sid,*a):
    _frame(sid,*a)
    if sid in SPOT: mini(SPOT[sid])
kit.frame=frame2
def fbox(x,y,w,h,c,a=1,r=6):
    with al(a): box(x,y,w,h,P[c][1],None,0,min(r,w/2,h/2))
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
def frame_(x,y,w,h,t,c='yellow',lw=6,t1=None,dash=None):
    with al(ez(t,.4)*(1-ez(t1,.3) if t1 else 1)): box(x,y,w,h,None,TX[c],lw,16,dash)

def sched(R,x0,y0,u,h,g,tau,num=False,gray=0,end=None,names=True,sz=34,t=0):
    "when each card does what (Figures 3 and 4), up to time tau. gray = how visible the waiting is"
    o,_=R; end=end or _
    for d in range(4):
        y=y0+d*(h+g); 
        if names: label(x0-20,y+h/2+13,f'card {d+1}',t+d*.12,INK,36,'r')
        with al(ez(t)): box(x0,y,end*u,h,NEU,None,0,6)
        if gray:
            p=0
            for k,m,c,a,b_ in sorted(o[d],key=lambda q:q[3])+[('',0,0,end,end)]:
                if a-p>.01:
                    with al(gray): box(x0+p*u+2,y,(a-p)*u-4,h,P['gray'][1],None,0,5)
                p=b_
        for k,m,c,a,b_ in o[d]:
            if tau>a:
                C=('fw' if k=='F' else 'bw')+('2' if c else ''); w=(min(b_,tau)-a)*u; box(x0+a*u+1.5,y,max(1,w-3),h,P[C][1],None,0,min(5,w/2))
                if num and tau>=b_ and (m==0 or (k=='F' and d==0)): text(x0+(a+b_)/2*u,y+h/2+sz*.36,str(m+1),sz,BG,1,an='c')
def live(R,d,x):
    L=R[0][d]; return sum(1 for q in L if q[0]=='F' and q[4]<=x)-sum(1 for q in L if q[0]=='B' and q[4]<=x)
def s00(b): title_slide(b[0],'Megatron-LM on GPU Clusters',['Efficient Large-Scale Language Model Training','on GPU Clusters Using Megatron-LM'],'Deepak Narayanan, Mohammad Shoeybi, Jared Casper, Patrick LeGresley, et al.','NVIDIA, Stanford University, Microsoft Research · April 2021',[('Paper','arxiv.org/abs/2104.04473'),('Code','github.com/NVIDIA/Megatron-LM')])
def s01(b):
    y_,m,w,tk,z=cue(0,'almost three'),cue(1,'many cards'),cue(1,'they wait'),cue(1,'spend their time'),b[1]+7.2; o=cue(0,'a single')
    if G_()<b[1]-.05:
        card(130,330,360,360,'one card',.05); label(310,540,'GPT-3',.6,'blue',56); pulse([(130,730),(490,730)],1.2,2.8,TX['blue'],15)
        n=ez(o+.2,3.2)*288; u=48
        for i in range(288):
            x,y=620+(i%24)*u,235+(i//24)*u; 
            with al(.25+.75*(i<n)): box(x,y,u-7,u-7,P['orange'][1] if i<n else LINE,None,0,5)
        label(1190,870,'288 years, one square each',y_+.3,'orange',50)
        note('Calculated for an NVIDIA V100 card.'); return
    for i in range(12):
        x,y=150+(i%6)*280,250+(i//6)*300; card(x,y,190,190,None,(b[1]-.2 if i==0 else m+i*.12)); fbox(x+30,y+40,130,110,'blue',ez((b[1] if i==0 else m+.2+i*.12))*(1-.8*ez(w)*(i%6>1 and i<6)))
        if i<6 and i>1: frame_(x-14,y-26,218,242,w+(i-2)*.12,'red',5)
        if i>5 and i<11: arrow((x+205,y+75),(x+270,y+75),tk+(i-6)*.1,TX['yellow'],6); arrow((x+270,y+125),(x+205,y+125),tk+.1+(i-6)*.1,TX['yellow'],6)
    label(1130,520,'waiting',w+.3,'red',50); label(960,830,'talking',tk+.4,'yellow',50)
    pulse([(150,880),(1750,880)],z,z+1.8,TX['yellow'],16)
def al1(t,d):
    "even movement from 0 to 1. Logged, so that the renderer draws every step"
    x=max(0,min(1,(G_()-t)/d)); kit.G.log.append(round(x,3)); return x
def s01b(b):
    vv,nx,ly,at,ml,tk,hd,ba,gr,ac,mm=cue(0,'each word becomes'),cue(0,'the model guesses'),cue(1,'many transformer'),cue(1,'attention'),cue(1,'an MLP'),cue(2,'A layer takes'),cue(2,'hands them'),cue(3,'goes back'),cue(3,'the gradients'),cue(4,'remember'),cue(4,'take up')
    LX=(500,790,1200); Y,H=292,400; ys=[357+i*110 for i in range(3)]
    for i,w in enumerate(WORDS):
        bx(90,ys[i]-8,150,76,w,'gray',42,None,.1+i*.25)
        if G_()>vv: strip(275,ys[i]+10,150,40,ez(vv+i*.2))
    for j,x in enumerate(LX):
        with al(ez(ly+j*.3)): vlayer(x,Y,200,H,4,'lay',1,ez(at),ez(ml)); text(x+100,Y-16,('layer 1','layer 2','last layer')[j],34,TX['lay'],1,an='c')
    label(1095,Y+215,'…',ly+.8,INK,70,w=100)
    for i in range(3): arrow((432,ys[i]+30),(492,ys[i]+30),ly+.2,MUT,4); arrow((1408,ys[i]+30),(1480,ys[i]+30),nx-.2 if G_()<b[1] else nx,MUT,4)
    bx(1490,Y+90,150,220,'scores','gray',36,None,nx); arrow((1645,Y+200),(1690,Y+200),nx+.3,MUT,5); bx(1698,Y+155,140,90,'milk','yellow',42,None,nx+.4)
    label(600,Y+H+42,'heads',at+.3,'purple',40) ; label(890,Y+H+42,'neurons',ml+.3,'orange',34)
    for r in range(3):   # the three vectors pass from layer to layer
        t=tk+.4+r*2.9
        for i in range(3):
            for (x0,x1,q) in ((432,640,t),(640,870,t+1.1)):
                s=al1(q,1.05)
                if 0<s<1: strip(lerp(x0,x1,s)-60,ys[i]+14,120,32)
    label(745,Y-72,'the vectors move on',hd,'fw',40,w=560) if G_()<b[3]-.2 else label(960,Y-72,'backward pass: the gradients',gr,'bw',42,w=800)
    for r in range(3): [pulse([(1480,ys[i]+30),(480,ys[i]+30)],ba+.2+r*2.6+i*.15,ba+2.4+r*2.6+i*.15,TX['green'],15) for i in range(3)]
    for j,x in enumerate(LX):
        with al(ez(ac+j*.35)): box(x,770,200,92,NEU,P['fw'][1],3,10)
        if G_()>ac+j*.35: [strip(x+20,784+k*23,160,18,ez(ac+j*.35+k*.12)) for k in range(3)]
        arrow((x+188,Y+H+4),(x+188,762),ac+j*.35,TX['fw'],5)
    label(470,828,'kept: activations',ac+.5,'fw',40,'r',360)
    for j,x in enumerate(LX): frame_(x-10,760,220,112,mm+j*.15,'yellow',5)
def stackrow(x,y,w,h,k,t,n=4,every=.1,a=1):
    "k layers next to each other"
    for j in range(k): vlayer(x+j*w/k+4,y,w/k-8,h,n,'lay',a*ez(t+j*every))
def s02(b):
    ea,av,sm,fi,sp=cue(0,'each one reads'),cue(1,'average'),cue(1,'all copies stay'),cue(2,"doesn't fit"),cue(2,'spread over')
    for i in range(3):
        x=140+i*580; q=ez(sp,.6)
        card(x,330,480,250,None,.1+i*.4,'gray',a=1-q)
        for j in range(4): vlayer(x+24+j*110,355,102-14*q,200,4,'lay',ez(.3+i*.4+j*.08))
        with al(q): [box(x+12+j*117-j*7,330,106,250,None,TX['yellow'],4,12) for j in range(4)]
        for k in range(3): page(x+120+k*70,215,56,72,ea+i*.3+k*.1,'yellow',2,i*3+k)
        label(x+90,268,f'text {"ABC"[i]}',ea+i*.3,'yellow',40,'r',170) if False else None
        pulse([(x+240,290),(x+240,325)],ea+1+i*.2,ea+1.8+i*.2,TX['yellow'],13)
        arrow((x+190,600),(x+190,690),av+i*.12,TX['bw'],7); arrow((x+290,690),(x+290,602),sm-.4+i*.12,TX['bw'],7)
        pulse([(x+20,455),(x+460,455)],b[0]+1.6+i*.3,b[0]+3.6+i*.3,TX['fw'],14)
        frame_(x-14,308,508,294,fi+i*.15,'red',6,sp)
    with al(ez(av+.2)): box(140,696,1640,86,P['bw'][0],P['bw'][1],4,12)
    label(960,753,'average of all gradients',av+.4,'bw',46)
    label(960,868,'every copy: one model, spread over several cards',sp+.4,'yellow',46)
    pulse([(140,810),(1780,810)],sm+1,sm+3,TX['bw'],14)
CX=lambda k:100+k*440
def lay16(q,q0=None,t=0,mode=0):
    """sixteen layers on four cards. mode 0: q moves them from one long row onto the cards, four in a row each.
    mode 1: q moves them from there to two groups of two on each card"""
    for L in range(16):
        k,s=divmod(L,4); A=(CX(k)+18+s*92,420,86,230)
        if mode==0: Z=(100+L*108,250,98,150); W_=A; c='lay'
        else:
            u=L//8; k2,s2=divmod(L%8,2); Z=A; W_=(CX(k2)+50+s2*156,(265,555)[u],144,180); c=('fw','fw2')[u] if q>.5 else 'lay'
        e=q(L) if callable(q) else q; x,y,w,h=[lerp(m,n,e) for m,n in zip(Z,W_)]
        with al(ez(t+L*(.05 if mode else .12))): vlayer(x,y,w,h,4,c); text(x+w/2,y+h+38,str(L+1),32,INK,1,an='c')
def cards4(t,y=390,h=310,names=True,c='gray'):
    for k in range(4): card(CX(k),y,400,h,f'card {k+1}' if names else None,t+k*.12,c,True)
def msg(t,a,b_,y,c='fw',d=1.5):
    "the vectors of the three words move from one card to the next"
    s=al1(t,d); q=min(1,s*8,(1-s)*8) if 0<s<1 else 0
    if q<=0: return
    x=lerp(a,b_,s)
    for i in range(3): strip(x-75,y+i*32,150,26,q,c)
def s03(b):
    cu,g1,g2,dn,sd,ca,bk,ea=cue(0,'between the layers'),cue(0,'the first card gets'),cue(0,'the second card'),cue(1,'a vector for each'),cue(1,'It sends'),cue(1,'carries on'),cue(2,'the other way'),cue(2,'Each card sends')
    go=[g1,g2,g2+1.6,g2+2]
    if G_()>g1-.4: cards4(g1-.4)
    lay16(lambda L:ez(go[L//4]+(L%4)*.12,.9),None,.05)
    for k in range(3): line([(CX(0)+(k+1)*432-5,225),(CX(0)+(k+1)*432-5,455)],TX['yellow'],7,ez(cu+k*.2)*(1-ez(g1-.4,.3)),False,[16,12])
    Yv=230
    for k in range(3): arrow((CX(k)+404,535),(CX(k)+436,535),sd+k*.3,TX['fw'] if G_()<bk else TX['bw'],8) if G_()<bk-.1 else arrow((CX(k)+436,535),(CX(k)+404,535),bk+(2-k)*.2,TX['bw'],8)
    if G_()>=b[1]-.1:
        T=dn; done=ez(dn,.4)*(1-ez(sd,.2))
        for i,w in enumerate(WORDS):
            with al(ez(dn+i*.2)*(1-ez(bk-.4,.3))): text(CX(0)+110,Yv+34+i*44,w,36,INK,1,an='r')
        with al(1-ez(bk-.4,.3)):
            for i in range(3):
                x=lerp(CX(0)+130,CX(1)+110,ez(sd+.3,1.5)); strip(x,Yv+8+i*44,190,30,ez(dn+i*.2)*(1-ez(ca+1.8,.3)))
        pulse([(CX(0)+20,535),(CX(0)+380,535)],b[1]+.3,dn-.1,TX['fw'],16); pulse([(CX(1)+20,535),(CX(1)+380,535)],ca,ca+2,TX['fw'],16)
        msg(ca+2.1,CX(1)+200,CX(2)+200,Yv+10); 
    for r in range(1):
        for k in range(3): msg(ea-.2+k*1.1+r*3.7,CX(3-k)+200,CX(2-k)+200,Yv+10,'bw',1.1)
    label(960,870,'forward: the vectors of the words' if G_()<bk-.2 else 'backward: gradients',sd+.3 if G_()<bk-.2 else bk+.3,'fw' if G_()<bk-.2 else 'bw',46)
def rows(x0,y0,h,g,W_,t,sz=36):
    for d in range(4): label(x0-20,y0+d*(h+g)+h/2+13,f'card {d+1}',t+d*.1,INK,sz,'r'); fbox(x0,y0+d*(h+g),W_,h,'gray',.0); box(x0,y0+d*(h+g),W_,h,NEU,None,0,6)
def s04(b):
    on,wa,cu,mi,so,ne=cue(0,'only one card'),cue(0,'would wait'),cue(1,'is cut into'),cue(1,'called microbatches'),cue(1,'As soon as'),cue(1,'it starts with'); x0,W_=290,1540
    rows(x0,240,54,8,W_,.05); u=W_/32; tau=32*al1(b[0]+.8,max(3,b[1]-b[0]-3.2))
    label(110,222,'whole batch at once',.2,INK,38,'l')
    for d in range(4):
        y=240+d*62; a=d*8
        with al(ez(wa+d*.1)*.55): box(x0+2,y,a*u-4,54,P['gray'][1],None,0,5); box(x0+(a+8)*u+2,y,(24-a)*u-4,54,P['gray'][1],None,0,5)
        if tau>a: fbox(x0+a*u+2,y,(min(8,tau-a))*u-4,54,'fw')
    if G_()<b[1]-.1: pulse([(x0,520),(x0+W_,520)],b[0]+.9,b[1]-1.2,TX['fw'],15)
    if G_()>=b[1]-.1:
        label(110,585,'in microbatches',mi,'yellow',38,'l')
        for i in range(8):
            with al(ez(cu+i*.1)): page(480+i*72,532,54,66,cu+i*.1,'yellow',2,i)
        rows(x0,620,54,8,W_,b[1]); tau=11*al1(so-.3,5)
        for d in range(4):
            for m in range(8):
                a=d+m
                if tau>a: fbox(x0+a*u+1.5,620+d*62,(min(1,tau-a))*u-3,54,'fw')
                if tau>=a+1 and (d==0 or m==0): text(x0+(a+.5)*u,620+d*62+38,str(m+1),32,BG,1,an='c')
        label(960,908,'soon, all four work at once',ne+.8,'fw',44); pulse([(x0,612),(x0+W_,612)],ne+2.2,ne+4,TX['fw'],13)
def s04b(b):
    bk,up,nx,st,bu,mo=cue(0,'go back'),cue(0,'all weights'),cue(0,'Only then'),cue(1,'So at the start'),cue(1,'pipeline bubble'),cue(2,'With more')
    x0,y0,u=250,300,47.8; tau=11+22*al1(bk-.4,3.6); g=ez(st+.3)
    sched(sim.G,x0,y0,u,76,10,tau,True,g,t=.02)
    label(x0,275,'forward',.2,'fw',42,'l'); label(1200,275,'back',bk,'bw',42,'l')
    pulse([(x0,672),(1820,672)],bu-1.2,bu+.8,TX['gray'],14); pulse([(x0,672),(1820,672)],bu+1.6,bu+3.4,TX['gray'],14)
    line([(x0+33*u-2,290),(x0+33*u-2,650)],TX['yellow'],7,ez(up)); label(1826,275,'update',up,'yellow',42,'r')
    label(110,725,'gray: the bubble',bu,INK,46,'l')
    pulse([(x0,672),(1820,672)],nx,nx+1.6,TX['yellow'],14)
    for k,(n,f,q) in enumerate((('8 microbatches',9/33,mo+.1),('16 microbatches',9/57,mo+.8))):
        y=755+k*78; label(480,y+44,n,q,INK,38,'r',370); e=ez(q,.7); fbox(500,y,1320*e*(1-f)-4,60,'fw'); fbox(500+1320*e*(1-f),y,1320*e*f,60,'gray')
    pulse([(500,910),(1820,910)],mo+2,mo+3.8,TX['yellow'],14)
def keep(R,tau,t,n,cap):
    "the activations that the first card has to keep right now"
    m=max(live(R,0,tau*k/60) for k in range(61))
    label(110,712,'card 1 keeps the activations of',t,INK,42,'l',620)
    for i in range(8):
        x=250+i*197
        with al(ez(t+.2+i*.06)): box(x,745,180,104,NEU,LINE,3,12)
        if i<m: [strip(x+16,758+k*28,148,20) for k in range(3)]
def s05(b):
    ke,co,gp,al_,ei=cue(0,'has to keep'),cue(0,'comes back'),cue(1,'called GPipe'),cue(1,'go forward'),cue(1,'all eight'); x0,y0,u=250,250,47.8
    two=G_()>=b[1]-.1; tau=1.05 if not two else 8.1+8.9*al1(al_,2.4)
    if not two:
        a=al1(.5,1.6); tau=max(.01,a); 
        w=sim.G; sched(w,x0,y0,u,84,10,tau if G_()<co-.2 else 1,True,0,t=.05)
        pulse([(x0+24,292),(x0+24+3*47.8,292+3*94),(x0+24+9*47.8,292+3*94),(x0+24+31*47.8/1.5,292)],1.8,co+.8,TX['yellow'],16)
        path([(x0+24,246),(x0+24,218),(x0+48+31*47.8/1.5,218),(x0+48+31*47.8/1.5,246)],ke,TX['fw'],5); label(1400,215,'kept until then',ke+.5,'fw',38,'l',400) if False else None
        fbox(x0+31*47.8/1.5+1.5,250,2*47.8-3,84,'bw',ez(co)); label(x0+31*47.8/1.5+48,305,'1',co,BG,34)
    else: 
        tau=1+15.9*al1(b[1]-.05,max(2,ei-b[1]-.3)); sched(sim.G,x0,y0,u,84,10,tau,True,0,t=-9)
    keep(sim.G,tau,ke-.4,8,8); label(960,905,'all eight microbatches',ei,'red',46)
    frame_(238,733,1583,128,ei+.2,'red',6)
def s05b(b):
    fl,on,fo,bu=cue(0,'PipeDream-Flush'),cue(0,'As soon as'),cue(1,'more than four'),cue(1,'But the bubble'); x0,y0,u=250,250,47.8
    tau=33*al1(on-.2,b[1]-on-.2); sched(sim.O,x0,y0,u,84,10,tau,True,ez(bu),t=.05)
    label(x0,228,'forward',.4,'fw',38,'l'); label(x0+190,228,'back',.6,'bw',38,'l'); keep(sim.O,tau,.8,4,4)
    frame_(238,733,791,128,fo,'yellow',6); label(1050,905,'at most four',fo+.2,'yellow',46,'l') if False else label(633,905,'at most four',fo+.2,'yellow',46); label(1826,905,'bubble: as large as before',bu+.4,INK,42,'r')
    pulse([(250,640),(1827,640)],.9,3,TX['blue'],15); pulse([(250,640),(1827,640)],bu+1.4,bu+3.2,TX['yellow'],15)
def s06(b):
    sh,ow,fr,tw,fi,ni,ro,se,z=cue(0,'interleaved schedule'),cue(0,'So far'),cue(0,'in a row'),cue(1,'two smaller'),cue(1,'one and two'),cue(1,'nine and ten'),cue(2,'goes through all'),cue(2,'for the second half'),b[2]
    q=ez(tw,1.2)
    for k in range(4): card(CX(k),lerp(390,238,q),400,lerp(310,560,q),f'card {k+1}',.05+k*.1,'gray',True)
    lay16(q if G_()>b[1]-.2 else 0,None,.1,1)
    if G_()<b[1]-.1: label(960,300,'interleaved schedule',sh,'yellow',56); pulse([(110,535),(1810,535)],fr-.6,fr+1.6,TX['yellow'],16)
    else:
        frame_(CX(0)+38,253,332,240,fi,'yellow',5,b[2]-.2); frame_(CX(0)+38,543,332,240,ni,'yellow',5,b[2]-.2)
        for r in range(2):
            pulse([(110,355),(1815,355)],ro+r*2.1,ro+2+r*2.1,TX['fw'],17) if ro+r*2.1<cue(2,'Then it starts')-.5 else None
        t=cue(2,'Then it starts'); path([(1832,355),(1862,355),(1862,516),(66,516),(66,645),(96,645)],t,TX['yellow'],6); pulse([(1815,355),(1862,355),(1862,516),(66,516),(66,645),(110,645)],t,t+1.3,TX['fw2'],17); pulse([(110,645),(1815,645)],t+1.4,t+3.6,TX['fw2'],17)
        label(960,905,'first half: dark    second half: light',b[2]+.3,INK,40) if False else (label(780,908,'first half',ro,'fw',44,'r'),label(1120,908,'second half',t+.6,'fw2',44,'l'))
def s06b(b):
    wa,tl,nw,ha,en=cue(0,'had to wait'),cue(0,'each done four'),cue(1,'only two layers'),cue(1,'after half'),cue(1,'At the end'); x0,u=290,256
    for j,(R,y0,t,w,s) in enumerate(((sim.O,268,.05,1,'before: four layers on each card, in a row'),(sim.I,612,b[1]-.2,.5,'interleaved: two groups of two layers'))):
        if G_()<t: continue
        tau=6*al1(t+.8,3.4); label(110,y0-22,s,t+.1,'yellow' if j else INK,40,'l',1500)
        for d in range(4):
            y=y0+d*66; label(x0-20,y+41,f'card {d+1}',t+.2+d*.1,INK,36,'r'); box(x0,y,6*u,58,NEU,None,0,6)
            for k,m,c,a,b_ in R[0][d]:
                if a<6 and tau>a:
                    C=('fw' if k=='F' else 'bw')+('2' if c else ''); fbox(x0+a*u+2,y,(min(b_,tau,6)-a)*u-4,58,C)
                    if tau>=min(b_,6): text(x0+(a+min(b_,6))/2*u,y+41,str(m+1),34,BG,1,an='c')
        for d in range(1,4):
            with al(ez((wa if j==0 else nw)+d*.25)): box(x0+3,y0+d*66+3,d*w*u-8,52,mix(BG,P['gray'][1],.75),None,0,5)
        label(x0+1.5*w*u,y0+3*66+42,('12 layers','6 layers')[j],(tl if j==0 else ha)+.4,INK,38,w=3*w*u-20)
        frame_(x0-3,y0+3*66-4,3*w*u+4,66,(tl if j==0 else ha)+.2,'yellow',6)
    pulse([(290,890),(290+6*u,890)],en,en+2,TX['yellow'],15)
def s06c(b):
    dk,lt,ha,so,me=cue(0,'The dark'),cue(0,'the light'),cue(1,'half as large'),cue(1,'done sooner'),cue(1,'The cards need'); x0,u=250,47.8; e=33*al1(.7,4.2)
    sched(sim.O,x0,255,u,58,6,33 if G_()>1.6 else 33*al1(.1,1.5),False,ez(b[1]-.2),t=.02); sched(sim.I,x0,590,u,58,6,e,False,ez(b[1]-.2),t=.4)
    label(x0,238,'before',.1,INK,38,'l'); label(x0,573,'interleaved',.5,'yellow',40,'l')
    fbox(700,545,50,34,'fw',ez(dk)); label(765,573,'layers 1–8',dk,'fw',36,'l'); fbox(1010,545,50,34,'fw2',ez(lt)); label(1075,573,'layers 9–16',lt,'fw2',36,'l')
    line([(x0+28.5*u,580),(x0+28.5*u,850)],TX['yellow'],6,ez(so)); arrow((x0+33*u,535),(x0+28.7*u,535),so+.2,TX['yellow'],7); label(x0,905,'half the bubble',ha+.2,INK,46,'l'); label(1826,905,'about the same memory',me+.6,INK,42,'r')
    pulse([(x0,858),(1827,858)],b[0]+5,b[0]+7,TX['yellow'],14); pulse([(x0,858),(1827,858)],me+1,me+3,TX['yellow'],14)
def s06d(b):
    ar,tw=cue(0,'goes around'),cue(0,'So the cards')
    for k in range(4): card(CX(k),238,400,500,f'card {k+1}',.02,'gray',False); 
    with al(1):
        for L in range(16):
            u=L//8; k2,s2=divmod(L%8,2); x,y=CX(k2)+50+s2*156,(305,535)[u]; vlayer(x,y,144,150,4,('fw','fw2')[u]); text(x+72,y+182,str(L+1),30,INK,1,an='c')
    path([(1832,380),(1862,380),(1862,508),(66,508),(66,610),(96,610)],ar+1.6,TX['yellow'],6)
    for r in range(2): pulse([(110,380),(1862,380),(1862,508),(66,508),(66,610),(1810,610)],ar+r*3.6,ar+3.5+r*3.6,TX['yellow'],17)
    label(520,812,'sent before',tw-.4,INK,42,'r'); fbox(550,772,600,54,'fw',ez(tw-.2)); label(520,892,'sent now',tw+.6,'yellow',42,'r'); fbox(550,852,600,54,'fw',ez(tw+.7)); fbox(1155,852,600,54,'fw2',ez(tw+1.3))
R8=lambda i:228+i*72
def s07(b):
    ins,he,ne,sa,pt,ar,am,ag,ev=cue(0,'inside every'),cue(1,'attention heads'),cue(1,'neurons'),cue(1,'the same words'),cue(2,'its own part'),cue(2,'So after attention'),cue(3,'After the MLP'),cue(3,'they do it again'),cue(3,'Then every')
    cut=ez(cue(1,'Each card gets')-.2,.6)
    if G_()<b[1]-.1:
        with al(ez(.05)): vlayer(610,235,700,580,8)
        label(960,870,'one layer',.2,'lay',46); label(813,215,'attention',.5,'purple',42); label(1107,215,'MLP',.7,'orange',42)
        for i in range(1,8): line([(560,235+7+566/8*i),(1360,235+7+566/8*i)],TX['yellow'],5,ez(ins+i*.12),False,[16,12])
        pulse([(560,850),(1360,850)],ins+1.4,ins+3.2,TX['yellow'],15); return
    Xh,Xn=470,1140; full1=ez(ar+1.2,.7); full2=ez(ag+.6,.7)
    label(Xh+75,212,'attention',b[1]+.1,'purple',38,w=260); label(Xn+75,212,'MLP',b[1]+.2,'orange',38,w=260)
    for i in range(8):
        y=R8(i); t=b[1]-.1+i*.07
        with al(ez(t)): box(250,y,1580,62,NEU,GY,3,10)
        label(236,y+43,f'card {i+1}',t,INK,32,'r',150)
        strip(270,y+16,160,30,ez(sa+i*.05))
        for k in (0,1): fbox(Xh+k*80,y+11,64,40,'purple',ez(he+i*.06),10); 
        for k in range(3):
            with al(ez(ne+i*.06)): dot(Xn+20+k*56,y+31,19,P['orange'][1])
        if G_()>pt: strip(675,y+16,150,30,ez(pt+i*.05),lit=lambda k,i=i:max(.12+.35*((k*5+i*3)%7)/7,0))
        if G_()>ar+1.2: strip(960,y+16,150,30,full1)
        if G_()>am: strip(1335,y+16,150,30,ez(am+i*.05),lit=lambda k,i=i:.12+.35*((k*3+i*5)%7)/7)
        if G_()>ag+.6: strip(1645,y+16,150,30,full2)
    for x,t in ((850,ar+.4),(1510,ag)):
        with al(ez(t)): box(x,R8(0)-6,86,8*72+2,P['yellow'][0],P['yellow'][1],4,12); arrow((x+43,R8(3)+20),(x+43,R8(0)+14),t+.2,TX['yellow'],7); arrow((x+43,R8(4)+40),(x+43,R8(7)+48),t+.2,TX['yellow'],7)
        label(x+43,865,'all-reduce',max(t,cue(2,'all-reduce') if x<1000 else t),'yellow',44,w=330)
    label(750,212,'parts',pt+.2,'fw',38,w=170); label(1035,865,'complete',ar+1.6,'fw',38,w=190) if False else None
    for i in range(8): pulse([(270,R8(i)+31),(640,R8(i)+31)],sa+.6,sa+2.2,TX['fw'],10); pulse([(1650,R8(i)+31),(1826,R8(i)+31)],ev+.8,ev+2.2,TX['fw'],10)
def s08(b):
    on,af,tw,wb,fa=cue(0,'only once'),cue(0,'after all'),cue(1,'twice in every'),cue(1,'On the way back'),cue(1,'So this cut')
    for k,(x,s,t) in enumerate(((90,'cut between the layers',.05),(980,'cut inside every layer',b[1]-.2))):
        with al(ez(.05+k*.1)): box(x,205,850,690,None,LINE,3,18)
        with al(ez(t)): box(x,205,850,690,NEU,P['gray'][1],3,18)
        label(x+425,268,s,t+.1,'yellow',46,w=780)
    for k in (0,1):
        x=125+k*430; card(x,330,350,330,None,.2+k*.3); 
        for j in range(4): vlayer(x+15+j*82,360,74,270,4,'lay',ez(.3+k*.3+j*.06))
        label(x+175,722,f'card {k+1}',.3+k*.3,INK,40)
    arrow((482,495),(548,495),on,TX['yellow'],9)
    for r in range(3): pulse([(140,495),(840,495)],.9+r*2.4,3+r*2.4,TX['fw'],16)
    label(515,840,'sent once',on+.3,'fw',50)
    if G_()<b[1]-.3: return
    X=[1010+j*198 for j in range(4)]
    for j,x in enumerate(X):
        vlayer(x,330,182,330,8,'lay',ez(b[1]+j*.1),cut=ez(b[1]+.6))
        for h,xx in enumerate((x+92,x+176)):
            t=tw+j*.35+h*.17
            with al(ez(t)): box(xx-9,322,18,346,P['yellow'][1],None,0,8)
            pulse([(xx,330),(xx,660)],t+.2,t+1.1,BG,8); pulse([(xx,660),(xx,330)],wb+.2+(7-2*j-h)*.2,wb+1.2+(7-2*j-h)*.2,TX['bw'],13)
    label(1405,722,'yellow: an all-reduce',tw+.6,'yellow',40); 
    for i in range(16):
        with al(ez((tw if i<8 else wb)+.3+(i%8)*.14)): box(1020+i*48.5,770,40,44,P['fw' if i<8 else 'bw'][1],None,0,6)
    label(1405,872,'sent again and again',wb+.8,'yellow',46,w=780); pulse([(1000,915),(1810,915)],fa,fa+2,TX['yellow'],15)
def server(x,y,w,h,t,name=None,k=2,cut=0,cs=('lay','lay'),a=1,first=1,n=8):
    "a server with eight cards. Every layer in it is cut across all eight"
    with al(ez(t,.4)*a):
        box(x,y,w,h,'#161A21',P['gray'][1],4,18)
        for i in range(n):
            if h>200: box(x+14,y+14+i*(h-28)/n+2,w-28,(h-28)/n-4,NEU,GY,2,6)
        W_=(w-60)/k
        for j in range(k): vlayer(x+30+j*W_+W_*.08,y+14,W_*.84,h-28,n,cs[j*len(cs)//k],cut=cut)
        if name: text(x+w/2,y+h+50,name,42,INK,1,an='c')
def s09(b):
    ei,fa,sl,cu,su,pi,ve,cp,pt=cue(0,'with eight'),cue(0,'Inside a server'),cue(0,'Between servers'),cue(1,'cut every layer'),cue(1,'All those'),cue(2,'The pipeline'),cue(2,'only the vectors'),cue(3,'is copied'),cue(3,'PTD-P')
    X=(170,1070); W_,Y,H=640,330,440
    for d in (2,1):
        with al(ez(cp+.3*(2-d))): 
            for x in X: box(x+d*20,Y-d*34,W_,H,'#161A21',P['pink'][1],3,18)
            line([(X[0]+W_+d*20,Y+30-d*34),(X[1]+d*20,Y+30-d*34)],P['pink'][1],3)
    for k,x in enumerate(X):
        with al(ez(.05+k*.2)): box(x,Y,W_,H,'#161A21',P['gray'][1],4,18); text(x+W_/2,Y+H+54,f'server {k+1}',44,INK,1,an='c')
        for i in range(8):
            y=Y+16+i*51
            with al(ez(.3+k*.2+i*.08)): box(x+16,y,W_-32,45,NEU,GY,2.5,8)
        with al(ez(cu+k*.2)): vlayer(x+170,Y+10,190,H-20,8,cut=ez(cu+.8)); vlayer(x+390,Y+10,190,H-20,8,cut=ez(cu+.8))
        for xx in (x+80,): line([(xx,Y+30),(xx,Y+H-30)],TX['yellow'],14,ez(fa+k*.1)); pulse([(xx,Y+30),(xx,Y+H-30),(xx,Y+30)],su+.1,su+1.6,BG,9); pulse([(xx,Y+30),(xx,Y+H-30),(xx,Y+30)],fa+.6,fa+2.2,BG,9); pulse([(815,Y+H/2),(1065,Y+H/2)],sl+1,sl+3.4,TX['gray'],13)
    label(150,Y+22,'card 1',ei,INK,30,'r',130) if False else None
    label(X[0]+80,Y-22,'fast',fa+.3,'yellow',42,w=200) if G_()<cp-.1 else None
    line([(815,Y+H/2),(1065,Y+H/2)],MUT,5,ez(sl)); label(940,Y+H/2-26,'slower',sl+.2,MUT,42,w=240) if G_()<pi-.1 else label(940,Y+H/2-26,'pipeline',pi,'fw',44,w=240)
    arrow((818,Y+H/2),(1062,Y+H/2),pi,TX['fw'],9)
    for r in range(3):
        s=al1(ve+r*1.2,1.1)
        if 0<s<1: [strip(lerp(818,950,s),Y+H/2+18+i*30,112,24) for i in range(3)]
    label(960,218,'copies',cp+.5,'pink',46); label(960,905,'P: pipeline    T: tensor    D: data',pt,'yellow',46); pulse([(170,858),(1710,858)],b[1]+1.4,b[1]+3.4,TX['yellow'],14); pulse([(170,858),(1710,858)],cp+2,cp+4,TX['pink'],14)
def s10(b):
    wh=cue(0,'When a server'); ho,sa,re,ow,ga,te,be=cue(0,"There's still"),cue(0,'all hold the same'),cue(1,'the same numbers'),cue(2,'only its own'),cue(2,'puts the parts'),cue(3,'a tenth'),cue(3,'It also'); H=58; Y=lambda i:240+i*H; w=62
    for x,n in ((150,'server 1'),(1230,'server 2')):
        with al(ez(.05)): box(x,222,560 if x<200 else 600,488,'#161A21',P['gray'][1],4,18)
        label(x+290,762,n,.2,INK,42)
    A=ez(sa,.5); one=ez(ow,.6); got=ez(re+1,.5)*(1-ez(b[2]-.2,.4)); part=ez(ow+1.9,.4); full=ez(ga+.8,.9)
    for i in range(8):
        label(136,Y(i)+40,f'{i+1}',.3+i*.06,INK,34,'r')
        with al(ez(.3+i*.05)):
            strip(180,Y(i)+8,500,H-18,ez(wh+i*.12),lit=lambda k,i=i:max(A*(1 if k==i else 1-.85*one),(1-A)*(.12+.35*((k*5+i*3)%7)/7)))
            strip(1280,Y(i)+8,500,H-18,1,lit=lambda k:max(got,part if k==i else full))
        line([(712,Y(i)+H/2),(1228,Y(i)+H/2)],LINE,3,ez(.4+i*.05))
        for r in range(2):
            s=al1(re-.6+r*1.7,1.5)
            if 0<s<1 and G_()<b[2]-.1: strip(lerp(712,1020,s),Y(i)+15,205,H-32)
        s=al1(ow+.4,1.5)
        if 0<s<1: fbox(lerp(712,1200,s),Y(i)+14,26,H-30,'fw' if i%2 else 'fw2')
    with al(ez(ga)): box(1800,232,24,468,P['yellow'][1],None,0,8)
    pulse([(1812,240),(1812,695),(1812,240)],ga+.2,ga+1.8,BG,9); pulse([(1812,240),(1812,695),(1812,240)],ga+2.6,ga+5,BG,9)
    if G_()<b[2]-.1: label(960,212,'8 × the same',re+.3,'red',42,w=480)
    else: label(970,212,'one eighth each',ow+.3,'green',42,w=480); label(1530,212,'all-gather',cue(2,'all-gather') if False else ga+.4,'yellow',42)
    label(110,835,'before',te-.6,INK,38,'l'); fbox(420,803,148*7.3*ez(te-.5,.6),42,'gray',ez(te-.6)); label(110,892,'with this trick',te,INK,38,'l'); fbox(420,860,148*8*ez(te+.1,.8),42,'green',ez(te)); label(420+148*8+14,896,'up to +11%',te+.7,'green',40,'l',230)
    [pulse([(695,240),(695,700)],sa+.2+r*1.9,sa+1.9+r*1.9,TX['yellow'],12) for r in range(3)]; pulse([(150,712),(1830,712)],be+.5,be+3,TX['fw'],14)
def s10b(b):
    en,se,ar,bk,ot,cp,up=cue(0,'It enters'),cue(1,'Each card sends'),cue(1,'goes around again'),cue(2,'all the way back'),cue(2,'other microbatches'),cue(3,'the copies'),cue(3,'Then every')
    SX=lambda k:110+k*436; Y,H,W_=300,440,392; y1,y2=Y+118,Y+330
    for d in (2,1):
        with al(ez(cp+.25*(2-d))): [box(SX(k)+d*14,Y-d*26,W_,H,'#161A21',P['pink'][1],3,16) for k in range(4)]
    for k in range(4):
        with al(ez(.05+k*.12)): box(SX(k),Y,W_,H,'#161A21',P['gray'][1],4,16); text(SX(k)+W_/2,Y+H+48,f'server {k+1}',40,INK,1,an='c')
        for u in (0,1):
            for s in (0,1): vlayer(SX(k)+30+s*172,Y+16+u*212,160,196,8,('fw','fw2')[u],ez(.3+k*.12+u*.1),cut=ez(cue(0,'where eight')))
    P1=[(80,y1),(1850,y1)]; W2=[(1850,y1),(1874,y1),(1874,Y+H/2),(66,Y+H/2),(66,y2),(110,y2)]; P2=[(110,y2),(1830,y2)]
    pulse([(60,y1),(480,y1)],en,en+2.4,TX['yellow'],17)
    for k in range(3):
        for i in range(8): fbox(SX(k)+W_+6,Y+24+i*24.5,32,16,'fw' if i%2 else 'fw2',ez(se+k*.6+i*.05)) if G_()<bk else fbox(SX(k)+W_+6,Y+24+i*24.5,32,16,'bw' if i%2 else 'bw2')
    pulse([(480,y1),(1830,y1)],se+.3,ar-.1,TX['yellow'],17); pulse(W2,ar,ar+1.2,TX['yellow'],17); pulse(P2,ar+1.2,ar+3.4,TX['yellow'],17)
    path(W2,ar,TX['yellow'],5) if G_()<bk-.1 else path(W2[::-1],bk,TX['bw'],5)
    r=P2[::-1]+W2[::-1][1:]+P1[::-1][1:]; pulse(r,bk,bk+4.4,TX['bw'],17)
    for j in range(5): pulse(P1 if j%2 else P2,ot+j*.45,ot+j*.45+2.2,TX['yellow'],12)
    label(960,905,'forward' if G_()<bk-.1 else 'backward: gradients' if G_()<cp-.2 else 'average the gradients of all copies' if G_()<up else 'update the weights',en+.3 if G_()<bk-.1 else bk if G_()<cp-.2 else cp+.4 if G_()<up else up,'fw' if G_()<bk-.1 else 'bw' if G_()<cp-.2 else 'pink' if G_()<up else 'yellow',46)
    pulse([(110,848),(1830,848)],cp+.8,cp+2.6,TX['pink'],15)
def s11(b):
    e,p,c,tg=cue(0,'Eight cards'),cue(1,'64 of these'),cue(2,'six copies'),cue(2,'Together'); q=ez(b[1]-.3,.9)
    server(lerp(610,110,q),lerp(230,205,q),lerp(700,330,q),lerp(490,180,q),.1,None,2,ez(e+.3))
    pulse([(610,750),(1310,750)],1.2,3,TX['lay'],15); pulse([(610,750),(1310,750)],3.4,5.2,TX['lay'],15)
    if G_()<b[1]-.3: label(960,800,'one server: eight cards share every layer',e+.3,'lay',48); pulse([(610,750),(1310,750)],e+1,e+2.8,TX['lay'],16)
    label(480,275,'8 cards share every layer',b[1]+.4,'lay',44,'l'); label(480,345,'64 servers in a pipeline',p+.3,'fw',44,'l',560); label(1090,275,'6 copies',c+.2,'pink',44,'l'); label(1090,345,'3,072 cards',tg+.4,'yellow',52,'l')
    for r in range(6):
        for i in range(64):
            t=p+i*.03 if r==0 else c+r*.25
            if G_()<t: continue
            x,y=110+i*26.8,430+r*76
            with al(ez(t,.3)):
                box(x,y,23,60,'#161A21',P['lay'][1],1.5,4)
                for k in range(8): box(x+4+(k%2)*8.5,y+5+(k//2)*13,6.5,10,P['lay'][1],None,0,1)
        frame_(103,424+r*76,1729,72,(c+.3+r*.25) if r else p+2,'pink' if r else 'fw',3)
    pulse([(110,415),(1826,415)],p+2,p+3.6,TX['fw'],15)
    for r in range(6): pulse([(110,460+r*76),(1826,460+r*76)],tg+1+r*.1,tg+3.4+r*.1,TX['yellow'],12)
def s11b(b):
    t,m,d,o,la,hf,z=cue(0,'Here are'),cue(0,'the more cards'),cue(1,"There's a"),cue(1,'But overall'),cue(2,'With the largest'),cue(2,'about half'),cue(2,'That includes'); V=(137,138,142,135,138,140,148,155,163,163); N=('1.7','3.6','7.5','18','39','76','146','310','530','1,008')
    F=lambda v:800-v*1.62; line([(150,800),(1830,800)],MUT,4,ez(.05,.8)); label(150,285-15,'top speed of a card',.4,MUT,42,'l'); line([(150,F(312)),(1830,F(312))],MUT,4,ez(.5),False,[16,12])
    for i,(v,n) in enumerate(zip(V,N)):
        q=t+.3+i*.33; x=175+i*166; hot=i==9; k=ez(q,.6); h=v*1.62*k; fbox(x,800-h,120,h,'green',ez(q)); label(x+60,850,n,q,INK,42,w=160)
    label(960,908,'model size, in billions of parameters',t,INK,38)
    label(235,F(137)-22,'32 cards',m,'yellow',38,w=230); label(1700,F(163)-22,'3,072 cards',m+.4,'yellow',38,w=250)
    frame_(663,F(135)-12,140,135*1.62+16,d,'orange',6,o); curve([(235+i*166,F(v)-70) for i,v in enumerate(V)],TX['green'],o,1.6,8) if False else arrow((420,500),(1500,425),o+.2,TX['green'],9); pulse([(420,535),(1500,460)],o+1.4,o+3,TX['green'],16); pulse([(150,800),(1830,800)],o+3,o+5,TX['green'],16)
    label(960,430,'faster overall',o+.5,'green',46)
    line([(1829,800),(1829,F(163))],TX['yellow'],8,ez(la)); label(1810,F(163)-75,'52%',hf,'yellow',60,'r'); pulse([(1829,800),(1829,F(312))],hf+.4,hf+1.8,TX['yellow'],15); pulse([(150,800),(1830,800)],z,z+1.6,TX['yellow'],15)
def s12(b):
    wo,g,m,c,t,th,tt,z=cue(0,'the authors'),cue(0,'GPT-3 would'),cue(0,'about a month'),cue(0,'on about'),cue(1,'a trillion'),cue(1,'about three'),cue(1,'on three'),cue(1,'on three')+1.2
    for x,n,w_,q,c_ in ((90,'GPT-3',640,.05,'blue'),(780,'a trillion parameters',1050,b[1]-.2,'orange')):
        with al(ez(.05 if x<100 else .3)): box(x,205,w_,650,None,LINE,3,18)
        with al(ez(q)): box(x,205,w_,650,NEU,P[c_][1],3,18)
        label(x+w_/2,275,n,q+.2,c_,50)
    for i in range(34):
        with al(ez(g+i*.05,.3)): box(155+(i%7)*74,310+(i//7)*74,64,64,P['blue'][1],None,0,8)
    for i in range(84):
        with al(ez(t+.2+i*.03,.3)): box(811+(i%14)*71.2,330+(i//14)*66,62,56,P['orange'][1],None,0,8)
    label(410,742,'34 days',m+.2,INK,50); label(410,815,'1,024 cards',c+.2,MUT,44); label(1305,772,'84 days',th+.3,INK,50); label(1305,830,'3,072 cards',tt+.2,MUT,44)
    pulse([(90,890),(730,890)],.8,2.6,TX['blue'],15); pulse([(90,890),(1830,890)],z,z+1.8,TX['yellow'],15)
    note('Assumes 300 billion tokens (pieces of words) for GPT-3, 450 billion for the larger model.')
def s13(b):
    z0,mm,sp,fw,tw,sl,mx,cb,z=cue(0,'ZeRO'),cue(0,'shares out'),cue(0,"it doesn't cut"),cue(0,'On few'),cue(1,'With twice'),cue(1,'ZeRO slows'),cue(1,'Now PTD-P'),cue(2,'could be'),cue(2,'be combined')+1
    k=ez(fw-.4,.8)
    if G_()<fw-.1:
        with al(1-k):
            bx(200,300,680,170,'ZeRO','red',64,None,z0+.2); bx(1040,300,680,170,'PTD-P','green',64,None,.1)
            label(540,570,'shares out the memory',mm+.2,INK,46); label(1380,570,'cuts the model, too',sp+.2,INK,46)
            for i in range(4): solid(260+i*145,640,120,130,'red',ez(mm+.3+i*.12)); solid(1100+i*145,640+0,120,130,'green',ez(sp+.3+i*.12))
            pulse([(1040,500),(1720,500)],.9,2.2,TX['green'],15)
        return
    F=lambda v:780-v*3; line([(150,780),(1770,780)],MUT,4,ez(fw-.2)); label(110,235,'speed of each card',fw,INK,42,'l'); label(1000,235,'ZeRO',fw+.1,'red',48); label(1220,235,'PTD-P',fw+.2,'green',48)
    for g,(n,a,c_,q) in enumerate((('384 cards',144,153,fw+.3),('768 cards',88,149,tw),('1,536 cards',44,141,mx+.9))):
        x=230+g*530; label(x+175,840,n,q,INK,44)
        for j,(v,cc) in enumerate(((a,'red'),(c_,'green'))):
            qq=(sl if g==1 and j==0 else mx-.1 if g==1 else q+.2+j*.3); h=v*3*ez(qq,.7); fbox(x+j*185,780-h,165,h,cc,ez(qq)); label(x+j*185+82,F(v)-18,str(v),qq+.4,cc,44,w=170)
    w=cue(0,'a little faster'); pulse([(230,890),(580,890)],w-.6,w+1.8,TX['green'],15)
    pulse([(230,890),(1110,890)],mx+1.6,mx+3.4,TX['green'],15)
    label(1290,F(149)+10,'+70%',mx+.6,'yellow',54,w=180); frame_(740,F(149)-70,396,149*3+80,mx+.4,'yellow',5)
    bx(1420,205,170,80,'ZeRO','red',42,None,cb); label(1615,262,'+',cb+.1,INK,50); bx(1640,205,190,80,'PTD-P','green',42,None,cb+.2)
    pulse([(150,890),(1770,890)],z,z+1.6,TX['yellow'],15); note('GPT-3 with 175 billion parameters. Speed in teraFLOPs per second.')
def s16(b):
    g,sm,lg,le,mo=cue(0,'for GPT-3'),cue(0,'With a small'),cue(1,'With larger'),cue(1,'The bubble'),cue(1,'more vectors'); F=lambda v:780-v*3.1
    line([(150,780),(1770,780)],MUT,4,ez(.05)); label(110,235,'speed of each card',.3,INK,42,'l'); label(1090,235,'before',.5,'gray',44); label(1390,235,'interleaved',.7,'fw',44)
    for i,(n,a,c_,q) in enumerate((('small batch',82,119,g),('three times as large',122,141,lg),('five times as large',135,146,lg+.9))):
        x=230+i*530; label(x+175,838,n,q,INK,40,w=460)
        for j,(v,cc) in enumerate(((a,'gray'),(c_,'fw'))): h=v*3.1*ez(q+.2+j*.5,.7); fbox(x+j*185,780-h,165,h,cc,ez(q+.1+j*.5))
    frame_(410-10,F(119)-14,185,119*3.1+24,sm+.4,'yellow',6,b[1]-.2); pulse([(230,880),(580,880)],sm+1,sm+3,TX['yellow'],15); pulse([(230,880),(1640,880)],le,le+2.4,TX['fw'],15); pulse([(230,880),(1640,880)],mo,mo+2,TX['yellow'],15)
    label(1790,908,'read off Figure 12 by eye',.5,MUT,28,'r')
def s17(b):
    a,o,l,be,sr,z=cue(0,'At one end'),cue(0,'At the other'),cue(0,'in a long'),cue(1,'The best'),cue(1,"That's exactly"),cue(2,'With more'); V=(107,146,165,162,148); N=(32,16,8,4,2)
    line([(180,740),(1830,740)],MUT,4,ez(.1)); label(110,240,'speed of each card',.3,INK,42,'l'); tt=(a,a+1.2,a+1.6,o-.3,o)
    for i,(v,n) in enumerate(zip(V,N)):
        x=230+i*325; k=ez(tt[i]+.2,.7); h=v*2.6*k; fbox(x,740-h,200,h,'green' if n==8 else 'gray',ez(tt[i])); 
        if n==8: fbox(x,740-h,200,h,'yellow',(1-ez(be))*0)
        label(x+100,800,str(n),.5+i*.2,INK,50)
    label(960,860,'cards that share a layer',1.2,INK,44)
    label(330,905,'short pipeline',a+.8,'lay',38); label(1630,905,'long pipeline',l,'lay',38); arrow((560,893),(1400,893),l+.2,TX['lay'],5)
    mr,fe=cue(2,'With more'),cue(2,'With fewer'); arrow((760,560),(300,560),mr,TX['yellow'],7) if False else None; frame_(215,344,560,400,mr,'red',5,fe-.2); pulse([(180,740),(1830,740)],fe+1.4,fe+3.4,TX['yellow'],15); frame_(1190,300,560,445,fe,'red',5)
    frame_(858,275,244,470,be+.1,'yellow',7); label(980,260,'one server',sr,'yellow',50); pulse([(180,740),(1830,740)],z,z+1.8,TX['yellow'],16)
    note('A model with 162 billion parameters. Read off Figure 13 by eye.',x=1190,y=225) if False else label(1790,235,'read off Figure 13 by eye',.4,MUT,30,'r')
def s18(b):
    e,m,l,s,z=cue(0,'are an estimate'),cue(0,'Only the speed'),cue(1,'very fast links'),cue(1,'With slower'),cue(1,"it wouldn't")
    label(110,250,'three months',.2,INK,46,'l')
    for i in range(84):
        a=ez(.2+i*.012); 
        with al(a): box(110+(i%42)*41,285+(i//42)*62,34,52,None,P['orange'][1],2.5,6)
    label(1826,250,'estimate',e,'orange',48,'r'); fbox(110,285,34,52,'green',ez(m)); label(110,470,'measured: the speed',m+.3,'green',48,'l'); arrow((640,455),(1780,455),m+.8,TX['orange'],6); label(1180,505,'worked out from it',m+1,'orange',42)
    if G_()>b[1]-.2:
        for k,x in enumerate((110,1330)): server(x,560,500,260,b[1]-.1+k*.15,f'server {k+1}')
        q=ez(s,.6); W=lerp(34,6,q); line([(630,690),(1310,690)],TX['yellow'] if q<.5 else TX['red'],W,ez(l-.3)); label(970,650,'very fast' if q<.5 else 'slower',l if q<.5 else s+.3,'yellow' if q<.5 else 'red',50)
        n=2 if q>.5 else 6
        for r in range(8):
            t=l+r*.55
            if t<s: pulse([(630,690),(1310,690)],t,t+.8,BG,11)
        pulse([(630,690),(1310,690)],s+.5,s+4,TX['red'],15); label(970,775,'cards wait longer',z,'red',42)
def s19(b): short([('inside a server: every layer is cut','lay',.2),('between servers: a pipeline, interleaved','fw',cue(0,'run the pipeline')),('for the rest: copies of the model','pink',cue(0,'and copy')),('each card sends only its own part','yellow',cue(0,'and each card'))])
