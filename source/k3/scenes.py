import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
from kvdraw import *
CH=['1 Introduction','2.1 Text','2.2 Layers','2.3 Experts','2.4 Pictures','3 Training','4 Practice','5 Machines','6 Tests','7 A long job']
kit.SEC={0:'#DDE1E8',1:TX['blue'],2:TX['purple'],3:TX['green'],4:TX['orange'],5:TX['yellow'],6:TX['purple'],7:'#DDE1E8',8:TX['green'],9:TX['orange']}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','A larger model, longer work'),'s02':(0,'Section 1','A job that takes hours'),'s03':(0,'Section 2','Three things that grow'),
's04':(1,'Section 2.1','Notes, and a look back'),'s05':(1,'New · Section 2.1.1','A limit on the fading'),'s06':(1,'Section 2.1.2','No position numbers'),'s07':(2,'Section 2.2','One running sum'),'s08':(2,'Section 2.2','Choose from earlier layers'),
's09':(3,'New · Section 2.3','Many small experts'),'s10':(3,'Section 2.3','What goes wrong'),'s11':(3,'New · Section 2.3','Two brakes'),'s12':(3,'New · Section 2.3.3','A fair share for each expert'),'s13':(4,'New · Section 2.4','Text and pictures in one model'),
's14':(5,'Sections 2.5 and 3.2','More from the same computing'),'s15':(5,'Section 3.4','Longer and longer texts'),'s16':(6,'Section 4.1','Nine specialists'),'s17':(6,'Section 4.1.3','One student'),'s18':(6,'Section 4.2','Practice like real work'),
's19':(7,'New · Section 5.2','Equal work for every machine'),'s20':(7,'New · Section 5.4','Save the notes'),'s21':(8,'Section 6','How good it is'),'s22':(8,'Section 6.4','What it costs'),'s23':(9,'Section 7','A chip in 48 hours'),'s24':(9,'Section 8','In short')}
FIG={'s03':'Figure 2','s05':'Figure 3','s08':'Figure 2','s11':'Figure 4','s12':'Figure 5','s13':'Figure 6','s14':'Figure 7','s21':'Table 5','s22':'Figure 13'}
def lst(x,y,w,h,t,c='purple',n=8,seed=1):
    R=random.Random(seed)
    with al(ez(t,.3)):
        box(x,y,w,h,P[c][0],P[c][1],4,8); g=(w-12)/n
        for i in range(n): box(x+8+i*g,y+8,g-5,h-16,mix(P[c][0],P[c][1],R.uniform(.25,1)),None,0,3)
def shop(x,y,w,t,bad=False,k=1.0):
    "a small web page with three products and prices"
    h=w*.72*k; q=w/440
    with al(ez(t,.4)):
        box(x,y,w,h,NEU,P['gray'][1],3,12); box(x,y,w,44*q,P['gray'][0],P['gray'][1],3,12); [dot(x+(24+i*24)*q,y+22*q,6*q,MUT) for i in range(3)]
        for i in range(3):
            X=x+(22+i*138)*q; dy=(46*q if bad and i==1 else 0); box(X,y+(66*q)+dy,120*q,110*q,P[('blue','orange','purple')[i]][0],P[('blue','orange','purple')[i]][1],3,8); text(X+60*q,y+(222*q)+dy*.9,('€5','€8','€3')[i],32*q,TX['red'] if bad and i==1 else INK,1,an='c')
def s00(b):
    title_slide(b[0],['Kimi K3:','Open Frontier Intelligence'],["How it's built, trained and tested"],'Kimi Team','July 2026',[('Paper','arxiv.org/abs/2607.24653')]); shop(1330,340,440,-1)
def s01(b):
    th,g,l,w=cue(0,'think longer'),cue(0,'hardly grown'),cue(0,'a larger model'),cue(0,'longer work')
    if G.T<b[1]:
        with until(b[1]):
            label(90,300,'thinking',.2,'green',44,'l'); progress(420,270,1300,.4,th+3,'green'); label(90,430,'size of the model',th+.8,'gray',44,'l'); 
            with al(ez(th+1)): box(520,395,300*(1+.12*ez(g-1,2)),44,P['gray'][1],None,0,8)
            bx(200,560,680,180,'a larger model','purple',54,None,l); bx(1040,560,680,180,'longer work','green',54,None,w); label(960,665,'+',w,sz=70)
    else:
        k3=cue(1,'almost three'); k2=cue(1,'Kimi K2'); 
        with al(ez(b[1])): r=max(1,250*ez(k3-.4,1.2)); dot(470,540,r,P['purple'][1])
        text(470,560,'2.8 trillion',54,BG,1,an='c') if ez(k3+.5)>.9 else None; label(470,860,'Kimi K3',b[1]+.2,'purple',50)
        with al(ez(k2-1)): dot(1450,540,154,P['gray'][1]); text(1450,556,'1 trillion',44,BG,1,an='c')
        label(1450,860,'Kimi K2',k2-.6,sz=50); label(960,250,'number of weights',k3,sz=42); note('The areas match the numbers in Table 1.')
def s02(b):
    a,r=cue(0,'Someone asks'),cue(0,'one rule'); person(200,330,56,.2,'yellow'); bx(330,260,760,120,'"Make a small web shop."','gray',46,None,a+.2); bx(330,410,760,120,'"All prices in euros."','yellow',46,None,r)
    if G.T<b[1]-.1: 
        with until(b[1]): shop(1290,270,470,cue(0,'web shop')+.4)
    S_=[('plan','blue',cue(1,'plans')),('write code','purple',cue(1,'writes')),('run it','gray',cue(1,'runs')),('look','orange',cue(1,'looks')),('try again','green',cue(1,'tries'))]
    for i,(s,c,t) in enumerate(S_): bx(1190+(i%2)*330 if i<4 else 1190,250+(i//2)*115,310 if i<4 else 640,96,s,c,40,None,t)
    h=cue(1,'can take hours'); m=cue(1,'million'); e=cue(1,'the rule from')
    for i in range(34):
        with al(ez(h-.6+i*.17,.3)): box(90+i*51.5,690,44,90,P['gray'][0],P['gray'][1],2,5)
    with al(ez(e)): box(90,690,44,90,P['yellow'][1],None,0,5); path([(330,470),(112,470),(112,675)],e,TX['yellow'],6)
    label(1830,850,'up to a million tokens',m,sz=46,an='r'); label(90,850,'still counts',e+.5,'yellow',46,'l')
def s03(b):
    X=(370,960,1550); T0=[cue(0,'more text'),cue(0,'more layers'),cue(0,'more weights')]; T1=[cue(1,'attention handles'),cue(1,'Attention Residuals'),cue(1,'many small experts')]; C=('blue','purple','green')
    for i,(x,n) in enumerate(zip(X,('more text','more layers','more weights'))): label(x,260,n,T0[i],C[i],50,w=520)
    for i in range(12):
        with al(ez(.2+i*.12 if i<4 else T0[0]+i*.12)): box(170+(i%4)*102,310+(i//4)*80,90,64,P['blue'][0],P['blue'][1],3,8)
    for i in range(6):
        with al(ez(T0[1]+i*.15)): box(800,500-i*38,320,28,P['purple'][0],P['purple'][1],3,6)
    for i in range(50):
        with al(ez(T0[2]+i*.02)): box(1360+(i%10)*39,310+(i//10)*46,30,36,P['green'][0],P['green'][1],2,5)
    for x,c,t,s,u in zip(X,C,T1,('mix of attention','Attention Residuals','experts'),('Section 2.1','Section 2.2','Section 2.3')): arrow((x,565),(x,640),t-.3,TX[c]); bx(x-270,655,540,170,s,c,46,u,t)
def s04(b):
    a,e=cue(0,'compares'),cue(0,'very expensive')
    if G.T<b[1]:
        with until(b[1]):
            for i in range(16):
                with al(ez(.2+i*.08)): box(90+i*102,560,88,70,P['blue'][0],P['blue'][1],3,8)
            with al(ez(a-.5)): box(1722,560,88,70,P['yellow'][0],P['yellow'][1],5,8)
            for i in range(16): path([(1766,550),(1766-(1766-134-i*102)*.5,330-(16-i)*3),(134+i*102,550)],a+(15-i)*.22,MUT,3,True)
            label(1766,700,'new',a-.3,'yellow',42); label(800,760,'the longer the text, the more to compare',e-1,'red',48,w=1500)
    else:
        k,n,f,l,r=cue(1,'three out'),cue(1,'notes'),cue(1,'older'),cue(2,'fourth layer'),cue(2,'the rule')
        for i in range(4):
            t=k+i*.25 if i<3 else l; c='purple' if i<3 else 'blue'; bx(90,780-i*130,560,108,'Kimi Delta Attention' if i<3 else 'looks back','purple' if i<3 else 'blue',42,None,t)
        notebook(790,470,230,300,n,'purple',2); label(905,850,'fixed size',n+.6,'purple',42)
        for i in range(8):
            q=ez(f+.2,1.6); 
            with al(ez(n+.4)*(1-(1-i/7)*.88*q)): box(1130+i*88,590,72,72,P['purple'][1],None,0,8)
        label(1480,740,'older things fade',f,'purple',44,w=700)
        for i in range(12):
            with al(ez(b[2]+.1+i*.06)): box(790+i*86,300,72,60,P['yellow' if i==0 else 'blue'][1 if i==0 else 0],P['yellow' if i==0 else 'blue'][1],3,8)
        path([(660,444),(710,444),(710,240),(826,240),(826,290)],r,TX['blue'],6); label(870,425,'"prices in euros"',r+.4,'yellow',42,'l',600); note('"Looks back" is Gated MLA in the paper.')
def s05(b):
    p,z=cue(0,'Each place'),cue(0,'almost nothing'); lg,pr=cue(1,'too large'),cue(1,'pair by pair'); s,bl=cue(2,'sets a limit'),cue(2,'large blocks'); new=G.T>=b[2]-.05
    label(90,250,'what is left after one step',p,sz=42,an='l'); line([(90,640),(960,640)],LINE,4,ez(.1,.6)); V=(.9,.7,.45,.2,.0,.6)
    for i,v in enumerate(V):
        h0=330; lo=.12; q=ez(p+.6+i*.25,1.2); v2=max(v,lo) if new else v; h=h0*(1-(1-v2)*q) if not (new and i==4) else h0*lo*ez(s,.8)
        with al(ez(.2+i*.08)): box(120+i*140,640-h0,100,h0,None,LINE,2,8,[8,8]); h>2 and box(120+i*140,640-h,100,h,P['purple'][1],None,0,8)
    label(730,710,'almost nothing',z,'red',40) if not new else None
    if new: line([(90,640-.12*330),(960,640-.12*330)],TX['green'],6,ez(s,.8),False,[14,10]); label(525,720,'never below this line',s+.6,'green',44,w=800)
    g=[(i,j) for i in range(8) for j in range(i+1)]
    if not new:
        label(1430,250,'numbers get too large',lg,'red',44,w=760)
        if G.T<pr-1.7:
            u=cue(1,'To undo'); bx(1090,400,220,90,'tiny','purple',40,None,u); arrow((1325,445),(1440,445),u+.7); bx(1455,330,360,230,'huge','red',70,None,lg-.4); label(1270,620,'to undo the fading',u+.5,sz=40)
        for n_,(i,j) in enumerate(g):
            with al(ez(pr-1.6+n_*.09,.2)): box(1160+j*66,300+i*58,58,50,P['gray'][0],P['gray'][1],3,6)
        label(1430,850,'pair by pair: slow',pr,'red',46,w=760)
    else:
        for n_,(i,j) in enumerate(g):
            with al(ez(b[2])): box(1160+j*66,300+i*58,58,50,P['gray'][0],P['gray'][1],3,6)
        with al(ez(bl-.6,.8)): box(1154,294,536,466,P['green'][0],P['green'][1],6,10); text(1422,545,'one block',56,TX['green'],1,an='c')
        label(1430,850,'all at once: fast',bl+.2,'green',46,w=760)
    note('The bars are an example.')
def s06(b):
    n,l,a=cue(0,'a number'),cue(0,'gets longer'),cue(0,'adjusted'); W_=['All','prices','in','euros']
    if G.T<b[1]:
        with until(b[1]):
            for i in range(6):
                t=.2+i*.3 if i<4 else l+(i-4)*.6; bx(90+i*292,300,260,96,'','gray',42,None,t)
                with al(ez(n+i*.4 if i<4 else l+.4+(i-4)*.6)): c='yellow' if i<4 else 'red'; box(180+i*292,430,80,80,P[c][0],P[c][1],4,40); text(220+i*292,486,str(i+1),44,TX[c],1,an='c')
            label(658,610,'as in training',n+2,'yellow',44); label(1534,610,'has to be adjusted',a,'red',44,w=580)
    else:
        k,c,r,g=cue(1,'look back'),cue(1,'carry the order'),cue(1,'recent things'),cue(1,'So the text')
        bx(90,270,560,130,'looks back','blue',48,'no positions',k); bx(90,520,560,130,'notes','purple',48,'carry the order',c)
        for i in range(14):
            v=.15+.85*(min(i,8)/8 if i<9 else 1); t=c+.2+i*.1 if i<9 else g+(i-9)*.35
            with al(ez(t)*(v if i<9 else 1)): box(730+i*80,540,64,90,P['purple'][1],None,0,8)
        label(740,710,'older',r,sz=40,an='l'); label(1430,710,'recent = stronger',r+.3,'purple',44,'r',600); label(1290,850,'longer text, no change',g+1.6,'green',50,w=1000); [pulse([(1400,335),(740,335)],k+j*1.2,k+1.1+j*1.2,TX['blue'],14) for j in range(4)]; line([(740,335),(1830,335)],P['blue'][1],5,ez(k,1))
def s07(b):
    a,n_,s,m=cue(0,'93'),cue(0,'adds its result'),cue(0,'only sees'),cue(1,'early layer'); C=('yellow','blue','green','orange','red','purple')
    for i in range(6): bx(90,790-i*108,560,86,('layer 1','layer 2','layer 3','layer 4','…','layer 93')[i],C[i],40,None,.2+i*.35 if i<5 else a)
    line([(840,870),(840,250)],LINE,14,ez(n_-.5,1.5),True); label(840,225,'one running sum',n_,sz=42)
    for i in range(6): arrow((660,833-i*108),(825,833-i*108),n_+i*.35,TX[C[i]],6)
    label(1000,500,'the next layer only sees this',s,sz=44,an='l',w=830) if G.T<b[1] else None
    if G.T>=b[1]:
        label(1000,300,'found by layer 1',b[1]+.2,'yellow',44,'l'); 
        for i in range(6):
            t=m+i*.75; q=ez(t,.6)
            with al(q if i else ez(b[1]+.2)): box(1000,820-(i+1)*62,700,54,P[C[i]][1],None,0,6)
        label(1350,880,'mixed with everything after it',cue(1,'gets mixed'),'red',44,w=900)
def s08(b):
    ch,k=cue(0,'can choose'),cue(0,'chooses words'); g,o=cue(1,'grouped'),cue(1,'leaves one'); m=cue(1,'a lot of memory')
    if G.T<b[1]:
        with until(b[1]):
            for i in range(6): lst(260,790-i*96,520,70,.2+i*.3,('yellow','blue','green','orange','red','gray')[i],9,i+2); label(230,838-i*96,f'layer {i+1}',.2+i*.3,sz=38,an='r')
            bx(1290,470,440,150,'a later layer','purple',46,'chooses',ch-1.2)
            for i,w in enumerate((14,3,2,10,2,5)): line([(795,825-i*96),(1275,545)],TX['purple'] if w>8 else MUT,w,ez(ch+i*.3,.7),False)
            label(1510,720,'takes what it needs',k-.6,'purple',44,w=640)
    else:
        for i in range(48):
            with al(ez(b[1]+i*.03)*(1-.6*ez(o,.6))): box(130+(i//12)*400,820-(i%12)*44,220,34,P['gray'][0],P['gray'][1],2,5)
        label(960,250,'the result of every layer: a lot of memory',m,'red',44,w=1400) if G.T<g-.1 else label(960,250,'blocks of 12 layers, one result each',o,'green',46,w=1400)
        for j in range(4):
            with al(ez(g+j*.4)): box(112+j*400,320,256,548,None,P['purple'][1],5,12)
            lst(375+j*400,560,110,70,o+j*.35,'purple',3,j+2)
        note('Shown: 4 of the 8 blocks. The last one is not full.')
def s09(b):
    x,s,w=cue(0,'small networks'),cue(0,'896'),cue(0,'only 16')
    if G.T<b[1]:
        with until(b[1]): awake(896,56,110,240,1700,520,.2,w,16,'green',3,1.5); label(520,850,'896 experts',s,sz=48,w=700) if G.T>s-.1 else label(520,850,'small networks',x,'green',48,w=700); label(1330,850,'16 awake for each token',w,'green',48,w=900)
    else:
        m,h,f=cue(1,'a lot of data'),cue(1,'a shorter version'),cue(1,'Two shared'); lst(90,500,380,90,b[1],'yellow',12); label(280,460,'one token',b[1],'yellow',42); [pulse([(480,545),(980,545)],m+j*.35,m+1.3+j*.35,TX['yellow'],16) for j in range(6)]
        arrow((490,520),(690,390),h-.3,TX['green']); lst(710,330,190,90,h,'green',6); label(805,300,'half as long',h+.3,'green',42); arrow((915,375),(1050,375),h+.8,TX['green'])
        for i in range(16):
            with al(ez(h+1+i*.06)): box(1080+(i%8)*92,290+(i//8)*92,78,78,P['green'][0],P['green'][1],3,8)
        label(1445,540,'16 experts',h+1.5,'green',44); arrow((490,570),(1050,720),f-.4,TX['blue']); bx(1080,650,340,140,'shared','blue',44,None,f); bx(1450,650,340,140,'shared','blue',44,None,f+.3); label(1445,860,'these two see the full token',cue(1,'the full one'),'blue',42,w=800)
def s10(b):
    g,w,f,n_=cue(0,'grow out'),cue(1,'spread badly'),cue(1,'far too many'),cue(1,'almost none')
    if G.T<b[1]:
        with until(b[1]):
            label(960,250,'the size of a number inside the model',.2,sz=42,w=1300)
            for i in range(9): h=min(520,18*1.55**i); q=ez(.6+i*.55,.6); y=830; c='red' if i>5 else 'gray'; 
            for i in range(9):
                h=min(530,16*1.55**i); q=ez(.8+i*.62,.6)
                with al(q): box(190+i*180,840-h*q,120,h*q,P['red' if i>5 else 'gray'][1],None,0,8)
            label(500,600,'out of control',g,'red',52,w=700)
    else:
        L=(9,6,2,1,0); N=5
        for i in range(N):
            x=150+i*340; bx(x,720,260,110,'expert','gray' if L[i]>1 else 'red',44,None,b[1]+i*.1)
            for j in range(L[i]):
                with al(ez(w+.2+j*.2+i*.1)): box(x+20+(j%3)*76,630-(j//3)*84,64,70,P['yellow'][1],None,0,8)
        label(280,330,'too much',f,'red',46); label(1500,560,'learns little',n_+.6,'red',46,w=700); note('An example.')
def s11(b):
    a,s=cue(0,'first brings'),cue(1,'Small numbers'); l=cue(1,'large ones')
    if G.T<b[1]:
        with until(b[1]):
            for i in range(4):
                with al(ez(.2+i*.3)): box(110,280+i*140,220,110,P['green'][0],P['green'][1],4,10); text(220,350+i*140,'expert',42,TX['green'],1,an='c')
                arrow((345,335+i*140),(560,540),.8+i*.3,MUT,4)
            with al(ez(1.8)): h=560-370*ez(a+.4,1.6); box(600,540-h/2,130,h,P['red' if h>300 else 'green'][1],None,0,10)
            arrow((760,540),(900,540),a-.6); bx(920,460,400,160,'brake 1','purple',50,'back to normal size',a); arrow((1335,540),(1450,540),cue(0,'normal size')); 
            with al(ez(cue(0,'normal size')+.3)): box(1500,445,130,190,P['green'][1],None,0,10)
            label(1565,730,'normal',cue(0,'normal size')+.5,'green',44)
    else:
        F=chart(260,800,1250,270,'number that comes in','what comes out',b[1]+.1); curve([F(0,0),F(.5,.86),F(.58,1)],P['red'][1],s,3.2,8,None); f=lambda x:.5*math.tanh(1.72*x/.5)
        curve([F(i/40,f(i/40)) for i in range(41)],P['green'][1],s+.3,l-s+1.2,9,None); line([F(0,.5),F(1,.5)],TX['green'],4,ez(l,.8),False,[14,10]); label(1290,F(1,.5)[1]+14,'limit',l+.3,'green',46,'l'); label(1290,300,'without the brake',s+1.6,'red',42,'l',540); label(1290,680,'small numbers:',s+.4,sz=42,an='l',w=540); label(1290,735,'almost the same',s+.7,sz=42,an='l',w=540); note('The curves are a sketch after Figure 4. The paper calls this brake SiTU-GLU.')
def s12(b):
    e,f0,n0=cue(0,'eight tokens'),cue(0,'first expert'),cue(0,'the last one'); u,sl,sw=cue(1,'raises'),cue(1,'Small changes'),cue(1,'swing'); a,c,sh,nx=cue(2,'all the scores'),cue(2,'calculates'),cue(2,'fair share'),cue(2,'next batch')
    A=[0,0,0,0,1,1,1,2]; B=[0,0,1,1,3,2,3,2]; B=[0,0,3,1,1,3,2,2]; Y=lambda j:300+j*150
    for i in range(8):
        with al(ez(.2+i*.3)): box(90,240+i*78,150,60,P['yellow'][0],P['yellow'][1],3,8); text(165,282+i*78,'token',34,TX['yellow'],1,an='c')
    for j in range(4): bx(640,Y(j)-55,280,110,f'expert {j+1}','green',42,None,e+1+j*.15)
    q=ez(sh,1.4)
    for i in range(8):
        y=Y(A[i])*(1-q)+Y(B[i])*q; mv=A[i]!=B[i]; line([(250,270+i*78),(630,y)],TX['green'] if mv and q>.5 else MUT,5 if mv and q>.5 else 3,ez((f0 if A[i]==0 else f0+1.2)+i*.12,.5))
    fin=G.T>sh+.8
    for j in range(4):
        n=(2,2,2,2)[j] if fin else (4,3,1,0)[j]; t=(f0+.6,f0+1.6,f0+2,n0)[j]
        with al(ez(sh+.8) if fin else ez(t)): text(985,Y(j)+20,str(n),58,TX['green' if fin else 'red' if n in(4,0) else 'gray'],1,an='c')
    if b[1]-.1<G.T<b[2]:
        with until(b[2]):
            label(1420,250,'the usual fix',b[1],sz=46,w=760); F=chart(1140,800,1790,330,'steps','load of an expert',b[1]+.1); line([F(0,.5),F(1,.5)],TX['green'],4,ez(u-.4,.8),False,[12,10]); curve([F(i/20,.95-.3*i/20) for i in range(21)],P['gray'][1],sl,2,7,None); curve([F(i/60,.5+.38*math.cos(i/60*20)) for i in range(61)],P['red'][1],sw-.9,2.6,6,None); label(1465,370,'too slow',sl+.8,sz=40); label(1465,770,'swings',sw,'red',40)
    if G.T>=b[2]:
        label(1420,250,'Kimi K3',b[2],'purple',48); R=random.Random(4)
        for i in range(32):
            with al(ez(a+(i%8)*.08+(i//8)*.08)): box(1200+(i%4)*110,290+(i//4)*46,96,36,mix(P['purple'][0],P['purple'][1],R.uniform(.1,.9)),None,0,5)
        label(1420,715,'scores of the batch',a+.4,'purple',42); [arrow((1248+j*110,745),(1248+j*110,(810,790,785,770)[j] if j else 815),c+j*.3,TX['red' if j<2 else 'green'],7) for j in range(4)]; label(1420,880,'one step to a fair share',sh,'green',46,w=800)
def s13(b):
    o,w,l,r=cue(0,'one model'),cue(0,'write the page'),cue(0,'screenshot'),cue(0,'repair')
    if G.T<b[1]:
        with until(b[1]):
            bx(730,300,460,160,'Kimi K3','purple',58,None,.2); label(960,540,'text and pictures',o,'purple',44); codecard(120,290,360,400,w,'blue'); label(300,770,'writes',w+.4,'blue',46); path([(720,380),(500,440)],w-.3,TX['blue']); G.T<r+.6 and shop(1370,300,430,cue(0,'web shop')+.3,True); G.T>=r+.6 and shop(1370,300,430,r+.6); label(1585,770,'looks' if G.T<r else 'repaired',l if G.T<r else r+.6,'orange' if G.T<r else 'green',46); path([(1360,460),(1200,400)],l,TX['orange'])
            path([(960,560+20),(960,860),(300,860),(300,790)],r-.2,TX['green'],6)
    else:
        f,u,s,j=cue(1,'finished picture'),cue(1,'unstable'),cue(1,'from scratch'),cue(1,'just as well'); label(90,300,'finished part, attached',f,'red',46,'l',700); label(90,620,'trained from scratch',s,'green',46,'l',700)
        R=random.Random(3); p1=[(700+i*18,420-R.uniform(-1,1)*18-(150*R.random() if i%6==3 else 0)) for i in range(62)]; p2=[(700+i*18,740-R.uniform(-1,1)*9) for i in range(62)]
        curve(p1,P['red'][1],f+1,u-f+1,6,None); curve(p2,P['green'][1],s,3,6,None); label(90,360,'jumps: unstable',u,'red',42,'l',560); label(90,680,'calm, and just as good',j,'green',42,'l',560); note('The lines are a sketch after Figure 6: how strong the corrections to the picture part are during training.')
def s14(b):
    a,h,l=cue(0,'adjusted'),cue(0,'Each attention head'),cue(0,'large heads')
    if G.T<b[1]:
        with until(b[1]):
            H=(330,90,150,60)
            for i,v in enumerate(H):
                x=170+i*180
                with al(ez(.3+i*.35)): box(x,720-v,110,v,P['gray'][1],None,0,8)
                q=ez(h+i*.45,.8); x2=1090+i*180
                with al(ez(h+i*.45)): vv=v*(1-q)+190*q; box(x2,720-vv,110,vv,P['yellow'][1],None,0,8)
            label(495,800,'one correction for all heads',a,sz=42,w=760); label(1415,800,'one for each head',h+.8,'yellow',42,w=760); label(495,300,'large heads win',a+1.2,'red',44); label(1415,300,'equal say',l,'green',44); arrow((900,560),(1030,560),h)
    else:
        s,t=cue(1,'the same quality'),cue(1,'two and a half'); label(90,280,'computing needed for the same quality',b[1]+.1,sz=46,an='l'); hbars([('Kimi K2',2.5,'gray',b[1]+1.2,''),('Kimi K3',1,'yellow',s,'')],y=350,x=420,W=1280,h=140,gap=210); label(1300,650,'2.5 times less',t,'green',56,w=900); note('Compared at the same loss on held-out text.')
def s15(b):
    f=cue(0,'four stages'); m=cue(0,'a million'); e=cue(0,'most expensive'); W_=(70,170,430,1000); N=('8,000 tokens','64,000','256,000','1 million')
    if G.T<b[1]:
        with until(b[1]):
            for i in range(4):
                t=(.4,f-.6,f+.2,m-.2)[i]
                with al(ez(t)): box(90,250+i*140,W_[i]*ez(t,.9)+8,96,P['yellow'][1],None,0,10)
                label(120+W_[i],316+i*140,N[i],t+.4,'yellow',46,'l',600)
            label(960,870,'the longest stage is kept short',e,'green',46,w=1100); note('The bars are not to scale.')
    else:
        l,s=cue(1,'far back'),cue(1,'pieces'); 
        for i in range(28):
            with al(ez(b[1]+i*.06)): box(90+(i%14)*124,270+(i//14)*150,108,120,P['gray'][0],P['gray'][1],3,8); [line([(104+(i%14)*124,300+(i//14)*150+k*26),(180+(i%14)*124,300+(i//14)*150+k*26)],LINE,5) for k in range(3)]
        for k,i in enumerate((1,8,17,26)):
            x=90+(i%14)*124; y=270+(i//14)*150
            with al(ez(s-.2+k*.5)): box(x,y,108,120,P['yellow'][1],None,0,8); text(x+54,y+78,str(k+1),56,BG,1,an='c')
            line([(x+54,y+130),(960,690)],TX['yellow'],4,ez(s+1.9+k*.2,.5))
        label(960,250,'a long text alone is not enough',l,'red',42,w=1200) if G.T<s else None; bx(660,700,600,130,'one task','yellow',50,'needs all four pieces',s+2.4)
def s16(b):
    A=[('general tasks',cue(0,'general tasks')),('agents',cue(0,'agents')),('coding',cue(0,'coding'))]; E=[('a little',cue(0,'a little')),('more',cue(0,'a little')+.9),('the most',cue(0,'as much'))]; n_,r,p=cue(1,'nine specialists'),cue(1,'earns a reward'),cue(1,'punished')
    for i in range(3): bx(90,330+i*150,360,120,'','gray',44,None,.2+i*.4)
    for i,(a,t) in enumerate(A): bx(90,330+i*150,360,120,a,('blue','orange','green')[i],44,None,t)
    for j,(a,t) in enumerate(E): label(600+j*230,290,a,t,'purple',42,w=220)
    label(830,240-10,'thinking',E[0][1]-.6,sz=36,w=300)
    for i in range(3):
        for j in range(3): person(600+j*230,365+i*150,24,n_-.8+(i*3+j)*.16,('blue','orange','green')[i])
    label(830,850,'nine specialists',n_,'purple',50,w=700)
    bx(1330,330,500,150,'good result','green',50,'reward',r); bx(1330,560,500,150,'too many tokens','red',50,'penalty',p-1)
def s17(b):
    s,w,m=cue(0,'one student'),cue(0,'writes the answers'),cue(0,'matching'); o=cue(1,'Over time')
    for i in range(9): person(1130+(i%3)*250,320+(i//3)*165,34,.2+i*.12,('blue','orange','green')[i//3])
    person(320,370,70,s,'purple','student'); 
    if G.T<b[1]:
        with until(b[1]):
            for i in range(7):
                t=w+i*.35
                with al(ez(t)): box(90+i*122,700,108,80,P['purple'][0],P['purple'][1],3,8)
                with al(ez(m+.5+i*.35)): g=i not in(2,5); dot(144+i*122,840,28,P['green' if g else 'red'][1]); text(144+i*122,856,'+' if g else '–',44,BG,1,an='c')
            with al(ez(m)): box(1055,585,150,165,None,TX['yellow'],7,16)
            path([(1045,665),(980,665),(980,840),(960,840)],m+.3,TX['yellow'],6); label(1400,860,'rates every token',m+1.5,'yellow',46,w=640)
    else:
        for i in range(9): [pulse([(1130+(i%3)*250,340+(i//3)*165),(420,440)],o+i*.22+j*2.1,o+i*.22+j*2.1+1.3,TX[('blue','orange','green')[i//3]],14) for j in range(2)]
        label(530,800,'one model with all nine skills',o+.8,'purple',50,w=900)
def s18(b):
    c,d,t=cue(0,'separate checker'),cue(0,"says that it's done"),cue(1,'tools')
    if G.T<b[1]:
        with until(b[1]):
            shop(130,300,500,.3); label(380,760,'what was built',cue(0,'really built'),sz=46); bx(860,370,400,170,'checker','green',56,None,c); arrow((650,455),(845,455),c+.4,TX['green'],7); bx(1390,370,420,170,'it counts','green',50,None,cue(0,'really built')+.6); arrow((1275,455),(1375,455),cue(0,'really built')+.3,TX['green']); bx(860,660,400,130,'"I\'m done."','red',48,None,d-1.2); line([(860,800),(1260,650)],RD,9,ez(d,.5)); label(1600,745,"doesn't count",d+.2,'red',46)
    else:
        for j in range(3):
            x=130+j*590; tt=t+j*1.5; bx(x,250,480,100,f'task {j+1}','gray',46,None,b[1]+j*.2); R=random.Random(j+2)
            for i in range(6):
                with al(ez(tt+i*.12)):
                    k=(i*(j+1)+j)%5; c_=('blue','orange','green','purple','yellow')[k]; X=x+30+(i%3)*150; Y=400+(i//3)*150; box(X,Y,120,120,P[c_][0],P[c_][1],4,14 if k%2 else 60)
        label(960,830,'other tools each time',cue(1,'getting used'),'green',50,w=1100)
def s19(b):
    w,c,e=cue(0,'more tokens'),cue(1,'get copies'),cue(1,'exactly'); H=(8,3,4,1); q=ez(e,1.4)
    for i in range(4):
        x=130+i*430; h=(H[i]*(1-q)+4*q)*48
        with al(ez(.2+i*.3)): box(x,280,330,520,NEU,LINE,4,14); text(x+165,860,f'machine {i+1}',42,INK,1,an='c')
        with al(ez(w-.5+i*.1)): box(x+30,770-h,270,h,P['green' if q>.9 else 'red' if i==0 else 'yellow'][1],None,0,8)
        if i and G.T<b[1]: label(x+165,360,'waits',cue(0,'others wait')-.3+i*.2,'red',46)
        if i in(1,3) or i==2: 
            with al(ez(c+i*.4)): box(x+95,300,140,90,P['purple'][0],P['purple'][1],4,10); text(x+165,357,'copy',38,TX['purple'],1,an='c')
    label(960,250,'the same amount everywhere',e+1.2,'green',44,w=1000); note('An example. The gray frames are machines, the bars are tokens to handle.')
def s20(b):
    r,s,l,k=cue(0,'Reading all'),cue(1,'are saved'),cue(1,'loads the notes'),cue(1,'continues')
    for i in range(24):
        with al(ez(.2+i*.09)): box(90+i*72.5,330,60,90,P['gray'][0],P['gray'][1],3,6)
    if G.T<b[1]:
        with until(b[1]):
            for j in range(3): 
                with al(1 if G.T<r+j*1.4+1.3 else .25): line([(90,500+j*90),(90+1730*ez(r-1.4+j*1.4,1.3),500+j*90)],P['red'][1],14)
            label(960,830,'everything again, each time',cue(0,'each time'),'red',48,w=1100)
    else:
        for j,x in enumerate((8,16,22)): 
            X=90+x*72.5-6; line([(X,300),(X,450)],TX['purple'],7,ez(s+j*.5,.4)); notebook(X-45,480,90,120,s+.2+j*.5,'purple',seed=j+3)
        for i in (22,23):
            with al(ez(k+(i-22)*.5)): box(90+i*72.5,330,60,90,P['green'][1],None,0,6)
        with al(ez(l)): box(90+22*72.5-66,465,120,150,None,TX['yellow'],6,12)
        path([(90+22*72.5,630),(90+22*72.5,700)],l+.3,TX['yellow']); label(1650,765,'load',l+.5,'yellow',46,w=300); label(960,860,'only the new part is read',k,'green',48,w=1100); label(480,690,'saved notes',s+.8,'purple',46)
def s21(b):
    a,k,o=cue(0,'one score'),cue(0,'close behind'),cue(0,'ahead of'); st,wk=cue(1,'strong in coding'),cue(1,'questions at')
    label(90,240,'score from an outside group (longer is better)',a-.6,sz=40,an='l'); mx=62
    I=[('Claude Fable 5',59.9,'gray',k+.9),('GPT-5.6 Sol',58.9,'gray',k+1.2),('Kimi K3',57.1,'green',k-.4),('Claude Opus 4.8',55.7,'gray',o),('GPT-5.5',55.0,'gray',o+.9),('GLM-5.2, open',51.1,'gray',o+1.8)]
    hbars([(n,v,c,t,'%.0f'%v) for n,v,c,t in I],y=265,x=470,W=880,h=62,gap=82,mx=mx)
    bx(1500,280,340,130,'coding','green',46,'strong',st); bx(1500,440,340,130,'tools','green',46,'strong',cue(1,'work with tools')); bx(1500,600,340,130,'research','red',46,'behind',wk); note('Artificial Analysis, Intelligence Index, 23 July 2026.')
def s22(b):
    f,c=cue(0,'four points'),cue(1,'38'); label(90,250,'points in the coding test',.2,sz=44,an='l'); hbars([('Claude Fable 5',76.9,'gray',cue(0,'coding test')-.6,'77'),('Kimi K3',72.9,'green',f-.6,'73')],y=280,x=520,W=1100,h=96,gap=120)
    label(90,590,'cost of a task',b[1]-.8,sz=44,an='l'); hbars([('Claude Fable 5',100,'gray',b[1]-.3,'100%'),('Kimi K3',38,'green',c-.3,'38%')],y=620,x=520,W=1100,h=96,gap=120); note('Kimi Code Bench 2.0, made and measured by the authors. Each model ran in its own coding tool.')
def s23(b):
    r,d,t=cue(0,'48 hours'),cue(0,'small chip'),cue(0,'tiny model'); bu,im,ck,si=cue(1,'built'),cue(1,'improved'),cue(1,'checked'),cue(1,'simulation')
    progress(90,250,1100,.4,b[1]+5,'orange'); label(1230,285,'48 hours, one run',r,'orange',46,'l',600); chip(110,370,520,420,d,b[1]+4,'orange',9); label(370,870,'its own design',t,'orange',44)
    for i,(s,tt) in enumerate((('build',bu),('improve',im),('check',ck))): bx(780+i*360,400,320,130,s,('blue','purple','green')[i],48,None,tt); i and arrow((780+i*360-38,465),(780+i*360-4,465),tt)
    path([(1660,545),(1660,610),(940,610),(940,545)],ck+.5,MUT,5); bx(780,680,1040,130,'only tested in simulation','red',50,None,si)
def s24(b):
    T=[.1,cue(0,'a choice among'),cue(0,'many experts'),cue(0,'Nine specialists'),cue(1,'still ahead'),cue(1,'are open')]
    for i,(n,c) in enumerate((('fading notes','blue'),('earlier layers','purple'),('equal work','green'))): bx(90+i*590,240,560,110,n,c,48,None,T[i])
    for i in range(6):
        with al(ez(T[0]+.3+i*.1)*(.2+.16*i)): box(110+i*90,390,76,70,P['blue'][1],None,0,8)
        with al(ez(T[1]+.3+i*.1)): box(700+i*90,390,70,70,P['purple'][1 if i in(0,3) else 0],P['purple'][1],3,8)
        with al(ez(T[2]+.3+i*.1)): box(1290+i*90,390,70,70,P['green'][1],None,0,8)
    for i in range(9): person(260+i*130,570,24,T[3]+i*.09,('blue','orange','green')[i//3])
    arrow((1420,605),(1520,605),T[3]+1); person(1620,575,38,T[3]+1.2,'purple'); label(520,800,'two closed models still ahead',T[4],sz=46,w=840); label(1420,800,'open weights',T[5],'green',56,w=700)
