import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('pink','#45293A','#E79BC0','#F6C4DB'); color('orange','#46301A','#F08A2E','#FFB877'); color('green','#17361F','#5DB56A','#98DBA2')   # as in the paper: pink = the looped block, orange = the halting head
CH=['1 Introduction','2 Halting heads','5 Problem one','6 The cause','7 Problem two','8 A test','9 Conclusion']
kit.SEC={0:'#DDE1E8',1:TX['orange'],2:TX['red'],3:TX['purple'],4:TX['blue'],5:TX['green'],6:TX['yellow']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Easy words could stop early'),'s02':(1,'Section 2.1','The halting head'),'s03':(1,'Section 2.1','The average looks good'),'s04':(1,'Section 2.2','The rule waits'),'s05':(2,'Section 5.2','Predicted and real'),'s06':(3,'Section 6.1','What was never practiced'),'s07':(3,'Section 6.1','Reading a single loop'),'s08':(3,'Section 6.2','Scoring every loop'),
's09':(4,'Section 7.1','Waiting for the slowest'),'s10':(4,'Section 7.1','What the group pays'),'s11':(4,'Section 7.1','The same with Ouro'),'s12':(4,'Section 7.2','One text at a time'),'s13':(5,'Section 8','A test before training'),'s14':(6,'Section 9','Three numbers'),'s15':(6,'Section 9','Limits'),'s16':(6,'Section 9','In short')}
FIG={'s01':'Figure 1','s03':'Figure 1','s04':'Figure 1','s05':'Table 1, Figure 3','s07':'Table 3','s09':'Drawn from Figure 2','s10':'Table 1','s14':'Table 1'}
G_=lambda:kit.G.T
P8=[33,15,10,6,6,5,7,18]; S8=[33,48,58,64,70,75,82,100]
X=lambda i:190+i*200      # the eight loops always stand here, 130 wide
C=lambda i:X(i)+65
def loop8(y,t,every=.1,h=90,n=8,c='pink',dim=()):
    for i in range(n):
        with al(ez(t+i*every,.3)*(.3 if i in dim else 1)): box(X(i),y,130,h,P[c][0],P[c][1],4,12); text(C(i),y+h/2+15,str(i+1),44,INK,1,an='c')
        if i: arrow((X(i)-62,y+h/2),(X(i)-14,y+h/2),t+i*every,LINE,5)
def tick(x,y,ok,t,k=1.0):
    c=TX['green' if ok else 'red']
    if ok: line([(x-22*k,y),(x-5*k,y+18*k),(x+24*k,y-22*k)],c,9*k,ez(t,.3))
    else: line([(x-20*k,y-20*k),(x+20*k,y+20*k)],c,9*k,ez(t,.3)); line([(x+20*k,y-20*k),(x-20*k,y+20*k)],c,9*k,ez(t+.1,.3))
def s00(b):
    title_slide(b[0],['Do Halting Heads Really','Save Compute?'],['In Looped Language Models'],'Tsung-Han Wu, Minsuk Heo, Kenny Tan','Apple  ·  October 2026',[('Paper','arxiv.org/abs/2610.32246')])
    for i,p in enumerate(P8): box(1290+i*62,640-p*9,46,p*9,P['orange'][1],None,0,6)
    line([(1270,642),(1800,642)],LINE,4); text(1535,710,'when does a word stop?',38,TX['orange'],1,an='c')
def s01(b):
    if G_()<b[1]-.05:
        W_=['the','cat','sat','on','the','parapet']; w=(200,200,200,160,200,380); x=110; e,sc,th=cue(0,'many words'),cue(0,'a second'),cue(0,'or a third'); cs=[]
        for i,(s,q) in enumerate(zip(W_,w)):
            c='yellow' if i==5 and G_()>sc-.3 else 'gray'; bx(x,470,q,130,s,c,58,None,.2+i*.12); cs.append(x+q/2); x+=q+64
        for i in range(5): path([(cs[i],440),((cs[i]+cs[i+1])/2,370),(cs[i+1]-(120 if i==4 else 0),440)],e+i*.28,TX['green'],6)
        for k,t in enumerate((sc,th)): z=cs[5]; path([(z+90-k*0,455),(z+90,340-k*70),(z-90,340-k*70),(z-90,455)],t,TX['yellow'],7); 
        label(sum(cs[:5])/5,700,'easy: move on',e,'green',50); label(cs[5],700,'look again',sc,'yellow',50); return
    o,h,w=cue(1,'It has one'),cue(1,'and runs it'),cue(1,'up to eight')
    if G_()<h: 
        with al(ez(b[1])): box(860,380,200,140,P['pink'][0],P['pink'][1],5,14)
        label(960,590,'one block of layers',o,'pink',50); return
    loop8(380,h,.18,120); label(960,330,'the same block, up to eight times',w,'pink',50)
    for s,k,q,c,y in (('easy word',2,'An easy','green',640),('hard word',8,'A hard','yellow',780)):
        t=cue(2,q); arrow((X(0),y),(X(k-1)+130,y),t+.3,P[c][1],14); label(X(k-1)+170 if k==2 else X(0),y+16 if k==2 else y+75,s,t,c,48,'l')
    p=cue(2,"But something"); pulse([(X(0),440),(1720,440)],p,p+2.4,TX['orange'],20)
def heads(t,every=.35,y=500):
    for i in range(8):
        with al(ez(t+i*every,.3)): dot(C(i),y,36,P['orange'][1]); line([(C(i)-15,y-10),(C(i)-15,y+14)],BG,9); line([(C(i),y-16),(C(i),y+14)],BG,9); line([(C(i)+15,y-10),(C(i)+15,y+14)],BG,9)
        line([(C(i),y+230),(C(i),y+46)],TX['orange'],5,ez(t+i*every-.1,.3),True)
def s02(b):
    loop8(740,-1); n,e,g=cue(0,'called the'),cue(0,'After every'),cue(0,'Then it gives'); q=ez(n,.3)
    if G_()<e:
        with al(q): dot(960,440,100,P['orange'][1]); [line([(960+d*42,440-u),(960+d*42,440+42)],BG,24) for d,u in ((-1,28),(0,46),(1,28))]
        label(960,610,'halting head',n,'orange',56); return
    heads(e,.3); label(960,270,'halting head',-1,'orange',56) if G_()<g else label(960,270,'chance to stop here',g,'orange',56)
    for i in range(8):
        with al(ez(g+.2+i*.12)): box(C(i)-55,370,110,26,LINE,None,0,13); box(C(i)-55,370,max(26,110*P8[i]/40),26,TX['orange'],None,0,13)
    z=cue(0,'How does'); pulse([(X(0),785),(1720,785)],z,z+2.6,TX['yellow'],20)
def s03(b):
    loop8(780,-1); k=12; f,l,m=cue(0,'The first loop'),cue(0,'but the last'),cue(0,'each bar')
    for i,p in enumerate(P8):
        t=m+i*.22; H=p*k*ez(t,.5); hot=ez(f)*(1-ez(l)) if i==0 else ez(l)*(1-ez(b[1])) if i==7 else 0
        with al(ez(t,.3)): box(X(i),765-H,130,H,mix(P['orange'][1],TX['yellow'],hot),None,0,8); text(C(i),745-p*k,f'{p}%',46,TX['orange'],1,an='c')
    label(1810,270,'chance to stop after each loop',m,'orange',46,'r')
    for q in (m+2.4,l+1): pulse([(X(0),825),(1720,825)],q,q+2.2,TX['yellow'],18)
    a=cue(1,'On average'); x=C(0)+2.7*200; h=cue(1,'So it looks')
    with al(ez(a)): line([(x,330),(x,900)],TX['yellow'],8,1,False,[18,12])
    label(x+28,400,'average: 3.7 loops',a+.2,'yellow',52,'l')
    with al(.22*ez(h)): box(x+6,480,1780-x,390,TX['green'],None,0,10)
    for q in (h+.9,h+3): pulse([(x+20,825),(1720,825)],q,q+1.9,TX['green'],18)
    label((x+1786)/2,560,'saved?',h+.3,'green',64)
def s04(b):
    loop8(800,-1); k=4.6; y=785; u,ad=cue(0,'when the sum'),cue(0,'It adds up'); L=y-90*k; g,s7,la,al8=cue(1,'So the sum'),cue(1,'After seven'),cue(1,'Only the last'),cue(1,'So this word')
    with al(ez(u)): line([(160,L),(1780,L)],TX['red'],6,1,False,[18,12])
    label(190,L-24,'stop at 90%',u,'red',48,'l')
    st=max(.3,(s7-g+.4)/6); av=cue(0,"The average")
    with al(1-ez(ad-.4)):
        for i,q in enumerate(P8): box(X(i),765-q*12,130,q*12,mix(BG,P['orange'][1],.5),None,0,8)
        xa=C(0)+2.7*200; line([(xa,330),(xa,900)],TX['yellow'],8,1,False,[18,12]); text(xa+28,400,'average: 3.7 loops',52,TX['yellow'],1); line([(xa+20,412),(xa+520,356)],TX['red'],10,ez(av+.6,.5)); pulse([(X(0),845),(1720,845)],av+.4,av+2.6,TX['yellow'],18)
    for i,s in enumerate(S8):
        t=ad if i==0 else g+(i-1)*st if i<7 else la; q=ez(t+.15,.4)
        with al(ez(t,.3)):
            pr=S8[i-1] if i else 0; box(X(i),y-pr*k,130,pr*k,mix(BG,P['orange'][1],.55),None,0,6); hh=(s-pr)*k*q; box(X(i),y-pr*k-hh,130,hh,TX['orange'] if i<7 else TX['red'],None,0,6); text(C(i),y-22,str(s),50,BG if i==0 else INK,1,an='c')
    label(110,270,'the sum so far',ad+.2,'orange',48,'l'); label(1790,270,'all eight loops',al8,'red',54,'r')
    z=cue(1,"And that"); pulse([(X(0),845),(1720,845)],z-.2,z+2.6,TX['red'],20)
def s05(b):
    if G_()<b[1]-.05:
        D=[('140M',3.81,7.86),('370M',3.74,7.76),('770M',3.63,7.67),('1.3B',3.61,7.61)]; t0,t1,f=cue(0,'The heads'),cue(0,'really ran'),cue(0,'models of four')
        label(700,265,'predicted',t0,'orange',50); label(1220,265,'really run',t1,'red',50); line([(130,790),(1790,790)],MUT,5,ez(.1))
        for i,(n,a,z) in enumerate(D):
            x=190+i*410; label(x+158,860,n,f+i*.2,sz=50)
            for j,(v,c,t) in enumerate(((a,'orange',t0+i*.35),(z,'red',t1+i*.35))):
                with al(ez(t)): box(x+j*165,788-v*56*ez(t,.8),150,v*56*ez(t,.8),P[c][1],None,0,8); text(x+75+j*165,770-v*56,f'{v:.1f}',46,TX[c],1,an='c')
        note('M and B: millions and billions of weights. Loops per word, with the usual training and the 90% rule.'); return
    F=chart(260,790,1240,300,'loops that really run','mistakes',b[1],[(str(i),(i-1)/7.4+.02) for i in range(1,9)]); e,w,n=cue(1,'You could'),cue(1,'But then'),cue(1,'one that has')
    B=[.5,.33,.25,.2,.175,.16,.155,.15]; M_=[.98,.88,.76,.63,.5,.37,.2,.13]; f=lambda V:[((i)/7.4+.02,v) for i,v in enumerate(V)]
    series(F,f(B),'gray',n,1.4,dash=[14,10]); series(F,f(M_)[::-1],'orange',e+.2,3.2); label(1290,F(1,.15)[1]-30,'no halting head',n+.4,'gray',46,'l',540); label(620,340,'stops earlier: more mistakes',w,'orange',46,'l')
    arrow((1150,908),(420,908),e+.5,TX['yellow'],8); label(1290,908,'stop earlier',e+.5,'yellow',46,'l')
    z=cue(1,'Why is'); pulse([F(*p) for p in f(M_)[::-1]],z-.6,z+2.2,TX['orange'],18)
    note('A sketch after Figure 3.')
def s06(b):
    if G_()<b[1]-.05:
        h,g,a,n=cue(0,'They always'),cue(0,'gets a grade'),cue(0,'Now ask'),cue(0,'Nobody')
        for i in range(8):
            with al(.25 if i!=2 and G_()>a else 1): person(C(i),340,44,.1+i*.08,'yellow' if i==2 and G_()>a else 'gray')
        with al(1-.75*ez(a)):
            for i in range(8): path([(C(i),440),(C(i),490),(960,490),(960,560)],h+.05*i,MUT,5,i==7)
        page(860,570,200,230,h+.7,'purple',5,1); tick(1130,690,True,g,2); label(1200,710,'graded together',g+.2,'green',48,'l')
        label(C(2),860,'alone?',a+.3,'yellow',56); path([(C(2),440),(C(2),790)],a+.2,TX['yellow'],7); label(1310,860,'never checked',n,'red',56); return
    m,o=cue(1,'It mixes'),cue(1,'and only the mix'); s,l,nv=cue(2,'when a word'),cue(2,'from the loops'),cue(2,'It never'); lat=G_()>s
    loop8(300,b[1],.05,120)
    if not lat:
        for i in range(8): path([(C(i),430),(C(i),500),(960,500),(960,580)],m+.08*i,LINE if i<7 else MUT,5,i==7)
        bx(710,590,500,150,'one mix','purple',60,None,m+.7); arrow((1225,665),(1385,665),o,TX['green'],7); bx(1400,590,330,150,'score','green',56,None,o+.3)
        for j in range(3): pulse([(C(j*3),430),(C(j*3),500),(960,500),(960,580)],o+1+j*.8,o+2.2+j*.8,TX['purple'],16)
    else:
        for i in range(3,8): strike(X(i),300,130,120,s+.2+i*.08)
        for i in range(3): path([(C(i),430),(C(i),500),(C(1),500),(C(1),580)],l+.1*i,TX['yellow'],6,i==2)
        label(C(2)+100,270,'stops here',s,'yellow',46); bx(C(1)-240,590,480,150,'answer now','yellow',56,None,l+.4); label(1250,690,'never practiced',nv,'red',68)
        z=cue(2,"So far, that's"); pulse([(C(0),430),(C(0),500),(C(1),500),(C(1),580)],z-.5,z+1.6,TX['yellow'],16)
def s07(b):
    w,l=cue(0,'But now'),cue(0,'from the last'); g,d,q=cue(1,'It gets'),cue(1,'The damage'),cue(1,'between their')
    loop8(270,-1,.05,120); r=cue(0,'All eight'); pulse([(X(0),330),(1720,330)],r,r+2,TX['pink'],20)
    if G_()<b[1]-.05:
        with al(1-.8*ez(w)):
            for i in range(8): path([(C(i),400),(C(i),470),(960,470),(960,550)],-1,MUT,5,i==7)
            bx(710,560,500,150,'one mix','purple',60,None,-1)
        strike(710,560,500,150,w+.2); path([(C(7),400),(C(7),550)],l,TX['yellow'],8); bx(1440,560,360,150,'answer','yellow',56,None,l+.4); return
    path([(C(7),400),(C(7),440),(C(7),450)],-1,TX['yellow'],8,False); label(1770,500,'the last loop alone',g,'yellow',48,'r'); [pulse([(730,620),(730+.18*3300,620)],d+1.4+m*2.2,d+3+m*2.2,INK,14) or pulse([(730,770),(730+.24*3300,770)],q+1.2+m*2,q+2.8+m*2,INK,14) for m in (0,1)]
    for y,v,s,c,t in ((570,.18,'the damage','red',d),(720,.24,'biggest to smallest model','gray',q)):
        label(700,y+68,s,t,c,46,'r',620)
        with al(ez(t)): box(730,y,v*3300*ez(t+.1,.9),100,P[c][1],None,0,8)
    label(730+.18*3300+20,638,'about 0.2',d+.8,'red',46,'l'); label(730+.24*3300+20,788,'0.24',q+.8,'gray',46,'l')
    note('Bits per byte of text, a measure of how badly the model predicts.')
def s08(b):
    if G_()<b[1]-.05:
        loop8(300,-1,.05,120); t=cue(0,'each loop learns'); w=cue(0,'But the words')
        for i in range(8): arrow((C(i),430),(C(i),520),t+i*.15,TX['green'],6); tick(C(i),580,True,t+.3+i*.15,1.6)
        arrow((X(0),740),(X(6)+40,740),w,TX['red'],16); label(960,840,'still more than six loops',w+.2,'red',54); return
    F=chart(200,790,1180,320,'loop','chance to stop',b[1],[(str(i),(i-.5)/8) for i in range(1,9)]); g=[.75**i for i in range(8)]; h=cue(1,'the head also'); m,r=cue(1,'It pays'),cue(1,'The rule'); W_=cue(2,'Now the words'); be=cue(2,'And the model')
    o=[.18,.14,.12,.12,.16,.3,.5,.72]; q=ez(m+1.2,1.6)
    for i in range(8):
        x,_=F((i+.16)/8,0); v=lerp(o[i],g[i]*.82,q); y=F(0,v)[1]
        with al(ez(b[1]+.2+i*.08)): box(x,y,84,790-y,P['orange'][1],None,0,6)
        with al(ez(h+.3)): yy=F(0,g[i]*.82)[1]; line([(x-8,yy),(x+92,yy)],TX['green'],8)
    label(1240,380,'green: stop early',h+.3,'green',48,'l',560); label(1240,460,'far from it: penalty',m,'red',48,'l',560)
    label(1240,540,'the rule: stop at 30%',r,'orange',48,'l',560); [pulse([(F((i+.5)/8,0)[0],790-20) for i in (0,7)],m+3+k_*2.1,m+4.9+k_*2.1,INK,14) for k_ in (0,1)]
    label(1240,640,'about three loops',W_,'yellow',58,'l',580); tick(1265,720,True,be,1.2); label(1310,736,'better at the same loops',be+.2,'green',42,'l',510)
    z=cue(2,"But a real"); pulse([F((i+.5)/8,g[i]*.82) for i in range(8)],be+1.4,be+4,TX['yellow'],16)
    note('The chances are a sketch. The green pattern: each step is three quarters of the one before.')
    pulse([(300,905),(1620,905)],b[2]+7.8,b[2]+9.8,TX['yellow'],12)
def s09(b):
    if G_()<b[1]-.05:
        se,hi,ar=cue(0,"A server"),cue(0,'like a group'),cue(0,'It arrives')
        if G_()<hi-.1:
            for i in range(4): page(260,240+i*165,200,140,se+i*.25-.6 if i else .2,'blue',4,i); arrow((490,310+i*165),(1000,310+i*165+(1.5-i)*75),se+.5+i*.2,TX['blue'],6)
            bx(1030,390,500,340,'server','gray',64,None,se); return
        line([(120,760),(1700,760)],MUT,8,ez(hi)); line([(1640,760),(1640,430)],INK,8,ez(hi+.2))
        with al(ez(hi+.3)): ctx=kit.ctx; box(1644,430,130,80,P['green'][1],None,0,6)
        q=lin(hi+.3,ar-hi+2.6)
        for i,(v,c) in enumerate(((1.75,'pink'),(1.35,'pink'),(1.1,'pink'),(.95,'yellow'))): x=lerp(180+i*20,1560-i*150 if i<3 else 1560,min(1,q*v)) if i<3 else lerp(180,1090,min(1,q*v)); person(x,650,44,hi+.2,c)
        label(1090,900,'the group waits for the slowest',ar,'yellow',52); return
    K=[2,3,1,6]; T=[cue(1,'two, three'),cue(1,'three, one'),cue(1,'one, and'),cue(1,'six loops')]; w=cue(1,'So everyone'); a,u=cue(1,'The average'),cue(1,'is only done')
    for r,k in enumerate(K):
        y=280+r*130; label(290,y+68,f'word {r+1}',b[1]+r*.12,sz=48,an='r')
        for i in range(6):
            on=i<k; tt=T[r]+i*.1 if on else w+.15*i
            with al(ez(tt)): box(330+i*150,y,136,104,P['pink' if on else 'gray'][0],P['pink' if on else 'gray'][1],4 if on else 3,10,None if on else [10,8])
            if not on:
                with al(ez(tt)): line([(385+i*150,y+34),(385+i*150,y+70)],MUT,9); line([(411+i*150,y+34),(411+i*150,y+70)],MUT,9)
    with al(ez(a)): line([(323+3*150,262),(323+3*150,800)],TX['green'],7,1,False,[16,12])
    with al(ez(u)): line([(330+6*150,262),(330+6*150,800)],TX['red'],8)
    label(323+3*150,860,'average: 3',a+.2,'green',52); label(330+6*150,860,'the group: 6',u+.2,'red',52)
    for r in range(4): pulse([(330,332+r*130),(1215,332+r*130)],w+2.2,w+4.4,TX['yellow'],14)
    z=b[2]; pulse([(1230,270),(1230,800)],z+.2,z+2.4,TX['red'],20); label(1290,560,'waiting costs work',w+.3,'gray',48,'l',540)
    note('The numbers are an example.')
def s10(b):
    if G_()<b[1]-.05:
        t,a,g=cue(0,'32 texts'),cue(0,'The average word'),cue(0,'But the group')
        for i in range(32): page(110+i*53.5,250,46,80,-1 if 0 else .1+i*.03,'blue',3,i)
        label(110,400,'32 texts at once',t+.4,'blue',48,'l')
        for y,v,n,c,q in ((470,2.8,'average word','green',a),(670,4.4,'the group','red',g)):
            label(430,y+92,n,q,c,50,'r',340)
            for i in range(5):
                f=min(1,max(0,v-i))
                with al(ez(q+.2+i*.15)):
                    if f>0: box(470+i*230,y,214*f,140,P[c][1],None,0,8)
            label(470+v*230+24,y+92,str(v),q+.9,c,60,'l')
        note('A model with 370 million weights, trained with the better method.'); return
    f,l=cue(1,'So the fair'),cue(1,'Against that'); label(960,270,'lead over a model without a halting head',b[1]+.2,'gray',50); line([(300,790),(1620,790)],MUT,5,ez(b[1]))
    for x,v,s,c,q in ((380,.0219,'both run 2.8','green',b[1]+.5),(1120,.0010,'both run 4.4','red',f+.5)):
        hh=v*18000*ez(q if x<1000 else l,.8); 
        with al(ez(q)): box(x,790-hh,420,max(4,hh),P[c][1],None,0,8)
        label(x+210,860,s,q,c,50)
    label(1330,740,'almost gone',l+.4,'red',52); label(590,365,'clear lead',b[1]+.9,'green',52)
    z=cue(1,"And it isn't"); pulse([(820,420),(1330,420),(1330,680)],l+1,l+3,TX['red'],18); pulse([(300,790),(1620,790)],z,z+2.6,TX['yellow'],14)
def s11(b):
    t,u=cue(0,'Its words'),cue(0,'But in a'); 
    for r,(n,k,c,tt) in enumerate((('single words',10,'green',t),('a group of 32',1,'red',u))):
        y=270+r*280; label(90,y+110,n,.3 if r==0 else u,sz=48,an='l',w=360)
        for i in range(100):
            sk=i>=100-k and G_()>tt+.6
            with al(ez(.2+(i%25)*.03 if r==0 else u+(i%25)*.02)): box(480+(i%25)*46,y+(i//25)*52,38,44,P[c][1] if sk else P['pink'][0],P[c][1] if sk else P['pink'][1],2,6)
        label(1745,y+125,('10%','1%')[r],tt+.8,c,76,w=220)
    label(1010,880,'loops that are skipped',t+.8,'gray',48); z=cue(0,'So what if'); a_=cue(0,'a released'); [pulse([(480,290+m*52),(1630,290+m*52)],a_-.8+m*.5,a_+1.6+m*.5,TX['pink'],14) for m in range(4)]; pulse([(480,825),(1630,825)],z,z+2.6,TX['yellow'],14)
def s12(b):
    n,w,m=cue(0,'But every word'),cue(0,'A word that'),cue(0,'leaves some'); r,s=cue(1,'use the last'),cue(1,'Then almost'); K=[4,2,4]
    for j in range(4): label(290,280+j*150+75,f'loop {j+1}',.2+j*.1,sz=46,an='r')
    for c_ in range(3):
        label(480+c_*280,245,('word 1','word 2','word 3')[c_],.4+c_*.3,sz=44)
        for j in range(4):
            t=n+c_*.5+j*.12; y=272+j*150
            if j<K[c_]: notebook(425+c_*280,y,110,120,t,'blue',0,j+c_)
            else:
                with al(ez(m+(j-2)*.2)*(1-ez(r+.3+(j-2)*.3))): box(425+c_*280,y,110,120,None,TX['red'],5,10,[10,8])
                notebook(425+c_*280,y,110,120,r+.4+(j-2)*.3,'green',0,1+c_)
                path([(545+c_*280,480 if j==2 else 630),(585+c_*280,480 if j==2 else 630),(585+c_*280,632 if j==2 else 782),(550+c_*280,632 if j==2 else 782)],r+(j-2)*.4,TX['green'],6)
    with al(ez(w)*(1-ez(r))): box(685,262,190,600,None,TX['yellow'],5,16)
    [pulse([(540,332+j*150),(700,332+j*150)],r+2.2+j*.2,r+3.6+j*.2,TX['blue'],14) for j in range(4)]; [pulse([(820,632+j*150),(985,632+j*150)],r+3.2+j*.3,r+5+j*.3,TX['green'],14) for j in (0,1)]
    label(1200,650,'empty',m+.2,'red',56,'l') if G_()<r else label(1200,650,'the last note, again',r+.2,'green',50,'l',640)
    label(1200,380,'almost all of',s,'green',50,'l'); label(1200,440,'the lead stays',s+.1,'green',50,'l')
    d=cue(2,'it doesn'); label(1200,780,'but no win over',d,'yellow',50,'l',640); label(1200,840,'“always about 3 loops”',d+.3,'yellow',50,'l',640)
    p=cue(0,'for the words after'); 
    for j in range(4): pulse([(540,332+j*150),(980,332+j*150)],p+j*.15,p+1.6+j*.15,TX['blue'],14)
    z=cue(2,"It would"); [pulse([(820,632+k*150),(985,632+k*150)],z+.2,z+2.4,TX['green'],14) for k in (0,1)]
def s13(b):
    note('A sketch of the idea. The curve is not measured.')
    F=chart(240,800,1200,300,'loops','mistakes',.1,[(str(i),(i-1)/7.4+.02) for i in range(1,9)]); r,h=cue(0,'and run it'),cue(0,'How much'); d,e=cue(1,'That drop'),cue(1,'The other part'); m,s=cue(2,'More than'),cue(2,'both are small')
    V=(.72,.56,.47,.415,.385,.37,.362,.36); series(F,[(i/7.4+.02,V[i]) for i in range(7,-1,-1)],'pink',r,3); label(620,F(0,.72)[1]+20,'run with fewer loops',r+.4,'pink',46,'l')
    x3=F(2/7.4+.02,0)[0]; x8=F(7/7.4+.02,0)[0]; y3,y8,y0=F(0,.47)[1],F(0,.36)[1],F(0,.24)[1]
    tk_=cue(0,'Take a looped'); e8=F(7/7.4+.02,V[7])
    with al(ez(tk_)): dot(*e8,20,TX['pink'])
    for m_ in (0,1): pulse([(x3,y8),(x8,y8)],d+1.2+m_*2,d+2.9+m_*2,TX['yellow'],14)
    for q in (e+1,e+3): pulse([(x8+52,y8),(x8+52,y0)],q,q+1.7,INK,12)
    with al(ez(d)): line([(x3,y3),(x8+90,y3)],TX['yellow'],4,1,False,[12,10]); box(x8+30,y3,44,y8-y3,TX['yellow'],None,0,4)
    with al(ez(e)): dot(x8,y0,16,TX['green']); line([(x8,y0),(x8+90,y0)],TX['green'],4,1,False,[12,10]); box(x8+30,y8,44,y0-y8,TX['green'],None,0,4)
    label(1325,y3+16,'the drop',d+.2,'yellow',50,'l',500); label(1325,y0+14,'trained for all eight',e+.4,'green',48,'l',500); label(1240,785,'the most a head can win',m,'orange',48,'l',590)
    with al(ez(m)): line([(x8+100,y3),(x8+125,y3),(x8+125,y0),(x8+100,y0)],TX['orange'],7)
    label(1240,865,'both are small',s,'red',54,'l',540); pulse([(x3,y3),(x8,y3)],m+.6,m+2.6,TX['yellow'],14); z=cue(2,'So what'); pulse([F(i/7.4+.02,V[i]) for i in range(7,-1,-1)],z,z+2.8,TX['pink'],16)
def s14(b):
    line([(300,790),(1620,790)],MUT,5,ez(.1)); label(960,265,'loops for a word',.2,'gray',48)
    for i,(n,v,s,c,t) in enumerate((('predicts',4.1,'the head','orange',cue(0,'What the head')),('really run',2.8,'the words','green',cue(0,'What the words')),('pays',4.4,'the group','red',cue(0,'what the whole')))):
        x=360+i*430; h=v*88*ez(t,.8)
        with al(ez(t)): box(x,790-h,340,h,P[c][1],None,0,10)
        label(x+170,790-v*88-20,str(v),t+.5,c,72); label(x+170,860,s+' '+n,t+.2,c,46,w=420)
        pulse([(x+170,790),(x+170,790-v*88+20)],t+1.6,t+3,INK,16)
    note('A model with 370 million weights, trained with the better method, and 32 texts at once.')
def s15(b):
    if G_()<b[1]-.05:
        for i,(n,r) in enumerate((('140M',52),('370M',80),('770M',112),('1.3B',146))): x=330+i*420; t=.1+i*.35; box(x-r*ez(t),650-2*r*ez(t),2*r*ez(t),2*r*ez(t),P['pink'][0],P['pink'][1],5,16) if G_()>t else None; label(x,740,n,t+.2,'pink',56)
        label(960,860,'weights',cue(0,'weights'),'gray',48); return
    o,s,p=cue(1,'And one way'),cue(1,'When a word'),cue(1,'could take'); K=[2,3,1,6]
    for r,k in enumerate(K):
        y=280+r*130; label(290,y+68,f'word {r+1}',b[1]+r*.08,sz=48,an='r')
        for i in range(6):
            on=i<k; q=b[1]+.1 if on else b[1]+.4
            with al(ez(q)): box(330+i*150,y,136,104,P['pink' if on else 'gray'][0],P['pink' if on else 'gray'][1],4 if on else 3,10,None if on else [10,8])
            if not on:
                with al(ez(p+(i-k)*.25+r*.15)): box(330+i*150,y,136,104,P['blue'][0],P['blue'][1],4,10)
    label(1290,420,'not tested',cue(1,"wasn't"),'red',58,'l'); label(1290,560,'a word from',p,'blue',50,'l',540); label(1290,625,'another text',p+.1,'blue',50,'l',540)
def s16(b):
    t=[.3,cue(0,'The rule'),cue(0,'And a group'),cue(0,'So count')]
    for i,(q,c) in enumerate((('a low average isn’t less work','orange'),('the rule often waits until the end','red'),('a group waits for its slowest word','blue'),('count the loops that really run','green'))): bx(260,240+i*152,1400,126,q,c,54,None,t[i])
    label(960,895,'arxiv.org/abs/2610.32246',t[3]+.8,TEAL,40)
