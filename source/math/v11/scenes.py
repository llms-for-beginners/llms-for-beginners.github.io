import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
import random
# one picture all the way through: the sentence, and "drank" (blue) that looks back.
# yellow = head 1 (who?), purple = head 2 (what?), green = head 3 (the word before), orange = learned tables
META={'s00':(-1,'','Title'),'s01':(0,'The idea','Three readers, one sentence'),'s02':(0,'One attention','Everything in one mix'),'s03':(1,'Many heads','Each with its own question'),'s04':(1,'Many heads','Shorter lists, similar work'),'s05':(2,'Learning','What each head looks at'),'s06':(2,'Joining','From three lists to one'),'s07':(3,'Section 3.2.2','Eight heads in the Transformer'),'s08':(4,'In short','What to remember')}
FIG={'s07':'Drawn from Figure 2'}
CH=['The idea','The rule','A closer look','In the paper','In short']
W_=['the','cat','saw','the','milk','so','it','drank']; HC=('yellow','p','out'); HIT=(1,4,6)
wx=lambda i:100+i*216; wc=lambda i:wx(i)+102
def sent(y,t,lit={},h=100,every=.12,x=wx,w=204,sz=50):
    "the sentence. lit: {place: (color, time)}"
    for i,s in enumerate(W_):
        bx(x(i),y,w,h,s,'gray',sz,None,t+i*every)
        if i in lit: bx(x(i),y,w,h,s,lit[i][0],sz,None,lit[i][1])
def table(x,y,s,t,seed,tr=1e9):
    "a grid of learned numbers. Its shades change while it is trained, from second tr on"
    g=s/4; A=[[random.Random(seed*97+k*13+i).random() for i in range(16)] for k in range(4)]; q=[ez(tr+k*.9,.7) for k in range(3)]
    with al(ez(t)):
        box(x-8,y-8,s+16,s+16,None,P['w'][1],3,10)
        for i in range(16):
            v=A[0][i]
            for k in range(3): v=lerp(v,A[k+1][i],q[k])
            box(x+(i%4)*g+3,y+(i//4)*g+3,g-6,g-6,mix(P['w'][0],P['w'][1],v),None,0,5)
CW=62
shade=lambda n:.2+.8*random.Random(n*7+3).random()
def cells(x,y,n,c,t,seed=0,h=80,every=.04):
    "a list of numbers, drawn as cells: the brighter, the larger. c is a color name or a function of the place"
    for i in range(n):
        k=c if isinstance(c,str) else c(i)
        with al(ez(t+i*every,.3)): box(x+i*CW,y,CW-6,h,mix(BG,P[k][1] if k in P else k,shade(seed+i)),P[k][1] if k in P else k,2,6)
def s00(b):
    T(b,['Many heads:','several questions at once'],11,'Attention and memory','1706.03762','cme295.stanford.edu')
    for i,(w,c) in enumerate((('cat','yellow'),('milk','p'),('it','out'),('drank','in'))): bx(1130+i*175,560,155,100,w,c,46)
    for i in range(3): path([(1755-i*30,550),(1755-i*30,380+i*50),(1207+i*175,380+i*50),(1207+i*175,548)],-9,TX[HC[i]],7)
PX=(318,960,1498); QS=('who drank?','what did it drink?','the word before?')
def s01(b):
    q=(cue(0,'The first'),cue(0,'The second'),cue(0,'And the third')); a=(cue(0,'who drank?'),cue(0,'what did'),cue(0,'the word before')); z=cue(1,'Together'); e=cue(1,'What is such')
    sent(260,.1,{7:('in',cue(0,'it drank')),1:('yellow',a[0]+.6),4:('p',a[1]+.6),6:('out',a[2]+.6)},110,.25)
    for i in range(3):
        person(PX[i],650,58,.5+i*.15,'gray'); person(PX[i],650,58,q[i],HC[i]); label(PX[i],850,QS[i],a[i],HC[i],46,w=560)
        arrow((PX[i]+(40 if i==1 else 0),535),(wc(HIT[i])-(40 if i==1 else 0),385),a[i]+.4,TX[HC[i]],8)
        pulse([(PX[i]+(40 if i==1 else 0),535),(wc(HIT[i])-(40 if i==1 else 0),385)],z+i*.25,z+1.2+i*.25,INK,14)
    with al(ez(e)): box(PX[0]-175,541,350,340,None,INK,5,16,[16,12])
def s02(b):
    n,l,w,a,c=cue(0,"It's called"),cue(0,'it lets a'),cue(0,'The word “drank”'),cue(0,'asks who'),cue(0,'So it looks'); m,o,h,z=cue(1,'it also needs'),cue(1,'both go'),cue(1,"Then it's hard"),cue(1,'So why')
    y=400; sent(y,-9 if G_()>.05 else 0,{7:('in',-9),1:('yellow',c+.4),4:('p',m+.3)},110)
    path([(wc(7)+20,y-8),(wc(7)+20,235),(wc(1),235),(wc(1),y-10)],c,TX['yellow'],10); path([(wc(7)-30,y-8),(wc(7)-30,315),(wc(4),315),(wc(4),y-10)],m,TX['p'],10)
    pulse([(wc(7)-60,y-30),(120,y-30),(wc(7)-60,y-30)],l+.4,w+.6,TX['in'],16)
    label(1370,372,QS[1],m+.5,'p',38)
    label(960,900,'attention: a word looks at other words',n+.3,'in',46) if G_()<b[1]-.05 else label(960,900,'one attention, one mix',o,'err',46)
    label(800,285,'who drank?',a,'yellow',42)
    arrow((wc(1),525),(700,690),c+.8,TX['yellow'],8); arrow((wc(4),525),(wc(4),635),o,TX['p'],8)
    with al(ez(c+.6)): box(715,640,500,180,P['gray'][0],P['gray'][1],4,16)
    f=ez(c+1.2,.8); k=ez(o+.4,1); u=ez(h,1.4); B=mix(P['yellow'][1],P['p'][1],.5); L=mix(P['yellow'][1],B,u); R=mix(P['p'][1],B,u); X=730; W=470*f; s=W*(1-.5*k)
    if G_()>h+1.5: box(X,655,470,150,B,None,0,8)
    else: box(X,655,s,150,L,None,0,8); box(X+s,655,W-s,150,R,None,0,8)
    label(965,752,'who? what?',h+.6,'#12151A',50)
    for i in range(3): pulse([(1700,540),(1700,730),(1235,730)],z+i*.5,z+1.3+i*.5,TX[HC[i]],16)
def s03(b):
    note('An example. The three questions are made up.')
    i0=cue(0,'many heads')-.5; f=(cue(0,'Head one'),cue(0,'Head two'),cue(0,'And head three')); k=cue(1,'each head keeps'); z=cue(1,"Three heads")
    sent(210,-9 if G_()>.05 else 0,{7:('in',-9),1:('yellow',f[0]+.6),4:('p',f[1]+.6),6:('out',f[2]+.6)},100)
    for i in range(3):
        y=385+i*175; c=HC[i]; j=HIT[i]; bx(wx(0),y,204,120,f'head {i+1}',c,44,None,i0+i*.35); line([(wx(0)+208,y+60),(1640,y+60)],LINE,4,ez(i0+.2+i*.35))
        label({0:1060,1:1395,2:1080}[i],y+45,QS[i],f[i]+.2,c,42,w=420)
        bx(wx(j),y,204,120,W_[j],c,50,None,f[i]+.6); arrow((wx(j)+210,y+60),(1655,y+60),f[i]+1.1,TX[c],8)
        with al(ez(f[i]+1.4)): box(1668,y+5,150,110,P[c][1],None,0,12)
        with al(ez(k+i*.4)): box(1658,y-5,170,130,None,INK,5,16)
        pulse([(wx(j)+210,y+60),(1655,y+60)],z+i*.45,z+1+i*.45,INK,14)
    for i in range(3): pulse([(wx(HIT[i])+210,385+i*175+60),(1655,385+i*175+60)],f[2]+2+i*.4,f[2]+3+i*.4,INK,14)
    label(1743,908,'3 results',k+1.2,INK,36,w=200)
HX=(330,850,1370); LX=310
def heads(t,tab,out,tr=1e9):
    for i in range(3):
        c=HC[i]; m=HX[i]+230; arrow((m,345),(m,405),tab[i],MUT,5); table(m-75,425,150,tab[i]+.2,i+1,tr); label(m-105,515,f'head {i+1}',.2+i*.2,c,42,'r',160)
        arrow((m,595),(m,655),out[i],MUT,5); cells(m-248,670,8,c,out[i]+.2,40+i*8)
def s04(b):
    l,t,s,c,z=cue(0,'a word is'),cue(0,'Each head multi'),cue(0,'and gets'),cue(1,'So several'),cue(1,'But who')
    bx(90,240,190,90,'drank','in',50,None,.1); cells(LX,245,24,'in',l,0); label(960,215,'a long list',l+.3,'in',36)
    for i in range(3):
        with al(ez(.3+i*.2)): box(HX[i]+147,417,166,166,None,LINE,3,10,[12,10])
    heads(.1,[t+i*.4 for i in range(3)],[s+i*.35 for i in range(3)])
    for i in range(3): label(HX[i]+230,800,'a shorter list',s+.4+i*.35,HC[i],36)
    line([(312,835),(1848,835)],TX['out'],5,ez(c,1.2)); label(960,900,'together: about as much work as one large head',c+.4,'out',46)
    for i in range(3):
        with al(ez(z+i*.25)): box(HX[i]+143,413,174,174,None,INK,5,14)
G0=[[.5,.2,.9,.4,.1,.7,.3,.5],[.2,.8,.3,.6,.4,.1,.9,.3],[.7,.4,.2,.1,.8,.5,.2,.6]]; G1=[[.05,.95,.1,.05,.12,.05,.3,.15],[.05,.12,.3,.1,.95,.05,.05,.1],[.03,.05,.05,.05,.08,.2,.95,.2]]
def s05(b):
    note('An example. The three questions are made up.')
    r,tr,d,z=cue(0,'At the start'),cue(1,'Training'),cue(1,'So each head'),cue(1,'But now'); g=cue(0,'These are'); X=lambda i:310+i*190
    sent(210,-9 if G_()>.05 else 0,{7:('in',-9)},95,.12,X,178,46); a,e=tr+.4,d+1.2
    for i in range(3):
        y=360+i*160; c=HC[i]; bx(90,y,195,130,f'head {i+1}',c,44,None,-9 if G_()>.05 else 0); q=ez(a+i*.3,max(1,e-a))
        for j in range(8):
            v=lerp(G0[i][j],G1[i][j],q)
            with al(ez(g+.3+j*.15+i*.1,.3)): box(X(j),y,178,130,mix(P[c][0],P[c][1],v),P[c][1],2,10)
        o=(2,6,4)[i]
        with al(ez(r+.6+i*.5,.3)*(1-ez(r+1.8+i*.5,.3))): box(X(o)-6,y-6,190,142,None,INK,6,14)
        with al(ez(e+.4+i*.25)): box(X(HIT[i])-6,y-6,190,142,None,INK,6,14)
        pulse([(X(HIT[i])+89,y+65),(1840,y+65)],z+i*.3,z+1.4+i*.3,INK,14)
    label(310,895,'bright: looks here a lot',g+.8,INK,42,'l'); label(1810,895,'at the start: random',r,'gray',42,'r',800) if G_()<tr else label(1810,895,'after training: different',tr,'w',42,'r',800)
def s06(b):
    s,l,p,m,n,z=cue(0,'the short lists'),cue(0,'That makes'),cue(0,'But its parts'),cue(1,'So one more'),cue(1,'Now the list'),cue(1,'How many')
    for i in range(3):
        c=HC[i]; m0=HX[i]+230; cells(m0-248,225,8,c,-9 if G_()>.05 else 0,40+i*8)
        label(m0,345,f'head {i+1}',.1,c,40) if G_()<s+.2+i*.3 else None
        q=ez(s+i*.3,1)
        if q>0:
            for k in range(8): box(lerp(m0-248+k*CW,LX+(i*8+k)*CW,q),lerp(225,400,q),CW-6,80,mix(BG,P[c][1],shade(40+i*8+k)),P[c][1],2,6)
        with al(ez(p+i*.3)*(1-ez(m-.2,.4))): box(LX+i*8*CW-4,390,8*CW+2,100,None,INK,5,12)
    label(280,452,'joined',l,INK,40,'r',190); arrow((960,495),(960,545),m,MUT,5); table(885,565,150,m+.2,9); label(1070,655,'one more table',m+.4,'w',44,'l'); arrow((960,730),(960,775),n-.3,MUT,5)
    A,B,C_=[P[k][1] for k in HC]; bx(90,790,190,90,'drank','in',50,None,n)
    cells(LX,795,24,lambda i:(mix(A,B,.5),mix(B,C_,.5),mix(A,C_,.5))[i%3],n+.2,90)
    pulse([(LX,765),(LX+24*CW,765)],z,z+1.8,TX['in'],14)
def pile8(x,y,w,h,c,t,every=.1,dx=9,dy=-9):
    "eight equal parts behind each other. the front one is number 1"
    for i in range(7,-1,-1):
        with al(ez(t+i*every,.3)): box(x+i*dx,y+i*dy,w+i*.5,h+i*.5,P[c][0],P[c][1],3,10)
def s07(b):
    q=(cue(0,'a question'),cue(0,'a label'),cue(0,'and its content')); nm=(cue(0,'query'),cue(0,'key and'),cue(0,'and value')); e=cue(0,'It has'); s,a,p=cue(1,'Each head makes'),cue(1,'Then it does'),cue(1,'All eight'); j,m,f=cue(2,'are joined'),cue(2,'and one last'),cue(2,'multi-head')
    Y=(330,500,670); CC=('yellow','p','out')
    for i in range(3):
        with al(ez(.05+i*.1)): box(90,Y[i],200,110,None,LINE,3,12,[12,10])
        bx(90,Y[i],200,110,('question','label','content')[i],CC[i],40,None,q[i]) if G_()<nm[i] else bx(90,Y[i],200,110,('query','key','value')[i],CC[i],50,None,nm[i]-.2)
        arrow((298,Y[i]+55),(365,Y[i]+55),s-.2+i*.15,MUT,5); pile8(372,Y[i]+16,180,78,'w',s+i*.3,.07,6,-6); label(462,Y[i]+68,'linear',s+.6+i*.3,INK,38,w=160)
        arrow((612,Y[i]+45),(690,Y[i]+45),a-.2+i*.1,MUT,5)
    pile8(700,400,300,340,'in',e+.5,.12,9,-9); label(850,585,'attention',a+.4,INK,50,w=280)
    label(462,870,'shorter',s+.9,'w',40); label(890,870,'8 heads',e+.6,'in',48)
    pulse([(715,725),(990,725)],p+.5,p+2,TX['yellow'],14); pulse([(715,425),(990,425)],p+.5,p+2,TX['yellow'],14)
    for i in range(3): pulse([(298,Y[i]+55),(690,Y[i]+45)],p+2.2,p+3.8,TX[CC[i]],13)
    arrow((1080,560),(1155,560),j-.2,MUT,6)
    with al(ez(j)): box(1165,370,180,380,P['gray'][0],P['gray'][1],3,12)
    for i in range(8):
        with al(ez(j+.2+i*.08)): box(1180,385+i*36,150,28,P['in'][1],None,0,5)
    label(1255,722,'concat',j+.3,INK,40,w=160); label(1255,870,'join',j+.4,INK,44)
    arrow((1353,560),(1425,560),m-.2,MUT,6); bx(1435,480,180,160,'linear','w',44,None,m); label(1525,870,'mix',m+.3,'w',44); arrow((1623,560),(1680,560),m+.6,MUT,6); bx(1690,495,140,130,'one list','out',44,None,m+.8)
    with al(ez(f,.8)): box(334,232,1298,672,None,TX['yellow'],5,20)
    label(1365,310,'multi-head attention',f+.2,'yellow',46,w=500)
    pulse([(1080,560),(1680,560)],f+.8,f+3,TX['yellow'],16)
def s08(b): short([('one attention: only one mix','err',.2),('many heads: different things at once','in',cue(0,'Many heads')),('each one works with a shorter list','w',cue(0,'Each one')),('at the end: joined and mixed','out',cue(0,'At the end'))])
