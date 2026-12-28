from more import *
import kit
# paper's Figure 1: blue = the curve, green star = best for the cluster, red star = best on paper
CH=['1 Two steps','3 Sparsity','6 On paper','6 On cards','7 MOSAIC','7.2 Speed','7 Results','Notes']
kit.SEC={0:'#DDE1E8',1:BL,2:TX['red'],3:TX['green'],4:TX['purple'],5:TX['yellow'],6:TX['orange'],7:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','A formula picks the model'),'s02':(1,'Section 3','How much of the model rests'),'s03':(2,'Section 6.1','On paper: always more'),'s04':(3,'Section 6.2','On real cards: slower'),'s05':(3,'Section 6.2','What the cluster can deliver'),'s06':(3,'Section 6.2','The best is in the middle'),'s07':(4,'Section 7','How MOSAIC works'),'s08':(5,'Section 7.2','Are the speeds right?'),'s09':(6,'Section 7.3','The busiest model loses'),'s10':(6,'Section 7.5','Four real runs'),'s11':(6,'Section 7.5','Two ways to count'),'s12':(7,'Section 9','What is still open'),'s13':(7,'In short','What to remember')}
FIG={'s03':'Figure 8','s04':'Figure 8','s05':'From Section 2.1, Table 5','s06':'Section 1, Figure 1b','s07':'Section 2, drawn from Figure 2','s09':'Figure 10','s10':'Table 5','s11':'Figure 12'}
kit.FIGPRE=''
G_=lambda:kit.G.T
def star(x,y,r,c,t):
    a=ez(t,.5)
    if a>.01:
        r*=a; poly([(x+(r if i%2==0 else r*.45)*math.sin(i*math.pi/5),y-(r if i%2==0 else r*.45)*math.cos(i*math.pi/5)) for i in range(10)],c,INK,2)
def frame(x0,x1,y0,y1,t,yl,xl):
    with al(ez(t)): line([(x0,y1),(x0,y0),(x1,y0)],MUT,4); text(x0-110,y1-45,yl,40,INK,1); text((x0+x1)/2,y0+108,xl,40,MUT,1,an='c')
def s00(b): title_slide(b[0],['Compute-Optimal Is Not','Cluster-Optimal'],['Systems-Aware Scaling for','Sparse Mixture-of-Experts'],'Soumajyoti Sarkar, Yuxin Tang, Sheng Zha','Amazon AGI Foundations · August 2026',[('Paper','arxiv.org/abs/2608.10605'),('Code','github.com/dmlc/ScalePlan')])
def s01(b):
    f=cue(0,'a formula'); r=cue(0,'many small'); R=random.Random(3)
    for i in range(18):
        with al(ez(.2+i*.12)): box(110+(i%6)*75,300+(i//6)*85,55,65,P['blue'][1],None,0,8)
    label(325,620,'small training runs',r,'blue',42)
    arrow((580,420),(690,420),f-.3,INK,7); bx(710,325,440,190,'formula','yellow',54,'scaling law',f)
    for k in range(3): pulse([(580,420),(690,420)],r+k*1.1-1.5,r+k*1.1-.6,BL,15)
    if G_()>b[1]-.1:
        c=cue(1,'how much calc'); m=cue(1,'For each model'); label(930,620,'amount of calculation',c,INK,42,w=560); arrow((930,575),(930,527),c+.2,INK,6)
        arrow((1165,420),(1270,420),m-.2,INK,7); label(1570,262,'mistakes left',cue(1,'how many mis'),INK,44)
        for i,w in enumerate((430,330,380,230)):
            t=m+.3+i*.5; best=ez(cue(2,'the best model')) if i==3 and G_()>b[2]-.1 else 0
            with al(ez(t)): box(1300,295+i*88,w*ez(t,.7),62,mix(GRB,GN,best),None,0,8)
    if G_()>b[2]-.1:
        p=cue(2,'the best model'); l=cue(2,'and only later'); star(1580,590,34,GN,p)
        bx(330,720,480,120,'pick the model','green',46,None,p+.3); arrow((825,780),(1095,780),l-.3,INK,7); bx(1110,720,480,120,'make it fast','gray',46,None,l)
        z=cue(2,'So which'); pulse([(330,870),(1590,870)],z,z+2.4,TX['green'],14)
    note('Mistakes here means the loss: how badly a model guesses the next piece of a word.')
ON=(5,18,42,51)
def s02(b):
    q=cue(0,'Each question'); re=cue(0,'the others')
    n=16 if G_()<b[1] else 64; h=cue(1,'Now hire'); st=cue(1,'still goes')
    m=G_()>=b[2]-.1; mx=cue(2,'Some models')
    act=(5,10)
    for i in range(64):
        t=.1+i*.04 if i<16 else h+(i-16)*.035
        if i>=16 and G_()<h: continue
        cx=700+(i%16)*70 if i>=0 else 0; X=640+(i%16)*76; Y=330+(i//16)*135
        lit=i in act and G_()>q+.9
        c='blue' if lit else 'gray'; a=1 if lit or G_()<re else 1-.45*ez(re)
        z=ez(mx+.01*i,.5) if m else 0
        with al(a*(1-z)): person(X,Y,20,t,c)
        if z>0:
            with al(a*z): box(X-24,Y-34,48,80,P[c][1],None,0,8)
    bx(90,300,330,120,'question','yellow',44,None,q-.3) if not m else bx(90,300,330,120,'word','yellow',44,None,b[2]-1)
    Q0=[(430,360),(560,360),(560,255)]
    for i in act:
        X=640+i*76; path([(425,360),(530,360),(530,255),(X,255),(X,288)],q+.3,YL,5)
        for z in range(3): 
            tt=(st if G_()>b[1] else q+1.2)+z*1.5; pulse([(425,360),(530,360),(530,255),(X,255),(X,288)],tt,tt+1.3,YL,14)
    with al(ez(re)): text(90,500,'2 work',46,TX['blue'],1)
    r=ez(h+.6); 
    with al(ez(re+.4)): text(90,575,'14 rest' if G_()<h+1 else '62 rest',46,MUT,1)
    if G_()>b[1]-.1 and not m: label(90,850,'the same work, more knowledge',cue(1,'But there'),'green',46,'l')
    if m:
        label(90,850,'mixture of experts',cue(2,"It's called"),'blue',46,'l'); s=cue(2,'the share')
        with al(ez(s)): box(760,808,1000,62,P['gray'][0],GRB,3,8); box(760,808,1000*62/64*ez(s,1.2),62,GRB,None,0,8); text(1245,853,'sparsity: 97% rests',42,INK,1,an='c')
        z=cue(2,'How much'); pulse([(760,893),(1760,893)],z,z+2.4,TX['blue'],13)
SS=['65%','81%','90%','95%']; T8=[1,1.11,1.33,1.70]; L8=[1.619,1.592,1.568,1.548]
def s03(b):
    x0,x1,y0,y1=200,1200,730,300; frame(x0,x1,y0,y1,.1,'predicted mistakes','sparsity'); Q=[(x0+140+i*250,y0-60-(v-1.548)/.071*300) for i,v in enumerate(L8)]
    m=cue(0,'The more')
    for i,p in enumerate(Q):
        label(p[0],y0+50,SS[i],.6+i*.4,INK,38)
        t=m+i*.8
        if i: line([Q[i-1],p],BL,8,ez(t-.3,.5))
        with al(ez(t)): dot(p[0],p[1],15,BL)
    for i in range(4):
        with al(ez(.5+i*.4)): box(1310+i*130,330,100,100,P['yellow'][1],None,0,8)
    label(1555,500,'the same calculation',cue(0,'the same amount'),'yellow',42,w=560)
    z=cue(0,'the fewer'); pulse(Q,z,z+2.6,INK,14)
    if G_()>b[1]-.1:
        w=cue(1,'the sparsest'); star(Q[3][0],Q[3][1],42,RD,w); label(1555,640,'best on paper',w+.3,'red',48,w=560); e=cue(1,'right at the edge')
        line([(1200,300),(1200,730)],RD,5,ez(e),False,[14,11]); label(1555,710,'the edge of the tests',e+.3,MUT,40,w=560)
        z=cue(1,"But real"); pulse([(1200,300),(1200,730)],z,z+1.6,TX['red'],14)
    note('Redrawn from Figure 8. The mistakes are read off the chart.')
def s04(b):
    if G_()<b[2]-.05:
        w=cue(0,'Each question'); d=cue(1,"It's the same"); m=ez(d,.6) if G_()>b[1]-.1 else 0
        for r in range(4):
            x=90+r*450
            with al(ez(.1+r*.35)): box(x,290,390,400,NEU,mix(GRB,BL,m),4,16)
            for i in range(6):
                X=x+85+(i%3)*110; Y=400+(i//3)*160; on=(r,i) in ((0,1),(3,4))
                with al(1-m): person(X,Y,26,.2+r*.35+i*.04,'gray')
                if m:
                    with al(m): box(X-32,Y-45,64,100,P['blue' if on else 'gray'][1],None,0,8)
            if m: label(x+195,755,f'card {r+1}',d+.3+r*.2,INK,40)
            else: label(x+195,755,f'room {r+1}',.5+r*.35,INK,40)
        for k in range(8):
            t=(w if G_()<b[1]-.1 else cue(1,'and words'))+k*.9-(0 if G_()<b[1]-.1 else 2)
            pulse([(285,265),(285,230),(1635,230),(1635,265)][::1 if k%2 else -1],t,t+1.2,YL,19)
        path([(285,280),(285,230),(1635,230),(1635,280)],w-.2,YL,5)
        label(960,860,'travel and waiting',cue(0,'people wait'),'yellow',48)
        note('A simple example. In a real model, many words travel at once.')
    else:
        x0,y0=200,730; frame(x0,1300,y0,300,b[2]+.1,'time for the same calculation','sparsity'); s=b[2]+.3; f=cue(2,'far more')
        for i,v in enumerate(T8):
            t=s+i*.45; h=360*v/1.7*ez(t,.6); x=x0+60+i*265
            with al(ez(t)): box(x,y0-h,190,h,RD if i==3 else GRB,None,0,6); text(x+95,y0+50,SS[i],38,INK,1,an='c')
            label(x+95,y0-360*v/1.7-20,('1×','1.1×','1.3×','1.7×')[i],t+.4,'red' if i==3 else INK,42)
        p=cue(2,'But you pay'); watch(1590,460,p,p+3.5,90,'yellow'); label(1590,640,'you pay for time',p+.3,'yellow',46,w=500)
        note('Predicted by the authors’ tool for 512 cards.')
def watch(x,y,t,t1,r=60,c='yellow'):
    with al(ez(t,.3)):
        box(x-10,y-r-24,20,26,P[c][1],None,0,4); dot(x,y,r,P[c][1]); dot(x,y,r-9,BG); a=-math.pi/2+2*math.pi*.8*lin(t,max(.2,t1-t)); line([(x,y),(x+(r-20)*math.cos(a),y+(r-20)*math.sin(a))],P[c][1],7)
def s05(b):
    a,d,m=cue(0,'All cards'),cue(0,'for all your'),cue(0,"that's the max")
    for i in range(16):
        with al(ez(.2+i*.05)): box(90+(i%8)*62,225+(i//8)*62,50,50,BL,None,0,7)
    label(620,300,'full speed',a,'blue',46,'l')
    label(990,300,'×',d-.1,INK,60)
    for i in range(5):
        with al(ez(d+i*.12)): box(1080+i*100,235,84,100,P['purple'][0],P['purple'][1],3,8); text(1122+i*100,300,str(i+1),42,INK,1,an='c')
    label(1600,300,'days',d+.6,'purple',46,'l')
    L=[('sparser','97% rests',14.0,'red'),('less sparse','89% rests',23.3,'green')]
    with al(ez(m)): box(90,400,1740,100,P['gray'][0],GRB,3,8)
    if G_()<b[2]-.05: label(960,465,'the maximum',m+.2,INK,46)
    if G_()>b[1]-.1:
        w,s,u=cue(1,'also wait'),cue(1,'send mess'),cue(1,'Only a part')
        for i in range(3): pulse([(110,520),(1810,520)],w+i*1.3,w+1.2+i*1.3,YL,15)
        if G_()<b[2]-.05:
            with al(ez(u)): box(90,400,330*ez(u,.7),100,GN,None,0,8); 
            label(90,575,'useful calculation',u+.3,'green',46,'l'); label(1830,575,'waiting and messages',w,'yellow',46,'r')
        else:
            t=[b[2]+.1,cue(2,'The sparser')]
            for j,(n,sub,v,c) in enumerate(L[::-1]):
                y=400+j*230; tt=b[2]+.1 if j==0 else t[1]-.4
                with al(ez(tt)): box(90,y,1740,100,P['gray'][0],GRB,3,8); box(90,y,1740*v/100*ez(tt+.3,.8),100,P[c][1],None,0,8)
                label(90,y+165,n,tt+.2,c,46,'l',w=420); label(530,y+165,sub,tt+.5,MUT,40,'l'); label(120+1740*v/100,y+66,('23% useful','14% useful')[j],tt+.7,INK,44,'l')
            z=cue(2,"So a different"); pulse([(90,870),(1830,870)],z,z+2.4,TX['green'],14)
    if G_()>b[2]-.1: note('Predicted for two of the paper’s models on the same 64 cards.')
F1=[(.803,1.6258),(.897,1.6138),(.947,1.6153),(.978,1.6547),(.989,1.645)]
def s06(b):
    x0,x1,y0,y1=200,1200,760,300; frame(x0,x1,y0,y1,.1,'predicted mistakes','sparsity')
    Q=[(x0+(s-.79)/.205*(x1-x0),y0-40-(v-1.6138)/.041*(y0-y1-60)) for s,v in F1]
    for i,s in enumerate((.8,.85,.9,.95)): label(x0+(s-.79)/.205*(x1-x0),y0+50,f'{s*100:.0f}%',.4+i*.2,INK,38)
    for i in range(32):
        with al(ez(.4+i*.03)): box(1310+(i%8)*66,240+(i//8)*56,52,42,BL,None,0,6)
    label(1570,515,'32 cards, 5 days',cue(0,'a small cluster'),'blue',44)
    t=[cue(0,'At first'),cue(0,'At first')+1,cue(1,'But then'),cue(1,'But then')+.6,cue(1,'But then')+1.4]
    for i,p in enumerate(Q):
        if G_()>t[i]-.4:
            if i: line([Q[i-1],p],BL,8,ez(t[i]-.3,.5))
            with al(ez(t[i])): dot(p[0],p[1],15,BL)
    z=cue(1,'The cards get'); label(1570,620,'too little',z,'red',44); label(1570,675,'calculation done',z,'red',44); pulse([Q[2],Q[3]],z,z+1.6,INK,14)
    if G_()>b[2]-.1:
        m=cue(2,'in the middle'); star(Q[1][0],Q[1][1],44,GN,m-.3); label(Q[1][0]+30,Q[1][1]-125,'best for the cluster',m,'green',44,w=460); star(Q[4][0],Q[4][1],36,RD,cue(2,'not at')); label(1570,815,'red: best on paper',cue(2,'not at')+.2,'red',42)
        q=cue(2,'How do'); pulse(Q,q,q+2.4,INK,14)
    note('Read off Figure 1b. It has five models. The paper does not explain the small drop at the end.')
MD=[(.30,.62,24),(.55,.48,48),(.8,.80,8),(.45,.25,96),(.2,.55,120)]
def s07(b):
    c,d=cue(0,'which cards'),cue(0,'how many days')
    with al(ez(.1)): box(90,230,360,560,NEU,BL,4,18); text(270,300,'your cluster',46,TX['blue'],1,an='c')
    for i in range(12):
        with al(ez(.4+i*.15)): box(142+(i%4)*68,345+(i//4)*68,54,54,BL,None,0,7)
    label(270,605,'cards',c+.3,INK,42)
    for i in range(5):
        with al(ez(d+i*.1)): box(130+i*58,650,48,52,P['purple'][1],None,0,6)
    label(270,755,'days',d+.3,'purple',42)
    if G_()>b[1]-.1:
        l,f=cue(1,'a long list'),cue(1,'it finds'); arrow((462,510),(530,510),l-.4,INK,7)
        label(690,262,'models',l,INK,44); label(1150,262,'speed',f,'yellow',44)
        for i,(s,m,e) in enumerate(MD):
            y=300+i*104
            for k in range(8):
                with al(ez(l+i*.3)): box(560+k*34,y,26,74,P['blue' if k<(4,3,5,2,1)[i] else 'gray'][1],None,0,5)
            t=f+.2+i*.55
            with al(ez(t)): box(940,y,400*s*ez(t,.5),74,YL,None,0,8)
        if G_()>b[2]-.1:
            g,w=cue(2,'Then the form'),cue(2,'The fewest'); v=cue(2,'how much training'); label(1600,262,'mistakes',g,INK,44)
            for k in range(3): pulse([(1150,850),(1600,850)],v+k*1.1,v+1+k*1.1,YL,15)
            for i,(s,m,e) in enumerate(MD):
                y=300+i*104; t=g+.3+i*.35; q=ez(w) if i==3 else 0
                with al(ez(t)): box(1420,y,400*m*ez(t,.5),74,mix(GRB,GN,q),None,0,8)
            with al(ez(w)*(1-ez(cue(3,'the predicted')) if G_()>b[3]-.1 else ez(w))): box(545,600,1290,98,None,GN,5,12)
            star(1600,649,30,GN,w+.3)
        if G_()>b[3]-.1:
            z=cue(3,'the predicted'); 
            with al(ez(z)): box(925,215,460,610,None,YL,6,14)
            pulse([(925,215),(1385,215),(1385,825),(925,825),(925,215)],z+.3,z+3.2,INK,14)
    note('The models and bars are made-up examples.')
def s08(b):
    M=[('small','0.7 billion',9.6,4),('medium','5.4 billion',9.0,5),('large','18 billion',13.2,5)]; t0=cue(0,'for three'); o=cue(0,'On average'); label(560,262,'how far off, on average',.2,'yellow',44,'l')
    x=lambda v:560+v/15*560
    for i,(n,s,e,k) in enumerate(M):
        y=320+i*170; label(90,y+50,n,.3+i*.5,INK,46,'l'); label(90,y+100,s,.6+i*.5,MUT,38,'l',w=400)
        with al(ez(o+i*.5)): box(560,y,560*e/15*ez(o+i*.5,.7),100,YL,None,0,8); text(582,y+66,f'{e:.1f}%'.replace('9.6','9.6'),44,BG,1)
        if G_()>b[1]-.1:
            f=cue(1,'The predictions found')
            for j in range(5):
                with al(ez(cue(1,'the five')+i*.3+j*.08)): box(1290+j*108,y,88,100,None,GRB,4,10)
                if j<k: 
                    with al(ez(f+i*.4+j*.12)): box(1290+j*108,y,88,100,P['green'][1],None,0,10)
                    path([(1312+j*108,y+52),(1328+j*108,y+70),(1358+j*108,y+32)],f+.1+i*.4+j*.12,BG,8,False)
    with al(ez(cue(0,'less than fif'))): line([(1120,300),(1120,780)],TX['red'],5,1,False,[14,11]); text(1120,835,'15%',42,TX['red'],1,an='c')
    z=cue(0,'less than fif'); pulse([(1120,300),(1120,780)],z,z+1.6,INK,13)
    if G_()>b[1]-.1:
        label(1550,262,'the five fastest',cue(1,'the five'),'green',44); q=cue(1,'So what'); pulse([(1290,810),(1820,810)],q,q+2.2,TX['green'],14)
    note('Sizes: learned numbers that work on each word. Runs on up to 512 cards.')
def grid(x,y,n,on,cols,t,c):
    for i in range(n):
        with al(ez(t+i*.01,.3)): box(x+(i%cols)*32,y+(i//cols)*44,24,36,P[c if i in on else 'gray'][1],None,0,5)
def s09(b):
    L=[('gets the most done',1.94,'yellow',32,(9,),cue(0,'This model')),('picked by MOSAIC',1.23,'green',96,(20,61),cue(1,'But MOSAIC')if G_()>b[1]-.3 else 1e9)]
    label(90,255,'256 cards, 20 days',.1,'blue',46,'l'); m=cue(0,'the most')
    for i in range(32):
        with al(ez(.3+i*.09)): box(560+i*18,218,13,42,BL,None,0,3)
    for i,(n,v,c,E,on,t) in enumerate(L):
        y=330+i*265
        label(90,y+20,n,t,c,46,'l'); grid(90,y+50,E,[],32 if i==1 else 32,t+.2,c); 
        tt=m if i==0 else cue(1,'It does')
        with al(ez(t+.3)): text(90,y+(130 if i==0 else 215),f'{E} experts in a layer',38,MUT,1)
        with al(ez(tt)): box(1200,y+20,560*v/1.94*ez(tt,.9),85,P[c][1],None,0,8)
        if G_()>b[1]-.1: 
            f=cue(1,'and still'); label(1200,y+165,('more mistakes','fewer mistakes')[i],f+(.6 if i==0 else 0),('red','green')[i],46,'l')
    label(1200,300,'calculation done',m-.4,INK,42,'l')
    if G_()>b[1]-.1: star(1660,735,34,GN,cue(1,'and still')+.3); d=cue(1,'about a third'); label(1240+355,660,'−36%',d,'green',44,'l') if G_()<b[2]+99 else None
    if G_()>b[2]-.1: z=cue(2,"Real training"); w=cue(2,'So counting'); pulse([(1200,370),(1760,370)],w,w+2.2,TX['red'],14); pulse([(1200,637),(1555,637)],z,z+2,INK,14)
    note('Predicted results. Drawn from Figure 10 and Table 4. Each blue bar is a server with 8 cards.')
def s10(b):
    M=[('4','gray',1.0,1.0),('3','gray',.94,.91),('1','blue',.60,.84),('2','green',.50,.69)]
    if G_()<b[1]-.05:
        f=cue(0,'four models'); r=cue(0,'and really')
        with al(ez(.1)): box(78,238,1764,226,None,BL,5,14)
        for s in range(8):
            with al(ez(.2+s*.1)): box(90+s*220,250,200,202,NEU,GRB,3,12); [box(108+s*220+(k%4)*42,275+(k//4)*80,34,60,BL,None,0,5) for k in range(8)]
        for i in range(4): bx(90+i*440,600,420,130,f'model {i+1}',('blue','green','gray','gray')[i],48,None,f+i*.25)
        for i in range(4):
            arrow((300+i*440,590),(300+i*440,485),r+i*.2,INK,6)
            for k in range(2): pulse([(300+i*440,590),(300+i*440,485)],r+.6+i*.2+k*1.3,r+1.6+i*.2+k*1.3,INK,14)
        note('Eight servers with eight cards each.')
    else:
        p=cue(1,'predicted'); g=cue(1,'The real gaps'); label(400,262,'predicted speed',b[1]+.1,'yellow',44,'l'); label(1150,262,'real speed',p-1.2,'orange',44,'l')
        for i,(n,c,a,r) in enumerate(M):
            y=300+i*140; label(90,y+68,'model '+n,b[1]+.1+i*.15,c if c!='gray' else INK,46,'l')
            with al(ez(b[1]+.3+i*.25)): box(400,y,640*a*ez(b[1]+.3+i*.25,.6),100,YL,None,0,8)
            with al(ez(p-1+i*.25)): box(1150,y,640*r*ez(p-1+i*.25,.6),100,OR,None,0,8)
        with al(ez(p)): text(400,890,'the same order',46,TX['green'],1)
        for i in (0,1): pulse([(1150+640*.02,300),(1150+640*.02,840)],g+i*1.3,g+1.2+i*1.3,INK,13)
        z=cue(1,'But which'); pulse([(400,855),(1790,855)],z,z+2.2,TX['green'],13)
        note('Each side is measured against its own fastest model.')
C1L=[(28,198),(44,228.5),(59,249),(73,263),(88,274),(105,286),(121,295),(133,301),(149,307),(164,316),(179,321),(191,325),(206,328),(218,330),(230,332),(242,335.5),(254,340.5),(266,343.5),(302,353.5),(314,355.5),(329,357),(349,357),(363,359),(381,361)]
C2L=[(24,255),(45,274),(66,287),(87,299),(110,308),(125,311),(139,315),(158,319),(177,327),(189,331),(207,336),(219,337),(231,336.5),(243,341),(256,346),(272,347),(285,348),(297,349.5),(309,351.5),(321,352.5),(333,352),(345,355.5),(357,353),(367,357)]
C1R=[(71,212),(85,235),(97,250),(111,265),(125,274.5),(142,286),(161,297),(176,304),(188,308),(221,323),(250,328),(263,331),(276,335.5),(291,340.5),(312,348),(334,351.5),(346,354.5),(358,353.5),(370,356.5),(382,355),(394,357.5),(417,360.5)]
C2R=[(81,255),(102,274),(133,293),(148,300),(177,310),(189,313),(202,316),(214,319),(226,324),(238,327.5),(255,335),(267,336),(279,337),(291,338.5),(303,342.5),(316,346),(328,348),(356,349),(368,352),(380,351.5),(392,353.5),(404,354.5),(423,357)]
def part(Q,q):
    n=(len(Q)-1)*q; k=int(n); L=Q[:k+1]
    if k<len(Q)-1: f=n-k; L=L+[(lerp(Q[k][0],Q[k+1][0],f),lerp(Q[k][1],Q[k+1][1],f))]
    return L
def s11(b):
    for j,(A,B,t,xl,off,cr) in enumerate(((C1L,C2L,cue(0,'First, count'),'calculation',24,290),(C1R,C2R,cue(1,'Now count') if G_()>b[1]-.3 else 1e9,'time on the cards',71,226))):
        x0=130+j*890; y0,y1=740,290; m=lambda p:(x0+20+(p[0]-off)/360*760,y1+10+(p[1]-190)/175*(y0-y1-30))
        if G_()<t-.4 and j: continue
        with al(ez(.1 if j==0 else t-.3)): line([(x0,y1),(x0,y0),(x0+800,y0)],MUT,4)
        label(x0+400,y0+65,xl,t,INK,46); label(x0-40,250,'mistakes',.3 if j==0 else t,INK,40,'l')
        a=lin(t+.5,3.4)
        if a>0: line(part([m(p) for p in B],a),P['green'][1],8); line(part([m(p) for p in A],a),BL,8)
        X=m((cr,0))[0]; e=cue(0,'Green is ahead') if j==0 else cue(1,'so blue')
        line([(X,y1+60),(X,y0)],INK,5,ez(max(e,t+3.6) if j==0 else max(e,t+3)),False,[13,10]); label(X,y1+40,'blue catches up',max(e,t+3.6 if j==0 else t+3)+.2,'blue',40,w=420)
        z=e+.4; pulse([m(p) for p in B],z,z+2,INK,12)
    label(270,880,'model 1',.4,'blue',44); label(560,880,'model 2',.9,'green',44)
    if G_()>b[2]-.1:
        d=cue(2,'depends'); label(1830,880,'it depends on what you count',d,'orange',44,'r'); g=cue(2,'The gap'); 
        for i in range(2): pulse([(270+i*890,700),(930+i*890,700)],d+.3,d+2.3,OR,14)
        z=cue(2,"And there"); pulse([(940,900),(1830,900)],z,z+1.8,TX['orange'],13)
    note('Traced from Figure 12. Both scales go up in multiples.')
def s12(b):
    s,l=cue(0,'The formula'),cue(0,'so for large'); label(90,262,'early validation',cue(0,'an early'),'yellow',46,'l')
    line([(90,480),(1830,480)],MUT,4,ez(.2))
    for i in range(14):
        with al(ez(.4+i*.15)): dot(130+i*22,480-18*(i%2),13,BL)
    label(90,570,'small runs',s+.3,'blue',44,'l')
    for k in range(2): pulse([(440,480),(1640,480)],s+1+k*1.8,s+2.7+k*1.8,TX['yellow'],14)
    arrow((450,480),(1560,480),l,YL,8)
    with al(ez(l+.3)): dot(1680,480,62,P['yellow'][1]); text(1830,600,'over 100 times more',44,TX['yellow'],1,an='r')
    label(1000,440,'an estimate',cue(0,'an estimate'),'yellow',44)
    if G_()>b[1]-.1:
        c=cue(1,'changes'); 
        for j,(n,x) in enumerate(((8,90),(24,1000))):
            t=c+j*.8
            for i in range(n):
                with al(ez(t+i*.02)): box(x+(i%8)*46,700+(i//8)*46,36,36,BL,None,0,5)
            arrow((x+385,765),(x+465,765),t+.4,INK,6); star(x+530,765,36,GN,t+.6); label(x+585,782,('one model','another one')[j],t+.7,'green',42,'l',w=330)
        m=cue(1,'the method'); 
        for i in range(2): pulse([(475+i*910,765),(555+i*910,765)],m+i*.7,m+1+i*.7,INK,14)
        pulse([(90,870),(1830,870)],m+.4,m+3,TX['green'],13)
    note('Compared with the calculation spent in the largest small run.')
def short(items):
    n=len(items); h=min(150,620/n-22)
    for i,(s,c,t) in enumerate(items): bx(230,240+i*(h+22),1460,h,s,c,50,None,t)
def s13(b): short([('predict the speed','yellow',.2),('predict the mistakes','blue',cue(0,'predict the mis')),('choose with both','purple',cue(0,'and choose')),('the best model finishes in time','green',cue(0,'The best one'))])
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s01': [(110, 650, 1620, 0, 1, 6.9)], 's05': [(90, 605, 1740, 0, 1, 5.6)], 's09': [(90, 840, 1670, 0, 2, 3.1)], 's13': [(230, 860, 1460, 0, 0, 6.7)]}
moves(globals(),MOVE)
