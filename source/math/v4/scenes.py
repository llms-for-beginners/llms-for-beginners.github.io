import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one picture all the way through: a tap (a weight), what it moves, and the red loss. orange = weight, green = output, red = loss, yellow = links and gradients
META={'s00':(-1,'','Title'),'s01':(0,'The gradient','A small turn of the tap'),'s02':(1,'One weight','A tiny network'),'s03':(1,'The chain rule','One link at a time'),'s04':(2,'Backpropagation','One walk back'),'s05':(2,'Learning','What gradients are good for'),'s06':(3,'Section 2.1','Learning which experts to use'),'s07':(4,'In short','What to remember')}
FIG={'s06':'Drawn from Figure 1'}
CH=['The idea','The rule','A closer look','In the paper','In short']
def tap(cx,cy,r,a,t=-1,c='w'):
    "a tap seen from the front. a: how far it is turned"
    with al(ez(t)):
        dot(cx,cy,r,P[c][1]); dot(cx,cy,r-max(3,r*.05),P[c][0])
        for k in range(4): z=.35+a+k*math.pi/2; line([(cx,cy),(cx+r*.74*math.cos(z),cy+r*.74*math.sin(z))],P[c][1],r*.2)
        dot(cx,cy,r*.3,TX[c])
def bar(x,base,h,c,t=-1,w=150):
    line([(x-w*.75,base),(x+w*.75,base)],MUT,4,ez(t)); h*=ez(t,.6); box(x-w/2,base-h,w,h,P[c][1],None,0,8)
def ghost(x,base,h,t,w=150):
    with al(ez(t)): box(x-w/2,base-h,w,h,None,INK,3,8,[8,7])
def s00(b):
    T(b,['Gradients and the chain rule:','which weight is to blame?'],4,'How a network learns','1701.06538','cs231n.github.io/optimization-2')
    tap(1370,520,95,.2); line([(1485,520),(1600,520)],TX['yellow'],8,1,True); box(1640,370,110,270,P['err'][1],None,0,8); line([(1610,642),(1780,642)],MUT,4)
def s01(b):
    t,d,h=cue(0,'So you turn'),cue(0,'and feel'),cue(0,'And by how'); q=ez(t,1)*.55; f=ez(d,1.2)
    if G_()>b[1]-.05: n=cue(1,'hotter or'); q+=.55*(ez(n,.6)-ez(n+.8,.9)); f+=1.3*(ez(n+.8,.9)-ez(n,.6))*.8
    tap(400,470,150,q,.1); label(400,700,'the tap',.2,'w',50) if G_()<b[2]-.05 else label(400,700,'a weight',cue(2,"They're called"),'w',54)
    TOP,BOT=250,650; lv=340-0; lv=340+75*f; 
    with al(ez(.3)): box(890,TOP,100,BOT-TOP,NEU,P['gray'][1],4,50); box(900,lv,80,BOT-10-lv,P['err'][1],None,0,40)
    label(940,722,'temperature',.4,'err',46); arrow((590,470),(850,470),t+.3,MUT,6)
    with al(ez(.5)): line([(870,520),(1010,520)],TX['out'],7); text(1030,534,'just right',40,TX['out'],1)
    if G_()<b[1]-.05: label(1030,352,'too hot',cue(0,'too hot'),'err',42,'l')
    with al(ez(h)): line([(890,340),(990,340)],INK,4,1,False,[10,8])
    if G_()<b[2]-.05:
        with al(ez(.7)):
            line([(1790,650),(1790,250),(1560,250),(1560,275)],P['gray'][1],14); box(1490,275,140,26,P['gray'][1],None,0,8)
        for i in range(5):
            x=1505+i*28; k0=.9+i*.13
            for j in range(21): pulse([(x,310),(x,470)],k0+j*.95+(i%2)*.3,k0+j*.95+.9+(i%2)*.3,TX['in'],7)
        person(1560,560,54,.7,'gray'); label(1560,800,'you',.8,'gray',44)
    if G_()>b[1]-.05: label(960,880,'gradient: how strongly it reacts, and which way',cue(1,'is called the'),'yellow',50) if G_()<b[2]-.05 else (bx(1290,380,520,180,'weight = a number\nthe network can change','w',40,None,cue(2,'Each weight')),label(960,880,'the gradient of a weight?',cue(2,'So how do'),'yellow',54))
Y2=430
def s02(b):
    i,w,o=cue(0,'the input'),cue(0,'with just one'),cue(0,'That gives'); r,l=cue(1,'The right answer'),cue(1,'one number for'); u,uo,ul=(cue(2,'Now turn'),cue(2,'The output'),cue(2,'the loss goes')) if G_()>b[2]-.1 else (99,)*3
    k=ez(u,.9)
    tap(560,Y2,115,.5*k,.1); label(560,Y2+175,'weight',.3,'w',48); label(560,Y2-145,'3',w+.3,'w',56)
    bx(90,Y2-75,220,150,'2','in',68,'input',i); label(376,Y2+22,'×',i+.4,INK,66)
    arrow((690,Y2),(815,Y2),o,MUT,6); bx(830,Y2-75,240,150,'6','out',68,'output',o+.2)
    if G_()>b[1]-.05:
        bx(830,Y2+190,240,150,'5','gray',68,'right answer',r); g=cue(1,'how far off')
        line([(950,Y2+82),(950,Y2+184)],TX['err'],7,ez(g)); label(975,Y2+146,'off by 1',g+.2,'err',42,'l')
        path([(1085,Y2+0),(1240,Y2+0),(1240,Y2+120),(1420,Y2+120)],l-.2,MUT,6); bar(1560,Y2+265,190+90*ez(ul,.9),'err',l+.2); label(1560,Y2+330,'loss',cue(1,"It's called"),'err',56)
    if G_()>b[2]-.05:
        arrow((712,Y2-50),(712,Y2-150),u,TX['yellow'],9); arrow((1100,Y2-50),(1100,Y2-150),uo,TX['yellow'],9); arrow((1680,Y2+130),(1680,Y2+30),ul,TX['yellow'],9); ghost(1560,Y2+265,190,ul)
        z=cue(2,'The weight does'); label(1120,250,'how strongly?',cue(2,'But how'),'yellow',52); pulse([(560,Y2),(950,Y2),(1240,Y2),(1240,Y2+120),(1470,Y2+120)],z,z+2.8,TX['yellow'],18)
X3=(330,920,1530); B3=850
def s03(b):
    a,c=cue(0,'The weight moves'),cue(0,'and the output'); f,f2,s,s2=cue(1,'turn the weight'),cue(1,'and the output'),cue(1,'when the output'),cue(1,'the loss moves'); Y=350
    G=G_(); q=.4*ez(f,.7) if G>b[1]-.1 else 0
    tap(X3[0],Y,90,q,-1); label(X3[0],Y+145,'weight',-1,'w',46); bx(X3[1]-115,Y-70,230,140,'output','out',46,None,-1); box(X3[2]-75,Y-70,150,140,P['err'][1],None,0,8); label(X3[2],Y+14,'loss',-1,INK,48)
    arrow((440,Y),(785,Y),a,TX['yellow'],8); arrow((1055,Y),(1435,Y),c,TX['yellow'],8)
    label(612,Y+65,'link 1',a+.5,'yellow',42); label(1245,Y+65,'link 2',c+.5,'yellow',42)
    if b[1]-.05<G<b[3]-.05:
        U=68
        for x,h,t,s_ in ((X3[0],U,f,'a little'),(X3[1],2*U,f2,'twice as much'),(X3[2],4*U,s2,'twice again')):
            four=x==X3[2] and G>b[2]-.05; bar(x,B3,h,'yellow',t); label(x,B3+58,'four times as much' if four else s_,cue(2,'four times') if four else t+.3,INK,42,w=460)
        pulse([(330,Y),(920,Y)],f,f2+.4,INK,15); pulse([(920,Y),(1530,Y)],s,s2+.4,INK,15)
    if G>b[1]-.05:
        for x,t in ((612,f2),(1245,s2)): bx(x-65,Y-115,130,84,'× 2','yellow',50,None,t+.3)
    if b[2]-.05<G<b[3]-.05:
        m=cue(2,'Now multiply'); formula(560,[('2','yellow'),'×',('2','yellow'),'=',('4','yellow')],m,96,56,x=340,W=560,every=.4); z=cue(2,'And multiplying')
        label(1000,628,'the gradient',cue(2,"That's the gradient"),'yellow',48,'l'); label(620,535,'chain rule',z,'yellow',48); pulse([(330,Y),(1530,Y)],z+.6,z+3.4,INK,17)
    if G>b[3]-.05:
        n=cue(3,'But a real')
        for i in range(36): tap(160+i%12*145,610+i//12*125,46,.3*i,n+i*.09)
        with al(ez(.1+b[3])): tap(X3[0],Y,90,q,-1)
X4=(280,730,1180); LX=1630; Y4=350
LC=('in','p','yellow'); GR_=(.55,.25,1.0)
def taps(t=-1,turn=(0,0,0),loss=230,lt=-1,arrows=True):
    for i in range(3):
        tap(X4[i],Y4,90,turn[i],t+i*.3 if t>=0 else -1); label(X4[i],Y4-108,f'weight {i+1}',t+.1+i*.3 if t>=0 else -1,'w',42)
        if arrows: arrow((X4[i]+105,Y4),((X4+(LX,))[i+1]-(105 if i<2 else 95),Y4),t+.3+i*.3 if t>=0 else -1,MUT,6)
    box(LX-75,Y4+90-loss*ez(lt),150,loss*ez(lt),P['err'][1],None,0,8); line([(LX-110,Y4+92),(LX+110,Y4+92)],MUT,4,ez(lt))
    label(LX,Y4+146,'loss',lt,'err',46)
def s04(b):
    G=G_(); taps(.1,lt=1.0,loss=170); f,l=cue(0,'The first one'),cue(0,'The last one'); sh=cue(1,'near the loss'); on=cue(1,'So you need'); st=cue(2,'Start at'); ev=cue(2,'Every step'); m=ez(on,1.1) if G>b[1]-.1 else 0
    XX=X4+(LX,); H=74
    for r,t in ((0,f),(1,f+(l-f)*.55),(2,l)):
        y=lerp(530+r*112,642,m)
        for k in range(r,3):
            on_=0
            if G>b[2]-.1: on_=ez((st+.3,ev,ev+1.5)[2-k],.5)
            c=P[LC[k]] if 0 else P['yellow']; x0,x1=XX[k]+8,XX[k+1]-8
            with al(ez(t+(k-r)*.2)): box(x0,y,x1-x0,H,mix(c[0],c[1],.75*on_),c[1],4,12); text((x0+x1)/2,y+H/2+15,f'link {k+1}',42,INK,1,an='c')
        if m<.3: label(XX[r]-26,y+54,str(r+1),t,'w',52,'r') if r or 1 else None
    if G>b[1]-.05 and G<on+.6:
        with al(ez(sh)*(1-ez(on,.4))): box(XX[2]-6,514,XX[3]-XX[2]+12,330,None,INK,5,16,[14,10])
    if G>b[1]-.05 and G<b[2]-.05: label(960,850,'each link only once',on+.8,'yellow',50)
    if G>b[2]-.05:
        T_=(st+.3,ev,ev+1.5)
        for j,t in enumerate(T_): k=2-j; pulse([(XX[k+1]-10,642+H/2),(XX[k]+10,642+H/2)],t,t+1,INK,17); arrow((X4[k],632),(X4[k],Y4+112),t+.8,TX['yellow'],9); label(X4[k]+26,560,'gradient',t+1,'yellow',42,'l')
    if G>b[3]-.05:
        z=cue(3,'So a single'); label(960,860,'backpropagation',cue(3,'This is called'),'yellow',60); pulse([(LX,790),(X4[0],790)],z,z+2.4,TX['yellow'],20); w=cue(3,'And what are'); [pulse([(x,632),(x,Y4+112)],w+i*.25,w+1.2+i*.25,INK,16) for i,x in enumerate(X4)]
def s05(b):
    G=G_(); e=cue(0,'So each one'); L_=cue(1,'A large'); s=cue(1,'With a small'); st=cue(1,'Step by step'); q=ez(e,3); q2=ez(st,2) if G>b[1]-.1 else 0
    tr=[-(q+q2)*g*.8 for g in GR_]; lo=230-55*q-85*q2; taps(turn=tr,loss=lo)
    with al(ez(e)): box(LX-75,Y4+90-230,150,230,None,INK,3,8,[8,7])
    for i,g in enumerate(GR_): bar(X4[i],800,240*g,'yellow',.3+i*.25)
    label(960,868,'gradient of each weight',.6,'yellow',48) if G<b[2]-.05 else None
    for i,g in enumerate(GR_):
        R=112; n=max(3,int(16*g)); A=[(X4[i]+R*math.cos(z),Y4+R*math.sin(z)) for z in [.5*math.pi+.9*g-1.8*g*j/n for j in range(n+1)]]; line(A,TX['out'],8,ez(e+.2+i*.2),True)
    label(LX,560,'smaller',cue(0,'loss smaller'),'out',46)
    if G>b[1]-.05 and G<b[2]-.05: label(X4[2]+95,620,'larger turn',L_,'out',42,'l'); label(X4[1],690,'hardly moves',s,'out',42)
    if G>b[2]-.05:
        n=cue(2,"don't use"); c=cue(2,'First, something')
        with al(.72*ez(n)): box(120,195,930,615,BG,None,0,4)
        with al(ez(c)): box(X4[2]-130,192,260,628,None,TX['p'],6,18); F=[(X4[2]-130,192),(X4[2]+130,192),(X4[2]+130,820),(X4[2]-130,820),(X4[2]-130,192)]; pulse(F,c+.6,c+3.2,INK,15); z=cue(2,"This choice"); pulse(F,z+.6,z+3.4,INK,15)
        label(X4[2]+150,700,'chosen',c+.2,'p',46,'l'); label(505,560,'not used this time',n+.5,'gray',46)
def s06(b):
    "Figure 1 of the paper, from left to right: input, experts, gating network, mix; then the loss and the way back"
    G=G_(); ex,g,pk=cue(0,'Its layer has'),cue(0,'a gating network'),cue(0,'picks only'); w,m,o=(cue(1,'how much each'),cue(1,'Their results'),cue(1,'and that gives')) if G>b[1]-.1 else (99,)*3; EY=[400+i*112 for i in range(4)]; CHO=(1,3)
    bk,be,bg=(cue(2,'Then the gradients'),cue(2,'They reach'),cue(2,'and the gating')) if G>b[2]-.1 else (99,)*3; tr=ez(cue(2,'So all parts'),1.2) if G>b[2]-.1 else 0
    bx(90,520,180,120,'input','in',44,None,.1)
    with al(ez(cue(0,"A paper from"))): box(355,195,935,668,None,P['gray'][1],3,20,[14,10])
    label(1270,250,'one layer',ex,'gray',42,'r')
    for i in range(4):
        y=EY[i]; on=i in CHO; dim=1 if on else 1-.68*ez(pk+.2)
        with al(dim):
            line([(275,580),(330,580),(330,y+45),(425,y+45)],MUT,5,ez(ex+.2+i*.3),True); bx(440,y,330,90,'     expert '+str(i+1),'w',42,None,ex+.3+i*.3); tap(492,y+45,28,.7*tr*(1 if on else 0),ex+.4+i*.3)
        if on:
            with al(ez(pk+.2)): box(432,y-8,346,106,None,TX['p'],5,14)
    line([(330,580),(330,275),(425,275)],MUT,5,ez(g),True); bx(440,220,470,110,'      gating network','p',42,None,g+.2); tap(496,275,30,.7*tr,g+.3)
    if G>b[1]-.05:
        path([(920,275),(960,275),(960,EY[3]+45)],w,TX['p'],6,False)
        for i,h in ((1,1),(3,.5)):
            y=EY[i]+45; line([(785,y),(925,y)],TX['w'],6,ez(w+.3))
            with al(ez(w+.6)): dot(960,y,34,P['p'][1]); text(960,y+16,'×',46,INK,1,an='c')
            label(1008,y-24,('a lot','a little')[i>1],w+1,'p',38,'l')
        line([(998,EY[1]+45),(1160,EY[1]+45)],TX['w'],8,ez(m),True); line([(998,EY[3]+45),(1205,EY[3]+45),(1205,EY[1]+92)],TX['w'],5,ez(m+.2),True)
        with al(ez(m+.3)): dot(1205,EY[1]+45,42,P['out'][1]); text(1205,EY[1]+66,'+',62,BG,1,an='c')
        arrow((1252,EY[1]+45),(1325,EY[1]+45),o,MUT,6); bx(1335,EY[1]-10,210,110,'output','out',44,None,o+.2)
    if G>b[2]-.05:
        y=EY[1]+45; bar(1710,y+85,190,'err',bk,130); label(1710,y+142,'loss',bk+.2,'err',46); arrow((1555,y),(1625,y),bk,MUT,6)
        Yb=TX['yellow']; d=30
        arrow((1625,y+d),(1553,y+d),bk+.8,Yb,8); arrow((1325,y+d),(1258,y+d),bk+1.2,Yb,8)
        arrow((1155,y+d+4),(788,y+d+4),be,Yb,8); path([(1236,y+58),(1236,EY[3]+45+d),(788,EY[3]+45+d)],be+.3,Yb,8); path([(990,y-40),(990,275+d),(920,275+d)],bg,Yb,8)
        label(1560,820,'yellow: gradients',bk+1,'yellow',46); z=cue(2,'So all parts')
        for k in (0,2.6):
            for Q in ([(1625,y+d),(788,y+d)],[(1625,y+d),(1236,y+d),(1236,EY[3]+45+d),(788,EY[3]+45+d)],[(1625,y+d),(990,y+d),(990,275+d),(920,275+d)]): pulse(Q,z+k,z+k+2.3,INK,14)
    note('Four experts drawn here; loss and way back added. The paper uses up to thousands of experts, but only a handful for each example.')
def s07(b): short([('gradient: how strongly the loss reacts','yellow',.2),('chain rule: multiply the links','out',cue(0,'The chain')),('backpropagation: all weights, one walk back','in',cue(0,'And backprop'))])
