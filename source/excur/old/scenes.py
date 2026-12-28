import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('orange','#472A20','#EE7650','#FFAA8E'); color('blue','#1B3147','#4C83AE','#93C1E4'); color('teal','#163A35','#2FA08C','#7FD6C6'); color('purple','#35244D','#8547B5','#C9A2EE'); color('crimson','#451A2E','#D0315F','#FF8FB0')   # as in Figure 1: orange = practice, blue = one solution, teal = many solutions, purple = usual way, crimson = both at once
CH=['1 Introduction','2 The experiment','3 When it works','4 What it does','5 Both at once','7 Discussion']
kit.SEC={0:'#DDE1E8',1:TX['blue'],2:TX['orange'],3:TX['purple'],4:TX['crimson'],5:TX['yellow']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','The usual order'),'s02':(1,'Section 2.1','Copies along the way'),'s03':(1,'Section 2.2','Three paths'),'s04':(1,'Section 2.3','Seeing the steps, or finding them'),'s05':(1,'Section 2.3','One try and 32 tries'),'s06':(2,'Section 3.1','Practice helps very early'),'s07':(2,'Section 3.1','Practice alone is enough'),'s08':(2,'Section 3.2','Many solutions help'),'s09':(2,'Section 3.3','Bigger model, or better reading?'),'s10':(2,'Section 3.3','Reading matters more'),
's11':(3,'Section 4.1','Polishing, or new ways?'),'s12':(3,'Section 4.1','A possible reason'),'s13':(3,'Section 4.2','The rest of its knowledge'),'s14':(4,'Section 5','Take the average'),'s15':(4,'Section 5','Best with many tries'),'s16':(5,'Section 7','Limits'),'s17':(5,'Section 7','In short')}
FIG={'s03':'Figure 1','s06':'Figure 2','s07':'Figure 1','s08':'Figure 3','s10':'Figure 4','s11':'Figure 6','s13':'Figures 1 and 7','s14':'Figure 8','s15':'Figure 1'}
G_=lambda:kit.G.T
def s00(b):
    title_slide(b[0],['RL Excursions during','Pre-Training'],['Re-examining Policy Optimization','for LLM training'],'Rachit Bansal, Clara Mohri, Tian Qin, and others','Harvard University  ·  June 2026',[('Paper','arxiv.org/abs/2606.04272')])
    line([(1250,700),(1800,700)],P['gray'][1],10)
    for i in range(4): dot(1290+i*150,700,15,TX['gray']); line([(1290+i*150,685),(1290+i*150,560-i*50)],P['orange'][1],8,1,True)
    text(1525,770,'reading',38,TX['gray'],1,an='c'); text(1525,340,'practice',38,TX['orange'],1,an='c')
def s01(b):
    T=[cue(0,'First, the'),cue(0,'Then it'),cue(0,'it practices')]; label(960,250,'the usual order',.1,'gray',44)
    for i,(n,s,c) in enumerate((('read','a huge amount of text','gray'),('study','worked solutions','blue'),('practice','with rewards (RL)','orange'))): bx(110+i*600,340,480,210,n,c,58,s,T[i]); i and arrow((600+(i-1)*600,445),(700+(i-1)*600,445),T[i])
    t=b[1]; path([(1550,570),(1550,700),(350,700),(350,570)],t+.4,TX['yellow'],8); label(950,780,'could it come earlier?',t+.8,'yellow',50)
def s02(b):
    t=cue(0,'It reads'); u=cue(1,'they save'); line([(130,600),(130+1650*ez(t,1.4),600)],P['gray'][1],14); label(960,860,'50 billion tokens of reading',t+.6,'gray',42)
    for i,(n,w) in enumerate(((4,'after 4 billion'),(10,'after 10'),(20,'after 20'),(28,'and so on'),(45,'and so on'))):
        x=130+n*33; tt=cue(1,w)+(.4 if i==4 else 0); s=70+n*1.2
        with al(ez(tt)): dot(x,600,16,TX['orange'])
        person(x,490-n*1.2-s*.3,s*.42,tt+.1,'blue'); label(x,670,str(n),tt+.1,sz=42)
    label(960,730,'billion tokens',u,'gray',34); label(330,260,'one billion weights',cue(0,'one billion')-.2,'blue',42,w=600)
    label(1640,260,'saved copies',u,'orange',42)
def s03(b):
    bx(110,460,330,180,'saved copy','gray',48,None,.1)
    for i,(A,w) in enumerate(((('practice',),'The first is'),(('solutions',),'The second'),(('solutions','practice'),'the third is'))):
        y=270+i*210; t=cue(0,w); path([(450,550),(550,550),(550,y+75),(645,y+75)],t,INK,5)
        for k,s in enumerate(A): tt=t+.4+k*.8; bx(660+k*520,y,400,150,s,'orange' if s=='practice' else 'blue',48,None,tt); k and arrow((1070,y+75),(1170,y+75),tt)
        label((1100,1100,1625)[i],y+90,('only practice','only solutions','usual way')[i],t+.7,('orange','blue','purple')[i],38,'l',240)
def s04(b):
    label(960,250,'3 boxes with 4 apples each. 2 are eaten. How many are left?',.1,sz=40)
    t=cue(0,'the model sees'); label(480,340,'worked solution',.6,'blue',46)
    for i,s in enumerate(('3 × 4 = 12','12 − 2 = 10','answer: 10')): bx(180,370+i*150,600,125,s,'blue',50,None,t+i*.4)
    u=b[1]; label(1440,340,'rewards',u,'orange',46)
    for i in range(2): bx(1140,370+i*150,600,125,'?','gray',56,None,u+.3+i*.3)
    v=cue(1,'It only'); bx(1140,670,600,125,'answer: 10','orange',50,None,v-.4); label(1440,860,'right: 1 point',v+.4,'green',46); label(480,860,'copy every step',cue(0,'learns to'),'blue',42); note('The question is an example.',925)
def s05(b):
    if G_()<b[1]-.05:
        t,u=.1,cue(0,'And how often'); label(110,300,'first try',t,'orange',46,'l'); 
        with al(ez(t)): box(110,330,90,90,P['green'][0],P['green'][1],5,10); text(155,394,'1',50,INK,1,an='c')
        label(240,392,'is this one right?',t+.4,sz=44,an='l'); label(110,540,'32 tries',u,'purple',46,'l')
        for i in range(32):
            on=i==21
            with al(ez(u+i*.03)): box(110+(i%16)*104,570+(i//16)*110,90,90,P['green' if on else 'gray'][0],P['green' if on else 'gray'][1],5 if on else 2,10)
        label(960,860,'is at least one right?',u+.8,sz=44)
    else:
        t=cue(1,'Say each'); u=cue(1,'Then the'); label(960,280,'each try: right 1 time in 10',t,'orange',48)
        formula(340,[('wrong: 0.9','red'),'×',('0.9','red'),'×',('0.9','red'),'× … 32 times =',('0.03','red')],u-.3,120,46); label(960,560,'all 32 wrong: about 3%',u+.6,'red',46); v=cue(1,'about 97'); label(960,680,'at least one right: about 97%',v,'green',60); note('The numbers are an example. It assumes that the tries don’t depend on each other.')
def s06(b):
    label(90,250,'school math, right on the first try',.1,'gray',38,'l'); hbars([('before',2,'gray',cue(0,'about 2%'),'about 2%'),('after practice',18,'orange',cue(0,'about 18'),'about 18%')],y=310,x=460,W=1050,h=140,gap=200)
    t=cue(1,'has read'); label(90,770,'read so far',b[1],'gray',38,'l')
    with al(ez(b[1])): box(460,725,1050,70,P['gray'][0],P['gray'][1],2,8); box(460,725,1050*4/50,70,P['yellow'][1],None,0,8)
    label(985,775,'4 of 50 billion tokens',t-.4,sz=40); note('Test: GSM8K.')
def s07(b):
    F=chart(260,790,1330,290,'billion tokens read','points gained on the first try',.1,[(str(n),n/47) for n in (4,10,20,28,45)],[('0',0),('20',.44),('40',.88)]); k=.022
    series(F,[(n/47,v*k) for n,v in ((2,8),(4,13),(6,16),(10,20),(14,24),(20,24.5),(28,25),(44.5,23))],'blue',cue(0,'how much')+.2,1.6); series(F,[(n/47,v*k) for n,v in ((2,2.5),(4,13.5),(6,17),(10,26),(14,34),(20,40),(28,41),(44.5,40))],'orange',cue(0,'for younger'),1.8)
    label(1400,F(0,40*k)[1]+14,'only practice',cue(0,'practice alone'),'orange',46,'l',420); label(1400,F(0,23*k)[1]+14,'only solutions',cue(0,'practice alone')-.6,'blue',46,'l',420); label(1610,680,'about as good as',b[1]+.2,'purple',40,w=440); label(1610,735,'the usual way',b[1]+.4,'purple',40,w=440)
    t=cue(0,'After about 10')
    with al(ez(t)): line([F(10/47,0),F(10/47,.93)],TX['yellow'],4,1,False,[12,9])
    note('Values read off Figure 1. “Solutions” means one worked solution per question.')
def s08(b):
    t=.1; u=cue(0,'about 23'); label(480,260,'one solution',t,'blue',46); page(390,300,180,240,t+.1,'blue',5)
    label(1380,260,'about 23 solutions',u,'teal',46)
    for i in range(23): page(1040+(i%8)*86,300+(i//8)*86,70,76,u+i*.04,'teal',3,i)
    v=cue(0,'With many tries'); label(480,640,'with many tries:',v-.2,'gray',40); label(480,705,'about like practice',v,'blue',46); label(1380,640,'with many tries:',v,'gray',40); label(1380,705,'better than practice',v+.3,'teal',50); label(960,850,'but hard to get',cue(1,'hard to get'),'yellow',52)
def s09(b):
    if G_()<b[1]-.05:
        t=cue(0,'from math'); bx(160,300,700,170,'school math','gray',52,'practice helps a lot',.2); bx(1060,300,700,170,'math contests','red',52,'practice helps less',t); label(960,700,'a bigger model, or better reading?',cue(0,'a bigger'),'yellow',56)
    else:
        t,u=cue(1,'One model'),cue(1,'The other')
        with al(ez(t)): box(260,330,400,400,P['purple'][0],P['purple'][1],5,16); box(360,530,200,200,P['gray'][0],P['gray'][1],4,12)
        label(460,800,'4 × as big',t+.3,'purple',50); label(460,855,'same reading',t+.5,'gray',38)
        with al(ez(u)): box(1010,530,200,200,P['gray'][0],P['gray'][1],4,12)
        for i in range(8): page(1290+(i%4)*120,350+(i//4)*190,100,150,u+.4+i*.1,'orange',4,i)
        label(1390,800,'10 billion more tokens',u+.8,'orange',50); label(1390,855,'with a lot of math',cue(1,'with a lot'),'gray',38)
def s10(b):
    T=[.3,cue(0,'The bigger'),cue(0,'With the extra')]; base=[150,260,150]; gain=[70,70,190]; g=[.9,cue(0,"doesn't add"),cue(0,'practice adds')]
    for i,n in enumerate(('small model','4 × as big','more math reading')):
        x=220+i*540; y=790
        with al(ez(T[i])): box(x,y-base[i],380,base[i],P['gray'][1],None,0,8); text(x+190,y-base[i]/2+14,'before',38,BG,1,an='c')
        q=ez(g[i],.8)
        with al(ez(g[i])): box(x,y-base[i]-6-gain[i]*q,380,gain[i]*q,P['orange'][1],None,0,8)
        if gain[i]>100 or 1: label(x+190,y-base[i]-gain[i]/2+8,'+ practice',g[i]+.5,BG,38)
        label(x+190,850,n,T[i],sz=44)
    note('A sketch of Figure 4, for math contest problems. The heights are not exact.')
def s11(b):
    if G_()<b[1]-.05:
        bx(260,380,600,220,'polish','yellow',60,'the same, but more reliable',.1); bx(1060,380,600,220,'something new','green',60,'problems it couldn’t solve',cue(0,'something')); label(960,510,'?',cue(0,'or does'),sz=90); return
    k=G_()>b[2]-.05
    for r in range(2):
        x0=150+r*880; t0=b[1] if r==0 else b[2]
        F=chart(x0+110,760,x0+720,330,'','right answers',t0,None,None); label(x0+400,270,('solutions first','practice right away')[r],t0+.1,('purple','orange')[r],44,w=760)
        D=((('first try',(.18,.42),'gray'),('32 tries',(.86,.80),'green')),(('first try',(.10,.38),'gray'),('32 tries',(.52,.80),'green')))[r]
        for i,(n,(a,z),c) in enumerate(D):
            t=(cue(1,'the first try'),cue(1,'But the score'))[i] if r==0 else (cue(2,'both')+i*.4); series(F,[(.12,a),(.88,z)],c,t,1.0); label(x0+400,F(.5,(a+z)/2)[1]-34,n,t+.3,c if c!='gray' else INK,38,w=400)
        label(F(.12,0)[0],810,'before',t0+.2,'gray',34); label(F(.88,0)[0],810,'after practice',t0+.3,'gray',34,w=320)
        label(x0+400,880,('polishes','finds new ways')[r],(cue(1,'So it only') if r==0 else cue(2,'So it finds')),('yellow','green')[r],50)
    note('Sketches of Figure 6.',925)
def s12(b):
    t=cue(0,'After studying'); u=cue(0,'Without them')
    for r,(n,c,tt) in enumerate((('solutions first','blue',t),('no solutions','orange',u))):
        y=350+r*290; label(90,y+12,n,tt,c,44,'l',360); 
        with al(ez(tt)): dot(520,y,20,INK); dot(1500,y,24,P['green'][1])
        label(1550,y+14,'answer',tt+.2,'green',42,'l',240)
        if r==0: line([(545,y),(1470,y)],P[c][1],10,ez(tt+.5,1.0),True); label(1000,y-40,'the known way, refined',cue(0,'only refines'),'blue',40)
        else:
            for k,h in enumerate((-110,-45,50,115)):
                P_=[(545+i*46.2,y+h*math.sin(math.pi*i/20)+(14*math.sin(i*1.3+k))) for i in range(21)]; ok=k in(0,2); curve(P_ if ok else P_[:12+k],P[c][1] if ok else P['gray'][1],tt+.5+k*.3,1.0,7)
            label(1000,y+190,'try different ways',cue(0,'it has to explore'),'orange',40)
    note('The authors offer this as a hypothesis.')
def s13(b):
    t=cue(0,'fall by'); u=cue(0,'they stay'); label(90,260,'change in other subjects',.1,'gray',40,'l'); Z=420; 
    with al(ez(.2)): line([(300,Z),(1700,Z)],LINE,5); text(280,Z+14,'0',42,MUT,1,an='r')
    for x,n,v,c,tt,s in ((480,'after solutions',-6,'blue',t,'−4 to −8 points'),(1120,'after practice',.3,'orange',u,'almost the same')):
        h=v*55*ez(tt,.8)
        with al(ez(tt)): box(x,Z if v<0 else Z-h,400,max(8,abs(h)),P[c][1],None,0,8)
        label(x+200,365,n,cue(0,'After studying') if v<0 else cue(0,'After practice'),c,46,w=560); label(x+200,(Z+430) if v<0 else Z+110,s,tt+.4,c,48,w=620)
    note('Average of six tests without math.')
def s14(b):
    if G_()<b[1]-.05:
        bx(130,430,340,180,'model','gray',52,None,.1); t,u,v=cue(0,'one from practice'),cue(0,'one from solutions'),cue(0,'Then it takes')-.9
        path([(480,480),(570,480),(570,360),(680,360)],t,TX['orange'],7); bx(695,280,470,160,'change 1','orange',50,'from practice',t+.2); path([(480,560),(570,560),(570,680),(680,680)],u,TX['blue'],7); bx(695,600,470,160,'change 2','blue',50,'from solutions',u+.2)
        path([(1175,360),(1270,360),(1270,480),(1340,480)],v,TX['orange'],7); path([(1175,680),(1270,680),(1270,560),(1340,560)],v,TX['blue'],7); bx(1355,430,440,180,'average','crimson',56,None,v+.4)
    else:
        X=lambda n:960+n*170; line([(X(-3),520),(X(4.6),520)],LINE,6)
        for n in range(-3,5): text(X(n),580,f'{n:+d}'.replace('-','−') if n else '0',38,MUT,1,an='c'); line([(X(n),508),(X(n),532)],LINE,4)
        t,u,v=cue(1,'up by 4'),cue(1,'down by 2'),cue(1,'up by 1'); arrow((X(0),440),(X(4),440),t,TX['orange'],13); label(X(2),405,'practice',t,'orange',44); arrow((X(0),360),(X(-2),360),u,TX['blue'],13); label(X(-1),325,'solutions',u,'blue',44)
        formula(660,['(',('+4','orange'),'+',('−2','blue'),') ÷ 2 =',('+1','crimson')],v-.5,120,58); 
        with al(ez(v)): dot(X(1),520,22,TX['crimson'])
        note('The numbers are an example.')
def s15(b):
    F=chart(260,790,1330,290,'billion tokens read','points gained with 32 tries',.1,[(str(n),n/47) for n in (6,10,20,28,45)],[('0',0),('10',.31),('20',.62),('30',.93)]); k=.031; t=cue(0,'this gives')
    L=[('both at once','crimson',((6,28),(10,28.5),(20,22),(28,22.7),(44.5,17)),t,17),('only practice','orange',((6,11),(10,19),(14,22),(20,17.4),(28,18.4),(44.5,13.3)),.5,12.2),('only solutions','blue',((6,21.5),(10,21.3),(20,14.7),(28,11.5),(44.5,6.5)),.9,6.8),('usual way','purple',((10,18.3),(20,9.8),(28,11),(44.5,2.8)),1.3,2.2)]
    for n,c,Q,tt,y in L: series(F,[(a/47,v*k) for a,v in Q],c,tt,1.3,lw=10 if c=='crimson' else 6); label(1380,F(0,y*k)[1]+14,n,tt+.6,c,44,'l',440)
    label(1580,285,'other subjects',cue(0,'And the other'),'green',38,w=460); label(1580,335,'don’t suffer',cue(0,'And the other')+.2,'green',38,w=460); label(1580,415,'first try is weaker',cue(0,'on the first try'),'yellow',38,w=460); note('Values read off Figure 1.')
def s16(b): limits([('Small models','1 and 4 billion weights. Nobody knows yet if it holds for the largest ones.',.1,'yellow'),('More math than usual','Their reading mix has about 20% math.',cue(0,'they read more'),'orange'),('Very early copies are fragile','Between 4 and 10 billion tokens, some runs didn’t improve.',cue(1,'And very'),'red')])
def s17(b):
    for i,(s,c,t) in enumerate((('practice can start much earlier','orange',.3),('what the model has read matters most','yellow',cue(0,'It depends')),('without solutions first: new ways','green',cue(1,'it can teach')),('the rest of the knowledge stays','blue',cue(1,'and the rest')))): bx(260,235+i*155,1400,125,s,c,48,None,t)
    label(960,895,'arxiv.org/abs/2606.04272',cue(1,'stays'),TEAL,38)
