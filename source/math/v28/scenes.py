import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one picture all the way through: bars and the dashed line of their average. blue = question, orange = the model, yellow = average and spread, green = right or above, red = wrong or below, purple = the program that checks
META={'s00':(-1,'','Title'),'s01':(0,'The idea','Better than the class?'),'s02':(1,'Checkable rewards','Who gives the points?'),'s03':(1,'The group','Four tries at one question'),'s04':(1,'The group','One right, or all'),'s05':(2,'The spread','All groups on one scale'),'s06':(2,'Compared with PPO','No second network'),'s07':(3,'Section 2','How DeepSeek-R1-Zero learned'),'s08':(4,'In short','What to remember')}
FIG={'s07':'Drawn from Figure 3'}
CH=['The idea','The rule','A closer look','In the paper','In short']
def mark(x,y,ok,t,k=1.0):
    c=TX['out' if ok else 'err']
    if ok: line([(x-22*k,y),(x-5*k,y+18*k),(x+24*k,y-22*k)],c,9*k,ez(t,.3))
    else: line([(x-20*k,y-20*k),(x+20*k,y+20*k)],c,9*k,ez(t,.3)); line([(x+20*k,y-20*k),(x-20*k,y+20*k)],c,9*k,ez(t+.1,.3))
def net(X,Y,t,k=1.0,c='w'):
    "a small network of dots"
    L=[[(X+(j-1)*110*k,Y+(i-(n-1)/2)*82*k) for i in range(n)] for j,n in enumerate((3,4,3))]
    with al(ez(t)):
        for a,b_ in zip(L,L[1:]): [line([p,q],P[c][1],3) for p in a for q in b_]
        for a in L: [dot(*p,21*k,TX[c]) for p in a]
def dash(x0,x1,y,t,c='yellow',lw=7):
    with al(ez(t)): line([(x0,y),(x1,y)],TX[c],lw,1,False,[20,14])
def s00(b):
    T(b,['Checkable rewards and GRPO:','better than your group?'],28,'Learning to reason','2501.12948','cs336.stanford.edu')
    for i,(h,c) in enumerate(((230,'out'),(90,'err'),(60,'err'),(230,'out'))): box(1240+i*145,700-h,95,h,P[c][1],None,0,8)
    line([(1210,548),(1800,548)],TX['yellow'],6,1,False,[18,13])
LOW=(30,45,20,60,40,35,50); HIGH=(90,85,80,60,95,70,80); YOU=3; sx=lambda i:245+i*205
def s01(b):
    if G_()<b[1]-.05:
        a,h,s=cue(0,'If the class'),cue(0,"If it's higher"),cue(0,'You have to'); base=770; U=4.9; q=ez(h,.9); X=sx(YOU)
        for i in range(7):
            v=lerp(LOW[i],HIGH[i],q); me=i==YOU; hh=v*U*(ez(cue(0,'60 points'),.6) if me else ez(a+.1+abs(i-YOU)*.08,.6)); person(sx(i),850,30,.1+i*.06,'in' if me else 'gray')
            box(sx(i)-55,base-hh,110,hh,P['in' if me else 'gray'][1],None,0,8)
        label(X,base-238,'60',cue(0,'60 points')+.4,BG,60); label(X,base-30,'you',cue(0,'60 points')+.4,BG,42)
        av=lerp(40,80,q); y=base-av*U; dash(150,1565,y,a+.5); label(1585,y+14,'average',a+.6,'yellow',46,'l',240)
        with al(ez(s)): line([(X,y+4),(X,base-60*U-12)],TX['err'],13,1,True)
        label(960,255,'60 is good here',a+.9,'out',52) if G_()<h else label(960,255,'60 is not good here',h+.9,'err',52)
    else:
        q,m,a,p=b[1]+.1,cue(1,'learn like'),cue(1,'and writes'),cue(1,'The answer gets'); y=510; w=cue(1,'But who')
        bx(90,y-95,330,190,'question','in',56,None,cue(1,'It gets')); arrow((430,y),(508,y),cue(1,'It gets')+.4,INK,6); net(720,y,q,1.5); label(720,y+265,'model',q+.2,'w',52)
        arrow((932,y),(1012,y),a,INK,6); page(1030,y-150,260,300,a+.2,'gray',5); label(1160,y+265,'answer',a+.4,'gray',52); arrow((1310,y),(1410,y),p,INK,6); bx(1430,y-95,400,190,'points','yellow',62,None,p+.2); label(1630,y+265,'from whom?',w,'yellow',58); pulse([(1630,y+205),(1630,y+105)],w+.3,w+1.5,TX['yellow'],14)
def carton(x,y,w,h,t):
    "a box of 12 eggs from above"
    with al(ez(t,.3)):
        box(x,y,w,h,P['gray'][0],P['gray'][1],3,10); [dot(x+w*(c+.75)/6.5,y+h*(r+.9)/2.8,w*.058,'#E9DCC3') for r in range(2) for c in range(6)]
def answer(x,y,w,h,t,st=None,ta=None,n='96',c='out',nm='the model’s answer',e='w'):
    "the model's sheet: steps, and the answer in a marked place at the bottom"
    with al(ez(t)): box(x,y,w,h,NEU,P[e][1],3,12); text(x+30,y+58,nm,38,TX[e],1)
    if st is not None: label(x+w/2,y+155,'12 eggs × 8 boxes = 96',st,INK,48)
    if ta is not None: bx(x+w/2-130,y+h-135,260,105,n,c,64,None,ta)
def s02(b):
    if G_()<b[1]-.05:
        e,m,st,an=cue(0,'Say a box'),cue(0,'How many'),cue(0,'The model writes'),cue(0,'Then it puts')
        bx(130,215,1660,105,'A box holds 12 eggs. How many are in 8 boxes?','in',50,None,e)
        for i in range(8): carton(130+(i%2)*375,360+(i//2)*132,345,112,e+.3 if i==0 else m+i*.07)
        answer(960,360,830,510,st-.2,st+.4,an+.4,c='yellow'); label(1375,718,'marked place',an+1.3,'yellow',40)
        w=cue(0,"If there")
        with until(e): page(330,360,260,300,.1,'gray',5); arrow((610,510),(710,510),.3,INK,6); bx(730,415,460,190,'program','p',62,None,.4); arrow((1210,510),(1310,510),.7,INK,6); bx(1330,415,400,190,'points','yellow',62,None,.8); label(960,775,'one right answer',w,'out',60)
    elif G_()<b[2]-.05:
        lo,co,ok,no,ch=cue(1,'The program'),cue(1,'and compares'),cue(1,'If they'),cue(1,'If not'),cue(1,"That's a check")
        answer(960,215,830,400,-1,-1,-1,c='yellow'); answer(130,215,760,400,co,None,co+.2,c='gray',nm='the solution',e='gray'); [carton(165+(i%4)*177,300+(i//4)*78,160,66,co+.1) for i in range(8)]; bx(620,700,680,115,'program: the same?','p',52,None,lo)
        path([(1375,595),(1375,757),(1312,757)],lo+.6,TX['yellow'],6); path([(510,595),(510,757),(608,757)],co+.4,MUT,6)
        label(1480,772,'yes: 1 point',ok,'out',46,'l',330); label(1480,840,'no: 0 points',no,'err',46,'l',330); label(960,900,'checkable reward',ch,'p',56)
    else:
        c,n,w,z=cue(2,'For code'),cue(2,'And nice'),cue(2,'a friendly'),cue(2,'still gets'); r=cue(2,'run tests')
        label(490,265,'code',c,'p',50); codecard(170,300,400,400,c+.1,'gray')
        for i in range(3): bx(630,315+i*130,190,100,'test','p',38,None,r+i*.2); mark(870,365+i*130,i<2,r+.5+i*.25)
        with al(ez(n)): box(1010,300,780,400,NEU,P['w'][1],3,12)
        label(1400,265,'nice words',n+.1,'w',50); label(1400,430,'What a lovely question!',n+.5,INK,54,w=720); bx(1270,545,260,105,'86','err',64,None,w+.7); mark(1590,598,0,z)
        label(1400,790,'0 points',z+.1,'err',60); q=cue(2,'So what'); [pulse([(1260,770+0*k),(560,770)],q+k*.9,q+k*.9+1.6,TX['yellow'],16) for k in (0,1)]; net(430,810,q,.62); label(620,825,'?',q+.3,'yellow',80)
X4=(480,790,1100,1410); Y0=715; U4=380
def group(V,t,c0=None,bars=None,ta=None,tv=None,lab=True,ans=None):
    "four answers: a card with the answer, a bar for its points, the dashed average of the group, and an arrow from the line to each bar"
    A=ans or [('96','96','96','96')[i] if v>.5 else ('88','20','86','98')[i] for i,v in enumerate(V)]; m=sum(V)/4; ya=Y0-m*U4
    line([(330,Y0),(1560,Y0)],MUT,4,ez(t[0] if bars is None else bars))
    for i,v in enumerate(V):
        c='out' if v>.5 else 'err'; q=t[i] if bars is None else bars+i*.15; bx(X4[i]-115,Y0+30,230,105,A[i],c if G_()>q else 'gray',58,None,t[i]); h=max(6,v*U4*ez(q,.5))
        with al(ez(q,.3)): box(X4[i]-75,Y0-h,150,h,mix(BG,P[c][1],.5),P[c][1],3,8)
        if ta is not None:
            y=Y0-v*U4
            with al(ez(ta+i*.15)):
                if abs(y-ya)>14: line([(X4[i],ya),(X4[i],y+(12 if y<ya else -12))],TX[c],14,1,True)
    if tv is not None: dash(330,1560,ya,tv); label(1580,ya+14,'average',tv+.2,'yellow',44,'l',230)
    if lab: label(300,Y0-U4+16,'1 point',(t[0] if bars is None else bars)+.2,'gray',40,'r',210); label(300,Y0+12,'0 points',(t[0] if bars is None else bars)+.2,'gray',40,'r',210)
OLD=[-1]*4
def s03(b):
    f=cue(0,"So the model answers"); r=cue(0,'Two are right'); av=cue(1,'Now draw'); up,dn=cue(1,'The right'),cue(1,'The wrong'); ad=cue(2,'The distance'); mo,le=cue(2,'Answers above'),cue(2,'Answers below')
    group((1,0,0,1),[.1]+[f+.7+i*.45 for i in range(3)],bars=r,tv=av+.3,ta=ad)
    if G_()<b[1]-.05:
        with until(f+.2): label(960,520,'one answer alone?',.2,'yellow',64); pulse([(480,730),(480,560),(640,500)],.6,2.4,TX['yellow'],14)
        label(960,265,'the same question, four tries',f+.2,'in',50)
    elif G_()<b[2]-.05:
        label(960,265,'compare with the group',av,'yellow',50)
        for i in (0,3): pulse([(X4[i]-105,Y0-10),(X4[i]-105,Y0-U4)],up,up+1.3,TX['out'],14)
        for i in (1,2): pulse([(X4[i],Y0-U4/2),(X4[i],Y0-12)],dn,dn+1.3,TX['err'],14)
    elif G_()<b[3]-.05: label(960,265,'distance to the line = advantage',ad,'yellow',50); label(945,430,'more likely',mo,'out',50,w=420); label(945,650,'less likely',le,'err',50,w=0) if 0 else label(945,905,'less likely',le,'err',50)
    else: label(960,265,'and if only one is right?',b[3]+.2,'yellow',50)
def s04(b):
    d=ez(.3,.9); a1,w1=cue(1,'And if all'),cue(1,"It's the same"); q=ez(a1+.2,.8); w=ez(w1+.2,.8)
    V=[1-w]+[lerp(0,1,q)*(1-w) if i<3 else lerp(1-d,1,q)*(1-w) for i in (1,2,3)]
    if G_()>=b[2]-.05: k=ez(b[2]+.2,.8); o=cue(2,'But one group'); r=ez(o,.7)*(1-ez(o+1.6,.7))+ez(o+3.2,.7); V=[k,0,0,k*(1-r)]
    group(V,OLD,ta=-1,tv=-1)
    if G_()<a1-.05: label(960,265,'only one is right: the average drops',.3,'yellow',50); label(610,440,'big push up',cue(0,'so it gets'),'out',48,'l',500); label(1255,480,'small push down',cue(0,'Each wrong'),'err',48); w_=cue(0,'Each wrong')+2; [pulse([(X4[0]+95,Y0-U4*.25),(X4[0]+95,Y0-U4)],w_+k,w_+k+1.5,TX['out'],15) for k in (0,1.8)]
    elif G_()<w1-.05: label(960,265,'all right: nothing to learn',cue(1,'Then nobody'),'gray',50)
    elif G_()<b[2]-.05: label(960,265,'all wrong: nothing to learn',w1+.4,'gray',50)
    else: label(960,265,'some work, others don’t',b[2]+.2,'out',50)
def sticks(X,D,sd,t,q,band,u=150,y=560):
    "four distances from the average. q 0..1: how far they are already divided by the spread"
    k=lerp(1,1/sd,q); H=sd*k*u
    with al(ez(band)): box(X-330,y-H,660,2*H,mix(BG,P['yellow'][1],.24),None,0,8)
    dash(X-350,X+350,y,t)
    z=cue(0,'how far')
    with al(ez(z)): line([(X,y-4),(X,y-H+8)],TX['yellow'],8,ez(z,.6),True); line([(X,y+4),(X,y+H-8)],TX['yellow'],8,ez(z+.6,.6),True)
    [pulse([(X-300,y-H),(X+300,y-H)],z+1.4,z+3.2,TX['yellow'],13)]
    for i,d in enumerate(D):
        c='out' if d>0 else 'err'; h=abs(d)*k*u
        with al(ez(t+.3+i*.1)): x=X-240+i*160; box(x-38,y-h if d>0 else y,76,h,P[c][1],None,0,6)
def s05(b):
    s,dv=cue(0,'The yellow'),cue(1,'So every'); q=ez(dv+.6,1.4); f=b[2]
    sticks(520,(.75,-.25,-.25,-.25),.433,.2,q,s); sticks(1400,(.5,-.5,-.5,.5),.5,.8,q,s+.3)
    label(520,265,'one right',.4,INK,48); label(1400,265,'two right',1.0,INK,48)
    if G_()<b[1]-.05: label(960,790,'yellow band: the spread',s+.2,'yellow',48); label(960,860,'not the same in both',cue(0,"It's not"),INK,44)
    elif G_()<f-.05: formula(790,[('advantage','out'),'=',('distance','gray'),'÷',('spread','yellow')],dv,100,50,every=.4); label(960,500,'same size',cue(1,'Now both'),'yellow',42,w=195); al2=cue(1,'All groups'); [pulse([(x0,560),(x0+660,560)],al2+k,al2+k+1.6,TX['yellow'],15) for x0 in (190,1070) for k in (0,1.9)]
    else: y=820; pol=cue(2,'The policy'); w=cue(2,'So what'); net(1560,845,pol,.55); label(1640,860,'policy',pol+.2,'w',44,'l',190); [pulse([(190,560),(850,560)],w+k,w+k+1.3,TX['yellow'],14) for k in (0,1.2)]; [pulse([(1070,560),(1730,560)],w+k,w+k+1.3,TX['yellow'],14) for k in (0,1.2)]; label(960,820,'GRPO',cue(2,'GRPO'),'yellow',78); label(960,890,'Group Relative Policy Optimization',cue(2,'group relative'),INK,48)
def s06(b):
    n,g,big=cue(0,'Instead, a second'),cue(0,'guesses how'),cue(0,'But that'); y0=770; one=G_()<b[1]-.05; no=cue(1,"you don't"); av=cue(1,'The average'); pr=cue(1,'The price')
    label(500,265,'PPO',.6,'p',54); line([(960,300),(960,840)],LINE,4,ez(.3))
    line([(640,y0),(880,y0)],MUT,4,ez(.8)); o=cue(0,"doesn't use")
    with al(ez(o+.2)): box(700,y0-380,120,380,mix(BG,P['out'][1],.5),P['out'][1],3,8)
    label(760,y0+52,'one answer',o+.3,'gray',42,w=300)
    with al(1 if one else 1-.65*ez(no)): net(300,500,n,1.15,'p'); label(300,705,'second network',n+.3,'p',42,w=400); label(300,770,'as big as the model',big+.5,'err',40,w=400); arrow((455,500),(600,500),g,TX['yellow'],6); dash(620,890,500,g+.4); label(530,460,'guess',g+.3,'yellow',42,w=160)
    [pulse([(440,500),(880,500)],big+1.2+k,big+2.6+k,TX['yellow'],15) for k in (0,1.7)]
    if not one:
        strike(140,360,330,290,no+.2); h=b[1]+.1; label(1400,265,'GRPO',h,'yellow',54); line([(1050,y0),(1700,y0)],MUT,4,ez(h))
        for i,v in enumerate((1,0,0,1)):
            c='out' if v else 'err'
            with al(ez(h+.2+i*.1)): H=max(6,380*v); box(1080+i*155,y0-H,120,H,mix(BG,P[c][1],.5),P[c][1],3,8)
        label(1372,y0+52,'a group of answers',h+.4,'gray',42); dash(1050,1700,y0-190,av); label(1372,y0-215,'average',av+.2,'yellow',42,w=280)
        label(890,905,'the price: many answers',pr,'err',48,'r'); [page(960+k*68,858,56,66,cue(1,'to answer every')+k*.22,'gray',3,k) for k in range(12)]; q=cue(1,'Who does'); pulse([(1050,580),(1700,580)],q,q+1.8,TX['yellow'],15)
    else: label(1400,540,'no group, no average',cue(0,'So it has'),'gray',52,w=760)
Y7=(265,395,525,715); 
def s07(b):
    "the GRPO row of Figure 3, with the program of Section 2.2 as the judge"
    an=cue(0,'and writes'); pr=cue(1,'A program'); r1,r2=cue(1,'Is the result'),cue(1,'And is the'); cm,ad=cue(2,'Then the answers'),cue(2,'and each one'); net_=cue(3,"they don't"); tr=cue(3,'They saw'); z=cue(0,'One of their'); q=cue(0,'It gets a'); mid=520
    label(190,265,'R1-Zero',z,'w',46,w=300); net(190,mid,.1,.8); label(190,mid+165,'model',.3,'w',42)
    bx(80,760,220,95,'question','in',42,None,q); arrow((190,750),(190,mid+185),q+.3,TX['in'],6)
    OKS=((1,1),(0,1),(1,0),(1,1)); P_=[sum(o) for o in OKS]; mean=sum(P_)/4
    for i,y in enumerate(Y7):
        arrow((300,mid),(425,y+45),an+i*.15,MUT,5); page(440,y-8,150,106,an+.2+i*.15,'gray',3,i)
        arrow((605,y+45),(680,y+45),pr+.2,MUT,5)
        mark(790,y+45,OKS[i][0],r1+.4+i*.12); mark(980,y+45,OKS[i][1],r2+.4+i*.12)
        arrow((1080,y+45),(1160,y+45),cm+i*.08,MUT,5)
        d=P_[i]-mean; c='out' if d>0 else 'err'; arrow((1420,y+45),(1500,y+45),ad+i*.08,MUT,5)
        with al(ez(ad+.2+i*.15)): line([(1570,y+85),(1570,y+5)] if d>0 else [(1570,y+5),(1570,y+85)],TX[c],12,1,True); 
        label(1615,y+60,'more likely' if d>0 else 'less likely',ad+.3+i*.15,c,38,'l',220)
    label(515,680,'…',an+.8,'gray',60); label(515,880,'16 answers',an+.9,'gray',42)
    with al(ez(pr)): box(695,230,375,600,None,P['p'][1],4,16)
    label(882,880,'program' if G_()<net_ else 'program, no network',pr+.2,'p',46,w=415); label(790,680,'result',r1+.2,'p',38,w=180); label(980,680,'marks',r2+.2,'p',38,w=180)
    bx(1175,230,235,600,'compare','yellow',46,None,cm); label(1690,880,'advantage',ad+.5,'yellow',46)
    R_=[(695,830),(695,230),(1070,230),(1070,830),(695,830)]; pulse(R_,net_,net_+3,TX['yellow'],15); pulse(R_,tr+.3,tr+3.6,TX['yellow'],15)
def s08(b): short([('a program checks each answer','p',.2),('the same question, many tries','in',cue(0,'The model tries')),('better than the group: more likely','out',cue(0,'Better than')),('worse than the group: less likely','err',cue(0,'Worse means'))])
