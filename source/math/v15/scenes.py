import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one picture all the way through: a price board with three lines, at the left. Ink = how much is kept.
# purple = key, orange = value and memory, yellow = gate, green = delta rule, red = wrong or old
META={'s00':(-1,'','Title'),'s01':(0,'The idea','A price board'),'s02':(0,'The memory','Keys and values'),'s03':(1,'The gate','How much to keep'),'s04':(1,'The delta rule','Correct one line'),'s05':(2,'Two tools','What each one can do'),'s06':(2,'Gated delta','Fade, then correct'),'s07':(3,'Section 3.1','The gated delta rule'),'s08':(4,'In short','What to remember')}
FIG={'s07':'Drawn from Equation 10'}
CH=['The idea','The rule','A closer look','In the paper','In short']
KEYS=('apples','bread','milk'); VAL=('10','3','2'); BX,BY,BW,BH=90,205,900,640; RW=lambda i:BY+20+i*203
INK0=.13
def frame_(t=-9,x=BX,y=BY,w=BW,h=BH,lw=6):
    with al(ez(t)): box(x,y,w,h,'#171C23',P['gray'][1],lw,16)
def line_(i,v,ink=1,c='w',t=-9,tv=None,key=True,x=BX,kc='p'):
    "one line of the board: key and value. ink: how strong it still is"
    y=RW(i); a=lerp(INK0,1,ink)
    with al(a):
        if key: bx(x+40,y+30,380,140,KEYS[i],kc,58,None,t)
        bx(x+460,y+30,400,140,v,c,72,None,t if tv is None else tv)
def ringl(i,t,c='out',t1=None):
    with al(ez(t)*(1-(ez(t1,.3) if t1 else 0))): box(BX+24,RW(i)+14,BW-48,172,None,TX[c],7,16)
def slider(g,t=-9,on=True):
    "the gate: a slider from 0 to 1"
    with al(ez(t)):
        label(1410,330,'gate',t,'yellow',64); line([(1130,480),(1690,480)],P['yellow'][1],12); dot(1130+560*g,480,38,TX['yellow'])
        label(1130,585,'0',t,INK,56); label(1690,585,'1',t,INK,56)
def s00(b):
    T(b,['Gates, the delta rule and Mamba:','forget and correct'],15,'Attention and memory','2412.06464','cs336.stanford.edu')
    box(1290,420,480,330,'#171C23',P['gray'][1],5,14)
    for i in range(3):
        with al((1,.3,.3)[i]): bx(1312,440+i*100,205,84,KEYS[i],'p',38); bx(1540,440+i*100,205,84,('4','3','2')[i],'out' if i==0 else 'w',46)
OLD=(('10','12','9'),('3','4','3'),('2','1','2'))
def s01(b):
    n,f,w,q,m,z=cue(0,'When a price'),cue(1,'Soon the'),cue(1,'which price'),cue(1,'A model with'),cue(1,'of fixed size'),cue(1,'What does'); k=[cue(0,s) for s in ('apples','bread','milk')]
    frame_(.05)
    for i in range(3):
        y=RW(i)+120; label(BX+60,y,KEYS[i],k[i],INK,64,'l'); label(BX+520,y,OLD[i][0],k[i]+.2,'w',76)
        for j in (1,2): label(BX+520+j*150,y,OLD[i][j],(n+.5+i*.9) if j==1 else f+i*.35,'w',76)
    person(1410,460,80,.3,'yellow'); label(1410,265,'?',w,'yellow',110)
    g=cue(0,'The board never'); pulse([(BX,BY),(BX+BW,BY),(BX+BW,BY+BH),(BX,BY+BH),(BX,BY)],g,g+2.4,TX['yellow'],16)
    label(1410,790,'the board: always one size',g,INK,46,w=780) if G_()<q else label(1410,790,'a model: a memory of fixed size',q,'w',46,w=780)
    pulse([(BX,BY),(BX+BW,BY),(BX+BW,BY+BH),(BX,BY+BH),(BX,BY)],z-.5,z+2,TX['yellow'],16)
def s02(b):
    k,v,w,o,s=cue(0,'A key'),cue(0,'A value'),cue(0,'Every word'),cue(1,'But if'),cue(1,'So something'); two=G_()>b[1]-.05; frame_()
    for i in range(3):
        y=RW(i); label(BX+60,y+120,KEYS[i],-9,INK,64,'l') if G_()<k else None
        label(BX+520,y+120,VAL[i],-9,'w',76) if G_()<v else None
        a=k if i==0 else k+.3*i
        if G_()>k: bx(BX+40,y+30,380,140,KEYS[i],'p',58,None,a)
        if G_()>v: bx(BX+460,y+30,(190 if two else 400) if two else 400,140,VAL[i],'w',72,None,v+.3*i)
        if two: bx(BX+670,y+30,190,140,('+ 12','+ 4','+ 1')[i],'err',64,None,o+.6+i*.4)
    if not two:
        pulse([(BX+230,RW(0)+12),(BX+230,RW(2)+185)],k+1.9,k+3.4,TX['p'],14)
        label(1410,300,'key: what it’s about',k+.3,'p',50,w=780); label(1410,390,'value: the content',v+.3,'w',50,w=780)
        bx(1260,560,300,130,'new word','in',50,None,w); arrow((1245,625),(1010,625),w+.5,TX['w'],9); label(1125,590,'pair',w+.7,'w',44)
        pulse([(1245,625),(1010,625)],w+1.6,w+2.6,TX['yellow'],16)
    else:
        label(1410,300,'only adding:',o,'err',56,w=780); label(1410,380,'old and new mix',o+.9,'err',56,w=780); person(1410,570,80,o,'yellow')
        pulse([(BX+24,RW(0)+180),(BX+BW-24,RW(0)+180),(BX+BW-24,RW(1)+180),(BX+24,RW(1)+180),(BX+24,RW(2)+180),(BX+BW-24,RW(2)+180)],s,s+3,TX['yellow'],16)
def s03(b):
    n,m=cue(0,"That's a number"),cue(0,'the whole memory'); o,z,c=cue(1,'Near one'),cue(1,'Near zero'),cue(1,'The model chooses'); e,w=cue(2,'treats every'),cue(2,'What if')
    g=.5; g=lerp(g,.95,ez(o,.8)); g=lerp(g,.05,ez(z,.8)); 
    for k,x in enumerate((.8,.3,.6)): g=lerp(g,x,ez(c+.2+k*.9,.6))
    g=lerp(g,.45,ez(b[2],.6)); ink=lerp(1,g,ez(m,.8)); frame_()
    for i in range(3): line_(i,VAL[i],ink)
    slider(g,cue(0,'a gate')); pulse([(1130,480),(1690,480),(1130,480)],n+.4,m-.1,TX['out'],16); label(1410,700,'memory × gate',m,'yellow',54,w=780)
    if G_()>b[1]-.05 and G_()<c: label(1690,410,'keep',o,'out',48); label(1130,410,'wipe',z,'err',48)
    if G_()>c: label(1410,800,'a new gate for each word',c,INK,46,w=780) if G_()<b[2]-.05 else label(1410,800,'all lines alike',e,'err',50,w=780)
    for i in range(3): ringl(i,e+i*.25,'yellow',e+1.4+i*.25)
    ringl(0,w,'err')
def s04(b):
    c,j,f,r=cue(0,'apples now'),cue(0,'If you just'),cue(0,'the memory says'),cue(0,"That's wrong"); l,o,n,s=cue(1,'looks first'),cue(1,'It takes'),cue(1,'and writes'),cue(1,'Bread and'); d,h,w=cue(2,'Delta means'),cue(2,'only the diff'),cue(2,'But what if'); G=G_(); frame_()
    for i in (1,2): line_(i,VAL[i])
    v,cc=('10','w')
    if f<G<b[1]-.05: v,cc='14','err'
    line_(0,v,1,cc) if G<o+.5 else line_(0,'',1,'gray')
    if G>o+.5 and G<n+.6: bx(BX+460,RW(0)+30,400,140,'','gray')
    if G>n+.6: line_(0,'4',1,'out',-9,n+.6,key=False)
    if G<b[1]-.05:
        label(1410,300,'new price: 4',c,'in',56,w=780); 
        row(400,[('10','w',None,j,170),('+',j),('4','in',None,j+.3,170),('=',f),('14','err',None,f+.2,190)],140,170,60,76,1090)
        label(1410,680,'only adding: wrong',r,'err',54,w=780); ringl(0,r,'err')
    else:
        label(1410,265,'delta rule',b[1]+.2,'out',64,w=780); ringl(0,l,'yellow',o)
        pulse([(BX+460,RW(0)+15),(BX+860,RW(0)+15)],l+.3,l+1.8,TX['yellow'],16)
        for k,(q,a,t,C) in enumerate((('−','10',o,'err'),('+','4',n,'out'))):
            y=330+k*180; label(1180,y+92,q,t,C,90); bx(1260,y,220,140,a,'w' if k==0 else 'in',76,None,t); label(1510,y+90,('old out','new in')[k],t+.2,C,50,'l')
            arrow((1130,y+70),(1005,RW(0)+100+k*16),t+.3,TX[C],7)
        for i in (1,2): ringl(i,s+(i-1)*.4,'out',s+2.4)
        label(1410,790,'only the difference: − 6',h,'yellow',54,w=780)
        for i in range(3): ringl(i,w+i*.3,'err')
def mark(x,y,ok,t,k=1):
    "a check mark or a cross"
    if ok: line([(x-44*k,y+2*k),(x-12*k,y+34*k),(x+48*k,y-36*k)],TX['out'],16,ez(t,.5))
    else: line([(x-34*k,y-34*k),(x+34*k,y+34*k)],TX['err'],16,ez(t,.3)); line([(x+34*k,y-34*k),(x-34*k,y+34*k)],TX['err'],16,ez(t+.25,.3))
def mini(x,y,w,h,ink,cols=('w','w','w'),t=-9,vals=None,sz=40):
    "a small board: three lines, key and value without words"
    with al(ez(t)):
        box(x,y,w,h,'#171C23',P['gray'][1],4,12); r=(h-24)/3
        for i in range(3):
            with al(lerp(INK0,1,ink[i])): box(x+16,y+12+i*r+7,w*.42,r-14,P['p'][1],None,0,8); box(x+16+w*.46,y+12+i*r+7,w*.42,r-14,P[cols[i]][1],None,0,8)
def s05(b):
    if G_()<b[1]-.05:
        e,c,q=cue(0,'the whole board'),cue(0,'corrects only'),cue(0,"So it can't"); frame_(); V=('4','3','2')
        for i in range(3):
            y=RW(i); fx=c+.8+i*1.7; red=G_()>e+i*.2
            if G_()>fx and i<2: line_(i,('7','5')[i],1,'out',-9,fx)
            else: line_(i,V[i],1,'err' if red else ('out' if i==0 else 'w'))
        for i in range(2): ringl(i,c+.2+i*1.7,'yellow',c+1.6+i*1.7)
        label(1410,300,'every price changes',.2,'in',60,w=780); label(1410,390,'the board is old',e,'err',54,w=780); label(1410,560,'delta rule:',c,'out',56,w=780); label(1410,640,'one line at a time',c+.4,'out',56,w=780); ringl(2,q+.3,'err'); return
    a,n,x,w=cue(1,'can clear everything'),cue(1,"But it can't"),cue(1,'Each one can'),cue(1,"So it makes")
    label(960,300,'gate',b[1]+.1,'yellow',58); label(1500,300,'delta rule',b[1]+.1,'out',58)
    for k,(s,ink,t) in enumerate((('clear the board',(0,0,0),b[1]+.3),('correct one line',(1,.35,.35),n))):
        y=360+k*265; mini(110,y,270,190,ink,('out','w','w') if k else ('w',)*3,t); label(410,y+85,s.rsplit(' ',1 if k==0 else 2)[0] if k==0 else 'correct',t,INK,46,'l'); label(410,y+145,'board' if k==0 else 'one line',t,INK,46,'l')
        for j,X in enumerate((960,1500)):
            with al(ez(t+.1)): box(X-240,y,480,190,NEU,LINE,3,12)
    mark(960,455,True,a+.4,1.3); mark(960,720,False,n+.5,1.3); mark(1500,455,False,x+.3,1.3); mark(1500,720,True,x+.9,1.3)
    with al(ez(w)): box(690,340,1080,500,None,TX['yellow'],7,18)
    pulse([(960,880),(1500,880)],w+.6,w+2.4,TX['yellow'],16)
def s06(b):
    g_,d=cue(0,'First the gate'),cue(0,'Then the delta'); o,z,h=cue(1,'With the gate near one'),cue(1,'With the gate near zero'),cue(1,"The paper"); G=G_(); frame_()
    if G<b[1]-.05: g=lerp(1,.5,ez(g_+.4,.8)); ink=g; on=d+.8; first='4'
    elif G<z-.05: g=lerp(.5,.95,ez(o-.1,.8)); ink=g; on=o+1.3; first='4'
    else: g=lerp(.95,.04,ez(z+.2,.8)); ink=g; on=z+2; first='4'
    for i in (1,2): line_(i,VAL[i],ink)
    if G<on: line_(0,first,ink)
    else: line_(0,'6',1,'out',-9,on)
    ringl(0,on-.3,'out'); slider(g,.1)
    if G<b[1]-.05: label(1410,700,'1. fade everything',g_,'yellow',54,w=780); label(1410,790,'2. correct one line',d,'out',54,w=780)
    else: label(1410,700,'one line changes',o+.4,'out',54,w=780) if G<z else label(1410,700,'only the new pair is left',cue(1,'only the new pair'),'out',54,w=780)
    pulse([(BX,BY),(BX+BW,BY),(BX+BW,BY+BH),(BX,BY+BH),(BX,BY)],h-.6,h+2,TX['yellow'],16)
def node(x,y,s,t,c='yellow',r=46):
    with al(ez(t)): dot(x,y,r,P[c][1]); text(x,y+22,s,66,BG,1,an='c')
def s07(b):
    st,m,g=.1,cue(0,'The old memory'),cue(0,'and the gate'); o,n,w,be=cue(1,'Then the old'),cue(1,'and the new'),cue(1,"That's the new"),cue(1,'A second'); M,ad,both=cue(2,'Mamba 2'),cue(2,'it fades and'),cue(2,'In most of'); y=400; G=G_()
    bx(90,790,220,110,'word','in',50,None,st); L=TX['in']
    mini(90,y-105,290,210,(1,1,1),t=m); label(235,y-130,'old memory',m,'w',42)
    off=ez(M+.4,.5)*(1-ez(both-.2,.5)); dim=1-.82*off
    arrow((395,y),(505,y),g-.2,TX['w'],7); node(560,y,'×',g); path([(320,845),(560,845),(560,708)],g+.1,L,6); bx(450,590,220,110,'gate α','yellow',46,None,g); arrow((560,582),(560,y+56),g+.5,TX['yellow'],7)
    arrow((615,y),(855 if off<.5 else 1300,y),o-.2,TX['w'],7)
    with al(dim):
        node(910,y,'−',o,'err'); bx(790,590,240,110,'old value','err',44,None,o+.2); arrow((910,582),(910,y+56),o+.5,TX['err'],7); path([(560,845),(910,845),(910,708)],o+.1,L,6); label(890,790,'key',o+.3,'p',44,'r')
        if off<.5: arrow((965,y),(1300,y),n-.2,TX['w'],7)
        bx(1070,600,110,90,'β','p',50,None,be); path([(910,845),(1125,845),(1125,698)],be,L,6); arrow((1063,645),(1036,645),be+.4,TX['p'],6); arrow((1187,645),(1214,645),be+.4,TX['p'],6)
        label(1125,570,'how strongly',be+.3,'p',36,w=300)
    node(1360,y,'+',n,'out'); bx(1220,590,280,110,'new value','out',44,None,n+.2); arrow((1360,582),(1360,y+56),n+.5,TX['out'],7); path([(560,845),(1360,845),(1360,708)],n+.1,L,6); label(1380,790,'key, value',n+.3,'p',44,'l')
    arrow((1415,y),(1505,y),w-.2,TX['w'],7); mini(1525,y-105,290,210,(1,.5,.5),('out','w','w'),t=w); label(1670,y-130,'new memory',w,'w',42)
    k=cue(1,'for this key'); pulse([(320,845),(910,845),(910,708)],k,k+1.6,TX['p'],15); pulse([(320,845),(1125,845),(1125,698)],be+1,be+2.8,TX['p'],15)
    pulse([(395,y),(1505,y)],w+.3,w+2.6,TX['yellow'],16)
    if G>b[2]-.05: label(960,255,'Mamba 2: only the gate',M,'yellow',50,w=900) if G<both-.1 else label(960,255,'both: better in most tests',both,'out',50,w=900)
    pulse([(395,y),(1505,y)],both+.6,both+3,TX['yellow'],16)
def s08(b): short([('a gate can clear a lot at once','yellow',.2),('the delta rule corrects one thing at a time','out',cue(0,'The delta')),('together: a memory that stays up to date','w',cue(0,'Together'))])
