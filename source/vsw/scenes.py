import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# words = pink, experts and Switch = blue, router = green, normal model = gray, two experts per word = purple, waste and traffic = orange, trouble = red
kit.FIGPRE=''
color('dim','#1D2129','#4A5160','#77808E')
CH=['1 Idea','2 Routing','2.2 Seats','2.3 Race','2.4 Stable','3 Scaling','4 Results','5 Machines','8 Open']
kit.SEC={0:'#DDE1E8',1:TX['blue'],2:TX['green'],3:TX['orange'],4:TX['purple'],5:TX['blue'],6:TX['pink'],7:TX['yellow'],8:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Sections 1, 2','More parameters, same work'),'s02':(1,'Section 2','One expert for each word'),'s03':(1,'Section 2.1','Is one expert enough?'),'s04':(2,'Section 2.2','A fixed number of seats'),'s05':(2,'Section 2.2','Keeping it even'),'s05b':(2,'Appendix F','The penalty in code'),'s06':(3,'Section 2.3','A race to the same quality'),'s07':(4,'Section 2.4','Long numbers, only where needed'),'s07b':(4,'Section 2.4','A gentle start, and careful practice'),
's08':(5,'Section 3.1','More experts, fewer mistakes'),'s09':(5,'Sections 3.2, 3.3','Faster on the clock'),'s10':(6,'Section 4.1','Real tasks'),'s11':(6,'Section 4.2','Teaching a small model'),'s12':(6,'Section 4.3','A hundred and one languages'),'s13':(7,'Section 5.1','A full copy on each machine'),'s13b':(7,'Section 5.2','One layer, cut into slices'),'s13c':(7,'Sections 5.4, 5.5','One expert on each machine'),'s14':(7,'Section 5.6','Over a trillion parameters'),'s15':(8,'Sections 7, 8','Still open'),'s16':(8,'In short','What to remember')}
FIG={'s02':'Paper: Figure 2','s03':'Drawn from Section 2.1','s04':'Paper: Figure 3','s05':'Drawn from Equations 4 to 6','s05b':'Paper: Figure 14','s06':'Paper: Table 1','s07':'Paper: Table 2','s07b':'Paper: Tables 3 and 4','s08':'Paper: Figure 4, left','s09':'Paper: Figures 5 and 6','s10':'Paper: Table 5','s11':'Paper: Tables 6 and 7','s12':'Paper: Figures 7 and 8','s13':'Drawn from Section 5.1','s13b':'Drawn from Section 5.2','s13c':'Drawn from Sections 5.4, 5.5','s14':'Paper: Table 9'}
def glow(x,y,w,h,t,c='yellow',n=2,d=1.2):
    "a frame that lights up n times and goes away: look here"
    q=lin(t,n*d); a=math.sin(q*n*math.pi)**2 if 0<q<1 else 0
    if a>0:
        with al(a): box(x,y,w,h,None,TX[c],6,14)
def dude(cx,cy,r,c): dot(cx,cy-r*.75,r,P[c][1]); box(cx-r*1.7,cy+r*.55,r*3.4,r*1.45,P[c][1],None,0,r*.7)
def along(pts,q):
    L=[math.dist(a,b) for a,b in zip(pts,pts[1:])]; r=sum(L)*q
    for a,b,l in zip(pts,pts[1:],L):
        if r<=l and l: return (lerp(a[0],b[0],r/l),lerp(a[1],b[1],r/l))
        r-=l
    return pts[-1]
def s00(b): title_slide(b[0],'Switch Transformers',['Scaling to Trillion Parameter Models','with Simple and Efficient Sparsity'],'William Fedus, Barret Zoph, Noam Shazeer','Google · January 2021',[('Paper','arxiv.org/abs/2101.03961'),('Code','github.com/tensorflow/mesh')])
KX=lambda i:90+i*293
def counter(i,t,on=0,name=None):
    x=KX(i)
    with al(ez(t)):
        dude(x+137,262,28,'blue'); box(x,330,275,96,mix(P['blue'][0],P['blue'][1],.6*on),P['blue'][1],4,10); text(x+137,392,name or f'counter {i+1}',40,INK,1,an='c')
def s01(b):
    h,s,m,v=cue(0,'a helper'),cue(0,'sends you'),cue(0,'more counters'),cue(0,'But your visit')
    if G_()<b[1]+.3:
        with until(b[1]+.3):
            for i in range(6): counter(i,.1+i*.15 if i<3 else m+.2+(i-3)*.35,ez(s+.9)*(1-ez(v-.5)) if i==1 else ez(v+1.5) if i==4 else 0)
            with al(ez(h)): dude(960,650,40,'green'); text(960,790,'helper at the door',42,TX['green'],1,an='c')
            for t0,k in((s-.4,1),(v,4)):
                q=ez(t0,1.9)
                if q>0 and (k==4 or G_()<v): x,y=along([(200,650),(860,650),(KX(k)+137,480)],q); dude(x,y,30,'pink')
            if G_()<s-.4:
                with al(ez(.4)): dude(200,650,30,'pink'); text(200,790,'you',42,TX['pink'],1,an='c')
    if G_()>b[1]:
        e=cue(1,'Every word'); l=cue(1,'So a larger'); w=cue(2,'Then a model'); z=cue(2,'for the same'); sp=ez(b[2]+.3,.6); W=lerp(860,1740,ez(l,.9))
        with al(ez(b[1]+.2)*(1-sp)): box(90,250,W,176,P['gray'][1],None,0,14); text(90+W/2,355,'all parameters',48,INK,1,an='c')
        if sp>0:
            with al(sp):
                for i in range(6):
                    on=ez(w+.9) if i==4 else 0
                    with al(ez(b[2]+.3) if i<3 else ez(w+(i-3)*.35)): box(KX(i),250,275,176,mix(P['blue'][0],P['blue'][1],.6*on),P['blue'][1],4,12); text(KX(i)+137,355,f'part {i+1}',44,INK,1,an='c')
        with al(ez(e-.3)): box(410,590,240,100,P['pink'][0],P['pink'][1],4,12); text(530,655,'word',46,INK,1,an='c')
        if G_()<b[2]:
            for k in range(3): 
                X=90+W*(k+.5)/3; arrow((530,582),(X,438),e+k*.15,TX['pink'],6)
            for r in range(5): [pulse([(530,582),(90+W*(k+.5)/3,438)],e+1+r*1.7,e+2+r*1.7,TX['pink'],14) for k in range(3)]
        else: arrow((530,582),(KX(4)+137,438),w+.7,TX['pink'],6); [pulse([(530,582),(KX(4)+137,438)],w+1.4+r*1.7,w+2.5+r*1.7,TX['pink'],14) for r in range(3)]
        text(90,842,'work per word',44,INK,1); L_=(lerp(620,1255,ez(l+.4,.9)) if G_()<b[2] else lerp(1255,209,ez(z-.2,.9))); box(480,800,L_*ez(e,.8),64,P['gray' if G_()<z-.2 else 'blue'][1],None,0,8); note('A sketch, not measured.')
def s02(b):
    a,n=cue(0,'First comes'),cue(0,'a small network'); w=cue(1,'several of'); r=cue(1,'A router'); g=cue(1,'sends it'); m=cue(2,'is multiplied'); l=cue(2,"That's how"); q=ez(w-.6,.5)
    for k,(wd,cx,pick,p) in enumerate((('more',500,1,'0.65'),('parameters',1420,0,'0.8'))):
        x0=cx-398; px=x0+pick*203+94
        with al(ez(.1+k*.3)): box(cx-150,846,300,74,P['pink'][0],P['pink'][1],3,12); text(cx,897,wd,42,INK,1,an='c')
        arrow((cx,840),(cx,808),a-.2,INK,4); arrow((cx,724),(cx,676),(n-.4) if G_()<w-.6 else r-.2,INK,4)
        with al(ez(n-.1)*(1-q)): box(cx-200,560,400,106,P['gray'][0],P['gray'][1],4,12); text(cx,628,'small network',44,INK,1,an='c')
        if q>0:
            for i in range(4):
                on=ez(g+.7+k*.6) if i==pick else 0
                with al(ez(w-.3+i*.2+k*.4)): box(x0+i*203,400,188,96,mix(P['blue'][0],P['blue'][1],.6*on),P['blue'][1],3+2*on,10); text(x0+i*203+94,462,f'expert {i+1}',36,INK,1,an='c')
            bx(cx-110,590,220,80,'router','green',42,None,r+k*.3)
            path([(cx,584),(cx,545),(px,545),(px,505)],g+k*.6,TX['pink'],6); [pulse([(cx,630),(cx,545),(px,545),(px,505)],g+1.4+k*.6+i*1.6,g+2.7+k*.6+i*1.6,TX['pink'],14) for i in range(3)]
            path([(cx+116,630),(cx+412,630),(cx+412,335),(px+34,335)],m-.2+k*.5,TX['green'],5); label(cx+396,392 if 0 else 312,p,m+.7+k*.5,'green',44,'r')
            line([(px,394),(px,365)],TX['blue'],5,ez(m)); 
            with al(ez(m)): dot(px,335,28,INK); dot(px,335,24,BG); text(px,352,'×',46,INK,1,an='c')
            line([(px,302),(px,226)],TX['blue'],5,ez(m+1+k*.5),True); label(px+30,258,'answer',m+1.2+k*.5,'blue',40,'l')
            [pulse([(cx+116,630),(cx+412,630),(cx+412,335),(px+34,335)],l+i*1.8,l+1.6+i*1.8,TX['green'],13) for i in range(3)]
    if G_()<w:
        with until(w-.1): [(arrow((cx,552),(cx,330),n+.5+k*.2,INK,4),label(cx,290,'to the next part',n+.8+k*.2,'gray',42)) for k,cx in enumerate((500,1420))]
    with al(ez(a)): box(102,730,1716,72,P['yellow'][0],P['yellow'][1],3,12); text(960,781,'attention',42,INK,1,an='c')
    [pulse([(500,766),(1420,766)],a+.8+i*1.5,a+2.1+i*1.5,TX['yellow'],14) for i in range(2)]; text(90,900,'some steps left out',24,MUT)
def s03(b):
    e,c=cue(0,"Earlier work sent"),cue(0,'has to compare'); o,q=cue(1,'tries just one'),cue(1,'the quality'); A=[cue(1,'The router has'),cue(1,'each expert needs'),cue(1,'less data')]
    for k,(x0,t,col,ti,on) in enumerate(((90,.1,'purple','two experts for each word',(1,2)),(1000,b[1],'blue','one expert for each word',(1,)))):
        label(x0+415,250,ti,t+.1,col,44)
        for i in range(4):
            u=ez((e+.8 if k==0 else o+.4)+on.index(i)*.3) if i in on else 0
            with al(ez(t+.2+i*.1)): box(x0+i*209,300,196,100,mix(P[col][0],P[col][1],.55*u),P[col][1] if u>0 else P['dim'][1],3,10); text(x0+i*209+98,364,f'expert {i+1}',36,INK,1,an='c')
        with al(ez(t+.5)): box(x0+305,560,220,90,P['pink'][0],P['pink'][1],4,12); text(x0+415,620,'word',44,INK,1,an='c')
        for i in on:
            s=(e+.4 if k==0 else o); arrow((x0+415,552),(x0+i*209+98,410),s,TX['pink'],6); [pulse([(x0+415,552),(x0+i*209+98,410)],s+1+j*2.2,s+2.1+j*2.2,TX['pink'],13) for j in range(6 if k==0 else 3)]; [glow(90+i*590-6,724,572,132,z+.9,'green',1) for i,z in enumerate((cue(1,'The router has'),cue(1,'each expert needs'),cue(1,'less data')))] if k==1 else None
    if G_()>c-.2 and G_()<b[1]: glow(290,290,428,120,c,'purple',3)
    label(1415,698,'the quality stays good',q,'green',42) if G_()>q else None
    for i,(s,t) in enumerate(zip(('router: less to do','expert: less space','less data to send'),A)): bx(90+i*590,730,560,120,s,'green',44,None,t)
    z=cue(2,'too many'); glow(1199,290,216,120,z-.3,'red',2,1)
WD=['a','robot','lifts','six','big','boxes']; WANT=[1,0,0,0,1,2]
def s04(b):
    s,t0=cue(0,'every expert has'),cue(0,'For six'); n,o,k=cue(1,'Now three'),cue(1,'One of them'),cue(1,'So it skips'); p,f,e=cue(2,'With one spare'),cue(2,'every word fits'),cue(2,'But empty')
    X=lambda i:250+i*530; SX=lambda i,j:X(i)+27+j*155
    for i in range(3):
        with al(ez(.1+i*.3)): box(X(i),310,500,250,P['blue'][0],P['blue'][1],3,14); text(X(i)+250,368,f'expert {i+1}',44,TX['blue'],1,an='c')
        for j in range(3):
            with al(ez(s+i*.3+j*.15) if j<2 else ez(p+i*.35)): box(SX(i,j),395,140,130,BG,P['gray' if j<2 else 'green'][1],3,10,[9,8])
    cnt=[0]*3; full=[]
    for i,(w,e_) in enumerate(zip(WD,WANT)):
        j=cnt[e_]; cnt[e_]+=1; x0,y0=330+i*220,700; tx,ty=SX(e_,j)+5,400
        skip=(e_==0 and j==2); t=(b[1]-.2 if e_ else n+.4+j*.5); 
        if skip:
            x,y=along([(x0,y0),(X(0)+30,600),(95,600),(95,225)],ez(n+1.4,.8)*.36+ez(k,1.4)*.64) if G_()<p+.3 else along([(95,225),(95,600),(X(0)+337,600),(tx,ty)],ez(f-1,1.3)); w_=130
        else: q=ez(t if e_==0 else n-1.0+i*.12,.9); x,y=lerp(x0,tx,q),lerp(y0,ty,q)
        c='red' if skip and G_()>o and G_()<f else 'pink'
        with al(ez(t0+i*.2)): box(x,y,130,120,P[c][0],P[c][1],4,10); text(x+65,y+74,w,fit(w,112,40,1),INK,1,an='c')
    if G_()<p+.2: label(250,268,'no seat: it skips the layer',k+.3,'red',44,'l')
    if G_()>p: label(1010,268,'one spare seat for each expert',p+.2,'green',44); label(1010,700,'empty seats waste memory and work',e+.4,'orange',46); [glow(SX(i,2)-6,388,152,144,e+i_*1.3,'orange',1) for i in(1,2) for i_ in range(3)]; glow(SX(2,1)-6,388,152,144,e+.4,'orange',3)
    note('An example, like Figure 3.')
def s05(b):
    g,w=cue(0,'the share of words'),cue(0,'the share that'); m,ev,cr=cue(1,'Both are'),cue(1,'spread evenly'),cue(1,'When one expert'); q=ez(cr+.2,1.4)
    F=[lerp(.25,c,q) for c in(.7,.1,.1,.1)]; R=[lerp(.25,c,q) for c in(.6,.15,.15,.1)]
    for k,(V,c,x0,t,ti) in enumerate(((F,'pink',150,g,'share of words it got'),(R,'green',1090,w,'share the router wanted'))):
        label(x0+320,250,ti,t,c,44); line([(x0-20,650),(x0+660,650)],MUT,4,ez(.1+k*.2))
        for i,v in enumerate(V): h=v*500*ez(t+.3+i*.15,.6); box(x0+i*165,650-h,140,h,P[c][1],None,0,8); label(x0+i*165+70,700,f'{i+1}',.2+k*1.2+i*.3,INK,40)
    label(960,730,'experts',.6,'blue',40); label(960,500,'×',m,INK,90)
    L=4*sum(a*c for a,c in zip(F,R)); col='green' if q<.5 else 'red'
    with al(ez(m+.8)): text(380,842,'penalty',50,INK,1,an='r'); box(420,795,1240,72,None,P['gray'][1],3,10); box(420,795,1240*L/2*ez(m+.8,.8),72,P[col][1],None,0,10)
    label(1690,846,'low' if q<.5 else 'high',ev if q<.5 else cr+.8,col,50,'l'); glow(410,785,660,92,ev+.4,'green',2); glow(140,287,160,373,cr+1,'red',2); glow(1080,337,160,323,cr+1.6,'red',2); [pulse([(960,560),(960,785)],m+1.2+i*1.5,m+2.4+i*1.5,TX['yellow'],14) for i in range(2)]
    note('A sketch with four experts.')
CODE_=[('density_1 = mtf.reduce_mean(',0),('    expert_mask,',0),('    reduced_dim=tokens_per_core)',0),('',0),('density_1_proxy = mtf.reduce_mean(',1),('    router_probs,',1),('    reduced_dim=tokens_per_core)',1),('',1),('loss = mtf.reduce_mean(',2),('    density_1_proxy * density_1)',2),('    * (num_experts ^ 2)',2)]
def s05b(b):
    T_=[cue(0,'The first one'),cue(0,'The second one'),cue(1,'The last step')]; now=max([i for i,t in enumerate(T_) if G_()>=t],default=-1); end=cue(1,"With that")
    with al(ez(.1)): box(90,205,1000,690,CODE,GRB,2,14)
    for i,(s,k) in enumerate(CODE_):
        if not s: continue
        first=[j for j,(z,q) in enumerate(CODE_) if q==k and z].index(i); a=ez(T_[k]+first*.6)
        with al(a*(1 if k==now or G_()>end else .55)): text(128,278+i*56,s,33,'#F3EFF6',False,True)
        if k==now and G_()<end:
            with al(a): box(102,278+i*56-36,8,48,TX['yellow'],None,0,3)
    F=(.7,.1,.1,.1); R=(.6,.15,.15,.1)
    for k,(V,c,ti,y) in enumerate(((F,'pink','got',420),(R,'green','wanted',620),([a*c for a,c in zip(F,R)],'red','multiplied',820))):
        label(1160,y-40,ti,.1 if k==9 else T_[k]+.3,c,42,'l',300); line([(1410,y),(1820,y)],MUT,4,ez(.2+k*.1))
        for i,v in enumerate(V): h=v*200*ez(T_[k]+.6+i*.15,.6); box(1420+i*102,y-h,86,h,P[c][1],None,0,6)
    glow(84,199,1012,702,end+.2,'yellow',2); glow(1409,269,108,160,T_[0]+2.4,'pink',2); glow(1409,489,108,140,T_[1]+2.4,'green',2); label(1460,250,'one crowded expert',.3,INK,40); note("The paper's own code for the penalty, without its comments. The bars are a sketch.")
def s06(b):
    R=[('normal model',131.1,'gray',cue(0,'The normal'),'131 hours'),('two experts per word',68.7,'purple',cue(0,'The model with two'),'69'),('one expert per word',62.8,'blue',cue(1,'With one'),'63')]
    label(560,262,'training time to the same quality',.2,INK,44,'l')
    for i,(n,v,c,t,s) in enumerate(R):
        y=310+i*180; label(520,y+82,n,.3+i*.3,c,42,'r',430); line([(545,y-5),(545,y+135)],MUT,4,ez(.3+i*.3)); W=960*v/131.1; box(550,y,W*ez(t,1.6),130,P[c][1],None,0,8); label(550+W+22,y+84,s,t+1.3,c,50,'l')
        glow(540,y-10,W+18,150,t+2.4,c,2)
    z=cue(1,'But does'); glow(540,660,478,150,z,'red',2); note('T5-Large, MoE-Base with its best setting, and Switch-Base. The same 32 processors for all.')
def s07(b):
    s,l=cue(0,'Short numbers'),cue(0,'but not exact'); A=[cue(1,'With long'),cue(1,'With short'),cue(2,'So only')]; V=[cue(1,'but slow'),cue(1,"it's fast"),cue(2,'training is fast')]; Z=[cue(1,'training is stable'),cue(1,'but it falls'),cue(2,"it's stable")]
    if G_()<b[1]+.3:
        with until(b[1]+.3):
            r=cue(0,'One reason')
            if G_()<r:
                with until(r-.1): arrow((400,700),(400,250),.2,MUT,5); arrow((400,700),(1540,700),.3,MUT,5); label(380,300,'quality',.4,'gray',40,'r'); curve([(420,670),(600,520),(800,400),(980,330),(1040,650),(1200,664)],P['red'][1],.6,2.6,9); note('The curve is a sketch, not measured.')
            bx(200,380,700,160,'3.14159265','purple',72,None,r); label(550,340,'long number',r,'purple',46); bx(1240,380,380,160,'3.14','orange',72,None,s-.2); label(1430,340,'short number',s-.2,'orange',46); arrow((920,460),(1215,460),s-.4,INK,6)
            label(1430,620,'fast, but not exact',s+.8,'orange',46); [pulse([(1130+0*k,680),(1730,680)],s+1+k*1,s+1.9+k*1,TX['orange'],14) for k in range(4)]; line([(200,760),(1720,760)],LINE,4,ez(.1)); [pulse([(200,760),(1720,760)],.4+k*1.9,2.2+k*1.9,TX['red'],14) for k in range(2)]; label(960,840,'large expert models can fall apart',.6,'red',44)
    if G_()>b[1]:
        for x,h in((420,'router'),(720,'the rest'),(1130,'speed')): label(x,250,h,b[1]+.3,INK,42)
        for i,(r,q,v,ok) in enumerate((('long','long',1160,1),('short','short',1390,0),('long','short',1390,1))):
            y=290+i*200; t=A[i]
            with al(ez(b[1]+.2)): box(90,y,1740,176,NEU,LINE,2,14); text(180,y+106,f'{i+1}',50,MUT,1,an='c')
            bx(300,y+36,240,104,r,'purple' if r=='long' else 'orange',46,None,t); bx(600,y+36,240,104,q,'purple' if q=='long' else 'orange',46,None,t+.3)
            w=300*v/1390; box(980,y+36,w*ez(V[i],.8),104,P['blue'][1],None,0,8); label(980+w+18,y+106,str(v),V[i]+.5,'blue',46,'l')
            label(1610,y+106,'stable' if ok else 'fell apart',Z[i],'green' if ok else 'err',46); glow(84,y-6,1752,188,Z[i]+.8,'green' if ok else 'err',2)
        note('Speed: examples per second. The paper calls the long numbers float32 and the short ones bfloat16.')
def s07b(b):
    r,s,o=cue(0,'random numbers'),cue(0,'If they'),cue(0,'each run'); p,h,f=cue(1,'practices'),cue(1,'by heart'),cue(1,'So parts')
    with al(ez(.1)): box(90,205,850,690,NEU,P['purple'][1],3,16); text(515,268,'starting numbers',44,TX['purple'],1,an='c')
    Y=lambda v:lerp(790,410,(v+4.4)/2)
    label(515,330,'quality after a short training',.5,INK,38); arrow((150,790),(150,400),.8,MUT,5); label(180,430,'better',1.1,'gray',36,'l')
    for x,m,sd,c,n,t in((390,-3.60,.68,'gray','usual',r+.4),(690,-2.72,.01,'purple','ten times smaller',s)):
        with al(ez(t)): line([(x,Y(m-sd)),(x,Y(m+sd))],P[c][1],16); dot(x,Y(m),20,TX[c]); 
        label(x,860,n,t,c,40,w=390)
    label(420,Y(-3.3),'very different runs',r+1.4,'gray',36,'l',w=300); label(690,Y(-2.72)-50,'almost the same',o,'purple',36); [glow(620,Y(-2.72)-32,140,64,o+.6+i*1.3,'purple',1) for i in range(2)]
    with al(.4*ez(.4)): box(980,205,850,690,None,LINE,3,16)
    with al(ez(b[1])): box(980,205,850,690,NEU,P['blue'][1],3,16); text(1405,268,'practice on small tasks',44,TX['blue'],1,an='c')
    R=random.Random(4)
    for k,(x,c,n,off,s_) in enumerate(((1030,'gray','other parts',4,'10% off'),(1430,'blue','experts',16,'40% off'))):
        O=[set(R.sample(range(40),off)) for _ in range(6)]; label(x+175,340,n,p+k*.3,c,42); i_=max(0,min(5,int((G_()-f)/1.5)))
        for i in range(40):
            z=i in O[i_] and G_()>f
            with al(ez(p+k*.3)): box(x+(i%5)*71,370+(i//5)*52,62,44,P['dim'][0] if z else P[c][1],P['dim'][1] if z else None,2,6)
        label(x+175,850,s_,f+.6+k*.6,c,44)
    [glow(1420,360,370,430,h-.4+i*1.4,'red',1) for i in range(2)]; glow(980,205,850,690,b[1]+1.6,'blue',2,1.4); glow(1420,360,370,430,f+1.4,'blue',3,1.4)
    note('Left: average and spread of three runs. Right: which parts are off changes all the time.')
def s08(b):
    D=[6.0,5.88,5.70,5.50,5.29,5.13,5.02,4.92,4.85]; Y=lambda v:lerp(775,250,(v-4.6)/1.55); X=[270+i*187 for i in range(9)]; w,g,e=cue(0,'the same work'),cue(0,'From one point'),cue(0,'And the error'); n,m=cue(1,'Near the end'),cue(1,'more traffic')
    with al(ez(.1)):
        for v in(5,5.5,6): line([(190,Y(v)),(1830,Y(v))],LINE,2); text(172,Y(v)+13,f'{v:.1f}',36,MUT,2,an='r')
        line([(190,775),(1830,775)],MUT,4); text(190,232,'error: lower is better',40,INK,1)
    Q=[(x,Y(v)) for x,v in zip(X,D)]; label(1200,345,'same work per word',w,'blue',44); pulse([(200,775),(1820,775)],w+.3,w+2.6,TX['yellow'],14)
    for i,(x,y) in enumerate(Q):
        label(x,830,str(2**i),g+i*.25,'gray' if i==0 else 'blue',42)
        with al(ez(e-.3+i*.35)): dot(x,y,14,P['gray' if i==0 else 'blue'][1])
    label(960,888,'number of experts',g+.4,'blue',40); curve(Q,P['blue'][1],e-.3,3,8); glow(X[6]-50,Y(5.02)-60,470,170,n+.3,'orange',2); label(X[7],Y(5.02)-90,'smaller steps',n+.2,'orange',44); label(1200,440-20,'more traffic',m,'orange',44); [pulse([(900,480),(1500,480)] if i%2 else [(1500,480),(900,480)],m+.3+i*.8,m+1.3+i*.8,TX['orange'],14) for i in range(4)]
    note('Values read off Figure 4. “1” is T5-Base, the normal model.')
def s09(b):
    A=[('normal model',7,'gray',.4),('64 experts',1,'blue',cue(0,"The model with 64"))]; B=[('larger normal model',2.5,'gray',b[1]+.2),('64 experts',1,'blue',cue(1,'The expert model'))]
    label(560,250,'training time to the same quality',.2,INK,44,'l')
    for y0,R,mx,m,t in((285,A,7,'7× faster',cue(0,'about a seventh')),(605,B,2.5,'2.5× faster',cue(1,'more than twice'))):
        for i,(n,v,c,q) in enumerate(R): 
            y=y0+i*130; W=(1240 if mx==7 else 1240*2.5/7)*v/mx; label(520,y+72,n,q,c,42,'r',430); box(550,y,W*ez(q+.2,1),110,P[c][1],None,0,8); glow(540,y-8,W+20,126,q+1.4,c,2)
        label(1240,y0+208,m,t,'blue',72)
    k=cue(1,'over three times'); label(1020,675,'3.5× the work per word',k,'orange',40,'l'); line([(90,575),(1830,575)],LINE,3,ez(b[1])); [glow(1120 if i<1 else 1170,425 if i<1 else 675,460,90,cue(1,"It also has")-.2+i*.6,'blue',1) for i in range(1)]
    note('The bars show the ratios from the paper. The normal models are T5-Base (above) and T5-Large (below).')
def s10(b):
    R=[('trivia questions',24.5,30.7,cue(0,'more trivia')),('common sense',66.6,73.3,cue(0,"it's better at")),('mixed language tasks',75.1,79.5,cue(0,"it's better at")+1.4),('hard science questions',35.5,32.8,cue(1,'On hard'))]; label(620,250,'score: higher is better',.2,INK,42,'l')
    with al(ez(.3)): box(1190,218,40,40,P['gray'][1],None,0,8); text(1246,252,'normal',40,TX['gray'],1); box(1450,218,40,40,P['blue'][1],None,0,8); text(1506,252,'with experts',40,TX['blue'],1)
    for i,(n,a,v,t) in enumerate(R):
        y=292+i*152; label(580,y+76,n,.5+i*.25,INK,42,'r',470); line([(612,y),(612,y+130)],MUT,4,ez(.5+i*.25))
        for k,(z,c) in enumerate(((a,'gray'),(v,'blue'))): box(617,y+4+k*64,980*z/80*ez(t+k*.4,.8),58,P[c][1],None,0,6); label(617+980*z/80+20,y+48+k*64,f'{z}',t+.5+k*.4,c,44,'l')
        glow(607,y+(62 if i<3 else -2),980*max(a,v)/80+180,70,t+1.4,'green' if i<3 else 'red',2)
    glow(90,292+456+28,500,76,cue(1,"But it doesn't")-.1,'red',1,1.6); [glow(607,354+i*152,980*R[i][2]/80+180,70,cue(1,"And such")+i*.4,'blue',1) for i in range(3)]
    note('Four of the eleven tests, at the smaller of two sizes: TriviaQA, Winogrande, SuperGLUE, ARC Challenge.')
def s11(b):
    t,s,d=cue(0,'a teacher'),cue(0,'A small'),cue(0,'learns from'); k,z=cue(1,'keeps about'),cue(1,'even though')
    with al(ez(.1)): box(130,215,560,360,P['blue'][0],P['blue'][1],4,18); text(410,275,'large model',44,TX['blue'],1,an='c'); [box(170+(i%8)*61,300+(i//8)*60,52,50,P['blue'][1],None,0,6) for i in range(32)]
    label(410,630,'teacher',t,'blue',46); arrow((720,395),(1150,395),d,TX['yellow'],8); label(935,355,'answers',d+.3,'yellow',44); [pulse([(720,395),(1150,395)],d+.7+i*1.3,d+1.8+i*1.3,TX['yellow'],15) for i in range(3)]
    with al(ez(s)): box(1200,330,250,130,P['green'][0],P['green'][1],4,14); text(1325,410,'small',46,INK,1,an='c')
    label(1325,520,'student',s+.4,'green',46)
    a=b[1]; label(90,745,'advantage',a,INK,44,'l'); 
    with al(ez(a+.1)): box(420,695,1200,76,None,P['blue'][1],4,10)
    label(1645,750,'teacher',a+.3,'blue',42,'l'); box(420,790,1200*.29*ez(k,.9),76,P['green'][1],None,0,10); label(420+348+24,845,'student: about 30%',k+.5,'green',46,'l'); label(1325,590,'up to 99% smaller',z,'orange',42); glow(1190,320,270,150,z+.6,'orange',3); glow(410,780,370,96,k+1.2,'green',2)
    note('Advantage: how much better than a small model that is trained normally.')
def s12(b):
    e,m,f=cue(0,'101'),cue(0,'And it gets'),cue(1,'In most'); label(960,255,'101 languages',e,'pink',50)
    for i in range(101):
        x=170+(i%17)*94; y=290+(i//17)*86; q=ez(m+.2+i*.02,.4); r=ez(f+.2+i*.015,.4) if i<92 else 0
        with al(ez(.1+i*.02,.3)): box(x,y,80,70,mix(mix(P['dim'][0],P['green'][0],q),P['blue'][1],r),mix(P['dim'][1],P['green'][1],q),3,8)
        with al(q): line([(x+22,y+36),(x+35,y+50),(x+58,y+20)],TX['green'] if r<.5 else BG,6)
    label(480,870,'all of them got better',m+.6,'green',46); label(1360,870,'91%: at least 4 times faster',f+1,'blue',46,w=760); glow(160,280,1610,530,cue(1,'So how large'),'pink',2); note('Faster: fewer training steps to the same quality.')
PAL=['#7FB2E5','#8FC98A','#E6CF63','#E0A04A','#B79AE0','#E88F8F','#BFC6D1','#6E7785','#B6D94C','#F0E45A','#B5652F','#5FC9CF','#8A5FB0','#6E9A5E','#FF7A2B','#F2B6B0']
def cores(x,y,s,kind,col):
    "one 4 by 4 grid of machines, as in figure 9"
    g=s/4; box(x,y,s,s,None,GY,3,4)
    for i in(1,2,3): line([(x+i*g,y),(x+i*g,y+s)],P['dim'][1],2,1,False,[5,5]); line([(x,y+i*g),(x+s,y+i*g)],P['dim'][1],2,1,False,[5,5])
    if kind=='one': box(x+12,y+12,s-24,s-24,col,None,0,18)
    if kind=='same': [box(x+(i%4)*g+9,y+(i//4)*g+9,g-18,g-18,col,None,0,6) for i in range(16)]
    if kind=='diff': [box(x+(i%4)*g+9,y+(i//4)*g+9,g-18,g-18,PAL[i],None,0,6) for i in range(16)]
    if kind=='four': [box(x+(i%2)*2*g+10,y+(i//2)*2*g+10,2*g-20,2*g-20,PAL[(0,1,3,5)[i]],None,0,12) for i in range(4)]
    if kind=='quad': [box(x+(i%4)*g+9,y+(i//4)*g+9,g-18,g-18,PAL[(0,1,3,5)[(i%4)//2+2*(i//8)]],None,0,6) for i in range(16)]
MX=lambda i:90+i*590
def machine(i,y,h,t):
    with al(ez(t)): box(MX(i),y,560,h,NEU,P['gray'][1],3,16); text(MX(i)+280,y+52,f'machine {i+1}',42,INK,1,an='c')
def chip(x,y,w,W=230,H=90,c='pink'): box(x,y,W,H,P[c][0],P[c][1],4,10); text(x+W/2,y+H/2+15,w,42,INK,1,an='c')
def s13(b):
    m,c,w=cue(0,'many machines'),cue(0,'a full copy'),cue(0,'gets different'); s,e,f,n=cue(1,'work side'),cue(1,'share what'),cue(1,'But the full'),cue(1,"doesn't")
    with al(ez(.9)*(1-ez(c+.4,.5))): box(720,800,480,90,P['blue'][0],P['blue'][1],4,14); text(960,862,'full model',50,INK,1,an='c')
    [pulse([(960,796),(MX(i)+280,752)],m+.2+k*1,m+1+k*1,TX['blue'],14) for i in range(3) for k in range(2)]
    for i in range(3):
        x=MX(i); machine(i,215,535,.1+i*.3)
        q=ez(c-.3+i*.25,1)
        if q>0: X,Y,W,H=lerp(720,x+40,q),lerp(800,500,q),480,lerp(90,210,q); box(X,Y,W,H,P['blue'][0],P['blue'][1],4,14); text(X+W/2,Y+H/2+17,'full model',50,INK,1,an='c')
        for j in range(2):
            with al(ez(w-.2+i*.3+j*.15)): chip(x+40+j*250,300,WD[i*2+j])
        arrow((x+280,402),(x+280,488),w+.9+i*.2,TX['pink'],6); [pulse([(x+280,402),(x+280,490)],s+k*1.1,s+.9+k*1.1,TX['pink'],14) for k in range(3)]
        glow(x+34,494,492,222,f+.6,'blue',2); glow(x+34,494,492,222,n-.2,'red',2)
    if G_()<f+.2:
        with until(f+.1):
            with al(ez(e-.2)): box(90,800,1740,86,P['green'][0],P['green'][1],3,14); text(960,858,'at the end of each step: share what they learned',44,INK,1,an='c')
            [pulse([(MX(i)+280,752),(MX(i)+280,798)],e+.4+k*.9,e+1.2+k*.9,TX['green'],14) for i in range(3) for k in range(3)]
    label(960,858,'the full model has to fit on one machine',f+.4,'blue',46) if G_()<n-.3 else label(960,858,'a very large model doesn’t fit',n-.2,'red',46)
def s13b(b):
    l,c,o,w=cue(0,'a large layer'),cue(0,'cut into'),cue(0,'holds one'),cue(0,'the same words'); p,m,a,t=cue(1,'only a part'),cue(1,'in the middle'),cue(1,'add them'),cue(1,'costs time')
    q=ez(c,.6); d=ez(o-.3,1.1)
    for i in range(3): machine(i,215,535,.1+i*.2)
    for i in range(3):
        x=MX(i); X0=390+i*380+(i-1)*24*q; X=lerp(X0,x+40,d); Y=lerp(800,530,d); W=lerp(380,480,d); H=lerp(90,180,d)
        with al(ez(l-.4)): box(X,Y,W,H,P['blue'][0],P['blue'][1],4,14 if q>0 else 0); text(X+W/2,Y+H/2+16,f'slice {i+1}' if q>.5 else ('one large layer' if i==1 else ''),46,INK,1,an='c')
        for j in range(2):
            with al(ez(w-.2+i*.25)): chip(x+40+j*250,300,WD[j])
        arrow((x+280,402),(x+280,518),w+.7+i*.2,TX['pink'],6); glow(x+34,294,492,102,w+1.2,'pink',2)
        if G_()>p:
            arrow((x+280,716),(x+280,794),p+i*.25,TX['orange'],6); label(x+300,784,'a part',p+.2+i*.25,'orange',40,'l')
            [pulse([(x+280,716),(x+280,798)],m+k*1.2,m+1+k*1.2,TX['orange'],14) for k in range(5)]
    with al(ez(a-1.4)): box(90,806,1740,86,P['orange'][0],P['orange'][1],3,14); text(960,864,'send the parts around, and add them up',46,INK,1,an='c')
    glow(84,800,1752,98,t-.1,'orange',2)
def s13c(b):
    o,w=cue(0,'one expert of'),cue(0,'The words start'); r,g,k=cue(1,'the router'),cue(1,'sends each'),cue(1,'the answer travels'); x_,l,s=cue(2,'can also be'),cue(2,'too large'),cue(2,'cut into')
    for i in range(3):
        x=MX(i); machine(i,205,585,.1+i*.2)
        with al(ez(o-.3+i*.25)): box(x+20,520,520,250,P['blue'][0],P['blue'][1],4,14); text(x+280,744,f'expert {i+1}',46,TX['blue'],1,an='c')
        with al(ez(r-.3+i*.1)): box(x+20,408,520,66,P['green'][0],P['green'][1],4,12); text(x+280,455,'router',40,INK,1,an='c')
    cnt=[0]*3
    for i,(wd,e) in enumerate(zip(WD,WANT)):
        j=cnt[e]; cnt[e]+=1; H=(MX(i//2)+30+(i%2)*254,290); T=(MX(e)+33+j*168,570); q=ez(g+.1+i*.32,1.1)-ez(k-.1+i*.12,1.1)
        with al(ez(w+i*.15)): chip(lerp(H[0],T[0],q),lerp(H[1],T[1],q),wd,lerp(246,158,q),88)
    label(960,862,'each word travels to its expert',g+.3,'pink',46) if G_()<k-.3 else label(960,862,'the answers travel back',k-.2,'pink',46) if G_()<x_-.1 else None
    if G_()>x_:
        with al(.7*ez(l-1.2)): box(84,199,1752,597,BG,None,0,0)
        with al(ez(l-.9)): box(90,812,480,80,P['blue'][0],P['blue'][1],4,12); text(330,867,'one large expert',44,INK,1,an='c')
        arrow((590,852),(690,852),s-.5,INK,6)
        for i in range(2):
            with al(ez(s-.2+i*.4)): box(710+i*570,812,550,80,P['blue'][0],P['blue'][1],4,12); text(985+i*570,867,f'slice {i+1}, on its own machine',38,INK,1,an='c')
        [pulse([(590,852),(690,852)],s+.6+i_*1.2,s+1.5+i_*1.2,TX['yellow'],14) for i_ in range(5)]
    note('The same words and experts as on the seats slide.') if G_()<x_ else None
def s14(b):
    R=[('T5-XXL',11,6.3,-1.095,'gray',cue(0,'the largest normal')),('Switch-XXL',395,6.3,-1.008,'purple',cue(2,'A second one')),('Switch-C',1571,.89,-1.043,'blue',.1)]; X=[330,760,1370]; k=cue(0,'much less work'); f=cue(1,'four times')
    for (n,p,w,q,c,t),x in zip(R,X):
        r=215*(p/1571)**.5*ez(t,.8); 
        with al(ez(t)): dot(x,430,r,P[c][1])
        label(x,712 if 1 else 0,n,t+.2,c,44); label(x,(440 if n=='Switch-C' else 445 if n=='Switch-XXL' else 380),{11:'11 billion',395:'395 billion',1571:'1.6 trillion'}[p],t+.5,BG if p>300 else INK,56 if p>1000 else 36,w=400)
        tw_=k if c!='purple' else t+1.2
        label(x-160,780,'work',tw_,'orange',36,'r',w=100) if x==330 else None
        box(x-150,745,300*w/6.3*ez(tw_+.2,.8),48,P['orange'][1],None,0,6)
    label(1790,300,'4× faster',f-.4,'green',46,'r',w=300); [pulse([(1640,350),(1800,350)],f+i*.8,f+.7+i*.8,TX['green'],14) for i in range(3)]
    e=cue(2,'even better'); 
    for (n,p,w,q,c,t),x in zip(R,X): label(x,868,f'{q:.3f}'.replace('-','−'),e-.6,c,46)
    label(170,868,'score',e-.6,INK,36,'r',w=100); glow(X[1]-110,822,220,66,e+.2,'purple',3); glow(1145,205,450,450,.9,'blue',2); h=cue(0,'over a hundred'); glow(230,330,200,140,h+1.6,'gray',3); [pulse([(400,430),(1130,430)],h-.4+i*1.5,h+.9+i*1.5,TX['yellow'],14) for i in range(2) if G_()<b[1]]
    note('Circle size: parameters. Score: closer to zero is better. 4× faster: compared with T5-XXL.')
def s15(b):
    T_=[.1,b[1],b[2]]; r=cue(0,'does worse'); u=cue(0,"isn't well"); 
    for i,(n,c) in enumerate((('a reading test','pink'),('training','red'),('small models','green'))):
        with al(.4*ez(.2+i*.2)): box(90+i*590,205,560,690,None,LINE,3,16)
        with al(ez(T_[i])): box(90+i*590,205,560,690,NEU,P[c][1],3,16); text(370+i*590,272,n,46,TX[c],1,an='c')
    for k,(n,v,c,t) in enumerate((('largest',87.7,'blue',cue(0,'the largest')),('smaller',89.6,'purple',r+.5))): h=(v-80)*38*ez(t,.8); x=150+k*240; box(x,760-h,200,h,P[c][1],None,0,8); label(x+100,740-(v-80)*38,f'{v}',t+.6,c,46); label(x+100,815,n,t,c,42)
    glow(383,316,214,452,r+1.6,'purple',2); label(370,872,'why? not clear yet',u,INK,38); 
    q=cue(1,'still unstable'); Pt=[(730,680),(790,600),(850,540),(910,500),(950,470),(980,700),(1010,480),(1060,440),(1110,425),(1140,640),(1170,430)]; curve(Pt,P['red'][1],q-1.4,2.6,8); arrow((700,760),(700,350),b[1]+.2,MUT,4); arrow((700,760),(1200,760),b[1]+.2,MUT,4); label(960,820,'sudden drops',q+.4,'red',44); label(960,872,'(a sketch)',q+.6,'gray',36)
    e=cue(2,'just two'); 
    for i in range(2): bx(1330+i*230,420,200,120,f'expert {i+1}','blue',36,None,e+i*.4)
    with al(ez(e+.3)): box(1440,660,220,90,P['pink'][0],P['pink'][1],4,12); text(1550,720,'word',44,INK,1,an='c')
    arrow((1550,652),(1430,550),e+.9,TX['pink'],6); [pulse([(1550,652),(1430 if i%2==0 else 1660,550)],e+1.4+i,e+2.3+i,TX['pink'],14) for i in range(3)]; label(1550,840,'better, too',cue(2,'gets better'),'green',46)
    note('Reading test: SQuAD. The bars start at 80.')
def s16(b):
    o,s,p,m=cue(0,'each word goes'),cue(0,'A few spare'),cue(0,'a small penalty'),cue(0,'So the model')
    for i in range(6):
        counter(i,.1+i*.1,0,f'expert {i+1}'); x=KX(i)
        for j in range(3):
            with al(ez(s+i*.08)): box(x+20+j*82,450,70,66,None,P['green' if j==2 else 'gray'][1],3,8,[8,7])
    with al(ez(.2)): dude(960,650,40,'green'); text(960,775,'router',44,TX['green'],1,an='c')
    for r,k in enumerate((1,4,2,5,0,3)):
        q=ez(o-.4+r*1.7,1.5)
        if q>0: x,y=along([(200,650),(860,650),(KX(k)+55,483)],q); dude(x,y,20 if y<520 else 26,'pink')
    label(1500,680,'even load',p,'orange',46); label(960,870,'stores far more, for about the same work',m+.4,'blue',52)
