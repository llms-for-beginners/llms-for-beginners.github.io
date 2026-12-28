import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one picture all the way through: arrows on a map, with their lists beside it. blue = you / query, orange = film 1 / keys, purple = film 2, green = score
META={'s00':(-1,'','Title'),'s01':(0,'The idea','Which film fits you?'),'s02':(0,'Vectors','A list becomes an arrow'),'s03':(1,'The dot product','Multiply in pairs, then add'),'s04':(2,'Direction','Turn one arrow'),'s05':(2,'Length','A longer arrow'),'s06':(2,'Longer lists','The same rule for long lists'),'s07':(3,'Section 3.2.1','Dot products in the Transformer'),'s08':(4,'In short','What to remember')}
FIG={'s07':'Drawn from Equation 1'}
CH=['The idea','The rule','A closer look','In the paper','In short']
YOU,F1,F2=(1,4),(1,3),(4,0)
def poly(pts,c):
    if kit.G.probe or kit.G.alpha<=.003: return
    x=kit.ctx; x.new_path(); [x.line_to(*p) for p in pts]; x.close_path(); kit.src(c); x.fill()
def heart(cx,cy,r,c='#F2839B'): poly([(cx+r*math.sin(a)**3,cy-r/16*(13*math.cos(a)-5*math.cos(2*a)-2*math.cos(3*a)-math.cos(4*a))) for a in [i*math.pi/40 for i in range(80)]],c)
def burst(cx,cy,r,c='#FFC04D'): poly([(cx+math.cos(i*math.pi/9)*r*(1 if i%2 else .55),cy+math.sin(i*math.pi/9)*r*(1 if i%2 else .55)) for i in range(18)],c)
def poster(cx,y,k,c,q,qi):
    "a piece of film with a picture on it: k=1 a love story, k=2 an action film"
    with al(ez(q)):
        box(cx-170,y,340,230,P[c][0],P[c][1],4,12)
        for i in range(7):
            for Y in (y+12,y+194): box(cx-150+i*44,Y,28,24,P[c][1],None,0,5)
    with al(ez(qi)):
        if k==1: heart(cx-20,y+112,62); burst(cx+92,y+142,26)
        else: burst(cx,y+115,74)
def meter(cx,y,v,c,t):
    for i in range(4):
        box(cx-130+i*70,y,62,64,'#1B2027','#4A5361',2,8)
        with al(ez(t+i*.15,.3) if i<v else 0): box(cx-130+i*70,y,62,64,P[c][1],None,0,8)
def s00(b): T(b,['The dot product:','how alike are two lists?'],1,'How a network learns','1706.03762','web.stanford.edu/class/cs224n'); arrow((1330,760),(1450,420),-1,TX['in'],14); arrow((1330,760),(1560,450),-1,TX['w'],14)
def s01(b):
    C=(420,1000,1530); a,r=cue(0,'a little action'),cue(0,'and a lot of'); f1,f2=cue(1,'The first film'),cue(1,'The second one'); l=cue(0,'one number for')
    person(C[0],325,58,.1,'in'); label(C[0],505,'you',.2,'in',46)
    poster(C[1],225,1,'w',.3,f1); poster(C[2],225,2,'p',.5,f2); label(C[1],505,'film 1',.4,'w',46); label(C[2],505,'film 2',.6,'p',46)
    label(90,592,'action',a,INK,40,'l'); label(90,722,'romance',r,INK,40,'l')
    for cx,V,c,q in ((C[0]+20,YOU,'in',(a,r)),(C[1],F1,'w',(f1+.3,f1+.8)),(C[2],F2,'p',(f2+.3,f2+.8))):
        for i in (0,1):
            with al(ez(q[i])): meter(cx,545+i*130,V[i],c,q[i]+.2)
            label(cx+190,592+i*130,str(V[i]),(l,cue(0,'one for romance'))[i] if c=='in' else q[i]+.6,c,56)
    z=cue(2,'which one'); 
    with al(ez(z)): box(C[1]-215,205,475,575,None,TX['yellow'],5,18)
    label(960,880,'how could a computer tell?',cue(2,'But a computer'),'yellow',50)
OX,OY,U=170,850,125
def tip(v,u=U): return OX+v[0]*u,OY-v[1]*u
def mapp(u=U,up=4,t=-1,r=4):
    plane(OX,OY,u,0,r,0,up,t); label(OX+r*u+20,OY+48,'action',t,'gray',36,'r'); label(OX-70,OY-up*u-28,'romance',t,'gray',36,'l')
CX=(1000,1250); RY=(290,460,650)
def heads(t=-1): label(CX[0]+85,262,'action',t,'gray',36); label(CX[1]+85,262,'romance',t,'gray',36)
def lst(y,n,V,c,t,every=.3):
    label(970,y+72,n,t,c,46,'r')
    for i in (0,1): bx(CX[i],y,170,110,str(V[i]),c,60,None,t+.1+i*every)
def s02(b):
    ar,ri,up=cue(0,'as an arrow'),cue(0,'Action goes'),cue(0,'and romance goes')
    mapp(t=.1); heads(.1); lst(RY[0],'you',YOU,'in',.1,.1)
    if G_()<b[1]:
        line([(OX,OY),(OX+U,OY)],TX['yellow'],12,ez(ri,.8),True); line([(OX+U,OY),(OX+U,OY-4*U+14)],TX['yellow'],12,ez(up,1),True)
        label(1210,560,'vector',cue(0,'is called'),'in',90); label(1210,625,'a list of numbers',cue(0,'A list of'),INK,42)
    vec(OX,OY,U,YOU,'in',up+1.1,13); label(tip(YOU)[0]+24,tip(YOU)[1]+6,'you',up+1.3,'in',42,'l')
    if G_()>b[1]-.1:
        f1,f2=cue(1,'The first arrow'),cue(1,'The second one')
        lst(RY[1],'film 1',F1,'w',b[1]+.1); vec(OX,OY,U,F1,'w',f1,11); label(tip(F1)[0]+24,tip(F1)[1]+26,'film 1',f1+.2,'w',42,'l')
        lst(RY[2]-20,'film 2',F2,'p',f2-.2); vec(OX,OY,U,F2,'p',f2+.1,11); label(tip(F2)[0]-10,OY-30,'film 2',f2+.3,'p',42,'r')
        label(1210,860,'good match = same direction',cue(2,'So a good'),'yellow',50,w=1000)
        for i,y in enumerate((RY[1],RY[2]-20)): bx(1515,y,170,110,'?','out',60,None,cue(2,'into one number')+i*.4)
def sums(PR,r,t,cols=('gray','gray')):
    "the third row: products, plus, equals, score. t: product 1, product 2, plus, score"
    line([(CX[0]-10,612),(CX[1]+180,612)],MUT,5,ez(t[0]-.2))
    for i in (0,1): bx(CX[i],RY[2],170,110,str(PR[i]),cols[i],60,None,t[i])
    label(1210,RY[2]+74,'+',t[2],INK,64); label(1465,RY[2]+74,'=',t[3],INK,64); bx(1515,RY[2]-10,230,130,str(r),'out',78,None,t[3]+.1)
def sbar(k,n,v,c,t,u=28):
    y=802+k*62; label(970,y+36,n,t,c,40,'r'); box(1000,y,v*u*ez(t,.8),46,P['out'][1],None,0,8); label(1000+v*u+22,y+38,str(v),t+.5,'out',44,'l')
def s03(b):
    mapp(); heads(); lst(RY[0],'you',YOU,'in',-1); g=G_(); vec(OX,OY,U,YOU,'in',-1,13); label(tip(YOU)[0]+24,tip(YOU)[1]+6,'you',-1,'in',42,'l')
    hi=cue(2,'In the first film'); two_=b[1]<=g<hi
    for v,c,n,on in ((F1,'w','film 1',not two_),(F2,'p','film 2',two_ or g<.6)):
        with al((1 if on else .28) if g>.6 or v==F1 else 1-.72*ez(.1)):
            vec(OX,OY,U,v,c,-1,11); label(tip(v)[0]+(24 if v==F1 else -10),tip(v)[1]+(26 if v==F1 else -30),n,-1,c,42,'l' if v==F1 else 'r')
    a,r,s,z=cue(0,'Multiply action'),cue(0,'Multiply romance'),cue(0,'Then add'),cue(0,"That's the score")
    if g<b[1]:
        lst(RY[1],'film 1',F1,'w',-1); [label(CX[i]+85,446,'×',(a,r)[i],'yellow',56) for i in (0,1)]; sums((1,12),13,(a+.5,r+.5,s,z)); sbar(0,'film 1',13,'w',z+.7)
    elif g<hi:
        t=b[1]; e=cue(1,'Its score'); lst(RY[1],'film 2',F2,'p',t); [label(CX[i]+85,446,'×',-1,'yellow',56) for i in (0,1)]; sums((4,0),4,(t+.5,t+.9,t+1.2,e-.2)); sbar(0,'film 1',13,'w',-1); sbar(1,'film 2',4,'p',e+.3)
    else:
        lst(RY[1],'film 1',F1,'w',hi,0); [label(CX[i]+85,446,'×',-1,'yellow',56) for i in (0,1)]; sums((1,12),13,(hi+.2,hi+.2,-1,hi+.2)); sbar(0,'film 1',13,'w',-1); sbar(1,'film 2',4,'p',-1)
    w=cue(1,'So the first film')
    if g<b[2]-.05: 
        with al(ez(w)): box(840,792,740,64,None,TX['yellow'],5,12)
    e=cue(1,'just like'); [pulse([(OX,OY),tip(v)],e+i*.2,e+2.2+i*.2,TX['yellow'],16) for i,v in enumerate((YOU,F1))]
    q=cue(2,'You love romance')
    with al(ez(q)*(1-ez(b[3]))): box(CX[1]-14,276,198,498,None,TX['yellow'],6,16)
    m=cue(2,'so the pair'); pulse([(CX[1]+85,RY[2]+55),(1630,RY[2]+55),(1630,825),(1370,825)],m,m+2.4,TX['yellow'],16)
def s04(b):
    cx,cy,u=520,560,82; g=G_(); plane(cx,cy,u,4,4,4,4,.1); th0=math.degrees(math.atan2(3,1)); my=math.degrees(math.atan2(4,1)); R_=math.sqrt(10)
    t0,t1,t2,t3=cue(0,'and we turn'),cue(1,'At a right')-.9,cue(2,'Turn it further'),cue(2,'Now the arrows')
    th=th0+(my-th0)*ez(t0,.9)-28*ez(t0+1,1); th=lerp(th,my,ez(cue(0,'While both')-.5,.9)); th=lerp(th,my-90,ez(t1,1.6)); th=lerp(th,my-180,ez(t2,max(1.5,t3-t2)))
    v=(R_*math.cos(math.radians(th)),R_*math.sin(math.radians(th))); sc=v[0]*1+v[1]*4
    o=cue(0,'numbers below'); a0=1-ez(t0,.6)
    with al(a0): line([(cx,cy),(cx-4*u,cy)],TX['yellow'],8,ez(o,.9)); line([(cx,cy),(cx,cy+4*u)],TX['yellow'],8,ez(o+.5,.9))
    vec(cx,cy,u,YOU,'in',-1,13); vec(cx,cy,u,v,'w',-1,11); label(cx+u+30,cy-4*u+16,'you',.2,'in',42,'l')
    k=(v[0]/R_,v[1]/R_); label(cx+(v[0]*u+k[0]*75),cy-(v[1]*u+k[1]*42)+(14 if abs(k[1])<.9 else 14)+0,'film',.2,'w',42) if abs(th-my)>12 else label(cx+v[0]*u+40,cy-v[1]*u+40,'film',.2,'w',42,'l')
    arc=lambda r,a,z:[(cx+r*u*math.cos(math.radians(a+(z-a)*i/30)),cy-r*u*math.sin(math.radians(a+(z-a)*i/30))) for i in range(31)]
    line(arc(1.7,my-6,my-174),TX['yellow'],7,ez(cue(3,'depends'),1.2),True); e=cue(3,"The length"); pulse([(cx,cy),(cx+v[0]*u,cy-v[1]*u)],e,e+1.4,TX['yellow'],18)
    # the gauge: how high the score is
    X=1190; H=300; label(X+45,225,'score',.4,'out',44)
    with al(ez(.3)): box(X,cy-H,90,2*H,'#1B2027','#4A5361',3,10)
    h=H*sc/13.04
    with al(ez(.5)): box(X,cy-h if h>0 else cy,90,max(2,abs(h)),P['out' if h>0 else 'err'][1],None,0,6); line([(X-30,cy),(X+120,cy)],INK,5)
    for y,n,s,c,t in ((cy-H+45,'13','same way','out',cue(0,'the score is high')),(cy+18,'0','right angle',INK,cue(1,'the score is zero')),(cy+H-10,'−13','opposite','err',t3)): label(X+240,y,n,t,c,66); label(X+330,y-6,s,t+.2,c,46,'l')
def s05(b):
    d=cue(0,'twice as long'); n=cue(0,'Both of its'); s=cue(0,'and the score'); q=ez(.1,.9); u=lerp(125,85,q); g=G_(); k=1+ez(d,1)
    mapp(u,6 if g>1 else 4,-1,4); vec(OX,OY,u,YOU,'in',-1,13); x,y=tip(YOU,u); label(x-15,y-24,'you',1,'in',42)
    v=(F1[0]*k,F1[1]*k); vec(OX,OY,u,v,'w',-1,11); x,y=tip(v,u); label(x+24,y+20+(30 if k<1.2 else 0)+(24 if k<1.2 else 0),'film 1',-1,'w',42,'l')
    heads(); lst(RY[0],'you',YOU,'in',-1); [label(CX[i]+85,446,'×',-1,'yellow',56) for i in (0,1)]
    lst(RY[1],'film 1',F1 if g<n else (2,6),'w',-1 if g<n else n,0)
    sums((1,12),13,(-1,)*4) if g<s else sums((2,24),26,(s,s+.2,-1,s+.6))
    sbar(0,'film 1',13,'w',-1); sbar(1,'twice as long',26,'w',s+1)
    pulse([(OX,OY),(x,y)],s+1.6,s+3.8,TX['yellow'],16)
    with al(ez(cue(1,'but also'))): box(CX[0]-14,RY[1]-12,448,134,None,TX['yellow'],6,16)
    for i in (0,1): bx(1500,RY[i],170,110,'…',('in','w')[i],60,None,cue(1,'And what if')+.4+i*.4)
A_=(.25,1,.7,.4,.9,.15,.6,.8,.3,.5); B_=(.25,.75,.8,.2,.7,.6,.2,.9,.4,.6)
def cell(x,y,w,h,v,c,q):
    "a number as a glass that is filled up to v"
    with al(ez(q,.35)): box(x,y,w,h,P[c][0],P[c][1],3,8); box(x+7,y+h-7-(h-14)*v,w-14,(h-14)*v,P[c][1],None,0,5)
def s06(b):
    m=cue(0,'Say the lists'); p=cue(0,'Multiply each'); s=cue(0,'Then add up'); X=lambda i:268+i*125
    label(240,372,'you',.1,'in',46,'r'); label(240,532,'film',.1,'w',46,'r')
    for i in range(10):
        q=.1 if i<2 else m+.5+(i-2)*.25; cell(X(i),300,104,120,A_[i],'in',q); cell(X(i),460,104,120,B_[i],'w',q)
        if i<4: label(X(i)+52,275,('action','romance','comedy','music')[i],(.1,.1,cue(0,'comedy'),cue(0,'music'))[i],'gray',29,w=122)
        label(X(i)+52,457,'×',p+i*.2,'yellow',46); h=170*A_[i]*B_[i]; z=ez(p+.4+i*.2,.5); box(X(i)+12,790-h*z,80,h*z,P['out'][1],None,0,5)
    label(X(4)+113,275,'and more …',cue(0,'and much more'),'gray',32,'l',w=300)
    line([(X(0),795),(X(9)+104,795)],MUT,4,ez(p)); label(246,740,'each pair',p+.3,'out',36,'r',w=170)
    tot=sum(a*c for a,c in zip(A_,B_))*110; z=ez(s+.4,1.4)
    arrow((1515,700),(1605,700),s+.1,TX['out'],8); box(1620,790-tot*z,150,tot*z,P['out'][1],None,0,8); label(1695,850,'one score',s+.6,'out',46,w=270); label(1560,675,'+',s,'out',60)
    pulse([(X(0),815),(1560,815),(1560,740),(1615,740)],s+1.8,s+4,TX['yellow'],16)
    e=cue(1,'You can'); pulse([(X(0),440),(X(9)+104,440)],e,e+3,TX['in'],16)
    e=cue(1,'how well'); pulse([(X(0),440),(1550,440),(1550,740),(1615,740)],e+.3,e+2.8,TX['yellow'],16)
    label(880,890,'how well do the two lists fit?',cue(1,'But you still'),'yellow',50)
    if G_()>b[2]-.1:
        q=cue(2,"The Transformer"); 
        with al(ez(q)): box(252,284,1262,312,None,TX['yellow'],6,14)
        e=cue(2,'we compared'); pulse([(X(0),440),(X(9)+104,440)],e,e+2.2,TX['yellow'],16)
SENT='the cat saw the milk so it drank'.split()
KEYV={'cat':(.9,.2,.8,.3,.7,.9),'saw':(.1,.8,.2,.9,.2,.1),'milk':(.3,.5,.7,.2,.3,.4)}; QV=(.9,.1,.9,.2,.8,.8)
def s07(b):
    g=G_(); it=cue(0,'the word “it”'); qu,ta=cue(1,'So “it” gets'),cue(1,"It's like your taste"); ke,fi=cue(1,'And every word'),cue(1,"It's like a film"); m,d,h=cue(2,'Now the query'),cue(2,'and each pair'),cue(2,'cat fits'); sc=cue(3,'So the paper')
    big=1-ez(b[1]-.2,.8); y0=lerp(200,430,big); W_=195; hh=lerp(76,130,big)
    for i,w in enumerate(SENT):
        k='in' if w=='it' and g>it else 'w' if w in KEYV and g>ke else 'gray'
        with al(ez(.1+i*.17,.3) if g<b[1] else 1): box(122+i*212,y0,W_,hh,P[k][0],P[k][1],3,12); text(122+i*212+W_/2,y0+hh/2+16,w,lerp(42,54,big),INK,1,an='c')
    lk=cue(0,'the model has'); e=cue(0,'the cat saw')
    if g<b[1]: pulse([(140,y0+hh+30),(1790,y0+hh+30)],e,it-.6,TX['yellow'],16)
    if g<b[1]:
        for i in (1,2,4): x0,x1=122+6*212+W_/2,122+i*212+W_/2; path([(x0,y0+hh+8),(x0,y0+hh+70+i*22),(x1,y0+hh+70+i*22),(x1,y0+hh+12)],lk+i*.15,TX['yellow'],6)
        return
    n=cue(4,'how much each'); f=b[4]+.2
    for i,a,y in ((1,.75,430),(2,.08,600),(4,.25,770)):
        with al(ez(n)*a): box(122+i*212,y0,W_,hh,P['w'][1],None,0,12)
        with al(ez(n)): text(122+i*212+W_/2,y0+hh/2+16,SENT[i],42,INK,1,an='c')
        pulse([(1290,y),(1240,y),(1240,310),(122+i*212+W_/2,310),(122+i*212+W_/2,280)],f,n+.3,TX['yellow'],14)
    qu=max(qu,b[1]+.65)
    label(260,560-95,'query of “it”',qu,'in',46); [cell(95+i*56,500,50,130,v,'in',qu+.3+i*.07) for i,v in enumerate(QV)]; label(260,690,'what am I looking for?',ta,INK,32,w=350)
    KY=(370,540,710); label(1015,345,'keys',ke,'w',46); shr=lerp(1+.13*ez(cue(3,'can get very')-.2,1.2),.42/1,ez(sc+.6,1.2))
    for k,(w,V) in enumerate(KEYV.items()):
        y=KY[k]; bx(700,y,150,120,w,'w',48,None,ke+k*.3); [cell(870+i*52,y,46,120,v,'w',ke+.2+k*.3+i*.05) for i,v in enumerate(V)]
        line([(440,565),(585,y+60)],TX['in'],6,ez(m+k*.25)); line([(655,y+60),(695,y+60)],TX['in'],6,ez(m+.3+k*.25))
        with al(ez(d+k*.3)): dot(620,y+60,34,P['yellow'][1]); dot(620,y+60,9,BG)
        S_=sum(a*c for a,c in zip(QV,V))*165; arrow((1190,y+60),(1265,y+60),d+.2+k*.3); box(1285,y+22,S_*ez(d+.4+k*.3,.8)*shr,76,P['out'][1],None,0,8)
    label(1015,880,'what do I offer?',fi,INK,36,w=420); label(1290,345,'scores',d+.3,'out',46,'l')
    hs=sum(a*c for a,c in zip(QV,KEYV['cat']))*165
    with al(ez(h)*(1-ez(sc))): label(1285+hs/2,442,'highest',-1,BG,40)
    pulse([(122+6*212+W_/2,285),(122+6*212+W_/2,310),(122+212+W_/2,310),(122+212+W_/2,285)],h+1,h+3.4,TX['yellow'],16)
    x=1370; q=sc+.6
    with al(ez(q)): box(x-20,845,480,76,P['yellow'][0],P['yellow'][1],3,12)
    label(x,897,'scores ÷ √d',q,'yellow',44,'l'); label(x+tw('scores ÷ √d',44,1)+3,909,'k',q,'yellow',28,'l'); label(x+440,897,'scaled',cue(3,'scaled'),INK,40,'r',w=170)
    note('Three of the eight words are drawn. The lists and scores are an example.')
def s08(b): short([('vector: a list of numbers, or an arrow','in',.2),('dot product: multiply in pairs, then add','w',cue(0,'The dot')),('better lined up: a higher score','out',cue(0,'The better'))])
