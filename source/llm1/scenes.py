import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('m7','#15304A','#3B8BC4','#8CC4EE'); color('m13','#43290F','#EE8A2E','#FFBE82'); color('m33','#17381C','#43A047','#93DB95'); color('m65','#441B1E','#D9484C','#FF9C9C'); color('gray','#2B3038','#8A929E','#C9CED6')   # Figure 1: blue 7B, orange 13B, green 33B, red 65B
CH=['1 The idea','2.1 The text','2.2 The model','2 Training','3 Results','4 Instructions','5 Limits','8 Conclusion']
kit.SEC={0:'#DDE1E8',1:TX['yellow'],2:TX['blue'],3:TX['m33'],4:TX['m13'],5:TX['purple'],6:TX['m65'],7:TX['m7']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Bigger, or more text?'),'s02':(0,'Section 1','Far more text than usual'),'s03':(1,'Section 2.1','Only public text'),'s04':(1,'Section 2.1','Cleaning and cutting'),'s05':(2,'Section 2.2','Three changes'),'s06':(2,'Section 2.2','Change 1: normalize first'),'s07':(2,'Section 2.2','Change 2: a row of taps'),'s08':(2,'Section 2.2','Change 3: turn the arrows'),'s09':(2,'Section 2.2','One layer, put together'),'s10':(3,'Section 2.2','Four sizes'),'s11':(3,'Section 2.4','The training'),'s12':(4,'Section 3.1','Small beats large'),'s13':(4,'Section 3.2','Against the largest'),'s14':(4,'Section 3.6','Where it falls behind'),'s15':(5,'Section 4','A short lesson in instructions'),'s16':(6,'Section 5','What’s still wrong'),'s17':(7,'Section 8','In short')}
FIG={'s03':'Table 1','s05':'Drawn from Section 2.2','s09':'Drawn from Section 2.2','s10':'Table 2','s11':'Figure 1','s12':'Table 3','s13':'Table 4','s14':'Table 9','s15':'Tables 9 and 10','s16':'Table 14'}
G_=lambda:kit.G.T
def tick(x,y,t,c='m33',r=34):
    with al(ez(t,.3)): dot(x,y,r,P[c][1]); line([(x-r*.45,y),(x-r*.1,y+r*.38),(x+r*.5,y-r*.38)],BG,8)
def ring(x,y,w,h,t,c='yellow',g=14):
    with al(ez(t)): box(x-g,y-g,w+2*g,h+2*g,None,TX[c],6,18)
def sweep(x0,x1,y,t,n=2,d=1.4):
    for k in range(n): pulse([(x0,y),(x1,y)],t+k*(d+.1),t+k*(d+.1)+d,TX['yellow'],14)
def car(x,y,w,t,c):
    "a car, x,y = left end and road"
    with al(ez(t,.4)):
        h=w*.22; box(x+w*.2,y-h*2.25,w*.52,h*1.3,P[c][1],None,0,h*.5); box(x+w*.26,y-h*2.0,w*.18,h*.75,BG,None,0,h*.2); box(x+w*.48,y-h*2.0,w*.18,h*.75,BG,None,0,h*.2); box(x,y-h*1.35,w,h,P[c][1],None,0,h*.35)
        for q in (.23,.77): dot(x+w*q,y-h*.35,h*.42,'#0B0D11'); dot(x+w*q,y-h*.35,h*.34,P['gray'][1]); dot(x+w*q,y-h*.35,h*.14,BG)
def drop(x,y,r,t,c='yellow'):
    with al(ez(t,.3)): dot(x,y,r,P[c][1]); poly_([(x-r*.88,y-r*.45),(x+r*.88,y-r*.45),(x,y-r*2.1)],P[c][1])
def poly_(p,c):
    if kit.G.probe or kit.G.alpha<=.003: return
    ctx.new_path(); ctx.move_to(*p[0]); [ctx.line_to(*q) for q in p[1:]]; ctx.close_path(); src(c); ctx.fill()
def s00(b):
    title_slide(b[0],['LLaMA: Open and Efficient','Foundation Language Models'],[],'Hugo Touvron, Thibaut Lavril, Gautier Izacard, Xavier Martinet, et al.','Meta AI  ·  February 2023',[('Paper','arxiv.org/abs/2302.13971'),('Code','github.com/facebookresearch/llama')])
    for i,(w,c) in enumerate(((60,'m7'),(80,'m13'),(125,'m33'),(175,'m65'))): x=[1330,1410,1510,1655][i]; box(x,800-w*2,w,w*2,P[c][0],P[c][1],4,10)
def s01(b):
    if G_()<b[1]-.05:
        s=cue(0,'a smaller'); m=cue(0,'that reads')
        for x,h,n,c,t,k,u in ((130,430,'big model','gray',.1,4,cue(0,'by making')),(1030,230,'small model','m7',s,9,m)):
            bx(x,760-h,330,h,n,c,46,None,t); label(x+530,290,'text',u,c,40)
            for i in range(k): page(x+390+(i%3)*110,650-(i//3)*150,95,120,u+.2+i*.12,c,4,i)
        label(960,870,'the same training budget',cue(0,'With the same'),'yellow',46); ring(1030,335,810,425,cue(0,'does better'))
    elif G_()<b[2]-.05:
        c,o,f=b[1]+.1,cue(1,'built once'),cue(1,'needs fuel'); m,t,u=cue(1,'A model is'),cue(1,'trained once'),cue(1,'used again')
        car(110,440,300,c,'m7'); label(260,520,'built once',o,'m7',46)
        for i in range(8): drop(600+i*155,390,34,f+i*.14)
        label(1140,520,'fuel on every trip',f+.4,'yellow',46)
        chip(180,640,150,150,m,m+.8,'m7',6); label(260,880,'trained once',t,'m7',46)
        for i in range(8):
            with al(ez(u+i*.14,.3)): box(545+i*155,680,112,80,P['yellow'][0],P['yellow'][1],4,20); [dot(577+i*155+k*24,720,7,P['yellow'][1]) for k in range(3)]
        label(1140,880,'used again and again',u+.4,'yellow',46)
    else:
        s=cue(2,'to train a small'); u=cue(2,'Then every'); label(700,265,'training',b[2]+.1,'gray',44); label(1360,265,'use',b[2]+.2,'yellow',44)
        for y,w,c,L_,r,t in ((480,340,'gray',230,44,b[2]+.1),(770,220,'m7',470,22,s)):
            car(110,y,w,t,c); box(480,y-105,L_*ez(t+.4,1.2),70,P[c][1],None,0,8)
            for i in range(6): drop(1080+i*125,y-55,r,(b[2]+.5 if c=='gray' else u)+i*.14)
        label(110,560,'big',b[2]+.2,'gray',42,'l'); label(110,850,'small, trained longer',s+.4,'m7',42,'l'); label(1390,860,'cheaper each time',u+.8,'yellow',46); q=cue(2,"But it takes")
        ring(480,665,470,70,q); sweep(490,1700,800,q+.6,2,1.2); label(1390,570,' ',0)
def s02(b):
    p,k=cue(0,'parameters'),cue(0,'in tokens'); chip(130,215,110,110,.1,cue(0,'the numbers'),'m7',6); label(300,285,'size: parameters',p,'m7',46,'l')
    W=['A','to','ken','is','a','word']; label(960,285,'text: tokens',k,'yellow',46,'l'); x=1260
    for i,(s,w) in enumerate(zip(W,(56,64,84,60,56,110))): bx(x,225,w,84,s,'yellow',34,None,k+.5+i*.15); x+=w+8
    if G_()>b[1]-.1: t=cue(1,'how much'); label(90,440,'recommended, 10 billion parameters',b[1]+.1,'gray',42,'l'); box(90,470,1500*.2*ez(t,.8),120,P['gray'][1],None,0,8); label(415,547,'200 billion tokens',t+.5,'gray',46,'l')
    if G_()>b[2]-.1:
        u=cue(2,'read'); s=cue(2,'still getting'); label(90,690,'LLaMA, 7 billion parameters',b[2]+.1,'m7',42,'l'); box(90,720,1500*ez(u,1.6),120,P['m7'][1],None,0,8); label(840,790,'1 trillion tokens',u+1.2,INK,50)
        for i in range(1,5): line([(90+300*i,812),(90+300*i,840)],BG,6,ez(cue(2,'five times')+i*.12,.3))
        arrow((1610,780),(1800,780),s,TX['m7'],9); label(1810,900,'still getting better',s+.2,'m7',44,'r'); sweep(100,1370,868,cue(2,'But where'),2,1.4)
def s03(b):
    I=[('web pages',67,'m7',cue(0,'Two thirds')),('second web collection',15,'purple',cue(0,"and there's")),('code',4.5,'m33',cue(1,'code')),('Wikipedia',4.5,'yellow',cue(1,'Wikipedia')),('books',4.5,'m13',cue(1,'books')),('science papers',2.5,'m65',cue(1,'science')),('questions, answers',2,'gray',cue(1,'questions'))]
    with al(ez(.1)): box(90,250,1740,150,'#1B2027','#4A5361',3,8)
    x=90
    for n,v,c,t in I: w=1740*v/100; box(x+2,253,(w-4)*ez(t,.6),144,P[c][1],None,0,4); x+=w
    for i,(n,v,c,t) in enumerate(I):
        X=130+(i//4)*880; Y=480+(i%4)*90
        with al(ez(t+.2)): box(X,Y,46,46,P[c][1],None,0,8); text(X+75,Y+38,n,44,INK,1); text(X+760,Y+38,f'{v:g}%',44,TX[c],1,an='r')
    m=cue(1,'But web pages'); ring(94,254,1420,142,m,g=8)
    sweep(110,1500,440,cue(1,"So the text"),2,1.3); note('Share of the training text.')
def s04(b):
    if G_()<b[2]-.05:
        k=cue(1,'keeps'); T=(cue(0,'Repeated'),cue(0,'in other languages'),cue(0,'of poor'))
        for i in range(18):
            X=150+(i%9)*180; Y=250+(i//9)*230; g=0 if i in(2,7,13) else 1 if i in(4,9,16) else 2 if i in(0,11,14) else 4 if i in(5,17) else 3
            page(X,Y,140,180,.1+i*.03,'gray' if g!=3 or G_()<k else 'm7',5,i)
            t=T[g] if g<3 else k if g==4 else None
            if t:
                with al(ez(t+.2,.5)*.8): box(X-6,Y-6,152,192,BG,None,0,8)
                with al(ez(t+.2,.5)): line([(X+20,Y+160),(X+120,Y+20)],RD,6)
        for i,(s,t) in enumerate((('repeated lines',T[0]),('other languages',T[1]),('poor quality',T[2]))):
            bx(150+i*395,755,370,105,s,'gray',42,None,t)
        bx(1370,755,400,105,'like Wikipedia links','m7',42,None,cue(1,'Wikipedia'))
    else:
        t=cue(2,'is cut into'); n=cue(2,'Numbers'); q=ez(t,.8)
        bs=[('She',230),('bought',310),('2048',290),('apples',310)]; x=350+0; g=60; tot=sum(w for _,w in bs)+3*g; x=960-tot/2
        for i,(s,w) in enumerate(bs):
            bx(x,320,w,140,s,'yellow',60,None,b[2]+.1+i*.15); 
            if i==2: cx=x+w/2
            x+=w+g
        for i,d in enumerate('2048'): X=345+i*330; arrow((cx,475),(X+120,625),n+.2+i*.15,MUT,5); bx(X,640,240,150,d,'yellow',84,None,n+.5+i*.2)
        sweep(360,1560,280,cue(2,'So what'),2,1.2)
def frame_(x,t):
    with al(ez(t)): box(x-60,250,760,640,'#171C22',LINE,4,18)
def lay(x,T_,A_,num=None,cs=None):
    "one layer, bottom to top. T_: times of normalize, attention, normalize, network. A_: times of the two adds"
    for (s,c,y,h),t in zip((('normalize','yellow',745,78),('attention','blue',615,100),('normalize','yellow',432,78),('small network','m13',302,100)),T_):
        if t is not None: bx(x+110,y,460,h,s,c,46,None,t)
    for (y0,y1),t in zip(((862,582),(562,272)),A_):
        path([(x+340,y0),(x,y0),(x,y1),(x+318,y1)],t,MUT,4)
        with al(ez(t+.7)): dot(x+340,y1,20,P['gray'][1]); text(x+340,y1+11,'+',34,BG,1,an='c')
def s05(b):
    x=240; frame_(x,.1); a,n=cue(0,'attention'),cue(0,'a small network'); arrow((x+320,938),(x+320,892),.2,INK,6)
    for k in range(3):
        with al(ez(cue(0,'a stack')+k*.2)): line([(x-40+k*14,240-k*13),(x+680-k*14,240-k*13)],LINE,6)
    O=[cue(2,'The first'),cue(2,'the second one'),cue(2,'the third')]
    lay(x,(O[0],a,O[0]+.3,n),(a+.6,n+.6))
    for i,(s,c,y,t) in enumerate((('normalizing','yellow',470,O[0]),('small network','m13',352,O[1]),('word order','blue',665,O[2]))):
        arrow((1070,y),(850,y),t+.3,TX[c],6)
        with al(ez(t)): dot(1130,y,42,P[c][1]); text(1130,y+17,str(i+1),48,BG,1,an='c')
        label(1200,y+17,s,t+.1,c,52,'l',600)
    label(1130,820,'used before in other models',cue(1,'other models'),'gray',42,'l')
    q=cue(2,'So what'); ring(x+110,745,460,78,q); ring(x+110,432,460,78,q+.3); [pulse([(1770,452),(1100,452)],q+.6+k*1.2,q+1.7+k*1.2,TX['yellow'],14) for k in range(2)]
    W=['the','cat','sat']
    if G_()<b[1]:
        with until(b[1]):
            for i,s in enumerate(W): bx(1080+i*240,615,200,100,s,'blue',48,None,a+.2+i*.15); bx(1080+i*240,302,200,100,s,'m13',48,None,n+.2+i*.15)
            for i,(p,q) in enumerate(((2,1),(2,0))): path([(1180+p*240-20*i,610),(1180+p*240-20*i,560-i*35),(1180+q*240,560-i*35),(1180+q*240,608)],a+1.1+i*.4,TX['blue'],5)
            for i in range(3): arrow((1180+i*240,455),(1180+i*240,412),n+.8+i*.2,TX['m13'],6)
def s06(b):
    if G_()<b[1]-.05:
        t,u=cue(0,'The original'),cue(0,'LLaMA does'); r=random.Random(3); m=cue(0,'too small')
        for k,(n,A,c,q) in enumerate((('original',('attention','add','normalize'),'gray',t),('LLaMA',('normalize','attention','add'),'yellow',u))):
            y=430+k*230; label(90,y+88,n,q,c,48,'l',280)
            for i,s in enumerate(A): bx(400+i*480,y,380,145,s,{'normalize':'yellow','attention':'blue','add':'gray'}[s],50,None,q+.3+i*.35); i and arrow((400+(i-1)*480+390,y+72),(400+i*480-10,y+72),q+.4+i*.35,INK,6)
        for i in range(24):   # numbers of very different size, brought into the band
            h0=[90,14,60,150,8,40][i%6]*(1+.2*r.random()); h=lerp(h0,42+14*r.random(),ez(cue(0,'It keeps')+1.2,1.5))
            with al(ez(.1+i*.02)): box(400+i*56,390-h,40,h,P['yellow' if G_()>cue(0,'It keeps')+1.4 else 'gray'][1],None,0,4)
        label(960,890,'more stable training',cue(0,'That makes'),'yellow',48)
    else:
        m,d=cue(1,'It measures'),cue(1,'divides'); V=[.35,1.6,.8,2.4,.5,1.3,.2,2.0]; R_=math.sqrt(sum(v*v for v in V)/8); q=ez(d+.2,1.2); Y=780; K=200
        line([(330,Y),(1590,Y)],MUT,4,ez(b[1]))
        for i,v in enumerate(V):
            h=K*lerp(v,v/R_,q)
            with al(ez(b[1]+.1+i*.06)): box(360+i*155,Y-h,110,h,P['blue'][1],None,0,8)
        yy=Y-K*lerp(R_,1,q)
        with al(ez(m)): line([(330,yy),(1590,yy)],TX['yellow'],6,ez(m,1),False,[16,12])
        label(1605,yy+14,'overall size',m+.5,'yellow',36,'l',w=240)
        label(960,870,'÷ overall size',d,'yellow',52); sweep(360,1570,250,cue(1,'So what'),1,1.8)
def s07(b):
    if G_()>b[1]: k=cue(1,'But how'); sweep(120,1700,845,k,2,1.5)
    if G_()<b[1]-.05:
        w,c,n=cue(0,'makes the row'),cue(0,'sends it'),cue(0,'makes it narrow'); r=cue(0,'is called'); z=cue(0,'It turns')
        V=[(-2,0),(3,3),(-5,0),(4,4)]
        for i in range(2): bx(90,400+i*130,110,110,' ','gray',40,None,.1+i*.1)
        for i,(p,q) in enumerate(V):
            y=285+i*130; bx(400,y,170,110,f'{p}'.replace('-','−'),'gray',56,None,w+i*.15); arrow((580,y+55),(690,y+55),c+i*.1,INK,5); arrow((1130,y+55),(1240,y+55),z+i*.12,INK,5); bx(1250,y,170,110,str(q),'m13',56,None,z+.2+i*.2)
        for i in range(2):
            for j in range(4): line([(205,455+i*130),(392,340+j*130)],LINE,3,ez(w-.2)); line([(1425,340+j*130),(1632,455+i*130)],LINE,3,ez(n))
            bx(1640,400+i*130,110,110,' ','gray',40,None,n+.3)
        with al(ez(c)): box(705,300,410,480,P['m13'][0],P['m13'][1],4,16)
        line([(745,660),(910,660),(1070,420)],TX['m13'],12,ez(c+.3,1)); label(910,750,'ReLU',r,'m13',54); label(485,870,'wider',w+.5,'gray',42); label(1695,720,'narrow',n+.4,'gray',42,w=240)
    else:
        s,t,h=b[1]+.2,cue(1,'a second'),cue(1,'Each tap'); label(330,260,'numbers',s,'blue',46); label(960,260,'taps',t,'m13',46); label(1560,260,'what gets through',h,'m33',46)
        for i,(a,g,r) in enumerate(((4,0,0),(6,.5,3),(8,1,8))):
            y=370+i*190; th=a*10; H=h+.3+i*.7; bx(110,y-50,130,100,str(a),'blue',56,None,s+i*.2)
            with al(ez(s+.2+i*.2)): box(260,y-th/2,600*ez(s+.3+i*.2,.8),th,P['blue'][1],None,0,6)
            with al(ez(t+i*.2)): box(880,y-62,160,124,P['m13'][0],P['m13'][1],5,16)
            an=math.pi/2*(1-g*ez(H,.6)); L_=48; cx,cy=960,y
            with al(ez(t+.2+i*.2)): line([(cx-L_*math.cos(an),cy-L_*math.sin(an)),(cx+L_*math.cos(an),cy+L_*math.sin(an))],TX['m13'],16)
            if r: box(1060,y-r*5,480*ez(H+.3,.7),r*10,P['m33'][1],None,0,6)
            label(1640,y+20,str(r),H+.6,'m33',60)
        note('The numbers are an example: closed, half open, fully open. A real tap can also make a number larger, or flip its sign.')
def dial_(cx,cy,r,a,t,c,s):
    with al(ez(t,.3)): dot(cx,cy,r,'#232A33'); text(cx,cy+r+56,s,42,INK,1,an='c')
    arrow((cx,cy),(cx+(r-14)*math.sin(a),cy-(r-14)*math.cos(a)),t,TX[c],9)
WS=['the','cat','sat','on','the']
def s08(b):
    if G_()<b[1]-.05:
        t=.1; o=cue(0,'once'); u=cue(0,'LLaMA uses'); p=cue(0,'adds a')
        label(90,340,'original',t,'gray',48,'l')
        for i,w in enumerate(WS[:3]): bx(480+i*430,275,230,105,w,'blue',48,None,t+i*.1); bx(720+i*430,275,120,105,f'+{i+1}','gray',48,None,p+i*.25)
        label(480,450,'once, at the start',o,'gray',42,'l'); label(90,660,'LLaMA',u,'m13',48,'l'); e=cue(0,'in every')
        for i in range(4):
            x=480+i*330; bx(x,600,290,105,f'layer {i+1}','blue',44,None,u+i*.15)
            with al(ez(e+i*.2)): dot(x+145,800,62,'#232A33')
            a=1.6*ez(e+.3+i*.2,1); arrow((x+145,800),(x+145+50*math.sin(a),800-50*math.cos(a)),e+i*.2,TX['m13'],8)
        label(960,906,'rotary positions',cue(0,'rotary')+.2,'m13',46)
    else:
        t=cue(1,'With every')
        for i,w in enumerate(WS): dial_(250+i*355,430,130,math.radians(30*i)*ez(t+i*.4,.8),b[1]+.1+i*.12,'m13',w)
        if G_()>b[2]-.1:
            u=cue(2,'So the angle')
            for i,(a,z) in enumerate(((0,1),(2,3))): path([(250+a*355,645),(250+a*355,695),(250+z*355,695),(250+z*355,645)],u+i*.7,TX['yellow'],5,False); label(250+(a+.5)*355,755,'same angle',u+.5+i*.7,'yellow',44)
            label(960,870,'same distance, same angle',cue(2,'wherever'),INK,48); sweep(250,1670,250,cue(2,"Together, these parts"),2,1.3)
def s09(b):
    x=580; frame_(x,.1); arrow((x+340,938),(x+340,892),.2,INK,6); T_=(cue(0,'First normalize'),cue(0,'then attention'),cue(1,'Then normalize'),cue(1,'run the')); A_=(cue(0,'is added'),cue(1,'and add')); lay(x,T_,A_)
    q=cue(0,'turning'); a=lin(q,7)*5
    with al(ez(q)): dot(1440,665,72,'#232A33')
    arrow((1440,665),(1440+58*math.sin(a),665-58*math.cos(a)),q,TX['m13'],8); label(1540,680,'turning arrows',q+.2,'blue',38,'l',w=290)
    if G_()>b[1]:
        t=cue(1,'the taps')
        with al(ez(t)): box(1375,300,130,104,P['m13'][0],P['m13'][1],5,14); an=math.pi/2*(1-ez(t+.3,.8)); line([(1440-40*math.cos(an),352-40*math.sin(an)),(1440+40*math.cos(an),352+40*math.sin(an))],TX['m13'],14)
        label(1540,367,'taps',t+.2,'m13',42,'l',w=290)
        k=cue(1,'How many'); [pulse([(x+340,862),(x,862),(x,582),(x+318,582),(x+318,562),(x,562),(x,272),(x+318,272)],k+i*1.9,k+i*1.9+1.8,TX['yellow'],14) for i in range(2)]
    for i,y in ((0,784),(1,471)): label(480,y+14,'normalize first',T_[i*2]+.3,'yellow',40,'r',w=380)
M=[('7 billion','m7',32,4096,1.0),('13 billion','m13',40,5120,1.0),('33 billion','m33',60,6656,1.4),('65 billion','m65',80,8192,1.4)]
def s10(b):
    f=cue(0,'There are'); w_=cue(0,'wider'); l_=cue(0,'more layers')
    for i,(n,c,l,d,k) in enumerate(M):
        x=130+i*430; w=330*d/8192; t=f+i*.45 if i else .1; lh=440/80
        for j in range(l//4):
            with al(ez(t+j*.03,.3)): box(x+165-w/2,700-(j+1)*lh*4,w,lh*4-4,P[c][0],P[c][1],2.5,4)
        label(x+165,765,n,t+.4,c,46); label(x+165,818,f'{l} layers',l_+i*.2,'gray',38)
        if G_()>b[1]-.1: label(x+165,880,'1 trillion tokens' if k==1 else '1.4 trillion',(cue(1,'The two small') if k==1 else cue(1,'The two large'))+(i%2)*.4,INK,40)
    label(90,235,'parameters: the numbers a model learns',f+1.6,'gray',38,'l'); pulse([(1830,695),(1830,285)],cue(1,'How does'),cue(1,'How does')+1.6,TX['yellow'],14)
    note('Each block stands for four layers. The width shows how many numbers describe one token (4,096 to 8,192).')
def s11(b):
    if G_()<b[1]-.05:
        F=chart(230,800,1350,290,'tokens read','error',.1,[('0',0),('500 billion',5/14),('1 trillion',10/14),('1.4',1)],None); f=lambda v:(v-1.5)/.7
        D={'m7':[(.4,2.12),(1,2.03),(2,1.96),(4,1.9),(6,1.865),(8,1.83),(10,1.80)],'m13':[(.4,2.1),(1,1.99),(2,1.91),(4,1.855),(6,1.81),(8,1.765),(10,1.73)],'m33':[(.4,2.06),(1,1.92),(2,1.84),(4,1.77),(6,1.735),(8,1.7),(10,1.665),(12,1.635),(14,1.62)],'m65':[(.4,2.03),(1,1.88),(2,1.795),(4,1.73),(6,1.695),(8,1.65),(10,1.615),(12,1.58),(14,1.56)]}
        g=cue(0,'how badly'); z=cue(0,'And larger')
        for i,(n,c,*_) in enumerate(M): series(F,[(x/14,f(y)) for x,y in D[c]],c,g+i*.7,2.2,False); e=D[c][-1]; label(F(e[0]/14,0)[0]+24,F(0,f(e[1]))[1]+(4 if i==0 else 14 if i==1 else 4 if i==2 else 34),n,z+i*.3,c,42,'l',400)
        note('Read off Figure 1, without the small spikes.')
    else:
        t=b[1]+.1; g=cue(1,'kept about'); d=cue(1,'three weeks')
        for i in range(256):
            with al(ez(t+(i%32)*.02,.3)): box(110+(i%32)*53,250+(i//32)*53,45,45,P['m65'][0 if G_()<g+(i%32)*.03 else 1],P['m65'][1],2,6)
        label(960,740,'2,048 graphics cards',g+.6,'m65',54)
        with al(ez(d-.4)): box(460,785,1000,50,P['gray'][0],P['gray'][1],2,12)
        box(460,785,1000*lin(d-.2,3),50,P['yellow'][1],None,0,12); label(960,900,'about 21 days',d+.2,'yellow',50); note('Each square stands for 8 cards.')
def s12(b):
    if G_()<b[1]-.05:
        g,m=cue(0,'GPT-3'),cue(0,'more than ten')
        for x,r,c,n,k,q in ((560,250*math.sqrt(13/175),'m13','LLaMA','13 billion',.1),(1290,250,'gray','GPT-3','175 billion',g)):
            with al(ez(q)): dot(x,510,r*ez(q,.8),P[c][1])
            label(x,830,n,q+.2,c,50,w=700); label(x,890,k,q+.5 if q<1 else m,c,44,w=700)
    elif G_()<b[2]-.05:
        T_=[cue(1,'what happens'),cue(1,'who is'),cue(1,'easy science')]; label(1100,262,'GPT-3',b[1]+.4,'gray',46,'l'); label(1300,262,'LLaMA, 13 billion',b[1]+.7,'m13',46,'l')
        for i,(n,a,c) in enumerate((('what happens next?',78.9,79.2),('who is meant?',70.2,73.0),('easy science',68.8,74.8))):
            y=305+i*200; k=1050/85; q=T_[i]; label(520,y+88,n,q,INK,44,'r',440); box(560,y,k*a*ez(q+.3,.7),70,P['gray'][1],None,0,6); box(560,y+76,k*c*ez(q+.8,.7),70,P['m13'][1],None,0,6); label(580+k*a,y+50,f'{a:.1f}',q+.8,'gray',44,'l'); label(580+k*c,y+128,f'{c:.1f}',q+1.3,'m13',44,'l')
        note('Percent right on HellaSwag, WinoGrande and ARC easy, without examples in the prompt.')
    else: chip(300,290,540,540,b[2]+.1,b[2]+1.8,'m13'); label(1350,540,'LLaMA, 13 billion',b[2]+.4,'m13',62,w=840); label(1350,630,'one graphics card',cue(2,'a single'),INK,56,w=840); q=cue(2,'So how'); pulse([(960,700),(1750,700)],q,q+1.9,TX['m65'],18)
def s13(b):
    if G_()<b[1]-.05:
        for x,v,c,n,k,t in ((330,65,'m65','LLaMA','65 billion',.1),(860,70,'gray','Chinchilla','70 billion',cue(0,'Chinchilla')),(1500,540,'purple','PaLM','540 billion',cue(0,'PaLM'))):
            r=260*math.sqrt(v/540)
            with al(ez(t)): dot(x,500,r*ez(t,.8),P[c][1])
            label(x,830,n,t+.2,c,50,w=560); label(x,890,k,t+.6,c,42,w=560)
    else:
        for i in range(3):
            with al(ez(b[1]+.2+i*.3)*(1-ez((cue(1,'LLaMA beats')-.5,cue(1,'Chinchilla'),cue(1,"it's about"))[i],.5))): box(430,330+i*185,1150,140,None,LINE,3,8)
        label(430,280,'general questions, percent right',b[1]+.1,'gray',44,'l'); hbars([('LLaMA',39.9,'m65',cue(1,'LLaMA beats')-.5,'39.9'),('Chinchilla',35.5,'gray',cue(1,'Chinchilla'),'35.5'),('PaLM',39.6,'purple',cue(1,"it's about"),'39.6')],y=330,x=430,W=1150,h=140,gap=185,mx=42,size=48,vsize=56); sweep(440,1500,867,cue(1,"But it isn't"),1,1.6); note('NaturalQuestions, with 64 examples in the prompt.')
def ex(v,t,q=0):
    X,W,mx=430,1150,73; label(430,280,'57 subjects, percent right',t[3],'gray',44,'l')
    for i,(n,vv,c) in enumerate((('LLaMA',v,'m65'),('Chinchilla',67.5,'gray'),('PaLM',69.3,'purple'))):
        y=330+i*185; label(X-28,y+88,n,t[i],INK,48,'r',340); box(X,y,W*vv/mx*ez(t[i],.8),140,P[c][1],None,0,8); label(X+W*vv/mx+22,y+90,f'{vv:.1f}',t[i]+.6,c,56,'l')
def s14(b):
    if G_()<b[1]-.05: k=cue(0,'a few points'); ex(63.4,(cue(0,"On a broad"),k,k+.6,.1)); note('MMLU, with five examples in the prompt. Sizes: 65, 70 and 540 billion parameters.')
    else:
        t,u=cue(1,'LLaMA read'),cue(1,'The others'); label(90,285,'books and science papers',cue(1,'a possible'),'gray',48,'l'); label(90,430,'LLaMA',t,'m65',48,'l'); pages(430,350,120,150,1,t,.2,'m65'); label(590,445,'177 gigabytes',t+.5,'m65',48,'l'); label(90,660,'others',u,'gray',48,'l'); pages(430,580,1330,150,11,u,.12,'gray'); label(430,810,'up to 2 terabytes',u+1.3,'gray',48,'l'); sweep(560,1750,900,cue(1,"But there's"),1,1.5)
def s15(b):
    t=cue(0,'that lifts'); v=lerp(63.4,68.9,ez(t,1.8)); ex(v,(.1,.1,.1,.1)); i=cue(0,'instructions')
    line([(430+1150*63.4/73,330),(430+1150*63.4/73,470)],BG,5,ez(t+.2),False,[10,8]); label(470,418,'+ short training on instructions',i,BG,46,'l',w=900)
    ring(430,330,1150*68.9/73+170,140,cue(0,'past')+.8)
    if G_()>b[1]: label(960,905,'one experiment',cue(1,'only tried'),'yellow',46); sweep(440,1700,493,cue(1,'So what'),1,1.8)
def s16(b):
    if G_()<b[1]-.05:
        p,j,r=cue(0,'They pick'),cue(0,'who does'),cue(0,'rude'); [page(110+i*150,225,120,130,.1+i*.12,'gray',4,i) for i in range(11)]
        with al(ez(p)): box(90,420,850,430,NEU,P['m65'][1],3,16); text(515,490,'prejudice',50,TX['m65'],1,an='c')
        bx(170,590,250,120,'nurse','gray',52,None,j); arrow((430,650),(610,585),j+.4,TX['m65'],14); arrow((430,650),(610,730),j+.7,MUT,4); label(700,600,'she',j+.5,'m65',64); label(700,755,'he',j+.8,'gray',46)
        with al(ez(r)): box(980,420,850,430,NEU,P['m13'][1],3,16); text(1405,490,'rude language',50,TX['m13'],1,an='c'); box(1230,550,350,170,P['m13'][1],None,0,40); poly_([(1290,710),(1350,710),(1280,780)],P['m13'][1])
        label(1405,665,'#%&!',r+.3,BG,84); note('The job example follows a test with sentences about jobs (Section 5.3).')
    else: label(430,280,'true answers, percent',b[1]+.1,'gray',44,'l'); u,v=cue(1,'the largest'),cue(1,'GPT-3'); hbars([('LLaMA',57,'m65',u,'57'),('GPT-3',28,'gray',v,'28')],y=330,x=430,W=1250,h=160,gap=220,mx=100,size=48,vsize=56); w=cue(1,'still wrong'); box(430+12.5*57+4,332,12.5*43-4,156,None,TX['yellow'],4,8,[12,10]) if G_()>w else None; label(1480,428,'wrong',w,'yellow',46,w=320); note('TruthfulQA. The full width is 100 percent.')
def s17(b):
    m,c=cue(0,'can match'),cue(0,'Like a small'); chip(150,330,170,170,.1,1,'m7',6); [page(400+(i%5)*85,315+(i//5)*105,70,90,cue(0,'that reads')+i*.1,'m7',3,i) for i in range(10)]
    label(905,440,'≈',m,'yellow',90); 
    with al(ez(m+.2)): dot(1090,410,115,P['gray'][1])
    label(240,575,'small',.4,'m7',44); label(1090,575,'far larger',m+.4,'gray',44); car(1340,480,260,c,'m7'); [drop(1660+i*62,440,16,c+.8+i*.2) for i in range(3)]; label(1540,575,'less fuel',c+.8,'yellow',44)
    if G_()>b[1]-.1:
        for i,(s,q,t) in enumerate((('only public text','yellow',cue(1,'only public')),('three changes','blue',cue(1,'three changes')),('released to researchers','m13',cue(1,'released')))): bx(90+i*595,690,550,130,s,q,46,None,t)
        label(960,900,'arxiv.org/abs/2302.13971',cue(1,'all four'),TEAL,38)
