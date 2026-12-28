import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
import numpy as np
# AdamW = green, Muon = blue, Muon without weight decay = red, the raw suggestion = orange
kit.FIGPRE='Paper: '
AD,MB='out','in'
CH=['2.1 Optimizers','2.1 The idea','2.2 Two fixes','2.2 The code','2.3 Many cards','3.2 Half the work','3.3 Moonlight','Limits']
kit.SEC={0:'#DDE1E8',1:TX['blue'],2:TX['orange'],3:TX['yellow'],4:TX['purple'],5:TX['green'],6:TX['pink'],7:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 2.1','What an optimizer does'),'s02':(1,'Section 2.1','A choir with loud voices'),'s03':(1,'Section 2.1','Five quick rounds'),'s04':(2,'Section 2.2','Fix 1: weights that keep growing'),'s05':(2,'Section 2.2','Fix 2: steps that fit the grid'),'s06':(3,'Section 2.2','The whole update in code'),'s07':(4,'Section 2.3','One grid, many cards'),'s08':(5,'Section 3.2','About half the computing'),'s09':(6,'Section 3.3','A larger model'),'s10':(6,'Section 3.3','Fully trained'),'s11':(6,'Section 3.4','A look inside the grids'),'s12':(7,'Sections 3.5, 4','What to keep in mind'),'s13':(7,'In short','What to remember')}
FIG={'s03':'Equation 2','s04':'Figure 2','s05':'Equation 4','s07':'Algorithm 1','s08':'Figure 1a','s09':'Table 4','s10':'Table 5','s12':'Table 7'}
def glow(x,y,w,h,t,c='yellow',n=2,d=1.2):
    "a frame that lights up n times and goes away: look here"
    q=lin(t,n*d); a=math.sin(q*n*math.pi)**2 if 0<q<1 else 0
    if a>0:
        with al(a): box(x,y,w,h,None,TX[c],6,14)
SV0=np.array([1,.62,.4,.27,.19,.14,.11,.09,.075,.06])
def ns(k):
    x=SV0/np.sqrt((SV0**2).sum())
    for _ in range(k): x=3.4445*x-4.7750*x**3+2.0315*x**5
    return x
CX=lambda i:177+i*174
def bars10(V,c,base=880,h=300,w=110,a=None):
    for i,v in enumerate(V):
        with al(1 if a is None else a[i]): box(CX(i)-w/2,base-h*v,w,h*v,c,None,0,8)
def gridp(x,y,nx,ny,s,t,c='orange',g=6,seed=2.1,lit=None):
    with al(ez(t)):
        for r in range(ny):
            for k in range(nx): i=r*nx+k; box(x+k*(s+g),y+r*(s+g),s,s,TX[c] if lit==i else mix(BG,P[c][1],.3+.6*abs(math.sin(i*seed))),None,0,5)
def s00(b): title_slide(b[0],'Muon is Scalable','for LLM Training','Jingyuan Liu, Jianlin Su, Xingcheng Yao, Zhejun Jiang, Guokun Lai, et al.','Moonshot AI, UCLA · February 2025',[('Paper','arxiv.org/abs/2502.16982'),('Code','github.com/MoonshotAI/Moonlight')])
def s01(b):
    g,w,s,o,a,n=cue(0,'it makes a guess'),cue(0,'finds out'),cue(0,'Then every'),cue(1,'The optimizer'),cue(1,'AdamW'),cue(1,'It handles')
    gridp(150,300,8,5,58,.1,'in'); label(403,670,'weights',cue(0,'called weights'),'in',46)
    if G_()<b[1]-.05:
        arrow((690,450),(790,450),g); bx(805,370,240,160,'guess','gray',46,None,g+.2); arrow((1060,450),(1130,450),w); bx(1145,370,300,160,'how wrong?','err',46,None,w+.2)
        path([(1295,545),(1295,770),(403,770),(403,695)],s,TX['orange'],8); label(850,840,'suggestion: up or down',s+.6,'orange',46)
        for i in range(40):
            if i%3==0: x,y=150+(i%8)*64+29,300+(i//8)*64+29; up=i%2; arrow((x,y+16*(1 if up else -1)),(x,y-16*(1 if up else -1)),s+1.4+(i%8)*.1,INK,5)
    else:
        k=int(min(39,max(0,(G_()-n)*8))) if G_()>n else None; kit.G.log.append(k or 0)
        arrow((690,450),(850,450),o); label(770,280,'suggestions',b[1]+.1,'orange',42,w=300)
        bx(865,360,360,180,'optimizer','yellow',50,None,o); arrow((1240,450),(1400,450),o+1); bx(1415,370,320,160,'a step','gray',50,None,o+1.2)
        label(1045,640,'AdamW',a,AD,64); label(1045,720,'one number at a time',n,AD,46)
        if k is not None: box(150+(k%8)*64-4,300+(k//8)*64-4,66,66,None,TX[AD],7,8)
        glow(855,350,380,200,cue(1,'What could'),'yellow',2)
def s02(b):
    V=SV0; d,m=cue(1,'the weights sit'),cue(2,'Muon makes'); q=ez(m+.4,1.6); l=cue(0,'If a few'); h_=cue(0,'you hardly')
    vals=[lerp(v,.86+.1*math.sin(i*1.9),q) for i,v in enumerate(V)]
    if G_()<d:
        for i in range(10):
            person(CX(i),350,44,.1+i*.08,'gray' if i>1 or G_()<l else 'orange')
            r=ez(l+.2+i*.12,.5)
            with al(ez(l+.2)): box(CX(i)-55,880-300*vals[i]*r,110,300*vals[i]*r,P['orange'][1] if i<2 else P['gray'][1],None,0,8)
        label(960,240,'how loud each voice is',l+.4,INK,44); glow(CX(3)-90,280,7*174+10,610,h_,'gray',1)
    else:
        with until(m+.2): gridp(730,215,8,4,48,d); label(480,330,'a step for a grid',cue(1,'A step for'),'orange',44)
        bars10(vals,mix(P['orange'][1],P[MB][1],q),a=[ez(cue(1,'is like the')+i*.12) for i in range(10)])
        label(1550,330,'its directions',cue(1,"It's a mix"),'orange',44) if G_()<m else None
        label(310,520,'strong',cue(1,'A few of'),'orange',46) if G_()<m else None; label(1300,740,'weak',cue(1,'most are'),'gray',46) if G_()<m else None
        s=cue(1,'So the model'); 
        if G_()<m: glow(90,540,350,350,s,'orange',2)
        label(960,300,'Muon',m+.3,MB,64); label(960,385,'all directions about equally strong',m+1.2,MB,46); glow(CX(3)-90,560,7*174+10,330,cue(2,'So the quiet'),MB,2); glow(80,560,1760,330,cue(2,'But how'),MB,2)
def s03(b):
    t0=cue(0,'Watch the'); T=[t0+i*1.5 for i in range(6)]; k=max([i for i in range(6) if G_()>=T[i]],default=0) if G_()>=t0 else 0; q=ez(T[k]+.05,.9) if k else 1; kit.G.log.append(k)
    A=ns(max(0,k-1)); B=ns(k); V=[lerp(x,y,q) for x,y in zip(A,B)]
    bars10(V,P[MB][1],h=330); y=880-330
    line([(90,y),(1830,y)],TX['yellow'],4,ez(cue(0,"one formula")),False,[14,12])
    bx(90,215,760,120,'one simple formula','yellow',46,None,cue(0,"one formula"))
    for i in range(1,6): bx(900+(i-1)*188,215,170,120,str(i),MB if k>=i else 'gray',50,None,cue(0,'again and')+i*.12)
    e=cue(1,"they're all"); glow(80,520,1760,370,e,MB,2); label(960,430,'10 rounds: more exact, but not a better model',cue(1,'Ten rounds')+.4,INK,42)
    note('Example values, put through the formula in Equation 2.'); glow(885,205,955,140,cue(1,"The next"),'yellow',2)
def s04(b):
    x0,x1,y0,y1=190,1240,820,270; X=[6,12,18,24,30,36,42,48,54,60,66]; A=[2.57,2.473,2.427,2.386,2.359,2.336,2.303,2.297,2.283,2.275,2.262]; R=[2.545,2.436,2.402,2.36,2.334,2.318,2.292,2.273,2.268,2.264,2.257]; B=[2.55,2.452,2.42,2.375,2.355,2.327,2.303,2.281,2.262,2.254,2.24]
    fx=lambda v: lerp(x0,x1,v/68); fy=lambda v: lerp(y0,y1,(v-2.2)/.38)
    label(190,240,'mistakes on new text: lower is better',.1,INK,40,'l'); line([(x0,y1),(x0,y0),(x1,y0)],LINE,4,ez(.1)); label(720,875,'training time',.4,'gray',38)
    l=cue(0,'the longer'); t=cue(0,'At first'); n=cue(2,'Now Muon')
    if G_()>l: 
        with al(ez(l)*(1-ez(b[1]-.5))): dot(fx(60),fy(2.268),44,mix(BG,P['yellow'][1],.35))
    for V,c,tt,nm,dy in((A,AD,t,'AdamW',-16),(R,'err',t+.5,'Muon',14),(B,MB,n,'Muon + weight decay',50)):
        Q=[(fx(a),fy(v)) for a,v in zip(X,V)]; curve(Q,TX[c],tt,2.6 if c!=MB else 2,7); label(x1+4,Q[-1][1]+dy,nm,tt+1,c,40,'l')
    g,w=cue(0,'Some weights'),cue(1,'With every'); s=1
    for i in range(3): s*=lerp(1,1.24,ez(g+.3+i*.8,.6))
    for i in range(5): s*=lerp(1,.86,ez(w+.2+i*.7,.5))
    with al(ez(g)): box(1560-65*s,385-65*s,130*s,130*s,P['orange'][0],P['orange'][1],5,12); 
    label(1560,570,'a weight' if G_()<w else 'shrinks a tiny bit',g if G_()<w else w,'orange',42,w=520); label(1560,630,'weight decay',cue(1,'The fix'),'orange',46,w=520)
    glow(fx(50),fy(2.32),fx(66.5)-fx(50),170,n+2.2,MB,2)
    note('Redrawn by eye from Figure 2, with fewer points. A model with 800 million weights.')
def s05(b):
    s,l,f,m,o=cue(0,'The size'),cue(0,'The longer'),cue(1,'The fix'),cue(1,'Now all'),cue(2,'The steps are'); q=ez(m,.9)
    for i,(x,nx,nm,h0) in enumerate(((150,4,'short grid',.9),(960,16,'long grid',.45))):
        t=s+.2 if i==0 else l; gridp(x,240,nx,4,44,.1 if i==0 else s+1,'in',5); label(x if i else x,480,nm,.3 if i==0 else s+1.2,'in',42,'l')
        L=lerp(620*h0,620*.9,q); y=590
        with al(ez(t+.6)): box(x,y,L*ez(t+.6,.7),66,mix(P['err'][1],P[MB][1],q),None,0,8)
        label(x,y-20,'its step',t+.5,INK,40,'l'); 
        if i==1 and G_()<b[1]: label(x+620*.45+30,y+46,'too small',cue(0,'So some grids'),'err',42,'l')
    bx(150,700,1630,90,'step  ×  0.2  ×  √ longest side','orange',46,None,f+.8); label(960,870,'as large as AdamW’s steps: the same settings work',o+.6,AD,46)
    glow(140,570,1640,106,m+1.2,MB,1); glow(140,690,1650,110,cue(2,'What does'),'orange',2); glow(330,820,1260,68,cue(2,'So the settings')+.6,AD,2)
    note('A step here is the average change of one number, before the learning rate.')
CODE_=[('for _ in range(steps):',0),('    A = X @ X.T',0),('    B = b * A + c * A @ A',0),('    X = a * X + B @ X',0),('',0),('ratio = 0.2 * math.sqrt(max(A, B))',1),('adjusted_lr = lr * ratio',1),('',0),('p.data.mul_(1 - lr * wd)',2),('p.data.add_(u, alpha=-adjusted_lr)',3)]
def s06(b):
    T_=[cue(0,'First'),cue(1,'Then the'),cue(1,'At the end'),cue(1,'the model takes')]; now=max([i for i,t in enumerate(T_) if G_()>=t],default=0); done=G_()>b[2]-.2
    with al(ez(.1)): box(90,205,960,690,CODE,GRB,2,14)
    j=-1
    for i,(s,k) in enumerate(CODE_):
        if not s: continue
        n=[z for z,(u,kk) in enumerate(CODE_) if kk==k and u].index(i); 
        with al(ez(T_[k]+.1+n*.5)*(1 if k==now or done else .6)): text(130,275+i*64,s,36,'#F3EFF6',False,True)
        if k==now and not done:
            with al(ez(T_[k])): box(100,275+i*64-38,10,52,TX['yellow'],None,0,3)
    q=T_[0]+1; V=[lerp(x,y,ez(q+.8,2.6)) for x,y in zip(SV0,ns(5))]
    with al(ez(q)):
        for i,v in enumerate(V): box(1130+i*46,430-190*v,36,190*v,P[MB][1],None,0,4)
    label(1620,370,'even out',q+.3,MB,42,'l',230)
    r=T_[1]+.8; 
    with al(ez(r)): gridp(1130,500,9,3,44,-1,'in',5); line([(1130,665),(1570,665)],TX['orange'],7,1,True)
    label(1620,590,'fit the grid',r+.4,'orange',42,'l',230)
    d=T_[2]+.5; z=lerp(130,96,ez(d+.6,1.2))
    with al(ez(d)): box(1195-z/2,790-z/2,z,z,P['orange'][0],P['orange'][1],4,10)
    label(1310,804,'shrink',d+.3,'orange',42,'l'); arrow((1490,790),(1590,790),T_[3]+.4,TX['green'],8); label(1620,804,'step',T_[3]+.6,'green',42,'l')
    glow(1115,480,485,200,cue(2,'This needs'),'in',2); [glow(1115+k*118,480,118,200,cue(2,'But a large')+k*.4,'yellow',1) for k in range(4)]
    note('From the authors’ example code on GitHub, shortened. A and B in the middle part are the two sides of the grid.')
    pulse([(300,905),(1620,905)],b[2]+5.3,b[2]+7.3,TX['yellow'],12)
def s07(b):
    c,e,k_,ow=cue(1,'So each'),cue(1,'evens out'),cue(1,'Then it keeps'),cue(0,'But Muon'); q=ez(e,1); z=ez(b[2]-.4,.5)
    for k in range(4):
        x=90+k*443
        with al(ez(.1+k*.1)): box(x,206,412,430,NEU,P['purple'][1],3,14); text(x+206,258,f'card {k+1}',42,TX['purple'],1,an='c')
        for r in range(4):
            own=r==k; y=285+r*84
            with al(ez(.3+k*.1)): box(x+40,y,332,70,None,LINE,3,8,[10,8])
            a=ez(.6+k*.25) if own else ez(c+.6+r*.4)*(1-ez(k_+1.2))
            with al(a): box(x+40,y,332,70,mix(P['orange'][0],P[MB][0],q),mix(P['orange'][1],P[MB][1],q),4,8); own and text(x+206,y+48,f'slice {r+1}',38,INK,1,an='c')
        if G_()<c:
            y=285+k*84; glow(x+34,y-6,344,82,cue(0,"That's fine")+.3+k*.35,AD,1)
    glow(80,196,1760,450,ow+.6,'err',2)
    label(960,720,'fine for AdamW',cue(0,"That's fine")+.2,AD,46) if G_()<ow else label(960,720,'Muon needs all slices at once',ow+.2,MB,46) if G_()<c else label(960,720,'1. collect all slices',c+.2,'orange',46) if G_()<e else label(960,720,'2. even out the whole grid',e+.1,MB,46) if G_()<k_ else label(960,720,'3. keep only its own slice',k_+.2,'purple',46) if G_()<b[2]-.1 else None
    if G_()>b[2]-.1:
        m=cue(2,'it keeps'); label(500,740,'extra time: very little',b[2]+.3,INK,44,w=780) 
        label(1220,740,'extra numbers for each weight',m-.6,INK,40,w=700)
        for y,n,v,t,cc in ((770,'Muon',1,m,MB),(840,'AdamW',2,cue(2,'and AdamW'),AD)):
            label(1200,y+46,n,t,cc,42,'r')
            for j in range(v):
                with al(ez(t+.3+j*.3)): box(1230+j*76,y,62,58,P[cc][1],None,0,8)
        glow(850,685,750,225,cue(2,"Then comes"),'yellow',2)
    note('The optimizer usually takes only 1 to 3% of the time of one training step.')
def s08(b):
    n=('399 M','545 M','822 M','1.1 B','1.5 B'); f=cue(0,'five sizes'); a,m=cue(0,'with AdamW'),cue(0,'with Muon')
    for i in range(5):
        r=62+i*10; x=330+i*315
        with al(ez(.1+i*.3)): box(x-r,380-r,2*r,2*r,P['gray'][0],P['gray'][1],4,12)
        label(x,394,n[i],f+.2+i*.3,INK,36,w=2*r-24)
        with al(ez(a+i*.12)): dot(x-34,520,20,P[AD][1])
        with al(ez(m+i*.12)): dot(x+34,520,20,P[MB][1])
    label(180,534,'trained with',a,'gray',36,'c',210) if False else None
    h=cue(0,'how much'); label(960,620,'computing needed to get equally good',h,INK,46)
    for y,s,v,t,c,x_ in ((655,'AdamW',100,h+1.2,AD,'100%'),(775,'Muon',52,cue(1,'Muon needed'),MB,'about 52%')):
        label(360,y+68,s,t,c,48,'r'); box(400,y,1080*v/100*ez(t+.1,1),100,P[c][1],None,0,8); label(400+1080*v/100+24,y+68,x_,t+.8,c,50,'l')
    glow(390,765,582,120,cue(1,'about half'),MB,3); [glow(330+i*315-(70+i*10),380-(70+i*10),140+i*20,140+i*20,cue(1,'But these')+i*.35,'gray',1) for i in range(5)]
    note('Model sizes in weights: M = million, B = billion.')
D9=[('knowledge (MMLU)',60.2,60.4),('code (HumanEval)',29.3,37.2),('math (MATH)',16.1,19.8),('reasoning (BBH)',45.3,43.2)]
def s09(b):
    if G_()<b[1]-.05:
        f=cue(0,'For a fair')
        with al(ez(.4)): box(980,215,850,680,None,LINE,3,16,[16,12])
        for i,(nm,c,t) in enumerate((('Moonlight, with Muon',MB,.2),('the same, with AdamW',AD,f+.4))):
            with al(ez(t)): box(90+i*890,215,850,680,NEU,P[c][1],4,16); text(515+i*890,290,nm,50,TX[c],1,an='c')
        awake(64,16,135,340,760,240,cue(0,'many small')-1,cue(0,'each word'),8,'yellow',4,1.5)
        label(515,650,'many experts, a few at work',cue(0,'each word')+.4,'yellow',44,w=800); label(515,770,'16 billion weights',cue(0,'called it'),INK,44)
        if f+.4<G_(): awake(64,16,1025,340,760,240,f+.6,f+1.6,8,'yellow',3,1.5)
        label(1405,650,'only the optimizer differs',f+2,AD,44)
    else:
        T_=[cue(1,'did better'),cue(1,'code and'),cue(1,'math.'),cue(2,'a little worse')-.6]
        for k,(s,c) in enumerate((('AdamW',AD),('Muon',MB))):
            with al(ez(b[1]+k*.3)): box(1500,235+k*62,40,40,P[c][1],None,0,6)
            label(1560,270+k*62,s,b[1]+k*.3,c,42,'l')
        for i,(n,a,m) in enumerate(D9):
            y=225+i*168; t=T_[i]; label(480,y+82,n,b[1]+i*.2,'err' if i==3 and G_()>T_[3] else INK,42,'r',400)
            for j,(v,c) in enumerate(((a,AD),(m,MB))): box(510,y+6+j*66,800*v/62*ez(t+.2+j*.3,.7),60,P[c][1],None,0,6); label(510+800*v/62+14,y+50+j*66,f'{v:.1f}',t+.6+j*.3,c,40,'l')
        glow(60,215+3*168,1420,152,T_[3]+1,'err',2); glow(60,215,1420,3*168-6,cue(2,"Next, it's"),MB,2)
    note('Test scores after 1.2 trillion tokens (words or parts of words). Four of the eleven tests in the table.' if G_()>b[1]-.05 else 'Not counting the word table, the paper lists 15.29 billion weights.')
def s10(b):
    D=[('knowledge (MMLU)',58.3,70.0),('code (HumanEval)',29.9,48.1),('math (GSM8K)',41.1,77.4),('Chinese (C-Eval)',60.3,77.2)]; e,m=cue(0,'with an earlier'),cue(0,'Moonlight did')
    for k,(s,c,t) in enumerate((('earlier model, AdamW','gray',e),('Moonlight, Muon',MB,.3))):
        with al(ez(t)): box(520+k*620,215,40,40,P[c][1],None,0,6)
        label(580+k*620,250,s,t,c,42,'l')
    for i,(n,a,v2) in enumerate(D):
        y=300+i*148; label(480,y+76,n,.4+i*.3,INK,42,'r',400)
        for j,(v,c,t) in enumerate(((a,'gray',cue(0,'That one')+i*.7),(v2,MB,m+i*.6))): box(520,y+6+j*62,1050*v/80*ez(t,.8),56,P[c][1],None,0,6); label(520+1050*v/80+16,y+48+j*62,f'{v:.1f}',t+.5,c,40,'l')
    z=cue(0,'But why'); [glow(70,300+i*148,1700,140,z+i*.5,MB,1) for i in range(4)]
    note('The earlier model: DeepSeek-V2-Lite. Both have about 16 billion weights and read 5.7 trillion tokens. Four of the eleven tests in the table.')
def s11(b):
    n=int(ez(cue(0,'In almost'),2.4)*100); m=cue(0,'the directions were'); f=cue(0,'the quiet voices')
    with al(ez(.1)):
        for i in range(100): box(150+(i%20)*82,215+(i//20)*56,72,46,(P[MB][1] if i<91 else P[AD][1]) if i<n else '#2B303A',None,0,6)
    if G_()<cue(0,'In almost'): label(960,560,'each square: one grid of the model',.4,INK,44)
    else: label(960,560,'more even with Muon: over 90%',cue(0,'In almost')+1,MB,48)
    if G_()<b[1]-.05:
        for k,(x,s,c,V) in enumerate(((180,'AdamW',AD,[.95,.7,.5,.36,.27,.2,.16,.13,.11,.1]),(1010,'Muon',MB,[.95,.82,.72,.65,.59,.54,.5,.46,.43,.4]))):
            for i,v in enumerate(V): h=240*v*ez(m+.3+k*.8+i*.06,.6); box(x+i*50,890-h,40,h,P[c][1],None,0,4)
            label(x+530,860,s,m+.2+k*.8,c,44,'l')
        glow(1010+140,755,365,145,f,MB,2)
    else:
        label(300,790,'a word',b[1]+.1,'yellow',44); arrow((390,776),(560,776),b[1]+.3); d=b[1]+.3
        bx(580,700,340,150,'picks the experts','pink',40,None,d); awake(24,8,1080,680,560,200,b[1]+.6,cue(1,'picks')+.4,3,'yellow',2,1.4); arrow((935,776),(1090,776),d+.4)
        label(750,640,'largest difference here',cue(1,'largest'),'pink',42); glow(570,690,360,170,cue(1,"But Muon"),'pink',2)
    note('A drawing of “over 90%”, not the paper’s own chart. The bars are an illustration.')
def s12(b):
    if G_()<b[1]-.05:
        q=cue(0,'finished public'); pulse([(500,275),(1420,275)],q,q+2,TX['yellow'],14); pulse([(520,340),(1520,340)],2.2,4,TX['yellow'],14)
        a,m=cue(0,'trained it a'),cue(0,'There, Muon'); label(960,250,'a finished model, trained a little more',.4,INK,46)
        for i,(n,u,v) in enumerate((('knowledge (MMLU)',71.4,70.8),('code (HumanEval)',79.3,77.4),('math (GSM8K)',89.8,85.8))):
            y=300+i*170; label(480,y+82,n,.1 if i==0 else a+.2+i*.3,INK,42,'r',400)
            for j,(w,c,t) in enumerate(((u,AD,m-.6+i*.5),(v,MB,m+.3+i*.7))): box(520,y+j*68,1000*w/100*ez(t,.8),60,P[c][1],None,0,6); label(520+1000*w/100+16,y+44+j*68,f'{w}',t+.5,c,40,'l')
        for k,(s,c,t) in enumerate((('Adam',AD,m-.6),('Muon',MB,m))): label(1660,460+k*70,s,t,c,46,'l')
        label(960,870,'use it from the start',cue(0,"So it's best"),'yellow',50); glow(630,810,660,86,cue(0,'from the start')+.4,'yellow',2)
    else:
        o=cue(1,'The other'); gridp(200,290,12,7,50,b[1]+.1,'in'); label(530,770,'grids of numbers',b[1]+.3,INK,46); label(530,850,'Muon',cue(1,'only works'),MB,60)
        for i in range(3): gridp(1130,330+i*130,10,1,50,o+i*.25,'green')
        label(1408,770,'the other parts',o+.3,INK,46); label(1408,850,'AdamW',cue(1,'still use'),AD,60); glow(180,270,710,440,b[1]+1.4,MB,1); glow(1110,300,600,370,cue(1,'still use')+.6,AD,1)
    note('Qwen2.5 with 7 billion weights, trained further on example answers.' if G_()<b[1]-.05 else 'For example the word table at the start of the model, and the last layer.')
def s13(b):
    f=cue(0,'With two'); h=cue(0,'And it needs'); m=cue(0,'as strong'); q=ez(m,1.4)
    for i,v in enumerate(SV0): z=lerp(v,.86+.1*math.sin(i*1.9),q); box(130+i*78,560-300*z*ez(.1+i*.05),62,300*z*ez(.1+i*.05),mix(P['orange'][1],P[MB][1],q),None,0,6)
    label(520,630,'quiet directions learn, too',m+.6,MB,42,w=800)
    bx(1080,260,700,130,'1. weights shrink a little','orange',46,None,f+.1); bx(1080,430,700,130,'2. steps fit the grid','orange',46,None,f+.8)
    for y,s,v,c,t in ((700,'AdamW',100,AD,h),(790,'Muon',52,MB,h+.7)): label(330,y+52,s,t,c,44,'r'); box(360,y,1200*v/100*ez(t,.8),72,P[c][1],None,0,8)
    label(1010,842,'about half the computing',h+1.5,MB,44,'l')
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s01': [(1415, 370, 320, 160, 1, 2.8)], 's03': [(90, 902, 1732, 0, 1, 5.5)], 's05': [(150, 812, 1630, 0, 1, 2.2)]}
moves(globals(),MOVE)
