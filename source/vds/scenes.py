import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# words = pink, chosen experts and the usual design = blue, shared expert = green, router = yellow, DeepSeekMoE = orange, normal model = gray, trouble = red
kit.FIGPRE=''
color('dim','#1D2129','#4A5160','#77808E')
CH=['1 Problem','3.1 Split','3.2 Share','3.3 Balance','4 Small test','4.4 Why','5 At 16B','6 Chat','7 At 145B','In short']
kit.SEC={0:'#DDE1E8',1:TX['blue'],2:TX['green'],3:TX['yellow'],4:TX['orange'],5:TX['orange'],6:TX['orange'],7:TX['purple'],8:TX['orange'],9:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Are the experts really experts?'),'s02':(0,'Section 2','The usual design'),'s02b':(0,'Section 1','Two problems'),'s03':(1,'Section 3.1','Cut the experts smaller'),'s04':(2,'Section 3.2','Share the common knowledge'),'s05':(2,'Code','The layer, in the released code'),'s06':(3,'Section 3.3','Balance the machines, not the experts'),
's07':(4,'Section 4.2','A small test, 2 billion parameters'),'s08':(4,'Section 4.3','What would it take to catch up?'),'s09':(5,'Section 4.4','Which idea helps?'),'s10':(5,'Section 4.5','Switch off the best experts'),'s11':(5,'Section 4.5','Do more with fewer experts'),'s12':(6,'Section 5.1','Scaling up to 16 billion'),'s13':(6,'Section 5.2','Against a normal 7B model'),
's14':(6,'Section 5.2','Against other open models'),'s15':(7,'Section 6','As a chat model'),'s16':(8,'Section 7','An early look at 145 billion'),'s18':(9,'Section 9','What to remember')}
FIG={'s02':'Paper: Figure 2a','s03':'Paper: Figure 2b','s04':'Paper: Figure 2c','s06':'Paper: Equations 12 to 17','s07':'Paper: Table 1','s08':'Paper: Table 2','s09':'Paper: Figure 3','s10':'Paper: Figure 4','s11':'Paper: Figure 5','s13':'Paper: Table 3','s14':'Paper: Figure 1','s15':'Paper: Table 5','s16':'Paper: Table 6'}
def glow(x,y,w,h,t,c='yellow',n=2,d=1.2):
    "a frame that lights up n times and goes away: look here"
    q=lin(t,n*d); a=math.sin(q*n*math.pi)**2 if 0<q<1 else 0
    if a>0:
        with al(a): box(x,y,w,h,None,TX[c],6,14)
def dude(cx,cy,r,c): dot(cx,cy-r*.75,r,P[c][1]); box(cx-r*1.7,cy+r*.55,r*3.4,r*1.45,P[c][1],None,0,r*.7)
def s00(b): title_slide(b[0],'DeepSeekMoE',['Towards Ultimate Expert Specialization','in Mixture-of-Experts Language Models'],'Damai Dai, Chengqi Deng, Chenggang Zhao, R.X. Xu, Huazuo Gao, et al.','DeepSeek-AI, Peking University, Tsinghua University, Nanjing University · January 2024',[('Paper','arxiv.org/abs/2401.06066'),('Code','github.com/deepseek-ai/DeepSeek-MoE')])
SU=[('math','orange'),('music','purple'),('history','yellow'),('biology','pink')]
def s01(b):
    e,n=cue(0,'Each one has'),cue(0,'So nobody'); a,o,c=cue(1,'add more'),cue(1,'give each'),cue(1,'One class teacher'); k=cue(1,"A language")
    if G_()<b[1]+.3:
        with until(b[1]+.3):
            for i in range(2):
                x=510+i*900
                with al(ez(.1+i*.4)): dude(x,300,46,'blue')
                for j,(s,col) in enumerate(SU):
                    bx(x-330+(j%2)*340,440+(j//2)*130,320,110,s,col,46,None,e-.2+j*.35)
                glow(x-350,425,690,260,n+i*1.3,'red',2); glow(x-350,425,690,260,n+3.4,'red',2)
            label(960,820,'every teacher, every subject',n+.3,'red',52)
    if G_()>b[1]:
        for j,(s,col) in enumerate(SU):
            x=260+j*350; t=b[1]+.2+(0 if j<2 else a-b[1]+(j-2)*.4)
            with al(ez(t)): dude(x,300,46,'blue')
            bx(x-160,440,320,110,s,col,46,None,o+j*.35)
        x=1660
        with al(ez(c)): dude(x,300,46,'green')
        bx(x-165,440,330,110,'basics','green',46,None,c+.4)
        for j in range(6):
            with al(ez(b[1]+.6+j*.1)): dude(360+j*240,760,30,'pink')
            arrow((1660,565),(360+j*240,705),c+1.2+j*.2,TX['green'],4)
        label(960,870,'students',b[1]+.8,'pink',44); [pulse([(1660,565),(360+j*240,705)],k-.4+j*.35,k+.8+j*.35,TX['green'],13) for j in range(6)]
def s02(b):
    r,s,p=cue(0,'a small part'),cue(0,'gives every'),cue(0,'Then it picks'); w,m,o=cue(1,'are weighted'),cue(1,'added together'),cue(1,'The other experts'); SC_=[.2,.35,.15,.8,.1,.3,.2,.25,.1,.4,.7,.2,.3,.15,.25,.1]; ON=(3,10); X=lambda i:90+i*109.3
    with al(ez(.1)): box(850,855,220,72,P['pink'][0],P['pink'][1],4,12); text(960,906,'word',44,INK,1,an='c')
    arrow((960,850),(960,812),r-.3,INK,5); bx(830,722,260,84,'router','yellow',46,None,r)
    for i in range(16):
        on=ez(p+.4+ON.index(i)*.4) if i in ON else 0
        with al(ez(.3+i*.06)*(1-(0 if i in ON else .6*ez(o)))): box(X(i),400,100,120,mix(P['blue'][0],P['blue'][1],.6*on),P['blue'][1],3+2*on,10); text(X(i)+50,475,str(i+1),42,INK,1,an='c') if i in(0,3,10,15) else None
        h=SC_[i]*110*ez(s+i*.07); 
        with al(1 if i in ON else 1-.6*ez(o)): box(X(i)+22,640-h,56,h,P['yellow'][1],None,0,5)
    line([(90,642),(1830,642)],MUT,3,ez(s-.2)); label(300,700,'a score for each',s+.4,'yellow',42); label(175,372,'experts',.8,'blue',42)
    for j,i in enumerate(ON):
        x=X(i)+50; line([(x,392),(x,340)],TX['blue'],5,ez(w)); 
        with al(ez(w+.2)): dot(x,315,28,INK); dot(x,315,24,BG); text(x,332,'×',46,INK,1,an='c')
        line([(x,285),(x,250),(960+(-34 if j==0 else 34),250)],TX['blue'],5,ez(m-.3),True)
        [pulse([(x,392),(x,250),(960,250)],m+.9+k*1.7,m+2.3+k*1.7,TX['blue'],14) for k in range(3)]
        glow(X(i)-8,392,116,256,p+.8+j*.4,'yellow',2)
    with al(ez(m)): dot(960,250,30,INK); dot(960,250,26,BG); text(960,267,'+',50,INK,1,an='c')
    label(1020,215 if 0 else 318,'answer',m+.5,'blue',42,'l'); note('Example scores.')
TP=[('code','purple'),('math','orange'),('law','pink'),('cooking','yellow')]
def s02b(b):
    d,h=cue(0,'So each one'),cue(0,'has to learn'); g,l,z=cue(1,'like grammar'),cue(1,'learn the same'),cue(1,'that wastes'); q=ez(b[1]-.1,.6)
    with al(1-q):
        if q<1:
            for i in range(8):
                with al(ez(.1+i*.12)): box(90+i*219.5,215,204,100,P['blue'][0],P['blue'][1],3,10); dude(192+i*219.5,252,20,'blue')
            [glow(82+i*219.5,207,220,116,cue(0,'are split')+i*.22,'blue',1,1) for i in range(8)]; glow(80,205,1760,120,cue(0,'only a few'),'yellow',1,1.6)
            line([(192,325),(192,390),(400,390),(400,440)],TX['blue'],5,ez(d-.2),True); 
            with al(ez(d)): box(300,450,1320,320,P['blue'][0],P['blue'][1],4,18); text(960,515,'expert 1',46,TX['blue'],1,an='c')
            for i,(n,c) in enumerate(TP): bx(335+i*317,570,300,140,n,c,48,None,d+.7+i*.5)
            glow(290,440,1340,340,h+.6,'red',4); label(960,850,'very different topics in one expert',h,'red',50)
    if q>0:
        with al(q):
            for i in range(3):
                x=90+i*590; box(x,250,560,460,P['blue'][0],P['blue'][1],4,18); text(x+280,320,f'expert {i+1}',46,TX['blue'],1,an='c')
                with al(ez(b[1]+.4+i*.2)): bx(x+60,380,440,120,TP[i][0],TP[i][1],48)
                bx(x+60,540,440,120,'grammar','green',48,None,g-.2+i*.5); glow(x+48,528,464,144,z-.3+i*.25,'red',2)
        label(960,810,'the same thing, stored again and again',l,'red',50)
    note('The topics are examples.')
SM=(2,9,17,22,35,41,50,63)
def s03(b):
    c,k,p=cue(0,'cut each'),cue(0,'To keep'),cue(0,'picks eight'); m,f,n=cue(1,'far more'),cue(1,'Before'),cue(1,'Now there'); t=cue(1,'So each word'); q=ez(c+.4,1)
    label(90,250,'16 big experts, pick 2',.2,INK,44,'l')
    for i in range(16):
        on=i in(3,10)
        with al(ez(.2+i*.05)): box(90+i*109.3,280,100,120,mix(P['blue'][0],P['blue'][1],.6) if on else P['dim'][0],P['blue'][1] if on else P['dim'][1],3,8)
    label(90,490,'64 small experts, pick 8',c+1.7,'blue',44,'l')
    for i in range(64):
        on=ez(p+SM.index(i)*.15) if i in SM else 0; x=90+(i//4)*109.3+(i%4)*lerp(25,26.4,q)
        with al(ez(c+.1+(i//4)*.05)): box(x,520,lerp(25,21,q),120,mix(P['dim'][0],P['blue'][1],.6*on),P['blue'][1] if on>.5 else P['dim'][1],3,5)
    for i in range(16): pulse([(140+i*109.3,405),(140+i*109.3,515)],c+.2+i*.06,c+1.2+i*.06,TX['blue'],9)
    label(1830,490,'same total work',k+.3,'green',44,'r');  glow(80,270,1760,140,1.2,'blue',1); glow(80,270,1760,140,k,'green',2); glow(80,510,1760,140,k+1.8,'green',2)
    if G_()<b[1]:
        with until(b[1]-.1):
            with al(ez(.6)):
                for i in range(4): box(960+(i-2)*lerp(76,130,q)+lerp(0,17,q),720,lerp(80,96,q),130,mix(P['blue'][0],P['blue'][1],.35),P['blue'][1],4,8)
            label(664,800,'one expert',.7,'blue',44,'r'); label(1258,800,'four small ones',c+1,'blue',44,'l'); [glow(686,706,548,158,k+1+i*2.4,'blue',1,1.6) for i in range(3)]
    label(560,760,'ways to combine:',m,INK,44,'r'); bx(90,790,470,110,'120','gray',64,None,f); bx(620,790,1210,110,'4,426,165,368','blue',72,None,n); arrow((568,845),(612,845),n-.3,INK,5); [glow(612,782,1226,126,t+i*1.4,'blue',1) for i in range(3)]
def s04(b):
    a,r=cue(0,"it's always"),cue(0,'the router has'); h,o=cue(1,'It can hold'),cue(1,'Then the others'); l,w=cue(2,'picks one'),cue(2,'the total'); X=lambda i:90+i*27.3; ON=(9,17,22,35,41,50,63)
    for i in range(64):
        on=ez(l-.4+ON.index(i)*.12) if i in ON else 0; sh=i==0
        if sh:
            with al(ez(.2)): box(90,400,110,130,mix(P['green'][0],P['green'][1],.6*ez(a)),P['green'][1],5,10)
        elif i>4:
            with al(ez(.2+i*.01)): box(X(i),400,21,130,mix(P['dim'][0],P['blue'][1],.7*on),P['blue'][1] if on>.5 else P['dim'][1],3,5)
    with al(ez(.3)): box(850,830,220,80,P['pink'][0],P['pink'][1],4,12); text(960,885,'word',44,INK,1,an='c')
    line([(842,870),(145,870),(145,540)],TX['green'],7,ez(a,.9),True); label(175,820,'always on',a+.5,'green',46,'l'); [pulse([(842,870),(145,870),(145,540)],a+1.2+i*2.6,a+2.8+i*2.6,TX['green'],15) for i in range(7)]
    arrow((960,824),(960,768),r-.2,INK,5); bx(830,680,260,84,'router','yellow',46,None,r-.2)
    for j,i in enumerate(ON): line([(960,674),(960,620),(X(i)+10,620),(X(i)+10,540)],TX['blue'],4,ez(l-.3+j*.12,.8),True)
    label(90,290,'common',h,'green',46,'l'); label(90,350,'knowledge',h,'green',46,'l'); label(1130,350,'special knowledge',o+.4,'blue',46); glow(215,388,1625,154,o+.8,'blue',2); glow(82,390,126,150,h+.4,'green',2)
    label(1465,730,'before: 8 chosen',l-.4,'gray',44); label(1465,800,'now: 7 chosen + 1 shared',l+.8,INK,44); label(1465,870,'same total work',w,'green',46); note('The small model of the paper.')
CD=[('topk_idx, topk_weight, aux_loss = self.gate(hidden_states)',0,'yellow'),('for i, expert in enumerate(self.experts):',1,'blue'),('    y[flat_topk_idx == i] = expert(hidden_states[flat_topk_idx == i])',1,'blue'),('y = (y.view(*topk_weight.shape, -1) * topk_weight.unsqueeze(-1)).sum(dim=1)',2,'orange'),('y = y + self.shared_experts(identity)',3,'green')]
def s05(b):
    T_=[cue(0,'the gate picks'),cue(0,'Then each expert'),cue(1,'the answers are'),cue(1,'the last line')]; W=['the gate picks the experts','each expert does its own words','weigh the answers, add them up','add the shared experts']; now=max([i for i,t in enumerate(T_) if G_()>=t],default=-1); end=cue(1,'for every word')+1.4
    with al(ez(.1)): box(90,205,1740,690,CODE,GRB,2,14)
    Y=[285,430,486,640,790]
    for i,(s,k,c) in enumerate(CD):
        with al(ez(T_[k]+(i==2)*.6)*(1 if now==k or G_()>end else .55)): text(130,Y[i],s,35,'#F3EFF6',False,True)
        if k==now and G_()<end: 
            with al(ez(T_[k])): box(102,Y[i]-38,8,52,TX[c],None,0,3)
    for k,(w,y,c) in enumerate(zip(W,(340,541,695,845),('yellow','blue','orange','green'))): label(1790,y,w,T_[k]+.8,c,42,'r'); glow(98,(230,375,585,735)[k],1724,(130,190,130,130)[k],T_[k]+1.6,c,2)
    note('From the public DeepSeekMoE 16B model page, used during training. Lines that only reshape the numbers are left out.')
def s06(b):
    p,f,m=cue(0,'a small penalty'),cue(1,'But forcing'),cue(1,'each machine gets'); s,i_=cue(2,'So a second'),cue(2,'Inside a machine'); U=[[9,3,6,2],[5,7,4,4],[8,2,5,5],[3,6,7,4]]; O=[[20,0,0,0],[0]*4,[0]*4,[0]*4]
    q=ez(p+.4,1.4); e=ez(f+.4,1)*(1-ez(m-.3,1))
    for k in range(4):
        x=90+k*440
        with al(ez(.1+k*.15)): box(x,330,420,470,NEU,P['orange'][1] if G_()>s+k*.3 else P['dim'][1],4,16); text(x+210,390,f'machine {k+1}',44,INK,1,an='c')
        for j in range(4):
            v=lerp(lerp(O[k][j]*.5,U[k][j],q),5,e); h=max(6,v*32*ez(.4)); box(x+30+j*92,760-h,80,h,P['blue'][1],None,0,6)
        label(x+210,860,'total 20',s+.8+k*.3,'orange',46)
    t=[b[0],b[1],b[2],1e9]
    if G_()<b[1]: label(960,270,'only one expert is busy' if G_()<p+.4 else 'small penalty: use more experts',.4 if G_()<p+.4 else p+.4,'red' if G_()<p+.4 else 'yellow',50)
    elif G_()<b[2]: label(960,270,'all equal: worse quality' if G_()<m-.3 else 'equal machines matter more',f+.6 if G_()<m-.3 else m,'red' if G_()<m-.3 else 'orange',50)
    else: label(960,270,'stronger penalty: equal work for each machine',s,'orange',50)
    [glow(82+k*440,322,436,486,m+.6+k*.3,'orange',1) for k in range(4)]; [glow(108+k*440,430,384,340,i_+.2+k*.4,'blue',2) for k in range(4)]; glow(82,322,436,486,1.4,'red',2)
    note('A sketch: the bars show how much work each expert gets.')
def rows(R,y0,dy,h,x,W,mx,sz=48,lo=0):
    "one bar per row: name, value, color, time, text behind the bar"
    for n,v,c,t,s,tn in R:
        i=[r[0] for r in R].index(n); y=y0+i*dy; label(x-28,y+h/2+15,n,tn,c,42,'r',x-118); line([(x-4,y-6),(x-4,y+h+6)],MUT,4,ez(tn)); w=W*(v-lo)/(mx-lo); box(x,y,w*ez(t,.9),h,P[c][1],None,0,8); label(x+w+20,y+h/2+16,s,t+.6,c,sz,'l')
def s07(b):
    a,n=cue(0,'small models'),cue(0,'The new design'); t,w=cue(1,'On trivia'),cue(1,'the same amount'); M=[('normal, small',2.060,4.9,'gray'),('one expert, fixed',1.932,6.5,'gray'),('one expert',1.881,8.9,'gray'),('usual design',1.867,10.2,'blue'),('new design',1.808,16.6,'orange')]
    label(500,245,'error (lower is better)',.3,INK,42,'l'); label(1230,245,'trivia, % right',b[1]+.1,INK,42,'l')
    for i,(m,l,q,c) in enumerate(M):
        y=290+i*118; label(470,y+62,m,.2+i*.3,c,42,'r'); t0=(a+i*.5) if i<4 else n; W=500*(l-1.7)/.4; line([(496,y-4),(496,y+96)],MUT,4,ez(.2+i*.3)); box(500,y,W*ez(t0,.8),92,P[c][1],None,0,8); label(500+W+18,y+62,f'{l:.2f}',t0+.5,c,44,'l')
        t1=t+i*.35; line([(1226,y-4),(1226,y+96)],MUT,4,ez(b[1]+.1)); W=440*q/16.6; box(1230,y,W*ez(t1,.8),92,P[c][1],None,0,8); label(1230+W+18,y+62,f'{q:.1f}',t1+.5,c,44,'l')
    glow(80,752,860,112,n+1.4,'orange',2); glow(1218,634,612,112,t+2.6,'blue',1); glow(1218,752,612,112,t+3.2,'orange',2); glow(80,634,1750,112,w,'blue',2); glow(80,752,1750,112,w+1.9,'orange',2); glow(80,752,1750,112,w+.6,'orange',2)
    note('Error bars start at 1.7. From top: Dense, Hash Layer, Switch, GShard, DeepSeekMoE. The last two do the same work.')
def s08(b):
    u,s=cue(0,'one and a half'),cue(0,'the same error'); n,k=cue(1,'uses all'),cue(1,'almost six'); R=[('new design',4.3,1.808,'orange',.6),('usual design, 1.5× larger',5.8,1.808,'blue',u),('normal, same size',24.6,1.806,'gray',n)]
    label(820,250,'error',.3,INK,42); label(980,250,'work',.3,INK,42,'l')
    for i,(m,w,l,c,t) in enumerate(R):
        y=300+i*190
        with al(ez(t-.3)): box(90,y,1740,164,NEU,P[c][1],3,14); text(125,y+97,m,fit(m,560,44,1),TX[c],1)
        label(820,y+98,f'{l:.3f}',(s if i==1 else t+.8 if i==0 else cue(1,'barely')),INK,50); W=620*w/24.6; box(980,y+32,W*ez(t+.9 if i<2 else k-.6,1),100,P[c][1],None,0,8); label(980+W+18,y+98,('1×','1.3×','5.7×')[i],t+1.5 if i<2 else k+.2,c,50,'l')
    glow(735,300,170,164,s+.4,'yellow',2); glow(735,490,170,164,s+.4,'yellow',2); glow(970,690,850,144,k+.8,'red',2); glow(84,294,1752,176,1.8,'orange',2); note('Work: 4.3, 5.8 and 24.6 trillion operations for 2,000 tokens. The normal model is called Dense×16 in the paper.')
def s09(b):
    N=['common sense','hard science','trivia','facts']; V=[[.925,.96,.98,1],[.925,.915,.92,1],[.615,.85,.935,1],[.565,.79,.88,1]]; C=['blue','green','yellow','orange']; T_=[cue(0,'First comes'),cue(0,'Then one expert'),cue(0,'Then the others'),cue(0,'and smaller again')]; L=['usual design','+ shared','+ smaller','+ smallest']
    Y=lambda v:lerp(820,340,v); line([(90,820),(1830,820)],MUT,4,ez(.1)); f=cue(1,'questions about'); 
    for i,n in enumerate(N): label(300+i*440,880,n,.2+i*.3,INK,44)
    for j in range(4):
        x=[90,520,900,1290][j]; 
        with al(ez(T_[j]-.2)): box(x,222,44,44,P[C[j]][1],None,0,8); text(x+60,260,L[j],44,TX[C[j]],1)
        for i in range(4): h=(820-Y(V[i][j]))*ez(T_[j]+i*.12,.8); box(110+i*440+j*97,820-h,88,h,P[C[j]][1],None,0,6)
        glow(x-14,206,(400,350,360,380)[j],78,T_[j]+1.1,C[j],1)
    [glow(96+i*440,326,410,582,f+(i-2)*.5,'yellow',2) for i in(2,3)]; glow(80,206,1760,78,b[1]+.2,'orange',1)
    note('Each score as a share of the best one, read off Figure 3. Four of the six tests: HellaSwag, ARC-challenge, TriviaQA, NaturalQuestions.')
def s10(b):
    s,o=cue(0,'switch off'),cue(0,'If others'); g,h=cue(1,'the error grows'),cue(1,'harder to'); w,j,m=cue(2,'Without the'),cue(2,'the error jumps'),cue(2,'even with'); x0,x1,y0,y1=200,1100,780,270; Y=lambda v:lerp(y0,y1,(v-1)/8.6); A=[1.81,7.47,8.18,8.70,9.05]; B=[1.81,5.60,7.52,7.63,7.72]; X=[x0+60+i*200 for i in range(5)]
    label(90,235,'error (lower is better)',.2,INK,42,'l'); arrow((x0,y0),(x0,y1-10),.1,MUT,4); arrow((x0,y0),(x1+20,y0),.1,MUT,4)
    for v in(2,5,8): label(180,Y(v)+14,str(v),.3+v*.12,'gray',40,'r')
    for x,l in zip(X,('0','1/16','2/16','3/16','4/16')): label(x,835,l,s+X.index(x)*.35,'gray',40)
    label(650,890,'best experts switched off',s,INK,42); curve([(x,Y(v)) for x,v in zip(X,B)],P['blue'][1],o-.6,3,8); label(X[3],Y(6.4),'usual design',o+1.4,'blue',42)
    curve([(x,Y(v)) for x,v in zip(X,A)],P['orange'][1],g-.6,2.4,8); label(X[2]+60,Y(9.4),'new design',g+.8,'orange',42) ; label(X[3]-60,Y(3.6),'harder to replace',h,'orange',46); glow(X[1]-70,Y(8.1),140,190,h+.8,'orange',2);
    if G_()<b[2]:
        with until(b[2]-.1):
            with al(ez(.3)): box(1200,205,630,690,NEU,LINE,3,16); text(1515,275,'experts for one word',44,INK,1,an='c')
            z,c=(o-.6,'blue') if G_()<b[1] else (g-.6,'orange')
            for i in range(16):
                off=ez(z+.6*(i%4)+.3) if i<4 else 0
                with al(ez(.4+i*.04)): box(1240+(i%4)*142,310+(i//4)*142,126,126,mix(mix(P[c][0],P[c][1],.6),P['dim'][0],off),P[c][1] if off<.5 else P['red'][1],3,10)
                if off>.5: x_,y_=1240+(i%4)*142+63,373; line([(x_-28,y_-28),(x_+28,y_+28)],TX['red'],7,1); line([(x_+28,y_-28),(x_-28,y_+28)],TX['red'],7,1)
    with al(ez(b[2])): box(1200,205,630,690,NEU,P['green'][1],4,16); text(1515,275,'the shared expert',44,TX['green'],1,an='c')
    for i,(n,v,c,t) in enumerate((('on',1.808,'green',b[2]+.4),('off',2.414,'red',j-.2))):
        H=v*185; x=1265+i*270; box(x,810-H*ez(t,1),230,H*ez(t,1),P[c][1],None,0,8); label(x+115,810-H-22,f'{v:.2f}',t+.7,c,48); label(x+115,865,n,t,c,44)
    glow(1525,297,250,588,m,'red',2); glow(1255,408,250,477,m+1.1,'green',2); note('Curves: read off Figure 4, against the larger usual design from before. The squares are a sketch.')
def s11(b):
    r,f,m=cue(0,'Normally'),cue(0,'With only four'),cue(0,'already matches'); w=cue(1,"that's with less"); D=[1.956,1.868,1.831,1.814,1.808]; Y=lambda v:lerp(700,290,(v-1.79)/.18); X=[420+i*300 for i in range(5)]
    label(90,235,'error (lower is better)',.2,INK,42,'l'); line([(230,760),(1830,760)],MUT,4,ez(.1)); arrow((230,760),(230,270),.1,MUT,4)
    for v in(1.8,1.85,1.9,1.95): label(210,Y(v)+14,f'{v:.2f}',.2+(v-1.8)*8,'gray',38,'r')
    for i,x in enumerate(X): label(x,820,str(i+3),1.2+i*.35,'blue',48)
    label(1020,885,'experts picked for each word',1.0,'blue',44); line([(230,Y(1.867)),(1830,Y(1.867))],TX['blue'],5,ez(r-.6,1),False,[14,10]); label(1820,Y(1.867)-24,'usual design',r,'blue',44,'r')
    if G_()>r: curve([(X[4]-i*300,Y(D[4-i])) for i in range(5)],P['orange'][1],r+.6,3,8); [dot(X[i],Y(D[i]),14,P['orange'][1]) for i in range(5) if G_()>r+.6+(4-i)*.75]
    label(1500,Y(1.814)+75,'new design',r+1.2,'orange',44); glow(X[1]-60,Y(1.868)-60,120,120,m,'yellow',3); glow(X[4]-45,775,90,64,r+.8,'orange',2); glow(X[1]-45,775,90,64,f+.3,'yellow',2); glow(X[1]-45,775,90,64,w,'green',2,1); label(X[0]-20,Y(1.80)+20 if 0 else 690,'less work',w+.3,'green',46)
    note('Read off Figure 5. Each point is a model of its own, always with one shared expert.')
def s12(b):
    o=cue(0,'But only'); s,p,g=cue(1,'two shared'),cue(1,'the router picks'),cue(1,'The whole model'); S6=(4,13,27,38,46,59)
    label(90,250,'all parameters: 16.4 billion',.2,INK,46,'l'); box(90,275,1740*ez(.4,1.2),100,P['orange'][0],P['orange'][1],4,10); box(90,275,1740*2.8/16.4*ez(o,1),100,P['orange'][1],None,0,10); label(420,342,'2.8 billion for each word',o+.6,'orange',46,'l'); [glow(82,267,314,116,o+1.2,'orange',3)]
    label(90,480,'experts in one layer',.9,INK,46,'l')
    for i in range(2):
        with al(ez(s-.2+i*.3)): box(90+i*66,510,56,130,P['green'][1],None,0,8)
    label(90,700,'2 shared',s+.3,'green',42,'l')
    for i in range(64):
        on=ez(p+.4+S6.index(i)*.2) if i in S6 else 0
        with al(ez(1.1+i*.01)): box(260+i*24.6,510,18,130,mix(P['dim'][0],P['blue'][1],on),P['blue'][1] if on>.5 else P['dim'][1],2,4)
    label(1040,700,'the router picks 6 of 64',p+.6,'blue',42); glow(250,498,1590,154,p+1.8,'blue',2); glow(80,498,142,154,s+.8,'green',2)
    bx(390,760,1140,120,'fits on one 40 GB graphics card','purple',52,None,g); glow(380,750,1160,140,g+1.4,'purple',3); note('28 layers. The first one has no experts.')
def pairs(R,leg,x=640,W=960,mx=80,y0=300,dy=150):
    "two bars per test: gray = normal, orange = new design"
    label(x,250,'score: higher is better',.2,INK,42,'l'); 
    with al(ez(.3)): box(1240,218,40,40,P['gray'][1],None,0,8); text(1296,252,leg[0],40,TX['gray'],1); box(1490,218,40,40,P['orange'][1],None,0,8); text(1546,252,leg[1],40,TX['orange'],1)
    for i,(n,a,v,t) in enumerate(R):
        y=y0+i*dy; label(x-32,y+76,n,.4+i*.25,INK,42,'r',x-122); line([(x-4,y),(x-4,y+130)],MUT,4,ez(.4+i*.25))
        for k,(z,c) in enumerate(((a,'gray'),(v,'orange'))): box(x,y+4+k*64,W*z/mx*ez(t+k*.4,.8),58,P[c][1],None,0,6); label(x+W*z/mx+20,y+48+k*64,f'{z:.1f}',t+.5+k*.4,c,44,'l')
        glow(x-12,y+(62 if v>a else -2),W*max(a,v)/mx+180,70,t+1.4,'green' if v>a else 'red',2)
def s13(b):
    w=cue(0,'about 40%'); a=cue(1,'too few'); q=ez(a-.3,.6)
    pairs([('trivia questions',59.7,64.8,cue(0,'better at trivia')),('code',26.2,26.8,cue(0,'slightly better')),('school math',17.4,18.8,cue(0,'slightly better')+1.3),('multiple-choice exams',48.2,45.0,cue(1,'But on exams'))],('normal','new'))
    glow(1480,205,190,66,w-1,'orange',2); label(1490,560,'40% of the work',w,'orange',46); pulse([(1250,600),(1740,600)],w+1,w+2.6,TX['orange'],14)
    label(1490,655,'attention parameters:',a-.3,'yellow',42); label(1490,708,'0.5 against 2.5 billion',a+.3,'yellow',42); [glow(1225,608,535,122,a+1+i*1.6,'yellow',1) for i in range(3)]
    note('Four of the 19 tests: TriviaQA, HumanEval, GSM8K, MMLU. Normal model: DeepSeek 7B.')
def s14(b):
    r,h=cue(0,'Further right'),cue(0,'Higher means'); f,l,k=cue(1,'far above'),cue(1,'about level'),cue(1,'two and a half'); x0,x1,y0,y1=200,1800,770,260; X=lambda v:lerp(x0,x1,(v-1.8)/5.8); Y=lambda v:lerp(y0,y1,(v-34)/19)
    D=[(2.68,36.2),(2.66,36.8),(2.84,37.1),(2.85,38.6),(3.05,36.1),(3.43,38.3),(6.05,40.1),(6.9,41.5),(6.74,42.3),(7.22,44.2),(6.74,45.6)]
    arrow((x0,y0),(x0,y1-20),.1,MUT,4); arrow((x0,y0),(x1+20,y0),.1,MUT,4); label(230,250,'average score',.3,INK,42,'l')
    for v in range(2,8): label(X(v),825,str(v),.4+v*.05,'gray',42)
    label(1000,885,'billions of parameters at work for each word',r-.2,INK,42)
    for i,(x,y) in enumerate(D):
        with al(ez(.5+i*.15)): dot(X(x),Y(y),15,P['gray'][1])
    label(X(4.1),Y(35.2),'other open models',1.6,'gray',42); [pulse([(x0+20,y0+18),(x1,y0+18)],r+.2+i*1.3,r+1.4+i*1.3,TX['yellow'],13) for i in range(1)]; pulse([(x0-22,y0),(x0-22,y1)],h+.1,h+1.5,TX['yellow'],13)
    line([(X(1.95),Y(35.1)),(X(7.35),Y(45.2))],TX['red'],4,ez(b[1]+.1,1.2),False,[14,10]); label(X(4.7),Y(42.4),'usual trend',b[1]+1,'red',42)
    with al(ez(f-.4)): dot(X(2.8),Y(51),24,P['orange'][1])
    label(X(2.8),Y(51)+75,'new model',f,'orange',46); 
    with al(ez(l)): dot(X(6.74),Y(51),20,P['blue'][1])
    label(X(6.74),Y(51)+72,'LLaMA 2 7B',l+.3,'blue',44); line([(X(2.95),Y(51)),(X(6.6),Y(51))],MUT,4,ez(l+.6,1),False,[8,10]); label(X(4.77),Y(51)-24,'2.5 times as many at work',k,'yellow',42); glow(X(2.8)-37,Y(51)-37,74,74,f+.6,'orange',3)
    [pulse([(X(2.95),Y(51)),(X(6.6),Y(51))],k+1+i*1.6,k+2.5+i*1.6,TX['yellow'],14) for i in range(2)]; note('Open LLM Leaderboard. Positions read off Figure 1.')
def s15(b):
    pairs([('code',39.0,46.2,cue(0,'better at code')),('trivia questions',59.5,63.3,cue(0,'better at code')+1.2),('multiple-choice exams',49.7,47.2,cue(0,'still behind')),('one reading test',41.7,33.8,cue(1,'On one reading'))],('normal','new')); g=cue(0,'but the gap'); glow(628,598,740,140,max(g,cue(0,'still behind')+3.9),'yellow',2); label(1590,655,'smaller gap',g+.2,'yellow',44); [glow(628,748,740,140,cue(1,"it's clearly")+i*1.3,'red',1) for i in range(2)]
    note('Four of the 19 tests: MBPP, TriviaQA, MMLU, DROP. Both learned to chat from the same examples.')
def s16(b):
    n,l=cue(0,'a smaller error'),cue(0,'less than a third'); h,a=cue(1,'half of the'),cue(1,'just ahead'); e,x=cue(2,'early test'),cue(2,'on exams'); R=[('normal, 67 billion',1.905,100,'gray',.5),('new design, 145 billion',1.876,28.5,'orange',.2+cue(0,'145')-.2),('half of the experts',1.888,18.2,'yellow',h-.2)]
    label(870,250,'error',.3,INK,42); label(1020,250,'work',.3,INK,42,'l')
    for i,(m,v,w,c,t) in enumerate(R):
        y=285+i*165
        with al(ez(t-.2)): box(90,y,1740,144,NEU,P[c][1],3,14); text(125,y+87,m,fit(m,610,44,1),TX[c],1)
        label(870,y+88,f'{v:.3f}',(n+.3,n+.3,a)[i],INK,50); W=600*w/100; tw_=(l-.8,l,a+.6)[i]; box(1020,y+26,W*ez(tw_,1),92,P[c][1],None,0,8); label(1020+W+18,y+88,f'{w:g}%',tw_+.6,c,48,'l')
    glow(785,450,170,144,n+1.2,'orange',2); glow(785,615,170,144,a+.8,'yellow',2)
    label(500,850,'early test: partly trained',e,'red',46); label(1390,850,'exams: 39.4 against 45.1',x,'red',46); glow(110,795,780,86,e+.6,'red',2); glow(1040,795,700,86,x+.8,'red',2)
    note('All three learned from 245 billion tokens. Exams: MMLU, the second row against the first.')
def s18(b):
    m,s,w=cue(0,'like teachers'),cue(0,'A shared one'),cue(0,'So the model')
    for j in range(8):
        x=170+j*170; c=('orange','purple','yellow','pink')[j%4]
        with al(ez(.2+j*.2)): dude(x,300,34,'blue')
        box(x-60,400,120*ez(m+j*.1),84,P[c][1],None,0,10)
    with al(ez(s)): dude(1660,300,46,'green')
    bx(1530,400,260,90,'basics','green',46,None,s+.4); label(765,570,'many small experts',.8,'blue',52); label(1660,570,'one shared',s+.6,'green',48)
    [pulse([(110,630),(1420,630)],1.4+i*1.8,3+i*1.8,TX['blue'],14) for i in range(2)]; glow(1500,220,320,290,s+1.2,'green',2)
    bx(260,700,1400,150,'more from the same amount of work','orange',58,None,w); glow(248,688,1424,174,w+1.2,'orange',2)
