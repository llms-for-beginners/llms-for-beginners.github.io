import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('blue','#143346','#3F8FCB','#8FC6EE'); color('red','#431F20','#D8504E','#FF9A94'); color('orange','#46301A','#EE8A35','#FFB877'); color('green','#17361F','#55A95B','#93D898')   # as in the paper: blue = base, red = looped, orange = looped + experts, green = experts
CH=['1 Introduction','2 The models','4 Experiments','5 Results','6 Why it works','8 Conclusion']
kit.SEC={0:'#DDE1E8',1:TX['orange'],2:TX['purple'],3:TX['blue'],4:TX['green'],5:TX['yellow']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Same work, half the layers'),'s02':(0,'Section 1','The weak spot'),'s03':(1,'Section 2','Eight experts, two at work'),'s04':(1,'Section 2','Four models'),'s05':(1,'Section 2.1','The loop in code'),'s06':(2,'Section 3.2','A fair count'),'s07':(2,'Section 4.1','Finding the best size'),
's08':(3,'Section 5.1','Experts fix the loop'),'s09':(4,'Section 6.1','Same layer, new job'),'s10':(4,'Section 6.1','How often do experts change?'),'s11':(4,'Early exit','Stopping early'),'s12':(4,'Early exit','How sure is it?'),'s13':(4,'Section 6.2','Why stopping works here'),'s14':(4,'Section 6.2','Close after one loop'),'s15':(4,'Section 6.3','Skipping some work'),'s16':(3,'Section 5.2','Question tests'),'s17':(5,'Section 8','Limits'),'s18':(5,'Section 8','In short')}
FIG={'s01':'Drawn from Figure 1','s03':'Section 2.2, Figure 1','s04':'Table 1','s06':'Table 3','s07':'Drawn from Figure 3','s08':'Drawn from Figures 1, 10','s10':'Figure 5','s11':'Section 4.2, drawn from Figure 4','s12':'From Section 4.2','s14':'Figure 6','s15':'Also Section 5.3, Figures 4 and 7','s16':'Table 4'}
def run(P_,t,n=2,d=2.2,gap=.5,c=INK,r_=14):
    for k in range(n): pulse(P_,t+k*(d+gap),t+k*(d+gap)+d,c,r_)
def experts(x,y,w,h,on,t,c='orange',n=8,gap=14,lab=True,off='gray',every=.05,num=True):
    ew=(w-gap*(n-1))/n; X=[]
    for i in range(n):
        k=c if i+1 in on else off
        with al(ez(t+i*every)):
            box(x+i*(ew+gap),y,ew,h,P[k][1] if i+1 in on and not num else P[k][0],P[k][1],5 if i+1 in on else 2,10)
            if num and i+1 in on: text(x+i*(ew+gap)+ew/2,y+h/2+15,str(i+1),46,INK if i+1 in on else MUT,1,an='c')
        X.append(x+i*(ew+gap)+ew/2)
    return X
def s00(b):
    title_slide(b[0],['Sparse Layers'],['Sparse Layers are Critical to Scaling','Looped Language Models'],'Ryan Lee, Jacob Biloki, Edward J. Hu, Jonathan May','USC Information Sciences Institute, Netflix  ·  May 2026',[('Paper','arxiv.org/abs/2605.09165'),('Code','github.com/ml-ryanlee/looped-moe-scaling')])
    for i in range(5): box(1420,620-i*78,320,62,P['orange'][0],P['orange'][1],4,8)
    line([(1410,339),(1350,339),(1350,651),(1408,651)],P['red'][1],8,1,True); text(1335,508,'×2',60,TX['red'],1,an='r')
def s01(b):
    label(490,245,'normal model',.1,'blue',48); stack(330,860,320,16,.2,28,8,c='blue',every=.08); label(290,570,'16 layers',1.2,'blue',46,'r',250); run([(490,850),(490,290)],2,2,2.4)
    t=cue(0,'A looped'); label(1180,245,'looped model',t,'red',48); stack(1020,860,320,8,t+.2,28,8,c='red',every=.1); label(1375,730,'8 layers',t+1,'red',46,'l',300); w=cue(0,'runs them'); loopback(1020,590,846,w,'red','×2',60,60)
    run([(1180,850),(1180,585),(960,585),(960,846),(1180,846),(1180,570)],w+.5,1,2.8)
    run([(490,850),(490,290)],cue(0,"That's the same")+.2,1,2.4); run([(1000,520),(1360,520)],cue(0,'only half the layers to')+.8,2,1.8); u=cue(0,"That's the same"); label(1180,400,'same work',u,'green',48); label(1180,470,'half to store',cue(0,'only half the layers to'),'green',48,w=600)
    label(1610,470,'usually worse',cue(1,'worse')-.3,'yellow',54,w=440); run([(1420,560),(1800,560)],cue(1,"The authors")-.6,1,2.2)
G_=lambda:kit.G.T
def s02(b):
    bx(150,250,560,150,'looking around','gray',48,None,cue(0,'One looks')); bx(150,470,560,220,'the big block','red',54,None,cue(0,'The other is')); label(430,770,'one layer',.1,'gray',46)
    with al(ez(.1)): box(120,220,620,490,None,LINE,3,18)
    run([(200,425),(660,425)],1.0,1,1.8); w=cue(0,'works on'); run([(200,715),(660,715)],w,1,1.6)
    if G_()>b[1]:
        t=cue(1,'the big'); 
        with al(ez(t)): box(136,456,588,248,None,TX['yellow'],7,16)
        u=cue(1,'It treats'); v=cue(1,'And in'); z=cue(1,'does the same')
        for i,w_ in enumerate(('cat','blue')):
            y=340+i*190; bx(870,y,200,110,w_,'gray',48,None,u+i*.4); arrow((1080,y+55),(1170,y+55),u+.4+i*.4); bx(1180,y,260,110,'block','red',48,None,u+.6+i*.4)
            arrow((1450,y+55),(1540,y+55),v+.2+i*.4); bx(1550,y,260,110,'block','red',48,None,v+.4+i*.4)
        label(1310,290,'loop 1',u+.6,'red',46); label(1680,290,'loop 2',v+.3,'red',46); label(1340,770,'the same thing again',z,'yellow',52,w=900)
        for i in range(2): run([(1000,480+i*190),(1790,480+i*190)],cue(1,'How could')-.6+i*.3,1,2.4)
def s03(b):
    if G_()<b[1]-.05:
        bx(130,290,320,180,'big block','red',50,None,.1); t=cue(0,'there are'); arrow((465,380),(580,380),t-.2); p=cue(0,'picks two'); on=(2,5) if G_()>p+.8 else (); X=experts(600,290,1210,180,on,t,every=.22,num=False); label(1205,255,'8 small experts',t+.4,'orange',48)
        u=cue(0,'A router'); bx(1055,650,300,120,'router','purple',52,None,u); bx(1080,830,250,86,'word','gray',46,None,u+.5); arrow((1205,826),(1205,776),u+.8)
        for i in (1,4): arrow((1205,642),(X[i],480),p,P['orange'][1],8)
        o=cue(0,'The other six'); label(560,720,'the other six rest',o,'gray',48); run([(610,510),(1800,510)],o+.4,1,2.2)
    else:
        for r_,(w,on) in enumerate((('cat',(2,5)),('of',(1,3)),('blue',(5,8)))):
            t=[b[1],b[1]+.7,cue(1,'So different')-.3][r_]; y=260+r_*190; bx(110,y,280,120,w,'gray',50,None,t); arrow((405,y+60),(560,y+60),t+.3,P['purple'][1]); experts(590,y,1200,120,on if G_()>t+.7 else (),t+.4,num=False,every=.02)
        z=cue(1,'different treatment'); label(960,880,'different words, different experts',z-.4,'orange',50,w=1300)
        for k in range(3): run([(420,350+k*190),(1790,350+k*190)],cue(1,"But it could")-.2+k*.3,1,2)
def s04(b):
    n,l,k,x_=cue(0,'Two are'),cue(0,'and two are'),cue(0,'the big block'),cue(0,'the other has'); a=b[1]; h=cue(1,'half as many')
    label(750,250,'normal',n,sz=50); label(1400,250,'looped',l,'red',50); label(400,420,'big block',k,sz=48,an='r',w=330); label(400,680,'experts',x_,sz=48,an='r',w=330)
    for i,(x,y,s,c,t) in enumerate(((460,300,'normal','blue',.1),(1110,300,'looped','red',.6),(460,560,'experts','green',1.1),(1110,560,'looped + experts','orange',1.6))): bx(x,y,580,200,s,c,58,None,t)
    if G_()>a:
        for i in range(4):
            x=460+(i%2)*650; y=300+(i//2)*260; m=16 if i%2==0 else 8; c=('blue','red','green','orange')[i]
            for j in range(16):
                t=a+.3+j*.1 if j<m else cue(1,'run them')+(j-8)*.1
                with al(ez(t,.2)): box(x+40+j*32,y+150,24,28,P[c][1],None,0,4)
    label(1075,880,'16 layer runs for each word',cue(1,'the same number'),'yellow',50,w=1100); run([(1110,790),(1690,790)],h+1.2,1,2.4); run([(460,910),(1690,910)],cue(1,'What does')-.2,1,2.2)
    note('Names in the paper: Base, Looped, MoE and Looped-MoE.',935)
def s05(b):
    c1,c2,c3=cue(0,'This line'),cue(0,'And this one'),cue(1,'The result'); cf('models.py',90,215,1740,[(327,328)],[((327,),c1,c2),((328,),c2,99)],sz=30)
    y=560
    bx(200,y+60,240,130,'words x','gray',50,None,.3); arrow((455,y+125),(590,y+125),c2); bx(605,y,560,250,'whole stack','orange',56,None,c2+.3)
    path([(1175,y+125),(1330,y+125),(1330,y-60),(885,y-60),(885,y-10)],c3,P['red'][1],10); label(1360,y+50,'back into x',c3+.4,'red',52,'l',440)
    G2=[(320,y+215),(500,y+125),(1175,y+125),(1330,y+125),(1330,y-60),(885,y-60),(885,y+230),(1150,y+230)]; run([(210,y+215),(430,y+215)],c1,1,2.2); run([(620,y+230),(1150,y+230)],c2+1.2,2,2.4); run(G2[2:],cue(1,'So the next'),2,3.0)
    note('From the authors’ code. l_b and l_z belong to two extra training rules that keep the experts evenly used.',935)
def s06(b):
    if G_()<b[1]-.05:
        label(960,255,'same computing for all four',.1,sz=52,w=1200)
        for i,c in enumerate(('blue','red','green','orange')):
            with al(ez(.4+i*.3)): box(250+i*365,300,325*ez(.4+i*.3,.8),60,P[c][1],None,0,8)
        t=cue(0,'the authors count'); bx(250,470,680,300,'used for a word','green',58,'counts',cue(0,'that are used')); bx(990,470,680,300,'only stored','gray',58,"doesn't count",cue(0,'not the ones')); run([(260,420),(1660,420)],t-.6,1,2.2)
    else:
        t=cue(1,'The big block'); u=cue(1,'Two experts'); o=cue(1,'The other six'); label(90,330,'big block',t,'red',50,'l'); 
        with al(ez(t+.2)): box(560,265,1250*ez(t+.2,1.4),110,P['red'][1],None,0,8)
        label(90,520,'two experts',u,'orange',50,'l')
        for i in range(2):
            with al(ez(u+.3+i*.6)): box(560+i*629,455,621,110,P['orange'][1],None,0,8)
        label(90,710,'the other six',o,'gray',50,'l')
        for i in range(6):
            with al(ez(o+i*.15)): box(560+i*210,645,200,110,P['gray'][0],P['gray'][1],2,8)
        e_=cue(1,'use just')
        with al(ez(e_)): line([(1810,255),(1810,580)],TX['yellow'],6,1,False,[14,10])
        label(1185,850,'stored, but no work',cue(1,'cost no'),'yellow',52,w=900); run([(110,900),(1800,900)],cue(1,'So how big'),1,2)
        note('A sketch: the six resting experts are drawn smaller. Each expert has the same size.',935)
def s07(b):
    F=chart(260,800,1700,290,'size of the model','mistakes',.1,[('small',.08),('large',.92)])
    def cur(k,t,c,d=1.2,w=6):
        m=[.25,.42,.58,.75][k]; y=[.80,.56,.36,.2][k]; curve([F(m-.24+.48*i/30,y+3.0*(-.24+.48*i/30)**2) for i in range(31)],c,t,d,w); return F(m,y)
    if G_()<b[1]:
        t0=cue(0,'A big model'); t1=cue(0,'A small'); t=cue(0,'Somewhere'); m,y=.5,.3; G2=lambda q:F(q,y+2.2*(q-m)**2); curve([G2(.1+.8*i/40) for i in range(41)],P['blue'][1],.6,2.4,9); p=F(m,y)
        for x_,s,n,tt,c in((1560,'reads a little',1,t0,'yellow'),(600,'reads a lot',6,t1,'green')):
            label(x_,300,s,tt+.3,c,48)
            for j in range(n): page(x_-(n*50)/2+j*50,330,42,56,tt+.4+j*.15,c,3,j)
        run([G2(.9-.8*i/12) for i in range(13)],t-.6,1,2.2)
        with al(ez(t+.8)): dot(*p,20,TX['orange'])
        label(p[0],p[1]+80,'best size',t+.9,'orange',52)
    else:
        q=cue(1,'four budgets'); ps=[cur(k,b[1]+.2+k*.6,P['blue'][1],.8,5) for k in range(4)]
        for k,p in enumerate(ps):
            with al(ez(b[1]+.9+k*.6)): dot(*p,16,TX['orange'])
        t=cue(1,'they connect'); L_=[F(.17,.93)]+ps+[F(.86,.1)]; curve(L_,TX['orange'],t,1.6,9); label(1330,350,'more budget, fewer mistakes',cue(1,'This line'),'orange',48,w=760); run(L_,cue(1,'This line')+.6,1,2.6); run(L_,cue(1,'Which')-.2,1,2.2)
    note('A sketch of the idea.')
def s08(b):
    F=chart(260,800,1400,270,'weights used for a word','mistakes',.1,[('40M',.1),('100M',.5),('200M',.83)])
    L=[('normal','blue',(0,.92),(.83,.08),.4),('looped','red',(.1,1.0),(.92,.08),cue(0,'The looped')),('looped + experts','orange',(.06,.80),(.76,.08),cue(0,'With experts')),('experts','green',(.02,.72),(.68,.08),cue(1,'Experts'))]
    for i,(n,c,p,q,t) in enumerate(L):
        curve([F(*p),F(*q)],P[c][1],t,1.4,10,[14,10] if c=='green' else None); label(1440,360+i*90,n,t+.6,c,46,'l',390)
    label(1440,740,'stores the most',cue(1,'store the most'),'green',46,'l',390); run([F(.06,.80),F(.76,.08)],cue(0,'it moves'),1,1.8,.4,TX['orange'],16); run([(1440,775),(1810,775)],cue(1,"But better")-.4,1,2.4)
    note('Only the order is exact here, not the distances between the lines.')
def s09(b):
    p1,p2=cue(0,'picks two'),cue(1,'may pick')
    for r_,(on,t) in enumerate((((2,5),p1),((5,7),p2))):
        y=280+r_*290; t0=(.1,b[1])[r_]; label(90,y+82,f'loop {r_+1}',t0,'red',50,'l',180); bx(260,y,200,130,'word','gray',48,None,t0+.1); arrow((470,y+65),(535,y+65),t0+.3); bx(545,y+15,190,100,'router','purple',46,None,t0+.3); experts(765,y,1045,130,on if G_()>t+.3 else (),t0+.4,gap=12)
    c_=cue(1,'it has changed')
    with al(ez(c_)): box(254,564,212,142,None,TX['red'],6,14)
    run([(170,440),(1790,440)] if False else [(260,425),(1790,425)],.9,1,2.4)
    path([(360,416),(360,558)],b[1]-.1,P['red'][1],8); run([(360,425),(1790,425)],p1+.4,1,2.2) if G_()<b[1] else None
    label(960,840,'same layer, different job',cue(1,'the same layer'),'orange',56,w=1000); run([(765,725),(1810,725)],cue(1,"The authors")-.2,1,2); note('The picks are an example.')
def s10(b):
    if G_()<b[1]-.05:
        B_=[('two new','25 to 53%',.39,'orange',cue(0,'many words')),('one new','most others',.52,'purple',cue(0,'Most of the others')),('same two','4 to 14%',.09,'gray',cue(0,'Only a few'))]; label(90,250,'experts in the second loop',.1,sz=48,an='l')
        with al(ez(.2)): [box(430,320+i*180,1390,120,None,LINE,2,10) for i in range(3)]
        run([(430,900),(1810,900)],.6,1,2.6); run([(430,900),(1810,900)],cue(0,'Most of the others')-3.6,2,2.6)
        for i,(n,s,v,c,t) in enumerate(B_):
            y=310+i*180; label(400,y+85,n,t,c,50,'r',330)
            with al(ez(t+.1)): box(430,y+10,v*1500*ez(t+.1,1.2),120,P[c][1],None,0,8)
            label(460+v*1500,y+88,s,t+.9,c,50,'l',500)
        note('Share of the words, in layers 1 to 6 and 8. Bars: roughly the middle of each range. The middle bar is the rest.',935)
    else:
        s_=cue(1,'Layer seven'); g=cue(1,'can only guess'); label(960,265,'words that keep the same two experts',b[1],sz=50,w=1300)
        for i in range(8):
            v=37 if i==6 else 9; t=(b[1]+.3+i*.12) if i!=6 else s_; x=190+i*200
            with al(ez(b[1]+.2+i*.05)): text(x+75,850,str(i+1),50,TX['yellow'] if i==6 else MUT,1,an='c')
            with al(ez(t)): box(x,780-v*11*ez(t,1),150,v*11*ez(t,1),P['yellow' if i==6 else 'gray'][1],None,0,8)
        label(1465,350,'37%',s_+.8,'yellow',56); line([(170,782),(1760,782)],LINE,4,ez(b[1])); label(120,890,'layer',b[1]+.4,MUT,44,'l'); run([(200,740),(1360,740)],cue(1,'So experts')-1.4,2,2.2); note('Layer 7: 37%. All others: 4 to 14%, drawn as 9%.',935)
def s11(b):
    stack(320,860,380,4,.1,54,12,c='orange'); label(290,740,'loop 1',.2,'red',50,'r'); stack(320,520,380,4,.7,54,12,c='orange'); label(290,400,'loop 2',.8,'red',50,'r'); t=cue(0,"After the first"); run([(510,850),(510,590)],t-.4,1,1.2); path([(510,590),(510,550),(872,550)],t+.6,INK,7); bx(880,470,400,160,'sure enough?','yellow',50,None,cue(0,'try to'))
    u=cue(0,"If it's"); arrow((1290,550),(1440,550),u,TX['green'],9); bx(1450,470,360,160,'answer','green',56,None,u+.4); label(1365,515,'yes',u,'green',46)
    w=cue(0,'it skips'); strike(320,256,380,264,w); label(850,310,'skip the second loop',w+.3,'green',50,'l',700); z=cue(0,'But how')
    with al(ez(z)): box(866,456,428,188,None,INK,6,18)
    run([(510,590),(510,550),(1440,550)],z+.2,2,1.7)
def s12(b):
    A=[(90,10),(25,25,25,25)]; T=[cue(0,'If one'),cue(0,'If four')]
    for i in range(2):
        with al(ez(.1+i*.4)): line([(150+i*900,640),(850+i*900,640)],LINE,5)
    label(960,240,'chances for the next word',.2,sz=50,w=900); run([(150,665),(1750,665)],.8,1,2.4)
    for r_,(V,t,s,c) in enumerate(((A[0],T[0],'quite sure','green'),(A[1],T[1],'not sure','red'))):
        x0=170+r_*900
        for i,v in enumerate(V):
            tt=t+i*(.8 if r_==0 else .3)
            with al(ez(tt)): box(x0+i*165,640-v*3.2*ez(tt,.8),145,v*3.2*ez(tt,.8),P['blue'][1],None,0,8)
            label(x0+i*165+72,622-v*3.2,f'{v}%',tt+.5,'blue',46)
        label(x0+(470 if r_==0 else 320),440,s,(cue(0,'quite sure') if r_==0 else cue(0,"it isn't")),c,54)
        e_=cue(1,'Entropy')+.3+r_*1.0; h=(.47,2)[r_]
        with al(ez(e_)): box(x0,715,660,60,None,LINE,3,8); box(x0,715,300*h*ez(e_,1.2),60,P['purple'][1],None,0,8)
        label(x0+30+300*h if r_==0 else x0+470,760,('0.5','2')[r_],e_+.8,INK,50,'l')
    k=cue(1,'below a limit')
    with al(ez(k)): [line([(x_+300,695),(x_+300,795)],TX['yellow'],7) for x_ in (170,1070)]
    label(90,870,'entropy: how unsure',cue(1,'The less'),'purple',48,'l',600); label(1070,870,'below the limit: stop early',k+.3,'yellow',48,'l',740); run([(170,900),(1750,900)],cue(1,"But then")-.2,1,2.2)
    note('The percentages and the limit are an example. Entropy is measured in bits.',935)
def s13(b):
    label(430,240,'normal model',.1,'blue',48); Y=stack(250,850,360,8,.2,52,20,c='blue',lit=(7,),c2='green',every=.1); a=cue(0,'Only the last'); arrow((620,Y[7]),(710,Y[7]),a,TX['green'],9); label(725,Y[7]+15,'answer',a+.2,'green',48,'l'); t=cue(0,'The layers in'); label(640,Y[3]+16,'never learned this',t+.3,'yellow',46,'l',420)
    with al(ez(t)): box(240,Y[4]-32,380,136,None,TX['yellow'],6,10)
    u=b[1]; label(1380,240,'looped model',u,'red',48); w=cue(1,'the same layers')
    for k in range(2):
        for i in range(4):
            y=850-(i+1)*72-k*288; last=i==3
            with al(ez(u+.1+i*.15+k*.8)): box(1200,y,360,52,P['green' if last else 'red'][0],P['green' if last else 'red'][1],3,5)
        yy=850-288-k*288+26; q=w+.6 if k==1 else cue(1,'So they already'); arrow((1570,yy),(1640,yy),q,TX['green'],9); label(1650,yy+15,'answer',q+.2,'green',46,'l',200)
    run([(1380,845),(1380,580)],u+1.6,1,1.8); run([(1380,560),(1380,290)],w-.4,1,1.8); run([(1380,845),(1380,575),(1780,575)],cue(1,"You can see")-.8,1,2.8)
def s14(b):
    for r_,(n,v,c,t,t0) in enumerate((('looped + experts',65,'orange',cue(0,'two thirds'),.1),('only experts',30,'green',cue(1,'less than'),b[1]))):
        x0=120+r_*880; label(x0+400,255,n,t0,c,52,w=800)
        for i in range(100):
            with al(ez(t0+.1)): box(x0+(i%20)*41,300+(i//20)*78,33,64,P[c][1] if i<v*ez(t-.2,1.6) else P['gray'][0],None,0,5)
        label(x0+400,780,f'about {v}%',t+.8,c,66,w=800)
    run([(120,705),(920,705)],cue(0,'already close')+.4,1,2.4)
    label(960,880,'close to the final answer, halfway through',cue(0,'already close'),sz=48,w=1400); run([(1000,705),(1800,705)],cue(1,'at the same')+.2,1,1.8) ; run([(120,905),(1800,905)],cue(1,'So what')-.2,1,2.4)
    note('“Close” compares all the chances with the ones at the end (Jensen-Shannon divergence below 0.5).',935)
def s15(b):
    if G_()<b[1]-.05:
        l=cue(0,'The two looped'); label(90,255,'mistakes after skipping 10% of the work',.1,sz=48,an='l'); m=cue(0,'The longer')
        with al(ez(.2)): line([(545,300),(545,870)],LINE,4)
        for i,(n,v,c,t) in enumerate((('looped',50.2,'red',l),('looped + experts',51.0,'orange',l+.8),('normal',55.4,'blue',cue(0,'The normal')),('only experts',75.7,'green',cue(0,'And experts')))):
            y=310+i*142; label(520,y+64,n,t,c,48,'r',440)
            with al(ez(t+.1)): box(550,y,v*14*ez(t+.1,1.4),100,P[c][1],None,0,8)
            label(550+v*14+24,y+66,str(round(v)),t+1,c,52,'l',180)
        run([(550,890),(1700,890)],m-.2,1,2.4); note('Measured as perplexity: how surprised a model is by the real next word. Lower is better.',935)
    else:
        w=cue(1,'a very short')
        for r_,(l,k) in enumerate(((8,2),(4,4),(2,8))):
            x=200+r_*560; t=b[1]+.2+r_*.8; n=0
            for j in range(k):
                for i in range(l):
                    y=800-n*28-j*9
                    with al(ez(t+n*.03)): box(x,y-22,300,22,P['orange'][0],P['orange'][1],2,4)
                    n+=1
                if j<k-1:
                    with al(ez(t+.6+j*.08)): dot(x+345,800-n*28-j*9-3,13,TX['green'])
            label(x+150,870,f'{l} layers × {k}',t,'yellow' if r_==2 and G_()>w else INK,50)
        label(960,240,'green: places to stop',b[1]+.8,'green',50,w=900)
        with al(ez(w)): box(1295,262,410,632,None,TX['yellow'],6,16)
        run([(1470,795),(1470,290)],cue(1,'worked best')-.8,2,2.2)
def s16(b):
    s_=cue(0,'nearly'); f=cue(1,'stores fewer'); 
    for k,(h,A,t) in enumerate((('average of eight tests',((37.1,'37.1','orange'),(36.9,'36.9','blue')),.1),('weights stored',((216,'216M','orange'),(246,'246M','blue')),b[1]))):
        Y=255+k*330; label(90,Y,h,t,sz=48,an='l'); mx=max(a[0] for a in A)
        for i,(v,s,c) in enumerate(A):
            q=(cue(0,'the scores')+i*.6) if k==0 else f+i*.7; y=Y+30+i*115; label(520,y+66,('looped + experts','normal')[i],t+.2+i*.2,c,48,'r',440)
            with al(ez(q)): box(550,y,1000*v/mx*ez(q,1.2),96,P[c][1],None,0,8)
            label(1580,y+66,s,q+.9,c,50,'l',230)
    w=cue(1,'with less')
    with al(ez(w)): box(550+1000*216/246,615,1000*30/246,96,None,TX['green'],6,8,[14,10])
    run([(550,525),(1550,525)],cue(0,'The difference')-.8,2,2.2); run([(550,870),(1550,870)],cue(1,'Why do')-.4,1,2.6)
    note('The plain looped model gets 36.9 too, with 168M weights. The differences in score are within the spread of six runs.',935)
def s17(b): limits([('Small models','At most 305 million weights used per word, and 711 million stored.',.1,'yellow'),('Bigger ones come next','They plan models with 1 and 7 billion weights.',cue(0,'The authors'),'blue'),('Savings only calculated','Stopping early hasn’t been timed on a real system.',cue(1,'the savings'),'red')]); run([(136,888),(1700,888)],cue(1,'They'),1,2.4); run([(136,400),(1700,400)],1.2,1,2.8)
def s18(b):
    for r_,(s,c,q,t) in enumerate((('one big block','red','repeats itself',.1),('experts','orange','each loop can do something new',cue(0,'With experts')),('same last layers','green','good at stopping early',cue(1,'every loop')))):
        bx(120,235+r_*200,600,160,s,c,56,None,t); arrow((735,315+r_*200),(865,315+r_*200),t+.5,TX[c],9); label(895,333+r_*200,q,t+.7,c,54,'l',930)
    label(960,890,'arxiv.org/abs/2605.09165',cue(1,'stopping early')-.6,TEAL,46)
