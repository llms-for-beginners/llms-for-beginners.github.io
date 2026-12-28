import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math'); sys.path.insert(1,'/home/stickbot/Downloads/research-videos/source/vmg2')
from mcom import *
import sim
# paper colors (Figures 3 and 4): blue = forward, green = backward, gray = waiting. teal = layers, purple = people and tensor parallelism, yellow = look here and what is sent
color('fw','#1D2A47','#6F93D8','#9DB9EE'); color('fw2','#22304F','#A9C1EE','#C9D8F6'); color('bw','#1E361B','#86B86B','#A9D690'); color('bw2','#26402A','#BBDCA6','#D3EBC4'); color('lay','#123233','#3FA79F','#7FD6CE'); color('wood','#3A2A1C','#A9794E','#D9AE84')
kit.FIGPRE='Paper: '
CH=['1 Why','2 Three ways','2.2 Pipelines','3 The mix','4.1 One trick','5 Results','5.2 ZeRO','5.4 Best mix','Limits']
kit.SEC={0:'#DDE1E8',1:TX['purple'],2:BL,3:TX['yellow'],4:TX['orange'],5:TX['green'],6:TX['pink'],7:TX['yellow'],8:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Why so many cards?'),'s02':(1,'The idea','Three ways to share the work'),'s03':(1,'Section 2','The same for a model'),'s04':(2,'Section 2.2','The pipeline and its bubble'),'s05':(2,'Section 2.2','A better order'),'s06':(2,'Section 2.2','Two groups on each card'),'s07':(3,'Section 3','What goes where?'),'s08':(7,'Section 5.4','The best mix'),'s09':(5,'Section 5.1','A trillion parameters'),'s10':(4,'Section 4.1','Send it only once'),'s11':(5,'Section 5.1','At full size'),'s12':(5,'Section 5.1','How long would training take?'),'s13':(6,'Section 5.2','Against ZeRO'),'s14':(8,'Limits','What to keep in mind'),'s15':(8,'In short','What to remember')}
FIG={'s04':'Figure 3','s05':'Figure 4','s06':'Figure 4','s08':'Figure 13','s10':'Figure 9','s11':'Table 1','s13':'Table 2','s14':'Sections 1 and 5'}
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

def chair(cx,y,s,a=1,st=3):
    "a chair, s high. st: 1 = seat, 2 = with legs, 3 = with back"
    if kit.G.probe or kit.G.alpha*a<=.003: return
    with al(a):
        c=TX['wood']; w=s*.55
        if st>2: [box(cx-w/2,y+k*s*.14,w,s*.07,c,None,0,3) for k in (0,1.2)]; box(cx-w/2,y,s*.08,s*.5,c,None,0,3); box(cx+w/2-s*.08,y,s*.08,s*.5,c,None,0,3)
        box(cx-w*.6,y+s*.48,w*1.2,s*.12,c,None,0,4)
        if st>1: box(cx-w*.5,y+s*.6,s*.08,s*.4,c,None,0,3); box(cx+w*.5-s*.08,y+s*.6,s*.08,s*.4,c,None,0,3)
def table(x,y,w,t):
    with al(ez(t,.4)): box(x,y,w,22,P['wood'][1],None,0,6); box(x+18,y+22,16,70,P['wood'][1],None,0,3); box(x+w-34,y+22,16,70,P['wood'][1],None,0,3)
def stack(x,y,w,h,n,t,c='lay',every=.12):
    "n layers, the first at the bottom"
    for i in range(n):
        with al(ez(t+i*every)): box(x,y+h-(i+1)*(h/n)+5,w,h/n-10,P[c][0],P[c][1],3,8)
def panel(i,t,c='gray'):
    with al(ez(t,.4)): box(90+i*590,200,560,640,NEU,P[c][1],3,18)
Y4=lambda y,h,g:[y+k*(h+g) for k in range(4)]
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
    y_,m,w,tk,z=cue(0,'almost three'),cue(1,'many cards'),cue(1,'they wait'),cue(1,'spend their time'),cue(1,'How do you'); o=cue(0,'a single')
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
def s02(b):
    ch,sec,sm,one,ln,ps,z=cue(0,'builds chairs'),cue(0,'a second'),cue(0,'does the same'),cue(1,'one part'),cue(2,'Each person'),cue(2,'and passes'),cue(2,'What does'); ta=cue(1,'at the same')
    for i,q in enumerate((.05,b[1]-.2,b[2]-.2)):
        with al(ez(.05+i*.1)): box(90+i*590,200,560,640,None,LINE,3,18)
        panel(i,q)
    for k,q in ((0,.3),(1,sec)):
        y=270+k*245
        with al(ez(q)):
            if not kit.G.probe: poly([(125,y+18),(370,y-55),(615,y+18)],P['wood'][0],P['wood'][1],4)
            box(150,y+18,440,162,NEU,P['wood'][1],4,6)
        person(250,y+72,26,q+.2,'purple'); chair(460,y+48,118,ez((ch if k==0 else sm)))
    table(860,560,200,b[1]); table(740,560,440,b[1])
    for j,(x,y) in enumerate(((800,400),(1120,400),(960,300))): person(x,y,34,b[1]+.2+j*.35,'purple')
    chair(960,430,130,ez(one)); 
    for x in (850,1070): pulse([(x-(40 if x<960 else -40),470),(960,500)],ta+.2,ta+1.4,TX['yellow'],13); pulse([(x-(40 if x<960 else -40),470),(960,500)],ta+1.4,ta+2.6,TX['yellow'],13)
    for j in range(3):
        x=1365+j*180; person(x,370,32,b[2]+.1+j*.25,'purple'); table(x-70,600,140,b[2]+.1+j*.25)
        chair(x,480,115,ez(ln+j*.45),j+1)
        if j<2: arrow((x+50,540),(x+125,540),ps+j*.35,TX['yellow'],6)
    for i,(s,q) in enumerate((('a second workshop',sec+.4),('one table',ta),('a line',b[2]+.4))): label(370+i*590,800,s,q,INK,48,w=520)
    pulse([(90,880),(1830,880)],z,z+1.8,TX['yellow'],16)
def s03(b):
    st,cp,rd,dp,ins,sev,tp,fi,nx,pp,z=cue(0,'a stack of'),cue(0,'copy the whole'),cue(0,'each copy'),cue(0,"That's data"),cue(1,'cut inside'),cue(1,'several cards'),cue(1,"That's tensor"),cue(2,'The first card'),cue(2,'the next card'),cue(2,"That's a"),cue(2,"But a pipeline")
    for i,q in enumerate((.05,b[1]-.2,b[2]-.2)):
        with al(ez(.05+i*.1)): box(90+i*590,200,560,640,None,LINE,3,18)
        panel(i,q)
    for k,q in ((0,.2),(1,cp)):
        x=135+k*245; stack(x+20,365,185,310,6,q); page(x+72,225,80,88,rd+k*.4,'yellow',3,k); frame_(x,345,225,350,dp-.6+k*.2,'gray',4)
    q=ez(ins+.5,.8); 
    for k in (0,1): stack(960-190+k*190+(-1+2*k)*14*q+(4 if k else 0),365,186,310,6,b[1]-.1); frame_(960-215+k*215+(k*8-4),345,212,350,sev+k*.4,'yellow',5)
    line([(960,340),(960,340+360*ez(ins,.7))],TX['yellow'],6,ez(ins)*(1-ez(sev,.3)),True)
    g=ez(b[2]+1,.8)
    for k in (0,1): stack(1410,520-k*155-(14*g if k else 0)+(14*g if not k else 0),280,155,3,b[2]-.1); frame_(1392,(532 if k==0 else 348),316,162,(fi,nx)[k],'yellow',5)
    label(1730,625,'1',fi+.2,'yellow',50); label(1730,440,'2',nx+.2,'yellow',50); pulse([(1550,680),(1550,350)],pp+.2,pp+1.8,TX['yellow'],15)
    for i,(s,q) in enumerate((('data parallelism',dp),('tensor parallelism',tp),('pipeline',pp))): label(370+i*590,800,s,q,('blue','purple','lay')[i],48,w=520)
    pulse([(90,880),(1830,880)],z,z+1.8,TX['yellow'],16)
def s04(b):
    pc,ps,bk,en,bu,mo,z=cue(0,'cut into small'),cue(0,'Each card passes'),cue(1,'go back'),cue(2,'But at times'),cue(2,'called the'),cue(2,'With more'),cue(2,'But what')
    tau=11*al1(ps,4.6)+22*al1(bk-.2,4.2); x0,y0,u=250,330,47.8
    for i in range(8):
        with al(ez(pc+i*.12)): page(x0+i*68,218,56,76,pc+i*.12,'yellow',2,i)
    sched(sim.G,x0,y0,u,76,10,tau,True,ez(en),t=.1)
    for r in range(4): pulse([(x0+24+r*47.8+j*47.8,368+j*86) for j in range(4)],ps+.3+r*1.5,ps+1.7+r*1.5,TX['yellow'],16)
    pulse([(x0,300),(x0+540,300)],pc+1,ps+.2,TX['yellow'],16)
    label(x0+640,275,'forward',ps+.4,'fw',46,'l'); label(1540,275,'back',bk+.3,'bw',46,'l')
    label(110,735,'waiting: the bubble',bu,INK,46,'l')
    for k,(n,f,q) in enumerate((('8 pieces',9/33,bu+.6),('16 pieces',9/57,mo+.3))):
        y=765+k*78; label(430,y+46,n,q,INK,40,'r'); e=ez(q,.7); fbox(450,y,1370*e*(1-f)-4,60,'fw'); fbox(450+1370*e*(1-f),y,1370*e*f,60,'gray')
    pulse([(450,912),(1820,912)],z,z+1.6,TX['yellow'],14)
    pulse([(300,905),(1620,905)],b[0]+1.4,b[0]+3.5,TX['yellow'],12)
def al1(t,d):
    "even movement from 0 to 1. Logged, so that the renderer draws every step"
    x=max(0,min(1,(G_()-t)/d)); kit.G.log.append(round(x,3)); return x
def s05(b):
    fo,un,od,on,fr,bb,z=cue(0,'takes all pieces'),cue(0,'Until then'),cue(1,'As soon as'),cue(1,'takes one piece'),cue(2,'never has'),cue(2,'But the bubble'),cue(2,"Still, it"); x0,y0,u=250,240,47.8
    first=G_()<b[1]-.05; R=sim.G if first else sim.O; tau=16.9*al1(fo-.4,un-fo+1.4) if first else 33*al1(od,b[2]-od-.6)
    label(x0,220,'before',.2,MUT,38,'l') if first else label(x0,220,'better order',b[1],'yellow',40,'l')
    label(1480,220,'forward',.4,'fw',38,'l'); label(1700,220,'back',.6,'bw',38,'l')
    sched(R,x0,y0,u,84,10,tau,False,.0 if first else ez(bb),t=.1 if first else -9)
    n=max(live(R,0,tau*k/60) for k in range(61))
    label(110,725,'card 1 has to remember',.9,INK,46,'l')
    for i in range(8):
        with al(ez(1.1+i*.08)): box(680+i*140,660,122,150,NEU,LINE,3,12)
        if i<n: page(705+i*140,680,72,108,-9,'yellow',4,i)
    frame_(670,646,562,178,fr,'yellow',6); label(680+(4 if not first else 0)*140+20,880,'at most 4',fr+.3,'yellow',46,'l') if not first else label(1100,880,'all 8',un+.2,'red',46,'l')
    pulse([(250,628),(1827,628)],z,z+1.6,TX['yellow'],15)
    if not first: label(110,880,'bubble: as large as before',bb+.5,INK,42,'l',620)
def s06(b):
    tw,so,ha,tx,db,z=cue(0,'two small'),cue(1,'sooner'),cue(1,'only half'),cue(2,'goes through'),cue(2,'send twice'),cue(2,'Which of'); q=ez(tw,1)
    if b[1]-.05<=G_()<b[2]-.05:
        x0,u=250,47.8; e=33*al1(b[1]+.2,3.6)
        sched(sim.O,x0,245,u,56,6,33,False,1,t=b[1]-.2); sched(sim.I,x0,575,u,56,6,e,False,ez(so),t=b[1]-.1)
        label(x0,232,'one group',b[1],INK,38,'l'); label(x0,562,'two groups',b[1]+.2,'yellow',38,'l')
        line([(x0+28.5*u,555),(x0+28.5*u,835)],TX['yellow'],6,ez(so+.2)); label(x0+28.5*u-14,890,'done sooner',cue(1,'done earlier'),'yellow',44,'r'); label(250,890,'half the bubble',ha,INK,44,'l'); arrow((x0+33*u,535),(x0+28.7*u,535),so+.2,TX['yellow'],7)
        return
    late=G_()>=b[2]-.05
    for i in range(4):
        x=120+i*430; card(x,250,370,450,f'card {i+1}',.05+i*.12)
        for k in (0,1):
            y=520-k*(180*(1 if late else q)+(0 if late else (1-q)*165)); 
            if late: bx(x+30,(520,330)[k],310,140,(f'{2*i+1}–{2*i+2}',f'{2*i+9}–{2*i+10}')[k],('fw','fw2')[k],52,None,-9)
            elif G_()>tw: bx(x+30,(520,330)[k],310,140,(f'{2*i+1}–{2*i+2}',f'{2*i+9}–{2*i+10}')[k],('fw','fw2')[k],52,None,tw+.1+i*.2+k*1.1)
        if not late and G_()<=tw: stack(x+30,330,310,330,4,.4+i*.25,'fw')
    label(960,790,'layers on each card',.9,INK,46) if not late else None
    pulse([(120,840),(1780,840)],1.6,3.4,TX['yellow'],15); pulse([(120,840),(1780,840)],tw-2.4,tw-.4,TX['yellow'],15); [pulse([(150,yy),(1750,yy)],cue(0,ww),cue(0,ww)+2,TX['yellow'],15) for yy,ww in ((590,'the first two'),(400,'layers nine'))]
    if late:
        A=[(150,590),(1750,590)]; B_=[(150,400),(1750,400)]
        for Y,q_ in ((590,tx),(400,tx+1.5)):
            for i in range(3): arrow((463+i*430,Y),(577+i*430,Y),q_+i*.4,TX['yellow'],8)
            pulse([(150,Y),(1750,Y)],q_,q_+1.5,TX['yellow'],16)
        path([(1755,590),(1800,590),(1800,735),(100,735),(100,400),(148,400)],tx+1.1,TX['yellow'],5)
        label(430,855,'messages',db-.4,INK,46,'r')
        for k in (0,1): fbox(460+k*420,810,410*ez(db+k*.4,.5),66,'yellow'); label(665+k*420,858,('round 1','round 2')[k],db+.3+k*.4,BG,42,w=380)
        pulse([(460,905),(1290,905)],z,z+1.6,TX['yellow'],14)
def server(x,y,w,h,t,c='gray',name=None,on=0,cc='lay'):
    "a server with eight cards. on = how visible the shared layer is"
    with al(ez(t,.4)): box(x,y,w,h,'#161A21',P[c][1],4,18)
    if name: label(x+w/2,y+h+52,name,t+.2,INK,44)
    cw,chh=(w-50)/4,(h-50)/2
    for i in range(8):
        X,Y=x+30+(i%4)*cw,y+30+(i//4)*chh
        with al(ez(t+.1+i*.05)): box(X,Y,cw-12,chh-12,NEU,GY,3,8)
        fbox(X+10,Y+10,cw-32,chh-32,cc,on)
def s07(b):
    sv,fa,sl,cu,st,pt,ha,cp,z,ru=cue(0,'The cards sit'),cue(0,'Inside a server'),cue(0,'Between servers'),cue(1,'Cutting inside'),cue(1,'So it stays'),cue(1,'like people'),cue(2,'only hands'),cue(2,'And copies'),cue(2,"The pipeline"),cue(2,'So it runs'); W=640
    for d in (2,1):
        for x in (110,1130):
            with al(ez(cp+d*.3)): box(x+d*22,310-d*34,W,350,'#161A21',P['blue'][1],3,18)
    for k,x in enumerate((110,1130)):
        server(x,310,W,350,.05+k*.2,'gray',None,ez(cu+.3+k*.2)); 
        for j in range(4): line([(x+30+j*147.5+67,485),(x+30+min(3,j+1)*147.5+67,485)],TX['yellow'],12,ez(fa+j*.1))
        frame_(x-8,302,W+16,366,st+k*.2,'purple',6)
        for j in range(3): person(x+200+j*120,735,24,pt+j*.12+k*.1,'purple')
        table(x+130,800,380,pt+.2)
    label(430,275,'server 1',sv+.2,INK,44) if G_()<cp-.1 else None; label(1450,275,'server 2',sv+.4,INK,44) if G_()<cp-.1 else None
    label(430,725,'fast',fa+.4,'yellow',48) if G_()<pt-.1 else None
    line([(765,485),(1115,485)],MUT,4,ez(sl)); label(940,455,'slower',sl+.3,MUT,46)
    arrow((765,545),(1115,545),ha,TX['lay'],9); label(940,610,'pipeline',ru,'lay',48); 
    for r in range(3): pulse([(765,545),(1115,545)],ha+r*1.3,ha+1.2+r*1.3,TX['lay'],16)
    arrow((690,770),(1190,770),ha+.3,TX['lay'],6); label(940,265,'copies',cp+.4,'blue',48); pulse([(110,910),(1770,910)],z,z+1.6,TX['yellow'],14)
def s08(b):
    a,o,l,be,sr,z=cue(0,'At one end'),cue(0,'At the other'),cue(0,'in a long'),cue(1,'The best'),cue(1,"That's exactly"),cue(1,"And there are"); V=(107,146,165,162,148); N=(32,16,8,4,2)
    line([(180,740),(1830,740)],MUT,4,ez(.1)); label(110,240,'speed of each card',.3,INK,42,'l'); tt=(a,a+1.2,a+1.6,o-.3,o)
    for i,(v,n) in enumerate(zip(V,N)):
        x=230+i*325; k=ez(tt[i]+.2,.7); h=v*2.6*k; fbox(x,740-h,200,h,'green' if n==8 else 'gray',ez(tt[i])); 
        if n==8: fbox(x,740-h,200,h,'yellow',(1-ez(be))*0)
        label(x+100,800,str(n),.5+i*.2,INK,50)
    label(960,860,'cards that share a layer',1.2,INK,44)
    label(330,905,'short pipeline',a+.8,'lay',38); label(1630,905,'long pipeline',l,'lay',38); arrow((560,893),(1400,893),l+.2,TX['lay'],5)
    frame_(858,275,244,470,be+.1,'yellow',7); label(980,260,'one server',sr,'yellow',50); pulse([(180,740),(1830,740)],z,z+1.8,TX['yellow'],16)
    note('A model with 162 billion parameters. Read off Figure 13 by eye.',x=1190,y=225) if False else label(1790,235,'read off Figure 13 by eye',.4,MUT,30,'r')
def s09(b):
    e,p,c,tg,tl,z=cue(0,'Eight cards'),cue(1,'64 of these'),cue(2,'six copies'),cue(2,'Together'),cue(2,'But they all'),cue(2,"And with")
    q=ez(b[1]-.3,.9); X,Y,W,H=lerp(560,110,q),lerp(250,205,q),lerp(800,330,q),lerp(430,180,q)
    server(X,Y,W,H,.1,'purple',None,ez(e+.1)); 
    if G_()<b[1]-.3: label(960,790,'one server: 8 cards share every layer',e+.5,'purple',50); pulse([(560,720),(1360,720)],e+1.2,e+2.8,TX['lay'],16)
    label(480,275,'8 cards share every layer',b[1]+.4,'purple',44,'l'); label(480,345,'64 servers in a line',p+.3,'lay',44,'l'); label(1080,275,'6 copies',c+.2,'blue',44,'l'); label(1080,345,'3,072 cards',tg+.4,'yellow',52,'l')
    for r in range(6):
        for i in range(64):
            t=p+i*.03 if r==0 else c+r*.25
            if G_()<t: continue
            x,y=110+i*26.8,430+r*76
            with al(ez(t,.3)):
                box(x,y,23,60,'#161A21',P['purple'][1],1.5,4)
                for k in range(8): box(x+4+(k%2)*8.5,y+5+(k//2)*13,6.5,10,P['lay'][1],None,0,1)
    for r in range(6): frame_(103,424+r*76,1729,72,c+.3+r*.25,'blue',3) if r or 1 else None
    pulse([(110,415),(1826,415)],p+2,p+3.6,TX['lay'],15)
    for r in range(6): pulse([(110,460+r*76),(1826,460+r*76)],tl+r*.1,tl+2+r*.1,TX['yellow'],12); 
def s10(b):
    ho,sa,ei,on,pu,fl,be,z=cue(0,'hands its work'),cue(0,'hold the same'),cue(0,'So the same'),cue(1,'each card can'),cue(1,'The next server'),cue(1,'over its own'),cue(2,'At best'),cue(2,'What does'); H=58; Y=lambda i:240+i*H; w=62
    for x,n in ((90,'server 1'),(1230,'server 2')):
        with al(ez(.05)): box(x,222,600,488,'#161A21',P['gray'][1],4,18)
        label(x+300,765,n,.2,INK,44)
    A=ez(sa,.5); one=ez(on,.6); got=ez(ei+1.2,.5)*(1-ez(b[1]-.2,.4)); part=ez(on+1.8,.4); full=ez(fl,1)
    def cells(x,i,f):
        for k in range(8):
            a=f(k)
            if a>.01: fbox(x+k*w,Y(i)+6,w-7,H-14,'yellow' if False else ('fw' if k%2 else 'fw2'),a)
            else: ghostb(x+k*w,Y(i)+6,w-7,H-14)
    for i in range(8):
        label(145,Y(i)+41,str(i+1),.3+i*.1,INK,34) if i in (0,7) else None
        with al(ez(.3+i*.05)):
            cells(185,i,lambda k:A*(1 if k==i else 1-.85*one)); cells(1325,i,lambda k:max(got,part if k==i else full*(k!=i)*1.))
        line([(700,Y(i)+H/2),(1220,Y(i)+H/2)],LINE,3,ez(.4+i*.05))
        for r in range(2):
            t=ei+.1+r*1.6; s=al1(t,1.4)
            if 0<s<1 and G_()<b[1]-.1: [fbox(lerp(700,1220-200,s)+k*25,Y(i)+14,22,H-30,'fw' if k%2 else 'fw2') for k in range(8)]
        s=al1(on+.5,1.4)
        if 0<s<1: fbox(lerp(700,1195,s),Y(i)+14,25,H-30,'fw' if i%2 else 'fw2')
    if G_()<b[1]-.1: label(960,215,'8 × the same',ei+.4,'red',50,w=480)
    else: label(960,215,'one eighth each',on+.3,'green',50,w=480)
    frame_(1312,228,508,476,fl+.2,'yellow',6); label(1530,215,'fast links inside',fl+.4,'yellow',42) if False else None
    label(110,835,'before',b[2],INK,40,'l'); fbox(420,805,133*8*ez(b[2]+.1,.6),42,'gray',ez(b[2])); label(110,890,'with this trick',be+.3,INK,40,'l'); fbox(420,860,148*8*ez(be+.4,.8),42,'green',ez(be+.3)); label(420+148*8+14,896,'+11%',be+1,'green',46,'l')
    pulse([(420,855),(1604,855)],z,z+1.5,TX['yellow'],12)
def ghostb(x,y,w,h): box(x,y,w,h,None,LINE,2,5)
def s11(b):
    t,m,d,o,la,hf,z=cue(0,'Here are'),cue(0,'the more cards'),cue(1,"There's a"),cue(1,'But overall'),cue(2,'With the largest'),cue(2,'about half'),cue(2,'How long'); V=(137,138,142,135,138,140,148,155,163,163); N=('1.7','3.6','7.5','18','39','76','146','310','530','1,008')
    F=lambda v:800-v*1.62; line([(150,800),(1830,800)],MUT,4,ez(.05,.8)); label(150,285-15,'top speed of a card',.4,MUT,42,'l'); line([(150,F(312)),(1830,F(312))],MUT,4,ez(.5),False,[16,12])
    for i,(v,n) in enumerate(zip(V,N)):
        q=t+.3+i*.33; x=175+i*166; hot=i==9; k=ez(q,.6); h=v*1.62*k; fbox(x,800-h,120,h,'green',ez(q)); label(x+60,850,n,q,INK,42,w=160)
    label(960,908,'model size, in billions of parameters',t,INK,38)
    label(235,F(137)-22,'32 cards',m,'yellow',38,w=230); label(1700,F(163)-22,'3,072 cards',m+.4,'yellow',38,w=250)
    frame_(663,F(135)-12,140,135*1.62+16,d,'orange',6,o); curve([(235+i*166,F(v)-70) for i,v in enumerate(V)],TX['green'],o,1.6,8) if False else arrow((420,500),(1500,425),o+.2,TX['green'],9); pulse([(420,535),(1500,460)],o+1.4,o+3,TX['green'],16); pulse([(150,800),(1830,800)],o+3,o+5,TX['green'],16)
    label(960,430,'faster overall',o+.5,'green',46)
    line([(1829,800),(1829,F(163))],TX['yellow'],8,ez(la)); label(1810,F(163)-75,'52%',hf,'yellow',60,'r'); pulse([(1829,800),(1829,F(312))],hf+.4,hf+1.8,TX['yellow'],15); pulse([(150,800),(1830,800)],z,z+1.6,TX['yellow'],15)
def s12(b):
    wo,g,m,c,t,th,tt,z=cue(0,'The authors'),cue(0,'GPT-3 would'),cue(0,'about a month'),cue(0,'on about'),cue(1,'a trillion'),cue(1,'about three'),cue(1,'on three'),cue(1,"There are")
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
    z0,mm,sp,fw,tw,sl,mx,cb,z=cue(0,'Another way'),cue(0,'shares out'),cue(0,"it doesn't split"),cue(0,'On few'),cue(1,'With twice'),cue(1,'ZeRO slows'),cue(1,'Now the mix'),cue(2,'could be'),cue(2,"And the authors")
    k=ez(fw-.4,.8)
    if G_()<fw-.1:
        with al(1-k):
            bx(200,300,680,170,'ZeRO','red',64,None,z0+.2); bx(1040,300,680,170,'the mix','green',64,None,.1)
            label(540,570,'shares out the memory',mm+.2,INK,46); label(1380,570,'splits the model, too',sp+.2,INK,46)
            for i in range(4): solid(260+i*145,640,120,130,'red',ez(mm+.3+i*.12)); solid(1100+i*145,640+0,120,130,'green',ez(sp+.3+i*.12))
            pulse([(1040,500),(1720,500)],.9,2.2,TX['green'],15)
        return
    F=lambda v:780-v*3; line([(150,780),(1770,780)],MUT,4,ez(fw-.2)); label(110,235,'speed of each card',fw,INK,42,'l'); label(1000,235,'ZeRO',fw+.1,'red',48); label(1220,235,'the mix',fw+.2,'green',48)
    for g,(n,a,c_,q) in enumerate((('384 cards',144,153,fw+.3),('768 cards',88,149,tw),('1,536 cards',44,141,mx+.9))):
        x=230+g*530; label(x+175,840,n,q,INK,44)
        for j,(v,cc) in enumerate(((a,'red'),(c_,'green'))):
            qq=(sl if g==1 and j==0 else mx-.1 if g==1 else q+.2+j*.3); h=v*3*ez(qq,.7); fbox(x+j*185,780-h,165,h,cc,ez(qq)); label(x+j*185+82,F(v)-18,str(v),qq+.4,cc,44,w=170)
    w=cue(0,'all three ways'); pulse([(230,890),(580,890)],w-.6,w+1.8,TX['green'],15)
    label(1290,F(149)+10,'+70%',mx+.6,'yellow',54,w=180); frame_(740,F(149)-70,396,149*3+80,mx+.4,'yellow',5)
    bx(1420,205,170,80,'ZeRO','red',42,None,cb); label(1615,262,'+',cb+.1,INK,50); bx(1640,205,190,80,'the mix','green',42,None,cb+.2)
    pulse([(150,890),(1770,890)],z,z+1.6,TX['yellow'],15); note('GPT-3 with 175 billion parameters. Speed in teraFLOPs per second.')
def s14(b):
    e,m,l,s,z=cue(0,'are an estimate'),cue(0,'Only the speed'),cue(1,'very fast links'),cue(1,'With slower'),cue(1,"it wouldn't")
    label(110,250,'three months',.2,INK,46,'l')
    for i in range(84):
        a=ez(.2+i*.012); 
        with al(a): box(110+(i%42)*41,285+(i//42)*62,34,52,None,P['orange'][1],2.5,6)
    label(1826,250,'estimate',e,'orange',48,'r'); fbox(110,285,34,52,'green',ez(m)); label(110,470,'measured: the speed',m+.3,'green',48,'l'); arrow((640,455),(1780,455),m+.8,TX['orange'],6); label(1180,505,'worked out from it',m+1,'orange',42)
    if G_()>b[1]-.2:
        for k,x in enumerate((110,1330)): server(x,560,500,260,b[1]-.1+k*.15,'gray',f'server {k+1}',.9)
        q=ez(s,.6); W=lerp(34,6,q); line([(630,690),(1310,690)],TX['yellow'] if q<.5 else TX['red'],W,ez(l-.3)); label(970,650,'very fast' if q<.5 else 'slower',l if q<.5 else s+.3,'yellow' if q<.5 else 'red',50)
        n=2 if q>.5 else 6
        for r in range(8):
            t=l+r*.55
            if t<s: pulse([(630,690),(1310,690)],t,t+.8,BG,11)
        pulse([(630,690),(1310,690)],s+.5,s+4,TX['red'],15); label(970,775,'cards wait longer',z,'red',42)
def s15(b): short([('inside a server: split each layer','purple',.2),('between servers: a pipeline','lay',cue(0,'build a')),('for the rest: copies','blue',cue(0,'and use copies')),('thousands of cards, one model','yellow',cue(0,"That's how"))])
