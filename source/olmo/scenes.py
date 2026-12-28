import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('pink','#4A2136','#F0529C','#FF9CC8'); color('teal','#17393D','#4C9AA0','#8FD0D4'); color('beige','#3B352A','#CDBB95','#E8DABB')   # as in the paper: pink = Olmo, teal = finished models, beige = the steps on the way
CH=['1 Introduction','2 The six steps','3 Base model','4 Learning to think','Results','Conclusion']
kit.SEC={0:'#DDE1E8',1:TX['beige'],2:TX['teal'],3:TX['pink'],4:TX['yellow'],5:TX['green']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','More than the finished model'),'s02':(1,'Section 2','Six steps'),'s03':(2,'Section 3.4','Step 1: cleaning the web'),'s04':(2,'Section 3.4','Step 1: picking the text'),'s05':(2,'Section 3.5','Step 2: mid-training'),'s06':(2,'Section 3.5','Small tests first'),'s07':(2,'Sections 3.5, 6.2','A short step that helps twice'),'s08':(2,'Section 3.6','Step 3: longer texts'),
's09':(3,'Section 4.2','Step 4: learning from examples'),'s10':(3,'Section 4.3','Step 5: learning the difference'),'s11':(3,'Section 4.4','Step 6: practice with rewards'),'s12':(3,'Section 4.4','Better than average?'),'s13':(3,'Section 4.4','Skip what teaches nothing'),'s14':(3,'Section 4.4','Don’t wait for the longest one'),'s15':(4,'Results','Progress, step by step'),'s16':(4,'Cost','Eight weeks of work'),'s17':(4,'Limits','What isn’t perfect'),'s18':(5,'Summary','In short')}
FIG={'s02':'Drawn from Figure 2','s03':'Numbers: Section 3.4.1','s04':'Figure 10, Table 4','s05':'Table 5','s06':'Drawn from Figure 11','s07':'Table 13, Figure 25','s08':'Table 11','s09':'Table 17','s10':'Table 21','s11':'Drawn from Figure 16','s12':'Drawn from Equation 2','s13':'Code: open-instruct','s14':'Drawn from Figure 17','s15':'Table 14, Section 4.1','s16':'From Section 2.4','s17':'Table 1, Sections 2.3, 2.4'}
G_=lambda:kit.G.T
ST=['pretraining','mid-training','longer texts','examples','comparing','practice']
def six(y,h,t,lit=None,x=90,W=1740,sz=34):
    w=(W-5*30)/6
    for i,s in enumerate(ST): bx(x+i*(w+30),y,w,h,s,('teal' if i<3 else 'pink') if lit is None or i in lit else 'gray',sz,None,t[i] if isinstance(t,list) else t+i*.12)
XX=lambda i:90+i*295
def upto(t): return al(1-ez(t-.3,.3))
def glow(x,y,w,h,t,c='yellow'):
    with al(ez(t)): box(x,y,w,h,None,TX[c],5,14)
def top(k):
    "the six steps, small, at the top of every step's slide: the current one is lit"
    for i,s in enumerate(ST):
        on=i==k; c=('teal' if i<3 else 'pink') if on else 'gray'
        with al(1 if on else .55): box(XX(i),182,265,50,P[c][0],P[c][1],4 if on else 2,10); text(XX(i)+132,216,s,28,INK,1 if on else 2,an='c')
def cake(x,y,t,k=1.0):
    "a cake on a plate, x = center, y = plate"
    with al(ez(t,.3)):
        box(x-170*k,y,340*k,16*k,P['gray'][1],None,0,8)
        for i,c in enumerate(('#8A5A33','#F2DDB8','#8A5A33','#F0529C')): box(x-130*k,y-(i+1)*46*k,260*k,44*k,c,None,0,6)
        for i in range(5): dot(x+(-100+i*50)*k,y-196*k,13*k,'#E5484D')
def icon(i,cx,y,t):
    "a small picture for each step, about 200 wide, y = bottom"
    if i==0: pile(cx-85,y-90,70,90,7,t,.06,'teal')
    if i==1:
        page(cx-45,y-120,90,120,t,'teal'); 
        with al(ez(t+.3)): dot(cx+50,y-112,26,P['green'][1]); line([(cx+38,y-112),(cx+47,y-102),(cx+63,y-122)],BG,6)
    if i==2: page(cx-40,y-170,80,170,t,'teal',9)
    if i==3: page(cx-95,y-120,80,120,t,'gray'); arrow((cx-8,y-60),(cx+16,y-60),t+.2,INK,5); page(cx+22,y-120,80,120,t+.3,'pink')
    if i==4: page(cx-95,y-120,80,120,t,'green'); page(cx+20,y-120,80,120,t+.2,'red',seed=2)
    if i==5:
        for j,c in enumerate(('green','red','green')):
            with al(ez(t+j*.12)): dot(cx-70+j*70,y-60,29,P[c][1]); (line([(cx-83+j*70,y-59),(cx-73+j*70,y-48),(cx-55+j*70,y-73)],BG,7) if c=='green' else (line([(cx-12,y-72),(cx+12,y-48)],BG,7),line([(cx+12,y-72),(cx-12,y-48)],BG,7)))
def s00(b):
    title_slide(b[0],['Olmo 3'],['A fully open model,','with every step shared'],'Olmo Team','Allen Institute for AI and University of Washington  ·  December 2025',[('Paper','arxiv.org/abs/2512.13961'),('Code','github.com/allenai/open-instruct')])
    for i in range(6): box(1370+i*70,640-i*62,62,62+i*62,P['teal' if i<3 else 'pink'][0],P['teal' if i<3 else 'pink'][1],4,8)
def recipe(x,y,w,h,t,c='yellow'):
    page(x,y,w,h,t,c,7)
def s01(b):
    r,m,f,n=cue(0,"but you don't"),cue(0,'Many open'),cue(0,'You get the'),cue(0,'but not how')
    if G_()<b[1]-.05:
        cake(480,700,.1,1.35); label(480,800,'the cake',.3,INK,46)
        with al(ez(r)): box(1150,380,300,330,None,MUT,4,12,[14,12])
        label(1300,585,'?',r,'yellow',110); label(1300,800,'no recipe',r+.3,'yellow',46)
        label(480,870,'= the finished model',f,'teal',44); label(1300,870,'= how it was made',n,'gray',44); pulse([(700,560),(1130,560)],n+.6,n+2.2,TX['yellow'],14)
    else:
        w=cue(1,'the whole'); a,c,d=cue(1,'the texts'),cue(1,'the code'),cue(1,'a copy'); g,ch,go,q=cue(1,'go back'),cue(1,'change it'),cue(1,'go on'),cue(1,"whole way has")
        cake(330,640,b[1]-.3,1.0); recipe(560,400,200,250,w); label(440,740,'with the recipe',w+.2,'yellow',44)
        for i,(s,t,k) in enumerate((('texts',a,'beige'),('code',c,'beige'),('copies of the model',d,'teal'))): bx(940,290+i*130,480,105,s,k,46,None,t)
        for i in range(6):
            with al(ez(d+.4+i*.1)): cx=300+i*264; box(cx-60,770,120,90,P['teal' if i<3 else 'pink'][0],P['teal' if i<3 else 'pink'][1],4,10); (arrow((cx+68,815),(cx+196,815),d+.5+i*.1,MUT,5) if i<5 else None)
        glow(300+2*264-72,758,144,114,g); path([(1620,750),(1620,700),(828,700),(828,750)],g,TX['yellow'],6)
        with al(ez(ch)): box(828-60,770,120,90,P['yellow'][0],P['yellow'][1],5,10)
        pulse([(828,815),(1620,815)],go,go+2,INK,16); pulse([(300,815),(1620,815)],q+.2,q+2.2,TX['yellow'],16)
def s02(b):
    T=[cue(0,'First it reads'),cue(0,'then picked'),cue(0,'then long'),cue(1,'It copies'),cue(1,'It compares'),cue(1,'it practices')]; g=cue(0,"In the first"); q=cue(1,'So how')
    for i,s in enumerate(ST):
        x=XX(i); c='teal' if i<3 else 'pink'
        with al(ez(.1+i*.12)): box(x,480,265,130,None,P[c][1],3,12,[12,10])
        icon(i,x+132,450,T[i]); bx(x,480,265,130,s,c,40,None,T[i])
        if i: arrow((x-27,545),(x-3,545),T[i],MUT,5)
    for k,(s,c,t) in enumerate((('reading','teal',g),('thinking','pink',b[1]+.2))):
        x=XX(3*k); line([(x,660),(x+855,660)],P[c][1],8,ez(t,.8)); label(x+427,735,s,t,c,58)
    glow(XX(0)-12,250,289,372,q+.4); pulse([(XX(0),660),(XX(2)+265,660)],cue(0,'guess'),cue(0,'guess')+2.4,INK,14)
    note('The paper calls steps 4 to 6 SFT, DPO and RL.')
def s03(b):
    top(0); sp,sh,en,go=cue(0,'Many are'),cue(0,'or far'),cue(0,'or not in'),cue(0,'Those go'); c,g,l,q=cue(1,'are copies'),cue(1,'So the copies'),cue(1,'Only a small'),cue(1,"But not every")
    R=random.Random(4); O=list(range(253)); R.shuffle(O); K=set(O[:39]); F_=set(O[:10]); k0=ez(.1,1.0)
    for i in range(253):
        x,y=90+(i%23)*52,285+(i//23)*51; r=(i%23+i//23)/33
        if k0*1.2<r: continue
        a=ez(go+r*.8,.4) if i not in K else 0; z=ez(g+r*.8,.4) if i in K and i not in F_ else 0; f=ez(l+r*.6,.4) if i in F_ else 0; bad=(ez(sp,.3) if i%3==0 else ez(sh,.3) if i%3==1 else ez(en,.3)) if i not in K else 0
        col=mix('#4A5262','#8A4A46',bad) if i not in K else mix(mix('#4A5262',P['beige'][1],ez(go+.6,.5)),'#4DB8BE',f)
        with al(1-.88*max(a,z)): box(x,y,42,41,col,None,0,6)
    X=1330
    for i,(n,s,t,k) in enumerate((('web pages','253 billion',.5,'gray'),('cleaned','39 billion',go+1.0,'beige'),('no copies','9.7 billion',l+.4,'teal'))): label(X,360+i*195,n,t,k,44,'l'); label(X,425+i*195,s,t+.2,k,60,'l')
    for s,t in (('spam',sp),('too short',sh),('not English',en)):
        n=('spam','too short','not English').index(s)
        with upto(go+.9): label(90+n*330,900,s,t,'red',44,'l')
    glow(X-24,680,460,165,q+.2); 
    with al(1): label(90,900,'one square: a billion pages',go+1.0,'gray',38,'l')
    pulse([(90,868),(1270,868)],c,c+1.6,TX['beige'],12); pulse([(90,868),(1270,868)],q+.9,q+3.6,TX['yellow'],13)
def s04(b):
    top(0)
    if G_()<b[1]-.05:
        tp,sc,lo,hi=cue(0,'a topic'),cue(0,'a score'),cue(0,'The poorest'),cue(0,'the best ones'); C_=['blue','orange','purple','orange','blue','purple','blue','orange','purple','blue']; N=[0,0,0,0,1,1,1,2,3,7]
        for i in range(10):
            x=120+i*170
            with al(1-.75*ez(lo+.1*i,.4) if N[i]==0 else 1):
                page(x,470,105,140,.1+i*.05,'gray',seed=i)
                with al(ez(tp+i*.05)): box(x,470,105,30,P[C_[i]][1],None,0,6)
                with al(ez(sc+i*.05)): box(x,680,105*(.15+.09*i),26,P['green'][1],None,0,8)
            if N[i]==0: strike(x-14,470,133,140,lo+.2+i*.1)
            for j in range(1,N[i]): page(x+j*5,470-j*22,105,140,hi+.2+j*.12,'green',seed=i)
        label(90,440,'topic',tp,'blue',42,'l'); label(90,770,'quality',sc,'green',42,'l'); label(420,850,'left out',lo+.4,'red',46); label(1665,850,'several times',hi+.4,'green',46,w=300); pulse([(120,730),(1750,730)],hi+1.4,hi+3.4,TX['green'],14); note('A sketch after the example in Figure 10.')
    else:
        n,m,w,q=cue(1,'millions'),cue(1,'turned into'),cue(1,'most of it'),cue(1,"A few special"); 
        for i in range(5): page(110+i*24,300-i*6,120,160,n+i*.1,'pink',seed=i)
        label(362,400,'papers',n+.3,'pink',46,'l'); arrow((590,385),(700,385),m,INK,6); page(730,295,300,180,m+.3,'gray',6); label(1070,400,'plain text',m+.4,INK,46,'l')
        f=cue(1,'In the final'); X=90
        for (s,v,p_,c,t) in (('web pages',76.1,'76%','gray',w),('papers',13.6,'14%','pink',f+.3),('code',6.9,'7%','teal',f+.6),('',3.4,'3%','beige',f+.9)):
            W_=1740*v/100
            with al(ez(t)): box(X,600,W_-6,140,P[c][0],P[c][1],4,8)
            if s: label(X+W_/2-3,660 if W_>200 else 690,s,t+.1,INK,42 if W_>200 else 36,w=W_-20)
            label(X+W_/2,(715 if W_>200 else 800),p_,t+.2,c,42 if W_>200 else 40,w=200); X+=W_
        label(1826,870,'3%: math pages and more papers',f+1.2,'beige',36,'r',760); glow(1830-59-126,586,190,168,q+.6); pulse([(90,575),(1820,575)],q+.2,q+2.4,TX['yellow'],14)
def s05(b):
    top(1); tk,tw_,n,ti=cue(0,'counted in'),cue(0,'words, or'),cue(0,'Next to'),cue(0,'this step'); q=cue(1,'How does')
    words(900,270,['think','ing',' ','cake','s'],tw_,'beige',150,66) if False else None
    for i,(s,c) in enumerate((('the','beige'),('model','beige'),('think','yellow'),('s','yellow'))): bx(520+i*(215),262,200 if i<3 else 90,76,s,c,42,None,tk+i*.25)
    label(90,318,'a text, in tokens',tk,'gray',42,'l') 
    label(90,430,'step 1',.2,'teal',44,'l')
    with al(ez(.3)): box(90,455,1740*ez(.3,1),80,P['teal'][1],None,0,8); 
    label(960,510,'5,930 billion tokens',n,BG,44)
    label(90,615,'step 2',ti,'pink',44,'l')
    with al(ez(ti)): box(90,640,29,80,P['pink'][1],None,0,4)
    label(145,697,'100 billion',ti+.2,'pink',46,'l'); pulse([(104,740),(104,560)],ti+.8,ti+2,INK,12)
    for i,(s,w) in enumerate((('math','math,'),('code','code,'),('questions, answers','or questions'),('thinking','And some'))): bx(90+i*445,770,405,120,s,'pink',44,None,cue(1,w))
    pulse([(90,752),(1830,752)],q,q+2.2,TX['yellow'],13)
def s06(b):
    top(1); t,x1,u,x2=cue(0,"One copy"),cue(0,'mixed with'),cue(0,'Another copy'),cue(0,'only web')
    for r,(tt,c1,x,n) in enumerate(((t,'pink',x1,'copy 1'),(u,'gray',x2,'copy 2'))):
        y=275+r*225; bx(1010,y,250,130,n,'teal',48,None,tt); 
        for k in range(4): page(110+k*100,y,85,130,(tt+.5 if r==0 else x)+k*.1,c1,seed=k); page(540+k*100,y,85,130,x+k*.1+.2*r,'gray',seed=k+5)
        arrow((955,y+65),(1000,y+65),x+.6,INK,6)
    label(310,466,'new texts',t+.8,'pink',42); label(730,466,'web pages',x1+.3,INK,42)
    v,w,z,q=cue(1,'Does the first'),cue(1,'Then the new'),cue(1,'the whole mix'),cue(1,"You'd hardly"); path([(1270,340),(1360,340),(1360,435),(1420,435)],v,TX['green'],6); path([(1270,565),(1360,565),(1360,465),(1420,465)],v,MUT,6,False); bx(1430,375,390,150,'better?','yellow',52,None,v+.2)
    arrow((1625,530),(1625,690),w,TX['green'],8)
    with al(ez(w+.3)): box(1430,700,390,190,P['green'][0],P['green'][1],4,14); text(1625,870,'the big mix',42,INK,1,an='c')
    for k in range(7): page(1455+k*49,722,42,80,w+.4+k*.07,'pink' if k in(2,5) else 'gray',seed=k)
    bx(850,735,420,120,'test it all again','yellow',44,None,z+.2); arrow((1418,795),(1285,795),z,TX['yellow'],8); pulse([(1625,540),(1625,700)],w+1,w+2.2,INK,14); pulse([(1420,795),(1060,795),(1060,700)],z+1,z+2.6,INK,13)
    arrow((840,795),(740,795),q,TX['yellow'],8); label(560,820,'stronger?',q+.2,'yellow',54,w=330); pulse([(1270,795),(560,795)],q+.8,q+2.4,TX['yellow'],14)
def s07(b):
    if G_()<b[1]-.05:
        top(1); m,c=cue(0,'math'),cue(0,'code')
        for k,(X,n,V,t) in enumerate(((180,'math',(48.4,69.7),m),(1030,'code',(29.8,39.7),c))):
            label(X+290,310,n,.2+k*.3,INK,50); line([(X,810),(X+600,810)],MUT,4,ez(.2+k*.3))
            for i,v in enumerate(V):
                x=X+50+i*270; T_=(.6+k*.3,t)[i]; h=v*5.7; k_=('gray','pink')[i]
                with al(ez(T_)): box(x,810-h*ez(T_,.7),210,h*ez(T_,.7),P[k_][1],None,0,10)
                label(x+105,810-h-18,f'{v}',T_+.3,k_,50); label(x+105,868,('before','after')[i],T_,INK,42)
        glow(488,810-69.7*5.7-80,234,69.7*5.7+84,c+.9); glow(1338,810-39.7*5.7-80,234,39.7*5.7+84,c+1.5); note('Scores of the base model with 32 billion weights, before and after mid-training.')
    else:
        top(1); fe,la,ch=cue(1,'too few'),cue(1,'Later'),cue(1,"it didn't")
        for r,(n,c,k,t) in enumerate((('enough','green',6,b[1]+.8),('too few','red',1,fe))):
            y=290+r*230
            for j in range(k): page(300+j*52,y,46,120,t+j*.1,c,seed=j)
            label(90,y+78,n,t,c,46,'l',200); arrow((660,y+60),(760,y+60),la+r*.2,INK,6); bx(775,y,330,120,'practice','gray',46,None,la+r*.2+.1); arrow((1120,y+60),(1220,y+60),ch+r*.3,INK,6); bx(1235,y,580,120,('checks its answers','doesn’t check')[r],c,46,None,ch+r*.3+.1)
        label(300,258+20,'',.1); z=b[2]; label(90,790,'room for thinking',z+.3,'yellow',46,'l')
        with al(ez(z+.3)): box(560,735,1255,90,None,TX['yellow'],5,12)
        box(570,745,1235*ez(z+.8,2.4),70,P['pink'][1],None,0,8); label(1690,895,'how much?',cue(2,'How much'),'yellow',46,w=300)
def s08(b):
    top(2); e,bk=cue(0,'Step three'),cue(0,"more like"); 
    def blk(x,y,t,c):
        for j in range(12): page(x+(j%6)*31,y+(j//6)*52,27,47,t+j*.03,c,3,j)
    label(90,340,'before',.1,'gray',44,'l'); blk(330,280,.3,'gray'); label(550,345,'8,192 tokens',.8,'gray',44,'l'); label(90,480,'step 3',e,'teal',44,'l')
    for i in range(8): blk(330+(i%4)*200,420+(i//4)*115,e+.2+i*.15,'teal')
    label(1180,540,'65,536 tokens',e+1.4,'teal',48,'l',480); glow(318,408,812,238,bk); label(1180,610,'a short book',bk+.2,'yellow',46,'l')
    lg,th,mo,q=cue(1,'long documents'),cue(1,'only a third'),cue(1,'With more'),cue(1,'Now it has')
    label(90,775,'the mix',b[1],INK,44,'l')
    with al(ez(lg)): box(330,715,500,95,P['teal'][0],P['teal'][1],4,10)
    label(580,777,'long texts',lg,INK,44)
    with al(ez(th)): box(840,715,970,95,P['gray'][0],P['gray'][1],4,10)
    label(1325,777,'the mix from step 2',th+.2,INK,44); label(580,865,'34%',th,'teal',44); label(1325,865,'66%',th+.4,'gray',44); pulse([(840,700),(1300,700),(840,700)],mo,mo+2.4,TX['red'],15); pulse([(XX(2)+132,240),(XX(3)+132,240)],q,q+1.6,TX['pink'],15); glow(XX(3)-6,176,277,62,q+1.2,'pink')
def s09(b):
    top(3); e,qn,th,an=cue(0,'more than two'),cue(0,'a question'),cue(0,'the thinking'),cue(0,'and the answer'); w,q=cue(1,'write down'),cue(1,"Even more examples")
    pile(120,395,150,200,9,.2,.08,'pink'); 
    with al(ez(e)): text(130,655,'2.3 million',46,TX['pink'],1); text(130,708,'examples',42,INK,2)
    arrow((420,470),(500,470),qn-.4,MUT,6)
    for i,(s,c,l,t) in enumerate((('question','gray','What is 12 × 15?',qn),('thinking','pink','10 × 15 = 150,  2 × 15 = 30,  so 180',th),('answer','green','180',an))):
        y=280+i*130
        with al(ez(t)): box(520,y,800,112,P[c][0],P[c][1],4,12); text(545,y+70,s,38,TX[c],1); text(760,y+70,l,fit(l,535,42),INK,2)
    arrow((1335,470),(1425,470),b[1],TX['pink'],8); bx(1440,390,380,160,'Olmo 3','pink',56,None,b[1]+.2)
    path([(1630,560),(1630,790),(1330,790)],w,TX['pink'],8)
    page(520,700,800,180,w+.3,'pink',4); label(490,805,'own thinking',w+.4,'pink',44,'r',380); 
    for k in range(3): pulse([(400,470),(1630,470),(1630,790),(1330,790)],w+.9+k*.7,w+3.2+k*.7,INK,13)
    for k in range(5): pulse([(200,320),(1440,320),(1500,390)],q+.2+k*.25,q+1.8+k*.25,TX['yellow'],13)
    note('The question is only an example.')
def s10(b):
    top(4)
    if G_()<b[1]-.05:
        m,f,g=cue(0,'more good'),cue(0,'the score fell'),cue(0,'Their guess')
        label(90,320,'score before',.1,'gray',44,'l'); 
        with al(ez(.3)): box(420,270,703*1.4*ez(.3,.7),90,P['gray'][1],None,0,8)
        label(1430,332,'70.3',.7,'gray',54,'l'); bx(1300,430,500,130,'another model','green',44,None,m); 
        for k in range(8): page(480+k*95,430,80,130,m+.4+k*.12,'green',seed=k)
        arrow((1290,495),(1240,495),m+.3,TX['green'],7); label(90,510,'more to copy',m+.2,'green',44,'l')
        label(90,680,'score after',f,'red',44,'l')
        with al(ez(f)): box(420,630,645*1.4*ez(f,.8),90,P['red'][1],None,0,8)
        label(1350,692,'64.5',f+.5,'red',54,'l'); label(960,845,'weaker than what it had already seen?',g+.6,'yellow',48); pulse([(480,585),(1230,585)],g+.3,g+2.4,TX['yellow'],14); pulse([(1230,585),(480,585)],g+2.6,g+4.8,TX['yellow'],14)
    else:
        p,d=cue(1,"there's a poor"),cue(1,'Now the model'); u=cue(2,'the score goes'); q=cue(2,"It can also")
        for r,(n,s,c,t) in enumerate((('good answer','large model','green',b[1]+.3),('poor answer','much smaller model','red',p))):
            y=280+r*300; 
            for k in range(3): page(110+k*110,y,95,150,t+k*.1,c,seed=k+r)
            label(470,y+66,n,t+.2,c,50,'l'); label(470,y+124,s,t+.5,INK,40,'l')
        label(330,520,'the difference',d,'yellow',46); arrow((650,505),(1130,505),d+.2,TX['yellow'],8); bx(1150,430,300,150,'Olmo 3','pink',52,None,d+.3); path([(1300,425),(1300,330),(930,330)],d+.8,TX['green'],8); label(1130,310,'more like this',d+.9,'green',40,w=330); path([(1300,590),(1300,680),(930,680)],d+1.3,TX['red'],8,False); label(1130,740,'less like this',d+1.4,'red',40,w=330)
        for i,(v,c,t,n) in enumerate(((70.3,'gray',b[2],'before'),(72.9,'green',u,'after'))):
            x=1520+i*165
            with al(ez(t)): h=(v-60)*28*ez(t,.7); box(x,800-h,135,h,P[c][1],None,0,8)
            label(x+67,800-(v-60)*28-18,str(v),t+.3,c,48,w=160); label(x+67,855,n,t,INK,40,w=160)
        pulse([(1460,505),(1590,505),(1755,440)],u+.6,u+2,INK,13); note('A test version with 7 billion weights. The bars start at 60.') if G_()>b[2]-.3 else None; path([(1300,680),(1300,870),(1100,870)],q+.3,TX['pink'],7); label(1085,885,'own answers?',q+.5,'pink',46,'r',330)
SC_=[1,1,0,0]
def tries(t,u,h=True):
    for i in range(4):
        y=275+i*150; path([(400,500),(470,500),(470,y+55),(540,y+55)],t+i*.25,MUT,5); bx(550,y,330,112,f'try {i+1}','pink',46,None,t+.2+i*.25); arrow((890,y+55),(990,y+55),u+i*.12,INK,6); bx(1500,y,190,112,str(SC_[i]),('red','green')[SC_[i]],64,None,u+.8+i*.3); arrow((1385,y+55),(1485,y+55),u+.7+i*.3,INK,6)
def s11(b):
    top(5)
    if G_()<b[1]-.05:
        t,u=cue(0,'several times'),cue(0,'a checker'); bx(110,430,280,140,'question','gray',46,None,.2); tries(t,u); bx(1000,275,375,562,'checker','yellow',58,None,u); label(1595,890,'scores',cue(0,'a score'),INK,44)
        z=cue(0,'a score'); 
        for i in range(4): pulse([(890,330+i*150),(1490,330+i*150)],z+.4+i*.2,z+1.8+i*.2,TX['yellow'],13)
    else:
        L=(('math','compare the result','teal','For math'),('code','run tests','beige','For code'),('instructions','check every rule','purple','For exact'),('chat','another model judges','pink','And for a chat')); q=cue(1,'What do')
        for i,(n,s,c,w) in enumerate(L):
            t=cue(1,w); y=270+i*158; bx(130,y,420,128,n,c,50,None,t); arrow((565,y+64),(665,y+64),t+.2,INK,6); label(700,y+80,s,t+.3,INK,48,'l',560)
            X=1330
            if i==0: bx(X,y+14,190,100,'180','green',46,None,t+.4); label(X+230,y+82,'=',t+.5,INK,56); bx(X+270,y+14,190,100,'180','green',46,None,t+.6)
            if i==1: 
                for j in range(4):
                    with al(ez(t+.4+j*.15)): dot(X+50+j*112,y+64,38,P[('green','green','red','green')[j]][1]); (line([(X+33+j*112,y+65),(X+46+j*112,y+79),(X+69+j*112,y+48)],BG,8) if j!=2 else (line([(X+260,y+50),(X+288,y+78)],BG,8),line([(X+288,y+50),(X+260,y+78)],BG,8)))
            if i==2:
                for j in range(3):
                    with al(ez(t+.4+j*.15)): box(X+70,y+16+j*36,390,22,P['purple'][1],None,0,6); line([(X+12,y+27+j*36),(X+24,y+36+j*36),(X+44,y+14+j*36)],TX['green'],7)
            if i==3: person(X+90,y+58,30,t+.4,'pink'); bx(X+270,y+14,190,100,'0.6','yellow',46,None,t+.7)
        for i in range(4): glow(1310,270+i*158,500,128,q+.2+i*.15)
def quad(x,y,V,t,w=150,h=110,lit=True,sz=56,ev=.08):
    for i,v in enumerate(V): bx(x+i*(w+16),y,w,h,str(v),('red','green')[v] if lit else 'gray',sz,None,t+i*ev)
def s12(b):
    top(5); mid=560
    if G_()<b[1]-.05:
        a,r,w,g,m,o,l=cue(0,'the average'),cue(0,'two tries'),cue(0,'and two are'),cue(0,'The right ones'),cue(0,'does more'),cue(0,'The wrong ones'),cue(0,'it does less')
        with al(ez(a)): line([(290,mid),(1800,mid)],TX['yellow'],6,ez(a,.8),False,[18,12])
        label(90,mid+14,'average',a+.2,'yellow',42,'l',200)
        for i,v in enumerate(SC_):
            x=330+i*370; t=(r if v else w)+(i%2)*.3; s=(g if v else o)+(i%2)*.2; y=lerp(mid-60,mid-(230 if v else -90),ez(s,.7)); bx(x,y,270,120,str(v),'green' if v else 'red',70,None,t)
            k=(m if v else l)+(i%2)*.2
            if v: arrow((x+135,mid-12),(x+135,mid-100),k,TX['green'],9)
            else: arrow((x+135,mid+12),(x+135,mid+82),k,TX['red'],9)
        label(650,875,'do more of this',m+.2,'green',50); label(1390,875,'do less of this',l+.2,'red',50); pulse([(330,mid),(1700,mid)],l+.9,l+2.6,INK,14)
    else:
        al_,j,no,wr,q=cue(1,'all tries'),cue(1,'just average'),cue(1,'nothing changes'),cue(1,'when all are'),cue(1,"Such questions")
        for r,(v,t,s) in enumerate(((1,al_,'all right'),(0,wr,'all wrong'))):
            y=300+r*270; label(90,y+80,s,t,('green','red')[1-v] if False else ('green' if v else 'red'),48,'l',260)
            e=j if r==0 else wr+.8; 
            with al(ez(e)): line([(330,y+60),(1210,y+60)],TX['yellow'],6,ez(e,.6),False,[18,12])
            quad(360,y,[v]*4,t+.2,190,120,sz=64)
            z=no if r==0 else wr+1.3; arrow((1230,y+60),(1330,y+60),z-.2,INK,6); label(1360,y+78,'no change',z,'yellow',52,'l')
        glow(75,270,1770,470,q+.3); label(960,850,'skip them?',q+.8,'yellow',56)
def mark(cx,cy,v,t,r=38):
    "a right (tick) or wrong (cross) try"
    with al(ez(t)):
        dot(cx,cy,r,P['green' if v else 'red'][1])
        if v: line([(cx-r*.45,cy),(cx-r*.1,cy+r*.36),(cx+r*.5,cy-r*.4)],BG,8)
        else: line([(cx-r*.36,cy-r*.36),(cx+r*.36,cy+r*.36)],BG,8); line([(cx+r*.36,cy-r*.36),(cx-r*.36,cy+r*.36)],BG,8)
def s13(b):
    top(5); K=[([1,1,0,0],1),([1,1,1,1],0),([0,1,0,0],1),([0,0,0,0],0),([1,0,1,1],1),([0,0,1,1],1)]; t=cue(0,"If all"); u=cue(0,'A new one'); f=cue(0,'until the group')
    P0=[(0,0),(1,0),(2,0),(3,0),(1,1),(3,1)]
    for i,(V,ok) in enumerate(K):
        c,r=P0[i]; x=100+c*440; tt=.2+i*.15 if i<4 else u+(i-4)*.6; y=280+ (0 if i<4 else lerp(150,0,ez(tt+.1,.6)))
        with al((1-.0*0) if ok else 1-ez(u+(0 if i==1 else .6)-.3,.4)):
            
            with al(ez(tt)): box(x-10,y-14,410,124,P['green' if ok else 'gray'][0],P['green' if ok else 'gray'][1],3,12)
            for j,v in enumerate(V): mark(x+49+j*97,y+48,v,tt+.1)
            if not ok: strike(x-10,y-14,410,124,t+.8+(i//2)*.3)
    label(960,480,'a full group: every question can teach something',f,'green',46)
    v=b[1]; l=cue(1,'It asks'); n=cue(1,"If they don't"); q=cue(1,'And what')
    with al(ez(v)): cf('data_loader.py',90,540,1740,[(817,818)],[((817,),l,99)],sz=30)
    label(500,790,'all scores the same?',l+.3,'yellow',46); arrow((780,775),(880,775),n,INK,6); label(1190,790,'drop the question',n+.2,'yellow',46); pulse([(200,840),(1700,840)],n+1,n+3,TX['yellow'],14); pulse([(200,840),(1700,840)],q+.2,q+2.4,TX['pink'],14)
def s14(b):
    top(5)
    if G_()<b[1]-.05:
        o,w,l=cue(0,'one answer can'),cue(0,'So most'),cue(0,'The others'); 
        with upto(w+.1):
            for i in range(14): page(140+i*117,360,102,140,o+i*.09,'pink',seed=i)
            label(960,320,'one answer',o,'pink',48); label(960,600,'on average more than 10,000 tokens',o+.8,INK,44)
        arrow((140,540),(1760,540),.3,MUT,5) if G_()<w-.3 else None
        for i in range(20):
            with al(ez(w+i*.04)): X,Y=130+(i%5)*175,330+(i//5)*115; box(X,Y,155,95,P['pink'][0],P['pink'][1],3,8); q=(G_()*.45+i*.137)%1; [line([(X+18,Y+24+k*24),(X+18+118*max(0,min(1,q*3-k)),Y+24+k*24)],TX['pink'],6) for k in range(3) if q*3>k]
        for i in range(8):
            with al(ez(l+i*.05)): box(1230+(i%4)*148,445+(i//4)*115,130,95,P['teal'][0],P['teal'][1],3,8)
        kit.G.log.append(round(G_(),1)); label(560,850,'20 machines write',w+.3,'pink',48); arrow((1020,555),(1200,555),l,INK,8); label(1520,850,'8 learn',l+.2,'teal',48)
        for k in range(3): pulse([(1020,555),(1220,555)],l+.6+k*.6,l+1.4+k*.6,TX['pink'],14)
    else:
        L=[[5,9,4],[11,4,3],[3,6,8],[8,3,6]]; s,w,n=cue(1,'And some'),cue(1,'Should everyone'),cue(1,"as soon"); f,q=cue(2,'about four'),cue(2,'So what')
        for r in range(4):
            x=370; y=285+r*108; label(330,y+58,f'machine {r+1}',b[1]+.05*r,'gray',38,'r',240)
            for i,m in enumerate(L[r]):
                t0=(s+.2 if i==0 else n+.2+(i-1)*.8)+r*.06; g=ez(t0,.8); W_=m*74
                with al(min(1,g*3)): box(x,y,W_*g-8,84,P[('pink','teal','beige')[i]][0],P[('pink','teal','beige')[i]][1],3,8)
                x+=W_
            with upto(n+.3): 
                with al(ez(w+.1)): box(370+L[r][0]*74,y,(11-L[r][0])*74-8,84,None,MUT,3,8,[10,10])
        with upto(n+.3): label(1430,520,'waiting?',w+.2,'yellow',46)
        with al(ez(s+.2)): line([(370+11*74,270),(370+11*74,715)],TX['yellow'],4,ez(w),False,[12,10]) if G_()<n else None
        label(960,785,'one is done, the next one starts',n+.4,'pink',48); label(960,870,'about 4 times faster',f,'green',56); pulse([(370,735),(1760,735)],n+1.6,n+3.6,TX['pink'],13); pulse([(370,735),(1760,735)],q,q+1.6,TX['yellow'],14)
def s15(b):
    V=[(66.2,'copying','teal',cue(0,'After copying')),(70.7,'comparing','beige',cue(0,'After comparing')),(72.5,'practice','pink',cue(0,'And after practice')),(78.1,'+ 3 weeks','pink',cue(1,'three more'))]; Y=lambda v:800-(v-50)*17
    label(90,250,'a hard math contest: solved',.1,'gray',44,'l'); line([(230,800),(1800,800)],MUT,4,ez(.3)); 
    for i,(v,n,c,t) in enumerate(V):
        x=290+i*380; h=800-Y(v)
        with al(ez(t)): box(x,800-h*ez(t,.7),290,h*ez(t,.7),P[c][1],None,0,10)
        label(x+145,Y(v)-20,f'{v}%',t+.4,c,56); label(x+145,862,n,t,INK,46)
    for k in (1,2): pulse([(435+(k-1)*380,890),(435+k*380,890)],V[k][3]-2.2,V[k][3]-.2,INK,12)
    pulse([(815,890),(1195,890)],b[1]-2.6,b[1]-.7,INK,12); pulse([(1195,890),(1575,890)],b[1]-.1,cue(1,'three more'),INK,12)
    j=cue(1,'the biggest'); q=cue(1,"it's now ahead"); z=cue(1,'And what'); line([(1195,Y(72.5)),(1420,Y(72.5))],TX['yellow'],5,ez(j,.4),False,[10,8]); arrow((1400,Y(72.5)),(1400,Y(78.1)+4),j+.3,TX['yellow'],8)
    line([(290,Y(70.9)),(1800,Y(70.9))],INK,4,ez(q,.8),False,[14,10]); label(90,Y(70.9)-16,'Qwen 3',q+.3,INK,42,'l',190); label(90,Y(70.9)+44,'70.9%',q+.5,INK,38,'l',180); pulse([(1575,790),(1575,320)],z,z+1.8,TX['yellow'],15)
    note('AIME 2025, models with 32 billion weights. The bars start at 50%.')
def s16(b):
    u,v,t2,q=cue(0,'Most of that'),cue(0,'Only nine'),cue(1,'almost three'),cue(1,"And still")
    for i in range(56):
        c='teal' if i<47 else 'pink'; on=G_()>(u+i*.03 if i<47 else v+(i-47)*.08); w=i//7; d=i%7
        with al(ez(.1+i*.02)): box(100+w*140,230+d*76,122,64,P[c if on else 'gray'][0],P[c if on else 'gray'][1],3,8)
    label(660,830,'8 weeks, one square a day',.8,INK,44); label(1270,300,'1,024 graphics cards',cue(0,'about a thousand'),INK,48,'l',560); label(1270,410,'47 days of reading',u+.5,'teal',48,'l',560); label(1270,520,'9 days of thinking',v+.4,'pink',48,'l',560); label(1270,690,'about $2.75 million',t2,'yellow',56,'l',560); glow(1245,618,590,110,t2+.4); pulse([(100,785),(1220,785)],v+1.2,v+3.2,INK,13); pulse([(100,785),(1220,785)],q-.6,q+1.6,TX['yellow'],14); note('The three extra weeks of practice came later. The price assumes $2 per card and hour.')
def s17(b):
    if G_()<b[1]-.05:
        k,c,q=cue(0,'knowledge'),cue(0,'coding'),cue(0,'Qwen 3')
        for g,(X,n,V,t) in enumerate(((180,'knowledge',(86.4,88.8),k),(1030,'one coding test',(83.3,90.2),c))):
            label(X+290,270,n,t,INK,50); line([(X,810),(X+600,810)],MUT,4,ez(t))
            for i,v in enumerate(V):
                x=X+50+i*270; T_=t+.3 if i==0 else q+.1+g*.4; h=(v-60)*14; c_=('pink','gray')[i]
                with al(ez(T_)): box(x,810-h*ez(T_,.7),210,h*ez(T_,.7),P[c_][1],None,0,10)
                label(x+105,810-h-18,str(v),T_+.3,c_,50); label(x+105,868,('Olmo 3.1','Qwen 3')[i],T_,INK,42)
        for g,X in enumerate((180,1030)): glow(X+305,810-(28.8,30.2)[g]*14-78,240,(28.8,30.2)[g]*14+82,q+1.3+g*.4)
        note('MMLU and LiveCodeBench. The bars start at 60.')
    else:
        s,d,k=cue(1,'So the team'),cue(1,'with different'),cue(1,'keeps what'); th=cue(1,'theory'); bx(100,470,330,160,'one step','pink',50,None,b[1]); label(265,720,'little theory yet',th,'gray',42,w=350); E_=[.45,.7,.95,.3]
        for i in range(4):
            y=255+i*160; path([(440,550),(520,550),(520,y+55),(590,y+55)],s+i*.15,MUT,5); bx(600,y,360,112,f'setting {i+1}','gray',44,None,d+i*.15); 
            with al(ez(d+.3)): box(1010,y+28,760,56,LINE,None,0,14)
            box(1010,y+28,760*E_[i]*ez(d+.6+i*.1,1.6),56,P['green' if i==2 and G_()>k else 'gray'][1],None,0,14)
        glow(588,255+2*160-14,1200,140,k+.1,'green'); note('A sketch.')
def s18(b):
    T=[cue(0,'reads a lot'),cue(0,'then picked'),cue(0,'then long'),cue(0,'it copies'),cue(0,'compares'),cue(0,'practices')]
    for i,s in enumerate(ST):
        x=XX(i); c='teal' if i<3 else 'pink'
        with al(ez(.1)): box(x,410,265,120,None,P[c][1],3,12,[12,10])
        icon(i,x+132,385,T[i]); bx(x,410,265,120,s,c,40,None,T[i])
        if i: arrow((x-27,470),(x-3,470),T[i],MUT,5)
    with al(ez(.4)): box(330,610,190,240,None,P['yellow'][1],3,10,[14,12])
    t=b[1]; recipe(330,610,190,240,t+.2); label(580,700,'the whole recipe is open',t+.3,'yellow',58,'l',1200); label(580,780,'texts, code, and copies after every step',cue(1,'So others'),INK,44,'l',1200); pulse([(90,560),(1830,560)],t+.6,t+3,TX['yellow'],15); label(580,860,'arxiv.org/abs/2512.13961',cue(1,'change it')-.6,TEAL,40,'l')
