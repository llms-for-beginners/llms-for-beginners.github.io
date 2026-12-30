import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# paper colors: blue = parameters (weights), orange = gradients, green = optimizer states, purple = activations, tan = words. yellow = look here and what the cards send
color('par','#1D2A47','#6F93D8','#9DB9EE'); color('gr','#40270F','#E09A60','#F4BC8C'); color('opt','#1E361B','#86B86B','#A9D690'); color('in','#3A3220','#D8C27A','#E9D79C')
kit.FIGPRE='Paper: '
CH=['3 Memory','4 The idea','5.1 Stage 1','5.2 Stage 2','5.3 Stage 3','5.4 Savings','6 More savings','7 Sending','10 Tests','Limits']
kit.SEC={0:'#DDE1E8',1:TX['yellow'],2:TX['opt'],3:TX['gr'],4:TX['par'],5:TX['yellow'],6:TX['purple'],7:TX['gr'],8:TX['pink'],9:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','The whole model'),'s02':(0,'Section 3.1','What one weight needs'),'s03':(0,'Section 3.1','The whole model in memory'),'s04':(1,'Section 4.1','Copies of everything'),'s04b':(1,'Section 4.1','Another way: cut every layer'),'s05':(1,'Section 4.1','One part for each card'),'s06':(2,'Section 5.1','Stage 1: optimizer states'),'s07':(2,'Section 5.1','Stage 1: update'),'s08':(2,'Section 5.1','Stage 1: send the weights'),'s09':(3,'Section 5.2','Stage 2: gradients'),'s11':(7,'Section 7','What the cards send'),'s12':(4,'Section 5.3','Stage 3: parameters'),'s13':(4,'Section 5.3','Stage 3: forward pass'),'s14':(4,'Section 5.3','Stage 3: backward pass'),'s15':(7,'Section 7','The price of stage 3'),'s15b':(8,'Section 10.1','Both ways together'),'s17':(5,'Section 5','What each card stores'),'s19':(6,'Section 6.1','Activations'),'s15c':(8,'Section 10.1','ZeRO between the copies'),'s22':(8,'Section 10.2','Compared with Megatron-LM'),'s22b':(8,'Section 10.3','More cards, more copies'),'s22c':(8,'Section 10.3','Why the slow network hurts less'),'s23':(8,'Section 10.3','More and more cards'),'s24':(8,'Section 10.4','ZeRO alone'),'s26':(9,'Limits','What’s left to solve'),'s27':(9,'In short','What to remember')}
FIG={'s22c':'Sections 4.1 and 8','s15b':'Sections 4.1 and 10.1','s15c':'Sections 4.1 and 10.1','s22b':'Table 6','s26':'Sections 9 and 10','s02':'Section 3.1','s03':'Sections 1 and 3','s17':'Figure 1','s22':'Figure 2, Table 5','s23':'Figure 3','s24':'Figure 4',}
CX=(230,770,1310); CW=510; RY=(322,454,586); RH=118; TXTS=('the cat drank','the dog ran','we like music')
off=lambda t,d=.4: 1-ez(t,d)
def card(x,y,w,h,name,t=-9,c='gray',a=1):
    "a graphics card: a chip with pins"
    with al(ez(t,.4)*a):
        n=max(4,int(w/70))
        for i in range(n):
            for Y in (y-13,y+h+1): box(x+w*(i+.5)/n-11,Y,22,12,P[c][1],None,0,3)
        box(x,y,w,h,NEU,P[c][1],4,14)
        if name: text(x+w/2,y+48,name,38,INK,1,an='c')
def frame_(x,y,w,h,t,c='yellow',lw=6,t1=None,dash=None):
    with al(ez(t,.4)*(off(t1,.3) if t1 else 1)): box(x,y,w,h,None,TX[c],lw,14,dash)
def layer(x,y,w,h,n=4,hd=1,nr=1,s='par'):
    "one layer of the model: a row of attention heads above a row of neurons"
    box(x,y,w,h,mix(BG,P['par'][0],.6),TX['yellow'] if s=='new' else P['par'][1],5 if s=='new' else 3,10)
    for j in range(n):
        cx=x+w*(j+.5)/n; a=min(h*.17,w/n*.3)
        with al(hd): box(cx-a*1.5,y+h*.29-a,a*3,2*a,P['purple'][1],None,0,max(3,a*.35))
        with al(nr): dot(cx,y+h*.72,a*1.05,P['par'][1])
def ghost(x,y,w,h,c,a=.45):
    with al(a): box(x,y,w,h,None,P[c][1],2,8,[8,9])
def slot(k,x0,w):
    "where the tile of kind k (0 weights, 1 gradients, 2 optimizer states) sits, sizes 2:2:12"
    u=(w-16)/16; return ((x0,2*u),(x0+2*u+8,2*u),(x0+4*u+16,12*u))[k]
ICON=[.5]
def icons(x,y,w,h,n):
    "the same heads and neurons as in the weights: every weight has its own gradient and optimizer states"
    with al(ICON[0]):
        a=min(h*.17,w/n*.24)
        for j in range(n):
            cx=x+w*(j+.5)/n; box(cx-a*1.5,y+h*.29-a,a*3,2*a,'#6B48B8',None,0,max(3,a*.35)); dot(cx,y+h*.72,a*1.05,'#2A56B0')
def tile(k,x,y,w,h,s=None):
    if k==0: layer(x,y,w,h,2 if w<90 else 3,s=s)
    elif k==1: box(x,y,w,h,P['gr'][1],None,0,8); icons(x,y,w,h,2 if w<90 else 3)
    else:
        for j in range(3): box(x+j*w/3,y,w/3-4,h,P['opt'][1],None,0,8); icons(x+j*w/3,y,w/3-4,h,3)
def stale(k,x,y,w,h):
    "left over from the last step: the tile gets darker and is hatched"
    if G.probe or G.alpha<=.003: return
    c=('par','gr','opt')[k]; ctx=kit.ctx
    for X,W in ([(x+j*w/3,w/3-4) for j in range(3)] if k==2 else [(x,w)]):
        with al(.62): box(X,y,W,h,BG,None,0,8)
        ctx.save(); kit.rr(X,y,W,h,8); ctx.clip(); q=-h
        while q<W: line([(X+q,y+h),(X+q+h,y)],TX[c],4); q+=24
        ctx.restore(); box(X+1,y+1,W-2,h-2,None,P[c][1],3,8)
def steps(cur,names=('forward','backward','update','send')):
    "where we are in one step of training"
    n=len(names); w=184
    for j,q in enumerate(names):
        x=1836-(n-j)*(w+10); on=j==cur; done=j<cur
        box(x,84,w,52,P['yellow'][1] if on else P['gray'][0] if done else None,P['yellow'][1] if on else P['gray'][1],3,26)
        text(x+w/2,120,q,30,BG if on else INK if done else MUT,1,an='c')
_frame=kit.frame; S3=('forward','backward','update')
STRIP={'s07':lambda g:(0 if g<cue(1,'and works out') else 1 if g<cue(2,'Then each card')-.2 else 2,),'s08':lambda g:(3,),
 's09':lambda g:(-1 if g<cue(1,'from the last')-1 else 1 if g<cue(4,'Each card updates')-.2 else 2 if g<cue(4,'and sends')-.1 else 3,),
 's13':lambda g:(0,S3),'s14':lambda g:(1 if g<cue(1,'Then each card')-.2 else 2,S3)}
def frame2(sid,*a):
    ICON[0]=.95 if sid=='s03' else .3; _frame(sid,*a)
    if sid in STRIP: steps(*STRIP[sid](G_()))
kit.frame=frame2
def key(t=-9,y=915):
    with al(ez(t)):
        stale(1,560,y-30,54,38) if False else None
        box(500,y-30,60,38,P['opt'][1],None,0,8); stale(1,500,y-30,60,38); text(576,y,'from the last step',34,INK,1)
        box(1060,y-30,60,38,P['gr'][1],None,0,8); text(1136,y,'new in this step',34,INK,1)
def mem(A,new=lambda i,l:0,x=CX,w=CW,cards=(0,1,2),old=lambda i,l,k:0):
    "the memory of the cards. A(i,l,k): how much of card i, layer l, kind k is there"
    for i in cards:
        for l in range(3):
            for k in range(3):
                X,W=slot(k,x[i]+20,w-40); a=max(0,min(1,A(i,l,k))); 
                if a<.99: ghost(X,RY[l],W-(4 if k==2 else 0),RH,('par','gr','opt')[k],.45*(1-a))
                if a>0:
                    with al(a): tile(k,X,RY[l],W,RH)
                    o=old(i,l,k)
                    if o>0:
                        with al(a*o): stale(k,X,RY[l],W,RH)
                if k==0 and new(i,l)>0:
                    with al(new(i,l)*a): tile(0,X,RY[l],W,RH,'new')
def rows(t=-9,x=208,every=0):
    for l in range(3): label(x,RY[l]+RH/2+13,f'layer {l+1}',t+l*every,INK,36,'r')
def cards3(t=-9,every=0):
    for i in range(3): card(CX[i],252,CW,476,f'card {i+1}',t+i*every)
def leg(t=(-9,)*3,y=800):
    for (n,c,x),q in zip((('weights','par',470),('gradients','gr',850),('optimizer states','opt',1260)),t):
        with al(ez(q)): box(x-62,y-30,40,34,P[c][1],None,0,6)
        label(x,y,n,q,c,40,'l')
def fly(l,o,i,k,t,d=1.1,s=None,old=False):
    "a tile moves along its row from card o to card i"
    q=ez(t,d)
    if 0<q<1:
        a,W=slot(k,CX[o]+20,CW-40); b_,_=slot(k,CX[i]+20,CW-40)
        with al(min(1,q*8,(1-q)*8)): tile(k,lerp(a,b_,q),RY[l],W,RH,s); stale(k,lerp(a,b_,q),RY[l],W,RH) if old else None; box(lerp(a,b_,q)-5,RY[l]-5,W+10,RH+10,None,TX['yellow'],5,12)
def own(l,t,t1=None,c='yellow'):  frame_(CX[l]+11,RY[l]-9,CW-22,RH+17,t,c,6,t1)
def rowf(l,t,t1): frame_(CX[0]+6,RY[l]-10,CX[2]+CW-CX[0]-12,RH+19,t,'in',5,t1)
def plus(l,t,t1):
    X,W=slot(1,CX[l]+20,CW-40)
    with al(ez(t,.3)*off(t1,.3)): dot(X+W/2,RY[l]+RH/2,26,P['yellow'][1]); text(X+W/2,RY[l]+RH/2+15,'+',44,BG,1,an='c')
def talk(t,name,c='yellow',y=770,n=2,yl=850,ln=1.4):
    "all cards exchange something: a line under the cards"
    with al(ez(t)):
        for i in range(3): line([(CX[i]+CW/2,744),(CX[i]+CW/2,y)],TX[c],6)
        line([(CX[0]+CW/2,y),(CX[2]+CW/2,y)],TX[c],6)
    for r in range(n): pulse([(CX[0]+CW/2,744),(CX[0]+CW/2,y),(CX[2]+CW/2,y),(CX[2]+CW/2,744)],t+.4+r*ln,t+1.9+r*ln,TX['gr'],15); pulse([(CX[2]+CW/2,744),(CX[2]+CW/2,y),(CX[0]+CW/2,y),(CX[0]+CW/2,744)],t+.6+r*ln,t+2.1+r*ln,TX['gr'],15)
def s00(b): title_slide(b[0],'ZeRO',['Memory Optimizations Toward Training','Trillion Parameter Models'],'Samyam Rajbhandari, Jeff Rasley, Olatunji Ruwase, Yuxiong He','Microsoft · October 2019',[('Paper','arxiv.org/abs/1910.02054'),('Code','github.com/deepspeedai/DeepSpeed')])
def s01(b):
    w,mi,ly,at,hd,ml,nr,ww,al_,g=cue(0,'The words'),cue(0,'guesses the next'),cue(1,'go through'),cue(1,'attention'),cue(1,'heads'),cue(1,'the MLP'),cue(1,'neurons'),cue(2,'has its own'),cue(2,'All of them'),cue(3,'GPT-2'); L=(292,436,580)
    X,W=560,760
    for l in range(3):
        with al(ez(.05+l*.12)): box(X,L[l],W,126,mix(BG,P['par'][0],.6),P['par'][1],3,12)
        with al(ez(.05+l*.12)): text(X-26,L[l]+76,f'layer {l+1}',40,INK,1,an='r')
        layer(X,L[l],W,126,4,lerp(.3,1,ez(at+l*.2-.3)),lerp(.3,1,ez(ml+l*.2-.2)))
    for j,s in enumerate(('the','cat','drank')): bx(620+j*220,190,200,66,s,'in',42,None,w+.5+j*.3)
    arrow((940,262),(940,286),w+1.3,TX['in'],6); arrow((940,712),(940,742),mi,TX['in'],6); bx(820,750,240,74,'milk','in',46,None,mi+.5)
    for r in range(2): pulse([(940,262),(940,745)],(w+1.6,ly+.2)[r],(mi+.3,ly+2.2)[r],TX['in'],16)
    label(1350,338,'attention: heads',at,'purple',42,'l'); label(1350,392,'MLP: neurons',ml,'par',42,'l')
    if G_()<g-.2:
        line([(1282,L[0]+91),(1318,470),(1318,560),(1345,560)],MUT,3,ez(ww)*off(g-.6))
        with al(off(g-.6)): label(1350,500,'weights of one neuron',ww+.2,INK,36,'l'); [bx(1350+j*150,520,136,80,v,'par',42,None,ww+.5+j*.4) for j,v in enumerate(('0.3','−1.2','0.8'))]
    pulse([(940,262),(940,745)],nr+.6,nr+3,TX['in'],16)
    frame_(X-14,L[0]-12,W+28,440,al_+.5,'yellow',6,g-.2); label(1350,690,'all weights: parameters',al_+.8,'yellow',42,'l',470)
    label(940,890,'GPT-2: 1.5 billion parameters',g+.3,INK,46); pulse([(X,725),(X+W,725)],g+1,g+3.4,TX['yellow'],14); pulse([(940,262),(940,745)],b[3]+.2,g-.1,TX['in'],16); pulse([(940,262),(940,745)],al_+1.4,al_+3.4,TX['in'],16)
def s02(b):
    g,ch,ad,mo,va,ex,os_,six=cue(1,'the gradient'),cue(1,'how this weight'),cue(2,'called Adam'),cue(2,'the momentum'),cue(2,'and the variance'),cue(2,'a more exact'),cue(3,'optimizer states'),cue(3,'six times'); u=1740/8
    # the neuron with its inputs
    for j in range(3):
        y=215+j*62; c=TX['yellow'] if j==1 else MUT
        line([(150,y),(388,277)],c,7 if j==1 else 4,ez(.1+j*.1)); 
        with al(ez(.05)): dot(140,y,15,P['in'][1])
    with al(ez(.05)): dot(410,277,34,P['par'][1]); text(465,290,'one neuron',40,INK,1)
    label(300,208,'weight',.5,'yellow',34); pulse([(140,277),(410,277)],1.4,3,TX['in'],13); pulse([(140,277),(410,277)],4,6,TX['in'],13); pulse([(140,277),(410,277)],6.8,8.6,TX['in'],13)
    T=((90,u,'0.3','weight','par',cue(0,'this number')-1.4),(90+u,u,'−0.1','gradient','gr',g),(90+2*u,2*u,'−0.08','momentum','opt',mo),(90+4*u,2*u,'0.02','variance','opt',va),(90+6*u,2*u,'0.30127','exact copy','opt',ex))
    arrow((262,310),(200,415),.7,TX['par'],6)
    for x,w,v,n,c,t in T:
        with al(.8*off(t)): box(x+3,430,w-8,190,None,LINE,2,12,[10,10])
        with al(ez(t)): box(x+3,430,w-8,190,P[c][0],P[c][1],4,12); text(x+w/2,545,v,60,INK,1,an='c')
        label(x+w/2,680,n,t+.2,c,42,w=w-6)
    pulse([(90+u*1.5,425),(300,316)],ch+3,ch+4.6,TX['gr'],14); pulse([(90+u*1.5,640),(90+3*u,640)],mo+.6,mo+2.4,TX['yellow'],14); pulse([(90+u*1.5,640),(90+5*u,640)],va+.5,va+2.8,TX['yellow'],14); pulse([(90+u*1.5,640),(90+5*u,640)],va+3.4,va+5.4,TX['yellow'],14); pulse([(90,412),(90+u,412)],b[3]+.4,b[3]+2.4,TX['yellow'],14); pulse([(90+u*.5,640),(90+7*u,640)],ex+.5,ex+2.8,TX['yellow'],14)
    arrow((90+u*1.5,415),(300,316),ch+.2,TX['gr'],6)
    pulse([(90+u*1.5,425),(300,316)],ch+1,ch+2.4,TX['gr'],14)
    label(90+5*u,390,'Adam',ad+.1,'opt',48)
    line([(90+2*u+6,725),(1826,725)],TX['opt'],6,ez(os_)); label(90+5*u,790,'optimizer states',os_+.2,'opt',50)
    line([(93,725),(90+u-8,725)],TX['par'],6,ez(six)); label(90+u/2,790,'1 part',six+.1,'par',46,w=u); label(90+5*u,860,'6 parts',six+.5,INK,46)
    pulse([(90+2*u,740),(1826,740)],six+.8,six+2.6,TX['yellow'],14)
    note('Example numbers. The width of each box shows how much memory it takes.')
    [pulse([(90+u*1.5,640),(90+7*u,640)],b[2]+.2+r*2.4,b[2]+2.3+r*2.4,TX['yellow'],14) for r in (0,1,2) if b[2]+2.3+r*2.4<mo+.8]; pulse([(90+2*u,640),(90+7*u,640)],ex+3.2,ex+5.2,TX['yellow'],14)
def s03(b):
    g,o,w,al_,ca,no=cue(0,'with its own gradient'),cue(0,'and with its own opt'),cue(1,'the weights take'),cue(1,'With everything'),cue(2,'room for'),cue(2,"can't be"); X,W=230,860
    card(X,252,W,476,'one graphics card',.05); rows(.05)
    pulse([(X+70,300),(X+70,715)],1.2,3.4,TX['in'],15); pulse([(X+70,300),(X+70,715)],3.8,6,TX['in'],15)
    mem(lambda i,l,k:ez((.1,g,o)[k]+l*.2),x=(X,),w=W,cards=(0,)); leg((.3,g+.2,o+.2)) if False else None
    for (n,c,x),t in zip((('weights','par',300),('gradients','gr',500),('optimizer states','opt',800)),(.3,g+.2,o+.2)): label(x,800,n,t,c,40)
    B=810; k=13.5
    line([(1190,B),(1830,B)],MUT,4,ez(b[1]-.3))
    h=3*k*ez(w,.8); box(1230,B-h,170,h,P['par'][1],None,0,4); label(1315,B-60,'3 GB',w+.5,'par',44); label(1315,B+50,'weights',w,INK,36)
    y=B
    for v,c,t in ((3,'par',al_),(3,'gr',al_+.4),(18,'opt',al_+.8)): h=v*k*ez(t,.6); y-=h; box(1560,y,170,h,P[c][1],None,0,4)
    label(1645,B-12.2*k,'24 GB',al_+1.2,BG,46); label(1645,B+50,'training',al_,INK,36)
    h=11*k*ez(ca,1); 
    with al(ez(ca)): box(1560,y-h,170,h,P['gray'][1],None,0,4); 
    label(1645,B-29*k,'other',ca+.7,BG,36,w=140)
    pulse([(1545,B),(1545,B-24*k)],al_+1.6,al_+3.6,TX['yellow'],13); pulse([(1745,B),(1745,B-35*k)],no+.6,no+2.6,TX['red'],13)
    line([(1500,B-32*k),(1800,B-32*k)],TX['red'],7,ez(ca+.8)); label(1490,B-32*k+14,'32 GB card',ca+.9,'red',40,'r'); frame_(1550,B-35.6*k,190,35.6*k+4,no,'red',6)
    he,ne=cue(0,'Attention has'),cue(0,'and the MLP')
    with al(off(b[1]-.6)):
        for n,c,yy,t in (('attention: heads','purple',0,he+.3),('MLP: neurons','par',1,ne+.2)):
            frame_(X+14,RY[0]-5+yy*(RH/2+3),W-28,RH/2+6,t,c,5); label(X+W+40,RY[0]+42+yy*62,n,t,c,44,'l')
        label(X+W+40,RY[1]+72,'each weight has its own',g,INK,40,'l'); label(X+W+40,RY[1]+130,'gradient',g+.2,'gr',44,'l'); label(X+W+40,RY[1]+188,'and optimizer states',o+.2,'opt',44,'l')
        [pulse([(X+40,740),(X+W-40,740)],o+.6+r*2.4,o+2.8+r*2.4,TX['yellow'],14) for r in (0,1,2) if o+2.8+r*2.4<b[1]]
    if G_()>b[1]: note('3 GB, 24 GB and 32 GB are from the paper. The gray part is only sketched.')
def s04(b):
    f,r,g,av,ar,ev,mo=cue(0,'Every card holds'),cue(0,'reads different'),cue(1,'its own gradients'),cue(1,'Then the cards'),cue(1,'all-reduce'),cue(2,'But every card'),cue(2,'More cards')
    cards3(.05,.1); rows(.1); mem(lambda i,l,k: ez((.4 if k==0 else f-.8)+l*.15+i*.1) if k!=1 else ez(g-.3+(2-l)*.3))
    for i in range(3): 
        bx(CX[i]+105,176,300,58,TXTS[i],'in',36,None,r+i*.35); pulse([(CX[i]+49,250),(CX[i]+49,700)],r+.8+i*.35,r+2.6+i*.35,TX['in'],15)
    for i in range(3): frame_(CX[i]+4,256,CW-8,466,ev+.3+i*.35,'red',6)
    with al(off(ev-.4)): talk(av,'',n=3); label(960+65,850,'all-reduce',ar,'yellow',52)
    for (n,c,x),t in zip((('all layers','par',430),('all gradients','gr',870),('all optimizer states','opt',1420)),(cue(2,'all layers'),cue(2,'all gradients'),cue(2,'and all opt'))): label(x,810,n,t,c,46)
    label(1025,885,'more cards = more copies',mo,'red',50); pulse([(CX[0],745),(CX[2]+CW,745)],mo+.3,mo+2.2,TX['red'],14)
def s04b(b):
    mp,al1,sm,ea,he,ne,ow,no,ad,ev,wa,ze,re_=cue(0,'model parallelism'),cue(0,'All cards share'),cue(0,'the same text'),cue(1,'each card takes'),cue(1,'heads'),cue(1,'neurons'),cue(1,'The gradients'),cue(2,'So nothing'),cue(2,'have to add'),cue(2,'in every single'),cue(2,'and wait'),cue(3,'ZeRO takes'),cue(3,'It removes')
    q=ez(ea,1.2); rows(.05); e=ez(ow,.9); X0,X1=CX[0]+20,CX[2]+CW-20; w0=(X1-X0)/3
    for i in range(3): card(CX[i],252,CW,476,f'card {i+1}',ea+.3+i*.15)
    for l in range(3):
        with al(ez(.05+l*.12)):
            for i in range(3):
                x=lerp(X0+i*w0,CX[i]+20,q); w=lerp(w0,CW-40,q); h=lerp(RH,70,e); layer(x,RY[l],w,h,3)
                with al(e):
                    y=RY[l]+78; box(x,y,w/7-6,RH-78,P['gr'][1],None,0,6)
                    for j in range(3): box(x+w/7+j*w*2/7,y,w*2/7-4,RH-78,P['opt'][1],None,0,6)
    with al(off(ea-.2,.35)): label(1025,302,'one copy of the model',al1,'par',46)
    bx(CX[1]+105,176,300,58,TXTS[0],'in',36,None,sm)
    pulse([(CX[1]+CW/2,240),(CX[1]+CW/2,712)],sm+.4,sm+2.2,TX['in'],15); pulse([(X0,745),(X1,745)],.8,3,TX['par'],14); pulse([(X0,745),(X1,745)],he,he+2.6,TX['yellow'],14)
    with al(off(b[2]-.4)):
        for (n,c,x),t in zip((('gradients','gr',760),('optimizer states','opt',1240)),(ow+.3,ow+.9)): label(x,820,n,t,c,44)
    with al(off(b[3]-.4)):
        label(1025,890,'nothing is stored twice',no,'green',46)
        for l in range(3):
            for r in range(4):
                t=ad+r*2.1+l*.5
                for i in (0,1): pulse([(CX[i]+CW-40,RY[l]+35),(CX[i+1]+40,RY[l]+35)],t,t+1.1,TX['yellow'],15); pulse([(CX[i+1]+40,RY[l]+35),(CX[i]+CW-40,RY[l]+35)],t+.15,t+1.25,TX['yellow'],15)
        label(1025,820,'add up the parts, in every layer',ad+.2,'yellow',48)
    if G_()>b[3]-.4: label(1025,820,'Megatron-LM: one copy, shared',b[3],INK,44); label(1025,890,'ZeRO: many copies, nothing stored twice',re_,'yellow',46); pulse([(X0,745),(X1,745)],ze,ze+2.4,TX['yellow'],14)
    pulse([(X0,745),(X1,745)],ow+1.6,ow+3.8,TX['yellow'],14); pulse([(X0,745),(X1,745)],ow+4.2,ow+6.4,TX['yellow'],14)
    pulse([(X0,745),(X1,745)],b[2]+.2,b[2]+2.4,TX['yellow'],14); pulse([(X0,745),(X1,745)],b[2]+2.8,b[2]+4.8,TX['yellow'],14)
    pulse([(X0,745),(X1,745)],re_+.6,re_+2.8,TX['yellow'],14); pulse([(X0,745),(X1,745)],re_+3.2,re_+5.2,TX['yellow'],14)
def s05(b):
    sa,on,wh,ol,re,dr,th,o1,g2,p3=cue(0,'the optimizer states are'),cue(0,'Together'),cue(1,'While the words'),cue(1,'only the weights'),cue(2,'responsible'),cue(2,'one layer for'),cue(3,'The paper describes'),cue(4,'Stage one'),cue(4,'Stage two'),cue(4,'And stage three')
    cards3(); rows(); mem(lambda i,l,k:1)
    X,W=slot(2,0,CW-40)
    for i in range(3): frame_(CX[i]+20+X-6,RY[0]-9,W+8,RY[2]+RH-RY[0]+18,sa+i*.35,'yellow',6,b[1]-.3)
    with al(off(b[1]-.3)): label(1025,820,'the same on every card',sa+1,'yellow',50); [label(CX[1]-15+(540*j),500,'=',sa+.7+j*.35,'yellow',60) for j in (0,1)]
    rowf(0,wh,b[2]-.3)
    pulse([(CX[0]+CW/2,740),(CX[2]+CW/2,740)],sa+1.6,sa+3.6,TX['yellow'],14); pulse([(CX[2]+CW/2,740),(CX[0]+CW/2,740)],on,on+2,TX['yellow'],14)
    for i in range(3):
        a,_=slot(0,CX[i]+20,CW-40); frame_(a-6,RY[0]-7,_+12,RH+14,ol+i*.2,'yellow',6,b[2]-.3)
        for r in range(2): pulse([(a-10,RY[0]+59),(CX[i]+CW-20,RY[0]+59)],wh+.3+r*2.3,wh+2.4+r*2.3,TX['in'],15)
    with al(off(b[2]-.3)): label(1025,820,'only the weights of layer 1 are in use',ol,'in',48)
    for l in range(3): own(l,re+l*.5)
    with al(off(b[3]-.3)): label(1025,820,'each card looks after one layer',dr,'yellow',48)
    for n,(s,c,t) in enumerate((('optimizer states','opt',o1),('gradients','gr',g2),('parameters','par',p3))): bx(230+n*540,780,510,96,f'{n+1}  {s}' if n==0 else f'{n+1}  + {s}',c,46,None,t)
    with al(off(b[4]-.3)): label(1025,820,'three settings, each adds to the one before',cue(3,'settings'),'yellow',48)
    [pulse([(CX[0]+20,745),(CX[2]+CW-20,745)],b[3]+.4+r*2.5,b[3]+2.6+r*2.5,TX['yellow'],14) for r in range(5) if b[3]+2.6+r*2.5<b[4]+.6]; [pulse([(CX[0]+20,745),(CX[2]+CW-20,745)],p3+.8+r*2.3,p3+2.9+r*2.3,TX['yellow'],14) for r in (0,1)]
    if G_()<b[3]-.2: note('One layer for each card is an example. In the paper, all parts are equally large.')
def s06(b):
    o_=cue(0,'The other cards'); T=(o_,cue(0,'Card two now'),o_+.5); w,m=cue(1,'The weights'),cue(1,'But most of')
    cards3(); rows(); st=cue(0,'Stage one')
    X,W=slot(2,0,CW-40)
    for i in range(3): frame_(CX[i]+20+X-6,RY[0]-9,W+8,RY[2]+RH-RY[0]+18,st+.6+i*.15,'opt',6,T[1]-.3)
    mem(lambda i,l,k: 1 if k<2 or i==l else off(T[i]+.9+l*.15,.6))
    for l in range(3): own(l,T[l]-.1,b[1]-.2)
    for i in range(3): frame_(CX[i]+12,RY[0]-9,slot(2,0,CW-40)[0]+2,RY[2]+RH-RY[0]+18,w+i*.3,'yellow',5,m-.2)
    leg((.2,.2,.2),820)
    for i in range(3):
        for l in range(3):
            if i!=l: label(CX[i]+20+X+W/2,RY[l]+72,'free',m+i*.2+l*.1,INK,42)
def upd(l,t,t1=1e9):
    "gradient and optimizer states of layer l go into its weights, on its own card"
    x=[slot(k,CX[l]+20,CW-40) for k in range(3)]; y=RY[l]+RH/2
    for r in range(2): pulse([(x[2][0]+x[2][1]/2,y),(x[0][0]+x[0][1]/2,y)],t+r*.9,t+1.1+r*.9,TX['yellow'],15); pulse([(x[1][0]+x[1][1]/2,y+28),(x[0][0]+x[0][1]/2,y+28)],t+.3+r*.9,t+1.1+r*.9,TX['yellow'],11)
def s07(b):
    rd,av,ea,tg,to,nw,a1,a3=cue(1,'and works out'),cue(1,'Then the gradients'),cue(2,'Then each card'),cue(2,'takes the grad'),cue(2,'and their opt'),cue(2,'it works out'),cue(3,'The other two'),cue(3,'The other two')+.5
    cards3(); rows(); T=(a1+.8,nw+.8,a3+.8)
    mem(lambda i,l,k: (1 if i==l else 0) if k==2 else 1 if k==0 else ez(rd+(2-l)*.35),lambda i,l: ez(T[l]) if i==l else 0,old=lambda i,l,k: 0 if k==1 else off(T[l]) if k==2 else 1); key(.3)
    for i in range(3): bx(CX[i]+105,176,300,58,TXTS[i],'in',36,None,b[1]+i*.15); [pulse([(CX[i]+49,250),(CX[i]+49,700)],b[1]+.3+i*.15+r*1.5,b[1]+1.7+i*.15+r*1.5,TX['in'],15) for r in (0,1)]
    with al(off(b[2]-.3)): talk(av,'',n=2); label(1025,850,'average the gradients',av+.4,'gr',48)
    for l in range(3): own(l,ea+.3+l*.25,None)
    for k,t in ((1,tg),(2,to)):
        X,W=slot(k,CX[1]+20,CW-40); frame_(X-2,RY[1]-3,W+2,RH+6,t,'in',7,nw+1.2)
    for l,t in enumerate((a1,nw,a3)): upd(l,t-.2)
    with al(ez(nw+.9)): layer(545,784,54,80,2,s='new'); 
    label(625,850,'new weights, each on one card only',nw+1.1,'yellow',46,'l')
    em=cue(0,'But the place'); X,W=slot(1,0,CW-40)
    for i in range(3): frame_(CX[i]+20+X-6,RY[0]-9,W+12,RY[2]+RH-RY[0]+18,em+i*.2,'gr',6,rd-.2)
    with al(off(rd-.2)): label(1025,850,'gradients: not worked out yet',em+.2,'gr',50)
    for l0,w0 in ((0,cue(0,'The weights')),(2,cue(0,'and the optimizer'))):
        X,W=slot(l0,0,CW-40); [frame_(CX[i]+20+X-6,RY[0]-9,W+8,RY[2]+RH-RY[0]+18,w0+i*.15,'yellow',5,em-.2) for i in range(3)]
    [pulse([(CX[0]+20,745),(CX[2]+CW-20,745)],em+.6+r*2.3,em+2.7+r*2.3,TX['gr'],14) for r in (0,1,2) if em+2.7+r*2.3<rd]
def s08(b):
    ne,ol,s2,s1,wh,ag=cue(0,'has new weights'),cue(0,'For the other'),cue(1,'So card two'),cue(1,'and they do'),cue(2,'Now every card'),cue(2,'all-gather'); T=(s1+.1,s2+.7,s1+.9)
    cards3(); rows()
    mem(lambda i,l,k: (1 if i==l else 0) if k==2 else 1,lambda i,l: 1 if i==l else ez(T[l]+.9,.3),old=lambda i,l,k: 1 if k==0 else 0); key()
    for i in range(3):
        for l in range(3):
            X,W=slot(0,CX[i]+20,CW-40)
            if i==l: frame_(X-8,RY[l]-8,W+16,RH+16,ne+i*.25,'yellow',5,ol)
            else:
                with al(ez(ol+i*.15)*off(T[l]+.6)): text(X+W+80 if False else CX[i]+20+slot(2,0,CW-40)[0]+30,RY[l]+72,'← old weights',36,MUT,1)
                fly(l,l,i,0,T[l],1.2,'new')
                fly(l,l,i,0,wh+.4+l*.9,1.2,'new')
    for i in range(3): pulse([(CX[i]+49,740),(CX[i]+49,300)],ol+1,ol+3,TX['in'],13)
    label(1025,850,'all-gather',ag,'yellow',56)
    with al(off(wh-.3)):
        with al(ez(ne+.2)): layer(695,784,54,80,2,s='new')
        label(775,850,'new weights',ne+.3,'yellow',46,'l')
def flows(l,t,d=.55):
    for i in range(3):
        if i!=l: fly(l,i,l,1,t+(.0 if i<l else .25),1.2)
    plus(l,t+1.0,t+1.0+d+.6)
def s09(b):
    o2,no,ba,l3,ar,se,ad,de,l2,on2,l1,on1=cue(0,'only updates'),cue(0,"doesn't have"),cue(1,'from the last'),cue(1,'So layer three'),cue(2,'As soon as'),cue(2,'the cards send'),cue(2,'It adds them'),cue(2,'and the others'),cue(3,'The same happens'),cue(3,'The same happens')+.9,cue(3,'The same happens')+3,cue(3,'The same happens')+3.9; rs,up,sn=cue(3,'reduce-scatter'),cue(4,'Each card updates'),cue(4,'and sends'); V=[sn+.2+l*.5 for l in range(3)]
    cards3(); rows(); G=(l1,l2,l3+.4); S=(on1,on2,se+.4); D=(on1+1.2,on2+1.2,de+.1)
    def A(i,l,k):
        if k==2: return 1 if i==l else 0
        if k==0: return 1
        a=off(b[1]-.7) if i==l else off(no+.7)
        return max(a if G_()<b[1]+.3 else 0,ez(G[l]+i*.12)*(1 if i==l else off(D[l],.4)))
    mem(A,lambda i,l: ez(up+1+l*.2) if i==l else ez(V[l]+.9,.3),old=lambda i,l,k: 0 if k==1 else off(up+1+l*.2) if k==2 else 1); key(b[1]); own(1,o2,no+.4)
    for l in range(3):
        upd(l,up+l*.2)
        for i in range(3):
            if i!=l: fly(l,l,i,0,V[l],1.2,'new'); fly(l,l,i,0,V[l]+2,1.2,'new')
    for l in (0,2): X,W=slot(1,CX[1]+20,CW-40); frame_(X-6,RY[l]-6,W+12,RH+12,no,'red',6,b[1]-.4)
    for r_ in range(2): pulse([(CX[2]+CW+8,RY[2]+RH),(CX[2]+CW+8,RY[0])],ba+1.4+r_*2.2,ba+3.2+r_*2.2,TX['yellow'],13); [pulse([(CX[i]+49,RY[2]+RH),(CX[i]+49,RY[0])],ba+.6+r_*2.2,ba+2.4+r_*2.2,TX['gr'],14) for i in range(3)]
    line([(CX[2]+CW+8,RY[2]+RH),(CX[2]+CW+8,RY[0])],TX['gr'],9,ez(ba,1.2),True); L_=('from layer 3 to layer 1',ba+.2,'gr') if G_()<rs-.1 else ('reduce-scatter',rs,'gr') if G_()<up-.2 else ('each card updates its own layer',up,'yellow') if G_()<sn-.1 else ('all-gather',sn,'yellow'); label(1025,850,L_[0],L_[1],L_[2],50)
    for i in range(3): pulse([(CX[i]+49,RY[2]+RH),(CX[i]+49,RY[2])],l3+2,l3+4,TX['gr'],14)
    for l in range(3): rowf(l,G[l]-.2,S[l]+.2); flows(l,S[l])
    for l in range(3): 
        X,W=slot(1,CX[l]+20,CW-40); frame_(X-6,RY[l]-6,W+12,RH+12,S[l]+1.7,'yellow',6,up)
    [pulse([(CX[0]+20,745),(CX[2]+CW-20,745)],rs+.2+r*2.4,rs+2.3+r*2.4,TX['gr'],14) for r in (0,1) if rs+2.3+r*2.4<up+.6]
    [pulse([(CX[0]+20,745),(CX[2]+CW-20,745)],.4+r*2.4,2.6+r*2.4,TX['gr'],14) for r in (0,1,2) if 2.6+r*2.4<no+1]
def job(x,y,w,s,c,t,h=130):
    with al(ez(t)): box(x,y,w-14,h,P[c][0],P[c][1],4,12); text(x+w/2-7,y+h/2+16,s,fit(s,w-50,44,1),INK,1,an='c')
def s11(b):
    ar,a1,a2,z1,z2,bo,so=cue(0,'the all-reduce'),cue(0,'It adds up'),cue(0,'and it brings'),cue(1,'It adds up'),cue(1,'and it brings'),cue(2,'Both jobs'),cue(2,'So stages'); w=580
    for j in (0,1): ghost(90+j*w,285,w-14,130,'gray',.6*ez(.05)*off((a1,a2)[j])); ghost(90+j*w,575,w-14,130,'gray',.6*ez(b[1]-.3)*off((z1,z2)[j]))
    label(90,250,'data parallelism: all-reduce',.1,INK,46,'l'); pulse([(90,426),(90+2*w-20,426)],ar-1,ar+1,TX['yellow'],14); job(90,285,w,'add up the gradients','gr',a1); job(90+w,285,w,'send out the result','gr',a2)
    label(90,540,'ZeRO, stages 1 and 2',b[1]-.1,INK,46,'l'); job(90,575,w,'add up the gradients','gr',z1); job(90+w,575,w,'send out the new weights','par',z2)
    label(90+w/2,768,'reduce-scatter',z1+.6,'gr',40); label(90+1.5*w,768,'all-gather',z2+.6,'par',40)
    line([(90+2*w-5,240),(90+2*w-5,790)],TX['yellow'],6,ez(bo),False,[16,12]); label(1540,480,'equally long',bo+.3,'yellow',50,w=520)
    pulse([(90,716),(90+2*w-20,716)],so+3,so+5.2,TX['yellow'],14)
    label(960,870,'less memory, but no extra sending',so+.3,'green',52)
    for y,t,t2 in ((426,a1,a2),(716,z1,z2)): 
        pulse([(90,y),(90+w-20,y)],t+.3,t+1.9,TX['yellow'],13); pulse([(90+w,y),(90+2*w-20,y)],t2+.3,t2+2.1,TX['yellow'],13)
    for y in (426,716): pulse([(90,y),(90+2*w-20,y)],bo+.4,bo+2.4,TX['yellow'],14); pulse([(90,y),(90+2*w-20,y)],so+.4,so+2.8,TX['yellow'],14)
def s12(b):
    un,T,no,bu=cue(0,'In stage two'),(cue(1,'The other cards'),cue(1,'Here, card two'),cue(1,'The other cards')+.5),cue(2,'So no card'),cue(2,'But each one')
    cards3(); rows(); mem(lambda i,l,k: 1 if i==l else 0 if k else off(T[i]+.9+l*.1,.5))
    for i in range(3): X,W=slot(0,CX[i]+20,CW-40); frame_(X-8,RY[0]-9,W+16,RY[2]+RH-RY[0]+18,un+i*.3,'par',6,T[1]-.3)
    for i in range(3):
        X,W=slot(0,CX[i]+20,CW-40); [pulse([(X+W/2,316),(X+W/2,710)],un+1.1+i*.3+q*2,un+2.8+i*.3+q*2,TX['yellow'],13) for q in (0,1)]
    for l in range(3): own(l,T[l],no-.2)
    with al(off(bu-.3)): label(1025,850,'no card has the whole model',no+.2,'par',50)
    for i in range(3):
        bx(CX[i]+105,176,300,58,TXTS[i],'in',36,None,bu+i*.2); X,W=slot(0,CX[i]+20,CW-40)
        for r in range(3): pulse([(X+W/2,240),(X+W/2,715)],bu+.5+i*.2+r*1.7,bu+2.1+i*.2+r*1.7,TX['in'],15)
        for l in range(3):
            if l!=i: label(X+W/2,RY[l]+80,'?',bu+.9+i*.2+l*.25,'in',60)
    [pulse([(CX[0]+20,745),(CX[2]+CW-20,745)],.4+r*2.4,2.6+r*2.4,TX['par'],14) for r in (0,1) if 2.6+r*2.4<un+1.5]
def texts(t=-9,every=0):
    for i in range(3): bx(CX[i]+105,176,300,58,TXTS[i],'in',36,None,t+i*every)
def through(l,t,t1,up=False):
    "the words of every card go through layer l"
    rowf(l,t,t1); y0,y1=(RY[l]-14,RY[l]+RH+10)[::-1 if up else 1]
    for i in range(3):
        X,W=slot(0,CX[i]+20,CW-40); k=0
        while t+.2+k*1.1<t1-.7 and k<3: pulse([(X+W/2,y0),(X+W/2,y1)],t+.2+k*1.1,t+1.2+k*1.1,TX['gr' if up else 'in'],15); k+=1
def send(l,t):
    for i in range(3):
        if i!=l: fly(l,l,i,0,t,1.1,old=True)
    frame_(CX[l]+14,RY[l]-6,slot(0,0,CW-40)[1]+12,RH+12,t-.4,'yellow',6,t+1.4)
def s13(b):
    st,on,se,br,us,de,s2,u2,d2,s3,f=cue(0,'The words start'),cue(0,'Only card one'),cue(0,'So it sends'),cue(0,'a broadcast'),cue(1,'Now all cards'),cue(1,'the other two'),cue(2,'The same happens'),cue(2,'The same happens')+1.1,cue(2,'The same happens')+2.4,cue(2,'The same happens')+3.4,cue(2,"That's the")
    cards3(); rows(); texts(.05,.1); S=(se+.2,s2,s3); U=(us,u2,s3+1.1); D=(de+.3,d2+.2,f+2.6)
    mem(lambda i,l,k: 0 if k==1 else 1 if i==l else 0 if k else ez(S[l]+.85,.25)*off(D[l],.5),old=lambda i,l,k: 1); key(.3)
    rowf(0,st,us-.1)
    for l in range(3): send(l,S[l]); through(l,U[l],D[l])
    X,W=slot(0,CX[0]+20,CW-40); frame_(X-6,RY[0]-6,W+12,RH+12,on,'yellow',6,se)
    with al(off(us-.2)): label(1025,850,'broadcast',br,'yellow',56)
    q=min(1e9,us); 
    with al(ez(us)*off(f-.3)): label(1025,850,'send, use, delete',us,INK,52)
    label(1025,850,'forward pass',f,'in',56)
    for i in range(3): pulse([(CX[i]+CW-40,300),(CX[i]+CW-40,715)],f+.3,f+2.4,TX['in'],16)
def s14(b):
    fr,ne,se,ad,up,no=cue(0,'In the backward'),cue(0,'needed again'),cue(0,'every layer is sent'),cue(1,'The gradients are'),cue(1,'Then each card'),cue(1,'At no time')
    cards3(); rows(); texts(); d=(up-se-.6)/3
    S=[se+(2-l)*d for l in range(3)]; W_=[q+1 for q in S]; A_=[q+1.9 for q in S]; E=[q+2.9 for q in S]
    def A(i,l,k):
        if k==2: return 1 if i==l else 0
        if k==0: return 1 if i==l else ez(S[l]+.85,.25)*off(E[l],.4)
        return ez(W_[l]+.5)*(1 if i==l else off(A_[l]+.9,.3))
    mem(A,lambda i,l: ez(up+1+l*.2) if i==l else 0,old=lambda i,l,k: 0 if k==1 else off(up+1+l*.2) if k==2 else 1); key(.3)
    line([(CX[2]+CW+8,RY[2]+RH),(CX[2]+CW+8,RY[0])],TX['gr'],9,ez(fr,1.2),True); label(1025,850,'weights sent again, gradients added up',se,'gr',50) if G_()<up-.2 else label(1025,850,'each card updates its own layer',up,'yellow',50) if G_()<no-.1 else label(1025,850,'no card ever had the whole model',no,'par',50)
    for i in range(3):
        for l in range(3):
            X,Q=slot(0,CX[i]+20,CW-40)
            if i!=l:
                with al(off(S[l])): label(X+Q/2,RY[l]+80,'?',ne+i*.1+l*.1,'in',60)
    for l in range(3): send(l,S[l]); through(l,W_[l],A_[l]+.2,True); flows(l,A_[l],.3); own(l,no+l*.3); upd(l,up+l*.2)
def s15(b):
    g,w,f,k,t3,h=cue(0,'The gradients are'),cue(0,'But the weights'),cue(0,'for the forward'),cue(0,'and again for'),cue(1,'three jobs'),cue(1,'one and a half'); u=580
    label(90,250,'stages 1 and 2',b[0],INK,46,'l'); job(90,285,u,'gradients','gr',.2); job(90+u,285,u,'new weights','par',.4)
    label(90,540,'with stage 3',g-.6,INK,46,'l'); job(90,575,u,'gradients','gr',g); job(90+u,575,u,'weights, forward','par',f); job(90+2*u,575,u,'weights, backward','par',k)
    pulse([(90,725),(80+u,725)],g+.4,g+2,TX['yellow'],14); pulse([(90+u,725),(80+2*u,725)],f+.4,f+1.8,TX['yellow'],14); pulse([(90+2*u,725),(80+3*u,725)],k+.4,k+2,TX['yellow'],14)
    label(90+2*u+u/2,370,'2 jobs',t3+.2,INK,54); 
    for j in range(3): label(90+j*u+u/2,775,str(j+1),t3+j*.4,INK,54)
    label(960,870,'1.5 times as much to send',h,'yellow',56); pulse([(90,725),(1810,725)],h+.4,h+2.6,TX['yellow'],14)
CX8=lambda i: 330+i*380
def both(b,c,i,t,gg,oo,f=1):
    "one card of copy c: its quarter of a layer, and below it the gradients and the optimizer states"
    Y=(262,562)[c]; W=350; x=CX8(i)+16; w=W-32; y=Y+66
    card(CX8(i),Y,W,212,f'card {c*4+i+1}',t)
    with al(ez(t+.3)): layer(x,y,w,62,2)
    for k,(q,xx,ww) in enumerate(((gg,x,w/7-6),(oo,x+w/7,w*6/7))):
        a=xx if c==0 else xx+ww*(1-f)
        with al(ez(q)): ghost(xx,y+72,ww,54,('gr','opt')[k],.6); box(a,y+72,ww*f,54,P[('gr','opt')[k]][1],None,0,6)
def s15b(b):
    fo,sh,tx,mp,md,m4,co,own_,dp,dd,d2=cue(0,'Here are four'),cue(0,'They share every'),cue(0,'and work on'),cue(1,"That's model"),cue(1,'is called the MP'),cue(1,"Here, it's four"),cue(2,'we add a second'),cue(2,'It gets its own'),cue(2,"That's data"),cue(3,'is called the DP'),cue(3,"Here, it's two")
    for i in range(4): both(b,0,i,.2+i*.15,1e9,1e9); both(b,1,i,co+.2+i*.2,1e9,1e9)
    for c,t,q in ((0,.4,tx),(1,co,own_)):
        Y=(262,562)[c]; label(300,Y+90,f'copy {c+1}',t,INK,44,'r'); bx(82,Y+116,226,58,TXTS[c],'in',34,None,q)
        for r in range(8):
            t0=(sh if c==0 else own_+.4)+.3+r*2.3
            if t0+2.1<(b[2] if c==0 else b[3]+.6): pulse([(CX8(0)+40,Y+97),(CX8(3)+310,Y+97)],t0,t0+2.1,TX['yellow'],15)
    frame_(CX8(0)-12,250,3*380+374,236,mp,'purple',6); [pulse([(CX8(0),500),(CX8(3)+350,500)],.8+r*2.4,3+r*2.4,TX['yellow'],14) for r in range(3) if 3+r*2.4<sh+.8]
    if G_()<b[2]-.3: label(1075,560,'four cards share each layer',sh,INK,46); label(1075,650,'model parallelism',mp,'purple',50); label(1075,730,'MP degree: 4',m4-.3,'purple',56)
    else: label(620,858,'MP degree: 4',b[2]-.2,'purple',50)
    for i in range(4): frame_(CX8(i)-6,252,362,532,dp+i*.2,'yellow',5,b[3]+1e9)
    label(1080,858,'data parallelism',dp,'yellow',46) if G_()<dd-.1 else label(1480,858,'DP degree: 2',d2-.3,'yellow',50)
    for r in range(2): [pulse([(CX8(i)+175,440),(CX8(i)+175,690)],dd-.8+i*.15+r*1.7,dd+.8+i*.15+r*1.7,TX['yellow'],14) for i in range(4)]
def s15c(b):
    gg,oo,bu,sa,sp_,ha,mo,ms,zr=cue(0,'with its gradients'),cue(0,'and its optimizer'),cue(0,'But the matching'),cue(0,'the same quarter'),cue(1,'It splits'),cue(1,'So each card'),cue(2,'With more copies'),cue(3,'So Megatron'),cue(3,'And ZeRO')
    f=1-.5*ez(ha+.2,1)
    for c in (0,1):
        label(300,(262,562)[c]+90,f'copy {c+1}',-9,INK,44,'r'); bx(82,(262,562)[c]+116,226,58,TXTS[c],'in',34,None,-9)
        for i in range(4): both(b,c,i,-9,gg+i*.15,oo+i*.15,f)
    [pulse([(CX8(0),482),(CX8(3)+350,482)],.3+r*2.2,2.4+r*2.2,TX['yellow'],14) for r in range(9) if 2.4+r*2.2<sp_+.3]
    with al(off(ms-.4)): [frame_(CX8(i)-6,252,362,532,bu+.2+i*.3,'yellow',6) for i in range(4)]
    for i in range(4):
        for r in range(3): pulse([(CX8(i)+175,430),(CX8(i)+175,730)],sp_+i*.2+r*1.9,sp_+1.6+i*.2+r*1.9,TX['yellow'],15)
    if G_()<bu-.2:
        for (n,c,x),t in zip((('weights','par',560),('gradients','gr',930),('optimizer states','opt',1390)),(.3,gg+.2,oo+.2)): label(x,858,n,t,c,42)
    elif G_()<sp_-.2: label(1075,858,'the same quarter, stored twice',sa,'yellow',48)
    elif G_()<mo-.2: label(1075,858,'DP degree 2: each card keeps half',ha,'yellow',48)
    elif G_()<ms-.4:
        # one bar: the gradients and optimizer states of one quarter, and how much of it a card keeps
        for j,(n,t) in enumerate(((2,mo),(4,mo+.7),(25,mo+1.4))):
            x=130+j*575; label(x,880,f'DP degree {n}',t,INK,38,'l'); w=250
            with al(ez(t)): box(x+275,848,w,40,None,P['opt'][1],3,6); box(x+275,848,w/n,40,P['opt'][1],None,0,4)
    label(700,858,'Megatron-LM: inside a copy',ms,'purple',44); label(1390,858,'ZeRO: between the copies',zr,'yellow',44)
    frame_(CX8(0)-12,250,3*380+374,236,ms,'purple',6); [frame_(CX8(i)-2,256,354,524,zr+i*.2,'yellow',5) for i in range(4)]
    for r in range(3): pulse([(CX8(0)+80,358),(CX8(3)+270,358)],ms+.4+r*1.4,ms+1.7+r*1.4,TX['purple'],15); pulse([(CX8(0)+175+r*570,430),(CX8(0)+175+r*570,730)],zr+.6+r*.4,zr+2.2+r*.4,TX['yellow'],15)
    [pulse([(CX8(0),800),(CX8(3)+350,800)],mo+.6+r*2.2,mo+2.6+r*2.2,TX['yellow'],14) for r in (0,1)]
def s17(b):
    md,dp,no,s1,g1,s2,g2,s3,g3=cue(0,'a model with'),cue(0,'With data par'),cue(0,'But one card'),cue(1,'Stage one'),cue(1,'That leaves'),cue(2,'Stage two'),cue(2,'That leaves'),cue(2,'And with stage'),cue(2,'only about'); B=810; k=4.25
    line([(90,B),(1830,B)],MUT,4,ez(.05)); label(90,250,'7.5 billion parameters, 64 cards',md,INK,42,'l',900)
    V=((15,15,90),(15,15,1.4),(15,.23,1.4),(.23,.23,1.4)); C=('par','gr','opt'); N=('full copy','stage 1','stage 2','stage 3'); T=(.2,s1,s2,s3); Z=('120 GB','31 GB','17 GB','2 GB'); TZ=(dp+1.6,g1,g2,g3)
    for j in range(4):
        x=170+j*430; y=B; q=ez(T[j]+.1,1)
        for v,c in zip(V[j],C): h=v*k*q; y-=h; box(x,y,250,h,P[c][1],None,0,3)
        label(x+125,B+52,N[j],T[j]+.1,INK,42); label(x+125,y-14,Z[j],TZ[j],'yellow',46) if j else label(x+280,B-90*k,Z[0],TZ[0],'yellow',56,'l')
    for j in range(3):
        if j<2: 
            with al(ez(T[j+1])*off(T[j+1]+2.4)): x=170+j*430; h0=(30 if j==0 else 15)*k; box(x-8,B-(120 if j==0 else 30)*k-6,266,(90 if j==0 else 15)*k+8,None,TX['yellow'],7,8)
    line([(130,B-32*k),(1830,B-32*k)],TX['red'],4,ez(no),False,[14,12]); label(1830,B-32*k-18,'32 GB: one card',no+.2,'red',38,'r')
    for n,c,yy,t in (('optimizer states','opt',300,.4),('gradients','gr',360,.6),('weights','par',420,.8)):
        with al(ez(t)): box(1130,yy-30,38,34,P[c][1],None,0,5)
        label(1185,yy,n,t,c,40,'l')
    pulse([(145,B),(145,B-120*k)],md,md+2.2,TX['yellow'],13); pulse([(145,B),(145,B-120*k)],dp,dp+2.2,TX['yellow'],13)
    pulse([(170,B+5),(1830,B+5)],g3+.5,g3+2.5,TX['yellow'],14)
WD=('the','cat','drank')
NUM=(('0.2 −0.7 …','0.5 1.3 …','−0.4 0.8 …'),('0.9 −0.3 …','1.1 0.6 …','0.7 −1.2 …'),('−0.5 1.6 …','0.3 −0.9 …','1.4 0.1 …'))
def s19(b):
    fo,sv,ac,on,ins,ag2,ck,sp,sa,sm,re,ke,ju,ag=cue(0,'In the forward'),cue(0,'gets a list'),cue(0,'These lists'),cue(1,'only what goes'),cue(1,'Everything inside'),cue(1,'is worked out'),cue(1,'This is called'),cue(2,'several cards'),cue(2,'the same text'),cue(2,'and they all save'),cue(3,'ZeRO removes'),cue(3,'Each card keeps'),cue(3,'Just before'),cue(3,'an all-gather')
    PU_=P['purple']
    def acts(x,l,w,a=lambda j:1,sz=38):
        for j in range(3):
            v=a(j); n=NUM[l][j] if w>200 else NUM[l][j].split(' ')[0]+' …'
            if v<.99: ghost(x+j*w,RY[l]+18,w-14,82,'purple',.45*(1-v))
            with al(v): box(x+j*w,RY[l]+18,w-14,82,PU_[0],PU_[1],3,10); text(x+j*w+(w-14)/2,RY[l]+72,n,sz,INK,1,an='c')
    if G_()<b[2]-.05:
        rows(.05)
        for l in range(3):
            with al(ez(.05+l*.1)): layer(230,RY[l],520,RH,4)
            arrow((965,RY[l]+59),(765,RY[l]+20),sv+.6+l*.5,TX['purple'],6)
            if G_()>sv-.4: acts(990,l,226,lambda j: ez(sv+.3+l*.5+j*.15) if G_()>sv else 0,34)
            label(1680,RY[l]+70,f'into layer {l+1}',sv+.8+l*.5,'purple',30,'l',170)
        for j in range(3): bx(250+j*166,232,152,62,WD[j],'in',38,None,.2+j*.1); label(990+j*226+106,304,WD[j],sv+.2+j*.15,'in',40); [pulse([(326+j*166,300),(326+j*166,710)],fo+r*2,fo+2+r*2,TX['in'],14) for r in (0,1)]
        with al(off(b[1]-.3)): label(1330,800,'activations',ac,'purple',56)
        frame_(975,RY[0]-2,695,RY[2]+RH-RY[0]+4,ac,'yellow',6,b[1]-.2); frame_(975,RY[0]-2,695,RY[2]+RH-RY[0]+4,on,'purple',6)
        label(1330,800,'saved: what goes into a layer',on+.2,'purple',44); label(490,790,'inside: queries, keys, values, …',ins+.3,INK,38,w=640); label(490,850,'worked out again',ag2+.2,'gr',44); label(1330,870,'activation checkpointing',ck,'yellow',48)
        [frame_(222,RY[l]-6,536,RH+12,ins+.2+l*.2,'gr',5) for l in range(3)]
        [pulse([(490,725),(490,310)],ag2+.3+r*2.2,ag2+2.2+r*2.2,TX['gr'],15) for r in (0,1,2)]
        [pulse([(990,725),(1650,725)],q,q+2.2,TX['yellow'],14) for q in (ac+.5,ac+3,on+.8)]
        return
    cards3(b[2]-.1,.1); rows()
    for i in range(3): [pulse([(CX[i]+CW/2,300),(CX[i]+CW/2,725)],sp+.6+i*.2+q*2.1,sp+2.5+i*.2+q*2.1,TX['in'],15) for q in (0,1)]
    def a(i,l,j):
        if i==j: return ez(b[2]+.1+i*1.1+l*.1)
        v=ez(b[2]+.1+i*1.1+l*.1)*off(ke+.3+i*.2,.6)
        return max(v,ez(ag+1,.3)) if l==2 else v
    for i in range(3):
        for l in range(3): acts(CX[i]+22,l,160,lambda j:a(i,l,j),36)
        X=CX[i]+22+i*160; frame_(X-7,RY[0]+8,160,RY[2]+RH-RY[0]-14,ke+.2+i*.3,'yellow',6,ju-.2); frame_(CX[i]+6,RY[0]-4,CW-12,RY[2]+RH-RY[0]+8,sm+i*.3,'red',6,re+.4)
        for j in range(3): bx(CX[i]+22+j*160,180,146,56,WD[j],'in',36,None,b[2]+.3+i*.3+j*.1)
    for i in range(3):
        for j in range(3):
            q=ez(ag,1.1)
            if i!=j and 0<q<1: x=lerp(CX[j]+22+j*160,CX[i]+22+j*160,q); box(x,RY[2]+18,146,82,PU_[0],TX['yellow'],5,10)
    label(1025,850,'the same activations three times',sm+.4,'red',48) if G_()<re-.1 else label(1025,850,'each card keeps a part',ke,'purple',48) if G_()<ju-.1 else label(1025,850,'all-gather',ag,'yellow',56)
    frame_(CX[0]+6,RY[2]-6,CX[2]+CW-CX[0]-12,RH+12,ju,'gr',6)
    [pulse([(CX[0]+20,745),(CX[2]+CW-20,745)],b[2]+.4+r*2.3,b[2]+2.5+r*2.3,TX['purple'],14) for r in range(5) if b[2]+2.5+r*2.3<re]
    note('Example numbers. Splitting them by word is only how this drawing does it.')
def s22(b):
    n400,m1,m40,sl,sv,fw,m100=cue(0,'Both sides use'),cue(1,'At 1.5'),cue(2,'At 40 billion'),cue(2,'Megatron-LM alone becomes'),cue(3,'needs an MP'),cue(4,'So the model already'),cue(5,'At 100'); B=720; k=10.4
    label(1610,238,'about 400 cards each',n400,INK,40,w=420); on_=cue(1,'ZeRO runs alone'); cb=cue(2,'the authors combine')
    [pulse([(90,720),(1330,720)],.5+r*2.4,2.7+r*2.4,TX['yellow'],14) for r in (0,1,2) if 2.7+r*2.4<m1+.6]
    for x,t,n in ((273,on_,'ZeRO alone'),(688,cb,'ZeRO + Megatron-LM'),(1103,cb+.3,'ZeRO + Megatron-LM')): label(x,B+98,n,t,'green',34,w=400)
    label(90,238,'speed of each card',.2,INK,42,'l'); line([(90,B),(1330,B)],MUT,4,ez(.05))
    for n,c,x,t in (('with ZeRO','green',560,.5),('Megatron-LM alone','red',860,.3)):
        with al(ez(t)): box(x-52,207,38,34,P[c][1],None,0,5)
        label(x,238,n,t,c,42,'l')
    for j,(n,z,m,t) in enumerate((('1.5 billion',30.3,26.4,m1),('40 billion',36,5,m40),('100 billion',38.7,3.8,m100))):
        x=130+j*415
        for v,c,d,tt in ((z,'green',0,t),(m,'red',150,max(t+.4,sl-.2) if j==1 else t+.4)): h=v*k*ez(tt+.2,.8); box(x+d,B-h,136,h,P[c][1],None,0,5)
        label(x+143,B+50,n,.4+j*.2,INK,40)
    label(700,B+150,'parameters of the model',.6,MUT,34)
    # how many cards share one layer (Table 5, 40 billion parameters: 32 and 4)
    label(1610,300,'cards that share a layer',sv,INK,36,w=420)
    for (n,c,y,t) in ((32,'red',400,sv),(4,'green',650,fw)):
        for i in range(n):
            with al(ez(t+.2+i*.04)): box(1420+(i%16)*25,y+(i//16)*58,20,40,P[c][1],None,0,4)
        label(1420,y-22,f'MP degree {n}',t,c,40,'l')
    for i in (0,1): frame_(1410,390+i*58,414,56,sv+1.8+i*.3,'gray',3)
    label(1420,545,'2 servers: slow',sv+2,'red',36,'l'); label(1420,730,'1 server: fast',fw+.7,'green',36,'l'); label(1610,800,'at 40 billion parameters',sv+.6,MUT,32)
    pulse([(1610,417),(1610,478)],sv+2.4,sv+4,TX['yellow'],13)
    pulse([(90,B),(1330,B)],m100+2,m100+4.4,TX['yellow'],14)
    label(1115,B-38.7*k-18,'10 times',m100+1.6,'yellow',50,w=300)
    pulse([(1610,417),(1610,478)],sv+4.4,sv+6,TX['yellow'],13)
    note('Bar heights are read from Figure 2.')
    pulse([(90,720),(1330,720)],m100+4.8,m100+7,TX['yellow'],14)
    [pulse([(1420,752),(1810,752)],fw+1+r*2.2,fw+3+r*2.2,TX['yellow'],14) for r in (0,1,2)]
    [pulse([(1420,502),(1810,502)],sv+3+r*2.2,sv+5+r*2.2,TX['red'],13) for r in (0,1,2,3) if sv+5+r*2.2<fw+1]
    [pulse([(90,720),(1330,720)],sl+.6+r*2.4,sl+2.8+r*2.4,TX['yellow'],14) for r in range(6) if sl+2.8+r*2.4<sv+1.5]; [pulse([(130,712),(430,712)],m1+1.6+r*2.2,m1+3.4+r*2.2,TX['yellow'],14) for r in range(6) if m1+3.4+r*2.2<m40+.5]; [pulse([(1420,502),(1810,502)],b[4]+r*2.2,b[4]+2+r*2.2,TX['red'],13) for r in (0,1,2) if b[4]+2+r*2.2<fw+.5]
def s22b(b):
    mo,la,sv,cp,n64,f4,n400,f25,cu,st=cue(0,'more and more'),cue(1,'So each layer'),cue(1,'inside one server'),cue(1,'inside one server')+.8,cue(2,'With 64'),cue(2,'four copies'),cue(2,'With 400'),cue(2,"it's 25"),1e9,1e9; [pulse([(100,645),(550,645)],1+r*2.4,3.2+r*2.4,TX['yellow'],14) for r in range(5) if 3.2+r*2.4<la+.5]; label(325,815,'MP degree: 16',cue(1,'The MP degree'),'purple',48)
    # one server: 16 cards that share every layer
    with al(ez(.1)): box(90,300,470,330,NEU,P['gray'][1],4,14)
    for j in range(16):
        with al(ez(.1+j*.05)): layer(110+(j%8)*54,350+(j//8)*130,48,110,1)
    label(325,265,'16 cards share each layer',la,'purple',40,w=520); label(325,690,'1 server',sv,INK,44); label(325,750,'1 copy of the model',cp,'par',44)
    for r in range(3): [pulse([(120,405+q*130),(530,405+q*130)],la+.4+r*2.2+q*.2,la+2.4+r*2.2+q*.2,TX['yellow'],14) for q in (0,1)]
    for k in range(25):
        x=680+(k%9)*128; y=290+(k//9)*165; t=(n64+k*.2) if k<4 else n400+(k-4)*.09
        with al(ez(t)):
            box(x,y,114,140,NEU,P['gray'][1],3,8)
            for j in range(16): box(x+8+(j%4)*25,y+10+(j//4)*31,21,25,P['purple'][1] if j<8 else P['par'][1],None,0,4)
        if k<4: frame_(x-4,y-4,122,148,f4,'yellow',5,n400)
        for q in (0,1):
            if G_()>st: pulse([(x+18,y+38+62*q),(x+96,y+38+62*q)],st+.3+q*.3+(k%5)*.1,st+1.7+q*.3+(k%5)*.1,TX['yellow'],7)
    label(1250,250,'more and more cards',mo,INK,42)
    if G_()<n400: label(1250,860,'64 cards: DP degree 4, so 4 copies',f4,'yellow',50)
    else: label(1250,860,'400 cards: DP degree 25, so 25 copies',f25,'yellow',50)
    frame_(80,290,490,350,cu,'yellow',6); pulse([(690,800),(1810,800)],f25+.4,f25+2.8,TX['yellow'],14); pulse([(690,455),(1190,455)],f4+.2,f4+2,TX['yellow'],14)
def servers2(t,y=250,h=170,name='',c='gray'):
    for i,x in enumerate((90,1310)):
        with al(ez(t+i*.2)): box(x,y,520,h,NEU,P['gray'][1],4,14); text(x+260,y+h+46,f'server {i+1}',36,INK,1,an='c')
def s22c(b):
    di,sl,fa,ev,on,gr,nw,sa,mo,ca=.8,cue(0,'and the network'),cue(0,'With more copies'),cue(1,'results in every'),cue(1,'The copies exchange'),cue(1,'their gradients'),cue(1,'and new weights'),cue(2,'stays the same'),cue(2,'so each card can'),cue(2,'calculates longer'); mt=ca+1.2
    if G_()<b[1]-.3:
        cu=cue(0,'But then the layers')
        for i,x in enumerate((90,1310)):
            with al(ez(.1+i*.3)): box(x,300,520,400,NEU,P['gray'][1],4,14)
            with al(ez(.1+i*.3)): text(x+260,750,f'server {i+1}',42,INK,1,an='c')
            if G_()>=fa-.2: 
                with al(ez(fa+i*.4)): [layer(x+30,350+l*110,460,96,5) for l in range(3)]; text(x+260,340,f'copy {i+1}',34,INK,1,an='c')
        with al(off(fa-.6)):
            for l in range(3):
                # one layer, half of it in each server
                with al(ez(.4+l*.1)): layer(120,350+l*110,460,96,5); layer(1340,350+l*110,460,96,5)
                with al(ez(cu+l*.2)): line([(585,398+l*110),(1335,398+l*110)],TX['red'],7)
                for r in range(7):
                    t=cu+.4+l*.3+r*1.2
                    if t+1.1<fa-.3: pulse([(590,398+l*110),(1330,398+l*110)][::1 if r%2 else -1],t,t+1.1,TX['yellow'],15)
                pulse([(120,455+l*110),(580,455+l*110)],.8+l*.2,cu,TX['yellow'],13); pulse([(1340,455+l*110),(1800,455+l*110)],.8+l*.2,cu,TX['yellow'],13)
            label(960,330,'slow network',sl,'red',48,w=600); label(960,850,'one copy, every layer cut across servers',cu,'red',46)
        label(960,850,'more copies: every layer stays inside one server',fa,'green',46)
        [pulse([(x+40,455+l*110),(x+480,455+l*110)],fa+.7+l*.2+r*1.5,fa+2.1+l*.2+r*1.5,TX['yellow'],14) for x in (90,1310) for l in range(3) for r in range(3)]
    elif G_()<b[2]-.3:
        # one step of training, layer by layer, for the two ways
        for y,n,c,t in ((290,'cards that share a layer','red',b[1]),(600,'copies in different servers','green',on)):
            label(90,y,n,t,c,46,'l')
            for l in range(5):
                with al(ez(t+.2+l*.06)): box(90+l*320,y+40,240,90,P['par'][0],P['par'][1],3,10); text(210+l*320,y+98,f'layer {l+1}',36,INK,1,an='c')
        for l in range(5):
            t=ev-1+l*.4
            with al(ez(t)): box(342+l*320,430,56,60,P['red'][1],None,0,6)
        label(960,540,'in every layer: many times in each step',ev+.6,'red',42)
        for r in range(3): pulse([(90,415),(1690,415)],ev+.8+r*2.6-(2.6 if r==0 else 0)*0,ev+3+r*2.6,TX['yellow'],14)
        for x,t,q,n in ((1480,gr,'gr','gradients'),(1660,nw,'par','weights')): bx(x-20,740,180,76,n,q,32,None,t)
        label(960,870,'only once in each step',cue(1,'only once'),'green',42); pulse([(90,725),(1690,725)],on+.8,on+3,TX['yellow'],14); pulse([(90,725),(1690,725)],nw+.6,nw+2.8,TX['yellow'],14)
    else:
        for y,n,w,c,t in ((290,'little text in each step',300,'gray',b[2]-.2),(570,'with ZeRO: more text in each step',1150,'green',mo)):
            label(90,y,n,t,INK if c=='gray' else 'green',46,'l'); W=w*ez(t+.3,1.2)
            with al(ez(t+.2)):
                if W>12: box(90,y+40,W,110,P['par'][0],P['par'][1],4,10)
                if W>w*.9: text(90+w/2,y+110,'calculate',42,INK,1,an='c')
            bx(98+w,y+40,250,110,'send','red',42,None,t+1.4)
        for y,x in ((290,398),(570,1248)): frame_(x-6,y+34,262,122,sa+(.4 if y<400 else 0) if y<400 else mo+1.8,'yellow',6)
        label(700,400,'the same size',sa+.5,'yellow',42,'l'); label(960,850,'less waiting for the network',mt,'yellow',50)
        for t0 in (b[2]+1.6,sa+1.2,): pulse([(90,455),(640,455)],t0,t0+2,TX['yellow'],14)
        pulse([(90,735),(1490,735)],mo+2,mo+4.4,TX['yellow'],14); pulse([(90,735),(1490,735)],ca+.3,ca+2.8,TX['yellow'],14); pulse([(90,735),(1490,735)],mt+1,mt+3,TX['yellow'],14)
    [pulse([(90,560),(1690,560)],b[1]+.8+r*2.4,b[1]+2.9+r*2.4,TX['yellow'],14) for r in (0,1,2) if b[1]+2.9+r*2.4<on]
def s23(b):
    N=(64,128,256,400); Z=(1.64,4.8,10,14.6); L=(1.64,3.28,6.56,10.25); m,tw,bu,mo,ro=0,cue(0,'If each card'),cue(1,'But combined'),cue(1,'With more copies'),cue(1,'So it has'); B=770; k=33
    line([(90,B),(1830,B)],MUT,4,ez(.05)); label(90,240,'speed of all cards together',.2,INK,42,'l')
    for j in range(4):
        x=170+j*430; t=.2+j*.15; h=L[j]*k*ez(tw+j*.4 if j else .3,.8); box(x,B-h,140,h,P['gray'][1],None,0,5); label(x+150,B+52,f'{N[j]} cards',t,INK,42)
        h=Z[j]*k*ez(bu+.2+j*.4 if j else .5,.8); box(x+155,B-h,140,h,P['green'][1],None,0,5)
    for n,c,yy,t in (('twice the cards, twice the speed','gray',310,tw),('ZeRO + Megatron-LM','green',370,.5)):
        with al(ez(t)): box(90,yy-32,38,36,P[c][1],None,0,5)
        label(145,yy,n,t,c,40,'l')
    label(960,890,'smaller parts, so more room for text on each card',ro,'yellow',46); pulse([(200,B+6),(1800,B+6)],m,m+2.4,TX['yellow'],14); pulse([(200,B+6),(1800,B+6)],tw+2.2,tw+4.6,TX['yellow'],14); pulse([(200,B+6),(1800,B+6)],ro+.6,ro+3,TX['yellow'],14)
    note('Read from Figure 3, for a model with 60 billion parameters.',y=915) if False else None
    [pulse([(200,776),(1800,776)],bu+3+r*2.6,bu+5.2+r*2.6,TX['yellow'],14) for r in (0,1,2)]
def s24(b):
    al_,on,no,wr,od,ze,bi=cue(0,'ZeRO works alone'),cue(0,'so the MP degree'),cue(0,'No layer is'),cue(1,'You only'),cue(2,'Ordinary data'),cue(2,'ZeRO alone'),cue(3,'because every')
    for l in range(3):
        with al(ez(.05+l*.1)): layer(190,330+l*140,420,124,4)
    label(400,290,'one card: all layers',.2,'par',44)
    with al(ez(wr)): box(110,215,580,565,None,TX['green'],8,24); text(400,850,'ZeRO',56,TX['green'],1,an='c')
    pulse([(110,215),(690,215),(690,780),(110,780),(110,215)],wr+.4,wr+2.6,TX['yellow'],15)
    label(820,250,'128 cards',.3,INK,46,'l'); label(1090,250,'MP degree 1: no layer is shared',on,'purple',44,'l',760)
    label(820,340,'largest model',.5,INK,44,'l')
    line([(820,370),(820,780)],MUT,4,ez(.5))
    for y,n,v,w,c,t,tc in ((445,'ordinary data parallelism','1.4 billion',940*1.4/13,'gray',od,INK),(655,'ZeRO alone','13 billion',940,'green',ze,BG)):
        label(824,y-22,n,.6,INK if c=='gray' else 'green',42,'l'); ghost(824,y,940,100,'gray',.5*ez(.6)); box(824,y,w*ez(t+.2,1),100,P[c][1],None,0,5)
        label(824+w+30 if c=='gray' else 1294,y+66,v,t+.9,tc,52,'l' if c=='gray' else 'm')
    pulse([(824,770),(1764,770)],ze+1.4,ze+3.4,TX['yellow'],14); pulse([(824,558),(1764,558)],od+1,od+3,TX['yellow'],14)
    label(1294,850,'every card still stores all the weights',bi,'par',46); frame_(176,318,448,430,bi,'yellow',6); [pulse([(200,762),(600,762)],b[3]+.3+r*2.2,b[3]+2.3+r*2.2,TX['yellow'],14) for r in (0,1,2)]
    [pulse([(200,315),(400,315),(400,745)],.9+r*2.5,3+r*2.5,TX['in'],14) for r in range(9) if 3+r*2.5<b[1]+.9]
def s26(b):
    st,no,tr,fi,ye=cue(0,'Stage three'),cue(0,"hadn't built"),cue(1,'a trillion'),cue(1,'may fit'),cue(1,'but training')
    for i,(n,c) in enumerate((('optimizer states','opt'),('gradients','gr'),('parameters','par'))):
        bx(90+i*590,240,560,120,f'{i+1}  {n}',c,46,None,.1+i*.15); label(370+i*590,425,'built and tested' if i<2 else 'only worked out',(.4+i*.2) if i<2 else st+.8,'green' if i<2 else 'red',44)
    frame_(1258,228,584,144,no,'red',7)
    pulse([(90,372),(1830,372)],.9,3,TX['yellow'],14); pulse([(1262,372),(1838,372)],no+.6,no+2.8,TX['red'],14)
    label(90,560,'a trillion parameters',tr,INK,48,'l'); label(90,650,'memory: fits on 1,024 cards',fi+.2,'green',44,'l')
    label(90,735,'time',ye-.2,INK,44,'l')
    for i in range(14):
        with al(ez(ye+i*.13)): box(230+i*108,690,98,80,P['red'][1] if i>11 else P['gray'][1],None,0,8)
    label(878,840,'more than a year',cue(1,'more than a year'),'red',50); pulse([(230,790),(1740,790)],ye+1.6,ye+3.4,TX['yellow'],14)
def s27(b):
    o,g,p,ea,mi,to=cue(0,'the optimizer'),cue(0,'the gradients'),cue(0,'and the parameters'),cue(0,'Each card looks'),cue(2,'What the other'),cue(2,'So together'); mg,zz=cue(1,'That one splits'),cue(1,'and ZeRO removes')
    label(560,890,'Megatron-LM: inside a copy',mg,'purple',42); label(1430,890,'ZeRO: between the copies',zz,'yellow',42); pulse([(CX[0],745),(CX[2]+CW,745)],mg,mg+2,TX['purple'],14); pulse([(CX[0],745),(CX[2]+CW,745)],zz,zz+2.2,TX['yellow'],14)
    cards3(); rows(); T=(p,g,o); mem(lambda i,l,k: 1 if i==l else off(T[k]+.3,.7)); leg((p,g,o),820)
    for l in range(3): own(l,ea+l*.35)
    for l in range(3):
        for r in range(3):
            for i in range(3):
                if i!=l: fly(l,l,i,0,mi+.3+l*.7+r*2.3,1.1)
    [pulse([(CX[0],745),(CX[2]+CW,745)],ea+1.6+r*2.4,ea+3.6+r*2.4,TX['yellow'],14) for r in (0,1)]
