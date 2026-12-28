import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one picture all the way through: a row of six. blue = signal, red = correction on the way back, orange = layer and its change, yellow = shortcut
META={'s00':(-1,'','Title'),'s01':(0,'The idea','A whispered message'),'s02':(1,'Many layers','The way back'),'s03':(1,'Starting weights','A good start'),'s04':(1,'The shortcut','A note instead of a whisper'),'s05':(2,'The shortcut','One layer up close'),'s06':(2,'The shortcut','The way back, with shortcuts'),'s07':(3,'Section 3.1','Shortcuts in the Transformer'),'s08':(4,'In short','What to remember')}
FIG={'s07':'Drawn from Figure 1'}
CH=['The idea','The rule','A closer look','In the paper','In short']
N=6; cx=lambda i:235+i*290
def lay(y,t,h=110,every=.1,w=180):
    for i in range(N): bx(cx(i)-w/2,y,w,h,f'layer {i+1}','w',40,None,t+i*every)
def bars_(H,c,a=None,base=880,w=120):
    "one bar under each layer: how strong the signal is there"
    for i,h in enumerate(H):
        with al(1 if a is None else a[i]): box(cx(i)-w/2,base-h,w,h,P[c][1],None,0,8)
def level(y,t,s='same size'):
    with al(ez(t)): line([(110,y),(1810,y)],TX['out'],4,1,False,[14,12])
FADE=[280*.6**(5-i) for i in range(N)]; GROW=[280*.6**i for i in range(N)]
def s00(b):
    T(b,['Fading signals and shortcuts:','why deep networks can learn'],6,'Keeping deep networks stable','1706.03762','cs231n.github.io/neural-networks-2')
    for i in range(3): x=1290+i*180; box(x,480,110,110,P['w'][0],P['w'][1],4,12); line([(x-35,535),(x,535)],MUT,5); line([(x+110,535),(x+145,535)],MUT,5); line([(x-22,535),(x-22,420),(x+132,420),(x+132,520)],TX['yellow'],7,1,True)
MSG=['the cat drank milk','the cat drank','the cat','cat','…','']
def people(t,a=1):
    for i in range(N): person(cx(i),640,54,t+i*.1,'gray')
def s01(b):
    t=cue(0,'the cat'); u=cue(1,'Each one changes')
    if G_()<b[1]-.05:
        people(.1); e=cue(0,'almost nothing'); g0=cue(0,'The message goes'); st=(e-g0)/5
        for i,m in enumerate(MSG):
            q=t if i==0 else g0+i*st
            with al(ez(q,.4)): box(cx(i)-138,350,276,120,P['in'][0],P['in'][1],4,16); text(cx(i),422,m,fit(m,250,40,1),mix(INK,P['in'][0],i*.1),1,an='c')
            if i<5: arrow((cx(i)+75,600),(cx(i+1)-75,600),g0+(i+.45)*st,MUT,5)
        label(cx(0),850,'clear',t+.3,'in',48); label(cx(5),850,'almost gone',e,'err',48,w=280)
    else:
        lay(330,b[1]-.3)
        for i in range(N-1): arrow((cx(i)+96,385),(cx(i+1)-96,385),u+i*.4,TX['in'],6)
        H=FADE[::-1]; bars_([h*ez(u+i*.4,.5) for i,h in enumerate(H)],'in'); label(960,270,'how strong the signal is',cue(1,'Its layers'),'in',46); label(cx(5),800,'too weak',cue(1,'Why is'),'err',44,w=280); pulse([(110,470),(1810,470)],cue(1,'Its layers'),u,TX['in'],13); w=cue(1,'Why is'); pulse([(110,470),(1810,470)],w+1.6,w+4.2,TX['in'],13)
def back(t,every=.4,y=490):
    for i in range(N-1): j=N-1-i; arrow((cx(j)-15,y),(cx(j-1)+15,y),t+i*every,TX['err'],6)
def s02(b):
    lay(330,-1); t,g,l,m,s=cue(0,'So a correction'),cue(0,"It's called"),cue(1,'every layer passes'),cue(2,'every layer passes'),cue(3,'So the size'); e=.42
    if G_()<b[1]-.05:
        label(cx(5),270,'mistake',cue(0,'a mistake only'),'err',46); label(700,270,'the correction travels back',t,'err',46); back(t,.5); label(960,680,'gradient',g,'err',84); return
    back(-9)
    H=[]
    for i in range(N):
        k=N-1-i; h=FADE[i]*ez(l+k*e,.5); h=lerp(h,GROW[i],ez(m+k*e,.5)) if G_()>m-.1 else h; H.append(lerp(h,120,ez(s+.3+k*.15,.6)))
    bars_(H,'err')
    v,x=cue(1,"That's a van"),cue(2,"That's an ex")
    if G_()<b[2]-.05: label(1450,270,'a bit less each time',l,'err',42,w=700); label(500,270,'vanishing gradient',v,'yellow',50); label(cx(0)+145,800,'hardly learn',cue(1,'The first layers'),INK,42,w=420)
    elif G_()<b[3]-.05: label(1450,270,'a bit more each time',m,'err',42,w=700); label(500,270,'exploding gradient',x,'yellow',50); label(cx(0)+350,650,'far too large',cue(2,'until it'),INK,42,w=420)
    else: level(760,s+.8); label(960,270,'the goal: the same size everywhere',s,'out',50)
def s03(b):
    if G_()<b[2]-.05:
        w_,su,mo,ru,bo=cue(0,'the weights'),cue(0,'and adds'),cue(1,'With more'),cue(1,'the smaller the'),cue(1,'Now both'); q=ez(ru,.8)
        for k,(X,n,c0) in enumerate(((90,3,.1),(1010,9,mo-.4 if G_()>b[1]-.4 else 1e9))):
            if c0>1e8: continue
            label(X+410,265,('few inputs','many inputs')[k],c0,'in',46); W0=(9,9)[k]; lw=lerp(W0,(7,3)[k],q); ys=[560+(i-(n-1)/2)*(130 if n==3 else 56) for i in range(n)]; tw_=w_ if k==0 else c0+.4; ts=su if k==0 else c0+.9
            for i,y in enumerate(ys):
                line([(X+92,y),(X+395,560)],P['w'][1],lw,ez(tw_+i*.08,.5))
                with al(ez(c0+i*.05)): dot(X+70,y,22,P['in'][1])
                if k==0: pulse([(X+92,y),(X+395,560)],cue(0,'multiplies')+i*.2,cue(0,'multiplies')+1.3+i*.2,TX['in'],13)
            with al(ez(ts)): dot(X+430,560,46,P['w'][0]); text(X+430,582,'+',64,INK,1,an='c')
            arrow((X+485,560),(X+580,560),ts+.2); h=lerp((200,400)[k],200,ez(ru+.3,.8)); hh=h*ez(ts+.4,.6); box(X+610,765-hh,130,hh,P['in'][1],None,0,8); label(X+675,815,'sum',ts+.5,'in',42,w=200)
        label(500,895,'weights',w_+.3,'w',42) if G_()<b[1]-.05 else label(960,900,'more inputs, smaller starting weights',ru,'yellow',48)
        if G_()>b[1]: label(765,535,'same size',bo,'out',38,w=220); label(1685,535,'same size',bo+.2,'out',38,w=220)
        if G_()>bo-.2:
            with al(ez(bo)): [line([(q_,565),(q_+170,565)],TX['out'],5,1,False,[14,12]) for q_ in (680,1600)]
    else:
        lay(330,b[2]-.3); r=cue(2,'But training'); D_=[0,30,-25,60,-70,-95]; q=ez(r+.3,1.4); label(960,270,'at the start: the same size everywhere',b[2]+.2,'out',46) if G_()<r else label(960,270,'after some training: not any more',r,'err',46)
        for i in range(N-1): arrow((cx(i)+96,385),(cx(i+1)-96,385),b[2]+.2+i*.1,TX['in'],6)
        bars_([(150+d*q)*ez(b[2]+.1+i*.12) for i,d in enumerate(D_)],'in'); level(730,b[2]+.8)
        p=cue(2,'the signal still'); pulse([(130,470),(1790,470)],p,p+3,TX['yellow'],16); label(960,560,'through every layer?',cue(2,"But there's")-.6,'yellow',50)
def arcs(y,t,every=.25,rev=False,h=80,top=330):
    "the shortcut around each layer: up, over, and down to the plus sign"
    for i in range(N):
        k=N-1-i if rev else i; a,z=cx(i)-125,cx(i)+125; Q=[(a,y),(a,top-h+30),(z,top-h+30),(z,y-20)]
        if rev: Q=[(z,y-20),(z,top-h+30),(a,top-h+30),(a,y-6)]
        path(Q,t+k*every,TX['yellow'],7)
def s04(b):
    if G_()<b[1]-.05:
        people(.1); t=cue(0,'they pass on'); a=cue(0,'Each person'); z=cue(0,'At the end'); st=max(.3,(z-a-.3)/5)
        for i in range(N):
            q=t if i==0 else a+(i-1)*st
            with al(ez(q,.4)): box(cx(i)-115,300,230,240,P['gray'][0],P['gray'][1],3,10); text(cx(i),350,'the cat drank milk',24,TX['in'],1,an='c') if i in(0,5) else box(cx(i)-95,330,190,18,P['in'][1],None,0,6)
            for k in range(i): 
                with al(ez(q+.25,.3)): box(cx(i)-90,374+k*31,[150,120,165,135,105][k],15,P['w'][1],None,0,6)
            if i: arrow((cx(i-1)+75,600),(cx(i)-75,600),q-.1,MUT,5)
        label(960,265,'nobody rewrites it',cue(0,'Nobody'),'yellow',46)
        with al(ez(z)): box(cx(5)-122,314,244,46,None,TX['yellow'],4,8)
        label(cx(5),850,'still there',z+.2,'in',48,w=280); label(cx(1)+140,850,'one new line each',a+.3,'w',48)
    else:
        Y=430; lay(Y-55,b[1]-.3); t=cue(1,'The signal goes'); u=cue(1,'The layer only')
        for i in range(N-1): line([(cx(i)+92,Y),(cx(i+1)-92,Y)],MUT,5,ez(b[1]+.1))
        arcs(Y,t,.2,h=100,top=375)
        for i in range(N):
            with al(ez(u+i*.2)): dot(cx(i)+125,Y,20,P['yellow'][1]); text(cx(i)+125,Y+13,'+',38,BG,1,an='c')
            q=ez(t+.2+i*.2); h=150*q; o=(i+1)*20*ez(u+i*.2); box(cx(i)-60,880-h,120,h,P['in'][1],None,0,4); box(cx(i)-60,880-h-o,120,o,P['w'][1],None,0,4)
        
        with al(ez(cue(1,'What does'))): box(cx(2)-155,262,310,272,None,INK,5,16,[16,12])
        label(960,240,'shortcut',t+.2,'yellow',46); label(360,575,'the signal, unchanged',t+.6,'in',42,w=600); label(1330,575,'+ the changes',u+.4,'w',42)
def step(t0,ts=-1,tp=-1,to=-1,tl=-1):
    "one layer: input, layer, plus, output, and the shortcut below"
    y=520; bx(110,y-70,260,140,'input','in',50,None,t0); arrow((385,y),(585,y),tl); bx(600,y-75,330,150,'layer','w',54,None,tl+.2)
    arrow((945,y),(1300,y),tl+.8,TX['w'],7); label(1110,y-28,'change',tl+.9,'w',42)
    path([(480,y+4),(480,790),(1355,790),(1355,y+58)],ts,TX['yellow'],10); label(915,770,'shortcut: the same input',ts+.4,'yellow',46)
    with al(ez(tp)): dot(1355,y,48,P['yellow'][1]); text(1355,y+23,'+',70,BG,1,an='c')
    arrow((1415,y),(1515,y),to); bx(1530,y-70,280,140,'output','out',50,None,to+.2)
def s05(b):
    p,f=cue(1,'At the plus'),cue(1,'So the output'); h_=cue(0,'computes'); pulse([(385,520),(1290,520)],h_+1.7,h_+3.9,TX['in'],16); step(.1,cue(0,'the same input'),p,f,tl=cue(0,'It takes the')); formula(225,[('output','out'),'=',('input','in'),'+',('change','w')],f,105,52,every=.35); label(960,885,'residual connection',cue(1,'This is called'),'yellow',54); z=cue(1,"It has a"); pulse([(1355,560),(1355,790),(480,790),(480,524)],z,z+2.6,TX['err'],20)
def s06(b):
    lay(375,-1 if G_()>1 else .05); back(.3,.3,545); s,p,m=cue(1,'it can also go'),cue(1,'The plus sign'),cue(1,'So even'); q=[ez(s+.3+(N-1-i)*.3,.6) for i in range(N)]
    if G_()>b[1]-.1: arcs(430,s,.3,True,h=100,top=375)
    F8=[f*.78 for f in FADE]; H=[lerp(F8[i]*ez(.4+(N-1-i)*.3,.5),215,q[i]) for i in range(N)]; bars_(H,'err')
    for i in range(N):
        with al(ez(s+.3)): box(cx(i)-60,880-F8[i],120,F8[i],None,INK,3,8,[8,7])
    for i in range(N):
        with al(ez(p+(N-1-i)*.12)): dot(cx(i)+125,430,20,P['yellow'][1]); text(cx(i)+125,443,'+',38,BG,1,an='c')
    label(960,270,'without shortcuts',.2,'err',46) if G_()<b[1]-.1 else label(960,270,'with shortcuts',b[1],'yellow',46)
    pulse([(1810,308),(110,308)],m+.6,m+3.4,TX['err'],18); label(520,625,'the first layers can learn',m,'out',42,w=700); pulse([(1810,308),(110,308)],b[2],b[2]+2.4,TX['err'],18)
def s07(b):
    "one encoder layer of the Transformer, from left to right: two parts, each with its own shortcut"
    y=500; q=(cue(0,'attention'),cue(0,'and a small')); k=(cue(0,'And each part'),cue(0,'And each part')+.6); g=cue(1,"it's added"); n=cue(1,'the numbers')
    with al(ez(.2)): box(300,280,1330,500,None,P['gray'][1],3,20,[14,10])
    label(965,335,'one layer of the encoder',.3,'gray',42); bx(95,y-60,150,120,'input','in',40,None,.1); arrow((250,y),(1660,y),.5,MUT,5); bx(1670,y-60,165,120,'output','out',40,None,.6)
    for i,(s,w) in enumerate((('attention',270),('network',270))):
        x=400+i*620; bx(x,y-70,w,140,s,'w',46,None,q[i])
        path([(x-45,y),(x-45,y+170),(x+w+55,y+170),(x+w+55,y+38)],k[i],TX['yellow'],9); label(x+w/2+5,y+150,'shortcut',k[i]+.4,'yellow',40)
        with al(ez(g+i*.3)): dot(x+w+55,y,32,P['yellow'][1]); text(x+w+55,y+17,'+',52,BG,1,an='c')
        with al(ez(n+i*.3)): box(x+w+105,y-70,60,140,P['p'][0],P['p'][1],4,10)
        label(x+w+135,y-90,'steady size',n+i*.3+.2,'p',34,w=230)
        for m in (0,1): h=cue(1,'The input goes'); pulse([(x-45,y),(x-45,y+170),(x+w+55,y+170),(x+w+55,y+38)],h+i*.3,h+i*.3+2,TX['in'],16)
    label(965,865,'purple: normalization',cue(1,'That step'),'p',50)
    note('The input is added to the result of each part, then normalized. The decoder has a third part, also with a shortcut.')
def s08(b): short([('a long row of layers: signals fade or explode','err',.2),('good starting weights help at the start','in',cue(0,'Good starting')),('a shortcut: a clear path, in both directions','yellow',cue(0,'A shortcut'))])
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s02': [(145, 902, 1630, 0, 3, 2.9)], 's03': [(382, 845, 1396, 0, 1, 9.5)], 's04': [(120, 880, 1687, 0, 0, 10.3)], 's06': [(145, 375, 180, 110, 0, 2.8)], 's07': [(95, 802, 1735, 0, 0, 1.7)], 's08': [(230, 412, 1460, 0, 0, 1.1), (230, 756, 1460, 0, 0, 9.2)]}
moves(globals(),MOVE)
