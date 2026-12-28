import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# calculating = blue, messages = orange, MegaScale = pink, the earlier system = gray, slow = yellow, broken = red, healthy = green
kit.FIGPRE='Paper: '
MS,MG='pink','gray'
CH=['1 Two problems','3.1 The model','3.2 Messages','3.5 Starting','4 When it breaks','5 Slow machines','6 Results','Limits']
kit.SEC={0:'#DDE1E8',1:TX['purple'],2:TX['blue'],3:TX['yellow'],4:TX['red'],5:TX['orange'],6:TX['green'],7:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Two hard problems'),'s02':(0,'Section 1','How busy is a card?'),'s03':(2,'Section 3.2','Send while you calculate'),'s04':(1,'Section 3.1','Small changes to the model'),'s05':(6,'Section 6.1','Step by step'),'s06':(3,'Section 3.5','A slow start'),'s07':(4,'Section 4.1','A machine goes quiet'),'s08':(4,'Section 4.4','Saving in two steps'),'s09':(5,'Section 5.1','Slow, not broken'),'s10':(6,'Section 6.3','Slower and slower'),'s11':(6,'Section 6.1','At full size'),'s12':(6,'Section 6.2','Weeks of training'),'s13':(7,'Limits','What to keep in mind'),'s14':(7,'In short','What to remember')}
FIG={'s02':'Table 2','s03':'Figure 4','s05':'Table 3','s07':'Figure 5','s09':'Figure 7','s10':'Figure 12','s11':'Table 2','s12':'Figure 11','s13':'Sections 6 and 6.2'}
def END():
    "second where the last spoken line of this scene is over: nothing that repeats goes on after it"
    sid,L,b,D=kit.CUR; n=len(L)-1; return b[n]+D.get(f'{sid}_{n}',len(L[n][0])/16.5)+.5
def glow(x,y,w,h,t,c='yellow',n=2,d=1.2):
    "a frame that lights up n times and goes away: look here"
    q=lin(t,n*d); a=math.sin(q*n*math.pi)**2 if 0<q<1 else 0
    if a>0:
        with al(a): box(x,y,w,h,None,TX[c],6,14)
def boat(y,t,cols=None,speed=2.2,gone=None,up=0,stop=1e9,n=12):
    "a long boat with n rowers; the oars move together until stop"
    cols=cols or {}; u=min(G_(),stop,END()); a=math.sin(u*speed); kit.G.log.append(round(a,2))
    with al(ez(t)):
        poly([(130,y),(1790,y),(1700,y+110),(220,y+110)],P['blue'][0],P['blue'][1],4)
        for i in range(n):
            x=250+i*129; line([(x+10,y-10),(x+10+70*a,y+185)],P['yellow'][1],8)
    for i in range(n):
        if i!=gone: person(250+i*129,y-150,40,t,cols.get(i,'gray'))
def field(x,y,nx,ny,s,g,t,col,a=1):
    with al(ez(t)*a):
        for i in range(nx*ny): box(x+(i%nx)*(s+g),y+(i//nx)*(s+g),s,s,col(i),None,0,4)
def s00(b): title_slide(b[0],'MegaScale',['Scaling Large Language Model Training','to More Than 10,000 GPUs'],'Ziheng Jiang, Haibin Lin, Yinmin Zhong, Qi Huang, Yangrui Chen, et al.','ByteDance, Peking University · February 2024',[('Paper','arxiv.org/abs/2402.15627')])
def s01(b):
    if G_()<b[1]-.05:
        s,i,e=cue(0,'If one rower'),cue(0,'If one falls'),cue(0,'someone else')
        c={4:'yellow'} if s<G_()<i else {8:'red'} if i<=G_()<e+.6 else {8:'green'} if G_()>=e+.6 else {}
        boat(560,.1,c,1.1 if s<G_()<i else 2.2)
        label(960,280,'everyone pulls together',cue(0,'Everyone'),INK,50) if G_()<s else label(960,280,'one is slow: all are slow',s+.3,'yellow',50) if G_()<i else label(960,280,'one is ill: someone steps in',i+.3,'green',50)
    else:
        u,k=cue(1,'keep every'),cue(1,'keep the job')
        bad=(133,512,801); field(90,220,60,12,24,5,b[1]+.05,lambda i:P['red'][1] if i in(133,405,640) and G_()>k+.4 else mix('#24465C',P['blue'][1],.25+.45*(math.sin(i*1.7+min(G_(),END())*2.4)>0) if G_()>u else .1)); kit.G.log.append(round(min(G_(),END())*4))
        label(960,630,'each square: many cards',cue(1,'Thousands'),'gray',40)
        bx(120,700,800,150,'1. keep every card busy','blue',50,None,u); bx(1000,700,800,150,'2. keep the job running','red',50,None,k)
def s02(b):
    m,u,e=cue(0,'the most'),cue(0,'the useful'),cue(0,'With an earlier')
    label(120,260,'the most a card could do',m,INK,44,'l'); 
    with al(ez(.1)): box(120,285,1500,130,NEU,GRB,4,12)
    with al(ez(u)): box(126,291,1488*.5*ez(u,1),118,P['blue'][1],None,0,8)
    label(150,365,'useful work',u+.5,BG,46,'l')
    for y,n,v,c,t in ((510,'an earlier system',41.2,MG,e),(710,'MegaScale',55.2,MS,cue(1,'MegaScale'))):
        label(120,y,n,t,c,46,'l')
        with al(ez(t)): box(120,y+20,1500,110,None,LINE,3,10); box(120,y+20,1500*v/100*ez(t+.3,1),110,P[c][1],None,0,10)
        label(140+1500*v/100,y+94,f'{v}%',t+1,c,54,'l')
    q=cue(1,'How did'); glow(112,722,1500*.552+16,126,q,MS,2); glow(110,275,1520,150,m+.6,'gray',1)
    note('A model with 175 billion parameters, on 12,288 cards. The earlier system: Megatron-LM.')
def s03(b):
    x0,W=420,190; s,c1,st,ag=cue(0,'they keep'),cue(0,'a card calculated'),cue(0,'then stopped'),cue(0,'then calculated')
    for i in range(4): bx(300+i*380,215,190,120,'card','blue',46,None,.1+i*.15)
    for i in range(3):
        for z in range(3): pulse([(500+i*380,275),(670+i*380,275)],s+z*1.1+i*.2,s+z*1.1+i*.2+.9,TX['orange'],15)
    for i in range(3):
        for z in range(2): pulse([(500+i*380,275),(670+i*380,275)],1.4+z*1.6+i*.2,2.4+z*1.6+i*.2,TX['orange'],15)
    label(390,498,'before',c1-.6,MG,46,'r')
    x=x0
    for i in range(4):
        for n,c,w,t in (('calculate','blue',W,c1 if not i else ag+i*.35),('send','orange',130,st if not i else ag+i*.35+.15)):
            with al(ez(t)): box(x,440,w-6,96,P[c][0],P[c][1],3,8); text(x+w/2-3,502,n,38 if w>150 else 36,INK,1,an='c')
            x+=w
    m=cue(1,'MegaScale sends'); n=cue(1,'while the card'); h=cue(1,'So much')
    label(390,658,'MegaScale',b[1],MS,46,'r')
    for i in range(4):
        with al(ez(n+i*.4)): box(x0+i*W,600,W-6,96,P['blue'][0],P['blue'][1],3,8); text(x0+i*W+W/2-3,662,'calculate',38,INK,1,an='c')
        with al(ez(m+.2+i*.5)): box(x0+(i+.4)*W,710,124,96,P['orange'][0],P['orange'][1],3,8); text(x0+(i+.4)*W+62,772,'send',36,INK,1,an='c')
    xe=x0+4.1*W+6
    with al(ez(h)): line([(xe+22,590),(xe+22,820)],TX['green'],5,1,False,[12,10])
    label(xe+50,715,'done sooner',h+.3,'green',48,'l'); glow(x0-12,428,1290,120,cue(0,'then calculated')+1.6,'gray',1); glow(xe+34,650,420,100,h+1,'green',1)
    note('An illustration: the lengths are not measured.')
    pulse([(300,905),(1620,905)],b[1]+10.9,b[1]+12.9,TX['yellow'],12)
WD='The cat sat on the mat'.split()
def s04(b):
    if G_()<b[1]-.05:
        l,n,h=cue(0,'each layer'),cue(0,'Normally'),cue(0,'Here, both')
        label(500,250,'before',n,MG,46); label(1400,250,'now',h,MS,46)
        bx(300,290,400,130,'block 1','blue',50,None,l-.6); bx(300,560,400,130,'block 2','purple',50,None,l); arrow((500,430),(500,550),n)
        with al(ez(.1)): box(250,270,500,440,None,LINE,3,16,[12,10]); text(500,775,'one layer',44,INK,an='c')
        bx(1080,425,300,130,'block 1','blue',50,None,h); bx(1420,425,300,130,'block 2','purple',50,None,h+.2)
        if G_()>h:
            with al(ez(h)): box(1040,270,720,440,None,LINE,3,16,[12,10])
        for z in range(4): pulse([(500,430),(500,550)],n+.5+z*2,n+1.3+z*2,TX['yellow'],14)
        glow(240,260,520,460,cue(0,'the model itself'),MS,1); glow(240,260,520,460,cue(0,'Two changes'),MS,2)
        glow(290,280,420,150,n+.4,'yellow',1); glow(290,550,420,150,n+1.6,'yellow',1); glow(1070,415,320,150,h+.6,'yellow',2); glow(1410,415,320,150,h+.6,'yellow',2)
        label(1400,775,'both at the same time',h+1,MS,44)
    else:
        w0,le,te=cue(1,'each word'),cue(1,"That's less"),cue(1,'In a test'); cur=5; x=[]; p=330
        for i,w in enumerate(WD):
            W=196; inw=cur-3<=i<cur and G_()>w0+.5
            with al(ez(b[1]+i*.04)): box(p,330,W,100,P['yellow'][0] if i==cur and G_()>w0 else P['blue'][0] if inw else NEU,P['yellow'][1] if i==cur and G_()>w0 else P['blue'][1] if inw else LINE,4,10); text(p+W/2,398,w,52,INK if i==cur or inw or G_()<w0 else '#8790A0',1,an='c')
            x.append((p,p+W)); p+=W+16
        for k in range(3):
            xa=(x[cur][0]+x[cur][1])/2; xb=(x[cur-1-k][0]+x[cur-1-k][1])/2; path([(xa,325),(xa,290-k*14),(xb,290-k*14),(xb,325)],w0+.6+k*.35,TX['blue'],5)
        for i in range(2):
            with al(ez(le+i*.2)): line([(x[i][0]+20,415),(x[i][1]-20,345)],TX['red'],7)
        with al(ez(te)): line([(560,590),(560,870),(1240,870)],LINE,4)
        f=lambda u,d: (560+680*u,600+225*(1-math.exp(-4*u))+d*math.sin(u*13))
        curve([f(j/40,3) for j in range(41)],TX[MG],te+.3,1.8,7); curve([f(j/40,-4) for j in range(41)],TX[MS],te+1,1.8,7)
        label(1270,800,'before',te+1.4,MG,44,'l'); label(1270,862,'with both changes',te+2,MS,44,'l'); label(540,740,'mistakes',te,INK,42,'r')
        glow(315,315,1290,130,cue(1,'But the cards'),MS,2)
        note('The curves are a drawing. The test used 13 billion parameters.')
def s05(b):
    D=[('at the start',47.7,.1),('faster model',53.3,cue(0,'First came')),('hidden messages',59.5,cue(0,'Then the hidden')),('faster basic operations',62.3,cue(1,'Then came')),('larger batches',65.3,cue(1,'larger batches'))]
    for i,(n,v,t) in enumerate(D):
        y=215+i*132; u=1000/68; p=D[i-1][1] if i else 0; t=max(.1,t)
        label(590,y+68,('+ ' if i else '')+n,t,INK,44,'r',500)
        with al(ez(t+.1)): box(620,y+10,(p*u if i else v*u*ez(t,.8)),90,P[MG][1],None,0,6)
        if i:
            with al(ez(t+.3)): box(620+p*u,y+10,(v-p)*u*ez(t+.3,.9),90,P[MS][1],None,0,6)
        label(640+v*u,y+72,f'{v}%',t+.9,MS if i else MG,48,'l')
    glow(620+53.3*1000/68-8,215+2*132,6.2*1000/68+16,110,cue(0,'that was the'),'yellow',2); glow(600,205+4*132,1200,124,cue(1,'A batch is'),MS,2); glow(600,205,1200,652,cue(1,"And then it"),MS,2)
    note('Useful work compared with the most possible, for 175 billion parameters on 256 cards. Row 4 also includes small fixes.')
def s06(b):
    o,s=cue(0,'They all used'),cue(0,'it served'); f=cue(1,'uses a faster'); w=cue(1,'The cards also'); n=cue(1,'Now it takes')
    k=int(max(0,min(8,(G_()-s)/.9))) if G_()<b[1] else int(max(0,min(12,8+(G_()-f)*3))); kit.G.log.append(k)
    for i in range(12):
        done=i<k
        with al(ez(.1+i*.05)): box(90+(i%6)*150,225+(i//6)*105,130,88,P['green' if done else 'blue'][0],P['green' if done else 'blue'][1],4,10)
    label(535,475,'cards',.4,'blue',42)
    bx(1260,250,400,150,'one shared list','yellow',46,None,o); arrow((1000,325),(1245,325),o+.3)
    for z in range(8): pulse([(1000,325),(1245,325)],s+z*.9,s+z*.9+.6,TX['blue'],14)
    for z in range(6): pulse([(1000,325),(1245,325)],f+z*.3,f+z*.3+.3,TX['green'],14)
    for i,(nm,v,sh,c,t) in enumerate((('before',1047,'1,047 seconds',MG,cue(0,'that took')),('faster list',361,'361 seconds',MS,f+.6),('fewer stops, too',5,'under 5 seconds','green',w+.6))):
        y=520+i*125; label(440,y+64,nm,t,c,44,'r')
        with al(ez(t+.1)): box(470,y+8,max(8,960*v/1047*ez(t+.1,1.6 if i==0 else .8)),84,P[c][1],None,0,6)
        label(490+960*v/1047,y+66,sh,t+.8,c,46,'l')
    glow(465,770,460,84,n,'green',2); glow(80,215,910,213,cue(1,'The job is'),'green',2)
    note('Time to connect 2,048 cards. With more than 10,000 cards: under 30 seconds.')
def s07(b):
    h,q,p,te=cue(0,'keeps sending'),cue(0,'If one'),cue(0,'the training pauses'),cue(0,'test themselves')
    o,hl,g,la=cue(1,'is taken out'),cue(1,'a healthy'),cue(1,'Then the training'),cue(1,'the last save'); bad=2; r=G_()>g
    H=min(G_(),END()); kit.G.log.append(int(H*5))
    for i in range(6):
        x=90+i*295; dead=i==bad and G_()>q; out=ez(o,.8) if i==bad else 0
        with al(ez(.1+i*.08)*(1-out)): bx(x,225+out*60,265,140,'machine','red' if dead else 'yellow' if te<G_()<o and i!=bad else 'blue',46)
        if i==bad and G_()>hl:
            with al(ez(hl)): bx(x,225,265,140,'machine','green',46)
        if not dead or G_()>hl+.4:
            pts=[(x+10+j*9.4,450-(46 if (j+int(H*9))%14==0 else -20 if (j+int(H*9))%14==1 else 0)) for j in range(27)]
            with al(ez(h if i!=bad or G_()<q else hl+.4)): line(pts,TX['green'],4)
        elif G_()<o: line([(x+10,450),(x+255,450)],TX['red'],5)
    st=[('running',.1,'blue'),('one is quiet',q+.2,'red'),('pause, and test',p,'yellow'),('swap',o,'orange'),('back to the last save',g,'purple')]
    now=[s for s in st if G_()>=s[1]] or st[:1]; s,t,c=now[-1]; label(960,575,s,t,c,54)
    sv=[.2,.4,.6]; u=lerp(.12,.72,min(1,max(0,G_()/max(1,p)))) if G_()<g else lerp(.72,.6,ez(g,.9)) if G_()<g+1 else min(.95,.6+.05*(H-g-1))
    label(120,680,'training so far',h,INK,44,'l')
    with al(ez(h)): box(120,720,1680,70,NEU,GRB,3,10); box(124,724,1672*u,62,P['blue'][1],None,0,8)
    for k in range(3):
        with al(ez(h+.5+k*.2)): line([(120+1680*sv[k],705),(120+1680*sv[k],805)],TX['purple'],7)
    label(120+1680*.6,865,'last save',h+1,'purple',46); glow(120+1680*.6-130,815,260,72,la,'purple',2); glow(120+1680*.2-30,695,1680*.4+60,120,cue(1,"But saving"),'purple',2)
    note('Each machine holds several cards. The progress bar is a drawing.')
def s08(b):
    c,q,bk=cue(0,'First, each'),cue(0,"That's quick"),cue(0,'back to training'); w=cue(1,'writes the copy'); h=cue(1,'a helper')
    for i,(n,cc,t) in enumerate((('card','blue',.1),('memory','yellow',cue(0,'into the memory')),('storage','green',cue(1,'slow storage')))): bx(120+i*640,230,400,190,n,cc,56,None,t)
    arrow((530,325),(750,325),c+.6,TX['yellow'],12); label(640,290,'seconds',q,'yellow',44,w=210)
    arrow((1170,325),(1390,325),w,TX['green'],6); label(1280,290,'slower',cue(1,'slow storage')+.5,'green',44,w=210)
    for z in range(2): pulse([(530,325),(745,325)],c+1+z,c+1.6+z,TX['yellow'],18)
    for z in range(2): pulse([(1170,325),(1385,325)],w+.8+z*2,w+2.8+z*2,TX['green'],18)
    label(120,565,'the card',.5,'blue',46,'l')
    with al(ez(.4)): box(120,595,560,110,P['blue'][0],P['blue'][1],4,10); text(400,668,'training',50,INK,1,an='c')
    with al(ez(c+.8)): box(690,595,170,110,P['yellow'][0],P['yellow'][1],4,10); text(775,667,'copy',46,INK,1,an='c')
    with al(ez(bk)): W=930*ez(bk,1.4); box(870,595,max(20,W),110,P['blue'][0],P['blue'][1],4,10)
    label(1335,668,'training',bk+.9,INK,50)
    with al(ez(h)): box(870,745,max(20,760*ez(h,3)),110,P['green'][0],P['green'][1],4,10)
    label(840,817,'a helper',h,'green',46,'r'); label(1250,817,'writes to storage',h+2.2,INK,46)
    glow(1390-640*2-10,220,420,210,cue(1,'But what if'),'yellow',2)
def s09(b):
    if G_()<b[1]-.05:
        t0,a,sl=cue(0,'A few'),cue(0,'as in'),cue(0,'waits for')
        for i in range(6):
            slow=i==3; y=225+i*108; u=lin(t0+.3,2.6); L=min(1,u*1.1/(1.1 if slow else 1)) ; L=u*(1.25 if slow else 1.0) if not slow else u*1.25; L=min(1.25,u*1.25) if slow else min(1,u*1.25)
            label(400,y+62,'machine',.1+i*.1,'yellow' if slow and G_()>t0+2.4 else INK,44,'r')
            with al(ez(t0)): box(430,y+10,max(8,900*L),76,P['yellow' if slow and G_()>t0+2.4 else 'blue'][1],None,0,8)
            if not slow and G_()>a:
                with al(ez(a+i*.12)): box(1340,y+10,215,76,None,GRB,4,8,[10,8])
        label(1585,310,'waiting',a+.4,MG,46,'l'); label(1585,611,'the slowest',sl,'yellow',44,'l',250); glow(420,225+3*108-2,1150,100,sl+.2,'yellow',2)
        note('A drawing. In the paper, slow machines took about 10% longer.')
    else:
        import random; r=random.Random(3); V=[r.random() for _ in range(462)]; S=(97,301); m=cue(1,'turned'); s=cue(1,'The slow ones'); o=cue(1,'taken out'); now=int(max(0,(G_()-b[1])*190)); kit.G.log.append(min(now,462))
        q=ez(m,1); hot=ez(s-.4,.6)
        def col(i):
            if i in S: return mix(mix('#3A4350','#2D6A86',q),P['yellow'][1],hot) if G_()<o else mix(P['yellow'][1],BG,ez(o,.8))
            return mix('#3A4350',mix('#1F4E68','#3A86A8',V[i]),q) if i<now else '#2A303A'
        field(100,235,42,11,33,8,b[1]+.02,col)
        for i in S: glow(100+(i%42)*41-10,235+(i//42)*41-10,53,53,s+.2,'yellow',3)
        label(960,785,'each square: one machine',b[1]+.3,INK,46); label(960,860,'about 1 in 200 was slow',s+.8,'yellow',46)
        note('A drawing of the color map, not the measured one.')
    pulse([(300,905),(1620,905)],b[1]+9.5,b[1]+11.5,TX['yellow'],12)
def s10(b):
    x0,x1,y0,y1=150,960,800,270; c,irr,o,f=cue(1,'It was the code'),cue(1,'small clean-up'),cue(1,'They pushed'),cue(1,'After the fix'); g=cue(0,'got slower')
    label(150,235,'speed',.1,INK,44,'l'); label(555,865,'training time',.3,'gray',42)
    with al(ez(.1)): line([(x0,y1),(x0,y0),(x1,y0)],LINE,4)
    w=lambda j:8*math.sin(j*1.7)+5*math.sin(j*.6)
    curve([(lerp(x0,x1,j/60),340+(j/60)**1.2*300+w(j)) for j in range(61)],TX['red'],g-.6,4,8); curve([(lerp(x0,x1,j/60),325+w(j+3)*.7) for j in range(61)],TX['green'],f+.4,2,8)
    label(700,680,'before the fix',g+1,'red',44); label(560,290,'after the fix',f+1.4,'green',44)
    ca=cue(0,'But the calc'); fix=ez(f,1); base=['blue']*4
    for i in range(4):
        y=290+i*120; label(1115,y+56,'card',ca+i*.1,INK,40,'r'); x=1140
        for k in range(3):
            with al(ez(ca+.2+k*.6+i*.1)): box(x,y,130,84,P['blue'][1],None,0,8)
            x+=140
            if (i,k) in ((0,0),(2,0),(2,1),(3,1)):
                e=ez(irr+.3+k*.6)*(1-fix); 
                with al(e): box(x,y,62,84,P['orange'][1],None,0,8)
                x+=72*ez(o,1)*(1-fix) if True else 0
        
    label(1370,810,'the calculations: same as ever',ca+.6,'blue',42,w=640) if G_()<irr else label(1370,810,'clean-up jobs',irr+.3,'orange',46) if G_()<o else label(1370,810,'out of step',o+.4,'orange',46) if G_()<f else label(1370,810,'in step again',f+.6,'green',46)
    glow(1125,275,440,474,cue(0,'So what'),'yellow',2)
    note('Drawings of the effect, not measured curves.')
def s11(b):
    D=[(3072,48.7,59.1),(6144,47.8,57.3),(8192,43.3,54.9),(12288,41.2,55.2)]; F=['1.21×','1.19×','1.26×','1.34×']; l=cue(0,'MegaScale was'); a=cue(0,'With fewer'); y0=800
    with al(ez(.1)): line([(110,y0),(1810,y0)],LINE,4)
    for k,(n,c,t) in enumerate((('an earlier system',MG,.3),('MegaScale',MS,l))):
        with al(ez(t)): box(520+k*520,212,40,40,P[c][1],None,0,6)
        label(580+k*520,248,n,t,c,44,'l')
    for i,(n,u,v) in enumerate(D):
        x=130+i*430; t=.2 if i==3 else a+.2+i*.7; label(x+165,856,f'{n:,} cards',t,INK,42)
        for j,(z,c) in enumerate(((u,MG),(v,MS))):
            q=t+.3 if j==0 else (l+.2 if i==3 else t+.3); H=470*z/62*ez(q,.8)
            with al(ez(q)): box(x+j*170,y0-H,155,H,P[c][1],None,0,8)
            i==3 and label(x+j*170+78,y0-470*z/62-16,f'{z}%',q+.5,c,42)
        label(x+248,y0-60,F[i],(l+1.2) if i==3 else t+1,BG,46)
    glow(1405,275,350,535,l+1.6,MS,2); glow(1405,275,350,535,cue(0,'Which change'),MS,2)
    note('Useful work compared with the most possible, for 175 billion parameters. In the bars: how much faster MegaScale was.')
def s12(b):
    import random; r=random.Random(7); cuts=sorted(r.random() for _ in range(38)); cols=['#F5907C','#8CC8E8','#A5D696','#EBD67A','#C9B2F0']; x0,x1=130,1790
    f=lambda u:300+230*(1-math.exp(-u*4)); re=cue(0,'The training had'); wk=cue(0,'several weeks')
    label(130,250,'mistakes: lower is better',.1,INK,44,'l')
    with al(ez(.1)): line([(x0,280),(x0,570),(x1,570)],LINE,4)
    now=lin(.4,cue(0,'kept getting')+.6); e=[0]+cuts+[1]; kit.G.log.append(round(now,2))
    for i,(a,c) in enumerate(zip(e,e[1:])):
        c=min(c,now)
        if c>a: line([(lerp(x0,x1,a+(c-a)*k/6),f(a+(c-a)*k/6)) for k in range(7)],cols[i%5],9)
    label(1790,620,'several weeks',wk,'gray',42,'r'); label(1100,400,'new color: a restart',re,INK,46,'l')
    for i,(n,s,c,t) in enumerate((('over 90%','fixed automatically','green',cue(1,'Most problems')),('under 10 min','to find a problem','orange',cue(1,'And after')),('within 15 min','back where it was','blue',cue(1,'only minutes')))): 
        with al(ez(t)): box(90+i*590,680,560,205,P[c][0],P[c][1],4,16); text(370+i*590,775,n,62,INK,1,an='c'); text(370+i*590,845,s,44,TX[c],1,an='c')
        glow(80+i*590,670,580,225,cue(1,"There was another")+i*.3,c,1)
    note('A drawing of Figure 11 with fewer restarts than the real run. The times: average to find a failure, and the most to catch up.')
def s13(b):
    p,g=cue(0,'is private'),cue(0,"doesn't say"); o,n=cue(1,'one kind'),cue(1,'Clusters with')
    with al(ez(.1)): box(90,215,850,680,NEU,LINE,3,16)
    awake(50,10,190,250,650,320,.15,p,8,'blue',2,1.5)
    with al(ez(p)): box(420,370,190,150,P['yellow'][0],P['yellow'][1],6,14); line([(455,370),(455,320),(485,290),(545,290),(575,320),(575,370)],P['yellow'][1],12); dot(515,435,18,P['yellow'][1]); line([(515,435),(515,480)],P['yellow'][1],10)
    label(515,670,'a private model',p+.3,'yellow',50); label(515,770,'how good is it?',g+.2,INK,46)
    with al(ez(b[1])): box(980,215,850,680,NEU,LINE,3,16)
    field(1040,250,18,5,30,10,o,lambda i:P['blue'][1]); label(1405,520,'tested: Ampere cards',o+.4,'blue',48)
    with al(ez(n)):
        k=int(max(0,min(90,(G_()-n)*28))); kit.G.log.append(k)
        for i in range(90): box(1040+(i%18)*40,590+(i//18)*40,30,30,P['green'][1] if i<k*.6 else None,P['green'][1],2,4)
    label(1405,850,'being built: Hopper cards',n+.4,'green',48); glow(100,700,830,110,g+.5,'yellow',1)
def s14(b):
    s,w,q,p=cue(0,'send while'),cue(0,'watch every'),cue(0,'step in'),cue(0,"That's how")
    boat(680,.1,{i:'blue' for i in range(12)} if G_()>p else {8:'green'} if G_()>q+.4 else {},2.2)
    for i,(n,c,t) in enumerate((('send while calculating','orange',s),('watch every machine','yellow',w),('step in quickly','green',q))): bx(90+i*590,225,560,150,n,c,48,None,t)
    note('')
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s02': [(120, 662, 1500, 0, 0, 7.7)], 's03': [(141, 828, 1553, 0, 1, 7.6)], 's06': [(90, 505, 880, 0, 0, 1.9)], 's10': [(150, 895, 1400, 0, 1, 11.7)]}
moves(globals(),MOVE)
