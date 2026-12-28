import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('orange','#472A20','#EE7650','#FFAA8E'); color('blue','#1B3147','#4C83AE','#93C1E4'); color('teal','#163A35','#2FA08C','#7FD6C6'); color('purple','#35244D','#8547B5','#C9A2EE'); color('crimson','#451A2E','#D0315F','#FF8FB0')   # as in Figure 1: orange = practice, blue = one solution, teal = many solutions, purple = usual way, crimson = both at once
CH=['1 Introduction','2 The experiment','3 When it works','4 What it does','5 Both at once','7 Discussion']
kit.SEC={0:'#DDE1E8',1:TX['blue'],2:TX['orange'],3:TX['purple'],4:TX['crimson'],5:TX['yellow']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','The usual order'),'s02':(1,'Section 2.1','Copies along the way'),'s03':(1,'Section 2.2','Three paths'),'s04':(1,'Section 2.3','Seeing the steps, or finding them'),'s05':(1,'Section 2.3','One try and 32 tries'),'s06':(2,'Section 3.1','Practice helps very early'),'s07':(2,'Section 3.1','Practice alone is enough'),'s08':(2,'Section 3.2','Many solutions help'),'s09':(2,'Section 3.3','Bigger model, or better reading?'),'s10':(2,'Section 3.3','Reading matters more'),
's11':(3,'Section 4.1','Polishing, or new ways?'),'s12':(3,'Section 4.1','A possible reason'),'s13':(3,'Section 4.2','The rest of its knowledge'),'s14':(4,'Section 5','Take the average'),'s15':(4,'Section 5','Best with many tries'),'s16':(5,'Section 7','Limits'),'s17':(5,'Section 7','In short')}
FIG={'s03':'Drawn from Figure 1','s06':'Figure 2','s07':'Figure 1','s08':'Figures 2 and 3','s10':'Drawn from Figure 4','s11':'Figure 6','s13':'Figure 7','s14':'Drawn from Figure 8','s15':'Figure 1'}
G_=lambda:kit.G.T
def glow(x,y,w,h,t,c='yellow'):
    with al(ez(t)): box(x,y,w,h,None,TX[c],5,14)
def upto(t): return al(1-ez(t-.3,.3))
def mark(cx,cy,v,t,r=38):
    "a right (tick) or wrong (cross) try"
    with al(ez(t,.3)):
        dot(cx,cy,r,P['green' if v else 'red'][1]); w=max(3,r*.2)
        if v: line([(cx-r*.45,cy),(cx-r*.1,cy+r*.36),(cx+r*.5,cy-r*.4)],BG,w)
        else: line([(cx-r*.36,cy-r*.36),(cx+r*.36,cy+r*.36)],BG,w); line([(cx+r*.36,cy-r*.36),(cx-r*.36,cy+r*.36)],BG,w)
def pot(cx,y,t,c='orange'):
    "a cooking pot with steam, y = bottom"
    with al(ez(t,.3)):
        box(cx-85,y-100,170,100,P[c][1],None,0,16); box(cx-105,y-112,210,18,TX[c],None,0,8); box(cx-125,y-84,42,16,TX[c],None,0,7); box(cx+83,y-84,42,16,TX[c],None,0,7)
        for i in range(3): line([(cx-45+i*45+9*math.sin(k*1.2+G_()*2.2+i),y-128-k*9) for k in range(7)],TX['gray'],5)
ORD=(('read','gray'),('study','blue'),('practice','orange'))
def s00(b):
    title_slide(b[0],['RL Excursions during','Pre-Training'],['Re-examining Policy Optimization','for LLM training'],'Rachit Bansal, Clara Mohri, Tian Qin, and others','Harvard University  ·  June 2026',[('Paper','arxiv.org/abs/2606.04272')])
    line([(1250,700),(1800,700)],P['gray'][1],10)
    for i in range(4): dot(1290+i*150,700,15,TX['gray']); line([(1290+i*150,685),(1290+i*150,560-i*50)],P['orange'][1],8,1,True)
    text(1525,770,'reading',38,TX['gray'],1,an='c'); text(1525,340,'practice',38,TX['orange'],1,an='c')
def s01(b):
    C_=[cue(0,'First you'),cue(0,'Then you'),cue(0,'And at the')]; M=[cue(1,'First they'),cue(1,'Then they'),cue(1,'And at the')]
    label(960,235,'learning to cook',.1,'yellow',46)
    for i in range(5): page(180+i*66,290+(i%2)*10,58,130,C_[0]+i*.12,'gray',5,i)
    page(890,280,140,150,C_[1],'blue',6); [line([(760,320+k*40),(772,332+k*40),(792,306+k*40)],TX['blue'],6,ez(C_[1]+.4+k*.3,.2)) for k in range(3)]; pot(1550,430,C_[2])
    for i,(n,c) in enumerate(ORD):
        x=110+i*600; bx(x,470,480,110,n,c,56,None,C_[i]+.3)
        if i: arrow((x-108,525),(x-12,525),C_[i],INK,6)
    for i,(s,t) in enumerate((('a lot of text',M[0]),('worked solutions',M[1]),('with rewards',M[2]))): label(350+i*600,645,s,t+.2,ORD[i][1],46,w=520)
    pulse([(110,605),(1790,605)],C_[2]+1.2,C_[2]+3.6,INK,13); pulse([(110,605),(1790,605)],b[1]-.2,M[0]+.2,TX['yellow'],13); pulse([(110,690),(1790,690)],M[2]+.9,M[2]+2.9,INK,13)
    t=b[2]; path([(1550,690),(1550,790),(350,790),(350,690)],t+.3,TX['yellow'],8); label(950,870,'needed, or a habit?',cue(2,'or is it'),'yellow',52); pulse([(1550,690),(1550,790),(350,790),(350,690)],cue(2,'How could')-.3,cue(2,'How could')+1.4,INK,14)
RX=lambda n:150+n*32
CP=((4,'early'),(10,'early'),(20,'and later'),(28,'and later'),(45,'and later'))
def reading(t,d=1.4,y=600): line([(RX(0),y),(RX(0)+1640*ez(t,d),y)],P['gray'][1],14)
def s02(b):
    r,s,y_,q=cue(0,'While it'),cue(0,'they save'),cue(0,'So they get'),cue(1,"The authors"); st=cue(1,'can stop'); reading(r,3.2)
    person(700,300,44,.2,'blue'); label(790,325,'one small model',.4,'blue',48,'l'); pulse([(RX(0),600),(RX(50),600)],y_-1.2,y_+.4,INK,13); pulse([(RX(4),720),(RX(45),720)],y_+1.2,y_+3.2,INK,13)
    for i,(n,w) in enumerate(CP):
        x=RX(n); tt=s+.2+i*.45; k=60+n*1.3
        with al(ez(tt)): dot(x,600,16,TX['orange'])
        person(x,500-n*.9,k*.42,tt+.1,'blue')
    label(RX(5),700,'younger',y_+.2,'blue',46); label(RX(44),700,'older',y_+.6,'blue',46); label(960,700,'saved copies',s+.4,'orange',46)
    for i,(n,_) in enumerate(CP): arrow((RX(n),745),(RX(n),845),st+i*.12,TX['yellow'],7)
    label(918,825,'?',q,'yellow',64); pulse([(RX(0),600),(RX(50),600)],q-.2,q+1.8,INK,15); note('The model has 1 billion weights and reads 50 billion tokens (words or pieces of words).')
def s03(b):
    person(260,520,60,.1,'blue','a copy'); q=cue(0,"What's the")
    for i,(A,w) in enumerate(((('practice',),'The first is'),(('solutions',),'The second'),(('solutions','practice'),'the third is'))):
        y=260+i*215; t=cue(0,w); path([(400,535),(520,535),(520,y+75),(645,y+75)],t,INK,5)
        for k,s in enumerate(A): tt=t+.4+k*.8; bx(660+k*520,y,400,150,s,'orange' if s=='practice' else 'blue',50,None,tt); k and arrow((1070,y+75),(1170,y+75),tt)
    label(1375,895,'the usual way',cue(0,'the usual')+.1,'purple',46); glow(648,248,424,174,q+.1); glow(648,463,424,174,q+.5); pulse([(520,535),(520,335),(645,335)],q+.6,q+2,TX['yellow'],14)
def s04(b):
    s,l=cue(0,'the model sees'),cue(0,'learns to'); f,h,q=cue(1,'it has to find'),cue(1,'It only hears'),cue(1,'So how do')
    label(960,235,'3 boxes with 4 apples each. 2 are eaten. How many are left?',.1,INK,42); label(480,320,'worked solution',.6,'blue',48); label(1440,320,'practice',b[1]-.2,'orange',48)
    for i,x in enumerate(('3 × 4 = 12','12 − 2 = 10','answer: 10')): bx(130,350+i*145,420,120,x,'blue',48,None,s+i*.4); arrow((565,410+i*145),(635,410+i*145),l+i*.3,TX['blue'],6); page(650,350+i*145,180,120,l+.2+i*.3,'gray',2,i)
    for i in range(2): bx(1140,350+i*145,600,120,'?','gray',60,None,f+i*.4)
    for i in range(4): pulse([(1160+i*150,630-20),(1200+i*140,480),(1100+i*170,360)],f+.8+i*.3,f+2.2+i*.3,TX['orange'],11)
    bx(1140,640,600,120,'answer: 10','orange',50,None,h-.3); mark(1440,835,1,h+.7,46); pulse([(130,870),(830,870)],q,q+2,TX['yellow'],14); pulse([(1140,900),(1740,900)],q+.6,q+2.6,TX['yellow'],14); note('The question is an example.',925)
def row32(x,y,H_,t,every=.04,s=104,cols=16,r=38):
    for i in range(32): mark(x+(i%cols)*s,y+(i//cols)*s,1 if i in H_ else 0,t+i*every,r)
def s05(b):
    f,m,o,w=cue(0,'Is the first'),cue(0,'And out of'),cue(0,'is at least'),cue(0,'The second one'); n,a,q=cue(1,'Say only'),cue(1,"there's almost"),cue(1,'So how does')
    label(110,285,'first try',.1,'orange',50,'l'); mark(400,270,0,f+.4,44)
    label(110,420,'32 tries',m-.1,'purple',50,'l')
    if G_()<b[1]-.05: row32(150,500,(21,),m+.1,.05); glow(150+5*104-48,604-48,96,96,o+.3); label(960,750,'one is right: it can do it',w,'green',50); pulse([(110,690),(1750,690)],w+.8,w+2.8,INK,13)
    else:
        row32(150,500,(5,13,24),-9); 
        for i in (5,13,24): glow(150+(i%16)*104-48,500+(i//16)*104-48,96,96,n+.4+i*.03)
        label(110,760,'one try: right in 10%',n,'orange',50,'l'); label(110,850,'at least one of 32: right in about 97%',a,'green',54,'l',1600); pulse([(110,690),(1750,690)],b[1]+.1,b[1]+1.5,INK,13); pulse([(110,690),(1750,690)],a+1,a+2.8,INK,13); pulse([(110,690),(1750,690)],q+.4,q+2.8,TX['yellow'],14)
        note('The numbers are an example. It assumes that the tries don’t depend on each other.')
def s06(b):
    l,n,p,s,q=cue(0,'very little'),cue(0,'it almost never'),cue(0,'Then it practices'),cue(0,'almost one in'),cue(1,"Now it's")
    reading(.1,.8,340); person(RX(4),270,28,.3,'blue')
    with al(ez(l)): line([(RX(0),340),(RX(4),340)],TX['yellow'],16)
    label(RX(6)+20,290,'4 of 50 billion tokens',l,'yellow',44,'l')
    for k,(nm,v,c,t) in enumerate((('before',2,'gray',n),('after practice',18,'orange',s))):
        x=130+k*900; label(x,470,nm,t-.2 if k==0 else p,c,48,'l'); label(x+720,470,f'{v}%',t+.6,c,56,'r')
        for i in range(50): 
            with al(ez((n if k==0 else p)+i*.012,.2)): box(x+(i%10)*73,500+(i//10)*66,60,53,P['gray'][0],None,0,8)
            if i<v/2:
                with al(ez(t+.1+i*.08)): box(x+(i%10)*73,500+(i//10)*66,60,53,P[c if k else 'yellow'][1],None,0,8)
    pulse([(130,870),(850,870),(1030,870),(1750,870)],q,q+2.2,TX['blue'],15); arrow((870,660),(1010,660),p,TX['orange'],9); pulse([(130,870),(1750,870)],s+1,s+2.8,INK,13); note('School math questions, right on the first try (GSM8K). One square is 2 of 100 questions.')
def s07(b):
    F=chart(260,790,1330,290,'billion tokens read','points gained on the first try',.1,[(str(n),n/47) for n in (4,20,45)],[('0',0),('40',.88)]); k=.022
    e,c,p=cue(0,'for younger'),cue(0,"they're close"),cue(0,'Then practice'); g,nv,q=cue(1,'about as good'),cue(1,'And it never'),cue(1,"But the solutions")
    A=((2,2.5),(4,13.5),(6,17),(10,26),(14,34),(20,40),(28,41),(44.5,40)); B=((2,8),(4,13),(6,16),(10,20),(14,24),(20,24.5),(28,25),(44.5,23))
    series(F,[(n/47,v*k) for n,v in B],'blue',e,1.8); series(F,[(n/47,v*k) for n,v in A],'orange',c-.2,1.8); pulse([F(n/47,v*k) for n,v in A],p+.9,p+2.9,INK,14)
    label(1390,F(0,40*k)[1]+14,'only practice',c+1.2,'orange',46,'l',430); label(1390,F(0,23*k)[1]+14,'only solutions',e+1.2,'blue',46,'l',430)
    with al(ez(c)): x,y=F(4/47,13.3*k); box(x-50,y-50,100,100,None,TX['yellow'],5,50)
    for n,a,z in ((10,20,26),(14,24,34),(20,24.5,40),(28,25,41),(44.5,23,40)):
        with al(ez(p+n*.03)): line([F(n/47,z*k),F(n/47,a*k)],TX['yellow'],5)
    label(1390,F(0,40*k)[1]+80,'≈ the usual way',g,'purple',46,'l',430); bx(1390,700,430,90,'0 solutions seen','orange',44,None,nv+.5)
    pulse([F(n/47,v*k) for n,v in B],q,q+2.4,INK,14); note('Values read off Figure 1. “Solutions” means one worked solution per question.')
def s08(b):
    o,m,s,w=cue(0,'only one solution'),cue(0,'With about 23'),cue(0,'gets much'),cue(0,'With many tries'); h,q=cue(1,'hard to get'),cue(1,'And what')
    label(400,260,'one solution',.1,'blue',48); page(320,300,160,220,o,'blue',5); label(1330,260,'about 23 solutions',m,'teal',48)
    for i in range(23): page(990+(i%8)*86,300+(i//8)*78,70,68,m+.1+i*.05,'teal',3,i)
    label(960,610,'right within many tries, against practice',w-.2,INK,42)
    for x,n,c,H_,t in ((250,'about the same','blue',.0,w+.2),(1180,'better','teal',.9,w+1.0)):
        for j,(cc,hh) in enumerate((('orange',130),(c,130+60*H_))):
            with al(ez(t)): box(x+j*160,820-hh*ez(t,.7),130,hh*ez(t,.7),P[cc][1],None,0,8)
        label(x+145,880,n,t+.4,c,46)
    glow(960,285,740,245,h); label(720,420,'hard to get',h,'yellow',46,w=300); pulse([(250,580),(1700,580)],q,q+2,TX['yellow'],14); pulse([(1000,540),(1690,540)],s,s+1.6,INK,12); pulse([(250,840),(540,840)],w+1.6,w+2.8,INK,12); pulse([(1180,840),(1470,840)],w+2.8,w+4.2,INK,12); note('Orange: practice. The bars are a sketch of Figures 2 and 3.')
def s09(b):
    if G_()<b[1]-.05:
        t,l,q,r=cue(0,'On problems'),cue(0,'helps less'),cue(0,'a bigger'),cue(0,'or better')
        for x,n,c,h,tt in ((130,'school math','gray',250,.1),(620,'math contests','red',90,t+.2)):
            box_t=tt+.4 if x==130 else l; label(x+200,300,n,tt,c,50); line([(x,740),(x+400,740)],MUT,4,ez(tt))
            with al(ez(box_t)): box(x+100,740-h*ez(box_t,.7),200,h*ez(box_t,.7),P['orange'][1],None,0,10)
        label(570,810,'what practice adds',.6,'orange',46)
        with al(ez(q)): box(1330,300,200,200,P['purple'][0],P['purple'][1],5,14)
        label(1560,420,'bigger?',q+.2,'purple',52,'l',270)
        for i in range(3): page(1330+i*70,600,60,130,r+i*.1,'orange',4,i)
        label(1560,680,'read more?',r+.2,'orange',52,'l',280); note('The bar heights are a sketch.')
    else:
        t,u,m,q=cue(1,'One model'),cue(1,'The other'),cue(1,'and a lot'),cue(1,"The authors compare")
        with al(ez(t)): box(260,300,400,400,P['purple'][0],P['purple'][1],5,16); box(360,500,200,200,P['gray'][0],P['gray'][1],4,12)
        label(460,780,'4 × as big',t+.3,'purple',52)
        with al(ez(u)): box(1010,500,200,200,P['gray'][0],P['gray'][1],4,12)
        for i in range(8): page(1290+(i%4)*120,320+(i//4)*190,100,170,u+.6+i*.1,'orange',4,i)
        label(1390,780,'10 billion more tokens',u+.8,'orange',52); 
        label(1390,845,'a lot of math',m,'yellow',46); pulse([(260,880),(1770,880)],q,q+2.2,TX['yellow'],14)
def s10(b):
    T=[.1,cue(0,'The bigger'),cue(0,'After the extra')]; base=[150,260,150]; gain=[70,70,190]; g=[.9,cue(0,"doesn't add"),cue(0,'practice adds much')]; r=cue(0,'So what it'); n1,p1=cue(1,'Something new'),cue(1,'or does it')
    for i,n in enumerate(('small model','4 × as big','more math reading')):
        x=160+i*540; y=790
        with al(ez(T[i])): box(x,y-base[i],420,base[i]*1.0,P['gray'][1],None,0,8); text(x+210,y-base[i]/2+14,'before',42,BG,1,an='c')
        q=ez(g[i],.8)
        with al(ez(g[i])): box(x,y-base[i]-6-gain[i]*q,420,gain[i]*q,P['orange'][1],None,0,8)
        label(x+210,y-base[i]-gain[i]/2+8,'+ practice',g[i]+.5,BG,42); label(x+210,855,n,T[i],INK,44,w=520)
    glow(1200,430,500,450,r,'orange'); pulse([(160,890),(1120,890)],g[1]+.8,T[2]-.2,INK,13); pulse([(1240,415),(1660,415)],g[2]+1.0,r,TX['orange'],13); pulse([(160,890),(1660,890)],r+.8,r+3.2,INK,13); label(960,290,'new things, or polish?',n1,'yellow',54); pulse([(160,325),(1660,325)],n1+.2,n1+2.6,TX['yellow'],14); note('A sketch of Figure 4, for math contest problems. The heights are not exact.')
def s11(b):
    a=[(cue(0,'the first try'),cue(0,'But with 32')),(cue(1,'both scores'),cue(1,'both scores')+.7)]; st=(cue(0,'This model'),b[1]); pr=(cue(0,'Then it'),cue(1,'practices right')); so=(cue(0,'So it only'),cue(1,'So it finds'))
    for r in range(2):
        x0=110+r*890; t0=st[r]
        F=chart(x0+110,740,x0+760,330,'','right answers' if r==0 else '',t0,None,[('0%',0),('50%',.5),('100%',1)]); label(x0+430,265,('solutions first','practice right away')[r],t0+.1,('purple','orange')[r],48,w=760)
        for i,(n,(p,z),c) in enumerate((('first try',((34,49),(4,39))[r],'orange'),('32 tries',((80,75),(46,69))[r],'green'))):
            series(F,[(.12,p/100),(.88,z/100)],c,a[r][i],1.1); label(F(.5,0)[0]+(110 if r and i==0 else 0),F(0,(p+z)/200)[1]+60,n,a[r][i]+.3,c,42,w=400)
        label(F(.14,0)[0],800,'before',pr[r],INK,38); label(F(.82,0)[0],800,'after practice',pr[r]+.3,INK,38,w=320)
        label(x0+430,875,('polishes','finds new ways')[r],so[r],('yellow','green')[r],54)
    q=cue(1,'Why the'); pulse([(300,895),(1700,895)],q,q+2.6,TX['yellow'],14); note('Values read off Figure 6.',925)
def s12(b):
    t,k_,rf,u,e,q=cue(0,'After studying'),cue(0,'already knows'),cue(0,'only refines'),cue(0,'Without them'),cue(0,'it has to explore'),cue(0,'And what')
    label(960,260,'the authors’ idea',.1,'yellow',46)
    for r,(n,c,tt) in enumerate((('solutions first','blue',t),('no solutions','orange',u))):
        y=390+r*280; label(90,y+16,n,tt,c,46,'l',380)
        with al(ez(tt)): dot(520,y,20,INK); dot(1500,y,26,P['green'][1])
        label(1550,y+14,'answer',.6 if r==0 else tt+.2,'green',46,'l',270)
        if r==0: line([(545,y),(1465,y)],P[c][1],10,ez(k_,1.0),True); [pulse([(545,y),(1465,y)],rf+j*.5,rf+1.5+j*.5,INK,13) for j in range(3)]; label(1000,y-45,'one known way',k_+.3,'blue',44)
        else:
            for k,h in enumerate((-110,-45,50,115)):
                P_=[(545+i*46.2,y+h*math.sin(math.pi*i/20)+(14*math.sin(i*1.3+k))) for i in range(21)]; ok=k in(0,2); curve(P_ if ok else P_[:12+k],P[c][1] if ok else P['gray'][1],e-.4+k*.35,1.2,7)
            label(1000,y+190,'tries many ways',e+.3,'orange',44)
    pulse([(90,900),(1800,900)],q,q+2.4,TX['yellow'],14); note('The authors offer this as a hypothesis.')
def s13(b):
    a,t,p,u,g,q=cue(0,'After studying'),cue(0,'fall'),cue(0,'After practice'),cue(0,'they stay'),cue(0,'So both'),cue(0,'Why not'); Z=400
    label(90,250,'change in other subjects',.1,INK,44,'l')
    with al(ez(.2)): line([(300,Z),(1700,Z)],MUT,5); text(280,Z+14,'0',44,INK,1,an='r')
    for x,n,v,c,t0,tt,s in ((480,'after solutions',-6,'blue',a,t,'−4 to −8 points'),(1120,'after practice',.3,'orange',p,u,'almost the same')):
        h=v*45*ez(tt,.9)
        with al(ez(tt)): box(x,Z if v<0 else Z-h,400,max(8,abs(h)),P[c][1],None,0,8)
        label(x+200,345,n,t0,c,50,w=560); label(x+200,(Z+345) if v<0 else Z+80,s,tt+.5,c,52,w=620)
    label(1320,640,'finds new ways',g+.2,'green',48); label(1320,710,'keeps the rest',g+.6,'green',48); label(680,860,'shows good steps',g+1.0,'green',48); pulse([(480,890),(1520,890)],q,q+2.2,TX['crimson'],15); note('Average of six tests without math.')
def s14(b):
    if G_()<b[1]-.05:
        t,u,v=cue(0,'one from practice'),cue(0,'one from solutions'),cue(0,'Then it takes'); bx(130,430,340,180,'model','gray',56,None,.1)
        path([(480,480),(570,480),(570,360),(680,360)],t-.2,TX['orange'],7); bx(695,280,470,160,'practice','orange',54,None,t); path([(480,560),(570,560),(570,680),(680,680)],u-.2,TX['blue'],7); bx(695,600,470,160,'solutions','blue',54,None,u)
        path([(1175,360),(1270,360),(1270,480),(1340,480)],v,TX['orange'],7); path([(1175,680),(1270,680),(1270,560),(1340,560)],v,TX['blue'],7); bx(1355,430,440,180,'average','crimson',60,None,v+.5); path([(1575,620),(1575,840),(300,840),(300,622)],v+1.2,TX['crimson'],7); pulse([(1575,620),(1575,840),(300,840),(300,622)],v+1.8,v+3.6,INK,14)
        label(935,820,'every step',v+1.4,'crimson',42) 
    else:
        t,u,v,q=cue(1,'practice pulls'),cue(1,'pull it down'),cue(1,'Then it moves'),cue(1,"This simple"); X=lambda n:900+n*180; Y=560
        with al(ez(b[1])): line([(X(-3.4),Y),(X(4.8),Y)],MUT,6); [line([(X(n),Y-14),(X(n),Y+14)],MUT,5) for n in range(-3,5)]; dot(X(0),Y,22,INK)
        label(X(0),Y+70,'the number now',b[1]+.2,INK,40,w=360); arrow((X(0),430),(X(4),430),t,TX['orange'],14); label(X(2),395,'practice: +4',t,'orange',50); arrow((X(0),310),(X(-2),310),u,TX['blue'],14); label(X(-1),275,'solutions: −2',u,'blue',50,w=420)
        formula(720,['(',('+4','orange'),'+',('−2','blue'),') ÷ 2 =',('+1','crimson')],v+.2,120,58)
        k=ez(v+.9,.8); 
        with al(ez(v+.6)): dot(X(k),Y,26,TX['crimson'])
        pulse([(X(-3.4),880),(X(4.8),880)],q-.2,q+2.2,TX['yellow'],14); note('The numbers are an example.')
def s15(b):
    F=chart(260,790,1330,290,'billion tokens read','points gained with 32 tries',.1,[(str(n),n/47) for n in (6,20,45)],[('0',0),('15',.465),('30',.93)]); k=.031; t,o,p,q=cue(0,"it beats"),cue(0,'And the other'),cue(1,'On the first'),cue(1,'So how far')
    L=[('both at once','crimson',((6,28),(10,28.5),(20,22),(28,22.7),(44.5,17)),t,17),('only practice','orange',((6,11),(10,19),(14,22),(20,17.4),(28,18.4),(44.5,13.3)),.4,12.2),('only solutions','blue',((6,21.5),(10,21.3),(20,14.7),(28,11.5),(44.5,6.5)),.8,6.8),('usual way','purple',((10,18.3),(20,9.8),(28,11),(44.5,2.8)),1.2,2.2)]
    for n,c,Q,tt,y in L: series(F,[(a/47,v*k) for a,v in Q],c,tt,1.3,lw=10 if c=='crimson' else 6); label(1380,F(0,y*k)[1]+14,n,tt+.6,c,46,'l',450)
    bx(1380,250,440,90,'other subjects: fine','green',42,None,o); bx(1380,365,440,90,'first try: weaker','yellow',42,None,p); C_=[F(a/47,v*k) for a,v in L[0][2]]; pulse(C_,o+1,o+3,INK,14); pulse(C_,q-.3,q+2.2,TX['yellow'],15); note('Values read off Figure 1, with one worked solution per question.')
def s16(b):
    if G_()<b[1]-.05:
        m,o=cue(0,'they read more'),cue(0,"It's still open")
        with al(ez(.2)): dot(300,440,40,P['purple'][1])
        label(300,570,'these models',.3,'purple',48); 
        for i in range(25):
            with al(ez(m+i*.03)): page(620+(i%5)*76,300+(i//5)*56+0,66,48,-9,'orange' if i%5==2 else 'gray',2,i)
        label(805,640,'20% math',m+.6,'orange',50)
        with al(ez(o)): box(1240,280,500,300,None,P['purple'][1],5,24,[16,12])
        label(1490,455,'?',o+.2,'yellow',110); label(1490,640,'the largest models',o,INK,50); arrow((1060,430),(1220,430),o,TX['yellow'],8); pulse([(300,740),(1740,740)],o+.8,o+3,TX['yellow'],14)
    else:
        f,n=cue(1,'fragile'),cue(1,'practice sometimes'); reading(-1,1,600)
        for i,(c,_) in enumerate(CP): person(RX(c),500-c*.9,(60+c*1.3)*.42,-1,'blue'); dot(RX(c),600,16,TX['orange'])
        glow(RX(4)-60,430,RX(10)-RX(4)+120,200,f); 
        for j,(v,x) in enumerate(((1,RX(4)-20),(0,RX(4)+70),(1,RX(4)+160),(0,RX(4)+250))): mark(x,710,v,n+j*.25,36)
        label(RX(7),830,'practice: works, or not',n+.4,'yellow',46,w=640); pulse([(RX(0),600),(RX(50),600)],n+1.4,n+3.4,INK,14)
def s17(b):
    e,r,n,k=cue(0,'much earlier'),cue(0,'A lot depends'),cue(1,'practice can find'),cue(1,'and the other'); reading(.1,1.2,470); [person(RX(c),390-c*.9,(60+c*1.3)*.42,.2+i*.1,'blue') for i,(c,_) in enumerate(CP)]
    for i,(c,_) in enumerate(CP): arrow((RX(c),560),(RX(c),486),e-.6+i*.15,TX['orange'],9)
    label(RX(4)+60,620,'practice can start here',e,'orange',50,'l'); pulse([(RX(0),470),(RX(50),470)],r,r+2.6,INK,15)
    for i,(s,c,t) in enumerate((('what it has read counts','gray',r),('without solutions: new ways','green',n),('the rest stays','blue',k))): bx(110+i*580,690,540,120,s,c,42,None,t)
    label(960,890,'arxiv.org/abs/2606.04272',k+.5,TEAL,40)
