import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
kit.FIGPRE='Paper: '
# paper colors: orange = already rounded, blue = still open; charts: blue = simple rounding, red = GPTQ, white = original
ORG,ORL,BLU,BLL='#F0953A','#8A5A2C','#6F78F0','#4A4F9C'; RED,RTN,FP='#E8645A','#5AA2DC','#ECEEF2'; WHT='#FFFFFF'; CARD='#9AA3AF'
CH=['1 Too big','2 Rounding','3 The question','4 The method','4 The code','5 Results','5 Speed','6 Limits']
kit.SEC={0:'#DDE1E8',1:BL,2:TX['purple'],3:TX['orange'],4:TX['yellow'],5:TX['red'],6:TX['green'],7:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Too big for one card'),'s02':(1,'Section 2','What fewer bits means'),'s03':(1,'First try','Just rounding'),'s04':(2,'Section 3','A better question'),'s05':(3,'Section 3','Make up for the mistake'),'s06':(3,'Section 4','Column by column'),'s07':(3,'Section 4','Making it fast enough'),'s08':(4,'Code','The method, step by step'),'s09':(5,'Section 5','How long does it take?'),'s10':(5,'Section 5','4 bits, all sizes'),'s11':(5,'Section 5','Down to 3 bits'),'s12':(6,'Section 5','Smaller is faster'),'s13':(7,'Section 6','What stays the same'),'s14':(7,'Section 6','The short version')}
FIG={'s03':'Section 5, Table 3','s06':'Figure 2','s08':'Algorithm 1','s09':'Table 2','s10':'Section 1, Figure 1','s11':'Tables 3 and 5','s12':'Table 6'}
def ruler(x,y,w,n,t,c,lw=4,h=30):
    with al(ez(t)):
        line([(x,y),(x+w,y)],LINE,4)
        for i in range(n): line([(x+w*i/(n-1),y-h),(x+w*i/(n-1),y+h)],c,lw)
def s00(b):
    title_slide(b[0],'GPTQ',['Accurate Post-Training Quantization for','Generative Pre-trained Transformers'],'Elias Frantar, Saleh Ashkboos, Torsten Hoefler, Dan Alistarh','IST Austria, ETH Zurich, Neural Magic · October 2022',[('Paper','arxiv.org/abs/2210.17323'),('Code','github.com/IST-DASLab/gptq')])
    grid(1340,290,420,330,10,6,4)
def grid(x,y,w,h,n,m,cur,gap=5,blk=None,moved=None):
    "the table of weights: columns before cur are rounded, cur is being rounded, the others are open"
    cw,ch=w/n,h/m
    for j in range(n):
        a=blk is None or blk[0]<=j<blk[1]; c=(ORG if a else ORL) if j<cur else WHT if j==cur else (BLU if a else BLL); d=(moved or 0) if j>cur and a else 0
        for i in range(m): box(x+j*cw,y+i*ch+d,cw-gap,ch-gap,c,None,0,4)
def s01(b):
    u=1500/326; f,s,t3,z=cue(0,'That’s far' if 0 else "That's far"),cue(1,'With 4'),cue(1,'With 3'),cue(1,"That has a")
    label(90,245,'175 billion weights',.1,INK,46,'l'); bt=cue(0,'in 16 bits')
    for i in range(56):
        with al(ez(.9+i*(bt-1.2)/56,.25)): box(560+(i%28)*45,212+(i//28)*22,37,16,BL,None,0,3)
    for i,(y,n,v,c,t,s_) in enumerate(((290,'16 bits',326,BL,bt,'326 GB'),(440,'one graphics card',80,CARD,f,'80 GB'),(590,'4 bits',82,OR,s,'82 GB'),(740,'3 bits',63,GN,t3,'63 GB'))):
        with al(ez(t)): text(90,y+62,n,fit(n,300,42,1),INK,1); box(330+ (90 if 1 else 0),y,(v*u*.93)*ez(t+.2,1),95,c,None,0,6); text(790 if i==3 else 440+v*u*.93 if v<300 else 450,y+63,s_,46,INK if v<300 else BG,1)
    with al(ez(f+.6)): line([(420+80*u*.93,425),(420+80*u*.93,850)],WHT,4,1,False,[12,10])
    label(970,652,'just too big',s+.8,'red',46,'l'); label(970,802,'fits',t3+.8,'green',46,'l'); pulse([(420,880),(710,880)],z+.2,z+2.2,GN,15)
    note('The 4-bit size is simple arithmetic. The paper says: 3 bits fit on an 80 GB card, 4 bits don’t quite.')
W_=[.06,.19,.33,.40,.55,.66,.80,.93]
def s02(b):
    x,w=330,1470; t3,m,r,q,d,z=cue(0,'With 3 bits'),cue(1,'moves to'),cue(1,"That's rounding"),cue(1,'is called'),cue(2,'Each move'),cue(2,'With billions')
    label(90,275,'16 bits',.1,INK,44,'l'); ruler(x,260,w,140,.4,GRB,2,26); label(90,495,'3 bits',t3,'yellow',44,'l'); ruler(x,480,w,8,t3+.2,YL,7,44)
    pulse([(330,425),(1800,425)],1.1,3.9,BL,15)
    for i,v in enumerate(W_):
        n=round(v*7)/7; k=ez(m+i*.22,.7); X,Y=x+w*lerp(v,n,k),lerp(355,480,k); dot(X,Y,19,mix(BL,ORG,k)) if G_()>.8+i*.45 else None
        with al(ez(d+i*.12)): a,z_=sorted((x+w*v,x+w*n)); box(a,560,max(6,z_-a),40,RD,None,0,4)
    label(960,425,'the nearest value',m+.6,INK,40) if 0 else None
    label(90,592,'mistakes',d,'red',44,'l'); label(960,710,'rounding',r,'orange',50) if G_()<q else label(960,710,'quantization',q,'yellow',62) if G_()<z else None
    if G_()>z-.1:
        label(90,790,'billions',z,'red',44,'l')
        for i in range(130):
            with al(ez(z+.2+(i%65)*.025,.2)): box(x+(i%65)*22.6,700+(i//65)*75,[12,18,9,15,6][i*7%5],58,RD,None,0,3)
def bars3(t): 
    return
def s03(b):
    g,s,l,e8,f4,t3,z=cue(0,'guess each'),cue(0,'A score'),cue(0,'Lower'),cue(1,'8 bits'),cue(1,'But at 4'),cue(1,'At 3 bits'),cue(2,"So the authors")
    if G_()<b[1]-.05:
        X=[330,620,910,1200]
        for i,wd in enumerate(('the','cat','drank','…')): bx(X[i],280,270,130,wd if i<3 else '?','blue' if i<3 else 'yellow',56,None,.2+i*.25 if i<3 else g)
        for i,(wd,p,sp,c) in enumerate((('milk',.8,'expected: low score','green'),('sand',.08,'a surprise: high score','red'))):
            y=520+i*170; bx(330,y,270,120,wd,c,52,None,g+.7+i*.4)
            with al(ez(s+i*.6)): box(640,y+20,[90,560][i]*ez(s+i*.6,.8),80,P[c][1],None,0,8)
            label([760,1230][i],y+76,sp,s+.4+i*.8,c,42,'l')
        label(330,890,'lower is better',l,'yellow',48,'l')
    else:
        label(90,240,'how surprised is the largest model?',b[1]-.2,INK,42,'l'); H=[('original, 16 bits',8.34,FP,b[1],'8.34'),('simple, 8 bits',None,None,e8,'works well'),('simple, 4 bits',10.54,RTN,f4,'10.54'),('simple, 3 bits',26,RD,t3,'7,300')]
        for i,(n,v,c,t,s_) in enumerate(H):
            y=275+i*145; label(90,y+68,n,t,INK,42,'l',360)
            if v is None: label(480,y+68,s_,t+.2,'green',44,'l'); continue
            with al(ez(t+.2)): L=v*42*ez(t+.2,1.2 if v<20 else 2); box(480,y,L,100,c,None,0,6); text(500+L,y+68,s_,48,INK,1)
        with al(ez(t3+1.8)): [line([(1380+k*26,705),(1360+k*26,820)],BG,12) for k in range(2)]
        pulse([(480,870),(1700,870)],z,z+2,TX['yellow'],15)
        with al(ez(z)): box(76,560,374,270,None,YL,5,12)
    note('The score is called perplexity, measured on WikiText2. The model is OPT with 175 billion weights. The last bar is cut.') if G_()>b[1] else None
def s04(b):
    o,q1,q2,sm,z=cue(0,'one layer'),cue(1,'is each weight'),cue(1,'does the layer'),cue(2,'it sends'),cue(2,'But how')
    k=int(max(0,min(3,(G_()-o)*2.2))) if G_()>o else -1; G.log.append(k)
    for i in range(6):
        with al(ez(.1+i*.12)): bx(90+i*296,205,260,95,f'layer {i+1}','yellow' if i==k else 'blue',38)
        if i: arrow((90+i*296-32,252),(90+i*296-4,252),.2+i*.12,MUT,4)
    if G_()<b[2]-.05:
        bx(90,420,840,300,'','gray',40,None,q1); label(510,500,'weights still close?',q1,INK,48); bx(990,420,840,300,'','green',40,None,q2); label(1410,500,'answer still the same?',q2,'green',48)
        with al(ez(q1+.3)): ruler(190,620,640,8,q1,GRB,4,24); [dot(190+640*v,620,14,BL) for v in (.1,.33,.47,.72,.9)]
        with al(ez(q2+.4)): text(1240,650,'1.42',70,TX['blue'],1,an='c'); text(1410,650,'=',70,INK,1,an='c'); text(1580,650,'1.42',70,TX['orange'],1,an='c')
        cross_(510,620,q2-.2)
    else:
        page(110,460,210,280,b[2]-.2,'yellow',6); label(215,800,'sample text',b[2]+.2,'yellow',42)
        for y,n,c in ((395,'original layer','blue'),(655,'rounded layer','orange')):
            arrow((340,600),(480,y+75),sm,INK,5); bx(500,y,470,150,n,c,48,None,sm+.2); arrow((985,y+75),(1125,y+75),sm+.7,INK,5); bx(1140,y,290,150,'answer',c,48,None,sm+.9)
            for r in range(2): pulse([(340,600),(480,y+75),(1125,y+75)],sm+.6+r*2.6,sm+2.8+r*2.6,TX[c],15)
        with al(ez(sm+1.6)): line([(1445,470),(1510,470),(1510,730),(1445,730)],GN,6)
        label(1670,590,'the same?',sm+1.8,'green',50,w=300); label(960,890,'how?',z,'yellow',58)
def cross_(x,y,t,k=60): line([(x-k,y-k),(x+k,y+k)],RD,11,ez(t,.3)); line([(x+k,y-k),(x-k,y+k)],RD,11,ez(t+.2,.3))
def s05(b):
    # numbers follow the method: equal inputs, so each mistake is shared equally
    X=[430,790,1150]; r1,lo,up,r2,m3,r3,ss=cue(1,'Round the first'),cue(1,'and the answer gets'),cue(1,'So the other'),cue(2,'Then round'),cue(2,'Now the third'),cue(2,'When that one'),cue(3,'Still')
    def row(y,lab,V,ans,T,cols,ac,ta):
        label(90,y+68,lab,T[0] if T[0]<1e8 else 0,INK,40,'l',320)
        for x,v,c,t in zip(X,V,cols,T): bx(x,y,270,104,v,c,56,None,t)
        label(1660,y+72,ans,ta,ac,62)
    row(230,'original',('0.62','0.33','0.47'),'1.42',(.2,.4,.6),('blue',)*3,INK,1.4)
    for x in (745,1105): label(x,302,'+',.8,MUT,54)
    label(1500,302,'=',1.2,MUT,54); label(1660,215,'answer',1.2,MUT,36) if 0 else None
    y=385; label(90,y+68,'first rounded',r1,INK,40,'l',320); bx(X[0],y,270,104,'0.50','orange',56,None,r1)
    for x,v0,v1 in ((X[1],'0.33','0.39'),(X[2],'0.47','0.53')):
        if G_()<up+.2: bx(x,y,270,104,v0,'blue',56,None,r1+.2)
        else: bx(x,y,270,104,v1,'blue',56); 
        arrow((x+235,y+84),(x+235,y+24),up+.2,GN,7)
    label(1660,y+72,'1.30',lo,'red',62) if G_()<up+.8 else label(1660,y+72,'1.42',up+.8,'green',62)
    pulse([(430,515),(1700,515)],up+1.5,up+3.9,GN,14)
    row(540,'second rounded',('0.50','0.50','0.42'),'1.42',(r2,r2+.2,m3),('orange','orange','blue'),'green',m3+.5); arrow((X[2]+235,564),(X[2]+235,624),m3+.3,GN,7)
    pulse([(430,670),(1700,670)],m3+1.1,r3-.1,GN,14) if r3>m3+2 else None
    pulse([(430,822),(1700,822)],r3+1.3,min(r3+3.6,ss-.1),OR,14)
    row(695,'all rounded',('0.50','0.50','0.50'),'1.50',(r3,r3+.15,r3+.3),('orange',)*3,'orange',r3+.8)
    with al(ez(ss)): text(90,865,'simple rounding',40,TX['red'],1); text(565,865,'0.50',50,TX['red'],1,an='c'); text(925,865,'0.25',50,TX['red'],1,an='c'); text(1285,865,'0.50',50,TX['red'],1,an='c'); text(1660,867,'1.25',62,TX['red'],1,an='c')
    with al(ez(ss+1)): box(1560,700,200,96,None,GN,6,12)
    pulse([(90,893),(1830,893)],ss+2,ss+4.4,TX['yellow'],14)
    note('A made-up example. Weights may only be 0, 0.25, 0.50, 0.75 or 1, and each mistake is shared equally.')
def legend(x,y,items):
    for c,s,t in items:
        with al(ez(t)): box(x,y,34,34,c,None,0,5); text(x+48,y+29,s,36,INK,1)
        x+=110+tw(s,36,1)
def side(x,y,s,m,cur,t):
    "the second table: row cur tells how far the open columns move"
    with al(ez(t)):
        for i in range(m):
            for j in range(m): box(x+j*s,y+i*s,s-5,s-5,(TX['yellow'] if i==cur else '#5D5526') if j>=i else '#23272F',None,0,3)
def s06(b):
    r,m,sd,w,nx,z=cue(0,'rounds one'),cue(0,'Then all'),cue(1,'How far'),cue(1,"It's worked"),cue(2,'Then comes'),cue(2,"But a large")
    n=12; cur=-1 if G_()<r else int(min(9,max(0,(G_()-nx)*1.7+1))) if G_()>nx else 0; G.log.append(cur)
    q=ez(m,.5)*(1-ez(m+.7,.5)); 
    q2=ez(sd+1.2,.5)*(1-ez(sd+1.9,.5)); s_=(max(0,G_()-nx)*1.7)%1 if G_()>nx and cur<9 else 0; G.log.append(round(s_,2)); jig=math.sin(s_*math.pi)*12
    grid(720,270,1110,500,n,8,cur,6,None,18*q+18*q2+jig)
    label(720,240,'the weights of one layer',.2,INK,42,'l'); legend(720,810,((ORG,'rounded',r+.2),(WHT,'now',r),(BLU,'still open',m)))
    side(90,270,40,12,max(0,cur),sd); label(90,240,'how far to move',sd+.2,'yellow',42,'l'); arrow((585,500),(700,500),sd+.8,TX['yellow'],8); label(90,840,'from the sample text',w,'yellow',42,'l')
    pulse([(720,885),(1830,885)],z,z+2,TX['yellow'],15)
    with al(1-ez(sd-.4,.3)): label(330,520,'one column',r+.4,WHT,46) ; label(330,590,'after another',r+.8,WHT,46)
def s07(b):
    if G_()<b[1]-.05:
        o,t=cue(0,'but took far'),cue(0,'GPTQ changes'); label(90,270,'number of weights it could handle',.1,INK,44,'l')
        label(90,395,'older method',.6,'red',44,'l'); box(480,340,14*ez(.8),90,RD,None,0,2); label(520,400,'about 100 million',1,'red',44,'l')
        pulse([(90,440),(1100,440)],cue(0,'this idea'),cue(0,'this idea')+2,TX['red'],14)
        label(90,545,'needed here',o,'blue',44,'l'); box(480,490,1340*ez(o+.2,2),90,BL,None,0,6); label(520,550,'175 billion',o+1.4,BG,48,'l')
        for i,s in enumerate(('order','blocks','steady')): bx(90+i*590,690,560,140,f'{i+1}  {s}',('orange','blue','green')[i],54,None,t+i*.35)
        note('The older method (Optimal Brain Quantization) is described in Section 3. Bars not to scale: the red one would be far too thin to see.')
    elif G_()<b[2]-.05:
        a,e,g,c=cue(1,'The older'),cue(1,'changed after'),cue(1,'GPTQ uses'),cue(1,'only once'); m,n=5,8; O=[[3,0,6,1,7,4,2,5],[5,2,0,7,3,6,1,4],[1,6,4,2,5,0,7,3],[7,3,1,5,0,2,4,6],[2,5,7,4,6,1,3,0]]
        label(490,245,'older: an order for each row',a,'red',44); label(1430,245,'GPTQ: one order for all rows',g,'green',44)
        for X,t0,older in ((90,a,1),(1030,g,0)):
            k=int(max(0,min(7,(G_()-t0-.8)*(1.6 if older else 1.3)))) if G_()>t0 else 0; G.log.append(k)
            with al(ez(t0)):
                for i in range(m):
                    for j in range(n): p=O[i][j] if older else j; box(X+j*100,280+i*92,90,82,ORG if p<k else WHT if p==k else BLU,None,0,6)
        label(490,830,'second table: 40 changes',e,'red',44); label(1430,830,'second table: 8 changes',c,'green',44)
    elif G_()<b[3]-.05:
        w,d,mm=cue(2,'All the others'),cue(2,'when the block'),cue(2,'That saves'); f=lin(b[2]+.6,d-b[2]+.2); cur=int(min(5.99,f*6)) if G_()<d+.3 else 5+(G_()>d+.8); G.log.append(cur)
        q=ez(d+.9,.5)*(1-ez(d+1.6,.5)); n=18; cw=1740/n
        for j in range(n):
            c=ORG if j<cur else WHT if j==cur and cur<6 else BLU if j<6 or q>.02 else BLL
            for i in range(6): box(90+j*cw,290+i*75+(20*q if j>=6 else 0),cw-6,69,c,None,0,5)
        with al(ez(b[2]+.2)): box(80,280,6*cw+14,462,None,WHT,6,10)
        label(90+3*cw,250,'one block: 128 columns',b[2]+.2,INK,44,w=700); label(90+12*cw,250,'the others wait',w,'blue',44); label(90+12*cw,830,'then move once',d+.9,'green',46); label(90+3*cw,830,'fewer trips to memory',mm,'yellow',44,w=560); pulse([(90+6*cw,770),(90,770)],mm+.9,mm+3,TX['yellow'],15)
    else:
        e,wr,st,z=cue(3,'tiny calc'),cue(3,'Then weights'),cue(3,'So GPTQ'),cue(3,'What does')
        for X,h,c,t0,sg in ((90,'errors pile up','red',e,1),(990,'steadier calculation','green',st,-1)):
            with al(ez(t0)): box(X,205,840,620,NEU,P[c][1],3,16)
            label(X+420,275,h,t0+.1,c,48)
            for i in range(6):
                x=X+100+i*128; hh=[10,18,30,50,80,115][i] if sg>0 else 14
                with al(ez(t0+.4+i*.2)): box(x-34,790-hh,68,hh,P[c][1],None,0,4)
                t1=(wr if sg>0 else st+1.2)+i*.1; up=(sg<0) or i<3
                with al(ez(t1)): box(x-34,400,68,68,BLU,None,0,6); (arrow((x,480),(x,540),t1+.2,GN,9) if up else arrow((x,390),(x,325),t1+.2,RD,9))
        label(1410,640,'all move the right way',st+2,'green',42,w=700); label(410,640,'some move the wrong way',wr+.8,'red',42,w=560)
        pulse([(1030,870),(1790,870)],z,z+2,TX['yellow'],15); note('Only an illustration: the heights are not measured values.')
def s08(b):
    R=[('q = quantize(w.unsqueeze(1), ...).flatten()','round one column','orange',cue(0,'and round')),('err1 = (w - q) / d','measure the mistake','red',cue(0,'Measure')),('W1[:, i:] -= err1.unsqueeze(1).matmul(Hinv1[i, i:]...)','move the open columns in the block','blue',cue(0,'Then move')),('W[:, i2:] -= Err1.matmul(Hinv[i1:i2, i2:])','move all the columns after it','purple',cue(1,'move all'))]
    cur=max([i for i,r in enumerate(R) if G_()>=r[3]] or [0]); G.log.append(cur)
    with al(ez(.1)): box(90,195,1740,480,CODE,LINE,2,14)
    for i,(c,t,k,q) in enumerate(R):
        y=207+i*115
        with al(ez(q)):
            if i==cur: box(102,y,1716,108,CODEHL,None,0,10)
            box(102,y,10,108,P[k][1],None,0,4); text(140,y+48,c,37,'#F3EFF6',False,True); text(140,y+92,t,34,TX[k],1)
    n=18; cw=1740/n; m1,m2=R[2][3],R[3][3]; a=ez(m1+.3,.5)*(1-ez(m1+1,.5)); d=ez(m2+.3,.5)*(1-ez(m2+1,.5)); done=G_()>b[1]
    for j in range(n):
        c=ORG if (j<6 if done else j<2) else WHT if j==2 and G_()>R[0][3] and not done else BLU if j<6 or done else BLL
        dy=14*a if 2<j<6 else 14*d if j>=6 else 0
        for i in range(3): box(90+j*cw,715+i*52+dy,cw-6,46,c,None,0,5)
    with al(ez(.4)): box(80,705,6*cw+14,172,None,WHT,5,8)
    pulse([(90+3*cw,893),(90+6*cw,893)],m1+1.4,m1+3.4,BL,14); z=cue(1,'How long'); pulse([(90,893),(1830,893)],z,z+2,TX['yellow'],14)
    note('From the authors’ code on GitHub, shortened. W1 is the block, Hinv the second table.')
def s09(b):
    f,n,z=cue(0,'only a few'),cue(0,"And the model"),cue(0,"Now it has")
    label(90,250,'time to shrink the whole model, on one card',.1,INK,44,'l')
    for i,(a,v,t,s) in enumerate((('13 billion weights',21,.4,'21 minutes'),('66 billion',96,1.2,'1.6 hours'),('175 billion',252,f-.2,'4.2 hours'))):
        y=290+i*150; label(90,y+62,a,t,INK,42,'l',400)
        with al(ez(t+.1)): L=1080*v/252*ez(t+.1,1.4); box(500,y,L,92,GN if i<2 else ORG,None,0,6); text(520+L,y+62,s,44,INK,1)
    label(960,840,'no new training',n+.3,'green',52); pulse([(500,730),(1580,730)],n+.6,n+2.8,ORG,15); pulse([(500,730),(1580,730)],z+.1,z+2.2,TX['yellow'],15)
N10=[.125,.35,1.3,2.7,6.7,13,30,66,175]; F10=[27.65,22,14.63,12.47,10.86,10.13,9.56,9.34,8.34]; R10=[37.28,25.94,48.17,16.92,12.10,11.32,10.98,110,10.54]; Q10=[31.12,24.24,15.47,12.87,11.39,10.31,9.63,9.55,8.37]
def s10(b):
    x0,x1,y0,y1=170,1500,800,260; fx=lambda n: lerp(x0+40,x1-40,(math.log10(n)-math.log10(.125))/(math.log10(175)-math.log10(.125))); fy=lambda v: lerp(y0,y1,(min(v,50)-5)/45)
    with al(ez(.1)): line([(x0,y1-20),(x0,y0),(x1,y0)],MUT,4); text(90,232,'score: lower is better',38,INK,1)
    label(fx(.125)+40,850,'small models',.5,MUT,40,w=400); label(fx(175)-190,850,'very large models',1,MUT,40)
    bw,br,z=cue(0,'The white'),cue(1,'It jumps'),cue(2,"The authors")
    for V,c,t,n,yy in ((F10,FP,bw,'original',58),(R10,RTN,b[1]+.2,'simple rounding',-64),(Q10,RED,b[2]+.2,'GPTQ',4)):
        Q=[(fx(a),fy(v)) for a,v in zip(N10,V)]; curve(Q,c,t,2.2,8,[14,10] if c==RTN else None)
        for i,p in enumerate(Q):
            with al(ez(t+i*.25,.2)): dot(*p,11,c)
        with al(ez(t+2.1)): text(1530,Q[-1][1]+yy,n,38,c,1)
    label(fx(66)-20,fy(50)-24,'off the chart: 110',br+.8,RTN,34)
    with al(ez(cue(2,'and closest'))): box(fx(175)-32,fy(8.36)-32,64,64,None,YL,6,32)
    label(1530,380,'and 3 bits?',z,'yellow',50,'l'); pulse([(x0,890),(x1,890)],z+.2,z+2,TX['yellow'],14); q=cue(2,'But 4 bits'); pulse([(x0,890),(x1,890)],q,q+2.2,RED,14)
    note('OPT models from 125 million to 175 billion weights, on WikiText2.')
def s11(b):
    lg,sr,sm,g,cl,z=cue(0,'The score'),cue(0,'while simple'),cue(1,'Some smaller'),cue(2,'It helps'),cue(2,'Then the largest'),cue(2,'So, does')
    label(90,240,'score at 3 bits, lower is better',.1,INK,42,'l')
    K=62; H=[('175 billion',8.34,8.68,.3,lg),('66 billion',9.34,14.16,sm,sm+.5),('6.7 billion',10.86,14.86,sm+1.1,sm+1.5)]
    for i,(n,f,q,t,t2) in enumerate(H):
        y=275+i*155; label(90,y+75,n,t,INK,44,'l')
        with al(ez(t)): L=f*K*ez(t+.1,.8); box(400,y,L,54,FP,None,0,5); text(420+L,y+42,f'{f}',40,INK,1)
        with al(ez(t2)): L=q*K*ez(t2+.1,.8); box(400,y+60,L,54,RED,None,0,5); text(420+L,y+102,f'{q}',40,TX['red'],1)
    pulse([(400,728),(1300,728)],sm+3,sm+5.2,RED,14)
    label(1330,317,'original',.6,FP,40,'l'); label(1330,377,'GPTQ, 3 bits',lg+.4,'red',40,'l')
    if G_()<b[1]-.05: label(400,560,'simple rounding: 7,300',sr,RTN,46,'l')
    if G_()>g-.1:
        label(90,800,'small groups',g,'orange',44,'l')
        for i in range(16):
            with al(ez(g+.4+(i//4)*.35)): box(400+i*52+(i//4)*26,755,46,60,[OR,GN,PU,BL][i//4],None,0,5)
        label(1400,800,'8.45',cl,'green',60,'l'); label(1575,800,'even closer',cl+.3,'green',42,'l'); pulse([(400,860),(1300,860)],z,z+2.2,TX['yellow'],15)
        pulse([(400,860),(1300,860)],g+2,g+4,OR,14)
    note('Groups of 128 weights, for the model with 175 billion. Each group gets its own scale for rounding.') if G_()>g else None
def s12(b):
    five,one,f,mem,sm,z=cue(0,'five cards'),cue(0,'one is'),cue(1,'more than three'),cue(1,'the card has to'),cue(1,'Smaller weights'),cue(1,"But not everything")
    label(90,300,'original',.1,INK,46,'l'); [chip(410+i*250,205,150,150,five-.4+i*.15,five+.6+i*.1,'gray',5) for i in range(5)]
    label(90,520,'3 bits',one-.6,'green',46,'l'); chip(410,425,150,150,one,one+1,'green',5)
    label(1030,475,'time for one word',f,INK,40); label(720,540,'original',f+.1,MUT,36,'l') if 0 else None
    with al(ez(f+.2)): box(700,500,760*ez(f+.2,1),50,GRB,None,0,6); text(1480,539,'230 ms',40,INK,1); box(700,560,235*ez(f+.6,.7),50,GN,None,0,6); text(955,599,'71 ms',40,TX['green'],1)
    label(1400,605,'3.2 times faster',f+1.2,'green',46,'l')
    bx(90,690,420,170,'memory','blue',50,None,mem); bx(1410,690,420,170,'calculating','orange',50,None,mem+.3); arrow((525,775),(1395,775),mem+.5,MUT,6)
    for i in range(5): 
        t=mem+.8+i*.9
        if t+1.6<sm+.3: q=lin(t,1.6); box(530+760*q,748,90,54,BL,None,0,6) if 0<q<1 else None
    for i in range(12):
        t=sm+.2+i*.3; q=lin(t,.8); box(530+830*q,763,24,26,GN,None,0,4) if 0<q<1 else None
    label(960,730,'fetching the weights',mem+.8,INK,40) 
    note('A word or a part of one. OPT with 175 billion weights, on A100 cards with 80 GB.')
def s13(b):
    c,f,w,s,l=.1,cue(0,'only the fetch'),cue(1,'only the weights'),cue(1,'The signals'),cue(1,'The authors')
    label(90,250,'time',.1,INK,46,'l')
    for y,n,a,cc,t in ((280,'before',1150,GRB,.3),(390,'with GPTQ',300,GN,f)):
        label(90,y+58,n,t,INK,42,'l'); 
        with al(ez(t)): box(400,y,a*ez(t+.1,.8),84,cc,None,0,6); box(410+a*ez(t+.1,.8),y,150,84,OR,None,0,6); text(420+75-10+a,y-0+56,'',30)
        label(400+a/2,y+56,'fetching',t+.5,BG,42) 
    label(1645,255,'calculating',c+.5,'orange',42,w=300); label(870,448,'the same',f+.8,'orange',42,'l')
    for i in range(4): bx(90+i*470,600,330,120,f'layer {i+1}','orange' if G_()<w+.4 else 'green',44,None,w-.3+i*.1)
    label(90,565,'weights: 3 or 4 bits',w+.4,'green',42,'l')
    for i in range(3): arrow((430+i*470,660),(550+i*470,660),s+i*.15,BL,12)
    [pulse([(430,660),(1500,660)],s+.6+k*2.4,s+2.6+k*2.4,BL,20) for k in range(3) if s+2.6+k*2.4<b[1]+cue(1,'The authors')-b[1]+4]
    label(960,800,'signals: still 16 bits',s+.3,'blue',46); label(960,885,'left for future work',l+.3,'yellow',46)
    note('The bar lengths are only an illustration.')
def s14(b):
    m,s,o=cue(0,'and the open'),cue(1,'fits on'),cue(1,'only a little')
    cur=int(max(0,min(9,(G_()-.8)*1.1))) if G_()<b[1]+3 else 9; G.log.append(cur); f=((G_()-.8)*1.1)%1 if .8<G_()<9 else 0; G.log.append(round(f,2))
    grid(90,240,1000,420,12,6,cur,6,None,14*math.sin(f*math.pi) if cur<9 else 0); legend(90,700,((ORG,'rounded',.6),(BLU,'making up for it',m)))
    chip(1330,270,330,330,s,s+1.2,'green'); label(1495,665,'one card',s+.4,'green',50)
    label(1495,740,'score 8.68, original 8.34',o,INK,42,w=660)
    note('OPT with 175 billion weights, at 3 bits, on WikiText2.')
