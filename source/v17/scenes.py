import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# words = pink, experts = blue, gate = green, normal or earlier model = gray, noise and machines = orange, trouble = red
kit.FIGPRE=''
color('dim','#1D2129','#4A5160','#77808E')
CH=['1 Problem','2 The layer','2.1 The gate','3 Machines','4 Balance','5 Word tests','5 Translation','Experts','Notes']
kit.SEC={0:'#DDE1E8',1:TX['blue'],2:TX['green'],3:TX['orange'],4:TX['orange'],5:TX['blue'],6:TX['pink'],7:TX['purple'],8:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1.1','Bigger is better, but costly'),'s02':(1,'Section 2','Inside the expert layer'),'s03':(0,'Section 1.2','Where the layer sits'),'s04':(2,'Section 2.1','How the gate chooses'),'s05':(2,'Section 2.1','The same steps in code'),'s06':(3,'Section 3.1','Keeping every expert busy'),
's07':(4,'Section 4','The gate has favorites'),'s08':(4,'Appendix A','Do the penalties work?'),'s09':(5,'Section 5.1','More experts, same work'),'s10':(5,'Section 5.2','A hundred billion words'),'s11':(5,'Section 5.1','Against the best earlier model'),'s12':(6,'Section 5.3','Translating one language pair'),'s12b':(6,'Section 5.4','Twelve pairs, one model'),
's13':(7,'Appendix E','What did the experts learn?'),'s14':(8,'Appendix D','What it costs'),'s15':(8,'In short','What to remember')}
FIG={'s02':'Paper: Figure 1','s03':'Paper: Figure 1','s04':'Drawn from Equations 3 to 5','s06':'Drawn from Section 3.1','s07':'Drawn from Equations 6 to 11','s08':'Paper: Table 6','s09':'Paper: Figure 2, left','s10':'Paper: Figure 3','s11':'Paper: Table 1','s12':'Paper: Tables 2 and 3','s12b':'Paper: Table 5','s13':'Paper: Table 9','s14':'Paper: Table 8'}
def glow(x,y,w,h,t,c='yellow',n=2,d=1.2):
    "a frame that lights up n times and goes away: look here"
    q=lin(t,n*d); a=math.sin(q*n*math.pi)**2 if 0<q<1 else 0
    if a>0:
        with al(a): box(x,y,w,h,None,TX[c],6,14)
def s00(b): title_slide(b[0],['Outrageously Large','Neural Networks'],'The Sparsely-Gated Mixture-of-Experts Layer','Noam Shazeer, Azalia Mirhoseini, Krzysztof Maziarz, Andy Davis, Quoc Le, Geoffrey Hinton, Jeff Dean','Google Brain, Jagiellonian University · January 2017',[('Paper','arxiv.org/abs/1701.06538'),('Code','github.com/tensorflow/tensor2tensor')])
HX=lambda i:650+i*124
HY=lambda j:262+j*114
def dude(cx,cy,r,c):
    dot(cx,cy-r*.75,r,P[c][1]); box(cx-r*1.7,cy+r*.55,r*3.4,r*1.45,P[c][1],None,0,r*.7)
def hall(kind,lit,a=1,n=None,q=1,c='blue'):
    "fifty places in the hall. kind: doctors or squares; lit: {place: brightness}"
    with al(a):
        for j in range(5):
            for i in range(10):
                k=j*10+i; g=lit.get(k,0) if isinstance(lit,dict) else lit
                near=1 if (i<3 and j<2) else q
                if near<=0: continue
                with al(near):
                    if kind=='doc': dude(HX(i),HY(j)+20,20,'dim'); 
                    else: box(HX(i)-46,HY(j)-28,92,92,P['dim'][0],P['dim'][1],2,10)
                    if g>0:
                        with al(g):
                            if kind=='doc': dude(HX(i),HY(j)+20,20,c)
                            else: box(HX(i)-46,HY(j)-28,92,92,P[c][1],None,0,10)
SETS=[(12,27,34),(3,21,45),(8,16,40),(19,31,37),(5,23,48),(14,29,42)]
WS=['the','robot','lifts','boxes','and','sings']
def s01(b):
    d,p,s=cue(0,'The front desk'),cue(0,'your problem'),cue(0,'sends you'); y=HY(2)+20
    if G_()<b[1]+.3:
        with until(b[1]+.3):
            hall('doc',{k:ez(s+.5+i*.3) for i,k in enumerate(SETS[0])},ez(.1))
            with al(ez(d)): box(330,y-60,210,130,P['green'][0],P['green'][1],4,12); text(435,y-2,'front',38,INK,1,an='c'); text(435,y+42,'desk',38,INK,1,an='c')
            q=ez(p-.6,.8); 
            with al(ez(cue(0,'But you'))): dude(lerp(140,235,q),y-10,34,'pink'); text(lerp(140,235,q),y+116,'you',40,TX['pink'],1,an='c')
            for i,k in enumerate(SETS[0]):
                t=s+.1+i*.3; line([(548,y+5),(HX(k%10)-50,HY(k//10)+22)],TX['green'],5,ez(t,.5),True)
    if G_()>b[1]:
        t,l=cue(1,'Every part'),cue(1,'So a larger'); w=cue(1,'each word also'); m=cue(2,'It could be'); u=cue(2,'each word would')
        big=ez(l,.8); few=ez(b[2]+.1,.5)
        hall('sq',ez(t+.3)*(1-few),ez(b[1]+.2),q=big,c='gray')
        if G_()>b[2]:
            L={}
            for r in range(6):
                a=u-.2+r*.95; g=ez(a,.25)*(1 if r==5 else 1-ez(a+.85,.2))
                for k in SETS[r]: L[k]=max(L.get(k,0),g)
            hall('sq',L)
            r=max(0,min(5,int((G_()-u+.2)/.95))); wd=WS[r]
        else: wd=WS[0]
        with al(ez(b[1]+.3)): box(150,y-50,250,104,P['pink'][0],P['pink'][1],4,12); text(275,y+16,wd,44,INK,1,an='c'); text(275,y-78,'a word',38,TX['pink'],1,an='c')
        arrow((412,y+2),(570,y+2),t)
        if G_()<b[2]: [pulse([(412,y+2),(570,y+2)],t+.5+i*1.5,t+1.5+i*1.5,TX['pink'],14) for i in range(5)]
        with al(ez(w-.2)): text(150,880,'work per word',42,INK,1)
        L_=lerp(1200,75,ez(u-.2,.9)); box(604,842,L_*ez(w,.8),54,P['gray' if G_()<u else 'blue'][1],None,0,8)
        label(1180,880,'huge, but cheap',u+2.4,'blue',46); note('A sketch, not measured.') if G_()>w else None
EX=[120,400,680,1200,1500]; EN=['expert 1','expert 2','expert 3','expert n−1','expert n']
def s02(b):
    e,g=cue(0,'small networks'),cue(0,'The front desk'); k,p,o=cue(1,'The gate looks'),cue(1,'picks two'),cue(1,'The others'); m,h=cue(2,'Then the two'),cue(2,'how much each'); C=[x+130 for x in EX]
    with al(ez(.1)): box(90,204,1740,600,NEU,P['blue'][1],4,24); text(130,262,'the new layer',42,TX['blue'],1)
    for i,(x,n) in enumerate(zip(EX,EN)):
        on=ez(p+.2+(.4 if i==3 else 0)) if i in(1,3) else 0
        with al(ez(e+i*.2)*(1-.6*ez(o)*(i not in(1,3)))):
            box(x,450,260,110,mix(P['blue'][0],P['blue'][1],.55*on),P['blue'][1],3+3*on,12); text(x+130,519,n,40,INK,1,an='c')
    label(1070,520,'· · ·',e+.6,INK,50); pulse([(150,410),(1770,410)],cue(0,'called experts')-.2,cue(0,'called experts')+2,TX['blue'],14); glow(390,662,280,120,cue(0,'another small')+.4,'green',2); glow(84,198,1752,612,.6,'blue',1,1.6)
    bx(400,672,260,100,'gate','green',46,None,g)
    with al(ez(b[1]+.1)): box(840,838,240,80,P['pink'][0],P['pink'][1],4,12); text(960,892,'robot',44,INK,1,an='c')
    path([(832,878),(530,878),(530,780)],k-.4,TX['pink'],5)
    for i,c in((1,C[1]),(3,C[3])): path([(960,830),(960,615),(c,615),(c,568)],p+(.2 if i==1 else .6),TX['pink'],5)
    for r in range(2): pulse([(530,664),(530,570)],k+.6+r,k+1.4+r,TX['green'],14)
    for i in(1,3): glow(EX[i]-10,440,280,130,o+.6,'blue',2)
    for r in range(4):
        for c in(C[1],C[3]): pulse([(960,830),(960,615),(c,615),(c,568)],p+1.4+r*1.9,p+3.1+r*1.9,TX['pink'],14)
    for c,s in((C[1],'0.7'),(C[3],'0.3')):
        path([(c,442),(c,330),(922 if c<960 else 998,330)],m,TX['blue'],5); label(c+(-24 if c<960 else 24),405,s,h,'green',46,'r' if c<960 else 'l')
        pulse([(c,442),(c,330),(960,330)],h+.8,h+2.4,TX['blue'],14); pulse([(c,442),(c,330),(960,330)],h+3,h+4.6,TX['blue'],14)
    with al(ez(m+.6)): dot(960,330,34,INK); dot(960,330,29,BG); text(960,350,'+',54,INK,1,an='c')
    arrow((960,292),(960,222),m+1,TX['blue']); label(990,268,'mixed answer',m+1.1,'blue',42,'l')
    glow(84,198,1752,612,cue(2,'So how'),'blue',2); note('The shares 0.7 and 0.3 are an example.')
LX=[330+i*385 for i in range(4)]
def s03(b):
    l,r,m=cue(0,'two other'),cue(0,'reads one'),cue(0,'carries'); W=['the','robot','lifts','boxes']; e=cue(1,'runs once'); d=cue(1,'different')
    for i,(x,w) in enumerate(zip(LX,W)):
        with al(ez(.1+i*.5)): box(x-20,400,300,240,P['blue'][0],P['blue'][1],4,16)
        for y,t in((745,l+i*.45),(225,l+1.8+i*.45)):
            with al(ez(t)): box(x+10,y,240,88,P['pink'][0],P['pink'][1],3,12); text(x+130,y+60,'LSTM',42,INK,1,an='c')
            with al(ez(m+i*.3)): 
                if i: line([(LX[i-1]+256,y+44),(x+4,y+44)],TX['pink'],5,1,True)
        with al(ez(r+i*.3)): text(x+130,908,w,44,INK,1,an='c')
        with al(ez(l+1.9+i*.45)): line([(x+130,738),(x+130,650)],INK,4,1,True); line([(x+130,392),(x+130,323)],INK,4,1,True)
        for j in range(12):
            k=j in [(1,6),(3,10),(0,4),(7,9)][i]; X,Y=x-4+(j%6)*46,484+(j//6)*56
            with al(ez(.3+i*.5)): box(X,Y,40,44,None,P['blue'][1],2,6)
            with al(ez(d-1.6+i*.6) if k else 0): box(X,Y,40,44,TX['blue'],None,0,6)
        with al(ez(.1+i*.5)): text(x+130,450,'parts',38,TX['blue'],1,an='c')
        pulse([(x+130,740),(x+130,330)],e+i*.7,e+1.2+i*.7,INK,14); pulse([(x+130,740),(x+130,330)],e+3.6+i*.7,e+4.8+i*.7,INK,14)
    label(280,800,'layer 1',l,'pink',40,'r'); label(280,282,'layer 2',l+1.8,'pink',40,'r'); label(280,535,'new',.3,'blue',44,'r')
    pulse([(LX[0]+130,789),(LX[3]+130,789)],m+.4,m+3.4,TX['yellow'],14); note('Example choices.')
SC=[1.2,2.6,.4,2.1,1.9,.9]; NZ=[.3,-.2,.1,-.4,.4,-.2]; TOP=(1,4)
_e=[math.exp(SC[i]+NZ[i]) for i in TOP]; GW=[v/sum(_e) for v in _e]
def s04(b):
    n,a,k,z=cue(1,'random noise'),cue(1,'moves ahead'),cue(2,'and all the others'),cue(2,'turned into'); q2=ez(k,.7); B=700; t0=cue(0,'a score')
    label(90,240,'score for each expert',.2,'green',42,'l')
    if G_()<b[2]: label(1040,240,'+ random noise',n,'orange',42,'l')
    else: label(1040,240,'keep the highest',b[2]+.2,INK,42,'l')
    line([(90,B),(1830,B)],MUT,4,ez(.1))
    for i in range(6):
        x=130+i*290; keep=i in TOP; tn=n+i*.35; q1=ez(tn,.5); up=ez(.4+i*.4,.6); v=SC[i]+NZ[i]*q1; h=v*145*up; hh=abs(NZ[i])*145*q1
        with al(1-(0 if keep else .8*q2)):
            box(x,B-h,190,h,P['green'][1],None,0,8)
            if q1>0: box(x,B-h-(hh if NZ[i]<0 else 0),190,hh,None if NZ[i]<0 else P['orange'][1],P['orange'][1],3,6,None if NZ[i]>0 else [8,7])
            with al(up*(1-q1 if q1<.5 else q1)): text(x+95,B-h-18-(hh if NZ[i]<0 else 0),f'{SC[i]+NZ[i]*(q1>=.5):.1f}',42,INK,1,an='c')
            with al(ez(.4+i*.4)): text(x+95,B+50,f'expert {i+1}',38,INK,1,an='c')
        if not keep: 
            with al(q2): line([(x+60,B-60),(x+130,B-10)],TX['red'],8); line([(x+130,B-60),(x+60,B-10)],TX['red'],8)
    u=cue(0,'the gate learns'); pulse([(100,B+16),(1820,B+16)],2.9,4.6,TX['green'],12); pulse([(100,B+16),(1820,B+16)],u-.8,u+1.2,TX['green'],12); pulse([(100,B+16),(1820,B+16)],u+1.2,u+3,TX['green'],12)
    glow(130+4*290-14,330,218,440,a,'orange',2)
    for j,i in enumerate(TOP): x=130+i*290; bx(x-10,790,210,96,f'{GW[j]:.2f}','green',52,None,z+j*.5)
    label(860,855,'shares',z,'green',46); w=cue(2,'add up'); glow(405,776,1170,124,w,'green',2); note('The scores and the noise are an example. The gate is allowed to pick two.')
CODE_=[('clean_logits = tf.matmul(x, w_gate)',0),('',0),('noisy_logits = clean_logits + (',1),('    tf.random_normal(tf.shape(clean_logits))',1),('    * noise_stddev)',1),('',1),('top_logits, top_indices = _my_top_k(',2),('    logits, min(k + 1, num_experts))',2),('top_k_logits = tf.slice(',2),('    top_logits, [0, 0], [-1, k])',2),('',2),('top_k_gates = tf.nn.softmax(top_k_logits)',3)]
def s05(b):
    T_=[cue(0,'It starts with'),cue(0,'Then it adds'),cue(1,'After that'),cue(1,'And a function')]; now=max([i for i,t in enumerate(T_) if G_()>=t],default=-1); end=cue(1,'But on real')
    with al(ez(.1)): box(90,205,950,690,CODE,GRB,2,14)
    for i,(s,k) in enumerate(CODE_):
        if not s: continue
        first=[j for j,(z,q) in enumerate(CODE_) if q==k and z].index(i); a=ez(T_[k]+first*.5)
        with al(a*(1 if k==now or G_()>end else .55)): text(125,268+i*53,s,30,'#F3EFF6',False,True)
        if k==now and G_()<end:
            with al(a): box(100,268+i*53-34,8,46,TX['yellow'],None,0,3)
    B=800; q1=ez(T_[1]+.4,.8); q2=ez(T_[2]+.4,.6); q3=ez(T_[3]+.4,.6)
    name=['scores','+ noise','only the highest','shares'][max(0,now)]; label(1450,262,name,.1 if now<=0 else T_[now],['green','orange',INK,'green'][max(0,now)],46)
    line([(1090,B),(1830,B)],MUT,4)
    for i in range(6):
        x=1100+i*122; keep=i in TOP; v=SC[i]+NZ[i]*q1; h=v*165*ez(.2+i*.1,.5)
        if keep: h=lerp(h,GW[TOP.index(i)]*600,q3)
        with al(1-(0 if keep else .85*q2)): box(x,B-h,100,h,P['green'][1],None,0,6); text(x+50,B+48,str(i+1),38,INK,1,an='c')
        if keep and q3>0:
            with al(q3): text(x+50,B-h-18,f'{GW[TOP.index(i)]:.2f}',42,TX['green'],1,an='c')
    glow(84,199,962,702,end+.3,'yellow',2); note('From tensor2tensor, an open library by Google. Shortened, and some lines are broken in two. The bars are an example.')
def pile_(x,y,n,c,t,cols=8,s=36,g=6,every=.03):
    for j in range(n):
        with al(ez(t+j*every,.25)): box(x+(j%cols)*(s+g),y-(j//cols)*(s+g),s,s,P[c][1],None,0,6)
def s06(b):
    p,c,s,f,ld=cue(0,'a big pile'),cue(0,'called a batch'),cue(1,'the words are'),cue(1,'each expert gets'),cue(1,'has to be loaded'); w=cue(1,"that's a waste")
    df,l=cue(2,'Each one reads'),cue(2,'each expert now'); u,on,go,h=cue(3,'Every machine sends'),cue(3,'is loaded once'),cue(3,'in one go'),cue(3,'fast again')
    X=lambda m:90+m*443; COL=['pink','yellow','green','purple']
    for m in range(4):
        t=.1 if m==0 else b[2]+.2+m*.3
        with al(ez(t)): box(X(m),210,412,236,NEU,P['orange'][1],3,14); text(X(m)+206,262,f'machine {m+1}',40,TX['orange'],1,an='c')
        pile_(X(m)+40,370,16,COL[m],p if m==0 else df+m*.3)
    if G_()<b[1]+.5: 
        with until(b[1]+.5):
            label(720,330,'a batch of words',c-.3,'pink',46,'l'); line([(700,315),(530,345)],TX['pink'],5,ez(c-.3),True)
            chip(850,520,220,220,.3,1.4,'orange',6); label(960,830,'graphics card',.4,'orange',44)
            for k in range(7):
                z_=lin(p+k*1.9,1.7)
                if 0<z_<1:
                    for j in range(16): box(330+z_*1060+(j%4)*36,555+(j//4)*36,30,30,P['pink'][1],None,0,5)
            label(1530,640,'fast',p+1.6,'green',56)
    for e in range(8):
        x=X(e//2)+12+(e%2)*200; 
        with al(ez(s+e*.1)): box(x,590,188,290,P['blue'][0],P['blue'][1],3,12); text(x+94,640,f'expert {e+1}',34,INK,1,an='c')
        # the bar for loading: it fills once when an expert is alone with two words, and once more for the words of all machines
        two=G_()>=on-.2; g=ez(on+e*.06,.8) if two else ez(ld+e*.12,.8)
        with al(ez(ld-.2+e*.1)): box(x+16,664,156,48,None,P['orange'][1],3,8); box(x+16,664,max(1,156*g),48,P['orange'][1],None,0,8); text(x+94,699,'loading',32,INK,1,an='c')
        for j in range(8):
            m=j//2; i=e*2+j%2; t=f-.8+i*.06 if m==0 else u+m*.55+i*.04
            sx,sy=X(m)+58+(i%8)*42,388-(i//8)*42; a=ez(t,.8)
            if a>0: box(lerp(sx-18,x+20+(j%4)*38,a),lerp(sy-18,822-(j//4)*46,a),34,34,P[COL[m]][1],None,0,6)
    with al(ez(l,.6)): [box(X(m),566,412,330,None,P['orange'][1],3,14) for m in range(4)]
    if G_()<b[2]: label(960,535,'only two words for each expert',f+.2,'red',46)
    elif G_()<u: label(960,535,'different text on every machine',df+.3,INK,46)
    else: label(960,535,'loaded once, for the words of all machines',on,'green',46)
    glow(84,655,1752,220,w-.2,'red',2); glow(84,205,1752,246,df+1,'yellow',2); glow(84,765,1752,105,go-.2,'green',2); glow(84,765,1752,105,cue(3,'But does every'),'blue',2); note('An example with 16 words on each machine, 8 experts, and one expert for each word.')

def s07(b):
    A0=[.125]*8; A1=[.62,.13,.07,.05,.04,.04,.03,.02]; f=cue(0,"The gate soon"); r=[cue(0,'picked more often'),cue(0,'learns faster'),cue(0,'gets better')]; one,two=cue(1,'One grows'),cue(1,'The other one'); z=cue(2,'When all'); q=ez(f+.4,cue(0,'even more')-f); q2=ez(cue(2,'Both of them')+1,1.8)
    V=[lerp(lerp(a,c,q),a,q2) for a,c in zip(A0,A1)]; label(90,250,'words for each expert',.2,INK,44,'l')
    line([(90,840),(890,840)],MUT,4)
    for i,v in enumerate(V):
        x=100+i*98; h=v*880*ez(.2,.6); box(x,840-h,78,h,P['red' if v>.3 else 'blue'][1],None,0,6); label(x+39,890,str(i+1),.3,INK,38)
    if G_()<b[1]+.4:
        with until(b[1]+.4):
            C=[(1400,300),(1600,640),(1200,640)]
            for (x,y),s,t in zip(C,('picked more','learns faster','gets better'),r): bx(x-160,y-50,320,100,s,'orange',42,None,t)
            for i in range(3): a,d=C[i],C[(i+1)%3]; arrow([(1470,365),(1425,640),(1250,575)][i],[(1580,575),(1375,640),(1345,365)][i],r[i]+.5 if i<2 else r[2]+.4,TX['orange'],6)
            LP=[(1400,300),(1600,640),(1200,640),(1400,300)]; [pulse(LP,r[2]+.8+k*2,r[2]+2.6+k*2,TX['yellow'],15) for k in range(2)]
    for y,t,h,s in((215,one,'penalty 1: importance','how much does each one count?'),(400,two,'penalty 2: load','how many words does each one get?')):
        with al(ez(t)): box(950,y,880,160,P['green'][0],P['green'][1],3,12); text(1390,y+66,h,44,INK,1,an='c'); text(1390,y+122,s,38,TX['green'],an='c')
    m=sum(V)/8; cv=sum((v-m)**2 for v in V)/8/m/m; top=sum((v-.125)**2 for v in A1)/8/.125**2
    with al(ez(b[2]+.2)): text(950,660,'uneven bars, high penalty' if cv>.02 else 'equal bars, no penalty',44,TX['red'] if cv>.02 else TX['green'],1); box(950,700,880,80,None,P['gray'][1],3,10); box(950,700,max(8,880*cv/top),80,P['red' if cv>.02 else 'green'][1],None,0,10)
    glow(90,700,810,150,z,'green',2); glow(940,205,900,180,one+1,'green',2); glow(940,390,900,180,two+1,'green',2); glow(90,240,110,620,cue(1,'most of the words')-.2,'red',2); label(950,850,'zero',z+1,'green',56,'l'); glow(940,205,900,366,cue(2,'Then the authors'),'green',2); note('The bars are a sketch. They are not measured.')
def s08(b):
    w=cue(0,'the busiest'); v=cue(0,'With both'); g_=ez(b[1]-.1,.9); H=lerp(190,96,g_); D=lerp(250,124,g_); Y0=lerp(320,280,g_)
    label(90,250,'words for the busiest expert, compared with the average',.2,INK,42,'l')
    hbars([('no penalties',17.80,'red',w,'17.8×'),('both penalties',1.14,'green',v,'1.14×')],y=Y0,x=450,W=1120,h=H,gap=D,size=42,vsize=50)
    a=450+1120/17.8
    with al(ez(v+1)): line([(a,Y0-8),(a,Y0+D+H+20)],INK,4,1,False,[10,9])
    s=cue(1,'This score'); label(90,602,'perplexity: how surprised is the model?',s,INK,42,'l'); label(1830,602,'lower is better',cue(1,'So lower'),'green',40,'r')
    hbars([('no penalties',39.8,'red',s+1.2,'39.8'),('both penalties',35.6,'green',s+2.2,'35.6')],y=632,x=450,W=1120,h=96,gap=124,size=42,vsize=50)
    glow(440,Y0-12,1390,H+24,w+1.4,'red',2); glow(440,Y0+D-10,460,H+20,v+1.4,'green',2); label(a+18,Y0+D+H+58,'the average',v+1.4,INK,42,'l') if G_()<b[1]-.1 else None; glow(440,745,1310,120,cue(1,'So lower')+.3,'green',3); note('A model with 256 experts. Both penalties are set to 0.1.')
D1=[(4,45.0),(32,39.7),(256,35.7),(1024,34.6),(4096,34.1)]
def ax(t=.1,lo=26,hi=50,ticks=(30,40,50)):
    Y=lambda v:lerp(775,250,(v-lo)/(hi-lo))
    with al(ez(t)):
        for v in ticks: line([(190,Y(v)),(1830,Y(v))],LINE,2); text(172,Y(v)+13,str(v),36,MUT,2,an='r')
        line([(190,775),(1830,775)],MUT,4); text(190,222,'perplexity: lower is better',38,INK,1)
    return Y
def s09(b):
    w,f,g=cue(0,'about the same work'),cue(0,'always uses four'),cue(0,'Only the number'); Y=ax(); X=[330+i*340 for i in range(5)]
    Q=[(x,Y(d[1])) for x,d in zip(X,D1)]; t=cue(1,'And with more'); curve(Q,P['blue'][1],t,4.2,8)
    for i,(x,(n,v)) in enumerate(zip(X,D1)):
        with al(ez(.5+i*.35)): text(x,828,f'{n:,}',44,TX['blue'],1,an='c')
        with al(ez(t+i*1.05)): dot(Q[i][0],Q[i][1],14,P['blue'][1]); text(x+(8 if i==0 else 0),Q[i][1]-(34 if i else 30),f'{v:.1f}',44,INK,1,an='c' if i else 'l')
        if i>0: pulse([(X[i-1],790),(x,790)],g+.6+i*.5,g+1.4+i*.5,TX['yellow'],12)
    label(960,882,'stored experts',.7,'blue',40)
    for i in range(4):
        with al(ez(f+i*.2)*(1-ez(b[1]-.3))): box(1150+i*80,350,64,64,P['blue'][1],None,0,8)
    label(620,430,'the same work for each word',w,'orange',42) if G_()<b[1] else None; pulse([(200,775),(1820,775)],.9,2.9,TX['yellow'],14); pulse([(200,775),(1820,775)],3.0,5,TX['yellow'],14)
    if G_()<b[1]: label(1305,320,'four work on each word',f,'blue',42)
    k=cue(1,'But near'); label(1520,Y(31.4),'small gain',k,'orange',48); glow(X[3]-90,Y(35)-90,520,190,k+.8,'orange',2)
    q=cue(2,'So how'); [pulse(Q,q-.2,q+2.4,TX['yellow'],15)]; note('Each model does about 8 million small calculations for each word. The text has about 829 million words.')
D2=[('none',54.5,47.0),('32',48.5,40.4),('256',42.8,35.3),('1,024',40.3,32.7),('4,096',38.9,30.9),('16,384',38.2,29.7),('65,536',38.2,28.9),('131,072',39.8,29.2)]
def s10(b):
    t,a,u,w=cue(0,'After a tenth'),cue(1,'after all'),cue(1,'The best one'),cue(2,'The largest'); Y=ax(.1,24,58,(30,40,50)); X=[290+i*205 for i in range(8)]
    for i,(x,d) in enumerate(zip(X,D2)): label(x,826,d[0],.3+i*.35,'blue' if i else 'gray',36)
    label(960,882,'stored experts',.4,'blue',40)
    p=[(x,Y(d[1])) for x,d in zip(X,D2)]; q=[(x,Y(d[2])) for x,d in zip(X,D2)]
    curve(p,P['gray'][1],t,3.4,8); curve(q[:7],P['blue'][1],a,4.6,8); curve(q[6:],P['red'][1],w,.9,8)
    label(X[1]+50,Y(50.5),'after a tenth of the text',t+.6,'gray',42,'l'); label(X[0]-20,Y(33.3),'after all of it',a+.6,'blue',42,'l')
    for i in range(8):
        with al(ez(t+i*.48,.2)): dot(*p[i],11,P['gray'][1])
        with al(ez(a+i*.65 if i<7 else w+.8,.2)): dot(*q[i],13,P['blue' if i<7 else 'red'][1])
    label(q[6][0],q[6][1]-34,'28.9',u,'blue',46); label(q[7][0],q[7][1]-34,'29.2',w+.8,'red',46); glow(X[6]-100,q[6][1]-90,200,130,u+.8,'blue',2)
    z=cue(0,'enough text')
    if G_()<t:
        with until(t-.1): [page(750+i*110,400,84,110,z-.6+i*.25,'yellow',4,i) for i in range(4)]; label(957,352,'too little text?',z,'yellow',44)
    k=cue(0,'the gain still'); glow(X[4]-40,p[5][1]-60,X[7]-X[4]+90,130,t+3.4,'gray',2); z=cue(2,'Maybe'); label(X[6]+20,Y(34.8),'too small a part?',z,'red',42,w=420); pulse(q,cue(2,'So far'),cue(2,'So far')+2.4,TX['yellow'],15)
    note('Each model does about 8 to 10 million small calculations for each word. “none” is a model of LSTM layers, without experts.')
def s11(b):
    R=[('best earlier',34.7,151,'gray',.2),('small, with experts',34.1,8.9,'blue',cue(0,'A small expert')),('large, with experts',28.0,142.7,'blue',cue(1,'With about'))]; w=cue(0,'And it does')
    label(500,262,'perplexity: lower is better',.3,INK,40,'l',600); label(1230,262,'work per word',w-.8,INK,40,'l')
    for i,(n,p,o,c,t) in enumerate(R):
        y=310+i*190; label(460,y+86,n,t,c,38,'r',335); tw_=(w if i==1 else w-.6 if i==0 else t+.8); tp=t+.3 if i<2 else cue(1,'the expert model is')
        with al(ez(t)): box(90,y-12,1740,164,None,LINE,2,14)
        box(500,y+20,480*p/34.7*ez(tp,.8),100,P[c][1],None,0,8); label(500+480*p/34.7+22,y+88,f'{p:.1f}',tp+.5,c,52,'l')
        box(1230,y+20,390*o/151*ez(tw_,.8),100,P['orange'][1],None,0,8); label(1230+390*o/151+22,y+88,f'{o:g} M',tw_+.5,'orange',48,'l',190)
    glow(1220,508,480,124,w+1,'orange',2); k=cue(1,'clearly'); glow(490,698,620,124,k,'blue',3); note('Work: million small calculations. All models read the text 10 times. After 100 times, the earlier model reached 30.6.')
def s12(b):
    h=cue(0,'higher'); e=cue(1,'The expert model'); o=cue(1,'And it does'); L=[('English to French',39.22,40.56),('English to German',24.91,26.03)]
    label(500,250,'BLEU: higher is better',cue(0,'This score'),INK,44,'l'); glow(485,200,520,70,h-.8,'yellow',3); 
    with al(ez(.1)): box(1180,215,40,40,P['gray'][1],None,0,8); text(1236,248,"Google's earlier model",36,TX['gray'],1)
    with al(ez(e)): box(1180,268,40,40,P['blue'][1],None,0,8); text(1236,301,'with experts',36,TX['blue'],1)
    for i,(n,a,v) in enumerate(L):
        y=330+i*190; label(460,y+94,n,.2+i*.3,INK,40,'r'); ta=cue(0,'It compares')+i*.7; te=e+.4+i*1.2
        with al(ez(.2+i*.3)): line([(495,y),(495,y+160)],MUT,4)
        for v_,c,t,Y in((a,'gray',ta,y+4),(v,'blue',te,y+84)): box(500,Y,1050*v_/41*ez(t,.8),70,P[c][1],None,0,8); label(500+1050*v_/41+20,Y+52,f'{v_:.2f}',t+.6,c,46,'l')
    label(460,810,'work per word',o,'orange',40,'r')
    for v_,c,t,Y in((214,'gray',o+.3,730),(85,'blue',o+1.2,810)): box(500,Y,900*v_/214*ez(t,.8),70,P[c][1],None,0,8); label(500+900*v_/214+20,Y+52,f'{v_} M',t+.5,c,46,'l')
    glow(490,800,560,90,cue(1,'less than half')+1,'blue',3); note("Google's earlier model without its last training step. With that step: 39.92 and 24.66. Work: million small calculations.")
L12=[('French → English',3.06),('German → English',3.63),('Japanese → English',4.29),('Korean → English',5.84),('Portuguese → English',3.60),('Spanish → English',3.35),('English → French',2.59),('English → German',1.38),('English → Japanese',1.68),('English → Korean',-1.79),('English → Portuguese',.55),('English → Spanish',1.96)]
def s12b(b):
    m=cue(0,'learns twelve'); t=cue(1,'On eleven'); k=cue(2,'Only English'); x0=560
    for c in(0,1):
        for i,(n,v) in enumerate(L12[c*6:c*6+6]):
            y=280+i*102; X=90+c*900; Z=X+470; tt=t+(c*6+i)*.35 if v>0 else k+.3; q=ez(tt,.6)
            with al(ez(m-.6+(c*6+i)*.2)): text(X,y+48,n,36,INK,1); line([(Z,y),(Z,y+72)],MUT,3)
            w=abs(v)*40*q; box(Z if v>0 else Z-w,y+6,w,60,P['blue' if v>0 else 'red'][1],None,0,6)
            with al(q): text(Z+(w if v>0 else 0)+18,y+50,('+' if v>0 else '−')+f'{abs(v):.2f}',42,TX['blue' if v>0 else 'red'],1)
    label(90,240,'BLEU: change against the normal shared model',.2,INK,42,'l'); glow(980,280+3*102-12,860,96,k+.6,'red',4); [glow(82,280+i*102-10,856,92,t+4.4+i*.55,'blue',1) for i in range(6)]; pulse([(1000,905),(1800,905)],cue(2,'But what'),cue(2,'But what')+2,TX['blue'],13)
def s13(b):
    C=[('expert 381','research, innovation','blue',cue(0,'For this one'),['with researchers','to innovation','technology innovations','promoting innovation']),('expert 752','an important role','green',cue(0,'This one gets'),['plays a core','plays a critical','play a leading','played a vital']),('expert 2004','speed','orange',cue(0,'And this one'),['with rapidly growing','the rapid and','the fastest','quick access'])]
    n=cue(1,'Nobody')
    for i,(e,s,c,t,L) in enumerate(C):
        x=90+i*590
        with al(ez(.1+i*.3)): box(x,206,560,680,NEU,P[c][1],4,16); text(x+280,274,e,44,TX[c],1,an='c')
        for j,l in enumerate(L):
            with al(ez(t+.2+j*.45)): box(x+30,310+j*108,500,86,P[c][0],None,0,10); text(x+280,366+j*108,'… '+l+' …',fit('… '+l+' …',470,38),INK,2,an='c')
        label(x+280,820,s,t+1.9,c,46,w=520); glow(x+20,765,520,84,n+i*.6,c,2); [glow(x+20,300,520,440,q,c,1,1.4) for q in (cue(0,'words about speed')+2.6+i*1.1,n+2.8+i*.9)]
    note('Words around the places where each expert was used most. From the translation model, English to French.')
def s14(b):
    o,a,u=cue(0,'most experts'),cue(0,'all of them'),cue(0,'The largest'); 
    if G_()<b[1]+.3:
        with until(b[1]+.3):
            for k in range(60):
                x,y=110+(k%15)*114,226+(k//15)*92; 
                with al(ez(.1+(k%15)*.05)): box(x,y,94,72,mix(P['dim'][0],P['blue'][0],ez(a+(k%15)*.05)),P['blue'][1] if G_()>a+(k%15)*.05 else P['dim'][1],2,8)
                if k in(18,41): 
                    with al(ez(o)): box(x,y,94,72,TX['blue'],None,0,8)
            label(960,650,'only a few are on, but all are stored',a+.5,'blue',48)
            for i in range(32):
                with al(ez(u+i*.04)): box(110+i*53.4,710,42,60,P['orange'][0],P['orange'][1],3,5); 
            label(960,850,'137 billion numbers, on 128 graphics cards',u+1.2,'orange',46)
            note('A sketch. The real layer has 131,072 experts.')
            pulse([(110,690),(1810,690)],u+2,u+4,TX['orange'],14); pulse([(110,690),(1810,690)],u+4.2,u+6.4,TX['orange'],14)
    if G_()>b[1]:
        label(90,262,'work done by each card, per second',b[1]+.3,INK,44,'l')
        for i,(n,v,c) in enumerate((('1,024 experts',1.14,'blue'),('4,096',1.07,'blue'),('16,384',.96,'blue'),('65,536',.72,'blue'),('131,072 experts',.30,'red'))):
            y=300+i*116; t=b[1]+.4+(4-i)*.6 if i==4 else cue(1,'than the smaller')-.6+i*.45; label(470,y+62,n,t,c,40,'r'); box(500,y,1100*v/1.14*ez(t,.8),88,P[c][1],None,0,8); label(500+1100*v/1.14+22,y+62,f'{v:.2f}',t+.6,c,50,'l')
        glow(490,754,460,108,cue(1,'The authors think')+.3,'red',3); note('In trillions of small calculations.')
def s15(b):
    g,p,l=cue(0,'a gate picks'),cue(0,'Penalties'),cue(0,'So the network'); y=HY(2)+20
    L={}
    for r in range(5):
        a=g+.6+r*1.7; q=ez(a,.25)*(1 if r==4 else 1-ez(a+1.5,.2))
        for k in SETS[r]: L[k]=max(L.get(k,0),q)
    hall('sq',L,ez(.1)); 
    with al(ez(.1)): box(330,y-60,210,130,P['green'][0],P['green'][1],4,12); text(435,y+20,'gate',48,INK,1,an='c')
    with al(ez(.1)): box(90,y-42,170,96,P['pink'][0],P['pink'][1],4,12); text(175,y+20,WS[max(0,min(4,int((G_()-g-.6)/1.7)))],44,INK,1,an='c')
    line([(270,y+5),(322,y+5)],INK,5,ez(.2),True)
    for r in range(5): [pulse([(548,y+5),(HX(k%10),HY(k//10)+20)],g+.1+r*1.7,g+.8+r*1.7,TX['green'],13) for k in SETS[r]]
    label(435,y+130,'even work',p,'orange',44); label(870,880,'stores far more',l,'blue',50); label(1530,880,'about the same work',cue(0,'and each word still'),'green',50)
