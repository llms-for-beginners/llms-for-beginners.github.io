import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
import math
# one picture all the way through: a wheel, each word has a slice as large as its chance.
# green = drank, blue = jumped, purple = sang, gray = all other words, yellow = what is picked, and the temperature
META={'s00':(-1,'','Title'),'s01':(0,'The idea','How does the story go on?'),'s02':(1,'Greedy','Always the most likely word'),'s03':(1,'Sampling','Spin the wheel'),'s04':(1,'Temperature','Safe or surprising'),'s05':(2,'Temperature','What happens to the scores'),'s06':(2,'Top p','Cut off the rest'),'s07':(3,'Section 3.5','LLaMA writes programs'),'s08':(4,'In short','What to remember')}
FIG={}
CH=['The idea','The rule','A closer look','In the paper','In short']
W3=('drank','jumped','sang'); C3=('out','in','p'); PI2=2*math.pi
def soft(T,s=(2,1,0)): e=[math.exp((x-max(s))/T) for x in s]; return [x/sum(e) for x in e]
P1=soft(1)
def pct(v): return f'{round(v*100)}%'
def wheel(cx,cy,r,ps,cols,names=None,rot=0,sz=44,off=None,gap=4,ptr=True):
    "slices clockwise from the top, turned by rot. off: how far each slice is pushed out"
    a0=-math.pi/2+rot; c=kit.ctx; tot=sum(ps); tx=[]
    if kit.G.probe or kit.G.alpha<=.003: return
    for i,p in enumerate(ps):
        a1=a0+PI2*p; m=(a0+a1)/2; o=off[i] if off else 0; X,Y=cx+o*math.cos(m),cy+o*math.sin(m)
        if p>.0005:
            c.new_path(); c.move_to(X,Y); c.arc(X,Y,r,a0,a1); c.close_path(); kit.src(P[cols[i]][1]); c.fill_preserve(); kit.src(BG); c.set_line_width(gap if p>.02 else 1.5); c.stroke()
            if names and names[i] and p>.055:
                q=.6 if p>.2 else .7; z=max(30,min(sz,sz*(.55+p*2.4)))
                if p>.4 or tw(names[i],z,1)<2*q*r*math.sin(math.pi*p)*1.04: tx.append((X+r*q*math.cos(m),Y+r*q*math.sin(m)+sz*.35,names[i],z)) if p<.97 else tx.append((cx,cy+r*.5,names[i],sz))
        a0=a1
    dot(cx,cy,r*.1,BG)
    for x,y,s,z in tx: text(x,y,s,max(30,z),'#12151A',1,an='c')
    if ptr:
        c.new_path(); c.move_to(cx-28,cy-r-46); c.line_to(cx+28,cy-r-46); c.line_to(cx,cy-r+22); c.close_path(); kit.src(TX['yellow']); c.fill_preserve(); kit.src(BG); c.set_line_width(4); c.stroke()
def turn(spins,f0=.0):
    "spins: (start, seconds, place 0..1 that ends under the pointer). Returns how far the wheel is turned now"
    R=-f0*PI2
    for t,d,f in spins:
        E=-f*PI2
        while E<R+PI2*1.0: E+=PI2
        x=ez(t,d); x=1-(1-x)**1.6; R=R+(E-R)*x
    return R
SENT=['the','cat','saw','the','milk','so','it']
LINE_='the cat saw the milk, so it'; SX=400+tw(LINE_,60,1)+34
def slot(last=None):
    "the empty place at the end of the sentence. last: (word, color, second)"
    box(SX,247,300,106,None,TX['yellow'],4,14,[14,11])
    if last: bx(SX,247,300,106,last[0],last[1],60,None,last[2])
def sent(last=None):
    "the sentence from the first scene, as it was told"
    person(190,330,58,-9,'gray'); box(330,225,1480,150,P['gray'][0],P['gray'][1],4,40); line([(332,300),(275,325),(334,335)],P['gray'][1],4); text(400,320,LINE_,60,INK,1); slot(last)
def bars3(t,V,names,cols,x=(330,730,1130),base=830,H=370,tn=None,val=True,w=210):
    line([(x[0]-140,base),(x[-1]+140,base)],MUT,4,ez((tn or t)[0]-.3))
    for i,v in enumerate(V):
        k=ez(t[i],.6); h=H*v*k; box(x[i]-w/2,base-h,w,h,P[cols[i]][1],None,0,8); label(x[i],base+62,names[i],(tn or t)[i],cols[i],48)
        if val: label(x[i],base-h-18,pct(v),t[i]+.2,cols[i],46)
def s00(b):
    T(b,['Choosing the next word:','safe, or surprising?'],21,'Learning from feedback','2302.13971','cme295.stanford.edu'); wheel(1540,500,200,P1,C3,None,-.35)
def s01(b):
    t,d,j,s=cue(0,'the cat saw'),cue(0,'Drank is'),cue(0,'Jumped is'),cue(0,'And sang'); person(190,330,58,.1,'gray')
    with al(ez(.25)): box(330,225,1480,150,P['gray'][0],P['gray'][1],4,40); line([(332,300),(275,325),(334,335)],P['gray'][1],4)
    k=max(0,min(7,int((G_()-t)/.27)+1)) if G_()>t else 0; ez(t,1.9); text(400,320,' '.join(LINE_.split()[:k]),60,INK,1)
    if k==7: slot()
    q=cue(1,'Drank gets'),cue(1,'jumped gets'),cue(1,'and sang'); X=(480,960,1440); z=cue(1,'Which one')
    for i,(u,m) in enumerate(((d,'likely'),(j,'possible'),(s,'a surprise'))):
        if G_()<b[1]: label(X[i],760,m,u+.3,INK,46)
    bars3(q,P1,W3,C3,X,840,400,(d,j,s))
    label(960,440,'the chance of each word',cue(1,'It gives every'),INK,42) if G_()>b[1] else None
    for i in range(3): e=z+i*.4; w=ez(e,.2)*(1-ez(e+.5,.2)); \
        [box(X[i]-128,840-400*P1[i]-75,256,400*P1[i]+155,None,TX['yellow'],6,14) for _ in (0,) if w>.5]
def s02(b):
    n=cue(0,'You could'); g=cue(0,'This is called'); d=cue(0,"that's drank"); jn=cue(1,'The word joins'); nw=cue(1,'new chances'); pk=cue(1,'and you pick'); gr=cue(1,'So the text')
    if G_()<b[2]-.05:
        X=(330,730,1130)
        if G_()<nw-.1:
            sent(('drank','out',jn)); bars3((-9,)*3,P1,W3,C3,X)
            with al(ez(n+1.2)): box(X[0]-126,830-370*P1[0]-78,252,370*P1[0]+155,None,TX['yellow'],7,14)
            pulse([(330,500),(330,430),(SX+150,430),(SX+150,365)],jn-.7,jn+.5,TX['yellow'],17); label(1580,600,'greedy',g,'yellow',64); label(1580,680,'the highest wins',g+.6,INK,42,w=480)
        else:
            sent(('drank','out',-9)); V=(.7,.2,.1); bars3([nw+i*.3 for i in range(3)],V,('it','some','fast'),('gray','gray','gray'),X,val=False)
            with al(ez(pk)): box(X[0]-126,830-370*.7-78,252,370*.7+155,None,TX['yellow'],7,14)
            for i,w_ in enumerate(('drank','it','all')):
                bx(1450,440+i*150,260,100,w_,('out','gray','gray')[i],54,None,(gr-.6,gr+.1,gr+.8)[i])
                if i: arrow((1580,398+i*150),(1580,434+i*150),(0,gr,gr+.7)[i],MUT,6)
    else:
        f,a,r,h=cue(2,'Greedy is'),cue(2,'But the same'),cue(2,'And sometimes'),cue(2,'How do you'); sent(('drank','out',-9))
        label(110,600,'the same text',a+.6,INK,48,'l')
        for i in range(3): page(520+i*215,430,180,275,(f,a+.5,a+1)[i],'out',6,4)
        label(110,868,'stuck',r,INK,46,'l'); bx(330,805,1300,96,'… and drank and drank and drank and drank …','err',48,None,r+.5)
        path([(1450,797),(1450,755),(720,755),(720,795)],r+1.4,TX['err'],7)
        wd2=ez(h); 
        with al(wd2): wheel(1480,570,140,P1,C3,None,turn([(h,2.4,.3)]),ptr=False)
WX,WY,WR=560,672,218
def s03(b):
    s,z=cue(0,'Every word gets'),cue(0,'Then you spin'); m,o,n,c=cue(1,'Most of'),cue(1,'Sometimes'),cue(1,'And now'),cue(1,'This is called'); v,q=cue(2,'Now the story'),cue(2,'But how many')
    st=min(1.15,max(.6,(o-m)/2.1)); SP=[(z,1.5,.4),(m,st,.2),(m+st+.1,st,.55),(o,1.5,.78),(n+.1,1.6,.955),(v,1.0,.8),(v+1.15,1.0,.35)]; W=(0,0,0,1,2,1,0)
    if G_()>q-.1: SP.append((q,2.2,.45))
    sent(); g=G_(); done=[k for k in range(7) if g>SP[k][0]+SP[k][1]]
    if done and g<q and not (len(done)<7 and g>SP[len(done)][0]): k=W[done[-1]]; slot((W3[k],C3[k],-9))
    k=[ez(s+i*.35,.5) for i in range(3)]
    with al(ez(.2)): wheel(WX,WY,WR,P1,C3,W3 if G_()>.2 else None,turn(SP,.33),40)
    R=[(WX+WR*1.15)]
    for i in range(3):
        y=460+i*118; label(1010,y+60,W3[i],s+.3+i*.35,C3[i],52,'l'); label(1250,y+60,pct(P1[i]),s+.5+i*.35,INK,46,'l',140)
        c_=0
        for kk in range(7):
            if W[kk]==i: t=SP[kk][0]+SP[kk][1]; \
                [dot(1440+c_*80,y+45,28,P[C3[i]][1]) for _ in (0,) if ez(t,.2)>.4]; c_+=1
    label(1520,445,'where it stopped',z+1.4,'gray',38,w=400); label(1350,890,'sampling',c,'yellow',60)
def slider(x,y,h,v,t):
    "a slider: v from 0 (low) to 1 (high)"
    with al(ez(t)):
        box(x-14,y,28,h,LINE,None,0,14); Y=y+h*(1-v); box(x-14,Y,28,y+h-Y,P['yellow'][1],None,0,14); dot(x,Y,40,TX['yellow']); text(x,y-60,'temperature',44,TX['yellow'],1,an='c')
def s04(b):
    t,l,z,sf=cue(0,'called temp'),cue(0,'Turn it down'),cue(0,'Close to'),cue(0,'The text gets'); u,m,lv,q=cue(1,'Turn it up'),cue(1,'Now the cat'),cue(1,'The text gets'),cue(1,'How does')
    x=ez(l,1.4); x2=ez(z,1.2); y=ez(u,1.8); LT=lerp(lerp(lerp(0,math.log(.5),x),math.log(.22),x2),math.log(2.2),y); Tm=math.exp(LT); v=(LT-math.log(.18))/(math.log(2.6)-math.log(.18))
    V=soft(Tm); SP=[(sf-.2,1.6,.4),(m,1.8,.88)]; wheel(960,570,300,V,C3,W3,turn(SP,.33),50); slider(300,350,440,v,t)
    label(300,880,'low: safe',l+.3,'yellow',48) if G_()<u else label(300,880,'high: surprising',u+.3,'yellow',48)
    k=(1,'jumped','in') if G_()<sf else (0,'drank','out')
    if G_()<u: label(1520,560,'so it drank',sf+1.3,'out',60); label(1520,660,'nearly greedy',z+.3,INK,48)
    else: label(1520,560,'so it sang',m+1.7,'p',60); label(1520,660,'livelier, riskier',lv+.2,INK,48)
    pulse([(300,790),(300,350)],q,q+1.4,INK,16)
def s05(b):
    s,f,h=cue(0,'the model gives'),cue(0,'A function'),cue(0,'The higher'); d,dv,sm,bw=cue(1,'The temperature'),cue(1,'is divided'),cue(1,'With a small'),cue(1,'So the best'); la,al_=cue(2,'With a large'),cue(2,'So the slices'); r,o=cue(3,'But a real'),cue(3,"There are")
    a=ez(sm,1.3)*(1-ez(la-.2,.6)); c=ez(la+.6,1.3); Tm=1/(1+a)*(1+c) ; S=[k/Tm for k in (2,1,0)]
    a2=ez(bw,1.2)*(1-ez(la-.2,.6)); c2=ez(al_,1.2); Tw=1/(1+a2)*(1+c2); V=soft(Tw)
    label(420,270,'score',s,INK,48); label(1500,235,'chance',-9 if G_()>1 else .3,INK,48)
    line([(330,310),(330,800)],MUT,4,ez(s-.3))
    fmt=lambda x:f'{x:.1f}'.replace('.0','')
    for i in range(3):
        y=330+i*160; label(300,y+75,W3[i],s+i*.25,C3[i],50,'r'); w=max(8,145*S[i])*ez(s+i*.25,.6)
        box(334,y,w,115,P[C3[i]][1],None,0,8); label(334+w+24,y+76,('2','1','0')[i] if a+c<.02 else ('4','2','0')[i] if a>.98 else ('1','0.5','0')[i] if c>.98 else '',s+.3+i*.25,C3[i],50,'l')
    path([(1010,560),(1190,560)],f,TX['out'],8); label(1100,520,'softmax',f+.1,'out',42)
    with al(ez(.2)): wheel(1500,570,250,V,C3,W3,-.33,44)
    label(1500,900,'the higher the score, the larger the slice',h,INK,36,w=640) if G_()<b[1] else None
    n='÷ temperature' if G_()<sm else '÷ 0.5' if G_()<la+.2 else '÷ 2'
    with al(ez(d+.3)): box(450,835,420,90,P['yellow'][0],P['yellow'][1],4,14); text(660,896,n,fit(n,390,52),INK,1,an='c')
    for i in range(3):
        with al(ez(dv+i*.3,.2)*(1-ez(dv+.9+i*.3,.3))): box(322,318+i*160,max(8,145*S[i])+110,139,None,TX['yellow'],6,14)
    label(1500,900,'one word takes almost all',bw+.4,'out',42,w=640) if b[1]<G_()<la-.1 else label(1500,900,'more alike',al_+.3,'in',46,w=640) if G_()>al_ else None
    pulse([(1500+275*math.cos(k/20*PI2),570+275*math.sin(k/20*PI2)) for k in range(21)],r+.8,r+3,TX['yellow'],15); pulse([(1500+275*math.cos(k/20*PI2),570+275*math.sin(k/20*PI2)) for k in range(21)],o,o+1.6,TX['yellow'],15)
N=24; BIG=(.60,.22,.08)
def s06(b):
    WX,WY,WR=560,590,290
    e,tg,n=cue(0,'Each one has'),cue(0,'But together'),cue(0,'So now'); c,a,l,o,tp=cue(1,'So you can cut'),cue(1,'and add up'),cue(1,'until you reach'),cue(1,'All other'),cue(1,'This is called'); g,s,q=cue(2,'grow'),cue(2,'Now you can'),cue(2,'So which')
    x=ez(.4,1.6); k=1-ez(g-.2,1.4); out=ez(o,1.0); rest=.10*x*k
    base=[lerp(p,w,x) for p,w in zip(P1,BIG)]; big=[p/sum(BIG)*(1-0) if False else lerp(p,p/sum(BIG),1-k) for p in base]
    ps=big+[rest/N]*N; cols=list(C3)+['gray']*N; f=.955
    R=turn([(n,1.8,f)]+([(c-.4,1.2,0)] if G_()>c-.5 else [])+([(s,1.8,.3)] if G_()>s-.1 else []),0)
    vis=1-out; ring=[(WX+(WR+28)*math.cos(j/20*PI2),WY+(WR+28)*math.sin(j/20*PI2)) for j in range(21)]
    if vis>.02 or k<1:
        if vis>.02: wheel(WX,WY,WR,ps,cols,list(W3)+[None]*N,R,48,[0]*3+[out*90]*N)
        else: wheel(WX,WY,WR,big+[max(0,1-sum(big))],list(C3)+['none'],list(W3)+[None],R,48)
    else: wheel(WX,WY,WR,big+[max(0,1-sum(big))],list(C3)+['none'],list(W3)+[None],R,48)
    if G_()<b[1]-.05:
        label(1010,440,'all the other words',.9,'gray',54,'l'); label(1010,540,'thin slices …',e+.2,INK,48,'l'); label(1010,620,'… but many of them',tg+.2,INK,48,'l'); label(1010,790,'“so it seven”',n+1.7,'err',60,'l')
    else:
        ta=[a,a+.7,a+1.4]; S=0
        for i in range(3):
            S+=BIG[i]; y=330+i*125; label(1010,y+55,W3[i],ta[i],C3[i],52,'l')
            box(1230,y+8,500,64,LINE,None,0,10) if G_()>ta[0]-.1 else None
            box(1230,y+8,500*S*ez(ta[i],.6),64,P[C3[i]][1],None,0,10); label(1745,y+56,pct(S),ta[i]+.3,INK,42,'l',100)
        line([(1230+450,315),(1230+450,690)],TX['yellow'],7,ez(l)); label(1680,745,'limit: 90%',l+.3,'yellow',44,w=300)
        label(1010,745,'the rest: out',o,'gray',48,'l'); label(1370,880,'top p',tp,'yellow',64)
        R2=[(WX+(WR+26)*math.cos(-math.pi/2+PI2*.9*j/40),WY+(WR+26)*math.sin(-math.pi/2+PI2*.9*j/40)) for j in range(41)]
        pulse(ring,q-.2,q+2.4,TX['yellow'],15); z=ez(a,2.1)*(1-ez(o-.2,.3)); line(R2,TX['yellow'],9,z) if z>.02 else None
P['none']=(BG,BG)
def tick(x,y,k,t,c='out'): line([(x-22*k,y),(x-6*k,y+18*k),(x+26*k,y-22*k)],TX[c],9*k,ez(t,.4))
def s07(b):
    note('The wheels are our example. The temperatures are from the paper.')
    ta,d,c,k=cue(0,'one task'),cue(0,'reads a'),cue(0,'and writes the'),cue(0,'Then test')
    label(960,262,'the task: write a short program',.2,INK,46) if G_()<b[1]-.05 else None
    if G_()<b[1]-.05:
        with al(ez(.1)): [box(x,370,w,370,None,P['gray'][1],3,14,[14,11]) for x,w in ((170,310),(680,460),(1350,400))]
        page(170,370,310,370,ta,'in',6,4); label(325,810,'description',d,'in',46); arrow((500,555),(660,555),c-.3,MUT,7)
        codecard(680,370,460,370,c,'w'); label(910,810,'code',c+.2,'w',46); arrow((1160,555),(1320,555),k-.2,MUT,7)
        for i in range(3):
            with al(ez(k+i*.3)): box(1350,375+i*125,400,110,P['out'][0],P['out'][1],3,12); text(1400,445+i*125,f'test {i+1}',46,INK,1)
            tick(1670,430+i*125,1.1,k+.8+i*.35)
        return
    o,l,h=b[1],cue(1,'a very low'),cue(1,"There's hardly"); m,hi,f,w=cue(2,'with a hundred'),cue(2,'the temperature is'),cue(2,'So the tries'),cue(2,'a program that works')
    for i,(x,t,c_) in enumerate(((90,o-.1,'gray'),(980,b[2]-.1,'gray'))):
        with al(ez(t)): box(x,215,850,670,NEU,P[c_][1],3,18)
    label(515,280,'one try',o+.3,INK,54); label(1405,280,'100 tries',m,INK,54)
    with al(ez(l-.3)): wheel(320,560,165,soft(.1),C3,None,turn([(h,1.6,.4)],.2),ptr=True)
    label(515,850,'temperature 0.1',l+.2,'yellow',50); codecard(560,450,310,220,cue(1,'one try'),'w')
    x=ez(hi+.2,1.2)
    with al(ez(hi-.2)): wheel(1210,560,165,soft(lerp(.1,.8,x)),C3,None,turn([(f,1.8,.8)],.2),ptr=True)
    label(1405,850,'temperature 0.8',hi+.4,'yellow',50); g=lin(m,1.2)
    for i in range(100):
        if g*100>i:
            X,Y=1455+(i%10)*33,400+(i//10)*33; v=.25+.6*((i*37)%11)/10*ez(f,1); on=i==67 and G_()>w; box(X,Y,28,28,mix(P['w'][0],P['w'][1],v),None,0,5)
    q=ez(w,.4)
    with al(q): X,Y=1455+7*33,400+6*33; box(X-7,Y-7,42,42,TX['out'],INK,4,8)
    tick(1735,800,1.6,w+.4)
def s08(b): short([('greedy: always the most likely word','out',.2),('sampling: spin a wheel','in',cue(0,'Sampling')),('temperature: safe, or full of surprises','yellow',cue(0,'A low temp')),('top p: cut off the unlikely rest','p',cue(0,'And top p'))])
