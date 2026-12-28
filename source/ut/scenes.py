import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math'); sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from mcom import *
# orange (w) = the repeated block, blue (in) = attention and position, green (out) = small network, good, purple (p) = round signal and chances, gray = Transformer, yellow = look here, red (err) = mistakes
CH=['1 Introduction','2.1 The model','2.2 Stopping','3 Experiments','4 Discussion','5 Conclusion']
kit.SEC={0:'#DDE1E8',1:TX['w'],2:TX['p'],3:TX['in'],4:TX['yellow'],5:TX['out']}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Two ways to read'),'s02':(0,'Section 1','A simple task goes wrong'),'s03':(1,'Section 2.1','One block, repeated'),'s04':(1,'Section 2.1','Inside one round'),'s05':(1,'Section 2.1','Which word, which round?'),'s06':(1,'Section 2.1','You choose the rounds'),'s07':(2,'Section 2.2','Every word stops by itself'),'s08':(2,'Section 2.2','An easy word and a hard word'),'s09':(2,'Section 2.2','Waiting for the others'),'s10':(2,'Section 2.2','The same thing in code'),
's11':(3,'Section 3.1','More facts, more rounds'),'s12':(3,'Section 3.1','Where it looks'),'s13':(3,'Section 3.4','Copying long rows'),'s14':(3,'Section 3.2','A grammar trap'),'s15':(3,'Section 3.6','Translation'),'s16':(4,'Section 4','Why “universal”?'),'s17':(5,'Limits','What still fails'),'s18':(5,'Section 5','In short')}
FIG={'s03':'Drawn from Figure 1','s04':'Drawn from Figure 2','s05':'Drawn from Equations 6, 7','s08':'Drawn from Appendix C','s10':'tensor2tensor','s11':'Figure 6','s12':'Story from Figure 6','s13':'Table 4','s14':'Table 2','s15':'Table 7','s17':'Sections 1 and 3.4, Table 4'}
WD=['The','cat','sat','down']
FOUR=('in','out','p','err')
def upto(t): return al(1-ez(t-.3,.3))
def glow(x,y,w,h,t,c='yellow'):
    with al(ez(t)): box(x,y,w,h,None,TX[c],5,14)
def s00(b):
    title_slide(b[0],['Universal Transformers'],None,'Mostafa Dehghani, Stephan Gouws, Oriol Vinyals, and others','University of Amsterdam, DeepMind, Google Brain  ·  2018',[('Paper','arxiv.org/abs/1807.03819'),('Code','github.com/tensorflow/tensor2tensor')])
    box(1450,400,300,170,P['w'][0],P['w'][1],5,14); text(1600,500,'one block',46,INK,1,an='c'); line([(1760,485),(1830,485),(1830,680),(1600,680),(1600,582)],P['w'][1],9,1,True)
def s01(b):
    r,s=cue(0,'word by word'),cue(0,"But it's slow"); g=cue(0,'the same step'); label(470,250,'word by word',r,'in',46); st=max(.8,(s-r)/4)
    for i,w in enumerate(WD):
        y=290+i*140; t=.1+i*.12; q=r+.2+i*st; bx(110,y,220,96,w,'gray',42,None,t); arrow((340,y+48),(430,y+48),q); bx(440,y,280,96,'same step','in',40,None,q+.2)
        if i: arrow((580,y-40),(580,y-6),q,TX['in'])
    label(850,570,'slow',s,'yellow',48,w=200); pulse([(420,290),(420,810)],s+.4,s+2.8,TX['yellow'],14); pulse([(110,890),(720,890)],r+st*3+.5,s,INK,13)
    if G_()>b[1]-.2:
        a,f,u,q=cue(1,'all words at once'),cue(1,"that's fast"),cue(1,'a fixed stack'),cue(1,"This can"); label(1420,250,'all at once',a,'gray',46)
        for i,w in enumerate(WD): bx(1010+i*205,740,190,96,w,'gray',42,None,b[1]+.1+i*.1); pulse([(1105+i*205,735),(1105+i*205,290)],u+1.6,u+3.4,INK,14)
        for i in range(4):
            with al(ez(u+i*.3)): box(1010,630-i*100,805,82,P[FOUR[i]][0],P[FOUR[i]][1],3,10)
            label(1412,682-i*100,('layer 1','layer 2','layer 3','layer 4')[i],u+i*.3,INK,40)
        label(1412,890,'fast, but a fixed stack',f,'yellow',44,w=800); pulse([(1005,280),(1005,730)],q,q+1.6,TX['yellow'],14)
def chunk(x,y,s,t,c,w=250):
    with al(ez(t,.3)): box(x,y,w,100,P[c][0],P[c][1],3,10); text(x+w/2,y+68,s,52,INK,1,an='c')
def s02(b):
    a,k,h,u,m=.1,cue(0,'Short rows'),cue(0,'But if'),cue(0,'the Transformer makes'),cue(0,'many')
    label(90,270,'copy a row',a,'gray',44,'l'); chunk(90,300,'4719',a+.2,'gray'); arrow((355,350),(480,350),k,INK,7); chunk(495,300,'4719',k+.3,'out'); label(780,366,'fine',k+.6,'out',50,'l')
    label(90,500,'a longer row',h,'gray',44,'l')
    for i,(s,z) in enumerate((('4719',0),('0386',0),('2517',1),('4069',0),('3821',1))):
        chunk(90+i*350,530,s,h+.3+i*.3,'gray'); arrow((215+i*350,640),(215+i*350,702),u+i*.25); chunk(90+i*350,712,(s,s,'2571','4069','8811')[i],u+.2+i*.25,'err' if z else 'out')
    label(960,890,'many mistakes',m+.6,'err',50); q=cue(1,'So can'); w=cue(1,'one step'); glow(78,288,686,124,q+99); pulse([(90,432),(1740,432)],q,q+2.6,TX['yellow'],15); note('The digits are an example.')
def words4(y,t,w=225,x0=150,dx=250,every=.1):
    for i,s in enumerate(WD): bx(x0+i*dx,y,w,96,s,'gray',42,None,t+i*every)
def s03(b):
    u,s,o,v,q=cue(0,'It handles'),cue(0,'instead of'),cue(0,"there's one"),cue(0,'it repeats'),cue(0,"Everything depends")
    words4(760,.1)
    with al(ez(u+.3)): box(150,480,975,150,P['w'][0],P['w'][1],5,14)
    for i in range(4): arrow((262+i*250,750),(262+i*250,642),u,TX['w'],6)
    if G_()<o: label(637,574,'all words at once',u+.4,INK,50)
    else: label(637,576,'one block',o,INK,58)
    for i in range(4):
        with al(ez(s+i*.15)): box(1400,850-i*70,330,58,P[FOUR[i]][0],P[FOUR[i]][1],3,8)
    strike(1390,625,350,300,s+1.0); L=[(637,470),(637,350),(1230,350),(1230,555),(1140,555)]; path(L,v-.3,TX['w'],10); label(1280,420,'again and again',v+.2,'w',50,'l',540); pulse(L,v+.8,v+2.4,INK,16); pulse(L,q+.6,q+2.4,INK,16)
def s04(b):
    X=[330+i*420 for i in range(4)]; t,a,u,v,q=cue(0,'every word looks'),cue(0,"That's called"),b[1],cue(1,'In the next'),cue(2,'how does')
    for i,w in enumerate(WD): bx(X[i]-140,770,280,96,w,'gray',44,None,.1+i*.1)
    for i in range(4):
        for j in range(4): line([(X[i],762),(X[j],598)],P['in'][1],3 if i!=j else 6,ez(t+.2+i*.5,.6),False)
    with al(ez(t)): box(190,500,1540,92,P['in'][0],P['in'][1],4,12)
    label(960,562,'attention: look at all words',a,INK,48)
    for i in range(4): arrow((X[i],495),(X[i],412),u+.2+i*.15,TX['out'],6); bx(X[i]-140,310,280,96,'network','out',44,None,u+.4+i*.25)
    for i in range(4): pulse([(X[i],492),(X[i],414)],u+1.6+i*.6,u+2.8+i*.6,INK,14)
    L=[(1740,358),(1805,358),(1805,818),(1745,818)]; path(L,v,TX['w'],9); label(960,262,'next round: the same two parts',v+.3,'w',46); pulse(L,v+1.2,v+3,INK,16); pulse(L,v+3.4,q-.6,INK,16); label(960,908,'which round?',q,'yellow',46); pulse(L,q,q+1.8,TX['yellow'],16)
def wave(x,y,w,h,k,c,t):
    "a small pattern: 6 bars, a different one for every k"
    with al(ez(t,.4)):
        for i in range(6): v=.5+.45*math.sin(k*1.9/(1+i*.35)+i*.9); box(x+i*w/6+2,y+h*(1-v),w/6-4,h*v,P[c][1],None,0,2)
def s05(b):
    p,q=cue(0,'One stands for'),cue(0,'and one stands'); f,g,h_,z=cue(1,'So the third'),cue(1,'the pattern for three'),cue(1,'plus the'),cue(1,'And how'); k=G_()>f
    for c in range(4):
        for r in range(3):
            x,y=480+c*325,300+(2-r)*150; on=k and c==2 and r==1
            with al(ez(.1+c*.08+r*.08)): box(x,y,300,128,P['w' if on else 'gray'][0],P['w' if on else 'gray'][1],6 if on else 2,10)
            wave(x+18,y+20,125,90,c+1,'in',p+.3+c*.25); wave(x+157,y+20,125,90,r+6,'p',q+.3+r*.3)
    for c in range(4): label(630+c*325,275,WD[c],.1+c*.08,'gray',46)
    label(960,775,'',.1)
    for r in range(3): label(422,382+(2-r)*150,f'round {r+1}',.3+r*.1,'gray',44,'r',340)
    formula(785,[('position 3','in'),'+',('round 2','p')],99 if not k else g,105,50) if not k else None
    if k: bx(560,790,380,105,'position 3','in',50,None,g); label(985,862,'+',h_,INK,64); bx(1030,790,380,105,'round 2','p',50,None,h_+.2)
    pulse([(480,755),(1755,755)],1.1,p,INK,14); pulse([(480,285),(1755,285)],p+1.6,q,TX['in'],10); pulse([(465,730),(465,290)],q+1,q+2.8,TX['p'],14); pulse([(460,285),(460,735)][::-1],z,z+2,TX['yellow'],15); note('The patterns are a sketch. The third word is “sat”.') 
def s06(b):
    T_=(cue(0,'it can run once'),cue(0,'three times'),cue(0,'or more often'))
    label(500,255,'one block',.1,'w',48)
    for i,n in enumerate((1,3,6)):
        x=110+i*300
        for j in range(n):
            with al(ez((T_[i] if (i or j) else .1)+j*.1)): box(x,790-(j+1)*80,250,66,P['w'][0],P['w'][1],3,8)
        label(x+125,850,f'{n} round'+('s' if n>1 else ''),T_[i],'w',44)
    if G_()>b[1]-.2:
        u,f,q=cue(1,'A normal'),cue(1,'one fixed place'),cue(1,"But not every"); label(1480,255,'Transformer',u,'gray',48)
        for j in range(6):
            c=('in','out','p','err','pink','yellow')[j]
            with al(ez(u+.2+j*.2)): box(1310,790-(j+1)*80,340,66,P[c][0],P[c][1],3,8)
        for j in range(6): line([(1290,790-j*80-7),(1670,790-j*80-7)],MUT,3,ez(f+j*.1))
        label(1480,850,'fixed places',f,'gray',44); pulse([(110,890),(1700,890)],q,q+2.4,TX['yellow'],15)
def s07(b):
    s,c_=cue(0,'lets every'),cue(0,'After each'); d,l=cue(1,'added up'),cue(1,'gets close'); q=cue(1,'How does'); K=[2,4,1]
    for i,w in enumerate(WD[:3]):
        y=250+i*170; bx(110,y,230,120,w,'gray',50,None,.1+i*.2)
        for r in range(K[i]):
            t=s+r*1.1+i*.15; bx(400+r*290,y,260,120,f'round {r+1}','w',42,None,t)
            with al(ez(c_+.4+r*.35+i*.05)): dot(400+r*290+236,y+18,20,P['p'][1])
        label(400+K[i]*290+20,y+78,'stop',s+K[i]*1.1+.2,'out',48,'l',200)
    label(90,835,'chances to stop',c_+.8,'p',44,'l')
    with al(ez(d)): box(500,785,1100,80,None,LINE,4,10)
    for r in range(4):
        with al(ez(d+.3+r*.5)): box(503+r*262,789,256,72,P['p'][1],None,0,6)
    with al(ez(l)): line([(1550,765),(1550,885)],TX['yellow'],7)
    label(1620,838,'limit',l,'yellow',44,'l',220); pulse([(110,745),(1750,745)],q,q+2.6,TX['yellow'],14); note('A sketch.')
def s08(b):
    q=cue(2,'And what'); z=cue(0,'a high chance'); pulse([(420,315),(1480,315)],z+1,z+3.4,INK,14); z=cue(0,'So it stops'); pulse([(420,540),(1480,540)],z+.7,z+3,INK,14); z=cue(1,'small chances'); pulse([(420,585),(1100,585)],z+1.8,z+3.8,INK,14)
    D=[('easy word',[(.7,cue(0,'a high chance')),(.3,cue(0,'its sum passes'))],'out',cue(0,'So it stops'),'2 rounds'),('hard word',[(.2,cue(1,'small chances')),(.3,cue(1,'small chances')+.7),(.1,max(cue(1,'After three'),cue(1,'small chances')+1.5)),(.4,cue(1,'stops in'))],'yellow',cue(1,'round four'),'4 rounds')]
    for r,(n,V,c,te,s) in enumerate(D):
        y=330+r*270; t0=.1+r*.3; label(90,y+85,n,t0,INK,46,'l',290)
        with al(ez(t0)): box(400,y,1100,130,None,LINE,4,10); line([(1478,y-14),(1478,y+144)],TX['yellow'],6)
        x=400
        for i,(v,t) in enumerate(V):
            last=i==len(V)-1
            with al(ez(t)): box(x+3,y+4,v*1100*ez(t,.5)-6,122,P['p' if not last else 'out'][1],None,0,6)
            label(x+v*550,y+82,f'{v}' if not last else 'the rest',t+.3,INK,48 if not last else 40,w=v*1100-10); label(x+v*550,y+175,f'round {i+1}',t+.2,'gray',34,w=max(130,v*1100)) if v>.1 else label(x+v*550,y+175,'round 3',t+.2,'gray',34,w=105)
            x+=v*1100
        label(1540,y+85,s,te,c,50,'l',290)
    label(1478,290,'limit',.4,'yellow',42); pulse([(420,540),(1480,540)],q,q+2,TX['yellow'],15); note('The numbers are an example.')
def s09(b):
    K=[2,4,1,3]; c_,l=cue(0,'copied'),cue(0,'the other words'); d,m,q=cue(1,'all words have'),cue(1,'a maximum'),cue(1,"The code shows")
    for r in range(4): label(560+r*330,250,f'round {r+1}',.1+r*.15,'gray',42)
    for i,w in enumerate(WD):
        y=285+i*125; bx(110,y,240,100,w,'gray',44,None,.1+i*.1)
        for r in range(4):
            go=r<K[i]; t=.3+r*.3+i*.05 if go else max(c_-.3,0)+(r-K[i])*.45+i*.12
            with al(ez(t)): c='w' if go else 'gray'; box(410+r*330,y,300,100,P[c][0] if go else None,P[c][1],4 if go else 2,10,None if go else [10,8])
            if go:
                for g in range(3):
                    with al(ez(t)): box(440+r*330+g*82,y+36,70,28,P['w'][1],None,0,8)
            else:
                with al(ez(t)): line([(440+r*330,y+50),(680+r*330,y+50)],MUT,5,1,True)
    label(110,850,'orange: works',.8,'w',44,'l'); label(520,850,'dashed: copied',c_,'gray',44,'l')
    for k in (0,1,3): pulse([(1220,285+2*125+50),(1220,285+k*125+50)],l+.2+k*.2,l+1.8+k*.2,TX['in'],16)
    glow(1398,272,304,508,d,'out'); label(1550,850,'done',d+.2,'out',50); pulse([(1810,280),(1810,790)],m,m+1.6,INK,15); pulse([(410,890),(1700,890)],q,q+2,TX['yellow'],14)
def s10(b):
    L=open('src_code/universal_transformer_util.py').read().split('\n'); f=lambda a,z:[l[4:] for l in L[a-1:z]]
    for i,(s,c,t,a,z) in enumerate((('still running?','w',b[0]-.4,1118,1118),('over the limit now?','yellow',b[1],1121,1123),('add to the sum','p',b[2],1132,1132))):
        y=(230,430,730)[i]; h=(150,250,150)[i]; bx(90,y,410,h,s,c,46,None,t); K=f(a,z)
        with al(ez(t+.5)): box(530,y,1300,h,'#0B0D11',P[c][1],3,12)
        for j,l in enumerate(K):
            q=t+.8+j*.6; k=ez(q)
            with al(k): text(560,y+h/2+11+(j-(len(K)-1)/2)*54,l,28,'#F3EFF6',False,True)
    p=cue(2,"And the model"); pulse([(295,385),(295,425)],b[1]+.1,b[1]+1,INK,14); pulse([(295,685),(295,725)],b[2]+.1,b[2]+1,INK,14); pulse([(295,890),(1810,890)],p,p+2.2,TX['yellow'],14); pulse([(530,220),(1810,220)],b[0]+2,b[1]-.2,TX['w'],13); pulse([(530,420),(1810,420)],b[1]+2.8,b[2]-.2,TX['yellow'],13)
    note('universal_transformer_util.py, lines 1118 to 1132, without the comments. p is the new chance, threshold is the limit.')
ST=['Sandra journeyed to the hallway.','Mary went to the bathroom.','Mary took the apple there.','Mary dropped the apple.']
def s11(b):
    if G_()<b[1]-.05:
        r,q=cue(0,'it reads'),cue(0,'where is'); n1,n2=cue(0,'Mary went'),cue(0,'she took')
        for i,s in enumerate(ST): bx(110,250+i*125,900,105,s,'gray',42,None,.1+i*.45)
        for i,t in ((1,n1),(2,n2)): glow(102,242+i*125,916,121,t)
        bx(1130,310,670,130,'Where is the apple?','in',48,None,q); arrow((1465,455),(1465,585),n2+.8,INK,7); bx(1130,600,670,130,'bathroom','out',50,None,n2+1.2); label(560,820,'two facts',cue(0,'two facts'),'yellow',48); pulse([(1020,427),(1125,660)],n2+.6,n2+1.6,TX['yellow'],14); pulse([(1020,552),(1125,660)],n2+.6,n2+1.6,TX['yellow'],14)
    else:
        t,q=cue(1,'the more rounds'),cue(1,'And what'); label(90,255,'rounds on average',b[1]-.1,'gray',44,'l')
        vbars(330,790,[2.3,3.1,3.8],['1 fact','2 facts','3 facts'],'w',[t-1.2,t-.3,t+.6],320,130,430,3.8,sz=60)
        pulse([(310,875),(1570,875)],q,q+2,TX['yellow'],15); note('Average over all test samples (Section 3.1). The paper calls a round a “step”.')
def s12(b):
    W_=[[.26,.25,.25,.24],[.16,.34,.28,.22],[.08,.42,.35,.15],[.03,.47,.43,.07]]; a,r,f,q=cue(0,'At first'),cue(0,'Round by round'),cue(0,'the facts that'),cue(0,"Real language"); T_=[a+.3,r,r+.8,f-.2]
    label(90,275,'Where is the apple?',.1,'in',44,'l')
    for i,s in enumerate(ST): label(90,400+i*125,s,.1+i*.1,INK,40,'l',690)
    for x in (1,2): glow(78,340+x*125,1750,100,f+.3)
    for k in range(4):
        label(900+k*265,275,f'round {k+1}',T_[k],'gray',44)
        for i in range(4):
            v=W_[k][i]
            with al(ez(T_[k]+i*.08)): s=22+v*150; box(900+k*265-s/2,388+i*125-s/2,s,s,mix(P['gray'][0],P['in'][1],min(1,.15+v*1.9)),None,0,8)
    label(1297,860,'bigger: it looks there more',a+.8,'in',44,w=1000); pulse([(90,890),(1800,890)],q,q+2.2,TX['yellow'],15); note('A sketch of what Section 3.1 describes, not measured values. The real pattern in Figure 6 is less clean.')
def s13(b):
    a,t,g,u=cue(0,'Both models'),cue(0,'Then they copy'),cue(0,'The Transformer gets'),cue(0,'The Universal'); p,q=cue(1,'Only about'),cue(1,'And how')
    label(90,262,'training: 40 digits',a,'gray',44,'l'); label(90,342,'test: 400 digits',t,'gray',44,'l')
    with al(ez(a)): box(600,228,122,44,P['gray'][1],None,0,4)
    with al(ez(t)): box(600,308,1220*ez(t,1),44,P['gray'][1],None,0,4)
    pulse([(600,385),(1820,385)],t+1.1,t+3.8,INK,14); pulse([(600,590),(1650,590)],g+1,u-.2,INK,14); pulse([(600,725),(1600,725)],u+1.2,u+3,INK,14); pulse([(600,725),(1600,725)],b[1],p-.1,INK,14)
    label(90,440,'digits right',g-.4,INK,42,'l'); hbars([('Transformer',53,'gray',g,'53%'),('Universal Transformer',91,'w',u,'91%')],y=470,x=600,W=1050,h=105,gap=135,mx=100)
    label(90,800,'whole row right',p,INK,42,'l'); label(600,800,'Transformer 3%',p+.6,'gray',44,'l'); label(1000,800,'Universal Transformer 35%',p+1.2,'w',44,'l',820); pulse([(600,850),(1800,850)],q,q+2.2,TX['yellow'],15)
def s14(b):
    k,i_,a,d,c=cue(0,'the keys'),cue(0,'with is'),cue(0,'or with are'),cue(0,'The keys decide'),cue(0,'But the cabinet'); X=[]
    for i,s in enumerate(('The','keys','to','the','cabinet','…')):
        kk='out' if i==1 and G_()>d else 'err' if i==4 and G_()>c else 'gray'; bx(140+i*280,250,250,104,s,kk,50,None,k-.2+i*.15 if i else .1)
    bx(560,430,330,110,'is','err' if G_()>c else 'gray',56,None,i_); bx(1020,430,330,110,'are','out' if G_()>d else 'gray',56,None,a); arrow((580,365),(1080,422),d+.3,TX['out'],7) if 0 else path([(545,362),(545,392),(1185,392),(1185,424)],d+.2,TX['out'],7)
    label(1385,412,'trap',c+.2,'err',46)
    pulse([(140,380) if 0 else (560,565),(1350,565)],a+.8,a+2.6,INK,14); pulse([(140,236),(1790,236)],c+.6,c+2.8,INK,14)
    if G_()>b[1]-.05:
        u,q=cue(1,'the Universal'),cue(1,"Then the"); label(90,635,'five traps',b[1],INK,44,'l'); hbars([('Transformer',88.3,'gray',u-.8,'88%'),('Universal Transformer',90.7,'w',u+.2,'91%')],y=660,x=620,W=1000,h=92,gap=115,mx=100); pulse([(620,880),(1800,880)],q,q+2,TX['yellow'],14); note('With stopping per word. Without it, the Universal Transformer gets 89%.')
def s15(b):
    t,g,w,u,q=.1,cue(0,'to German'),cue(0,'With the same'),cue(0,'the Universal'),cue(0,"The name")
    bx(150,250,680,130,'The house is small.','gray',48,None,t); label(490,440,'English',cue(0,'English'),'gray',44); arrow((845,315),(1075,315),g,INK,8); bx(1090,250,680,130,'Das Haus ist klein.','w',48,None,g+.2); label(1430,440,'German',g+.2,'w',44)
    label(90,555,'translation score',w,'gray',44,'l'); hbars([('Transformer',28.0,'gray',w+.8,'28.0'),('Universal Transformer',28.9,'w',u+.4,'28.9')],y=590,x=620,W=950,h=105,gap=140); pulse([(620,870),(1700,870)],q,q+2,TX['yellow'],15); note('The sentence is an example. Score: BLEU. Test: WMT 2014. Universal Transformer without stopping per word.')
def s16(b):
    m,a,n_,f,q=cue(0,'With enough'),cue(0,'compute anything'),cue(0,'A normal'),cue(0,'its number of'),cue(1,"In practice")
    for r,(t,c) in enumerate(((.1,'w'),(n_,'gray'))):
        y=290+r*300
        for j in range(4 if r==0 else 3):
            with al(ez(t+j*.15)): box(150+j*150,y,130,170,P[c][0] if r==0 else P[FOUR[j]][0],P[c][1] if r==0 else P[FOUR[j]][1],4,12)
        label(150,y+220,('as many rounds as it takes','fixed number of layers')[r],t+.4 if r==0 else f,c,42,'l',780)
        if r==0: label(790,y+110,'…',.7,'w',80)
        arrow((900,y+85),(1060,y+85),a-.4 if r==0 else f+.6,INK,8)
    with al(ez(a)): box(1100,270,640,210,P['out'][0],P['out'][1],4,14)
    label(1420,365,'anything a computer can',a,INK,46,w=600); label(1420,430,'in theory',a+.4,'out',44)
    bx(1100,580,640,190,'not everything','err',50,None,f+.9); label(490,250,'',.1); pulse([(150,850),(1740,850)],q,q+2,TX['yellow'],15); note('This needs enough memory, and more rounds for longer inputs.')
def s17(b):
    a,n_=cue(0,"adding"),cue(0,'almost never')
    label(90,265,'long additions, complete result right',.1,'gray',44,'l')
    for i in range(100):
        with al(ez(.2+(i%50)*.01)): box(90+(i%50)*35,300+(i//50)*90,29,78,P['gray'][0],P['gray'][1],2,5)
        if i<2:
            with al(ez(n_+i*.3)): box(90+(i%50)*35,300,29,78,P['w'][1],None,0,5)
    label(90,535,'2 of 100',n_+.6,'w',50,'l'); label(1822,535,'Transformer: 0',n_+1.2,'gray',44,'r'); pulse([(90,578),(1800,578)],n_+1.4,n_+3.2,INK,13)
    if G_()>b[1]-.2:
        t,s,w=cue(1,'in translation'),cue(1,'letting each'),cue(1,'slightly worse'); label(90,660,'translation',t,'gray',44,'l')
        for i,wd in enumerate(('Das','Haus','ist','klein')):
            y=700; bx(90+i*330,y,190,96,wd,'gray',42,None,s+i*.15)
            for r in range((1,3,1,2)[i]):
                with al(ez(s+.3+i*.15+r*.15)): box(90+i*330+r*66,y+108,56,44,P['w'][1],None,0,6)
        label(1420,765,'slightly worse',w,'err',48,'l',420); arrow((1390,705),(1390,850),w,TX['err'],8); pulse([(90,880),(1300,880)],w+.8,w+2.8,INK,14); note('The rounds for each word are an example.')
def s18(b):
    o,n_,s=cue(0,'again and'),cue(0,'instead of'),cue(0,'And every')
    bx(200,270,560,190,'one block','w',64,None,.1); L=[(480,470),(480,540),(130,540),(130,365),(192,365)]; path(L,o,TX['w'],9); pulse(L,o+.8,o+2.4,INK,15)
    for i in range(4):
        with al(ez(n_+i*.12)): box(280,840-i*62,400,50,P[FOUR[i]][0],P[FOUR[i]][1],3,8)
    strike(260,650,440,250,n_+.9)
    for i,(w,k) in enumerate(zip(WD,(2,4,1,3))):
        y=250+i*140; bx(880,y,220,104,w,'gray',44,None,s+i*.15)
        for r in range(k):
            with al(ez(s+.3+i*.15+r*.12)): box(1125+r*130,y,116,104,P['w'][0],P['w'][1],3,8)
        label(1125+k*130+10,y+68,'done',s+.8+i*.2,'out',44,'l',180)
    label(1330,880,'arxiv.org/abs/1807.03819',cue(0,"it's done"),TEAL,40)
