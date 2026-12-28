import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
import random
kit.FIGPRE='Paper: '
# paper colors: tan = 16-bit weights, blue = rounded weights, red = signals (activations); in charts red = AWQ
color('tan','#3A3220','#D8C27A','#E6D5A0'); color('rd','#1E3448','#8FB8DC','#A9CBEA'); color('sig','#4A1D26','#E0525F','#FF9AA3'); RD2='#D8394F'; TAN='#D8C27A'
CH=['1 Why','3.1 The 1%','3.2 The trick','3.2 The search','5 Results','5.3 Less fussy','5.4 Speed','Limits']
kit.SEC={0:'#DDE1E8',1:TX['red'],2:BL,3:TX['yellow'],4:TX['green'],5:TX['purple'],6:TX['pink'],7:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','On your own device'),'s02':(0,'Section 3.1','Rounding everything the same'),'s03':(1,'Section 3.1','Which weights matter?'),'s04':(1,'Section 3.1','Strong and weak signals'),'s05':(2,'Section 3.1','Why not just keep them?'),'s06':(2,'Section 3.2','Scale up, then round'),'s07':(2,'Section 3.2','How much to scale'),'s08':(3,'Section 3.2','Search for the best setting'),'s09':(3,'Code','One loop'),'s10':(4,'Section 5.2','Does it work?'),'s11':(5,'Section 5.3','Which sample text?'),'s12':(4,'Section 5.2','With pictures'),'s13':(6,'Section 5.4','On real devices'),'s14':(7,'Limits','Down to 2 bits'),'s15':(7,'In short','What to remember')}
FIG={'s02':'Table 1','s03':'Table 1','s04':'Figure 2b','s05':'Figure 2','s07':'Table 2','s08':'Equation 5','s10':'Table 4','s11':'Figure 8','s12':'Table 6','s13':'Figure 9','s14':'Section 5.2, Table 9'}
def laptop(x,y,w,t,c='gray',s=None,tc=INK):
    "a laptop, x,y = left top of the screen"
    h=w*.6
    with al(ez(t,.3)):
        box(x,y,w,h,P[c][0],P[c][1],5,14); box(x-w*.1,y+h+8,w*1.2,w*.07,P[c][1],None,0,10)
        if s: text(x+w/2,y+h/2+16,s,fit(s,w-40,48,1),tc,1,an='c')
def cross_(x,y,t,k=50): line([(x-k,y-k),(x+k,y+k)],RD,11,ez(t,.3)); line([(x+k,y-k),(x-k,y+k)],RD,11,ez(t+.2,.3))
def s00(b):
    title_slide(b[0],'AWQ',['Activation-aware Weight Quantization for','On-Device LLM Compression and Acceleration'],'Ji Lin, Jiaming Tang, Haotian Tang, Shang Yang, Song Han, et al.','MIT, Shanghai Jiao Tong University, NVIDIA, Tsinghua University · June 2023',[('Paper','arxiv.org/abs/2306.00978'),('Code','github.com/mit-han-lab/llm-awq')])
    laptop(1440,640,300,-1,'blue','hello!')
def s01(b):
    w,k,h,f,l,z=cue(0,'without internet'),cue(0,'If the model'),cue(1,'But these' if 0 else 'A very large'),cue(1,"doesn't even"),cue(1,'and a laptop'),cue(1,'So how')
    if G_()<b[1]-.05:
        with al(ez(.1)):
            box(160,270,1600,470,P['gray'][0],GRB,5,60); [box(260+i*380,330,260,190,P['blue'][0],BL,4,20) for i in (0,1,2,3)]; line([(90,790),(1830,790)],MUT,8); [(dot(x,755,42,GRB),dot(x,755,18,BG)) for x in (380,560,1360,1540)]
        person(760,520,58,.5,'orange'); laptop(900,520,230,.8,'blue')
        with al(ez(w)): text(1230,640,'no internet',46,TX['red'],1); cross_(1390,480,w+.1,1) if 0 else None
        with al(ez(k)): text(1015,600,'model',46,TX['green'],1,an='c')
        x=lin(.2,b[1]); [box(((i*330-x*900)%2000)-60,898,150,10,LINE,None,0,5) for i in range(6)]
        label(330,860,'your question stays here',cue(0,'And your'),'green',44,'l')
    else:
        u=1290/350; label(90,250,'memory',b[1],INK,44,'l')
        for i,(n,v,c,t,s) in enumerate((('a very large model',350,TAN,h,'350 GB'),('one server card',192,GRB,f,'192 GB'),('a laptop card',8,GN,l,'8 GB'))):
            y=290+i*170; label(90,y+72,n,t,INK,42,'l')
            with al(ez(t+.1)): L=v*u*ez(t+.1,1); box(520,y,L,110,c,None,0,8); text(520+L-20 if i==0 else 540+L,y+72,s,48,BG if i==0 else INK,1,an='r' if i==0 else 'l')
        label(960,870,'how does it fit?',z,'yellow',60); note('The large model: GPT-3 in 16 bits. The server card: the B200, named in the paper.')
_r=random.Random(4); WV=[[_r.uniform(-3.4,2.9) for _ in range(6)] for _ in range(5)]
rnd=lambda v:max(-4,min(3,round(v)))
def table(x,y,V,t,w=124,h=84,mode=0,q=0,hot=None):
    "weights as a table; q: 0 = 16 bits, 1 = rounded. hot = row that stays exact"
    for i,r in enumerate(V):
        for j,v in enumerate(r):
            o=q>.5 and i!=hot; k=P['rd' if o else 'tan']
            with al(ez(t+i*.1)): box(x+j*w,y+i*h,w-8,h-8,k[0],k[1],3,8); text(x+j*w+w/2-4,y+i*h+h/2+10,(f'{rnd(v):+d}' if o else f'{v:+.1f}').replace('-','−'),38,INK,1,an='c')
def s02(b):
    st,l3,fv,r,sm,sc,lo,w3,z=cue(0,'is normally'),cue(0,'With only'),cue(1,'only a few'),cue(1,'each weight has'),cue(1,'And every'),cue(2,'A score'),cue(2,'Lower'),cue(2,'With all'),cue(2,"But not all")
    if G_()<b[2]-.05:
        label(1290,530,'much smaller',cue(0,'the model gets'),'green',44,'l')
        label(90,250,'weights',.1,'tan',46,'l'); Q=ez(r,.01); 
        for i,r_ in enumerate(WV[:4]):
            for j,v in enumerate(r_):
                o=G_()>r+.1*(i+j); k=P['rd' if o else 'tan']
                with al(ez(.1+i*.12)): box(90+j*150,275+i*110,140,100,k[0],k[1],3,8)
        for j,v in enumerate(WV[0][:3]):
            o=G_()>r+.1*j; s=(f'{rnd(v):+d}' if o else f'{v:+.1f}').replace('-','−')
            with al(ez(.4+j*.15)): text(160+j*150,340,s,46,INK,1,an='c')
        for i in range(16):
            with al(ez(st+i*.22,.2)): box(1080+i*46,300,38,80,TAN,None,0,5)
        for i in range(3):
            with al(ez(l3+.6+i*.1,.2)): box(1080+i*46,470,38,80,BL,None,0,5)
        label(1080,280,'16 bits',st,'tan',42,'l'); label(1080,450,'3 bits',l3+.5,'rd',42,'l')
        with al(ez(fv)): line([(1080,680),(1810,680)],LINE,4); [line([(1080+i*104,645),(1080+i*104,715)],YL,6) for i in range(8)]
        for j,(u,g) in enumerate(((.18,1),(.40,3),(.79,6))): k=ez(r+.3+j*.2,.7); dot(1080+728*lerp(u,g/7,k),lerp(600,680,k),17,mix(TAN,BL,k)) if G_()>fv else None
        label(1445,780,'only 8 values left',fv+.2,'yellow',42); label(540,800,'small mistakes everywhere',sm,'red',44); pulse([(90,735),(980,735)],sm+.3,sm+2.4,TX['red'],15)
    else:
        label(90,260,'how surprised the model is by real text',sc,INK,46,'l'); label(90,330,'lower is better',lo,'yellow',46,'l')
        for i,(n,v,c,t) in enumerate((('16 bits',10.86,TAN,sc+.6),('3 bits',23.54,RD,w3))):
            y=400+i*200; label(90,y+90,n,t,INK,50,'l'); 
            with al(ez(t+.1)): L=55*v*ez(t+.1,1.2); box(330,y,L,140,c,None,0,8); text(355+L,y+90,f'{v}',56,INK,1)
        label(960,870,'all equally bad?',z,'yellow',58); note('The score is called perplexity. A model (OPT) with 6.7 billion weights, on WikiText2.')
def s03(b):
    k,r,la,s,ba,z=cue(0,'one in a hundred'),cue(1,'at random'),cue(1,'the largest'),cue(2,'the strongest'),cue(2,'That brought'),cue(2,'So what')
    H=G_()>k
    for i in range(100):
        with al(ez(.1+(i%50)*.01)): h=H and i==37; box(90+(i%50)*34.8,205+(i//50)*56,29,48,TAN if h else BL,None,0,4)
    label(960,365,'1 stays exact, 99 are rounded',k+.3,'tan',44)
    label(90,440,'score, lower is better',b[1]-1.4,INK,38,'l')
    for i,(n,v,c,t) in enumerate((('all rounded',23.54,GRB,b[1]-.9),('random',24.23,RD,r),('the largest',22.37,OR,la),('strongest signals',11.39,GN,s))):
        y=460+i*105; label(90,y+58,n,t,INK,42,'l',400)
        with al(ez(t+.1)): L=50*v*ez(t+.1,1); box(480,y,L,84,c,None,0,6); text(500+L,y+58,f'{v}',46,INK,1)
    with al(ez(ba)): line([(480+50*10.86,450),(480+50*10.86,870)],TAN,5,1,False,[12,8]); text(480+50*10.86,905,'original: 10.86',38,TX['tan'],1,an='c')
    pulse([(480,762),(1590,762)],la+1.4,la+3.6,OR,12); pulse([(480,838),(1040,838)],z,z+2,TX['yellow'],15); note('OPT with 6.7 billion weights, at 3 bits.',926)
A_=[.2,.95,.14,.32,.22]
def rows(b,ts,tw_,tm,y0=280,g=118,loud=1):
    now=min(G_(),b[2]+1.6)
    for i,a in enumerate(A_):
        y=y0+i*g; c=mix(MUT,'#E0525F',a)
        with al(ez(ts+i*.15)): 
            box(90,y,360,96,mix(BG,'#E0525F',a*.8),'#A8505C',3,10); pts=[(105+k*6,y+48-40*a*math.sin(k*.42+max(0,now-.5)*4)) for k in range(56)]; line(pts,INK if a>.9 else TX['sig'],5)
        with al(ez(tw_+i*.12)): line([(465,y+48),(590,y+48)],c,3+9*a,1,True); [box(610+j*105,y+4,95,88,P['rd'][0],P['rd'][1],3,8) for j in range(4)]
        for j in range(4):
            with al(ez(tm+i*.05)): box(610+j*105+38,y+36,20,24,RD,None,0,3)
        t=tm+1.2 if a<.9 else loud
        with al(ez(t+(0 if a>.9 else i*.12))): line([(1045,y+48),(1170,y+48)],c,3+9*a,1,True); box(1190,y+48-44*a,620*a*ez(t,.8),88*a,RD if a>.9 else GRB,None,0,6)
    G.log.append(round(now,1))
def s04(b):
    ac,wt,m,q,l,z=cue(0,'activations'),cue(0,'Each group'),cue(1,'the same small'),cue(1,'A weak'),cue(1,'A strong'),cue(2,'So why')
    rows(b,.1,wt,m,280,118,l); label(270,245,'signals',.2,'sig',44); label(270,900,'activations',ac,'sig',42,w=360); label(820,245,'weights',wt,'rd',44); label(1500,245,'mistake in the answer',q,INK,44)
    label(820,900,'same small mistake',m,'red',42,w=480); 
    with al(ez(l+.4)): text(1500,461,'loud',46,BG,1,an='c')
    label(1500,900,'quiet for the others',q+.4,MUT,42) if G_()<z else label(1500,900,'keep this one exact?',z,'yellow',46)
def s05(b):
    m,h,sa,p,z=cue(0,'mixes two'),cue(0,"it's hard"),cue(1,'AWQ stores'),cue(1,'So it has'),cue(1,'How?')
    for s,(t,ti,c) in enumerate(((.1,'keep a few exact','red'),(sa-.2,'AWQ','green'))):
        x=90+s*900
        with al(ez(t)): box(x,205,840,560,NEU,P[c][1],3,16)
        label(x+420,268,ti,t+.1,c,46)
        for i in range(5):
            hot=i==1; k='tan' if hot and s==0 else 'rd'
            for j in range(6):
                with al(ez(t+.3+i*.1)): box(x+45+j*127,300+i*88,118,78,P[k][0],P[k][1],3,8); hot and j==0 and text(x+104,352+i*88,'+0.7' if s==0 else '+1',38,INK,1,an='c')
    with al(ez(m)): box(125,378,775,97,None,TX['tan'],6,12)
    label(510,840,'two kinds of numbers: hard to build for',h,'red',42,w=830) 
    label(1410,840,'one kind of number',sa+.6,'green',42,w=800)
    with al(ez(p)): box(1025,378,775,97,None,TX['yellow'],6,12)
    pulse([(1025,490),(1800,490)],p+.4,p+2.4,TX['yellow'],15); label(1410,897,'protected, but how?',z-.6,'yellow',44)
def s06(b):
    X=(470,860,1250); a,rn,lg,tw,hf,st,r2,ab,w,cl=cue(0,"It's mult"),cue(1,'Round the'),cue(1,'makes the'),cue(2,'make the weight'),cue(2,'and the signal'),cue(2,'The answer'),cue(3,'Round it'),cue(3,'The rounding'),cue(3,'But it meets'),cue(3,'so the answer')
    for x,n,t in zip(X,('weight','signal','answer'),(.1,a,a+1)): label(x+140,240,n,t,INK,42)
    def row(y,lab,w_,s,an,T,cw,ca,off=None,to=None,co='red'):
        label(90,y+80,lab,T[0],INK,42,'l',360); bx(X[0],y,280,120,w_,cw,60,None,T[0]); label(X[0]+335,y+82,'×',T[1],MUT,56); bx(X[1],y,280,120,s,'sig',60,None,T[1]); label(X[1]+335,y+82,'=',T[2],MUT,56); bx(X[2],y,280,120,an,ca,60,None,T[2])
        if off: label(1690,y+80,off,to,co,52,w=290)
    row(265,'original','2.35','10','23.5',(.2,a,a+.9),'tan','green')
    row(415,'just rounded','2','10','20',(rn,rn+.4,rn+.9),'rd','gray','off by 3.5',lg+.3)
    row(585,'twice as large','4.7','5','23.5',(tw,hf,st),'tan','green')
    row(735,'then rounded','5','5','25',(r2,r2+.5,cl-.3),'rd','gray','off by 1.5',cl+.3,'green')
    pulse([(470,400),(1530,400)],a+1.8,a+4,TX['yellow'],13) if G_()<rn else None
    with al(ez(ab)): box(X[0]-8,407,296,136,None,TX['yellow'],5,14); box(X[0]-8,727,296,136,None,TX['yellow'],5,14)
    with al(ez(w)): box(X[1]-8,727,296,136,None,TX['sig'],6,14)
    pulse([(470,890),(1810,890)],cue(3,"You could"),cue(3,"You could")+1.8,TX['yellow'],15)
    note('A made-up example, rounded to whole numbers. The rounding mistakes are 0.35 and 0.3.')
def s07(b):
    D=[('not scaled',23.54),('1.25×',12.87),('1.5×',12.48),('2×',11.92),('4×',12.36)]; be,wo,gr,sp,ne,z=cue(0,'Twice'),cue(0,'At four'),cue(1,'in groups'),cue(1,'the steps'),cue(1,'So the neigh'),cue(1,"It's all about")
    label(90,245,'score, lower is better',.1,INK,42,'l')
    for i,(n,v) in enumerate(D):
        t=[.3,.8,1.2,be,wo][i]; h=20*v*ez(t,.8); x=100+i*178
        with al(ez(t)): box(x,790-h,150,h,GN if i==3 else RD if i==0 else OR if i==4 else BL,None,0,8); text(x+75,790-h-16,str(v),42,TX['green'] if i==3 else INK,1,an='c'); text(x+75,840,n,fit(n,172,38,1),INK,1,an='c')
    pulse([(100,880),(960,880)],wo+1,wo+3.4,OR,14)
    with al(ez(gr-.6)): box(1030,205,800,670,NEU,OR,3,16)
    label(1430,265,'one group of weights',gr-.4,'orange',42)
    for k,(y,n,step,t) in enumerate(((400,'before',96,gr),(680,'one gets much larger',220,sp-.8))):
        label(1070,y-65,n,t,INK,38,'l',700); m=7 if k==0 else 4
        with al(ez(t+.3)): line([(1070,y+40),(1790,y+40)],LINE,4); [line([(1090+i*(110 if k==0 else 220),y+8),(1090+i*(110 if k==0 else 220),y+72)],YL,6) for i in range(m)]
        V=[1130,1255,1395,1525,1680 if k==0 else 1770]
        for i,v in enumerate(V):
            with al(ez(t+.3)): dot(v,y+40,16,OR if i==4 else BL)
    label(1430,850,'wider steps, larger mistakes',ne,'red',42); pulse([(1090,785),(1750,785)],sp+.2,sp+2.4,TX['yellow'],14); pulse([(100,880),(960,880)],z,z+1.9,TX['yellow'],15)
    note('OPT with 6.7 billion weights, at 3 bits. The 1% most important channels were scaled.')
def s08(b):
    f=lambda r: .30+.62*(r-.52)**2*3.4; x0,x1=640,1800; go,sm,cm,kp,nt,z=cue(0,'It goes'),cue(1,'a small sample'),cue(1,'Then the answer'),cue(2,'The setting'),cue(2,"There's no"),cue(2,'What does')
    label(90,250,'sample text',sm,'yellow',42,'l'); page(130,280,170,200,sm,'yellow',5); bx(90,540,400,120,'one layer','rd',48,None,.1); arrow((215,490),(215,530),sm+.3); arrow((290,670),(290,730),cm-.2); label(290,785,'answer',cm,'green',46,w=300); label(290,840,'compared with the original',cm+.4,INK,34,w=400)
    [pulse([(215,480),(215,600),(290,740)],sm+.6+k*1.6,sm+2+k*1.6,TX['yellow'],14) for k in range(5) if sm+2+k*1.6<nt]
    for i in range(3):
        with al(ez(.8+i*.7)*(1-ez(b[1]-.9,.4))): box(590+i*420,540,320,120,P['rd'][0],P['rd'][1],3,12); arrow((500+i*420,600),(580+i*420,600),.8+i*.7)
    label(x0,250,'how much the answer changes',b[1]-.4,INK,42,'l'); line([(x0-10,780),(x1+10,780)],MUT,4,ez(go-.2))
    label(x0,835,'no scaling',go,MUT,40,'l'); label(x1,835,'full scaling',go+.8,MUT,40,'r')
    st=(kp-.6-sm-.4)/20
    for i in range(20):
        x=lerp(x0+25,x1-25,i/19); h=430*f(i/20); t=sm+.4+i*st; best=i==10
        with al(ez(go+.2+i*.05)): dot(x,780,8,MUT)
        with al(ez(t,.25)): box(x-23,776-h,46,h,mix(BL,GN,ez(kp+.3)) if best else BL,None,0,5)
    label(lerp(x0+25,x1-25,10/19),590,'keep this',kp+.3,'green',46); label(1220,890,'no new training',nt,'green',46); pulse([(x0,860),(x1,860)],z,z+2,TX['yellow'],14)
    note('20 settings, as in Section 5.1. The bar heights are only an illustration.')
def s09(b):
    R=[('for ratio in range(n_grid):','try every setting','yellow',cue(0,"It's a loop")),('fc.weight.mul_(scales)','scale up','blue',cue(0,'Scale')),('w_quantize_func(fc.weight.data) / scales','round, then undo the scaling','orange',cue(0,'Round them')),('out = block(x)','run the layer on the sample','purple',cue(1,'Then run')),('loss = (org_out - out).pow(2).mean()','how far from the original?','red',cue(1,'Measure')),('if loss < best_error: best_scales = scales','keep the best','green',cue(1,'And if'))]
    cur=max([i for i,r in enumerate(R) if G_()>=r[3]] or [0]); G.log.append(cur)
    with al(ez(.1)): box(90,195,1740,695,CODE,LINE,2,14)
    for i,(c,t,k,q) in enumerate(R):
        y=205+i*112; ind=0 if i==0 else 60
        with al(ez(q)):
            if i==cur: box(102,y,1716,108,CODEHL,None,0,10)
            box(102+ind,y,10,108,P[k][1],None,0,4); text(140+ind,y+47,c,38,'#F3EFF6',False,True); text(140+ind,y+93,t,34,TX[k],1)
    if G_()>R[1][3]:
        path([(1700,800),(1780,800),(1780,250),(1160,250)],R[5][3]+1,TX['yellow'],6)
        z=cue(1,'How good'); pulse([(1700,800),(1780,800),(1780,250),(1160,250)],R[5][3]+2,R[5][3]+4,TX['yellow'],15)
    note('From the authors’ code on GitHub, shortened and simplified.')
def s10(b):
    D4=[('original',5.47,TAN,.3),('rounding',5.73,GRB,cue(0,'simple rounding')),('GPTQ',5.63,BL,cue(0,'an earlier')),('AWQ',5.60,RD2,cue(0,'and AWQ all'))]; g=cue(1,'the gaps'); D3=[('original',5.47,TAN,b[1]),('rounding',6.66,GRB,b[1]+.4),('GPTQ',6.42,BL,b[1]+.8),('AWQ',6.24,RD2,b[1]+1.2)]
    for s,(D,ti,t0) in enumerate(((D4,'4 bits',.1),(D3,'3 bits',b[1]-.2))):
        x=90+s*900
        with al(ez(t0)): box(x,205,840,680,NEU,LINE,3,16); line([(x+40,810),(x+800,810)],MUT,4)
        label(x+40,268,ti,t0+.1,INK,48,'l')
        for i,(n,v,c,t) in enumerate(D):
            h=(v-5)*275*ez(t,.8); X=x+60+i*188
            with al(ez(t)): box(X,810-h,150,h,c,None,0,8); text(X+75,810-h-16,f'{v:.2f}',44,INK,1,an='c'); text(X+75,860,n,38,INK,1,an='c')
        q=cue(0,'AWQ is the closest') if s==0 else cue(1,'AWQ is still')
        with al(ez(q)): hh=(D[3][1]-5)*275; box(x+60+3*188-10,810-hh-66,170,hh+130,None,TX['yellow'],5,10)
    q=cue(1,"The authors"); pulse([(990,898),(1830,898)],q,q+2.6,TX['yellow'],13)
    note('Score on WikiText2, lower is better. Llama 2 with 7 billion weights. The bars start at 5, so the gaps look larger than they are.')
def s11(b):
    m,o,sw,bo,g,a,z=cue(0,'medical'),cue(0,'office'),cue(0,'Then the other'),cue(1,'Both'),cue(1,'GPTQ changes'),cue(1,'AWQ only'),cue(1,"A small model")
    if G_()<b[1]-.05:
        for i,(y,c1,s1,c2,s2,t1,t2) in enumerate(((270,'green','medical papers','purple','office e-mails',m,o),(590,'purple','office e-mails','green','medical papers',sw,sw+.5))):
            page(180,y,190,220,.1 if i==0 else t1,c1,6,i); label(420,y+90,'sample:',t1+.1,MUT,40,'l'); label(420,y+150,s1,t1+.2,c1,48,'l'); arrow((850,y+110),(1050,y+110),t2-.2,INK,7); page(1090,y,190,220,t2,c2,6,i+4); label(1330,y+90,'test:',t2+.1,MUT,40,'l'); label(1330,y+150,s2,t2+.2,c2,48,'l')
            pulse([(850,y+110),(1050,y+110)],t2+.4,t2+1.8,TX['yellow'],16)
    else:
        u=1100/5.2; label(90,255,'how much the score gets worse',b[1]-.2,INK,46,'l')
        for i,(n,lo,hi,c,s) in enumerate((('GPTQ',2.3,4.9,BL,'2.3 to 4.9'),('AWQ',.5,.6,RD2,'0.5 to 0.6'))):
            y=290+i*160; t=bo+i*1; label(90,y+75,n,t,INK,48,'l')
            with al(ez(t)): q=ez(t+.1,1); box(330,y,u*hi*q,115,mix(BG,c,.5),None,0,8); box(330,y,u*lo*q,115,c,None,0,8); text(360+u*hi*q,y+75,s,50,INK,1)
        for x,s,k,t in ((90,'GPTQ: changes the weights','blue',g),(990,'AWQ: measures the signals','red',a)):
            with al(ez(t)): box(x,620,840,255,NEU,P[k][1],3,16)
            label(x+420,685,s,t+.1,k,44,w=790)
        for i in range(6):
            with al(ez(g+.4+i*.08)): d=16*math.sin(max(0,min(G_()-g-.5,3))*4+i)*(1-ez(g+2.8,.6)); box(170+i*115,740+d,100,90,P['rd'][0],P['rd'][1],3,8)
        for i,v in enumerate((.3,.95,.2,.5,.35,.25)):
            with al(ez(a+.4+i*.08)): box(1070+i*115,845-110*v*ez(a+.5+i*.1,.7),100,110*v*ez(a+.5+i*.1,.7),P['sig'][1],None,0,6)
        G.log.append(round(min(G_(),g+4),1)); pulse([(990,895),(1830,895)],z,z+1.8,TX['yellow'],14); note('Two runs for each method. OPT with 6.7 billion weights, at 3 bits.')
def s12(b):
    d,l,a,z=cue(0,'describes'),cue(0,'every method'),cue(0,'and AWQ'),cue(1,'What if')
    with al(ez(.1)):
        box(90,215,380,250,P['blue'][0],BL,4,10); box(94,390,372,71,'#8A7340',None,0,6); dot(400,275,28,YL); box(210,335,110,50,OR,None,0,14); dot(338,325,26,OR); [line([(225+i*26,385),(218+i*30,415)],OR,9) for i in range(4)]; line([(212,340),(185,315)],OR,9)
    arrow((490,340),(610,340),.6); bx(630,265,360,150,'model','rd',52,None,.7); arrow((1005,340),(1125,340),d); bx(1145,265,685,150,'a dog runs on a beach','green',50,None,d+.3)
    label(90,560,'quality lost, less is better',l,INK,44,'l')
    for i,(n,v,c,t) in enumerate((('rounding',4.57,GRB,l+.3),('GPTQ',6.72,BL,l+.9),('AWQ',1.17,RD2,a))):
        y=590+i*102; label(90,y+58,n,t,INK,44,'l')
        with al(ez(t+.1)): L=150*v*ez(t+.1,1); box(350,y,L,84,c,None,0,6); text(372+L,y+58,f'{v}',46,INK,1)
    pulse([(350,897),(1830,897)],z+.1,z+2,TX['yellow'],14)
    page(1640,660,130,150,cue(1,'a sample')-.2,'yellow',4); label(1705,865,'sample?',cue(1,'a sample'),'yellow',44); note('OpenFlamingo-9B, scores for photo captions (COCO), with 32 examples shown first. The picture and its caption are made up.')
def s13(b):
    t_,d,o,l,f,r,z=cue(0,'called TinyChat'),cue(0,'On a desktop'),cue(0,'On a small'),cue(1,'And on a laptop'),cue(1,'this larger'),cue(1,'With 4 bits'),cue(1,"And the authors")
    label(90,250,'words a second',d-.1,INK,44,'l'); label(800,250,'16 bits',d+.2,MUT,42,'l'); label(1050,250,'4 bits, AWQ and TinyChat',d+.6,'red',42,'l'); u=1000/194
    if G_()<d-.05:
        bx(760,430,480,190,'program' if G_()<t_ else 'TinyChat','red' if G_()>t_ else 'gray',56,None,.1); line([(200,525),(740,525)],LINE,4); arrow((1255,525),(1420,525),t_+.3)
        for i in range(40):
            q=lin(.5+i*.4,1.8)
            if 0<q<1 and 2.3+i*.4<d: box(200+500*q,508,34,34,BL,None,0,5)
        laptop(1450,430,280,t_+.5,'blue','fast?' if 0 else None)
    for i,(n,s,a,v,t,t2) in enumerate((('desktop card','RTX 4090',52,194,d,d+1),('small computer','Jetson Orin',11,39,o,o+.8),('laptop card','RTX 4070, 8 GB',0,33,l,r))):
        y=290+i*200; label(90,y+68,n,t,INK,46,'l'); label(90,y+118,s,t+.1,MUT,36,'l')
        if a:
            with al(ez(t+.3)): box(560,y,a*u*ez(t+.3,.8),72,GRB,None,0,6); text(585+a*u,y+52,str(a),44,INK,1)
        else: label(560,y+52,'too big for its memory',f,'red',46,'l')
        with al(ez(t2)): box(560,y+82,v*u*ez(t2,1),72,RD2,None,0,6); text(585+v*u,y+134,str(v),44,INK,1)
    pulse([(560,785),(1400,785)],f+1.4,f+3.8,TX['red'],13) if G_()<r else None
    laptop(1500,680,200,r+.2,'blue','it runs',TX['green']); pulse([(560,870),(1400,870)],z,z+2,TX['yellow'],15)
    note('Counted in tokens: words or parts of words. Llama 2 with 7 billion weights, on the laptop with 13 billion.')
def s14(b):
    s,t,w=cue(0,'Simple'),cue(0,'AWQ and GPTQ'),cue(0,'But the')
    label(90,255,'score at 2 bits, lower is better',.1,INK,46,'l')
    for i,(n,v,c,q,st) in enumerate((('original, 16 bits',10.86,TAN,.4,'10.86'),('simple rounding',30,RD,s,'7,622'),('GPTQ alone',16.65,BL,t+.2,'16.65'),('AWQ and GPTQ',15.71,RD2,t+1.2,'15.71'))):
        y=290+i*140; label(90,y+68,n,q,INK,44,'l',420)
        with al(ez(q+.1)): L=min(1100,46*v)*ez(q+.1,1.1); box(530,y,L,100,c,None,0,8); text(552+L,y+68,st,48,INK,1)
    with al(ez(s+1.2)): [line([(1420+k*28,425),(1395+k*28,535)],BG,12) for k in range(2)]
    pulse([(530,897),(1250,897)],w+1.3,w+3.7,TX['yellow'],13)
    with al(ez(w)): box(530+46*10.86,710,46*(15.71-10.86),100,None,TX['yellow'],6,8)
    label(530+46*13.3,870,'clearly worse',w+.3,'yellow',46); note('OPT with 6.7 billion weights, on WikiText2. The bar for simple rounding is cut: it would be hundreds of times longer.')
def s15(b):
    s,u,d,q,tr=cue(0,'a strong signal'),cue(0,'scales those'),cue(0,'and scales'),cue(1,'about a quarter'),cue(1,'And it can')
    a=lerp(.95,.45,ez(d,1)); 
    with al(ez(.1)): box(90,250,420,170,P['sig'][0],P['sig'][1],3,12); line([(105+k*6.9,335-75*a*math.sin(k*.42+min(G_(),b[1]+3)*4)) for k in range(57)],INK,7)
    G.log.append(round(min(G_(),b[1]+3),1)); label(300,475,'strong signal',s,'sig',44)
    label(585,350,'×',.4,MUT,60); g=lerp(1,1.45,ez(u,1)); 
    with al(ez(.4)): box(800-90*g,335-60*g,180*g,120*g,P['rd'][0],P['rd'][1],4,12); text(800,352,'weight',44,INK,1,an='c')
    label(800,475,'scaled up, then rounded',u+.4,'rd',42,w=560); label(1010,350,'=',.6,MUT,60); bx(1090,265,420,140,'good answer','green',52,None,d+.8)
    label(90,600,'memory',q-.4,INK,44,'l'); label(90,680,'16 bits',q-.2,'tan',40,'l'); label(90,800,'4 bits',q+.1,'red',40,'l')
    with al(ez(q-.2)): box(270,630,900,80,TAN,None,0,8)
    with al(ez(q+.1)): box(270,750,225*ez(q+.1),80,RD2,None,0,8)
    person(1330,700,54,tr,'orange'); laptop(1470,650,260,tr+.2,'blue','hello!',TX['green'])
