import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('blue','#1E3354','#6D9BDB','#A9C8F7'); color('yellow','#43381A','#D9B44F','#F3D98C'); color('red','#46201F','#D0554F','#F7A39C'); color('green','#1F3A1D','#5C9A4C','#A5DB95'); color('purple','#33284A','#8D6FB3','#CBB3EC')   # as in Figure 1: blue = without thinking, yellow = the thinking model, red = thoughts, green = reward, purple = difference
CH=['1 Introduction','2 How it works','3 Setup','4 Results','5 Tests','7 Conclusion']
kit.SEC={0:'#DDE1E8',1:TX['red'],2:TX['blue'],3:TX['green'],4:TX['purple'],5:TX['yellow']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Thinking comes late'),'s02':(0,'Section 1','Think before the next word'),'s03':(1,'Section 2','What is a good thought?'),'s04':(1,'Section 2','The reward'),'s05':(1,'Section 2','The whole picture'),'s06':(1,'Section 2','The slow copy'),'s07':(1,'Section 2.4','Several thoughts'),'s08':(1,'Section 2.4','Only the thoughts are trained'),'s09':(4,'Section 5','Any text will do'),'s10':(3,'Section 4','A small model'),'s11':(3,'Section 4','The gain stays'),'s12':(3,'Section 4','A larger model'),
's13':(4,'Section 5','Think, or read more?'),'s14':(4,'Section 5','Thoughts need room'),'s15':(2,'Section 3','How it was used'),'s16':(5,'Section 7','In short')}
FIG={'s02':'Drawn from Figure 1','s04':'Section 2.2, Equation 5','s05':'Drawn from Figure 1','s06':'From Section 2.1','s07':'Drawn from Equation 7','s09':'Table 4','s10':'Table 1','s11':'Table 1','s12':'Table 2','s13':'Table 4','s14':'Figure 2b'}
G_=lambda:kit.G.T
def tick(x,y,t,c='green',r=34):
    with al(ez(t,.3)): dot(x,y,r,P[c][1]); line([(x-r*.45,y),(x-r*.1,y+r*.38),(x+r*.5,y-r*.38)],BG,8)
def plant(x,y,t):
    "as in Figure 1: a plant and the sun"
    with al(ez(t)):
        dot(x-130,y-150,46,P['yellow'][1])
        for i in range(8): a=i*math.pi/4; line([(x-130+62*math.cos(a),y-150+62*math.sin(a)),(x-130+84*math.cos(a),y-150+84*math.sin(a))],P['yellow'][1],7)
        line([(x+90,y),(x+90,y-150)],P['green'][1],10)
        for s,h in ((-1,50),(1,80),(-1,110)): line([(x+90,y-h),(x+90+s*62,y-h-34)],P['green'][1],20)
        dot(x+90,y-165,26,P['red'][1]); box(x-10,y,200,26,'#6B4A2A',None,0,6)
def s00(b):
    title_slide(b[0],['RLP: Reinforcement as a','Pretraining Objective'],[],'Ali Hatamizadeh, Syeda Nahida Akter, and others','NVIDIA, Carnegie Mellon, Boston, Stanford  ·  October 2025',[('Paper','arxiv.org/abs/2510.01265'),('Page','github.com/NVlabs/RLP')])
    bx(1330,300,420,120,'text …','gray',44); arrow((1540,425),(1540,485),0); bx(1330,500,420,120,'a thought','red',46); arrow((1540,625),(1540,685),0); bx(1330,700,420,120,'next word','green',46)
def s01(b):
    person(190,400,46,.1,'yellow'); R=random.Random(5); x=330; i=0; t0=cue(0,'shelf'); K=['#6D9BDB','#4A6FA5','#8AAEDC','#5B7FB0']
    while x<1500:
        w=R.randint(26,44); h=R.randint(130,190)
        with al(ez(t0+i*.07,.3)): box(x,500-h,w,h,K[i%4],None,0,4)
        x+=w+5; i+=1
    with al(ez(.2)): box(320,502,1500,14,GRB,None,0,4)
    e=cue(0,'there are'); page(1590,332,150,168,e,'yellow',4,2); tick(1742,340,cue(0,'with points'),'green',30)
    if G_()>b[1]-.1:
        g,p=cue(1,'It reads'),cue(1,'Practice'); q=lin(g,3)
        with al(ez(g)): box(330,580,1200*q,100,P['blue'][1],None,0,10)
        label(930,647,'guess the next word',cue(1,'and learns'),BG,48)
        with al(ez(p)): box(1545,580,275,100,P['yellow'][1],None,0,10)
        label(1682,647,'practice',p+.2,BG,46)
    if G_()>b[2]-.1:
        u=cue(2,'nothing'); v=cue(2,'stop and')
        with al(ez(u)): box(330,730,1200,160,None,TX['red'],4,14,[14,12])
        label(930,828,'stop and think?',v,'red',58)
        for k in range(3): pulse([(340,555),(1520,555)],b[2]+k*1.6,b[2]+2.2+k*1.6,INK,14)
SEN=('Photosynthesis is the process plants, algae, and some bacteria','use to make their own food using …')
def s02(b):
    label(960,250,SEN[0],.1,sz=42); label(960,310,SEN[1],.4,sz=42)
    n=cue(0,'Normally'); label(480,420,'normally',n,'blue',46); arrow((480,440),(480,500),cue(0,'just guesses')); bx(270,510,420,120,'sunlight','blue',54,None,cue(0,'right away')); plant(480,905,cue(0,'plants'))
    if G_()>b[1]-.1:
        w=cue(1,'it first'); label(1390,420,'with RLP',b[1],'red',46); arrow((1390,440),(1390,475),w); bx(990,485,800,210,' ','red',30,None,w+.2)
        label(1390,565,'It’s about how plants make food.',cue(1,'The sentence'),INK,42); label(1390,640,'That takes energy from the sun.',cue(1,'That takes'),INK,42)
    if G_()>b[2]-.1: s=cue(2,'Only then'); arrow((1390,705),(1390,770),s); bx(1180,780,420,120,'sunlight','green',54,None,cue(2,'sunlight')-.2); k=cue(2,'But how'); ring(990,485,800,210,k); pulse([(1390,700),(1390,775)],k+1,k+1.8,INK,14)
W_=['their','own','food','using','sunlight']
def s03(b):
    if G_()<b[1]-.05:
        c=cue(0,'you can check'); o=cue(0,'Ordinary'); n=cue(0,'no answer')
        with al(ez(.1)): box(170,270,730,520,NEU,P['blue'][1],3,16)
        label(535,350,'math problem',.2,'blue',50); label(535,560,'7 × 8 = 56',.5,INK,84); tick(535,680,c,'green',50)
        with al(ez(o)): box(1020,270,730,520,NEU,P['gray'][1],3,16)
        label(1385,350,'ordinary text',o,'gray',50); page(1265,400,240,290,o+.2,'gray',6,4); label(1385,750,'no answer key',n,'red',46)
    else:
        t=cue(1,'But the next')
        for i,s in enumerate(W_):
            bx(190+i*315,300,290,130,s,'green' if i==4 else 'gray',50,None,b[1]-.2)
        q=ez(t+.5,.9)
        with al(1-q): box(1450,300-150*q*0,290,130,P['yellow'][0],P['yellow'][1],4,12); text(1595,385,'?',64,TX['yellow'],1,an='c')
        label(1595,490,'already there',cue(1,'already'),'green',44)
        g=cue(2,'So a thought'); e=cue(2,'makes this'); bx(190,600,620,150,'a thought','red',54,None,g); arrow((825,675),(1420,675),e-.3,TX['red'],6)
        with al(ez(e)): box(1450,560,290,250,P['gray'][0],P['gray'][1],3,10); box(1450,560+250*(1-lerp(.15,.8,ez(e+.5,1.4))),290,250*lerp(.15,.8,ez(e+.5,1.4)),P['green'][1],None,0,8)
        label(1595,870,'easier to guess',cue(2,'easier'),'green',46)
def ring(x,y,w,h,t,c='yellow',g=14):
    "a frame around the thing the voice asks about"
    with al(ez(t)): box(x-g,y-g,w+2*g,h+2*g,None,TX[c],6,18)
def sweep(x0,x1,y,t,n=2,d=1.4):
    for k in range(n): pulse([(x0,y),(x1,y)],t+k*(d+.1),t+k*(d+.1)+d,TX['yellow'],14)
def rowb(y,n,sub,v,c,t,rw=None,rt=0):
    label(560,y+(42 if sub else 62),n,t,c,46,'r')
    if sub: label(560,y+92,sub,t+.3,INK,36,'r')
    q=ez(t+.5,.9)
    with al(ez(t)): box(600,y,800,100,P['gray'][0],None,0,10); box(600,y,800*v*q,100,P[c][1],None,0,10)
    label(600+800*max(v,.10)+24,y+66,f'{int(v*100+.5)}%',t+.7,c,52,'l',200)
    if rw: bx(1480,y-5,350,110,rw[0],rw[1],46,None,rt)
def s04(b):
    label(600,270,'chance for “sunlight”',.1,'gray',44,'l'); rowb(310,'no thought',None,.10,'blue',cue(0,'Without'))
    if G_()>b[1]-.1: rowb(490,'thought 1','energy from the sun',.40,'red',cue(1,'With this')-.1,('reward: +','green'),cue(1,'gets a'))
    if G_()>b[2]-.1: rowb(670,'thought 2','plants need water',.05,'red',b[2]+.1,('reward: −','gray'),cue(2,'So the reward'))
    with al(ez(cue(0,'only a small')+.8)): line([(680,425),(680,790)],TX['blue'],4,1,False,[12,10])
    k=cue(2,'But who'); ring(300,310,1100,100,k); sweep(610,1390,360,k+.6,1)
    note('The numbers are an example. The paper uses the logarithm of “with thought ÷ without thought”.')
def net(b,t,m,a,c,d):
    "Figure 1 as a picture. t text, m model's way, a second version's way, d difference"
    bx(110,470,200,130,'text','gray',48,None,t)
    path([(320,560),(370,560),(370,730),(425,730)],m,INK,6); bx(440,655,340,150,'model','yellow',54,None,m+.4); arrow((790,730),(885,730),m+1.4); bx(900,655,270,150,'thought','red',48,None,c[0]); arrow((1180,730),(1265,730),c[1]-.2); bx(1280,655,240,150,'guess','yellow',48,None,c[1])
    path([(320,510),(370,510),(370,340),(425,340)],a,INK,6); bx(440,265,340,150,'second version','blue',46,None,a+.4); arrow((790,340),(1265,340),a+1.4,INK,6); bx(1280,265,240,150,'guess','blue',48,None,a+1.8)
    path([(1530,340),(1665,340),(1665,455)],d,TX['purple'],6); path([(1530,730),(1665,730),(1665,615)],d+.2,TX['purple'],6); bx(1530,470,270,130,'reward','green',52,None,d+.6)
def s05(b):
    m,a,d=cue(0,'Below'),cue(1,'Above'),cue(1,'The difference'); c=(cue(0,'writes a'),cue(0,'and then')); net(b,.2,m,a,c,d); label(1030,320,'no thought',cue(1,'without'),'blue',42)
    pulse([(320,560),(370,560),(370,730),(425,730),(1280,730)],c[1]+.8,c[1]+2.4,TX['yellow'],15); q=cue(1,'So where'); sweep(450,770,430,q+.5,2,1.1)
    with al(ez(q)): box(425,250,370,180,None,TX['yellow'],6,18)
def s06(b):
    T0=[0,b[1],b[2]]; C_=[('slow copy','a tiny bit each step','green',cue(0,'moves a')),('copy never changes','too far behind','red',cue(1,'it would')),('copy follows at once','no difference left','red',cue(2,"there'd be"))]
    for r in range(3):
        if G_()<T0[r]-.1: continue
        y=330+r*220; t=T0[r]+.2; go=cue(0,'After each') if r==0 else t+.5
        q=sum(ez(go+k*.9,.5) for k in range(6))/6; M=lerp(700,1500,q)
        lag=lin(go+.5,6.2); B=[700+(M-700)*lerp(.55,.8,lag) if q>0 else 700,700,M-26 if q>0 else 674][r]
        with al(ez(t)):
            line([(650,y),(1560,y)],LINE,10); text(90,y-6,C_[r][0],fit(C_[r][0],500,46,1),TX['blue'],1)
            if r==1 or r==0: line([(B,y),(M,y)],TX['purple'],8)
            dot(M,y,34,P['yellow'][1]); dot(B,y,30 if r!=2 else 34,P['blue'][1])
        label(90,y+48,C_[r][1],C_[r][3],C_[r][2],42,'l',w=540)
        if r==0: label(M,y-56,'model',cue(0,'the model has'),'yellow',42); label(B,y+76,'copy',t+.3,'blue',42)
    if G_()>b[2]: 
        f=cue(2,'So now')
        with al(ez(f)): box(70,222,1590,208,None,TX['green'],5,18)
        tick(1740,330,f+.2,'green',44)
    if G_()<b[1]:
        n=cue(0,'And the copy')
        with until(b[1]):
            label(960,590,'the copy after each step',n,'blue',44)
            with al(ez(n)): box(330,640,1260*ez(n,.9),110,P['blue'][1],None,0,8)
            with al(ez(n+.8)): box(1594,640,8,110,P['yellow'][1],None,0,2)
            label(960,712,'99.9% old copy',n+.4,BG,48); label(1598,810,'0.1% new model',cue(0,'a tiny'),'yellow',44,w=500)
def s07(b):
    t=cue(0,'writes several')
    if G_()<t:
        with until(t):
            for i,w_ in enumerate(('their','own','food','using','?')): bx(190+i*315,430,290,130,w_,'yellow' if i==4 else 'gray',50,None,.1+i*.12)
            ring(1450,430,290,130,cue(0,'the same spot'))
    R=[1.4,.9,-.1,-.7]; w=cue(0,'Each one'); m=cue(1,'above'); l=cue(1,'Thoughts below'); Z=570
    for i,r in enumerate(R):
        x=160+i*420; bx(x,230,330,110,f'thought {i+1}','red',46,None,t+i*.3); q=ez(w+i*.35,.6); h=100*r*q
        with al(ez(w+i*.35)): box(x+65,Z-max(h,0),200,max(6,abs(h)),P['green' if r>0 else 'red'][1],None,0,6)
        label(x+165,Z-h-18 if r>0 else Z-h+52,f'{r:+.1f}'.replace('-','−'),w+.3+i*.35,'green' if r>0 else 'red',46)
        up=r>.375; tt=(cue(1,'more likely') if up else cue(1,'less likely'))+(i%2)*.3
        with al(ez(tt)): s=1 if up else -1; line([(x+165,775+s*34),(x+165,775-s*34)],TX['green' if up else 'red'],12,1,True)
        label(x+165,868,'more likely' if up else 'less likely',tt+.1,'green' if up else 'red',46)
    with al(ez(m)): line([(130,Z-37),(1790,Z-37)],TX['yellow'],5,1,False,[14,10])
    label(1800,Z-56,'average',m+.2,'yellow',42,'r'); note('The rewards are an example. The paper uses 16 thoughts for each spot.')
def s08(b):
    for i,(s,c) in enumerate((('text','gray'),('thought','red'),('next word','green'))):
        bx(170+i*560,300,460,160,s,c,56,None,.1+i*.15)
        if i: arrow((640+(i-1)*560,380),(720+(i-1)*560,380),.2+i*.15,INK,6)
    o=cue(0,'switched off'); u=cue(0,'The usual'); r=cue(0,'The reward')
    path([(1520,470),(1520,560)],u,MUT,7); bx(1290,575,460,120,'usual training','gray',46,None,u+.4); strike(1290,575,460,120,o); label(1520,760,'off',o+.2,'red',54)
    bx(730,650,460,120,'reward','green',50,None,r); arrow((960,640),(960,475),cue(0,'only changes'),TX['green'],8)
    if G_()>b[1]-.1:
        k=cue(1,'by learning')
        for i in range(4): pulse([(960,640),(960,475)],k+i*1.1,k+i*1.1+1,TX['green'],17)
        with al(ez(k)): box(714,284,492,192,None,TX['yellow'],6,18)
        label(960,860,'more useful thoughts',cue(1,'to think'),'red',52)
def s09(b):
    for i,(s,c,w,v) in enumerate((('web pages','blue','web pages',42.13),('research papers','purple','research papers',41.71),('math textbooks','yellow','math textbooks',41.62))):
        x=140+i*570; t=cue(0,w)
        for k in range(3):
            if G_()<t+k*.15+.45: page(x+75+k*120,215,105,135,.1+(i*3+k)*.3,'gray',4,k+i*3)
            page(x+75+k*120,215,105,135,t+k*.15,c,4,k+i*3)
        label(x+245,415,s,t+.2,c,48,w=520)
        if G_()>b[1]-.1:
            u=cue(1,'Afterwards')+i*.1; g=cue(1,'With every')+i*.5
            line([(x+30,840),(x+460,840)],MUT,4,ez(u))
            for j,(vv,cc,tt,n) in enumerate(((34.19,'gray',u,'at the start'),(v,'green',g,'with RLP'))):
                h=300*vv/42*ez(tt,.7)
                with al(ez(tt)): box(x+70+j*200,840-h,150,h,P[cc][1],None,0,8)
                label(x+145+j*200,840-300*vv/42-14,f'{vv:.1f}',tt+.3,cc,44); label(x+145+j*200,884,n,tt+.1,cc,34,w=210)
    if G_()>b[1]: k=cue(1,"But all that"); sweep(160,1740,470,k,2,1.6)
    note('Percent. Small model, 170 million tokens of text each. Without one hard contest (AIME25), so the start is 34 here, not 30.')
V1=[30.32,30.85,36.03]; V2=[39.34,39.90,42.51]; N3=['at the start','more reading','RLP']; C3=['gray','blue','green']
def three(t,q=None,lab=(1,1,1)):
    for i in range(3):
        y=300+i*190; v=V1[i] if q is None else lerp(V1[i],V2[i],q[i]); tt=t[i]; W=1150
        label(440,y+82,N3[i],tt,INK,48,'r',340)
        with al(ez(tt)): box(470,y,W*v/50*ez(tt+.1,.9),130,P[C3[i]][1],None,0,8)
        if q is not None and q[i]>0: line([(470+W*V1[i]/50,y),(470+W*V1[i]/50,y+130)],BG,5,1,False,[10,8])
        s=f'{V1[i]:.1f}' if q is None or q[i]<.5 else f'{V2[i]:.1f}'; label(470+W*v/50+22,y+84,s,tt+.6,C3[i],56,'l')
def s10(b):
    label(620,255,'average score, math and science',cue(0,"That's its"),'gray',42,'l'); three([cue(0,"That's its"),cue(0,'After some'),cue(1,'but with')])
    m=cue(0,'After some'); [page(1480+i*68,515,56,100,m+.6+i*.2,'blue',4,i) for i in range(5)]; h=cue(1,'Now the same'); [page(1480+i*68,698,56,96,h+i*.2,'green',4,i) for i in range(5)]
    box(130,215,50,50,P['gray'][1],None,0,8); label(200,255,'small model',.3,'gray',40,'l')
    a=cue(1,'clearly'); sweep(480,1280,845,cue(1,"But the gain"),2,1.2)
    with al(ez(a)): box(455,665,1370,160,None,TX['yellow'],5,18)
    note('Percent of right answers, averaged over the tests. Model with 1.7 billion weights.')
def s11(b):
    w,p=cue(0,'worked'),cue(0,'and then'); g=cue(1,'All of them'); label(470,255,'worked examples',w,'purple',44,'l'); label(865,255,'→  practice with rewards',p,'yellow',44,'l')
    three([.1,.1,.1],[ez(g+i*.4,1.2) for i in range(3)])
    h=cue(0,'all three got'); [pulse([(480,365+i*190),(1010,365+i*190)],h+i*.9,h+i*.9+.9,INK,15) for i in range(3)]
    k=cue(1,'But the one')
    with al(ez(k)): box(455,665,1370,160,None,TX['yellow'],5,18)
    sweep(480,1450,845,cue(1,"Then a larger"),2,1.2); note('Dashed marks: the scores before the further training.')
def s12(b):
    box(110,240,34,34,P['gray'][1],None,0,6); q_=ez(.5,1); box(200,274-90*q_,90*q_,90*q_,P['yellow'][1],None,0,8); q2=ez(cue(0,'two different')); [box(208,274-90+10+k*20,74,10,BL if k%2 else BG,None,0,3) for k in range(4) if q2>.5]; label(350,262,'12 billion weights',cue(0,'about seven'),'gray',44,'l'); label(1000,262,'two kinds of layers',cue(0,'two different'),'yellow',44,'l')
    for y,n,a,z,ta,tz in ((330,'before',42.81,61.32,cue(0,'With RLP')-1,cue(0,'With RLP')),(600,'after',65.31,68.09,b[1]+.2,cue(1,'RLP still'))):
        if y>500 and G_()<b[1]-.1: continue
        label(90,y+100,n,ta-.4,'yellow',50,'l'); label(90,y+150,'further training',ta-.2,'gray',36,'l')
        for k,(m,v,c,t) in enumerate((('normal',a,'blue',ta),('RLP',z,'green',tz))):
            label(600,y+66+k*115,m,t,c,46,'r')
            with al(ez(t)): box(625,y+k*115,980*v/75*ez(t,.8),100,P[c][1],None,0,8)
            label(625+980*v/75+22,y+68+k*115,f'{v:.1f}',t+.5,c,52,'l')
    sweep(640,1500,583,cue(1,"The authors"),2,1.3); label(90,890,'Worse in two math tests, before: AMC23 71 → 57, MATH-500 80 → 79',cue(1,"it wasn't"),'red',38,'l')
def s13(b):
    if G_()<b[1]-.05:
        t=cue(0,'the model could'); u=cue(0,'35 times'); label(960,250,'the same computing',cue(0,'For the same'),'yellow',52); label(350,350,'RLP',.3,'red',52); page(260,390,180,230,.3,'red',5); label(1300,350,'normal reading',t,'blue',52)
        for i in range(35): page(870+(i%12)*74,390+(i//12)*86,62,76,t+.4+i*.05,'blue',3,i)
        with al(ez(.8)):   # the thoughts cost, not the text
            for k in range(3): box(480+k*0,410+k*72,170-k*30,46,P['red'][0],P['red'][1],3,20)
        label(565,350,'+ thoughts',1.0,'red',40,w=260); label(1300,760,'35 × the text',u,'blue',56); label(350,760,'1 × the text',u-.4,'red',56); sweep(870,1750,820,cue(0,'So the authors'),1,1.8)
    else:
        label(470,255,'average score',b[1]+.1,'gray',42,'l'); hbars([('at the start',34.19,'gray',b[1]+.1,'34.2'),('35 × reading',38.04,'blue',cue(1,'All that'),'38.0'),('RLP',43.36,'green',cue(1,'But thinking'),'43.4')],y=300,x=470,W=1150,h=130,gap=190,mx=50,size=48,vsize=56)
        sweep(480,1450,845,cue(1,'So how'),2,1.2); note('This average leaves out one hard contest (AIME25), too.')
LEN=[('64',11.5),('128',9.96),('256',14.08),('512',24.65),('1024',38.89),('2048',42.17),('4096',42.21)]
def s14(b):
    F=chart(330,790,1700,270,'','average score',.1,None,[('0',0),('20',.4),('40',.8)]); p=[(.06+i*.145,v/50) for i,(_,v) in enumerate(LEN)]
    d=cue(0,'The dashed'); s=cue(0,'When thoughts'); m=cue(1,'With more'); e=cue(1,'But the last')
    with al(ez(d)): line([F(0,34.03/50),F(1,34.03/50)],TX['yellow'],5,1,False,[14,10])
    label(F(.02,0)[0],F(0,34.03/50)[1]-20,'at the start',d+.2,'yellow',42,'l')
    series(F,p[:3],'red',s,1.8)
    label(1015,890,'room for each thought, in tokens (pieces of words)',cue(0,'short and'),MUT,34)
    for i,(n_,_) in enumerate(LEN): label(F(p[i][0],0)[0],834,n_,s+i*.8 if i<3 else m+(i-2)*.75 if i<6 else e,INK,34)
    fw=cue(0,'far worse'); qx=F(p[0][0],0)[0]; [pulse([(qx,F(0,34.03/50)[1]+10),(qx,F(0,11.5/50)[1]-20)],fw+k*1.1,fw+k*1.1+1,TX['red'],15) for k in range(2)]
    if G_()>e: sweep(F(0,0)[0]+10,F(1,0)[0],F(0,34.03/50)[1],cue(1,"So what's"),2,1.3)
    if G_()>m: series(F,p[2:6],'green',m,2.4)
    if G_()>e: series(F,p[5:],'gray',e,.8)
    for i,c,t,dx in ((1,'red',s+1.2,0),(5,'green',m+2.4,0),(6,'gray',e+.8,0)): q=F(*p[i]); label(q[0],q[1]-34,f'{LEN[i][1]:.1f}',t,c,48)
def s15(b):
    t=cue(0,'RLP only'); u=b[1]; label(90,385,'when',.1,'gray',46,'l'); r=cue(0,'that had already')
    with al(ez(r)): box(330,310,1230*lin(r,1.6),120,P['blue'][1],None,0,10)
    label(945,387,'normal reading',r+.6,BG,50)
    with al(ez(t)): box(1572,310,250,120,P['red'][1],None,0,10)
    label(1697,387,'RLP',t+.2,INK,50)
    if G_()>u-.1:
        label(90,640,'where',u,'gray',46,'l'); o=cue(1,'only one'); a=cue(1,'In theory'); R=random.Random(3); x=330; y=530; n=0
        while y<800:
            w=R.randint(80,190)
            if x+w>1822: x=330; y+=92; continue
            on=n==14; k=ez(o+.3) if on else ez(a+n*.05)*.35
            with al(ez(u+n*.02)): box(x,y,w,60,mix(P['gray'][0],P['red'][1],k),P['gray'][1],2,8)
            if on: X=x+w/2; Y=y
            x+=w+14; n+=1
        label(960,880,'one word in each text',o+.4,'red',50)
    note('12-billion model: 19.8 trillion tokens (pieces of words) of normal reading, then 0.25 billion with RLP.') if G_()<b[1]-.1 and G_()>t else None
    pulse([(300,905),(1620,905)],b[1]+6.7,b[1]+8.7,TX['yellow'],12)
def s16(b):
    th,w,g=cue(0,'to think'),cue(0,'the next word'),cue(0,'A thought is')
    bx(150,300,420,170,'text …','gray',56,None,.1); arrow((585,385),(735,385),th,INK,7); bx(750,300,420,170,'a thought','red',56,None,th+.2); arrow((1185,385),(1335,385),w,INK,7); bx(1350,300,420,170,'next word','green',56,None,w+.2)
    with al(ez(g)): box(1350,500,420,44,P['gray'][0],P['gray'][1],2,12); box(1350,500,420*lerp(.15,.8,ez(g+1,1.6)),44,P['green'][1],None,0,12)
    path([(1560,560),(1560,640),(960,640),(960,485)],cue(0,'more likely'),TX['green'],7); label(1260,618,'reward',cue(0,'more likely')+.4,'green',46)
    if G_()>b[1]-.1:
        for i,(s,c,q) in enumerate((('no answer key','red','So it needs'),('ordinary text','blue','it works on'),('part of the gain stays','yellow','And part'))): bx(150+i*550,720,520,120,s,c,46,None,cue(1,q))
    label(960,905,'arxiv.org/abs/2510.01265',cue(1,'And part')+.6,TEAL,38)
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s03': [(190, 900, 1576, 0, 2, 4.3)], 's05': [(110, 470, 200, 130, 0, 0.9)], 's07': [(160, 898, 1640, 0, 1, 6.2)], 's08': [(730, 300, 460, 160, 0, 6.1)], 's12': [(90, 567, 1465, 0, 0, 6.9)], 's15': [(90, 452, 1732, 0, 0, 5.9)]}
moves(globals(),MOVE)
