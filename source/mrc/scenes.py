import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
kit.FIGPRE='Paper: '
PL=['#5AA9E6','#6FCF97','#F2C94C','#EB8A5B','#BB8FE0','#4FC3C7','#E58FA3','#A8B65C']   # one color per plane. red = broken, yellow = crowded, gray = the usual way
CH=['1 The problem','2 Eight planes','2.1 MRC','2.2 Fixed routes','3 Daily work','5.1 Real jobs','5.2 The test','In short']
kit.SEC={0:'#DDE1E8',1:TX['blue'],2:TX['green'],3:TX['yellow'],4:'#4FC3C7',5:TX['purple'],6:TX['orange'],7:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Everyone waits for the slowest'),'s02':(0,'Section 1','One transfer, one road'),'s03':(0,'Section 1','Three parts'),'s04':(1,'Section 2','Eight thin networks'),'s05':(1,'Section 2','More cables for each switch'),'s06':(1,'Section 2','Two layers are enough'),'s07':(1,'Section 2','A broken cable hurts less'),
's08':(2,'Section 2.1','Spread over many paths'),'s09':(2,'Section 2.1','A number picks the path'),'s10':(2,'Section 2.1','When a switch is full'),'s11':(2,'Section 2.1','Crowded or broken?'),'s12':(2,'Section 2.1','Paths come back'),'s13':(3,'Section 2.2','The route is in the packet'),'s14':(3,'Section 2.2','Easy to find the fault'),
's15':(5,'Section 5.1','A flickering plug'),'s16':(5,'Section 5.1','A silent switch'),'s17':(6,'Section 5.2.7','On 64 GPUs'),'s18':(4,'Section 3','Repairs can wait'),'s19':(7,'Limits','What stays open'),'s20':(7,'In short','What to remember')}
FIG={'s04':'Figure 1','s05':'Figure 1','s06':'Figure 1','s13':'Figure 2','s15':'Figure 6','s16':'Figure 8','s17':'Figure 16','s19':'Sections 5.1, 5.2.7'}
def END():
    "second where the last spoken line of this scene is over: nothing that repeats goes on after it"
    sid,L,b,D=kit.CUR; n=len(L)-1; return b[n]+D.get(f'{sid}_{n}',len(L[n][0])/16.5)+.5
def glow(x,y,w,h,t,c='yellow',n=2,d=1.2):
    "a frame that lights up n times and goes away: look here"
    q=lin(t,n*d); a=math.sin(q*n*math.pi)**2 if 0<q<1 else 0
    if a>0:
        with al(a): box(x,y,w,h,None,TX[c],6,14)
def sw(x,y,w,h,c,t,s=None,sz=40): bx(x-w/2,y-h/2,w,h,s or '',c,sz,None,t)
def at(p,q):
    "the point at part q of the way along p"
    L=[math.dist(a,b) for a,b in zip(p,p[1:])]; r=sum(L)*q
    for a,b,l in zip(p,p[1:],L):
        if r<=l: return a[0]+(b[0]-a[0])*r/l,a[1]+(b[1]-a[1])*r/l
        r-=l
    return p[-1]
def fly(p,t,c,d=.9,r=11,every=.3,n=1,end=1e9,van=False):
    "n dots (or little vans) along the points p, starting at t; none starts after end"
    for i in range(n):
        if t+i*every>end or t+i*every+d>END()+.4: break
        q=(G_()-t-i*every)/d; kit.G.log.append(round(max(0,min(1,q)),3))
        if 0<q<1:
            x,y=at(p,q)
            if van: box(x-r*1.7,y-r,r*2.5,r*2,c,None,0,4); box(x+r*.9,y-r*.45,r*.9,r*1.45,c,None,0,4); dot(x-r*.8,y+r*1.1,r*.42,INK); dot(x+r*.9,y+r*1.1,r*.42,INK)
            else: dot(x,y,r,c)
RD_=lambda:P['red'][1]
GN_=lambda:P['green'][1]
def s00(b):
    title_slide(b[0],['Resilient AI','Supercomputer Networking'],['using MRC and SRv6'],'OpenAI, Microsoft, AMD, Broadcom, NVIDIA','2026',[('Paper','cdn.openai.com/pdf/ … mrc-and-srv6.pdf')])
    for i in range(8): line([(1330,760),(1330+0+i*62,560),(1330+i*62,440),(1764,240)],PL[i],6,1,False)
    dot(1330,760,30,INK); dot(1764,240,30,INK)
def s01(b):
    c,e,n=cue(0,'Each one computes'),cue(0,'exchange'),cue(0,'next step'); s,l=cue(1,'waits for'),cue(1,'If one is'); late=G_()>b[1]-.05
    label(470,250,'compute',c,'blue',46); label(880,250,'exchange',e,'green',46)
    label(1210,250,'next step',n,'blue',46) if not late else None
    [glow(100,285+i*108,125,82,cue(0,'many graphics')+i*.3,'blue',1) for i in range(5)]
    for i in range(5):
        y=285+i*108; label(210,y+58,'GPU',.1+i*.06,INK,44,'r'); slow=i==3 and late
        with al(ez(c+i*.05)): box(240,y,460*ez(c+i*.05,.8),82,P['blue'][1],None,0,8)
        W=310 if not slow else lerp(310,760,ez(s+.2,1.2))
        with al(ez(e+i*.05)): box(720,y,W*ez(e+i*.05,.8),82,P['red' if slow else 'green'][1],None,0,8)
        if late and i!=3:
            with al(ez(s+.8)): box(1050,y,430,82,None,GRB,4,8,[12,10]); text(1265,y+55,'waiting',42,MUT,1,an='c')
        X=1060 if not late else lerp(1060,1500,ez(s+.2,1.2))
        with al(ez(n+i*.05)): box(X,y,300,82,P['blue'][1],None,0,8)
    label(960,880,'the slowest transfer sets the pace',s+1.6,'red',48) if late else None; glow(708,285+3*108-10,784,102,cue(1,"Often, it's"),'red',2)
def s02(b):
    A=[(240,320),(240,680)]; Z=[(1680,320),(1680,680)]; M=[(960,y) for y in(270,420,570,720)]
    t,u,br=cue(0,'picks one'),cue(0,'Two of them'),cue(1,'breaks'); al_=cue(1,'something')
    for p in A+Z:
        for m in M: line([p,m],'#3A4250',12,ez(.1))
    for k,(p,z,c,tt) in enumerate(((A[0],Z[0],PL[0],t),(A[1],Z[1],PL[3],u))):
        line([p,M[1]],c,8,ez(tt)); line([M[1],z],c,8,ez(tt+.4)); fly([p,M[1],z],tt+.6,c,2.6,15,1.3,14,br-2.4,True)
    for i,p in enumerate(A+Z): sw(*p,180,100,'gray',.1,'GPU',46)
    for m in M: dot(*m,26,'#59647A')
    with al(ez(br)): line([(905,375),(1015,465)],TX['red'],14); line([(1015,375),(905,465)],TX['red'],14)
    if G_()<br: label(960,220,'both are slow',cue(0,'both are'),'yellow',48); label(960,800,'empty roads',cue(0,'other roads'),'green',46); glow(885,532,150,226,cue(0,'other roads'),'green',2)
    else: label(960,220,'both stop',br+.4,'red',48); label(960,840,'something breaks all the time',al_,INK,48)
    if G_()>al_:
        for k in range(5): q=(M[k%4],(A+Z)[(k*3+1)%4]); x,y=at([q[0],q[1]],.5); glow(x-26,y-26,52,52,al_+.3+k*.5,'red',1,.9)
def s03(b):
    with al(ez(.1)): [box(90+i*600,215,540,660,None,LINE,3,14) for i in range(3)]
    for i,(a,c,w) in enumerate((('many thin networks','blue','Build many'),('many roads','green','Spread every'),('routes planned ahead','yellow','And plan'))):
        t=cue(0,w); x=90+i*600; label(x+270,800,a,t+.3,c,48,w=500)
        if i==0:
            for k in range(8): line([(x+50,290+k*52),(x+490,290+k*52)],'#38465A',12,ez(.2),False); line([(x+50,290+k*52),(x+490,290+k*52)],PL[k],12,ez(t+k*.1,.7),False)
        elif i==1:
            for k in range(7):
                p=[(x+50,470),(x+190,300+k*57),(x+350,300+k*57),(x+490,470)]; line(p,'#38465A',8,ez(.4),False); fly(p,t+.4+k*.13,PL[k%8],1.6,11,1.8,4)
        else:
            p=[(x+60,600),(x+200,600),(x+200,340),(x+360,340),(x+360,480),(x+480,480)]; line(p,'#38465A',10,ez(.6),False); line(p,TX['yellow'],10,ez(t,1.2),False)
            for k,q in enumerate((p[0],p[2],p[4],p[5])): 
                with al(ez(t+.3+k*.25)): dot(*q,20,INK)
            fly(p,t+1.6,PL[0],1.8,13,2,2,van=True)
    glow(80,205,560,680,cue(0,'So how'),'blue',2)
def s04(b):
    f,s,e,j=cue(0,'one fast'),cue(1,'eight slower'),cue(1,'Each one leads'),cue(1,"they're just")
    label(330,250,'usual',.1,MG_,46); bx(130,285,400,130,'network card','gray',46,None,.1); box(294,417,72,max(4,211*ez(f)),P['gray'][1],None,0,2); glow(118,273,424,154,cue(0,'network card'),'gray',2); label(395,540,'one fast port',f+.3,MG_,42,'l',300); bx(130,640,400,130,'one network','gray',46,None,f+.8)
    for k in range(3): fly([(330,435),(330,615)],f+1+k*.5,INK,.8,14,1.5,1)
    label(1270,250,'here',b[1],'blue',46); bx(760,285,1020,130,'network card','blue',46,None,b[1]+.1)
    for i in range(8):
        x=825+i*127; line([(x,417),(x,628)],PL[i],11,ez(s+i*.1))
        with al(ez(e+i*.28)): box(x-50,640,100,130,None,PL[i],5,10); text(x,724,str(i+1),50,PL[i],1,an='c')
        fly([(x,430),(x,620)],j+(i*3%8)*.1,INK,1.1,10,1.2,2)
    label(1270,850,'eight planes, side by side',e+2.4,'blue',46); glow(750,275,1040,150,cue(1,'So why'),'blue',2)
    note('Per card, 800 Gb/s in both designs: one port, or 8 ports of 100 Gb/s. Some of their systems use 4 ports of 200.')
def star(cx,cy,n,r0,r1,c,t,lw,s):
    a_=ez(t,1.6); kit.G.log.append(round(a_,3))
    for i in range(int(n*a_)): a=2*math.pi*i/n; line([(cx+r0*math.cos(a),cy+r0*math.sin(a)),(cx+r1*math.cos(a),cy+r1*math.sin(a))],c,lw)
def s05(b):
    s,m,f=cue(0,'A switch is'),cue(0,'With slower'),cue(1,'So each'); r=cue(1,'That makes')
    if G_()<b[1]-.05:
        star(500,510,64,100,260,TX['gray'],s,9,0); sw(500,510,170,110,'gray',.1,'switch',42); label(500,860,'64 fast cables',s+1.4,MG_,48)
        star(1420,510,256,100,260,TX['blue'],m,2.6,0); 
        if G_()>m-.3: sw(1420,510,170,110,'blue',m-.3,'switch',42)
        label(1420,860,'512 slower cables',m+1.2,'blue',48); glow(400,440,200,140,cue(0,'only handle'),'gray',2); glow(1140,225,560,570,m+2,'blue',1)
        note('Both switches handle the same total. On the right, each line stands for two cables.')
    else:
        q=ez(r,2.4); k=int(1300*q); kit.G.log.append(k)
        bx(810,215,300,120,'switches','blue',46,None,b[1]+.02)
        for i in range(10): line([(960,340),(150+i*180,425)],P['blue'][1],4,ez(f+i*.05))
        with al(1):
            for i in range(1300): 
                if i<max(k,60*ez(f)): box(120+(i%65)*26,440+(i//65)*17,20,12,PL[(i//5)%8],None,0,2)
        label(960,865,'room for 131,072 GPUs',r+1.6,INK,52); glow(105,430,1710,360,cue(1,"And there's"),'blue',2); note('A drawing: each small square stands for about 100 GPUs.')
MG_='gray'
def tree(x,y,lev,t,c,w=640):
    N={3:[8,6,3],2:[8,4]}[lev]; H=170
    R=[[(x+w*(i+.5)/n,y-l*H) for i in range(n)] for l,n in enumerate(N)]
    for l in range(lev-1):
        for a in R[l]:
            for z in R[l+1]: line([a,z],LINE,2,ez(t+l*.4))
    for l,r in enumerate(R):
        for p in r:
            with al(ez(t+l*.4)): box(p[0]-31,p[1]-23,62,46,P[c][0],P[c][1],3,8)
    return R
def s06(b):
    u,h,l,p=cue(0,'The usual'),cue(0,'Here, two'),cue(0,'So the longest'),cue(0,'It also takes')
    A=tree(130,730,3,.1,'gray'); label(450,250,'usual: 3 layers or more',u,MG_,46); B=tree(1130,730,2,h-.4,'blue'); label(1450,250,'here: 2 layers',h,'blue',46)
    pa=[A[0][0],A[1][1],A[2][1],A[1][4],A[0][7]]; pb=[B[0][0],B[1][1],B[0][7]]
    line(pa,TX['yellow'],9,ez(l,1.2),False); line(pb,TX['green'],9,ez(l+1,1),False); fly(pa,l+1.3,INK,2,14,2.2,3); fly(pb,l+2,INK,1.2,14,1.6,4)
    label(450,825,'5 or 7 switches on the way',l+1.2,'yellow',44,w=700); label(1450,825,'only 3',l+1.8,'green',46); label(1450,890,'⅔ of the optics, ⅗ of the switches',p+.3,INK,42,w=760); glow(1100,860,700,46,p+.8,'green',1)
    glow(1110,510,680,250,cue(0,'And what if'),'blue',2); note('Only a few switches are drawn. Lowest row: switches next to the GPUs.')
def s07(b):
    u,h,o=cue(0,'Usually'),cue(0,'Here, it has'),cue(0,'One less')
    for r,(n,k,c,lost,t,w) in enumerate((('usual: 32 thick cables',32,'gray','−3%',.1,90),('here: 256 thin cables',256,'blue','−0.4%',h,90))):
        y=300+r*310; label(90,y-25,n,u if r==0 else t,c,46,'l'); W=1300/k; tb=u+1.6 if r==0 else o
        for i in range(k):
            bad=i==int(k*.7); f=ez(tb,.6) if bad else 0
            with al(ez(t+i*(.02 if k==32 else .004),.3)): box(90+i*W,y+f*70,max(2.6,W-(9 if k==32 else 1.6)),190,mix(P[c][1],RD_(),f),None,0,3)
        label(1450,y+125,lost,tb+.4,'red' if r==0 else 'green',84,'l'); glow(90+int(k*.7)*W-14,y-10,W+28,290,tb+.7,'red',2)
    glow(80,600,1320,210,cue(0,'But how'),'blue',2); note('Cables from a lowest switch to the layer above it.')
def fan(n=24): return [[(268,520),(560,230+i*25),(1360,230+i*25),(1652,520)] for i in range(n)]
def s08(b):
    c,h,o,w=cue(0,'It cuts'),cue(0,'over hundreds'),cue(1,'They arrive'),cue(1,'each packet says'); F=fan()
    for i,p in enumerate(F): line(p,'#38465A',3,ez(.1+i*.02,.6),False)
    if G_()<h+.2:
        for k in range(12):
            q=ez(c+.4+k*.06,.6)
            with al(ez(c-.6)): box(lerp(700+k*44,560+k*68,q),455,44 if q>.02 else 46,110,PL[k%8],None,0,5)
        label(960,440,'one transfer' if G_()<c else 'many packets',c-.6 if G_()<c else c+.3,INK,48)
    for i,p in enumerate(F): fly(p,h+.3+(i*7%24)*.1,PL[i%8],2.0+(i*5%7)*.12,11,2.7,9,cue(1,"But somebody")+1)
    sw(180,520,176,110,'gray',.1,'GPU',46); sw(1740,520,176,110,'gray',.1,'GPU',46)
    glow(545,440,895,140,cue(0,'like one load'),'yellow',3)
    label(960,880,'128 to 256 paths at once',h+.4,'green',48) if G_()<o else label(960,880,'any order is fine',cue(1,"That's fine"),'green',48)
    glow(1640,450,200,140,w,'green',2); note('MRC: Multipath Reliable Connection.')
def s09(b):
    n,g,cr,rp,br=cue(0,'carries a number'),cue(0,'goes through'),cue(1,'crowded'),cue(1,'reports'),cue(1,'gives that')
    bx(90,480,250,130,'sender','blue',46,None,.1); bx(1580,480,250,130,'receiver','green',46,None,.1)
    Y=[250+i*110 for i in range(6)]; ps=[[(345,545),(520,y),(1400,y),(1575,545)] for y in Y]
    for i,p in enumerate(ps): bad=i==2 and G_()>cr; line(p,TX['yellow'] if bad else '#3A4250',14 if bad else 10,ez(.2+i*.08),False)
    for i,y in enumerate(Y):
        with al(ez(n+i*.15)): dot(560,y,34,PL[i]); text(560,y+16,str(i+1),44,BG,1,an='c')
    def pk(p,t,i,d=2.2):
        q=(G_()-t)/d; kit.G.log.append(round(max(0,min(1,q)),3))
        if .1<q<1:
            x,y=at(p,q); box(x-32,y-28,64,56,PL[i],None,0,7); text(x,y+12,str(i+1),34,BG,1,an='c')
    for r in range(2):
        for i,p in enumerate(ps): pk(p,g+(r*6+i)*.45,i) if g+(r*6+i)*.45<cr-1 else None
    if G_()>cr:
        for k in range(9):
            q=ez(br+.4,1.4)
            with al((1-q)*ez(cr+k*.06)): box(760+k*62,Y[2]-22,50,44,PL[2],TX['yellow'] if G_()>cue(1,'marks') else None,5,7)
        label(1130,Y[2]-30,'crowded',cr+.3,'yellow',42) if G_()<br else label(1130,Y[2]-30,'a break',br+.3,'green',42)
        path([(1705,620),(1705,880),(215,880),(215,625)],rp,TX['yellow'],7); label(960,866,'marks',rp+.5,'yellow',42)
        for k in range(12):
            i=[0,1,3,4,5][k%5]; t=br+.6+k*.4; pk(ps[i],t,i) if t<END()-2 else None
def s10(b):
    st,ot,off=cue(0,'to stop'),cue(0,'others get'),cue(0,'So MRC'); cu,la,ak,no=cue(1,'cuts off'),cue(1,'only the'),cue(1,'asks for'),cue(1,'not even a')
    if G_()<b[1]-.05:
        full=cue(0,'The usual'); Q=[[(330,y),(780,460),(1140,460),(1590,y2)] for y,y2 in((260,280),(460,460),(660,640))]
        for p in Q: line(p,'#3A4250',14,ez(.1),False)
        for i,p in enumerate(Q): fly(p,.3+i*.25,PL[(0,3,4)[i]],2.6,16,1.1,9,st-1.6,True)
        if G_()>st:
            for i,p in enumerate(Q):
                for k in range(4):
                    x,y=at(p[:2],.8-k*.17); c=PL[(0,3,4)[i]]
                    with al(ez((st if i==0 else ot)+k*.15)): box(x-27,y-16,40,32,c,None,0,4); box(x+14,y-7,14,23,c,None,0,4)
        sw(960,460,330,190,'red' if G_()>full else 'gray',.1,'full switch' if G_()>full else 'switch',50)
        for i,p in enumerate(Q): sw(220,p[0][1],220,96,'blue' if i==0 else 'gray',.1,'sender' if i==0 else 'other',44); sw(1690,p[3][1],220,96,'gray',.1,'GPU',44)
        label(560,240,'stop!',st,'red',56); label(960,760,'others get stuck, too',ot,'red',48) if G_()<off else label(960,760,'turned off in MRC',off+.3,'green',50); [glow(98,400+k*180,244,120,ot+.4+k*.3,'red',2) for k in range(2)]; glow(660,705,600,76,off+.6,'green',1)
        note('This stop signal is called priority flow control.')
    else:
        line([(330,440),(1590,440)],'#3A4250',12,ez(b[1])); sw(220,440,220,130,'blue',b[1]+.02,'sender',46); sw(1690,440,240,130,'green',b[1]+.02,'receiver',46); sw(960,440,300,190,'red',b[1]+.02,'full switch',46)
        q=ez(b[1]+.4,1.2); x=lerp(350,440,q); cut=G_()>cu+.3
        with al(ez(b[1]+.2)):
            box(x,260,100,110,P['yellow'][1],None,0,8) if G_()<la else None
            dy=ez(cu+.3,.8)
            with al(1-dy): box(x+105,260+dy*90,240,110,P['blue'][0],P['blue'][1],4,8); text(x+225,330+dy*90,'content',46,INK,1,an='c')
        label(490 if True else 0,225,'label',b[1]+.4,'yellow',46) if G_()<la else None
        if G_()>la:
            u=ez(la,1.5); box(lerp(440,1300,u),260,100,110,P['yellow'][1],None,0,8); label(1350,225,'only the label',la+1,'yellow',46)
        path([(1690,515),(1690,700),(220,700),(220,515)],ak,TX['green'],8); label(960,770,'please send it again',ak+.4,'green',50); fly([(1690,515),(1690,700),(220,700),(220,515)],ak+1,INK,1.6,14,1.7,2)
        glow(1285,240,130,150,no,'yellow',2); note('Cutting off the content is called packet trimming.')
def s11(b):
    a,v,s,o,f=cue(0,'A label without'),cue(0,'vanishes'),cue(1,'It stops'),cue(1,'on another'),cue(1,'far less')
    for r,(z,c,t) in enumerate((('too much traffic','yellow',a),('path is broken','red',v))):
        y=230+r*165
        with al(ez(.1+r*.2)): box(90,y,820,140,NEU,LINE,3,12)
        if r==0:
            with al(ez(.3)): box(150,y+25,90,90,P['yellow'][1],None,0,8)
            with al(ez(a)): box(250,y+25,300,90,None,GRB,4,8,[12,10]); text(400,y+86,'no content',42,MUT,1,an='c')
        else:
            with al(ez(v)): box(150,y+25,400,90,None,P['red'][1],4,8,[12,10]); text(350,y+86,'nothing',44,TX['red'],1,an='c')
        arrow((930,y+70),(1060,y+70),t+.8); bx(1080,y,750,140,z,c,52,None,t+1)
    for i in range(4):
        y=610+i*68; dead=i==1 and G_()>s-1.6; line([(290,y),(1630,y)],RD_() if dead else '#4A5568',9,ez(b[0]+.5+i*.1),False,[18,16] if dead else None)
        if i==1: fly([(290,y),(960,y)],s-3.4,PL[0],1.6,15,van=True)
        else: fly([(290,y),(1630,y)],b[0]+1+i*.5,PL[i],2.2,15,2.6,12,1e9,True)
    fly([(290,678),(230,678),(230,746),(1630,746)],o,PL[0],2.0,18,van=True); glow(270,646,1380,64,s,'red',2); label(960,890,'a few tens of microseconds',f,'green',48)
    label(250,625,'sender',b[0]+.6,INK,42,'r')
def s12(b):
    k_,e,bk=cue(0,'keep checking'),cue(0,'When enough'),cue(0,'comes back'); q=cue(0,'But how'); t0=cue(0,'small test'); back=G_()>bk
    for i in range(5):
        y=270+i*110; dead=i==2 and not back; line([(260,y),(1420,y)],RD_() if dead else GN_() if i==2 else '#4A5568',11,ez(.1+i*.1),False,[18,16] if dead else None)
        if i!=2: fly([(260,y),(1420,y)],.3+i*.35,PL[i],2.4,16,2.0,9,van=True)
    for k in range(8): fly([(260,490),(260+1160*(.45 if k<2 else 1),490)],t0+k*.6,INK,1.1,12,end=bk)
    fly([(260,490),(1420,490)],bk+.4,PL[2],2.2,16,1.6,4,van=True)
    label(1460,505,'test packets',t0,INK,46,'l') if not back else label(1460,505,'back in use',bk+.2,'green',46,'l')
    glow(240,440,1200,100,bk+.4,'green',2); label(960,870,'broken for now, not for ever',cue(0,"In the background")+.2 if False else bk+.8,'green',46) if False else None
    for i in range(5):
        with al(ez(.2+i*.1)): dot(195,270+i*110,36,PL[i]); text(195,286+i*110,str(i+1),46,BG,1,an='c')
    glow(145,215,100,550,q+.3,'yellow',2)
def s13(b):
    ls,rd,ps=cue(0,'writes the')+.4,cue(0,'Each switch'),cue(0,'passes'); u,o,m=cue(1,'work out'),cue(1,"that's turned"),cue(1,'MRC already'); X=[230,720,1210,1690]; N=['sender','switch A','switch B','GPU']
    if G_()<b[1]-.05:
        line([(X[0],560),(X[3],560)],'#4A5568',12,ez(.1),False)
        for i,x in enumerate(X): sw(x,560,250,130,'blue' if i==0 else 'green' if i==3 else 'gray',.1,N[i],46)
        # the packet: moves from stop to stop, the list gets shorter
        T=[rd,rd+2.2,rd+4]; k=sum(G_()>=t for t in T); px=X[0]
        for j,t in enumerate(T): px=lerp(px,X[j+1],ez(t,1.0)); kit.G.log.append(round(px))
        with al(ez(.4)): box(px-135,260,270,215,NEU,GRB,4,12); text(px,248,'packet',40,INK,1,an='c')
        for j,s in enumerate(('A','B','GPU')):
            done=G_()>T[j]+1.4 if j<2 else False
            with al(ez(ls+j*.35)*(1-.75*ez(T[j]+1.3,.4) if j<2 else 1)): text(px,325+j*62,s,50,TX['yellow'] if j<2 else TX['green'],1,an='c')
            if j<2: 
                with al(ez(T[j]+1.1,.3)): line([(px-45,308+j*62),(px+45,308+j*62)],TX['red'],7)
        label(960,760,'the list of stops is in the packet',ls+.8,'yellow',50); note('This is called SRv6 source routing.')
    else:
        M=[(480,330),(960,280),(1440,330),(620,640),(1300,640)]; off=G_()>o
        for i,a in enumerate(M):
            for z in M[i+1:]: line([a,z],LINE,5,1)
        for k,(i,j) in enumerate(((0,1),(1,2),(2,4),(4,3),(3,0),(1,4),(0,2))): fly([M[i],M[j]],u+k*.2-.6,TX['yellow'],1.0,14,1.3,4,o-.5)
        fly([(130,330),M[0],M[3],M[4],(1790,640)],m,PL[0],3.2,18,1.4,3,van=True)
        for a in M: sw(*a,230,110,'gray',b[1]+.02,'switch',46)
        label(960,800,'switches work out new routes',u,'yellow',48) if not off else label(960,800,'turned off: MRC goes around failures',o+.2,'green',48)
        glow(330,210,1260,510,o,'red',1); glow(480,752,960,66,cue(1,'The fixed'),'green',2)
def s14(b):
    f=cue(0,'if a number'); w=cue(0,'which cables'); L=G_()>f
    for i in range(6):
        y=260+i*100; bad=i==3 and L; t=.1+i*.12; p=[(250,y),(700,y+(-24 if i%2 else 24)),(1150,y+(24 if i%2 else -24)),(1500,y)]; c=RD_() if bad else PL[i]
        line(p,c,10,ez(t,.8),False)
        for q in p[1:3]:
            with al(ez(t+.5)): dot(*q,20,INK if not bad else TX['red'])
        with al(ez(t)): dot(200,y,38,c); text(200,y+17,str(i+1),48,BG,1,an='c')
        if not bad: fly(p,.8+i*.3,PL[i],2.0,14,2.1,6,van=True)
    glow(670,500,850,120,w,'red',3); label(1575,576,'check here',w+.2,'red',46,'l'); label(960,880,'one number, one path',cue(0,'always'),'yellow',50)
def s15(b):
    f,s,r,n=cue(0,'made four'),cue(0,'slowed'),cue(0,'went right'),cue(0,'Nothing had'); x0,x1,y0=260,1740,760; fx=lambda u:lerp(x0,x1,u); fy=lambda v:lerp(y0,300,v)
    with al(ez(.1)): line([(x0,280),(x0,y0),(x1,y0)],LINE,5); text(x0-20,fy(.88)+12,'full',42,MUT,1,an='r'); 
    label(x0,250,'training speed',.1,INK,44); label(1000,825,'time',.3,MG_,44)
    curve([(fx(u/10*.38),fy(.88)+4*math.sin(u*2)) for u in range(11)],TX['purple'],.4,2.4,9)
    curve([(fx(.38),fy(.88)),(fx(.42),fy(.7)),(fx(.46),fy(.64)),(fx(.5),fy(.66)),(fx(.54),fy(.64)),(fx(.57),fy(.75))],TX['red'],s,1.4,9); curve([(fx(.57),fy(.75)),(fx(.6),fy(.88))]+[(fx(.6+u*.04),fy(.88)+4*math.sin(u*2)) for u in range(1,11)],TX['purple'],r,2.2,9)
    for i in range(4):
        on=(int(G_()*4)+i)%2==0 and f<G_()<r; kit.G.log.append(on)
        with al(ez(f)): line([(fx(.42),620+i*34),(fx(.54),620+i*34)],RD_() if on else GN_(),10)
    label(fx(.565),690,'four links flicker',f+.3,'red',44,'l',480); label(fx(.48),fy(.64)-108-60,'about −25%',s+.8,'red',46); label(fx(.82),fy(.88)-50,'no restart',n,'green',50); glow(fx(.6),fy(.88)-30,fx(1)-fx(.6),60,n+.4,'green',2)
    note('A sketch of Figure 6. The speed drop lasted about a minute. Here, each card had four planes.')
def s16(b):
    T=[(330+i*250,340) for i in range(6)]; B=[(330+i*250,690) for i in range(6)]; t,m=cue(0,'One switch stopped'),cue(0,'the senders'); d=cue(0,'dipped'); re,ns=cue(1,'was restarted'),cue(1,"didn't even"); back=re+2.4; bad=t<G_()<back
    for i,p in enumerate(B):
        for j,z in enumerate(T): x=bad and j==2; line([p,z],RD_() if x else LINE,3,ez(.1),False,[10,10] if x else None)
    for i in range(6):
        for j in range(6):
            t0=.3+((i*5+j*3)%11)*.3
            for k in range(9):
                s=t0+k*2.6
                if j==2 and t-.8<s<back: continue
                fly([B[i],T[j],B[(i+j+1)%6]],s,PL[(i+j)%8],1.8,10)
    for j,z in enumerate(T): x=j==2; sw(*z,200,90,'red' if x and bad and G_()<re else 'yellow' if x and bad else 'green' if x and G_()>=back else 'purple',.1+j*.05,'silent' if x and bad and G_()<re else 'restart' if x and bad else 'switch',42)
    for i,p in enumerate(B): sw(*p,200,90,'gray',.1+i*.05,'switch',42)
    if G_()<b[1]: label(830,255,'passes nothing on',t+.4,'red',44); label(960,850,'training slows for a moment',d,'yellow',48) if G_()<m else label(960,850,'other paths take over',m+.2,'green',48)
    else: label(830,255,'back after 2 minutes',back,'green',44); label(960,850,'training at full speed',ns,'green',50)
    glow(710,280,240,120,t+.3,'red',2); note('A job on 75,000 GPUs. About 580,000 packets were lost, and a quarter of the connections were affected. Only a few switches are drawn.')
def s17(b):
    first=G_()<b[1]-.05; r,h,m=cue(0,'The usual method'),cue(0,'only about half'),cue(0,'MRC did'); r2,m2=cue(1,'RoCE was'),cue(1,'MRC still'); d=cue(1,'Then they dropped')
    if first:
        for i,(n,v,c,t,s) in enumerate((('RoCE',.55,'gray',h-.2,'about half'),('MRC',.94,'green',m,'much better'))):
            y=300+i*230; label(400,y+92,n,r if i==0 else cue(0,'compared'),c,60,'r')
            with al(ez(.1)): box(440,y,1250,140,None,LINE,3,10)
            with al(ez(t)): box(440,y,max(10,1250*v*ez(t,1)),140,P[c][1],None,0,10)
            label(470,y+90,s,t+.7,BG,54,'l')
        label(1690,265,'full speed',.3,MUT,42,'r'); label(960,820,'even RoCE with 16 connections was slower than MRC with one',m+1.3,INK,44); glow(430,290,1270,160,cue(0,'because transfers'),'gray',2)
    else:
        for i,(n,v,c,t,s) in enumerate((('RoCE',.05,'gray',r2,'hardly usable'),('MRC',.34,'green',m2,'about a third'))):
            y=430+i*200; label(400,y+92,n,b[1]+.02,c,60,'r')
            with al(ez(b[1]+.02)): box(440,y,1250,140,None,LINE,3,10)
            with al(ez(t)): box(440,y,max(10,1250*v*ez(t,1)),140,P[c][1],None,0,10)
            label(470+1250*v,y+90,s,t+.7,c,54,'l')
        for k in range(20):
            x=465+k*63; lost=k==11; q=ez(d+1.2,.9) if lost else 0
            with al(ez(b[1]+.1+k*.02)*(1-q)): box(x,250+q*90,46,60,RD_() if q>.02 else PL[k%8],None,0,6)
        label(400,298,'packets',b[1]+.1,INK,50,'r'); label(960,870,'1% of the packets dropped on purpose',d+.6,'red',44)
        glow(430,620,1270,160,cue(1,"Still, some"),'green',2)
    note('Read by eye from Figure 16, for the largest transfers. RoCE ran on one network, MRC on four planes.' if first else 'All planes lost packets at the same time in this test. The top row is a drawing.')
def s18(b):
    s,r,w,a=cue(0,'can stay'),cue(0,'And a switch'),cue(0,'without asking'),cue(0,'the repair can'); rs=cue(0,'can be restarted')
    for k,(x,t) in enumerate(((90,.1),(980,r))):
        with al(ez(t)): box(x,215,850,680,NEU,LINE,3,16)
    label(515,290,'flickering links',.2,'yellow',50)
    for i in range(4):
        on=i!=1 or int(min(G_(),END())*3)%3!=0; kit.G.log.append(on); y=370+i*85; line([(170,y),(860,y)],GN_() if on else RD_(),12,ez(.1),False)
        fly([(170,y),(860,y)],.3+i*.4,PL[i],1.8,15,1.7 if i!=1 else 3.4,9 if i!=1 else 4,1e9,True)
    label(515,755,'stay in use',s,'green',50); label(515,835,'repair can wait',a,INK,46)
    label(1405,290,'an upper switch',r+.2,'purple',50); y_=rs<G_()<rs+2.2; sw(1405,430,340,130,'yellow' if y_ else 'purple',r+.2,'restarting' if y_ else 'switch',50)
    with al(ez(w)):
        for i in range(4): person(1180+i*150,650,34,w+i*.1,'blue')
    label(1405,790,'training goes on',w+.6,'green',50); glow(1100,570,610,160,w+.8,'blue',1)
def s19(b):
    f,al_,br=cue(0,'itself fails'),cue(0,'all its links'),cue(0,'Then that'); c,n=cue(1,'comes from'),cue(1,'no large')
    with al(ez(.1)): box(90,215,850,680,NEU,LINE,3,16)
    sw(280,500,250,130,'blue',.1,'network card',38); 
    for i in range(8):
        d=ez(al_+i*.08); y=500+(i-3.5)*58; line([(470,500),(620,y),(860,y)],mix(PL[i],RD_(),d),8,ez(.2),False,[14,12] if d>.5 else None); fly([(470,500),(620,y),(860,y)],.4+i*.12,INK,1.1,10,1.0,9,f-1)
    with al(ez(.1)): box(415,455,70,90,P['yellow'][1] if G_()<f else RD_(),None,0,8)
    label(450,425,'plug',.3,'yellow' if G_()<f else 'red',44); glow(400,440,100,120,f,'red',2); label(515,835,'the connection breaks',br,'red',50)
    with al(ez(b[1])): box(980,215,850,680,NEU,LINE,3,16)
    awake(64,16,1050,290,710,200,b[1]+.1,c+.3,64,'orange',1,1.4); label(1405,560,'tested on 64 GPUs',c+.4,'orange',50)
    with al(ez(n)): box(1050,620,710,130,None,GRB,4,12,[14,12]); text(1405,705,'a large test?',50,MUT,1,an='c')
    label(1405,835,'not done',n+.4,INK,50); glow(1040,610,730,150,n+.6,'gray',1)
def s20(b):
    a,m,r,k,g=cue(0,'many thin'),cue(0,'many roads'),cue(0,'and routes'),cue(0,'If a road'),cue(0,'So a huge')
    for i in range(16):
        y=230+i*27; dead=i in(4,11) and G_()>k; p=[(180,440),(480,y),(1440,y),(1740,440)]; line(p,RD_() if dead else PL[i%8] if G_()>a else '#38465A',5,ez(.1+i*.02,.6),False,[14,12] if dead else None)
        if not i in(4,11): fly(p,m+(i*5%16)*.15,INK,2.2,10,2.6,7)
        else: fly(p,m+i*.1,INK,2.2,10,2.6,7,k-2.2)
    sw(180,440,180,110,'gray',.1,'GPU',46); sw(1740,440,180,110,'gray',.1,'GPU',46)
    for i,(s,c,w) in enumerate((('thin networks','blue',a),('many roads','green',m),('planned routes','yellow',r))): bx(90+i*590,710,560,110,s,c,50,None,w+.1)
    label(960,885,'the training carries on',g,INK,50)
