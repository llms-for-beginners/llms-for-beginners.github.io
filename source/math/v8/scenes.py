import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one thread: a student and an exam. blue = seen in training, yellow = new or changed, green = right, red = wrong, gray = switched off
META={'s00':(-1,'','Title'),'s01':(0,'The idea','An exam learned by heart'),'s02':(1,'Two losses','Seen text and new text'),'s03':(2,'Dropout','A study group'),'s04':(2,'Dropout','Numbers instead of students'),'s05':(2,'Label smoothing','A softer answer key'),'s06':(3,'Section 5.4','Both in the Transformer'),'s07':(4,'In short','What to remember')}
FIG={'s06':'Drawn from Figure 1'}
CH=['The idea','The rule','A closer look','In the paper','In short']
N=6; cx=lambda i:235+i*290
def mark(x,y,ok,t,k=1.0):
    c=TX['out' if ok else 'err']
    if ok: line([(x-22*k,y),(x-5*k,y+18*k),(x+24*k,y-22*k)],c,9*k,ez(t,.3))
    else: line([(x-20*k,y-20*k),(x+20*k,y+20*k)],c,9*k,ez(t,.3)); line([(x+20*k,y-20*k),(x-20*k,y+20*k)],c,9*k,ez(t+.1,.3))
def sheet(x,y,w,h,c,t,V=None,z=0,every=.18,rows=6):
    "an exam: lines of text, and a tick or a cross behind each. V: right or wrong for each line, from second z on"
    g=h/(rows+.4); k=min(1,w/420)
    with al(ez(t)):
        box(x,y,w,h,P[c][0],P[c][1],3,12)
        for i in range(rows): box(x+w*.1,y+g*(i+.6),w*(.45+(i*37%11)/60),max(6,11*k),P[c][1],None,0,4)
    for i,v in enumerate(V or ()): mark(x+w*.87,y+g*(i+.68),v,z+i*every,k)
def net(X,Y,t,k=1.0):
    "a small network of dots"
    L=[[(X+(j-1)*110*k,Y+(i-(n-1)/2)*82*k) for i in range(n)] for j,n in enumerate((3,4,3))]
    with al(ez(t)):
        for a,b_ in zip(L,L[1:]): [line([p,q],P['w'][1],3) for p in a for q in b_]
        for a in L: [dot(*p,21*k,TX['w']) for p in a]
OK=(1,)*6; BAD=(0,1,0,0,0,1)
def s00(b):
    T(b,['Overfitting:','learned, or memorized?'],8,'Keeping deep networks stable','1706.03762','cs231n.github.io/neural-networks-2')
    for x,c,V in ((1210,'in',OK),(1510,'yellow',BAD)): sheet(x,350,250,300,c,-1,V,-1)
def s01(b):
    t,u,w=cue(0,'On that exam'),cue(0,'Then comes'),cue(0,'and most'); n=cue(1,'A network'); two_=G_()>n
    sheet(150,310,460,480,'in',.1,OK,t); sheet(1310,310,460,480,'yellow',u,BAD,w)
    label(1540,860,'not learned',cue(1,"but didn't"),'err',48) if not two_ else None
    with until(n+.2): label(380,275,'old exam',.1,'in',50); label(1540,275,'new exam',u,'yellow',50); person(960,490,72,.1,'gray','student'); label(380,860,'learned by heart',cue(0,'learns it'),'in',48)
    if two_: label(380,275,'training text',n+.4,'in',50); label(1540,275,'new text',n+.6,'yellow',50); net(960,540,n,1.2); label(960,765,'network',n+.3,'w',44); label(960,880,'overfitting',cue(1,"That's called"),'err',70)
    e=cue(2,'But how'); pulse([(640,540),(780,540)],e,e+1.2,TX['in'],18); pulse([(1140,540),(1280,540)],e+1.2,e+2.4,TX['yellow'],18)
    arrow((640,540),(780,540),.5,TX['in'],6); arrow((1140,540),(1280,540),u,TX['yellow'],6)
import math as M
TR=lambda x:.78*M.exp(-3*x)+.07
VA=lambda x:.78*M.exp(-3.2*x)+.13+.36*x*x
def s02(b):
    if G_()<b[1]-.05:
        k=cue(0,'So keep'); n=cue(0,'and never'); z=cue(0,'Then test')
        sheet(150,310,460,480,'in',-1); sheet(1310,310,460,480,'yellow',-1); net(960,540,-1,1.2); label(960,765,'network',-1,'w',44)
        label(380,275,'training text',-1,'in',50); label(1540,275,'new text',-1,'yellow',50); arrow((640,540),(780,540),-1,TX['in'],6)
        lock(1540,560,n,'yellow',k=1.7); label(1540,860,'kept aside',k,'yellow',48); label(380,860,'used for training',n+.5,'in',48); pulse([(640,540),(780,540)],n+.6,n+1.8,TX['in'],16)
        return
    F=chart(230,820,1230,290,'time in training','loss: how wrong it is',b[1]); f=cue(1,'On the training'); g,r=cue(2,'it falls too'),cue(2,'But then'); s=cue(2,'So this is'); m=.57; pts=lambda h,a,z:[F(a+(z-a)*i/40,h(a+(z-a)*i/40)) for i in range(41)]
    curve(pts(TR,0,1),P['in'][1],f+.4,2.4,10); label(1420,F(0,TR(1))[1]+14,'training text',f+.4,'in',48,'l',420); sheet(1275,F(0,TR(1))[1]-60,110,125,'in',f)
    e=cue(2,'On the new'); curve(pts(VA,0,m),P['yellow'][1],g,1.6,10); curve(pts(VA,m,1),P['yellow'][1],r,1.6,10); label(1420,F(0,VA(1))[1]+14,'new text',e+.2,'yellow',48,'l',420); sheet(1275,F(0,VA(1))[1]-60,110,125,'yellow',e)
    x,y=F(m,VA(m))
    with al(ez(cue(2,'From here'))): box(x+4,292,1230-x-4,524,mix(BG,P['err'][1],.22),None,0,4)
    if G_()>cue(2,'From here'): curve(pts(TR,m,1),P['in'][1],-9,1,10); curve(pts(VA,m,1),P['yellow'][1],-9,1,10)
    label((x+1230)/2,345,'memorizing',cue(2,'the network mostly'),'err',46)
    with al(ez(s)): line([(x,292),(x,816)],TX['out'],5,1,False,[14,12]); dot(x,y,22,TX['out'])
    label(x-20,345,'stop here',s+.2,'out',46,'r'); label(1275,345,'make this harder?',cue(3,"You can also"),'err',50,'l',550)
def steps(t,every,n):
    "how many steps have passed since second t"
    return sum(ez(t+i*every,.08)>.5 for i in range(n))
HOME=((1,4),(2,5),(0,3),(2,4)); KNOW=2
def s03(b):
    k=cue(0,'One student'); c=cue(0,'and the others'); l=cue(0,'but most'); a=cue(1,'a few students'); nw=cue(1,'Now nobody'); ev=cue(1,'Everyone has')
    st=steps(a,1.9,4); off=HOME[st-1] if st else ()
    if G_()>b[2]-.1: off=()
    for i in range(N):
        yl=i==KNOW and G_()>k; lr=ez(ev+i*.12) if i!=KNOW else 0
        if i in off:
            box(cx(i)-46,560,92,92,None,MUT,4,46,[12,10]); box(cx(i)-92,690,184,78,None,MUT,4,38,[12,10])
        else: person(cx(i),650,54,.1+i*.1,'gray'); person(cx(i),650,54,k,'yellow') if i==KNOW else person(cx(i),650,54,ev+i*.12,'in')
        q=k+.3 if i==KNOW else c+.3+abs(i-KNOW)*.35
        if i not in off:
            sheet(cx(i)-85,330,170,190,'yellow' if i==KNOW or not lr>.5 else 'in',q,(1,)*3,q+.2,.1,3)
    if G_()<b[1]-.05:
        for i in range(N):
            if i!=KNOW: d=1 if i>KNOW else -1; q=c+abs(i-KNOW)*.35; arrow((cx(i-d)+d*95,425),(cx(i)-d*95,425),q,TX['yellow'],6)
        label(cx(KNOW),850,'knows it all',k+.2,'yellow',46,w=320); label(cx(4),850,'only copy',c+.4,'gray',46); label(960,265,'the group looks good, but most learn nothing',l,'err',46)
    else:
        label(960,265,'every day, others stay home',a,'yellow',48) if not G_()>b[2]-.1 else label(960,265,'and in a network?',b[2]+.2,'yellow',48); label(960,870,'everyone has to learn',ev,'in',54)
V8=(2,4,6,2,4,6)
def s04(b):
    z=cue(0,'some of them'); n=cue(0,'there are numbers'); g=cue(1,'are made'); tt=cue(1,'the total'); al_=cue(2,'All the numbers')
    off=[0]*N; s1,s2,s3=ez(z,.4),ez(z+1.9,.4),ez(z+3.8,.4)
    for i in range(N): off[i]=(s1*(1-s2) if i in (0,5) else 0)+(s2*(1-s3) if i in (2,3) else 0)+(s3 if i in (1,4) else 0)
    back=ez(al_,.7); up=ez(g,.8)*(1-back); off=[o*(1-back) for o in off]
    with until(n+1.5):
        for i in range(N): person(cx(i),440,54,-1,'yellow' if i==KNOW else 'in')
    X=230; W_=[]
    for i,v in enumerate(V8):
        o=off[i]; hh=v*40*(1-o)*(1+.5*up); q=ez(n+i*.12)
        with al(q):
            box(cx(i)-65,800-v*40,130,v*40,None,MUT,3,8,[9,8]) if o>.02 else None
            box(cx(i)-65,800-hh,130,hh,P['in'][1],None,0,8)
            if up>.02 and o<.02: line([(cx(i)-62,800-v*40),(cx(i)+62,800-v*40)],BG,5,1,False,[12,10])
            d=o>.5; s='0' if d else str(int(v*1.5) if up>.5 else v); bx(cx(i)-65,825,130,90,s,'gray' if d else 'yellow' if up>.5 else 'in',56)
        W_.append(v*(1-o)*(1+.5*up))
    if G_()<b[1]-.1: label(960,265,'a new random choice at every training step',z+.4,'yellow',46); label(960,380,'dropout',cue(0,'This is called'),'yellow',72)
    elif G_()<b[2]-.05:
        label(960,265,'made a bit larger',g,'yellow',46); label(330,372,'total',tt,'out',46,'r')
        with al(ez(tt)): box(360,335,24*50,46,None,MUT,3,8,[9,8])
        q=ez(tt+.2,.9); x=360
        for w in W_:
            box(x+2,338,max(0,w*50*q-4),40,P['out'][1],None,0,6); x+=w*50*q
    else:
        label(960,265,'after training: all numbers are used',b[2],'out',50) if G_()<b[3]-.05 else label(960,265,'no single number to rely on',b[3],'out',50)
        label(960,380,'but too sure of its answers?',cue(3,'But it can'),'yellow',50)
KW=['milk','water','tea','car','sun']
def key(X,H,soft,t0,base=790,w=130,gap=60,names=True,every=.0,tz=None,num=True):
    "the answer key: one bar for each possible word. soft 0: all for milk, 1: a little for the others"
    for i,s in enumerate(KW):
        q=ez(t0 if i==0 else (tz or t0)+i*every); v=lerp(1,.84,soft) if i==0 else lerp(0,.04,soft); x=X+i*(w+gap); c='out' if i==0 else 'yellow'
        with al(q):
            if i==0 and soft>.02: box(x,base-H,w,H,None,MUT,3,8,[9,8])
            box(x,base-max(4,H*v*(q if i==0 else 1)),w,max(4,H*v*(q if i==0 else 1)),P[c][1] if v>.01 else MUT,None,0,8); text(x+w/2,base+55,s,42,INK,1,an='c')
            if num: text(x+w/2,base-max(4,H*v)-18,('100%' if i==0 else '0') if soft<.08 else '',40,TX[c] if v>.01 else MUT,1,an='c')
            if num and i==0 and soft>.3: text(x+w+18,base-H*.93,'a bit less',40,TX['out'],1)
    line([(X-25,base),(X+5*w+4*gap+25,base)],MUT,4,ez(t0))
def s05(b):
    q=cue(0,'the cat'); k=cue(0,'The answer key'); m=cue(0,'milk'); o=cue(0,'All other'); u=cue(0,'So the network'); a=cue(1,'takes a little'); sh=cue(1,'and shares'); g=cue(1,'But now'); n=cue(1,'This is called')
    for i,s in enumerate(('the','cat','drank','?')): bx(110+i*190,225,175,92,s,'in' if i<3 else 'yellow',46,None,.1+i*.25)
    with al(ez(k)): box(110,350,1090,550,NEU,P['gray'][1],3,14)
    label(150,410,'answer key',k+.2,'gray',42,'l') if G_()<a-.1 else label(150,410,'softer answer key',a,'yellow',42,'l')
    key(205,310,ez(a+.2,1.4),m,every=.15,tz=o)
    label(1515,520,'be completely sure!',u+.8,'err',50,w=600) if G_()<a-.1 else None
    if G_()<b[2]-.05: label(1515,520,'milk is still the best',cue(1,'Milk is still'),'out',50,w=600); label(1515,630,'no need to be',g,INK,46,w=600); label(1515,690,'completely sure',g+.2,INK,46,w=600)
    else: label(1515,520,'where?',b[2]+.2,INK,62,w=600); label(1515,740,'dropout',b[2],'yellow',62,w=620)
    label(1515,850,'label smoothing',n,'yellow',62,w=620)
def column(x,y,t,k,w=54,n=6):
    "six numbers after dropout: the dark ones are set to zero. Another choice every second and a half"
    s=steps(t+1.5,1.5,k); R_=random.Random(int(x)+s*7); off=R_.sample(range(n),2)
    with al(ez(t)):
        for i in range(n):
            Y=y+(i-n/2)*44; box(x-w/2,Y+3,w,38,P['yellow'][1] if i not in off else BG,P['yellow'][1] if i not in off else MUT,3,6)
            if i in off: text(x,Y+33,'0',30,MUT,1,an='c')
def plus(x,y,t):
    with al(ez(t)): dot(x,y,32,P['gray'][1]); text(x,y+17,'+',52,BG,1,an='c')
def s06(b):
    if G_()<b[2]-.05:
        y=500; w,p,d=cue(0,'each word'),cue(0,'with its position'),cue(0,"That's the first"); L=b[1]; q=(cue(1,'attention'),cue(1,'and a small')); r=cue(1,'Dropout is'); e=cue(1,'before the input')
        bx(90,235,180,100,'word','in',42,None,w); arrow((180,345),(180,455),p+.2,TX['in'],5); bx(90,700,180,100,'position','in',38,None,p); arrow((180,690),(180,545),p+.3,TX['in'],5); plus(180,y,p+.4)
        arrow((216,y),(1650,y),L,MUT,5) if G_()>L-.1 else arrow((216,y),(293,y),d-.2,MUT,5); column(330,y,d,9); label(330,682,'dropout',d+.3,'yellow',42,w=170)
        with al(ez(.1)): box(430,235,1180,565,None,P['gray'][1],3,20,[14,10])
        label(1020,300,'one layer',L+.4,'gray',42) if G_()>L else label(1020,530,'the Transformer',.2,'gray',70)
        for i,s in enumerate(('attention','network')):
            x=495+i*570; bx(x,y-65,235,130,s,'w',44,None,q[i]); column(x+300,y,r+.3+i*.5,5); label(x+300,682,'dropout',r+.5+i*.5,'yellow',42,w=230); plus(x+415,y,e+i*.25)
            path([(x-35,y),(x-35,755),(x+415,755),(x+415,y+38)],e+i*.25,TX['in'],7)
        bx(1665,y-60,165,120,'output','out',42,None,L+.9)
    else:
        a=cue(2,'And the answer'); u=cue(2,'the model learns'); g=cue(2,'But its')
        with al(ez(a-.3)): box(110,230,1090,670,NEU,P['gray'][1],3,14)
        label(150,300,'answer key',a-.2,'gray',42,'l') if G_()<a+.9 else label(150,300,'softer answer key',a+.9,'yellow',42,'l')
        key(205,400,ez(a+1,1.4),a-.1,every=.03)
        bx(1270,330,550,170,'more unsure','yellow',56,None,u); arrow((1545,520),(1545,600),g-.1,INK,6); bx(1270,620,550,170,'better score','out',56,None,g)
def s07(b): short([('a network can learn its training text by heart','err',.2),('new text shows you when that happens','yellow',cue(0,'New text')),('dropout and a softer answer key help','in',cue(0,'Dropout and'))])
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s01': [(150, 890, 1620, 0, 0, 10.6)], 's02': [(150, 890, 1620, 0, 0, 8.1), (230, 898, 1476, 0, 2, 10.4)], 's05': [(110, 905, 1648, 0, 0, 11.3), (110, 905, 1648, 0, 1, 11.1)], 's07': [(230, 756, 1460, 0, 0, 7.8)]}
moves(globals(),MOVE)
