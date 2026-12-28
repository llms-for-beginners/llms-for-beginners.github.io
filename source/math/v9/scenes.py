import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one word, "hugs", all the way through. bricks: blue = letters, yellow = glued pieces, orange = whole words and the table
META={'s00':(-1,'','Title'),'s01':(0,'The idea','Bricks for building words'),'s02':(1,'Byte pair encoding','Glue the most common pair'),'s03':(1,'The vocabulary','Building words from the box'),'s04':(2,'Embeddings','A number picks a row'),'s05':(2,'Embeddings','A map of words'),'s06':(3,'Section 2.1','How LLaMA cuts its text'),'s07':(4,'In short','What to remember')}
FIG={}
CH=['The idea','The rule','A closer look','In the paper','In short']
def brick(x,y,w,s,c,t=None,h=100,sz=54):
    "a toy brick with studs on top. t: second or None"
    n=max(1,int(w//70)); q=1 if t is None else ez(t,.35)
    with al(q):
        for i in range(n): box(x+w*(i+.5)/n-17,y-15,34,24,P[c][1],None,0,6)
        box(x,y,w,h,P[c][0],P[c][1],4,10); text(x+w/2,y+h/2+sz*.36,s,sz,INK,1,an='c')
CW,GP=92,10
wide=lambda s:len(s)*CW+(len(s)-1)*GP
def build_(x,y,L,c,t,every=.15,gap=GP):
    for i,s in enumerate(L): brick(x,y,wide(s),s,c(s),t+i*every); x+=wide(s)+gap
    return x
col=lambda s:'yellow' if len(s)>1 else 'in'
def kinds(x,y,w,h,n,cols,c,t,tf):
    "an open box filled with n kinds of bricks"
    with al(ez(t)): line([(x,y),(x,y+h),(x+w,y+h),(x+w,y)],MUT,6)
    rows=-(-n//cols); cw=(w-24)/cols; ch=min((h-16)/rows,cw); f=ez(tf,1.2)
    for i in range(n):
        if f*n>i: box(x+12+(i%cols)*cw+cw*.1,y+h-10-(i//cols+1)*ch+ch*.12,cw*.8,ch*.78,P[c if not isinstance(c,(list,tuple)) else c[i%len(c)]][1],None,0,4)
def s00(b):
    T(b,['Tokens and embeddings:','how words become numbers'],9,'Attention and memory','2302.13971','cs336.stanford.edu')
    brick(1300,420,wide('hug'),'hug','yellow'); brick(1300+wide('hug')+GP,420,CW,'s','in'); line([(1450,540),(1450,600)],MUT,6,1,True); line([(1652,540),(1652,600)],MUT,6,1,True)
    for x,V in ((1412,(.9,.2,.6,.4)),(1614,(.3,.8,.1,.7))):
        for i,v in enumerate(V): box(x,615+i*58,76,50,mix(P['w'][0],P['w'][1],v),None,0,8)
def s01(b):
    f,m=cue(0,'That takes'),cue(0,'But every'); o,hu,nw=cue(1,'Or you'),cue(1,'the box gets'),cue(1,'and a new'); p,tk=cue(2,'something in'),cue(2,'These pieces')
    build_(330,275,list('hugs'),col,.2,.4); label(110,340,'letters',cue(0,'from single'),'in',46,'l',210); kinds(1010,245,250,150,14,7,'in',f-.3,f); label(1310,320,'few kinds,',f+.4,'in',44,'l',480); label(1310,375,'but many bricks',m,'err',44,'l',480)
    brick(330,500,wide('hugs'),'hugs','w',o+.3); label(110,565,'words',o+.6,'w',46,'l',210); kinds(1010,460,250,160,160,16,'w',o+1,hu); label(1310,545,'a huge box,',hu+.3,'w',44,'l',480); label(1310,600,'and nothing for new words',nw,'err',44,'l',500)
    build_(330,735,['hug','s'],col,p,.3); label(110,800,'pieces',p+.4,'yellow',46,'l',210); kinds(1010,705,250,150,40,10,('in','yellow'),p+.4,p+.8); label(1310,805,'tokens',tk,'yellow',64,'l',480)
    with al(ez(cue(2,'But how'))): box(312,705,wide('hugs')+36,148,None,TX['yellow'],6,14)
WORDS=['hug','pug','hug','hugs']
VOC=['h','u','g','p','s','ug','hug']
def text4(y,t,u=1e9,h=1e9,ring=None):
    "the tiny text: four words of letter bricks. From second u on, u and g are one brick. From h on, h and ug too"
    x=192; G=G_()
    for k,w in enumerate(WORDS):
        L=list(w); X=[x+i*(CW+GP) for i in range(len(w))]
        a=ez(u,.4) if w!='' else 0; c=ez(h,.4) if w[0]=='h' else 0; ug=ez(u,.4)
        for i,s in enumerate(L):
            inh=i==0 and w[0]=='h'; gl=(1-ug) if i in(1,2) else (1-c) if inh else 1
            with al(gl): brick(X[i],y,CW,s,'in',t+(k*3+i)*.18)
        if ug>0:
            with al(ug*(1-c)): brick(X[1],y,wide('ug'),'ug','yellow')
        if c>0:
            with al(c): brick(X[0],y,wide('hug'),'hug','yellow')
        x+=wide(w)+70
def vocab(y,T_,x=190,name=True,lit=None):
    "the box with the pieces found so far. T_: second at which each piece arrives. Returns the center x of each"
    tot=sum(wide(s) for s in VOC)+6*24; x=(1920-tot)/2; C=[]
    with al(ez(min(T_)-.2)): line([(x-40,y-30),(x-40,y+125),(x+tot+40,y+125),(x+tot+40,y-30)],MUT,7)
    for i,s in enumerate(VOC): brick(x,y,wide(s),s,col(s),T_[i]); C.append(x+wide(s)/2); x+=wide(s)+24
    return C
def rings(y,idx,t,w,c='yellow'):
    "marks the counted pair in each word"
    x=192
    for k,s in enumerate(WORDS):
        if s[0]=='h' or idx==1:
            with al(ez(t+k*.3,.25)): box(x+idx*(CW+GP)-9,y-26,w+18,140,None,TX[c],6,14)
        x+=wide(s)+70
def s02(b):
    u,ug=cue(1,'So glue'),cue(1,'and it goes'); q=cue(2,"it's the H"); h=cue(2,'So glue'); hg=cue(2,'That makes'); bp=cue(3,'The method'); vo=cue(3,'And the box')
    text4(330,.2,u,h); st=max(3,cue(0,'all in single')); vocab(690,[st+i*.15 for i in range(5)]+[ug,hg])
    if b[1]-.1<G_()<u: rings(330,1,cue(1,"It's the"),wide('ug'))
    if q-.1<G_()<h: rings(330,0,q,wide('hug'))
    if G_()<b[1]-.05: label(960,545,'which two are together most often?',cue(0,'Which two'),'yellow',48)
    elif G_()<b[2]-.05: label(960,545,'glue them together',u,'yellow',48)
    elif G_()<b[3]-.05: label(960,545,'count again',b[2]+.2,'yellow',48)
    else: label(960,545,'byte pair encoding',bp,'yellow',64); label(960,890,'the box: vocabulary',vo,INK,52); e=cue(3,"Now the box"); pulse([(400,815),(1520,815)],e,e+1.8,TX['yellow'],16)
def s03(b):
    C=vocab(690,[-1]*7); hu,t2=cue(0,'“Hugs”'),cue(0,"That's two"); pu,no,th=cue(1,'“Pugs”'),cue(1,'has no'),cue(1,'so it takes')
    label(960,890,'the vocabulary',-1,INK,46); 
    if G_()<b[1]-.05: W_,L,q,r='hugs',['hug','s'],cue(0,'Take a word'),hu+.4
    else: W_,L,q,r='pugs',['p','ug','s'],pu,th
    label(330,370,W_,q,INK,88); arrow((480,340),(640,340),q+.3); x=700
    for i,s in enumerate(L):
        t=r+i*.7; k=ez(t,.8); X0=C[VOC.index(s)]-wide(s)/2
        with al(ez(t,.2)): brick(lerp(X0,x,k),lerp(690,290,k),wide(s),s,col(s))
        x+=wide(s)+GP
    if G_()<b[1]-.05: label(1250,370,'two tokens',t2,'out',50,'l',560)
    else: label(1250,370,'three tokens',th+1.6,'out',50,'l',560); label(960,545,'where do the numbers come from?',cue(2,'Where do'),'yellow',52)
import random as RN
TAB=[[RN.Random(i*10+j).random() for j in range(6)] for i in range(7)]; LEA=[[RN.Random(500+i*10+j).random() for j in range(6)] for i in range(7)]
LEA[6]=[.9,.2,.7,.35,.6,.15]
def cell(x,y,v,w=112,h=74): box(x,y,w,h,mix('#1F1A14',P['w'][1],v),None,0,8)
def s04(b):
    n,hg=cue(0,'So each one'),cue(0,'“Hug” is'); pk,li,em=cue(1,'That number'),cue(1,'The row is'),cue(1,"It's called"); rd,tr=cue(2,'At first'),cue(2,'In training'); q=ez(tr+.2,3)
    Y=lambda i:222+i*97
    for i,s in enumerate(VOC):
        with al(ez(.1+i*.1)): bx(150,Y(i),220,76,s,col(s),50)
        label(450,Y(i)+56,str(i+1),n+i*.12,'yellow' if i==6 and G_()>hg else 'gray',56)
    if G_()>pk-.6:
        for i in range(7):
            for j in range(6):
                with al(ez(pk-.4+i*.08)*(1 if i==6 or G_()<li-.2 or G_()>rd else .35)): cell(720+j*122,Y(i),lerp(TAB[i][j],LEA[i][j],q))
    with al(ez(hg)): box(138,Y(6)-10,362,96,None,TX['yellow'],6,14)
    arrow((512,Y(6)+38),(700,Y(6)+38),pk+.2,TX['yellow'],8)
    with al(ez(pk+.6)): box(710,Y(6)-10,742,96,None,TX['yellow'],6,14)
    label(1490,Y(6)+56,'embedding',em,'yellow',56,'l',340)
    label(1490,Y(5)+56,'a list of numbers',li+.3,'w',40,'l',340)
    if G_()<rd-.05: label(1490,Y(0)+56,'a big table',pk+.3,'w',46,'l',330)
    else: label(1490,Y(0)+56,'random',rd,'w',46,'l',330) if G_()<tr else label(1490,Y(0)+56,'training',tr,'out',46,'l',330)
    pulse([(300,905),(1620,905)],b[2]+6.9,b[2]+8.9,TX['yellow'],12)
MAP=(('hug',700,500,'yellow',(.9,.2,.7,.35,.6,.15)),('kiss',880,390,'yellow',(.8,.25,.75,.3,.65,.2)),('car',330,760,'err',(.1,.9,.15,.85,.05,.7)))
def s05(b):
    m,hk,ca=cue(0,'You can think'),cue(0,'“Hug” and'),cue(1,'“Car”'); no=cue(1,'Nobody'); T_=(cue(0,'Words'),cue(0,'end up'),ca)
    with al(ez(.1)):
        box(110,215,1010,670,NEU,P['gray'][1],3,16)
        for i in range(1,6): line([(110+i*168,217),(110+i*168,883)],'#2A303A',2)
        for i in range(1,4): line([(112,215+i*168),(1118,215+i*168)],'#2A303A',2)
    for k,(w,x,y,c,V) in enumerate(MAP):
        t=(hk,hk+.6,ca+.3)[k]
        with al(ez(t)): dot(x,y,20,P[c][1])
        label(x+34,y+16,w,t+.1,c,54,'l'); Y=(290,450,700)[k]; label(1200,Y+58,w,T_[k]+.1,c,50,'l',130)
        with al(ez(T_[k]+.2)): [cell(1340+j*80,Y,v,72,84) for j,v in enumerate(V)]
    label(1575,600,'similar rows',cue(0,'similar rows'),'yellow',46,w=480); label(1575,850,'a different row',ca+.9,'err',46,w=480)
    with al(ez(hk+1)): ctx_ring(818,445,285,175)
    line([(660,520),(375,735)],TX['err'],5,ez(ca+1),False,[14,12]); label(470,600,'far away',ca+1.4,'err',44,'r')
    label(615,850,'learned from text',no+.8,'out',44) if G_()<b[2] else label(615,850,'and in a real model?',b[2],'yellow',44)
def ctx_ring(cx,cy,rx,ry):
    import math
    line([(cx+rx*math.cos(a*math.pi/30),cy+ry*math.sin(a*math.pi/30)) for a in range(61)],TX['yellow'],5)
def cat(x,y,k,t):
    "a sitting cat, seen from the side"
    c=TX['p']
    with al(ez(t)):
        path_=[(.0,1),(.0,.55),(.1,.4),(.12,.28),(.02,.22),(.04,.12),(.12,.06),(.14,-.04),(.2,.04),(.27,-.03),(.3,.1),(.32,.25),(.5,.45),(.62,.75),(.64,1)]
        poly([(x+a*k,y+b_*k) for a,b_ in path_],P['p'][0],c,7); line([(x+.62*k,y+.97*k),(x+.82*k,y+.95*k),(x+.88*k,y+.75*k),(x+.8*k,y+.6*k)],c,9); dot(x+.13*k,y+.14*k,6,c)
def s06(b):
    n=cue(0,'every number'); d=cue(0,'single digits'); s=cue(1,'for signs'); cx_=cue(1,'like this'); by=cue(1,'They are'); un=cue(1,'Those are'); bp=cue(0,'uses byte'); y=300
    label(960,245,'byte pair encoding',.2,'yellow',50)
    tc=cue(0,'two choices'); g=ez(bp+.5,.5)
    if G_()<tc:
        with until(tc):
            for i,k in enumerate('hug'):
                with al(1-g): brick(740+i*(CW+GP),400,CW,k,'in',.3+i*.5)
            with al(g): brick(740,400,wide('hug'),'hug','yellow')
            brick(740+3*(CW+GP),400,CW,'s','in',1.8)
    x=150; w=wide('2023'); q=ez(n,.4)
    brick(x,y+30,w,'2023','w',cue(0,'two choices'),110,64); arrow((x+w+40,y+85),(x+w+190,y+85),d-.3,INK,6)
    for i,k in enumerate('2023'): brick(800+i*(130),y+30,110,k,'in',d+i*.25,110,64)
    label(1370,y+105,'single digits',d+.5,'in',50,'l',450)
    with al(ez(s-.2)): line([(110,505),(1810,505)],LINE,4)
    cat(200,600,230,cx_); label(300,890,'not in the box',cx_+.5,'p',44,w=380) if G_()<b[2] or 1 else None
    arrow((560,720),(710,720),by,INK,6)
    for i,k in enumerate(('240','147','131','160')): brick(760+i*160,665,145,k,'out',by+.4+i*.25,110,54)
    e=cue(2,'So even'); pulse([(470,720),(740,720)],e,e+1.4,TX['p'],20)
    label(1430,740,'bytes',by+1.2,'out',56,'l',380); label(1072,890,'how a computer stores text',un+.2,'out',46,w=700) if G_()<cue(2,'from known') else label(1072,890,'known pieces',cue(2,'from known'),'out',54,w=700)
def s07(b): short([('text is cut into common pieces: tokens','yellow',.2),('a token’s number picks a row in a table','w',cue(0,'Each token')),('words used alike get similar rows','out',cue(0,'Words that'))])
