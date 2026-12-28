from more import *
import kit
# paper's Figure 1 colors: blue = what goes in, green = measured, yellow = predicted, pink = the search
CH=['1 The problem','3 Two parts','3.1 Predict','3.2 Search','4 Is it right?','4.7 Results','Limits']
kit.SEC={0:'#DDE1E8',1:TX['yellow'],2:TX['green'],3:TX['pink'],4:TX['yellow'],5:TX['pink'],6:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 2','So many settings'),'s02':(0,'Section 1','Try, crash, try again'),'s03':(1,'Section 3','Predict, then search'),'s04':(2,'Section 3.1','Shrink, measure, scale back up'),'s05':(2,'Section 3.1','What to shrink first'),'s07':(4,'Section 4.1','Close to the real runs'),'s08':(4,'Section 4.6','On larger clusters'),'s09':(3,'Section 3.2','Two ways to search'),'s10':(5,'Section 4.7','A jump'),'s11':(5,'Section 4.7','On the real cluster'),'s12':(5,'Section 4.8','The order is what counts'),'s13':(6,'Section 4.12','Where it stops'),'s14':(6,'In short','What to remember')}
FIG={'s03':'Drawn from Figure 1','s04':'Drawn from Algorithm 1','s05':'Drawn from Algorithm 1','s07':'Figure 2','s08':'Table 7','s10':'Figure 3a','s11':'Tables 8 and 9','s12':'Table 10'}
kit.FIGPRE=''
G_=lambda:kit.G.T
def cook(x,y,t,c='blue',r=34):
    "a person with a cook's hat"
    person(x,y,r,t,c)
    with al(ez(t,.3)): box(x-r*.85,y-r*2.55,r*1.7,r*1.1,INK,None,0,r*.5); box(x-r*.7,y-r*1.75,r*1.4,r*.42,INK,None,0,4)
def plate(x,y,t,r=26):
    with al(ez(t,.3)): dot(x,y,r,INK); dot(x,y,r*.72,NEU); dot(x,y,r*.42,OR)
def watch(x,y,t,t1,r=60,c='yellow'):
    "a stopwatch that runs from t to t1"
    with al(ez(t,.3)):
        box(x-10,y-r-24,20,26,P[c][1],None,0,4); dot(x,y,r,P[c][1]); dot(x,y,r-9,BG); a=-math.pi/2+2*math.pi*.8*lin(t,max(.2,t1-t)); line([(x,y),(x+(r-20)*math.cos(a),y+(r-20)*math.sin(a))],P[c][1],7)
def cards_(x,y,cols,rows,t,c,s=44,g=10,every=.01):
    for i in range(cols*rows):
        with al(ez(t+i*every,.3)): box(x+(i%cols)*(s+g),y+(i//cols)*(s+g),s,s,c if isinstance(c,str) and c[0]=='#' else P[c][1],None,0,6)
def s00(b): title_slide(b[0],['Beyond the','Trial-and-Error Loop'],['Hybrid Projection and Automated Tuning','for Distributed Training'],'Anshu Raina, Peyman Razaghi, Yuankai Chen, Cheng Yao, Yao Fu, et al.','AMD · October 2026',[('Paper','arxiv.org/abs/2610.19423'),('Code','github.com/AMD-AGI/Primus')])
def s01(b):
    if G_()<b[2]-.05:
        for i in range(6): cook(220+i*296,330,.1+i*.12); 
        with al(ez(.3)): box(90,395,1740,26,P['gray'][1],None,0,6)
        for i in range(12): plate(170+i*143,450,.6+i*.08,24)
        Q=[('who does what?','split over cards','blue'),('how many at once?','text at a time','green'),('keep, or make again?','store or redo','yellow')]
        t=[cue(0,'Who does'),cue(0,'How many'),cue(0,'what do you keep')]; u=[cue(1,'How to split'),cue(1,'how much text'),cue(1,'what to store')]
        for i,(k,m,c) in enumerate(Q):
            x=90+i*590; bx(x,530,560,110,k,'gray',44,None,t[i])
            if G_()>b[1]-.1: arrow((x+280,652),(x+280,715),u[i]-.1); bx(x,725,560,120,m,c,46,None,u[i])
    else:
        R=random.Random(4); q=ez(cue(2,'Most are slow'),.8); q2=ez(cue(2,"or don't"),.8); q3=ez(cue(2,'How do you'),.8)
        for i in range(520):
            r=R.random(); k=q3 if r<.02 else q2 if r<.55 else q; c=GN if r<.02 else RD if r<.55 else GRB
            with al(ez(b[2]+.1+i*.004)): box(90+(i%40)*43.6,215+(i//40)*43,36,35,mix('#39414F',c,k*(1 if r<.02 else .75)),None,0,5)
        label(90,850,'about 10,000 setups',b[2]+.6,INK,46,'l')
        for x,c,n,t in ((680,GRB,'slow',cue(2,'Most are slow')),(960,RD,"don't fit in memory",cue(2,"or don't")),(1560,GN,'good',cue(2,'How do you'))):
            with al(ez(t)): dot(x,835,15,c)
            label(x+35,850,n,t,INK,42,'l')
        w=cue(2,'without trying'); pulse([(90,792),(1830,792)],w-.6,w+2.2,TX['green'],14)
        note('For one model on 64 cards. The colors are an illustration, not the real shares.')
def s02(b):
    t=[cue(0,'They start'),cue(0,'now it'),cue(0,'So they change')]; e=[cue(0,'it crashes'),cue(0,'too slow'),None]
    for i in range(3):
        x=90+i*610; bad=ez(e[i]) if e[i] else 0; base=BL; col=mix(base,(RD if i==0 else YL),bad)
        with al(ez(t[i]-.2 if i else .1)): box(x,250,520,400,NEU,mix(GRB,(RD if i==0 else YL),bad),4,16)
        for k in range(48):
            with al(ez((t[i] if i else .3)+k*.012,.3)): box(x+44+(k%8)*55,285+(k//8)*55,45,45,col,None,0,6)
        if e[i]: label(x+260,720,('crash','too slow')[i],e[i],('red','yellow')[i],52)
        else: label(x+260,720,'?',cue(1,'Why is it'),INK,64)
        if i: arrow((x-82,450),(x-8,450),t[i]-.5,INK,6)
    h=cue(1,'Each round')
    for i in range(3): watch(350+i*610,820,h+i*.4,h+4.5+i*.4,48,'orange')
    label(655,840,'hours',h+.8,'orange',48); label(1265,840,'hours',h+1.2,'orange',48)
def s03(b):
    p,s,g=cue(0,'predicts how'),cue(1,'a search'),cue(1,'until it has')
    with al(ez(.1)): box(90,330,420,400,NEU,BL,4,18); text(300,400,'a setup',46,TX['blue'],1,an='c')
    for i in range(4):
        with al(ez(.2+i*.15)): line([(150,470+i*62),(450,470+i*62)],LINE,8); dot(190+[90,200,40,150][i],470+i*62,17,BL)
    arrow((525,530),(655,530),p-.3,INK,7)
    with al(ez(p)): box(670,330,480,400,NEU,YL,4,18); text(910,400,'prediction',46,TX['yellow'],1,an='c')
    for i in range(41):
        a=math.pi*(1+i/40)
        with al(ez(p+.2)): dot(910+135*math.cos(a),620+135*math.sin(a),9,YL)
    a=math.pi*(1+.72*ez(p+.5,1.2)); line([(910,620),(910+105*math.cos(a),620+105*math.sin(a))],INK,9,ez(p+.3)); label(910,695,'how fast?',p+.6,INK,40)
    if G_()>b[1]-.1:
        with al(ez(s)): box(1410,330,420,400,NEU,PK,4,18); text(1620,400,'search',46,TX['pink'],1,an='c'); dot(1600,540,72,P['pink'][1]); dot(1600,540,56,NEU); line([(1652,592),(1710,650)],PK,18)
        arrow((1395,490),(1165,490),s+.4,PK,6); arrow((1165,570),(1395,570),s+.7,YL,6)
        u=cue(1,'It asks')
        for k in range(4): pulse([(1395,490),(1165,490)],u+k*1.5,u+k*1.5+.7,PK,17); pulse([(1165,570),(1395,570)],u+k*1.5+.75,u+k*1.5+1.4,YL,17)
        path([(1620,745),(1620,830),(1190,830)],g,TX['green'],7); bx(730,775,445,110,'a good setup','green',46,None,g+.5)
def s04(b):
    if G_()<b[1]-.05:
        c,r=cue(0,'one cook'),cue(0,'work out'); cook(350,480,.1,'blue',62)
        with al(ez(.1)): box(180,600,480,26,P['gray'][1],None,0,6)
        plate(560,560,cue(0,'one dish'),44); watch(800,480,c,r+.5,84,'green'); label(800,640,'measured',c+.4,'green',46)
        for i in range(15): cook(1130+(i%5)*150,330+(i//5)*165,r+i*.07,'gray',26)
        label(1430,790,'worked out on paper',r+.4,'yellow',46); arrow((920,480),(1050,480),r-.1,INK,7)
    else:
        T_=[('1  shrink','blue',b[1]+.2),('2  measure','green',cue(2,'Then it')),('3  scale up','yellow',cue(3,'Finally'))]
        for i,(n,c,t) in enumerate(T_):
            x=90+i*600
            with al(ez(t)): box(x,210,540,670,NEU,P[c][1],3,16); text(x+270,275,n,46,TX[c],1,an='c')
            if i: arrow((x-54,545),(x-6,545),t-.1,INK,6)
        s=cue(1,'it shrinks'); o=cue(1,'one server'); one=cue(1,'even on')
        for k in range(48):
            with al(ez(s-.6+k*.01)*(1-.75*ez(o))): box(130+(k%8)*58,310+(k//8)*48,48,38,GRB,None,0,5)
        arrow((360,610),(360,665),o-.1,INK,6)
        for k in range(8):
            with al(ez(o+k*.06)*(1 if k==0 else 1-.7*ez(one))): box(130+k*58,685,48,48,BL,None,0,5)
        label(360,810,'one server, or one card',o+.4,'blue',40,w=500)
        if G_()>b[2]-.1:
            k0=cue(2,'a stack'); r=cue(2,'So it runs')
            for k in range(9):
                kind=k<2; pick=k in(1,5); a=ez(k0+k*.1)*(1 if pick else 1-.7*ez(r))
                with al(a): box(730,625-k*36,170,28,P['orange' if kind else 'green'][1],None,0,6)
            for j,(yy,c) in enumerate(((445,'green'),(589,'orange'))): box(925,yy,255*lin(r+.6+j*.9,1.4),28,P[c][1],None,0,6)
            watch(960,745,r+.3,r+3.2,42,'green'); label(1030,760,'timed',r+.6,'green',42,'l'); label(815,690,'layers',k0+.4,INK,38,w=200)
        if G_()>b[3]-.1:
            c=cue(3,'What was left'); a=cue(3,'and added')
            for j,(yy,cc,w,t) in enumerate(((345,'green',260,T_[2][2]+.4),(425,'yellow',210,c),(505,'yellow',130,c+.7))): 
                with al(ez(t)): box(1335+0,yy,w*ez(t,.6),54,P[cc][1],None,0,6)
            label(1615,385,'measured',T_[2][2]+.6,'green',36,'l',w=200); label(1570,465,'calculated',c+.3,'yellow',36,'l',w=250)
            line([(1335,590),(1785,590)],MUT,4,ez(a)); 
            for j,(xx,w,cc) in enumerate(((1335,210,'green'),(1545,145,'yellow'),(1690,95,'yellow'))):
                with al(ez(a+j*.25)): box(xx,620,w,64,P[cc][1],None,0,4)
            z=cue(3,'But what'); pulse([(1335,652),(1785,652)],z,z+3.4,INK,14)
            label(1560,760,'time for the',a+.6,INK,40); label(1560,812,'whole cluster',a+.6,INK,40)
def s05(b):
    T_=[('pipeline','green',cue(0,'The first')),('experts','yellow',cue(2,'The second')),('pieces of a layer','orange',cue(3,'The third'))]
    for i,(n,c,t) in enumerate(T_):
        x=90+i*600
        with al(ez(t if i else .1)): box(x,210,540,590,NEU,P[c][1],3,16); text(x+270,275,n,46,TX[c],1,an='c')
    p=cue(0,'each card does')
    for k in range(12):
        with al(ez(.4+k*.22)*(1-ez(p-.4,.4))): box(230,325+k*32,260,25,P['green'][1],None,0,5)
    if G_()<p: label(360,755,'all layers of the model',2.6,'green',38,w=500)
    pulse([(200,325),(200,700)],3.2,4.8,INK,14)
    for i in range(4):
        y=325+i*95
        with al(ez(p+i*.3)): box(150,y,110,72,BL,None,0,8); 
        for k in range(3): 
            with al(ez(p+.1+i*.3+k*.05)): box(290+k*62,y+8,50,56,P['green'][1],None,0,6)
        if i<3: arrow((205,y+75),(205,y+93),p+.3+i*.3,INK,4)
    for i in range(4): cook(555,372+i*95+8,cue(0,'like cooks')+i*.15,'gray',15)
    u=cue(1,'Its timing')
    for k in range(3): pulse([(205,325),(205,680)],u+k*1.6,u+k*1.6+1.5,INK,13)
    label(360,755,'fixed rules',u,'green',42,w=500); label(360,875,'1  goes first',cue(1,"That's why"),'green',46,w=500)
    if G_()>b[2]-.1:
        e=cue(2,'parts that each')
        for k in range(6):
            with al(ez(e+k*.12)*(1-ez(cue(2,'Every card')-.3,.4))): box(735+k*78,450,60,100,P[('purple','pink','orange','green','blue','gray')[k]][1],None,0,8)
        for k in range(3): pulse([(700,620),(735+(k*2+1)*78+30,570)],e+1+k*.8,e+2+k*.8,INK,15)
        h,m=cue(2,'Every card'),cue(2,'only the messages'); D=[(795,370),(1015,370),(795,560),(1015,560)]
        for j,(i,k) in enumerate(((0,1),(0,2),(1,3),(2,3),(0,3),(1,2))):
            line([(D[i][0]+55,D[i][1]+45),(D[k][0]+55,D[k][1]+45)],YL,5,ez(h+1+j*.12))
            for z in range(2): pulse([(D[i][0]+55,D[i][1]+45),(D[k][0]+55,D[k][1]+45)],m+z*1.3,m+1.1+z*1.3,INK,11)
        for i,(xx,yy) in enumerate(D):
            with al(ez(h+i*.2)): box(xx-20,yy-15,150,120,P['blue'][0],BL,4,10); [box(xx-6+k*42,yy+10,34,70,P[('purple','pink','orange','green')[i]][1],None,0,5) for k in range(3)]
        label(960,755,'only messages change',m,'yellow',42,w=500); label(960,875,'2  goes second',m+1.2,'yellow',46,w=500)
    if G_()>b[3]-.1:
        k0=cue(3,'cuts'); g=22*ez(k0+.3,.7)
        for i in range(4):
            with al(ez(T_[2][2]+.2)): box(1337+i*(95+g),420,95,150,P['orange'][1],None,0,8)
            cook(1384+i*(95+g),665,cue(3,'like many')+i*.12,'gray',20)
        z=cue(3,'Now you can')
        for q in range(3): pulse([(360+q*600,850),(360+q*600+1,800)],z+q*.7,z+1.2+q*.7,INK,14)
        h=cue(3,'hardest'); label(1560,755,'hardest to calculate',h,'orange',42,w=500); label(1560,875,'3  goes last',cue(3,'so it goes'),'orange',46,w=500)
def s07(b):
    R_=[('Llama 8B, 8-bit',[8.9,8.8]),('Llama 70B, 8-bit',[8.2,5.7]),('Llama 70B, 16-bit',[-7.4,-7.5]),('Mixtral 8×22B',[6.1,1.6])]
    r,c=cue(0,'Each row'),cue(0,'Each column'); label(90,300,'measured on',c,MUT,36,'l')
    for i,n in enumerate(('1 card','8 cards')): label(825+i*665,300,n,c+.2+i*.3,INK,40)
    v0=cue(1,'The numbers'); pulse([(75,340),(75,850)],r,r+1.6,INK,13)
    for k,(n,V) in enumerate(R_):
        y=325+k*138; label(90,y+76,n,.2+k*.5,INK,42,'l',w=390)
        for i,v in enumerate(V):
            t=v0+k*.75+i*.16
            with al(ez(c+.4+i*.3)): box(520+i*665,y,610,120,None,LINE,3,10)
            with al(ez(t)): box(520+i*665,y,610,120,mix('#1E4D38','#8A6A2A',abs(v)/10),None,0,10); text(825+i*665,y+77,f'{v:+.1f}%'.replace('-','−'),46,INK,1,an='c')
    o=cue(1,'Even with')
    with al(ez(o)): box(508,315,634,560,None,INK,6,16,[16,12])
    pulse([(650,900),(1625,900)],cue(2,'But these'),cue(2,'But these')+3,TX['yellow'],14)
    note('How far the predicted speed is from the real one. The real runs used 32 or 64 cards. Tests with 2 and 4 cards were within about ten percent, too.')
def s08(b):
    for i,(n,k,p,m,e,t) in enumerate((('Qwen3 235B','256 cards',4860,4952,'1.9% off',cue(0,'on hundreds')),('DeepSeek-V3','1,024 cards',2808,2946,'4.7% off',cue(0,'about a thousand')))):
        y=225+i*270; label(90,y+75,n,t if i else .3,INK,46,'l'); label(90,y+130,k,t,MUT,40,'l')
        for j,(l,v,c) in enumerate((('predicted',p,'yellow'),('real',m,'green'))):
            with al(ez(t+.3+j*.5)): text(500,y+58+j*100,l,38,TX[c],1); box(710,y+10+j*100,760*v/4952*ez(t+.4+j*.5,.7),78,P[c][1],None,0,8)
        label(1830,y+115,e,cue(0,'came within')+i*.4,'green',50,'r')
    s=cue(1,'takes seconds')
    if G_()>b[1]-.1:
        watch(150,825,s,s+1.2,50,'yellow'); label(230,842,'seconds',s+.2,'yellow',48,'l')
        for i in range(24):
            q=cue(1,'compare many')
            with al(ez(q+i*.12)): box(800+(i%12)*86,775+(i//12)*62,72,48,P['pink'][1] if i%5 else P['yellow'][1],None,0,7)
    note('Tokens a second for each card. Measured on 8 cards, then calculated for the whole cluster.')
KN=['text at a time','store or redo','sending messages','pipeline']
def knobs(x,y,t,pos,w,c,hot=(),lab=True):
    for i,n in enumerate(KN):
        yy=y+i*105
        with al(ez(t+i*.15)):
            if lab: text(x,yy+13,n,36,INK,1)
            X=x+(365 if lab else 0); line([(X,yy),(X+w,yy)],LINE,12); dot(X+w*pos[i],yy,24,P[c][1] if i in hot else P['gray'][1])
B0=[.75,.2,.2,.5]
def mv(i,t,to,back=True): return (ez(t,.5)-(ez(t+1.0,.4) if back else 0))*(to-B0[i])
def s09(b):
    pl=cue(0,'a simple planner'); n=cue(0,'and notes'); lm=cue(1,'a language'); sv=cue(1,'It may move'); ck=cue(2,'a quick memory'); out=cue(2,"thrown out")
    P0=[mv(i,pl+.6+i*1.4,(.1,.9,.9,.85)[i]) for i in range(4)]; pos=[B0[i]+P0[i] for i in range(4)]; hot=[i for i in range(4) if P0[i] and abs(P0[i])>.01]
    with al(ez(.1)): box(90,205,850,540,NEU,YL,4,16); text(515,275,'planner: one at a time',46,TX['yellow'],1,an='c')
    knobs(135,360,.2,pos,375,'yellow',hot)
    if G_()>b[1]-.1:
        q=ez(sv+.4,.8); r=ez(sv+3,.8); pos=[lerp(B0[0],.1,q),lerp(B0[1],.9,q),lerp(B0[2],.9,q),B0[3]]
        with al(ez(lm)): box(980,205,850,540,NEU,PK,4,16); text(1405,275,'language model: several',46,TX['pink'],1,an='c')
        knobs(1025,360,lm+.3,pos,750,'pink',(0,1,2) if q>.05 else (),False); arrow((943,480),(978,480),cue(1,'reads these'),INK,7)
    if G_()>b[2]-.1:
        with al(ez(ck)): box(800,765,320,90,P['blue'][0],BL,4,14); text(960,825,'does it fit?',44,INK,1,an='c')
        for k in range(5):
            t=ck+.7+k*1.3; bad=k in(1,3); pulse([(330,810),(790,810)],t-.6,t+.3,PK,18)
            pulse([(1130,810),(1500,810)] if not bad else [(960,860),(1110,890)],t+.4,t+1.2,RD if bad else GN,18)
        label(1530,825,'predict its speed',ck+1.6,'green',42,'l',w=300); label(105,825,'new setup',ck+.2,'pink',42,'l'); label(960,905,'thrown out',out,'red',42) 
def s10(b):
    x0,x1,y0,y1=230,1230,820,300; X=lambda i:x0+i/29*(x1-x0); Y=lambda v:y0-(v-3000)/(5200-3000)*(y0-y1)
    p,j=cue(1,'The planner finds'),cue(1,"The language model's"); g=cue(1,'it gets stuck'); d=cue(0,'AMD had'); pulse([(x0,y0),(x1,y0)],1.2,cue(0,'AMD had'),INK,14); u=cue(0,'the dashed'); pulse([(x0,Y(3475)),(x1,Y(3475))],u-.8,u+1.6,INK,14)
    with al(ez(.1)): text(90,250,'predicted speed of the best setup so far',42,INK,1); line([(x0,y1),(x0,y0),(x1+20,y0)],MUT,4); text((x0+x1)/2,y0+60,'tries',40,MUT,1,an='c')
    line([(x0,Y(3475)),(x1+20,Y(3475))],P['green'][1],5,ez(d,1),False,[14,11]); label(x1+40,Y(3475)+14,'published: 3,475',d+.4,'green',42,'l',w=560)
    line([(X(0),Y(3330)),(X(3),Y(3330)),(X(3),Y(4036)),(X(11),Y(4036))],YL,10,ez(p,2.2)); label(X(3)+20,Y(4036)-28,'planner: 4,036',p+1.4,'yellow',42,'l',w=270)
    pulse([(X(3),Y(4036)),(X(11),Y(4036))],g,g+1.4,INK,12)
    line([(X(11),Y(4036)),(X(12),Y(4036)),(X(12),Y(4908)),(X(29),Y(4908))],PK,10,ez(j,1.8)); label(X(12)+20,Y(4908)-28,'language model: 4,908',j+1,'pink',42,'l',w=600)
    if G_()>b[2]-.1:
        for i,(n,w) in enumerate((('less text at a time','less text'),('store everything','store every'),('faster messages','a faster way'))): bx(1320,300+i*110,510,90,n,'pink',42,None,cue(2,w))
        o=cue(2,'only a pred'); k=[pulse([(X(12),Y(4908)),(X(29),Y(4908))],o+z*1.5,o+1.4+z*1.5,INK,13) for z in range(2)]
    note('Tokens a second for each card. Redrawn from Figure 3a; the first value is read off the chart.')
def s11(b):
    s=cue(0,'slower than'); f=cue(0,'much faster'); label(90,265,'the new setup and the published one',.1,INK,42,'l')
    for i,(n,sub,v,c,t) in enumerate((('published','real run',3475,'gray',.3),('found','predicted',4908,'yellow',.8),('found','real run',4402,'green',cue(0,'real cluster')))):
        y=300+i*150
        with al(ez(t)): text(90,y+52,n,44,INK,1); text(90,y+100,sub,38,TX[c],1); box(440,y,1050*v/4908*ez(t+.1,.9),112,P[c][1],None,0,8); text(440+1050*(v if i==0 else 4908)/4908+24,y+74,f'{v:,}',50,TX[c],1)
    x=440+1050*4402/4908; e=440+1050; c=cue(0,'real cluster'); [pulse([(440,706),(x,706)],q,q+1.3,INK,14) for q in (5.6,7.6)]; pulse([(e,450),(e,600)],s,s+1.4,TX['yellow'],14)
    with al(ez(s)): box(x,600,e-x,112,None,YL,4,4,[12,9])
    label(1830,775,'10% less than predicted',s+.3,'yellow',40,'r',w=700); label(440,775,'27% faster',f,'green',50,'l')
    if G_()>b[1]-.1:
        h=cue(1,'half an hour'); watch(490,865,h,h+2,42,'pink'); label(560,882,'about 30 minutes of search',h+.3,'pink',44,'l'); u=cue(1,'But the pred')
        for z in range(2): pulse([(e,600),(e,712),(x,712),(x,600),(e,600)],u+z*2,u+1.9+z*2,TX['yellow'],14)
    note('Tokens a second for each card.')
def s12(b):
    A=[('A',88,78),('B',74,65),('C',60,53),('D',44,38)]; h=cue(0,'a bit too'); l=cue(0,'The longest'); o=cue(0,'only the order')
    for j,(n,k,c,t) in enumerate((('predicted',1,'yellow',.1),('real',2,'green',cue(0,'Say every')))):
        x=90+j*590; label(x,262,n,t,c,46,'l')
        for i,r in enumerate(A):
            with al(ez(t+.1+i*.15)): text(x,356+i*125,r[0],46,INK,1); box(x+60,300+i*125,470*r[k]/100*ez(t+.1+i*.15,.6),84,P[c][1],None,0,6)
            if j==0:
                with al(ez(h+i*.1)): box(x+60+470*r[2]/100,300+i*125,470*(r[1]-r[2])/100,84,P['red'][0],P['red'][1],3,4)
    label(150,845,'a bit too high',h+.3,'red',42,'l',w=440)
    with al(ez(l)): box(76,282,1110,120,None,INK,6,14)
    label(720,845,'same order',o,INK,46,'l',w=450)
    if G_()>b[1]-.1:
        w=cue(1,'Each time'); label(1540,262,'winner found?',cue(1,'They checked'),INK,46,w=580)
        for i,n in enumerate(('Mixtral 8×22B','Qwen3 235B','GPT-OSS 120B')):
            y=300+i*165; bx(1260,y,430,125,n,'gray',42,None,cue(1,'three models')+i*.4); q=w+.2+i*.6
            path([(1730,y+66),(1758,y+96),(1815,y+30)],q,TX['green'],12,False)
        z=cue(1,"There's a limit"); pulse([(1770,310),(1770,760)],z,z+2,TX['green'],14)
    note('The bars A to D are a made-up example. The three models on the right are from Table 10.')
def s13(b):
    T_=[('only AMD cards','yellow',.2),('no traffic jams','orange',cue(0,'traffic jams')),('shorter numbers','pink',cue(1,'shorter numbers'))]
    for i,(n,c,t) in enumerate(T_):
        x=90+i*600
        with al(ez(t)): box(x,215,540,600,NEU,P[c][1],3,16)
        label(x+270,285,n,t,c,46,w=500)
    a=cue(0,'on AMD'); chip(255,400,210,210,a-.4,a+1.2,'yellow',6); label(360,725,'tested',a+.4,'green',42)
    j=T_[1][2]
    for k in (0,1):
        with al(ez(j+.2)): box(735+k*290,430,150,190,P['gray'][0],P['gray'][1],4,12); [box(757+k*290,455+q*50,106,34,BL,None,0,5) for q in range(3)]
    line([(890,525),(1020,525)],MUT,8,ez(j+.3))
    for k in range(5): 
        q=ez(j+.5+k*.35,.6)
        if q>0: dot(lerp(890,1008-k*25,q),525,13,RD)
    label(960,725,'not calculated',cue(0,"aren't part"),'red',42,w=500)
    if G_()>b[1]-.1:
        for r,(n,c,y) in enumerate(((16,'gray',380),(8,'pink',540))):
            t=T_[2][2]+.3+r*.5; label(1340,y,('published','found')[r],t,c,38,'l')
            for k in range(n):
                with al(ez(t+.1+k*.03)): box(1340+k*28,y+20,22,62,P[c][1],None,0,4)
        k=cue(1,'So you still'); label(1560,725,'check the learning',k,'red',42,w=500); z=cue(1,'faster'); pulse([(1340,680),(1780,680)],z,z+1.4,TX['pink'],14)
        pulse([(1340,680),(1780,680)],k+.4,k+3,TX['red'],14)
def short(items):
    n=len(items); h=min(150,620/n-22)
    for i,(s,c,t) in enumerate(items): bx(230,240+i*(h+22),1460,h,s,c,50,None,t)
def s14(b): short([('measure a small piece','green',.2),('calculate the rest','yellow',cue(0,'calculate')),('let a search compare the setups','pink',cue(0,'let a search')),('then start the whole cluster','blue',cue(0,'Then start'))])
