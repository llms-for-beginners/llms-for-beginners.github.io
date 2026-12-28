from extra import *
import kit
P={k:v[:2] for k,v in PAIR.items()}; TX={k:v[2] for k,v in PAIR.items()}
BL,GN,PK,GY,OR,RD,YL,PU=(PAIR[k][1] for k in('blue','green','pink','gray','orange','red','yellow','purple'))
OFF=(NEU,LINE)
# the paper's colors: blue = routed expert, green = shared expert, yellow = router. In charts: orange = DeepSeekMoE, blue = GShard
CH=['1 Problem','3.1 Split','3.2 Share','3.3 Balance','4 Small test','4.4 Why','5 At 16B','6 Chat','7 At 145B','Notes']
kit.SEC={0:'#DDE1E8',1:BL,2:TX['green'],3:TX['yellow'],4:TX['orange'],5:TX['orange'],6:TX['orange'],7:TX['purple'],8:TX['orange'],9:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Are the experts really experts?'),'s02':(0,'Section 2','The usual design'),'s03':(1,'Section 3.1','Cut the experts smaller'),'s04':(2,'Section 3.2','Share the common knowledge'),'s05':(2,'Code','The layer, in the released code'),'s06':(3,'Section 3.3','Balance the machines, not the experts'),
's07':(4,'Section 4.2','A small test, 2 billion parameters'),'s08':(4,'Section 4.3','What would it take to catch up?'),'s09':(5,'Section 4.4','Which idea helps?'),'s10':(5,'Section 4.5','Switch off the best experts'),'s11':(5,'Section 4.5','Do more with fewer experts'),'s12':(6,'Section 5.1','Scaling up to 16 billion'),'s13':(6,'Section 5.2','Against a normal 7B model'),
's14':(6,'Section 5.2','Against other open models'),'s15':(7,'Section 6','As a chat model'),'s16':(8,'Section 7','An early look at 145 billion'),'s17':(9,'Notes','What to keep in mind'),'s18':(9,'Section 9','The short version')}
FIG={'s02':'Figure 2a','s03':'Figure 2b','s04':'Figure 2c','s06':'Equations 12 to 17','s07':'Table 1','s08':'Table 2','s09':'Figure 3','s10':'Figure 4','s11':'Figures 5 and 6','s13':'Table 3','s14':'Figure 1','s15':'Table 5','s16':'Table 6'}
def s00(b): title_slide(b[0],'DeepSeekMoE',['Towards Ultimate Expert Specialization','in Mixture-of-Experts Language Models'],'Damai Dai, Chengqi Deng, Chenggang Zhao, R.X. Xu, Huazuo Gao, et al.','DeepSeek-AI, Peking University, Tsinghua University, Nanjing University · January 2024',[('Paper','arxiv.org/abs/2401.06066'),('Code','github.com/deepseek-ai/DeepSeek-MoE')])
TP=[('code','purple'),('math','orange'),('law','pink'),('cooking','yellow')]
def s01(b):
    with al(ez(b[0]+.2)): [bx(90+i*217,210,200,80,f'expert {i+1}',P['blue'],28) for i in range(8)]
    with al(ez(b[1]+.2)):
        box(90,340,840,540,NEU,LINE,2,16); text(130,396,'Problem 1: mixed-up topics',33,INK,1); box(270,440,480,330,P['blue'][0],BL,3,14); text(510,486,'expert 1',28,BL,1,an='c')
        for i,(n,c) in enumerate(TP):
            with al(ez(b[1]+.9+i*.45)): bx(300+(i%2)*215,515+(i//2)*110,205,90,n,P[c],30)
        text(510,830,'too many subjects for one expert',28,MUT,2,an='c')
    with al(ez(b[2]+.2)):
        box(990,340,840,540,NEU,LINE,2,16); text(1030,396,'Problem 2: the same thing, again and again',33,INK,1)
        for i in range(3):
            x=1030+i*258; box(x,440,240,330,P['blue'][0],BL,3,14); text(x+120,486,f'expert {i+1}',28,BL,1,an='c')
            with al(ez(b[2]+1+i*.4)): bx(x+18,515,204,90,'grammar',P['green'],29)
            with al(ez(b[2]+.6)): bx(x+18,625,204,90,TP[i][0],P[TP[i][1]],29)
        with al(ez(b[2]+3)): text(1410,830,'common knowledge stored three times',28,TX['green'],2,an='c')
    note('The topics here are examples.')
def moe(X,W,names,on,shared,k,t,cx=960,ys=470,t2=None):
    "figure 2: input, router, experts, weighted sum"
    H=110; yr=715
    t2=t2 if t2 is not None else t+1.6
    with al(ez(t)):
        bx(cx-130,840,260,64,'input',OFF,28); bx(cx-110,yr,220,74,'Router',P['yellow'],31); ar((cx,840),(cx,yr+80),lw=3)
        for x,n in zip(X,names):
            if n=='…': text(x+W/2,ys+H/2+6,'· · ·',34,INK,1,an='c'); continue
        text(cx+140,yr+46,f'picks {k}',30,TX['yellow'],1)
    for i,(x,n) in enumerate(zip(X,names)):
        if n=='…': continue
        c=P['green'] if i in shared else P['blue']
        with al(ez(t)): bx(x,ys,W,H,n,OFF,30)
        if i in on or i in shared:
            with al(ez(t2)): bx(x,ys,W,H,n,c,30)
    for i in on:
        x=X[i]+W/2
        line([(cx,yr),(cx,yr-40),(x,yr-40),(x,ys+H+6)],BL,3.5,ez(t2-.4,.8),True)
        with al(ez(t2+.8)):
            ln((x,ys),(x,ys-56),lw=3); op(x,ys-78,'×',20); ln((x,ys-100),(x,ys-150),lw=3); ln((x,ys-150),(cx,ys-150),lw=3)
    for i in shared:
        x=X[i]+W/2
        line([(cx-130,872),(x,872),(x,ys+H+6)],GN,4,ez(t2-.4,.8),True)
        with al(ez(t2+.8)): line([(x,ys),(x,ys-150),(cx,ys-150)],GN,4)
    with al(ez(t2+1)): op(cx,ys-150,'+',24); ar((cx,ys-176),(cx,ys-222),lw=3); text(cx+40,ys-200,'output',28,INK,2)
def s02(b):
    X=[200,480,760,1040,1320,1600-60]; N=['1','2','3','…','15','16']
    moe([200,470,740,1010,1240,1510],210,N,(1,4),(),2,b[0]+.1,t2=b[0]+3)
    with al(ez(b[1]+.2)): text(1360,300,'× is the router’s weight',28,MUT,2)
def s03(b):
    with al(ez(b[0]+.1)):
        text(90,240,'Usual: 16 big experts, pick 2',32,INK,1); 
        for i in range(16): box(90+i*109,262,100,96,P['blue'][0] if i in(3,10) else NEU,BL if i in(3,10) else LINE,3,8)
    with al(ez(b[1]+.1)):
        text(90,430,'New: 64 small experts, pick 8',32,BL,1); S=(2,9,17,22,35,41,50,63)
        q=ez(b[1]+2.2,.6)
        for i in range(64): 
            box(90+i*27.25,452,22,96,NEU,LINE,2,5)
            if i in S:
                with al(q): box(90+i*27.25,452,22,96,P['blue'][0],BL,3,5)
    with al(ez(b[1]+3)): text(90,592,'same number of parameters, same amount of work',28,MUT,2)
    with al(ez(b[2]+.2)): text(90,656,'Ways to combine them',32,INK,1)
    with al(ez(b[2]+2)): box(90,685,560,190,NEU,LINE); text(370,795,'120',90,INK,1,an='c'); text(370,846,'16 experts, pick 2',28,MUT,2,an='c')
    with al(ez(b[3]+.8)): box(690,685,1140,190,P['blue'][0],BL,3); text(1260,795,'4,426,165,368',90,BL,1,an='c'); text(1260,846,'64 small experts, pick 8',28,INK,2,an='c')
def s04(b):
    X=[110+i*216 for i in range(8)]; N=['shared','2','3','4','…','62','63','64']
    moe(X,190,N,(),(0,),7,b[0]+.1,t2=b[0]+1.2)
    q=b[2]+.3
    for i in(2,3,5,7):
        x=X[i]+95
        with al(ez(q)): bx(X[i],470,190,110,N[i],P['blue'],30)
        line([(960,715),(960,675),(x,675),(x,586)],BL,3.5,ez(q,.8),True)
        with al(ez(q+.8)): ln((x,470),(x,414),lw=3); op(x,392,'×',20); ln((x,370),(x,320),lw=3); ln((x,320),(960,320),lw=3); op(960,320,'+',24)
    with al(ez(b[0]+2.4)): text(230,655,'always on,',28,TX['green'],1); text(230,690,'no router',28,TX['green'],1)
    with al(ez(b[1]+.5)): text(230,250,'common knowledge',30,TX['green'],1)
    with al(ez(b[1]+3)): text(1500,250,'special knowledge',30,BL,1,an='c')
    with al(ez(b[2]+2.4)): text(1300,760,'8 before, now 1 shared + 7 chosen',30,INK,1); text(1300,800,'same total work',28,MUT,2)
    note('Drawn with the numbers of the paper’s small model: 1 shared and 63 routed. Four of the seven choices are shown.')
def s05(b):
    cf('modeling_deepseek.py',90,200,1110,[(358,361),(367,370),(374,376)],[((361,),b[0]+2,b[1]+.1),((367,368,369),b[1]+.2,b[2]+.1),((374,375),b[2]+.3,99)],sz=21)
    B=[('The gate','picks 6 experts and their weights','yellow',b[0]+2),('Chosen experts','each does its own words','blue',b[1]+.4),('Shared experts','added in one line, no gate','green',b[2]+.4)]
    for i,(n,s,c,t) in enumerate(B):
        with al(ez(t)): bx(1250,220+i*200,580,150,n,P[c],36,s)
        if i: 
            with al(ez(t)): ar((1540,374+(i-1)*200),(1540,414+(i-1)*200),lw=4)
    note('From the public DeepSeekMoE 16B model page on Hugging Face. Training path shown; line 371 adds the balance penalty.')
def s06(b):
    with al(ez(b[0]+.3)): bx(90,206,840,110,'Small penalty: single experts',P['yellow'],34,'stops the router from using only a few')
    with al(ez(b[2]+.2)): bx(990,206,840,110,'Stronger penalty: whole machines',P['orange'],34,'each machine should get equal work')
    U=[[9,3,6,2],[5,7,4,4],[8,2,5,5],[3,6,7,4]]
    for m in range(4):
        x=90+m*440
        with al(ez(b[1]+.3+m*.15)):
            box(x,360,420,450,NEU,OR if G.T>b[2]+1 else LINE,3,16); text(x+210,410,f'machine {m+1}',31,INK,1,an='c')
            for i,v in enumerate(U[m]): 
                h=v*26*ez(b[1]+.8+i*.1,.7); box(x+36+i*92,740-h,72,h,BL,None,0,5)
            text(x+210,785,'its experts: uneven, and that’s fine' if 0 else 'uneven experts are fine',25,MUT,2,an='c')
        with al(ez(b[2]+1.6+m*.3)): text(x+210,866,f'total {sum(U[m])}',36,TX['orange'],1,an='c')
    note('The bar heights are examples. The stronger penalty is only used when a layer’s experts are spread over several machines.')
def s07(b):
    M=['Normal, small','Hash Layer','Switch','GShard','DeepSeekMoE']; L=[2.060,1.932,1.881,1.867,1.808]; T=[4.9,6.5,8.9,10.2,16.6]; C=[GY,GY,GY,BL,OR]
    with al(ez(b[0]+.4)):
        text(90,240,'Pile loss: error when predicting text',31,INK,1); text(90,278,'lower is better',26,MUT,2)
        text(1110,240,'Trivia questions, % right',31,INK,1); text(1110,278,'higher is better',26,MUT,2)
    for i in range(5):
        y=310+i*112
        with al(ez(b[0]+.6+i*.3)): text(90,y+52,M[i],29,TX['orange'] if i==4 else INK,1 if i>2 else 2)
        q=ez(b[1]+.3+i*.35,.8); w=(L[i]-1.7)/.4*500*q; box(350,y+8,w,68,C[i],None,0,5)
        with al(q): text(350+w+14,y+56,f'{L[i]:.3f}',34,INK,1)
        q=ez(b[2]+.3+i*.35,.8); w=T[i]/17*560*q; box(1110,y+8,w,68,C[i],None,0,5)
        with al(q): text(1110+w+14,y+56,f'{T[i]:.1f}',34,INK,1)
    note('GShard and DeepSeekMoE do the same work: 4.3 trillion operations per 2,000 tokens. The other three do 2.9. Left bars start at 1.7.')
def s08(b):
    R=[('DeepSeekMoE','8 small experts of 64','1.808','4.3 T',4.3,'orange',b[0]+.5),('GShard, bigger','2 experts of 16, each 1.5× larger','1.808','5.8 T',5.8,'blue',b[1]+.2),('Everything on','all 16 experts, for every word','1.806','24.6 T',24.6,'gray',b[2]+.2)]
    with al(ez(b[0]+.3)): text(850,238,'error',28,MUT,2,an='c'); text(1010,238,'work for every 2,000 tokens',28,MUT,2)
    for i,(n,s,l,w,v,c,t) in enumerate(R):
        y=260+i*200
        with al(ez(t)):
            box(90,y,1740,176,NEU,PAIR[c][1],3,14); text(130,y+78,n,38,TX[c],1); text(130,y+124,s,27,MUT,2); text(850,y+106,l,46,INK,1,an='c')
            q=ez(t+.6,1.2); W=v/24.6*640*q; box(1010,y+54,W,70,PAIR[c][1],None,0,5); text(1010+W+16,y+104,w,38,INK,1)
    note('Error is the Pile loss. T: trillion operations. All trained on 100 billion tokens.')
def s09(b):
    N=['HellaSwag','PIQA','ARC easy','ARC hard','TriviaQA','Natural Qs']; V=[[.925,.96,.98,1],[.98,.98,.975,1],[.89,.975,1,1],[.925,.915,.92,1],[.615,.85,.935,1],[.565,.79,.88,1]]
    C=['#4F9BD0','#E0A04A','#3FB08A','#E2703A']; LB=['usual design','+ one shared expert','+ smaller (32)','+ even smaller (64)']
    x0,y0,y1=200,850,320; Y=lambda v:lerp(y0,y1,(v-.4)/.6)
    with al(ez(b[0]+.2)): 
        for v in(.4,.6,.8,1.0): line([(x0,Y(v)),(1830,Y(v))],LINE,1); text(x0-14,Y(v)+8,f'{v*100:.0f}%',24,MUT,an='r')
        for i,n in enumerate(N): text(x0+150+i*270,892,n,28,INK,2,an='c')
        text(90,232,'Score, as a share of the best one',30,INK,1)
    T=[b[1]+.2,b[1]+2,b[1]+3.8,b[1]+5.2]
    for j in range(4):
        with al(ez(T[j])): x=[90,390,790,1130][j]; box(x,256,28,28,C[j],None,0,5); text(x+40,280,LB[j],26,INK,2)
        for i in range(6): v=lerp(.4,V[i][j],ez(T[j]+.1+i*.05,.7)); box(x0+40+i*270+j*56,Y(v),50,y0-Y(v),C[j],None,0,3)
    with al(ez(b[2]+1.8)): box(x0+26+4*270,300,530,612,None,TX['yellow'],4,14)
    note('Bar heights read off Figure 3. The scale starts at 40%. All four do the same work.')
def s10(b):
    x0,x1,y0,y1=220,1080,800,260; Y=lambda v:lerp(y0,y1,(v-1)/8.6); A=[1.81,7.47,8.18,8.70,9.05]; B=[1.81,5.60,7.52,7.63,7.72]
    with al(ez(b[0]+.2)): axes(x0,x1,y0,y1,[(v,(v-1)/8.6) for v in(2,4,6,8)],[(l,i/4*.92+.04) for i,l in enumerate(('0','1/16','2/16','3/16','4/16'))],25); text(90,232,'Error (lower is better)',30,INK,1); text(650,872,'share of the best experts switched off',26,MUT,2,an='c')
    X=[lerp(x0,x1,i/4*.92+.04) for i in range(5)]
    curve([(x,Y(v)) for x,v in zip(X,B)],BL,b[0]+1.6,3,6); curve([(x,Y(v)) for x,v in zip(X,A)],OR,b[1]+.3,2.4,6)
    with al(ez(b[0]+4)): text(X[3],Y(6.7),'GShard, larger',29,BL,1,an='c')
    with al(ez(b[1]+2)): text(X[1]+20,Y(9.1),'DeepSeekMoE',29,TX['orange'],1,an='c')
    with al(ez(b[1]+4)): text(X[3],Y(4.6),'harder to replace',32,TX['orange'],1,an='c')
    with al(ez(b[2]+.2)):
        box(1160,206,670,680,NEU,GN,3,16); text(1495,262,'Without the shared expert',33,TX['green'],1,an='c')
        for i,(n,v,c,t) in enumerate((('with it',1.808,GN,b[2]+1),('without it',2.414,RD,b[2]+4))):
            q=ez(t,.9); h=v*170*q; x=1240+i*290; box(x,810-h,220,h,c,None,0,5)
            with al(q): text(x+110,810-h-18,f'{v:.3f}',42,INK,1,an='c'); text(x+110,854,n,29,INK,2,an='c')
    note('Left: values read off Figure 4.')
def s11(b):
    x0,x1,y0,y1=230,1020,800,260; Y=lambda v:lerp(y0,y1,(v-1.79)/.18); D=[1.956,1.868,1.831,1.814,1.808]
    with al(ez(b[0]+.2)): axes(x0,x1,y0,y1,[(f'{v:.2f}',(v-1.79)/.18) for v in(1.80,1.85,1.90,1.95)],[(str(i+3),i/4*.9+.05) for i in range(5)],26); text(90,232,'Error (lower is better)',30,INK,1); text(625,874,'chosen experts switched on',26,MUT,2,an='c')
    X=[lerp(x0,x1,i/4*.9+.05) for i in range(5)]; line([(x0,Y(1.867)),(x1,Y(1.867))],BL,4,ez(b[0]+1.2,.8),False,[12,9])
    with al(ez(b[0]+1.6)): text(x1,Y(1.867)-16,'usual design (GShard)',28,BL,1,an='r')
    curve([(x,Y(v)) for x,v in zip(X,D)],OR,b[1]+.2,2.4,6)
    with al(ez(b[1]+.4)): [dot(x,Y(v),10,OR) for x,v in zip(X,D)] if G.T>b[1]+2.2 else dot(X[0],Y(D[0]),10,OR)
    with al(ez(b[1]+2.6)): 
        if not G.probe: ctx.new_path(); ctx.arc(X[1],Y(D[1]),26,0,7); src(INK); ctx.set_line_width(4); ctx.stroke()
        text(X[1]+10,Y(1.893),'4 is enough to match',28,INK,1)
    with al(ez(b[2]+.1)):
        text(1120,232,'Trained with half the experts on',30,INK,1)
        H=[('HellaSwag',50.5,52),('PIQA',70.6,71.5),('ARC easy',43.9,48),('ARC hard',31.6,33),('TriviaQA',10.2,16),('Natural Qs',3.2,5)]
        for i,(n,g,d) in enumerate(H):
            y=266+i*98; text(1120,y+52,n,27,INK,2); q=ez(b[2]+.4+i*.12,.7)
            for j,(v,c) in enumerate(((g,BL),(d,OR))): box(1310,y+8+j*38,v/72*430*q,32,c,None,0,4)
            with al(q): text(1310+d/72*430+16,y+58,'better',26,TX['orange'],2)
        box(1120,862,24,24,BL,None,0,4); text(1154,884,'GShard',25,MUT,2); box(1290,862,24,24,OR,None,0,4); text(1324,884,'DeepSeekMoE, half on',25,MUT,2)
    note('Orange values read off Figures 5 and 6.')
def s12(b):
    with al(ez(b[0]+.2)): text(90,250,'All parameters',31,INK,1); box(90,272,1640*ez(b[0]+.4,1),80,P['orange'][0],OR,3); text(130,326,'16.4 billion',36,INK,1)
    with al(ez(b[0]+3)): text(90,420,'Working on each word',31,INK,1); box(90,442,1640*2.8/16.4*ez(b[0]+3.2,1),80,OR,None); text(400,496,'2.8 billion',36,TX['orange'],1)
    with al(ez(b[1]+.2)): text(90,600,'Experts in one layer',31,INK,1); [box(90+i*56,622,46,110,P['green'][0],GN,3,7) for i in range(2)]; text(142,772,'2 shared',27,TX['green'],1,an='c')
    S=(4,13,27,38,46,59)
    with al(ez(b[1]+1.6)):
        for i in range(64): box(240+i*23.6,622,18,110,BL if i in S and G.T>b[1]+2.6 else NEU,LINE,1.5,4)
        text(990,772,'6 chosen out of 64',27,BL,1,an='c')
    with al(ez(b[2]+.2)): box(90,810,1740,84,NEU,TX['purple'],3); text(960,865,'fits on one 40 GB graphics card, without shrinking the numbers',34,INK,1,an='c')
    note('28 layers. The first layer has no experts.')
def tab(R,CO,hd,b0,ts,y0=300,dy=84,x=(1010,1330),w=1740):
    with al(ez(b0)):
        for xx,h,c in zip(x,hd,CO): text(xx,y0-28,h,28,c,1,an='c')
    for i,r in enumerate(R):
        y=y0+i*dy
        with al(ez(ts[i])):
            box(90,y,w,dy-12,NEU,None,0,10); text(120,y+dy*.55,r[0],29,INK,2); text(560,y+dy*.55,r[1],25,MUT)
            m=max(r[2:])
            for xx,v,c in zip(x,r[2:],CO): text(xx,y+dy*.56,f'{v:.1f}',34,c if v==m else MUT,1 if v==m else 2,an='c')
            d=r[-1]-r[2]; text(1690,y+dy*.56,('+' if d>0 else '−')+f'{abs(d):.1f}',32,TX['green'] if d>1 else TX['red'] if d<-1 else MUT,1,an='c')
def s13(b):
    R=[('TriviaQA','trivia',59.7,64.8),('Natural Questions','facts',22.2,25.5),('HellaSwag','common sense',75.4,77.1),('HumanEval','code',26.2,26.8),('GSM8K','school math',17.4,18.8),('MMLU','exams',48.2,45.0),('CMMLU','exams, in Chinese',47.2,42.5)]
    with al(ez(b[0]+.4)): text(90,232,'Work: 74.4 trillion operations, against 183.5',30,TX['orange'],1)
    tab(R,(INK,TX['orange']),('DeepSeek 7B','DeepSeekMoE 16B'),b[0]+.6,[b[1]+.2,b[1]+.6,b[1]+1,b[1]+1.8,b[1]+2.2,b[2]+.2,b[2]+.6],300,86)
    note('Higher is better. Seven of the 19 tests in the table. Both models trained on 2 trillion tokens.')
def s14(b):
    x0,x1,y0,y1=230,1800,810,230; X=lambda v:lerp(x0,x1,(v-1.8)/5.8); Y=lambda v:lerp(y0,y1,(v-34)/19)
    D=[('GPT-neo 2.7B',2.68,36.2,'b'),('OPT 2.7B',2.66,36.8,'l'),('Pythia 2.8B',2.84,37.1,'r'),('RedPajama 3B',2.85,38.6,'l'),('BLOOM 3B',3.05,36.1,'r'),('Open LLaMA 3B',3.43,38.3,'t'),('GPT-J 6B',6.05,40.1,'b'),('RedPajama 7B',6.9,41.5,'b'),('Open LLaMA 7B',6.74,42.3,'l'),('Falcon 7B',7.22,44.2,'b'),('LLaMA 7B',6.74,45.6,'l')]
    with al(ez(b[0]+.2)): axes(x0,x1,y0,y1,[(v,(v-34)/19) for v in(36,40,44,48,52)],[(str(v),(v-1.8)/5.8) for v in(2,3,4,5,6,7)],25); text(90,206,'Average score',28,INK,1); text(1000,878,'billions of parameters working on each word',27,MUT,2,an='c')
    line([(X(1.95),Y(35.1)),(X(7.35),Y(45.2))],RD,3,ez(b[1]+.2,1.2),False,[14,10])
    for i,(n,x,y,s) in enumerate(D):
        with al(ez(b[0]+.8+i*.2)):
            dot(X(x),Y(y),10,GY); (box(X(x)+14,Y(y)-14,tw(n,23,2)+8,30,BG) if s=='r' else None); text(X(x)+{'r':18,'l':-18}.get(s,0),Y(y)+{'t':-20,'b':36}.get(s,9),n,23,MUT,2,an={'r':'l','l':'r'}.get(s,'c'))
    with al(ez(b[1]+1)): text(X(4.9),Y(39.0),'the usual trade-off',27,TX['red'],2,an='c')
    with al(ez(b[1]+1.8)): dot(X(2.8),Y(51),17,OR); text(X(2.8)+30,Y(51)-24,'DeepSeekMoE 16B',36,TX['orange'],1)
    with al(ez(b[1]+2.4)): dot(X(6.74),Y(51),13,BL); text(X(6.74),Y(51)-26,'LLaMA 2 7B',31,BL,1,an='c'); line([(X(2.95),Y(51)),(X(6.62),Y(51))],MUT,2,ez(b[1]+2.6,1),False,[6,8])
    note('Open LLM Leaderboard. Positions read off Figure 1.')
def s15(b):
    R=[('MBPP','code',39.0,46.2),('HumanEval','code',45.1,45.7),('TriviaQA','trivia',59.5,63.3),('GSM8K','school math',62.6,62.2),('MMLU','exams',49.7,47.2),('DROP','reading',41.7,33.8)]
    with al(ez(b[0]+.2)): text(90,232,'After learning to chat, from the same examples',30,TX['purple'],1)
    tab(R,(INK,TX['orange']),('DeepSeek Chat 7B','DeepSeekMoE Chat 16B'),b[0]+.4,[b[0]+.8+i*.7 for i in range(6)],300,98)
    note('Higher is better. Six of the 19 tests in the table. The largest drop is on DROP, a reading test.')
def s16(b):
    R=[('Normal, 67B','67.4 B parameters working',1.905,2057.5,'gray',b[0]+.8),('GShard, 137B','21.6 B working',1.961,572.7,'blue',b[0]+1.6),('DeepSeekMoE, 145B','22.2 B working',1.876,585.6,'orange',b[1]+.2),('DeepSeekMoE, half on','12.2 B working',1.888,374.6,'yellow',b[2]+.2)]
    with al(ez(b[0]+.4)): text(860,232,'error',28,MUT,2,an='c'); text(1010,232,'work, against the normal model',28,MUT,2)
    for i,(n,s,l,w,c,t) in enumerate(R):
        y=254+i*160
        with al(ez(t)):
            box(90,y,1740,142,NEU,PAIR[c][1],3,14); text(130,y+66,n,36,TX[c],1); text(130,y+108,s,26,MUT,2); text(860,y+88,f'{l:.3f}',44,INK,1,an='c')
            q=ez(t+.5,1); W=w/2057.5*640*q; box(1010,y+40,W,62,PAIR[c][1],None,0,5); text(1010+W+16,y+86,f'{w/2057.5*100:.1f}%' if i else '100%',36,INK,1)
    note('Error is the Pile loss, lower is better. All four trained on 245 billion tokens, a first look before full training.')
def s17(b): cards([('Behind on multiple-choice exams','MMLU: 45.0 against 48.2 at the 16B size, and 39.4 against 45.1 at the 145B size.',b[0]+.2,TX['pink']),('The largest model is an early test','It had seen 245 billion tokens. The 16B model was trained on 2 trillion.',b[1]+.2,TX['orange'])],y=230,gap=200,h=160); note('Some chart values in this video were read off the paper’s figures by eye.')
def s18(b):
    for i,(n,s,c) in enumerate((('Many small experts','each one can specialize','blue'),('A few shared experts','common knowledge, stored once','green'))):
        with al(ez(b[0]+.4+i*2.6)): bx(90+i*890,250,850,200,n,P[c],44,s)
    with al(ez(b[1]+.2)): box(90,540,1740,290,NEU,OR,3); text(500,675,'16.4 B',84,TX['orange'],1,an='c'); text(500,745,'parameters to hold knowledge',31,INK,2,an='c'); text(1420,675,'2.8 B',84,TX['orange'],1,an='c'); text(1420,745,'working on each word',31,INK,2,an='c')
