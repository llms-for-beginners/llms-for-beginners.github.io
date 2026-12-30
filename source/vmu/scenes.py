import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
import numpy as np
# AdamW = green, Muon = blue, Muon without weight decay = red, gradient and running sum = orange, words = tan, weights before anyone touches them = purple
kit.FIGPRE='Paper: '
AD,MB='out','in'
color('word','#3A3220','#D8C27A','#E9D79C')
CH=['1 Training','2.1 One matrix','2.1 Even directions','2.1 Newton-Schulz','2.2 Two fixes','2.3 Many cards','3.2 Half the work','3.3 Moonlight','4 Limits']
kit.SEC={0:'#DDE1E8',1:TX['purple'],2:TX['blue'],3:TX['yellow'],4:TX['orange'],5:TX['purple'],6:TX['green'],7:TX['pink'],8:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','What an optimizer does'),'s02':(0,'Section 1','Where the numbers sit'),'s03':(1,'Section 2.1','One matrix of the MLP'),'s04':(1,'Section 2.1','Number by number, or as a whole'),'s05':(1,'Section 2.1','Step 1: momentum'),'s06':(2,'Section 2.1','The directions of a matrix'),'s07':(2,'Section 2.1','When one direction is too strong'),'s08':(2,'Section 2.1','Step 2: make them equally strong'),'s09':(3,'Section 2.1','Newton-Schulz: getting ready'),'s10':(3,'Section 2.1','Newton-Schulz: the matrix times itself'),'s11':(3,'Section 2.1','Newton-Schulz: adding three parts'),'s12':(3,'Section 2.1','Newton-Schulz: five rounds'),'s13':(3,'Section 2.1','The whole path for one matrix'),'s14':(4,'Section 2.2','New here, 1: weight decay'),'s14b':(4,'Section 2.2','Why large weights hurt'),'s15':(4,'Section 2.2','The step depends on the shape'),'s15b':(4,'Section 2.2','Small matrices: steps too large'),'s15c':(4,'Section 2.2','New here, 2: a step that fits the matrix'),'s16':(4,'Section 2.2','Muon and AdamW in one model'),'s17':(4,'Section 2.2','The update in code'),'s18':(5,'Section 2.3','One matrix, many cards'),'s19':(6,'Section 3.2','About half the computing'),'s20':(7,'Section 3.3','A larger model'),'s21':(7,'Section 3.3','Fully trained'),'s22':(7,'Section 3.4','A look inside the matrices'),'s23':(8,'Sections 3.5, 4','What to keep in mind'),'s24':(8,'In short','What to remember')}
FIG={'s05':'drawn from Equation 1','s08':'drawn from Equation 1','s10':'drawn from Equation 2','s11':'drawn from Equation 2','s12':'Equation 2','s13':'Equation 1','s14':'Figure 2','s15':'Lemma 1','s14b':'drawn from the text','s15b':'Lemma 1','s15c':'Equation 4','s16':'drawn from the text','s18':'Algorithm 1','s19':'Figure 1a','s20':'Table 4','s21':'Table 5','s22':'Appendix F','s23':'Table 7'}
def glow(x,y,w,h,t,c='yellow',n=2,d=1.2):
    "a frame that lights up n times and goes away: look here"
    q=lin(t,n*d); a=math.sin(q*n*math.pi)**2 if 0<q<1 else 0
    if a>0:
        with al(a): box(x,y,w,h,None,TX[c],6,14)
SV0=np.array([1,.62,.4,.27,.19,.14,.11,.09,.075,.06])
def ns(k):
    x=SV0/np.sqrt((SV0**2).sum())
    for _ in range(k): x=3.4445*x-4.7750*x**3+2.0315*x**5
    return x
CX=lambda i:177+i*174
def bars10(V,c,base=880,h=300,w=110,a=None):
    for i,v in enumerate(V):
        with al(1 if a is None else a[i]): box(CX(i)-w/2,base-h*v,w,h*v,c,None,0,8)
def gridp(x,y,nx,ny,s,t,c='orange',g=6,seed=2.1,lit=None):
    with al(ez(t)):
        for r in range(ny):
            for k in range(nx): i=r*nx+k; box(x+k*(s+g),y+r*(s+g),s,s,TX[c] if lit==i else mix(BG,P[c][1],.3+.6*abs(math.sin(i*seed))),None,0,5)
def s00(b): title_slide(b[0],'Muon is Scalable','for LLM Training','Jingyuan Liu, Jianlin Su, Xingcheng Yao, Zhejun Jiang, Guokun Lai, et al.','Moonshot AI, UCLA · February 2025',[('Paper','arxiv.org/abs/2502.16982'),('Code','github.com/MoonshotAI/Moonlight')])
f5=lambda x:3.4445*x-4.7750*x**3+2.0315*x**5
def neu(x,y,j,t,r=30,c='purple',a=1):
    "a neuron: a dot with its number"
    with al(ez(t,.3)*a): dot(x,y,r,P[c][1]); text(x,y+r*.42,str(j),r*1.2,BG,1,an='c')
def mat(x,y,V,u,c,t,every=0,sz=None):
    "a small matrix with its numbers"
    for r,row_ in enumerate(V):
        for k,v in enumerate(row_):
            with al(ez(t+every*(k+r*len(row_)))): box(x+k*u,y+r*u,u-8,u-8,P[c][0],P[c][1],3,10); text(x+k*u+(u-8)/2,y+r*u+(u-8)/2+(sz or u*.46)*.36,str(v).replace('-','−'),sz or u*.46,INK,1,an='c')
def tiles(x,y,nx,ny,s,c,seed=2.1,g=4,hi=1):
    for r in range(ny):
        for k in range(nx): box(x+k*(s+g),y+r*(s+g),s,s,mix(BG,P[c][1],(.3+.6*abs(math.sin((r*nx+k)*seed+seed)))*hi),None,0,4)
def model_(y,t,cm=None,step=.35):
    "the whole model. cm: color of embedding/norm/output and of the matrices"
    ro,mc=cm or ('gray','purple'); H=330
    for i,w in enumerate(('the','cat','drank')): label(165,y-90+i*105,w,t+i*.12,'word',46)
    arrow((265,y),(320,y),t+step,TX['word'],6)
    with al(ez(t+step)): box(330,y-H/2,205,H,P[ro][0],P[ro][1],3,14); text(432,y+14,'embedding',34,INK,1,an='c')
    arrow((540,y),(592,y),t+2*step,TX['word'],6)
    with al(ez(t+2*step)): box(600,y-H/2-70,790,H+110,None,LINE,3,18,[16,12]); text(995,y+H/2+88,'one of many layers',38,TX['gray'],1,an='c')
    for j,(x,n,tt) in enumerate(((625,'attention',t+2*step+.3),(1010,'MLP',t+3*step+.3))):
        with al(ez(tt)): box(x,y-H/2,36,H,P[ro][0],P[ro][1],3,8); box(x+52,y-H/2,300,H,NEU,P[mc][1],3,14); text(x+202,y-H/2-22,n,42,TX[mc],1,an='c')
    arrow((1395,y),(1440,y),t+4*step+.3,TX['word'],6)
def matrices(y,t,c='purple'):
    for k in range(4):
        with al(ez(t+k*.15)): tiles(695+(k%2)*138,y-130+(k//2)*140,6,6,16,c,1.3+k)
    for k in range(2):
        with al(ez(t+.7+k*.2)): tiles(1082 if k==0 else 1152,y-140+k*120,13 if k==0 else 6,5 if k==0 else 8,15,c,2.7+k,3)
def out_(y,t,ro='gray'):
    with al(ez(t)): box(1450,y-165,190,330,P[ro][0],P[ro][1],3,14); text(1545,y-4,'output',36,INK,1,an='c'); text(1545,y+40,'layer',36,INK,1,an='c')
SPOT={**{k:('MLP',) for k in ('s03','s04','s05','s06','s07','s08','s09','s10','s11','s12','s13','s14')},'s14b':('attention','MLP'),'s15b':('attention','MLP'),'s15':('attention','MLP'),'s15c':('attention','MLP')}
def mini(lit):
    "the whole model in the header, with the part of this slide lit"
    def b(x,w,n): on=n in lit; box(x,113,w,42,P['purple'][0] if on else BG,P['purple'][1] if on else LINE,3 if on else 2,7); w>30 and text(x+w/2,142,n,21,INK if on else MUT,1 if on else False,an='c')
    b(1128,20,''); line([(1150,134),(1158,134)],MUT,3); box(1160,104,214,60,None,MUT,2,9); b(1168,120,'attention'); b(1294,72,'MLP'); line([(1376,134),(1384,134)],MUT,3); b(1386,20,'')
_frame=kit.frame
def frame2(sid,*a):
    _frame(sid,*a)
    if sid in SPOT: mini(SPOT[sid])
kit.frame=frame2
def s01(b):
    g,w,s,al_,o,a,m=cue(0,'and guesses'),cue(0,'finds out'),cue(1,'every number'),cue(1,'All these'),cue(2,'The optimizer'),cue(2,'AdamW'),cue(2,'Muon is')
    label(235,330,'the cat drank',.1,'word',46); arrow((395,315),(505,315),.6,TX['word'],7)
    with al(ez(.4)): box(520,215,330,210,None,P['purple'][1],4,16)
    gridp(548,240,7,4,34,.5,'purple',5); label(685,480,'the model',.7,'purple',42)
    arrow((865,315),(985,315),g,TX['word'],7); bx(1000,250,230,130,'juice','word',48,None,g+.2); label(1115,440,'its guess',g+.5,INK,40)
    arrow((1245,315),(1365,315),w,TX['red'],7); bx(1380,250,360,130,'how wrong?','err',48,None,w+.2); label(1560,440,'right: milk',w+.7,'word',42)
    if G_()<b[2]-.05:
        path([(1560,470),(1560,590),(685,590),(685,505)],b[1]+.1,TX['orange'],8)
        with al(ez(s-.2)): box(300,640,770,240,None,P['orange'][1],4,16)
        for i in range(30):
            x,y=350+(i%10)*74,690+(i//10)*66; up=(i*7)%3!=1
            if ez(s+(i%10)*.12)>.4: arrow((x,y+(20 if up else -20)),(x,y-(20 if up else -20)),s+(i%10)*.12,TX['orange'],6)
        label(1390,790,'gradient',cue(1,'the gradient'),'orange',62); glow(290,630,790,260,al_,'orange',1)
    else:
        bx(250,650,330,170,'gradient','orange',50,None,b[2]-.2); arrow((595,735),(735,735),o); bx(750,630,420,210,'optimizer','yellow',56,None,o+.1); arrow((1185,735),(1325,735),o+.8); bx(1340,650,300,170,'a step','gray',50,None,o+.9)
        label(860,900,'AdamW',a,AD,50); label(1080,900,'Muon',m,MB,50); glow(740,620,440,230,m+.4,MB,1); pulse([(595,735),(735,735)],o+2.2,o+3.4,TX['orange'],15); pulse([(1185,735),(1325,735)],o+3.5,o+4.7,TX['yellow'],15)
def s02(b):
    y=510; e,l,o,s,m,q,z=cue(0,'The embedding'),cue(0,'Then come'),cue(1,'At the end'),cue(1,'milk should'),cue(2,'the numbers form'),cue(2,'large tables'),cue(2,'These are')
    st=max(.3,(l-e)/2); model_(y,min(.1,e-st+.2),None,st); out_(y,o)
    for i,(w,v) in enumerate((('juice',.35),('milk',.9),('table',.12))): yy=y-80+i*110; label(1660,yy,w,o+.8+i*.2,'word' if w=='milk' else MUT,40,'l'); box(1660,yy+16,170*v*ez(s if w=='milk' else o+1.2,.6),26,P['word'][1] if w=='milk' else P['gray'][1],None,0,5)
    glow(1645,y-15,200,85,s+.6,'yellow',1); matrices(y,m)
    for x in (677,1062): glow(x-8,y-173,316,346,z+(.4 if x>1000 else 0),MB,2)
    pulse([(280,y),(585,y)],e+1,e+2.4,TX['word'],15); label(995,860,'matrices: rows and columns',q,'purple',46); pulse([(600,y+190),(1390,y+190)],l+2,l+4.4,TX['word'],15)
W2=((1,2),(1,0))
def s03(b):
    k,wd,ne,mu,ad,an_,z,ch=cue(0,'the first matrix'),cue(0,'the vector of'),cue(1,'belongs to'),cue(1,'The neuron'),cue(1,'and adds'),cue(1,"That's its"),cue(2,'So the column'),cue(2,'A training'); u=150; x0,xa,xy,y=170,720,1330,520
    mat(xa,y-u,W2,u,'purple',.1); label(xa+u-4,y+u+62,'first matrix of the MLP',k,'purple',46,w=700)
    label(x0+u-4,y-u/2-40,'milk',wd+.3,'word',58); mat(x0,y-u/2,((1,2),),u,'word',wd); label(x0+u-4,y+u/2+56,'its vector',wd+.6,'word',42); label(xa-90,y+25,'×',wd+1,INK,76)
    for j in (0,1): neu(xa+j*u+u/2-4,y-u-55,j+1,ne+j*.5,36)
    mw=cue(0,'The MLP works'); pulse([(xa-10,y-u-14),(xa+2*u,y-u-14)],mw,mw+1.6,TX['purple'],14)
    label(xa-40,y-u-40,'neurons',ne+.2,'purple',44,'r')
    for j in (0,1):
        t=mu+j*2.6; glow(xa+j*u-8,y-u-100,u+8,2*u+104,t,'yellow',1,2.4)
        with al(ez(ad+j*1.6)): box(xy+j*u,y-u/2,u-8,u-8,P['gray'][0],P['gray'][1],3,10); text(xy+j*u+u/2-4,y+18,('3','2')[j],69,INK,1,an='c')
        neu(xy+j*u+u/2-4,y+u/2+40,j+1,ad+.2+j*1.6,28)
    label(xy-80,y+25,'=',ad-.3,INK,76); label(xy+u-4,y-u/2-40,'their answers',an_,INK,46)
    if G_()<b[2]-.1: label(960,840,'1 × 1  +  2 × 1  =  3' if G_()<mu+2.6 else '1 × 2  +  2 × 0  =  2',mu+.6 if G_()<mu+2.6 else mu+2.7,INK,52)
    for j in (0,1): glow(xa+j*u-8,y-u-100,u+8,2*u+104,z+.3+j*.8,'purple',1,1.4)
    for i in range(4): x,yy=xa+(i%2)*u+u-30,y-u+(i//2)*u+72; d=26 if i in (0,3) else -26; arrow((x,yy+d),(x,yy-d),ch+.4+i*.2,TX['orange'],7)
    [glow(x0+i*u-8,y-u/2-8,u+8,u+8,wd+2+i*.9,'word',1) for i in (0,1)]; pulse([(xa-10,y+u+4),(xa+2*u,y+u+4)],ch+2.6,ch+4.4,TX['orange'],14); label(960,840,'one step changes every column',ch+1,'orange',50); note('A small example. Real matrices have thousands of rows and columns.')
def s04(b):
    x,y,s,g=560,330,84,8; u=s+g; w=cue(0,'For each one'); label(1590,560,'one matrix',.5,'purple',46,w=400); label(1590,620,'of the MLP',.7,'purple',46,w=400); c1,c2,m=cue(1,'the numbers in a'),cue(1,'when two'),b[2]
    gridp(x,y,8,5,s,.1,'purple',g)
    for j in range(8): neu(x+j*u+s/2,y-48,j+1,.3+j*.08,28)
    label(x-40,y-34,'neurons',.8,'purple',44,'r')
    if G_()<b[1]-.05:
        k=int(min(39,max(0,(G_()-1.2)*5))); kit.G.log.append(k)
        if G_()>1.2: box(x+(k%8)*u-6,y+(k//8)*u-6,s+12,s+12,None,TX[AD],8,12)
        label(300,600,'AdamW',.6,AD,64); label(960,860,'one number at a time',w,AD,50)
    elif G_()<m-.1:
        for q in range(2): glow(x+2*u-10,y-90,s+20,5*u+96,c1+.2+q*1.4,'yellow',1,1.3)
        for j in (4,5):
            with al(ez(c2+(j-4)*.4)): box(x+j*u-6,y-86,s+12,5*u+86,None,TX['orange'],6,14)
            for r in range(5):
                if ez(c2+.5+r*.1)>.4: yy=y+r*u+s/2; d=22*(1 if r!=3 else -1); arrow((x+j*u+s/2,yy+d),(x+j*u+s/2,yy-d),c2+.5+r*.12,TX['orange'],7)
        label(300,600,'AdamW',-9,AD,64); label(960,860,'nearly the same change',c2+1,'orange',50)
    else:
        with al(ez(m)): box(x-22,y-100,8*u+36,5*u+118,None,TX[MB],9,20)
        label(300,600,'Muon',m+.2,MB,72); label(960,870,'the whole matrix at once',m+.5,MB,50); pulse([(x-22,y+5*u+18),(x+8*u+14,y+5*u+18)],m+.8,m+2.2,TX[MB],15)
G1=(.8,1,.7,.9,1,.8); G2=(.9,-1,.8,-.9,1,-.8)
def s05(b):
    nw,sa,ju,ru,sh,sm,ca,z=cue(0,"there's a new"),cue(0,'Some sugg'),cue(0,'and others'),cue(1,'a running sum'),cue(1,'the old sum'),cue(2,'What says'),cue(2,'What jumps'),cue(2,'Muon goes')
    X=lambda i:470+i*150; YS=(400,710)
    for r,(G,y) in enumerate(((G1,YS[0]),(G2,YS[1]))):
        line([(400,y),(1300,y)],LINE,4,ez(.1+r*.2)); label(360,y+14,('one number','another one')[r],.3+r*.2,INK,42,'r')
        for i,v in enumerate(G):
            h=95*v*ez(nw+i*.35+r*.1,.4); box(X(i)-40,y-max(h,0),80,abs(h),P['orange'][1],None,0,6)
        glow(405,y-115,890,225,(sa,ju)[r]+.4,'orange',1,1.6)
    label(850,874,'a new gradient each time',nw+.8,'orange',44)
    T=[ru+1.2+i*((sm+.4-ru-1.2)/6) for i in range(6)]
    for r,(G,y) in enumerate(((G1,YS[0]),(G2,YS[1]))):
        m=0
        for i,v in enumerate(G): m=lerp(m,.95*m+v,ez(T[i],.5))
        with al(ez(ru)): line([(1450,y),(1750,y)],LINE,4)
        h=40*m; box(1540,y-max(h,0),120,max(abs(h),2 if G_()>T[0] else 0),P[MB][1],None,0,6)
    label(1600,874,'running sum',ru,MB,46); k=max([i for i in range(6) if G_()>=T[i]],default=-1)
    if 0<=k and G_()<sm+1:
        for y in YS: box(X(k)-52,y-112,104,224,None,TX[MB],5,12)
    if G_()<sm: label(1600,560,'old sum × 0.95',sh+.3,INK,38,w=380)
    glow(1500,190,200,220,sm+.6,MB,2); glow(1500,640,200,130,ca+.5,MB,2); pulse([(1450,895),(1750,895)],z,z+1.8,TX[MB],14); pulse([(1450,895),(1750,895)],z+2.2,z+3.8,TX[MB],14); pulse([(420,400),(1300,400)],sm+.6,sm+2.4,TX['orange'],14); pulse([(420,710),(1300,710)],ca+.4,ca+2.2,TX['orange'],14); note('Example values, added up with the factor from the paper, 0.95.')
MA,MO=((1,1),(1,1)),((1,-1),(-1,1))
def s06(b):
    d,ta,n1,n2,st,dn,sv=cue(0,'Both columns'),cue(1,'taken apart'),cue(1,'In the first'),cue(1,'In the second'),cue(2,'five times'),cue(2,'a direction'),cue(2,'a singular'); u=140; y=330; x0,xa,xo=110,690,1240
    mat(x0,y,((6,4),(4,6)),u,'orange',.1,.1)
    for j in (0,1): neu(x0+j*u+66,y-50,j+1,.5+j*.2); glow(x0+j*u-8,y-92,u+8,2*u+96,d+.2+j*.5,'yellow',2,1.3)
    label(x0+136,y+2*u+50,'the running sum',.8,'orange',40,w=420)
    label(455,y+u+20,'=',ta,INK,76); label(600,y+u+20,'5 ×',ta+.4,INK,66,w=170); mat(xa,y,MA,u,MB,ta+.5); label(1035,y+u+20,'+',n2-.9,INK,76); label(1150,y+u+20,'1 ×',n2-.6,INK,66,w=170); mat(xo,y,MO,u,MB,n2-.3)
    for x in (xa,xo):
        for j in (0,1): neu(x+j*u+66,y-50,j+1,ta+1.4 if x==xa else n2+.5)
    label(xa+136,y+2*u+50,'the same way',n1,MB,42,w=440); label(xo+136,y+2*u+50,'opposite ways',n2,MB,42,w=440); glow(xa-10,y-10,2*u+12,2*u+12,n1+.3,'yellow',2); glow(xo-10,y-10,2*u+12,2*u+12,n2+.3,'yellow',2)
    for x,v,t in ((xa-60,5,st),(xo-60,1,st+.8)): box(x,740,80*v*ez(t,.8),76,P['orange'][1],None,0,8)
    label(560,795,'strength',st,'orange',46,'r'); label(1700,y+u+16,'directions',dn,MB,50,w=330); label(1640,795,'singular values',sv,'orange',46,w=400)
    pulse([(xa-10,y+2*u+4),(xa+2*u,y+2*u+4)],n1+1.3,n1+2.7,TX['yellow'],14); pulse([(xo-10,y+2*u+4),(xo+2*u,y+2*u+4)],n2+2.4,n2+4,TX['yellow'],14)
    glow(xa-75,725,960,106,sv+.1,'orange',1); note('A small example with made-up numbers.')
def arrows2(cx,cy,u,V,t,c):
    line([(cx,cy),(cx+7*u,cy)],LINE,4,ez(t)); line([(cx,cy),(cx,cy-7*u)],LINE,4,ez(t))
    off=((26,30,'l'),(-10,-26,'c')) if V[0][1]>1 else ((-30,62,'c'),(28,14,'l'))
    for j,(v,(dx,dy,an)) in enumerate(zip(V,off)):
        arrow((cx,cy),(cx+v[0]*u,cy-v[1]*u),t+.4+j*.5,TX[c],11); label(cx+v[0]*u+dx,cy-v[1]*u+dy,f'neuron {j+1}',t+.9+j*.5,c,42,an)
def s07(b):
    if G_()<b[1]-.05:
        a,cl,st,le=cue(0,'as an arrow'),cue(0,'are close'),cue(0,'So the strong'),cue(0,'and both'); u=150
        mat(230,390,((6,4),(4,6)),u,'orange',.1)
        for j in (0,1): neu(230+j*u+71,335,j+1,.3); glow(222+j*u,290,u+8,2*u+104,a-1+j*.7,'yellow',1,1.3)
        arrows2(960,850,82,((6,4),(4,6)),a,'orange'); label(376,770,'nearly the same change',le,'orange',42,w=600)
        with al(ez(st+.2)): line([(960,850),(960+82*6.6,850-82*6.6)],TX['yellow'],6,ez(st+.2,.9),True,[16,12])
        label(960+82*6.6+20,850-82*6.6-6,'strong direction',st+.8,'yellow',38,'l',340); pulse([(960,850),(1370,440)],cl+.4,st,TX['yellow'],15); pulse([(960,850),(1370,440)],le+.6,le+2.2,TX['yellow'],15)
    else:
        m,f,w,z=cue(1,'many directions'),cue(1,'a few of'),cue(1,'and most'),cue(1,'Then the model'); bars10(SV0,P['orange'][1],h=520,a=[ez(b[1]+.1+i*.1) for i in range(10)])
        label(960,250,'ten directions of a larger matrix',b[1]+.4,'orange',46); label(560,420,'strong',f,'orange',52); label(1300,730,'weak',w,'gray',52); glow(100,330,350,565,z+.2,'yellow',2); glow(CX(2)-80,790,8*174-10,105,w+.3,'gray',1)
        note('Example values.')
def s08(b):
    kp,eq,tr,pt,n1,n2,ra,og,oz,wk=cue(0,'It keeps'),cue(0,'equally strong'),cue(0,'both get'),cue(1,'Put together'),cue(1,'The first neuron'),cue(1,'and the second'),cue(2,'at a right'),cue(2,'orthogonal,'),cue(2,'orthogonalization'),cue(2,'So the weak'); u=104; y=330; q=ez(tr,.9)
    xa,xo,xr=230,620,960
    for x,V,s,t in ((xa,MA,5,.1),(xo,MO,1,.3)):
        mat(x,y,V,u,MB,t); v=lerp(s,3,q); label(x-68,y+u+18,f'{v:.0f} ×',t,INK,54,w=140); box(x-20,650,46*v*ez(t+.3),66,mix(P['orange'][1],P[MB][1],q),None,0,8)
        for j in (0,1): neu(x+j*u+48,y-42,j+1,t+.2,24)
        glow(x-10,y-10,2*u+12,2*u+12,kp+(.4 if x==xo else 0),'yellow',1)
    label(xa+u+u-4+46,y+u+18,'+',.4,INK,54); label(110,633,'strength',.6,'orange' if q<.5 else MB,42,'l'); glow(xa-30,640,640,86,eq+.2,MB,2)
    label(895,y+u+18,'=',pt,INK,60); mat(xr,y,((6,0),(0,6)),u,MB,pt+.2,.15)
    for j in (0,1): neu(xr+j*u+48,y-42,j+1,pt+.4,24); glow(xr+j*u-7,y-72,u+6,2*u+76,(n1,n2)[j]+.2,'yellow',2,1.2)
    arrows2(1340,830,60,((6,0),(0,6)),n1-.4,MB)
    with al(ez(ra)): line([(1390,830),(1390,780),(1340,780)],TX['yellow'],7)
    label(500,800,'orthogonal',og,'yellow',64,w=700); glow(1325,770,80,75,ra+.3,'yellow',2); label(500,872,'orthogonalization',oz,MB,46,w=700); glow(xo-30,640,190,86,wk+.2,MB,3)
    note('The same small example. The strengths are set by hand here, to show the idea.')
def s09(b):
    n,r,sc,no=cue(0,'Newton-Schulz'),cue(0,'rounds of'),cue(1,'is scaled'),cue(1,'no direction'); y=480; q=ez(sc,1.2); V=[lerp(v*1.32,x,q) for v,x in zip(SV0,ns(0))]
    bars10(V,P['orange'][1],h=400,a=[ez(.1+i*.08) for i in range(10)])
    bx(90,205,620,110,'Newton-Schulz','yellow',54,None,n)
    for i,(s,x) in enumerate((('multiply',800),('add',1130))): bx(x,205,290,110,s,MB,46,None,r+.2+i*.6)
    path([(1275,325),(1275,350),(945,350),(945,325)],r+1.4,TX[MB],6); label(1640,275,'again and again',r+1.6,MB,44,w=400)
    line([(90,y),(1830,y)],TX['yellow'],5,ez(b[1]+.2),False,[14,12]); label(1830,y-18,'one',b[1]+.4,'yellow',46,'r'); glow(100,y+6,1720,400,no+.3,MB,1,1.8)
    pulse([(100,890),(1820,890)],1.6,4.4,TX['orange'],15); pulse([(100,330),(700,330)],n+.8,n+2.4,TX['yellow'],14)
    if G_()<sc: label(560,430,'too strong',b[1]+.3,'orange',42)
    pulse([(110,y),(1810,y)],no+.4,no+2.4,TX['yellow'],15); note('Example values.')
def s10(b):
    a,f,ag,sd,ev,o,h,on,z=.1,cue(0,'flipped on'),cue(0,'times the matrix again'),b[1],cue(1,'But every'),cue(1,'A strength of'),cue(1,'A half'),cue(2,'Doing this'),cue(2,'So this product')
    for x,nx,ny,t in ((150,7,4,a),(610,4,7,f),(950,7,4,ag)):
        with al(ez(t)): tiles(x,325-ny*20,nx,ny,36,MB,1.7)
    pulse([(150,425),(460,425)],1.6,3,TX[MB],14); label(530,340,'×',f,INK,64); label(860,340,'×',ag,INK,64); label(1345,340,'=',ag+.6,INK,64)
    with al(ez(ag+.8)): tiles(1410,245,7,4,36,MB,2.4)
    label(1550,485,'same directions',sd+.3,MB,42)
    for k,(x,s,t) in enumerate(((430,1,o),(1290,.5,h))):
        line([(x-300,835),(x+330,835)],LINE,4,ez(ev))
        for j,(p,c,tt) in enumerate(((1,'orange',ev+k*.3),(3,MB,t+.5),(5,MB,on+.6+k*.6))): H=270*s**p; box(x-270+j*200,835-H*ez(tt,.7),150,H*ez(tt,.7),P[c][1],None,0,8); label(x-195+j*200,882,('before','product','once more')[j],tt,c,34,w=196); label(x-195+j*200,835-H-16,(('1','1','1'),('½','⅛','1/32'))[k][j],tt+.4,INK,42)
    glow(1205,755,390,96,z,'yellow',2); note('The strengths of two example directions.')
def s11(b):
    p1,p2,p3,w,w2,s,s2,s3=cue(0,'The first'),cue(0,'The second product'),cue(0,'and the third'),cue(1,'For a weak'),cue(1,'So after'),cue(2,'For a strong'),cue(2,'they nearly'),cue(2,'So it ends')
    for i,(tx,c,t) in enumerate((('3.4 × matrix','orange',p1),('− 4.8 × product','err',p2),('+ 2 × once more','orange',p3))): bx(110+i*590,200,520,96,tx,c,44,None,t if i else .1)
    if G_()<b[1]-.05:
        for i,(nm,t) in enumerate((('the matrix',.4),('the product',p2+.2),('the product, once more',p3+.2))):
            with al(ez(t)): tiles(210+i*590,430,7,4,42,MB,(1.7,2.4,2.75)[i])
            label(370+i*590,680,nm,t,MB,42,w=520)
        glow(195,415,350,212,p1+.6,'orange',2); glow(785,415,350,212,p2+1,'err',1); glow(1375,415,350,212,p3+.8,'orange',1)
    k=88; y0=690
    for q,(x,v,nm,t0) in enumerate(((110,.2,'a weak direction',w),(1010,1,'a strong direction',s))):
        a,b_,c_=3.4445*v,-4.775*v**3,2.0315*v**5; C=(0,a,a+b_,a+b_+c_)
        with al(ez(b[1+q]-.1)): line([(x,y0),(x+780,y0)],LINE,4); text(x+390 if q==0 else x+520,365,nm,46,TX['gray'],1,an='c')
        T=(t0,t0+.8,t0+1.5 if q==0 else t0+1.8,t0+2.1 if q==0 else t0+2.8,(w2+.3,s3+.2)[q])
        for j,(lo,hi,cc) in enumerate(((0,v,'gray'),(C[0],C[1],'orange'),(C[1],C[2],'err'),(C[2],C[3],'orange'),(0,C[3],MB))):
            e=ez(T[j],.6); h1=lo+(hi-lo)*e; top,bot=max(lo,h1),min(lo,h1)
            if e>0: box(x+20+j*152,y0-k*top,122,max(3,k*(top-bot)),P[cc][1],None,0,6)
            label(x+81+j*152,865,('before','part 1','part 2','part 3','after')[j],T[j],cc,36,w=150)
        line([(x,y0-k),(x+780,y0-k)],TX['yellow'],4,ez(b[1+q]),False,[12,10]); label(x+800,y0-k+14,'1',b[1+q]+.2,'yellow',38,'l')
    pulse([(110,315),(630,315)],p1+1.4,p1+3,TX['orange'],14); glow(728,y0-90,142,100,w2+1,MB,2); glow(1628,y0-90,142,100,s3+.9,MB,2); glow(1172,350,460,480,s2+.2,'yellow',1,1.6); sr=cue(2,'After a single'); glow(728,y0-90,142,100,sr+.6,MB,2); glow(1628,y0-90,142,100,sr+.9,MB,2)
    pulse([(110,315),(1810,315)],p3+1,b[1],TX['yellow'],14); note('Two example directions, 0.2 and 1, put through Equation 2 with the paper’s numbers.')
def s12(b):
    t0=cue(0,'With each'); T=[t0+i*1.35 for i in range(6)]; k=max([i for i in range(6) if G_()>=T[i]],default=0); q=ez(T[k]+.05,.9) if k else 1; kit.G.log.append(k)
    V=[lerp(x,y,q) for x,y in zip(ns(max(0,k-1)),ns(k))]; bars10(V,P['orange'][1] if k==0 else mix(P['orange'][1],P[MB][1],min(1,(k-1+q)/3)),h=400,a=[ez(.1+i*.06) for i in range(10)]); y=480
    line([(90,y),(1830,y)],TX['yellow'],4,ez(.4),False,[14,12]); label(330,275,'rounds',.8,INK,48)
    for i in range(1,6): bx(470+(i-1)*200,215,180,100,str(i),MB if k>=i else 'gray',50,None,.6+i*.1)
    e=cue(1,'all of them'); mo=cue(1,"That's more"); glow(80,390,1760,505,e,MB,2); label(1655,262,'ten rounds:',cue(1,'The authors also')+.6,INK,40,w=400); label(1655,312,'not a better model',mo+1,INK,36,w=380); pulse([(470,340),(1390,340)],mo+1.4,mo+3.4,TX['yellow'],14)
    note('Example values, put through Equation 2.')
def s13(b):
    g,m,n,st,z,ad=cue(0,'The gradient'),cue(0,'is added'),cue(0,'Newton-Schulz evens'),cue(0,'Then the matrix'),cue(1,'This is Muon'),cue(1,'What this paper'); y=330
    label(960,215,'one matrix of the MLP',.1,'purple',42,w=700); glow(1455,y,375,330,b[1]-1.4,'purple',1)
    for i,(x,nm,c,t) in enumerate(((90,'gradient','orange',min(g,.3)),(545,'momentum','orange',m),(1000,'Newton-Schulz',MB,n),(1455,'step','purple',st))):
        with al(ez(t-.1)): box(x,y,375,330,NEU,P[c][1],4,16)
        label(x+187,y-28,nm,t,c,46,w=420)
        if i: arrow((x-72,y+165),(x-10,y+165),t-.2,MUT,8)
    with al(ez(.4)): tiles(140,y+75,8,5,30,'orange',2.1)
    with al(ez(m)): tiles(595,y+75,8,5,30,'orange',3.4)
    pulse([(90,y+350),(465,y+350)],1.6,3.2,TX['orange'],14); q=ez(n+.8,1.6)
    with al(ez(n)):
        for i in range(8): v=lerp(SV0[i],ns(5)[i],q); box(1030+i*41,y+290-215*v,32,215*v,mix(P['orange'][1],P[MB][1],q),None,0,4)
    sh=8*math.sin((G_()-st-.8)*5)*(1-ez(st+2,.6)) if G_()>st+.8 else 0
    with al(ez(st)): tiles(1505+sh,y+75,8,5,30,'purple',1.2)
    pulse([(280,y+350),(1640,y+350)],b[1]-2.2,b[1]-.3,TX[MB],16)
    pulse([(90,y+350),(1830,y+350)],z+1.8,z+4.2,TX[MB],16); so=cue(1,'so that it also'); glow(730,790,460,120,so,'orange',1,1); glow(1210,790,540,120,so+.8,'orange',1,1); pulse([(90,y+350),(1830,y+350)],ad+.2-1.5,ad+.2,TX[MB],16); label(960,745,'Muon, made for small models',z+.8,MB,46,w=1000); label(400,865,'new in this paper:',ad,'orange',50,w=600)
    bx(740,800,440,100,'weight decay','orange',44,None,ad+1); bx(1220,800,520,100,'a step that fits','orange',44,None,ad+1.8)
def s14(b):
    x0,x1,y0,y1=190,1240,820,270; X=[6,12,18,24,30,36,42,48,54,60,66]; A=[2.57,2.473,2.427,2.386,2.359,2.336,2.303,2.297,2.283,2.275,2.262]; R=[2.545,2.436,2.402,2.36,2.334,2.318,2.292,2.273,2.268,2.264,2.257]; B=[2.55,2.452,2.42,2.375,2.355,2.327,2.303,2.281,2.262,2.254,2.24]
    fx=lambda v: lerp(x0,x1,v/68); fy=lambda v: lerp(y0,y1,(v-2.2)/.38)
    label(190,240,'mistakes on new text: lower is better',.1,INK,40,'l'); line([(x0,y1),(x0,y0),(x1,y0)],LINE,4,ez(.1)); label(720,875,'training time',.4,'gray',38)
    l=cue(0,'But later'); t=cue(0,'At first'); n=cue(2,'With weight')
    if G_()>l: 
        with al(ez(l)*(1-ez(b[1]-.5))): dot(fx(60),fy(2.268),44,mix(BG,P['yellow'][1],.35))
    for V,c,tt,nm,dy in((A,AD,.7,'AdamW',-24),(R,'err',t+.3,'Muon',20),(B,MB,n,'Muon + weight decay',64)):
        Q=[(fx(a),fy(v)) for a,v in zip(X,V)]; curve(Q,TX[c],tt,2.6 if c!=MB else 2,7); label(x1+4,Q[-1][1]+dy,nm,tt+1,c,40,'l')
    g,w=cue(0,'Some weights'),cue(1,'With every'); s=1
    for i in range(3): s*=lerp(1,1.24,ez(g+.3+i*.8,.6))
    for i in range(5): s*=lerp(1,.86,ez(w+.2+i*.7,.5))
    with al(ez(g)): box(1560-65*s,385-65*s,130*s,130*s,P['orange'][0],P['orange'][1],5,12); 
    label(1560,570,'a weight' if G_()<w else 'shrinks a tiny bit',g if G_()<w else w,'orange',42,w=520); label(1560,630,'weight decay',cue(1,'weight decay'),'orange',46,w=520)
    glow(fx(50),fy(2.32),fx(66.5)-fx(50),170,n+2.2,MB,2)
    note('Redrawn by eye from Figure 2, with fewer points. A model with 800 million weights.')
def s14b(b):
    fw,bf,h,sm,e,ap,ra,wd=cue(0,'only a few'),cue(0,'a format'),cue(1,'Near one half'),cue(1,'So a small'),cue(1,'Near eight'),cue(1,'they lie far'),cue(1,'There, the same'),cue(2,'Weight decay'); K=1100/.125; x0=560
    for r,(v,nm,gap,y,t) in enumerate(((.5,'weight ½',1/256,400,.1),(8,'weight 8',1/16,660,.4))):
        label(480,y+16,nm,t,'purple',50,'r'); line([(x0-20,y),(x0+1140,y)],LINE,5,ez(t+.2))
        for i in range(int(.125/gap+.01)+1):
            with al(ez((h,e)[r]+.2+i*(.03 if r==0 else .3))): line([(x0+i*gap*K,y-34),(x0+i*gap*K,y+34)],TX['blue'],4)
        q=ez((sm,ra)[r]+.3,.8); bk=ez(ra+1.5,.6) if r else 0; dot(x0+.02*K*q*(1-bk),y,19*ez(t+.3),P['purple'][1])
        if r==0: label(x0+.02*K,y-62,'moved',sm+1,MB,44)
        else: label(x0+.02*K+20,y-62,'step lost',ra+1.8,'err',44,'l')
    label(960,250,'stored with a few digits: bf16',fw,'blue',48,w=1000); glow(x0-30,345,1170,110,h+1.4,'blue',1); glow(x0-30,605,1170,110,ap+.6,'blue',1)
    pulse([(560,400),(1680,400)],1.8,3.6,TX['purple'],14); pulse([(560,660),(1680,660)],3.2,5,TX['purple'],14); pulse([(560,275),(1360,275)],bf+.3,bf+2,TX['blue'],14)
    label(960,840,'weight decay: weights stay small',wd+.3,'orange',52,w=1200); glow(150,290,1570,198,wd+1.2,'orange',2)
    note('Real gaps of the format. The step is 0.02, an example.')
def s15b(b):
    hd,ky,sh,fa,un=cue(0,'In some models'),cue(0,'for the keys'),cue(1,'The shorter'),cue(1,'the farther'),cue(1,'the training becomes')
    for i,(y,nx,ny,nm,L,t) in enumerate(((235,16,4,'MLP: first matrix',.25,.1),(475,4,4,'attention: queries',.5,.4),(715,2,2,'keys of one head',2**-.5,hd))):
        with al(ez(t)): tiles(110,y,nx,ny,34,'purple',1.7)
        if i: label(110+nx*38+40,y+ny*19+12,nm,t+.2,'purple',44,'l')
        else: label(110+8*38,y+4*38+40,nm,t+.2,'purple',44)
        box(900,y+ny*19-35,1000*L*ez(t+.7,.8),70,P['err' if i==2 and G_()>un else 'gray'][1],None,0,8)
    label(900,222,'step for each number',.6,INK,42,'l'); glow(100,705,90,90,ky,'purple',2)
    pulse([(110,407),(714,407)],sh,sh+1.4,TX['purple'],14); glow(890,710,727,86,fa+.4,'err',2); label(900,850,'training gets unstable',un,'err',46,'l')
    note('Steps before the learning rate, for matrices whose longest side is 16, 4 and 2.')
def shapes(q,ts,tl):
    "the square matrix, the long one, and how far one number moves"
    for i,(x,nx,nm,h0,t) in enumerate(((120,4,'attention: queries',.9,ts),(860,16,'MLP: first matrix',.45,tl))):
        gridp(x,275,nx,4,48,t-.6,'purple',5); label(x,240,nm,t,'purple',44,'l')
        box(x,610,lerp(620*h0,620*.9,q)*ez(t+.4,.7),70,mix(P['err'][1],P[MB][1],q),None,0,8); label(x,588,'step for each number',t+.3,INK,40,'l')
def s15(b):
    q0,l,m,h_=cue(1,'In attention'),cue(1,"the MLP's"),cue(1,'because it has'),cue(1,'So each'); shapes(0,.7,1.3)
    glow(110,265,222,222,cue(0,'it depends')+.2,'purple',1); glow(850,265,860,222,cue(0,'it depends')+.8,'purple',1)
    glow(110,265,222,222,q0+.6,'purple',2); glow(850,265,860,222,l+.6,'purple',2); label(1710,540,'4 × as long',l+1.2,'purple',42,'r'); pulse([(860,500),(1700,500)],m,m+1.8,TX['purple'],15)
    label(1170,662,'half as far',h_+.4,'err',46,'l'); glow(850,598,300,94,h_+.5,'err',2); note('Steps before the learning rate. The square matrix has 4 rows here, the long one 16 columns.')
def s15c(b):
    f,r,s4,l4,m=cue(0,'a factor'),cue(0,'by the square root'),cue(1,'The square matrix'),cue(1,'The long one'),cue(2,'Now the'); q=ez(m,1.1); shapes(q,-1,-1)
    bx(410,755,1100,100,'step  ×  √ longest side','orange',52,None,f+.4); glow(400,745,1120,120,r+.2,'orange',2)
    label(500,420,'√4 = 2',s4+1.6,'orange',52); glow(110,265,222,222,s4+.2,'purple',2); label(1700,560,'√16 = 4',l4+1.8,'orange',52,'r'); glow(850,265,860,222,l4+.2,'purple',2)
    glow(110,598,570,94,m+1.2,MB,2); glow(850,598,570,94,m+1.5,MB,2); note('Steps before the learning rate.')
def s16(b):
    y=480; mu,e,o,n,f,sh=cue(0,'Muon takes'),cue(0,'the embedding'),cue(0,'the output'),cue(0,'and the norms'),cue(1,'one more factor'),cue(1,'Then both')
    c=MB if G_()>mu else 'purple'; model_(y,-9,('gray',c)); matrices(y,-9,c); out_(y,-9); label(1750,y+14,'milk',.2,'word',50)
    pulse([(600,y+190),(1390,y+190)],mu+2,mu+4.2,TX[MB],15); pulse([(330,y-185),(535,y-185)],e+1,e+2.2,TX[AD],15); pulse([(1450,y-185),(1640,y-185)],o+.6,o+1.6,TX[AD],15)
    for (x,w,t) in ((330,205,e),(1450,190,o),(625,36,n+.2),(1010,36,n+.5)):
        if w==36: glow(x-6,y-171,48,342,n+1.2,AD,1)
        with al(ez(t)): box(x,y-165,w,330,P[AD][0],P[AD][1],5,14 if w>50 else 8)
        if w==205: label(432,y+14,'embedding',t,INK,34)
        if w==190: label(1545,y-4,'output',t,INK,36); label(1545,y+40,'layer',t,INK,36)
    label(432,y+225,'AdamW',e+.3,AD,44); label(1545,y+225,'AdamW',o+.3,AD,44)
    for x in (677,1062): glow(x-8,y-173,316,346,mu+.4,MB,1)
    label(840,802,'Muon’s step',f+.4,MB,40,'r',500); label(840,882,'AdamW’s step',f+1,AD,40,'r',500); q=ez(f+1.6,.9)
    box(870,765,lerp(620,300,q)*ez(f+.4),52,P[MB][1],None,0,8); box(870,845,300*ez(f+1),52,P[AD][1],None,0,8); label(1230,842,'same settings',sh+.6,'yellow',48,'l'); pulse([(1230,866),(1540,866)],sh+2.4,sh+4.2,TX['yellow'],14); glow(860,755,322,152,sh+.4,'yellow',2)
    note('The bars are a drawing. The factor is 0.2.')
CODE_=[('for _ in range(steps):',0),('    A = X @ X.T',0),('    B = b * A + c * A @ A',0),('    X = a * X + B @ X',0),('',0),('ratio = 0.2 * math.sqrt(max(A, B))',1),('adjusted_lr = lr * ratio',1),('',0),('p.data.mul_(1 - lr * wd)',2),('p.data.add_(u, alpha=-adjusted_lr)',3)]
def s17(b):
    T_=[cue(0,'the loop')-.9,cue(1,'Next comes'),cue(1,'At the end'),cue(1,'the matrix takes')]; now=max([i for i,t in enumerate(T_) if G_()>=t],default=0); done=G_()>cue(1,'the matrix takes')+1.6
    with al(ez(.1)): box(90,205,960,690,CODE,GRB,2,14)
    j=-1
    for i,(s,k) in enumerate(CODE_):
        if not s: continue
        n=[z for z,(u,kk) in enumerate(CODE_) if kk==k and u].index(i); 
        with al(ez(T_[k]+.1+n*.5)*(1 if k==now or done else .6)): text(130,275+i*64,s,36,'#F3EFF6',False,True)
        if k==now and not done:
            with al(ez(T_[k])): box(100,275+i*64-38,10,52,TX['yellow'],None,0,3)
    q=T_[0]+1; V=[lerp(x,y,ez(q+.8,2.6)) for x,y in zip(SV0,ns(5))]
    with al(ez(q)):
        for i,v in enumerate(V): box(1130+i*46,430-190*v,36,190*v,P[MB][1],None,0,4)
    label(1620,370,'even out',q+.3,MB,42,'l',230)
    lo=T_[0]+3.6; pulse([(1130,448),(1580,448)],lo,lo+1.8,TX[MB],14); pulse([(1130,448),(1580,448)],lo+2.4,lo+4.2,TX[MB],14)
    r=T_[1]+.8; 
    with al(ez(r)): gridp(1130,500,9,3,44,-1,'in',5); line([(1130,665),(1570,665)],TX['orange'],7,1,True)
    label(1620,590,'fit the shape',r+.4,'orange',42,'l',230)
    d=T_[2]+.5; z=lerp(130,96,ez(d+.6,1.2))
    with al(ez(d)): box(1195-z/2,790-z/2,z,z,P['orange'][0],P['orange'][1],4,10)
    label(1310,804,'shrink',d+.3,'orange',42,'l'); arrow((1490,790),(1590,790),T_[3]+.4,TX['green'],8); label(1620,804,'step',T_[3]+.6,'green',42,'l')
    note('From the authors’ example code on GitHub, shortened. A and B in the middle part are the two sides of the matrix.')
def s18(b):
    c,e,k_,ow=cue(1,'So each'),cue(1,'and runs'),cue(2,'Then it'),cue(1,'But Muon'); q=ez(e,1); z=ez(b[3]-.4,.5)
    for k in range(4):
        x=90+k*443
        with al(ez(.1+k*.1)): box(x,206,412,430,NEU,P['purple'][1],3,14); text(x+206,258,f'card {k+1}',42,TX['purple'],1,an='c')
        for r in range(4):
            own=r==k; y=285+r*84
            with al(ez(.3+k*.1)): box(x+40,y,332,70,None,LINE,3,8,[10,8])
            a=ez(.6+k*.25) if own else ez(c+.6+r*.4)*(1-ez(k_+1.2))
            with al(a): box(x+40,y,332,70,mix(P['orange'][0],P[MB][0],q),mix(P['orange'][1],P[MB][1],q),4,8); own and text(x+206,y+48,f'slice {r+1}',38,INK,1,an='c')
        if G_()<c:
            y=285+k*84; glow(x+34,y-6,344,82,cue(0,"that's enough")+.3+k*.35,AD,1)
    zz=cue(0,'each card looks')
    for k in range(4): glow(90+k*443,206,412,430,zz+k*.7,'purple',1,1.2)
    pulse([(90,665),(1830,665)],2.2,zz-.1,TX['purple'],15); glow(80,196,1760,450,ow+.6,'err',2)
    label(960,720,'enough for AdamW',cue(0,"that's enough")+.2,AD,46) if G_()<ow else label(960,720,'a direction runs through all slices',ow+.2,MB,46) if G_()<c else label(960,720,'1. collect all slices',c+.2,'orange',46) if G_()<e else label(960,720,'2. Newton-Schulz on the whole matrix',e+.1,MB,46) if G_()<k_ else label(960,720,'3. keep only its own slice',k_+.2,'purple',46) if G_()<b[3]-.1 else None
    if G_()>b[3]-.1:
        m=cue(3,'Muon keeps'); label(500,740,'extra time: very little',b[3]+.3,INK,44,w=780) 
        label(1220,740,'running sums for each weight',m-.6,INK,40,w=700)
        for y,n,v,t,cc in ((770,'Muon',1,m,MB),(840,'AdamW',2,cue(3,'and AdamW'),AD)):
            label(1200,y+46,n,t,cc,42,'r')
            for j in range(v):
                with al(ez(t+.3+j*.3)): box(1230+j*76,y,62,58,P[cc][1],None,0,8)
        glow(850,685,750,225,cue(3,'and AdamW')+1,'yellow',1)
    note('The optimizer usually takes only 1 to 3% of the time of one training step.')
def s19(b):
    n=('399 M','545 M','822 M','1.1 B','1.5 B'); f=cue(0,'five sizes'); a,m=cue(0,'with AdamW'),cue(0,'with Muon')
    for i in range(5):
        r=62+i*10; x=330+i*315
        with al(ez(.1+i*.3)): box(x-r,380-r,2*r,2*r,P['gray'][0],P['gray'][1],4,12)
        label(x,394,n[i],f+.2+i*.3,INK,36,w=2*r-24)
        with al(ez(a+i*.12)): dot(x-34,520,20,P[AD][1])
        with al(ez(m+i*.12)): dot(x+34,520,20,P[MB][1])
    h=cue(0,'how much'); label(960,620,'computing needed to get equally good',h,INK,46)
    for y,s,v,t,c,x_ in ((655,'AdamW',100,h+1.2,AD,'100%'),(775,'Muon',52,cue(1,'Muon needed'),MB,'about 52%')):
        label(360,y+68,s,t,c,48,'r'); box(400,y,1080*v/100*ez(t+.1,1),100,P[c][1],None,0,8); label(400+1080*v/100+24,y+68,x_,t+.8,c,50,'l')
    glow(390,765,582,120,cue(1,'about half')-.3,MB,1)
    note('Model sizes in weights: M = million, B = billion.')
D9=[('knowledge (MMLU)',60.2,60.4),('code (HumanEval)',29.3,37.2),('math (MATH)',16.1,19.8),('reasoning (BBH)',45.3,43.2)]
def s20(b):
    if G_()<b[1]-.05:
        f=cue(0,'For a fair')
        with al(ez(.4)): box(980,215,850,680,None,LINE,3,16,[16,12])
        for i,(nm,c,t) in enumerate((('Moonlight, with Muon',MB,.2),('the same, with AdamW',AD,f+.4))):
            with al(ez(t)): box(90+i*890,215,850,680,NEU,P[c][1],4,16); text(515+i*890,290,nm,50,TX[c],1,an='c')
        awake(64,16,135,340,760,240,.6,cue(0,'each word'),8,'yellow',4,1.5)
        mx=cue(0,'a mixture'); glow(120,325,790,270,mx,'yellow',1); pulse([(135,615),(895,615)],mx+1.2,mx+3.2,TX['yellow'],14)
        label(515,650,'many experts, a few at work',cue(0,'each word')+.4,'yellow',44,w=800); label(515,770,'16 billion weights',cue(0,'called Moon'),INK,44)
        if f+.4<G_(): awake(64,16,1025,340,760,240,f+.6,f+1.6,8,'yellow',3,1.5)
        label(1405,650,'only the optimizer differs',f+2,AD,44)
    else:
        T_=[cue(1,'did better'),cue(1,'in code'),cue(1,'math.'),cue(2,'a little worse')-.6]
        for k,(s,c) in enumerate((('AdamW',AD),('Muon',MB))):
            with al(ez(b[1]+k*.3)): box(1500,235+k*62,40,40,P[c][1],None,0,6)
            label(1560,270+k*62,s,b[1]+k*.3,c,42,'l')
        for i,(n,a,m) in enumerate(D9):
            y=225+i*168; t=T_[i]; label(480,y+82,n,b[1]+i*.2,'err' if i==3 and G_()>T_[3] else INK,42,'r',400)
            for j,(v,c) in enumerate(((a,AD),(m,MB))): box(510,y+6+j*66,800*v/62*ez(t+.2+j*.3,.7),60,P[c][1],None,0,6); label(510+800*v/62+14,y+50+j*66,f'{v:.1f}',t+.6+j*.3,c,40,'l')
        glow(60,215+3*168,1420,152,T_[3]+.9,'err',1)
    note('Test scores after 1.2 trillion tokens (words or parts of words). Four of the eleven tests in the table.' if G_()>b[1]-.05 else 'Not counting the embedding, the paper lists 15.29 billion weights.')
def s21(b):
    D=[('knowledge (MMLU)',58.3,70.0),('code (HumanEval)',29.9,48.1),('math (GSM8K)',41.1,77.4),('Chinese (C-Eval)',60.3,77.2)]; e,m=cue(0,'with an earlier'),cue(0,'Moonlight did')
    for k,(s,c,t) in enumerate((('earlier model, AdamW','gray',e),('Moonlight, Muon',MB,.3))):
        with al(ez(t)): box(520+k*620,215,40,40,P[c][1],None,0,6)
        label(580+k*620,250,s,t,c,42,'l')
    for i,(n,a,v2) in enumerate(D):
        y=300+i*148; label(480,y+76,n,.4+i*.3,INK,42,'r',400)
        for j,(v,c,t) in enumerate(((a,'gray',e+.6+i*.7),(v2,MB,m+i*.6))): box(520,y+6+j*62,1050*v/80*ez(t,.8),56,P[c][1],None,0,6); label(520+1050*v/80+16,y+48+j*62,f'{v:.1f}',t+.5,c,40,'l')
    note('The earlier model: DeepSeek-V2-Lite. Both have about 16 billion weights and read 5.7 trillion tokens. Four of the eleven tests in the table.')
def s22(b):
    n=int(ez(cue(0,'In almost'),2.4)*100); m=cue(0,'the directions were'); f=cue(0,'So the weak')
    with al(ez(.1)):
        for i in range(100): box(150+(i%20)*82,215+(i//20)*56,72,46,(P[MB][1] if i<91 else P[AD][1]) if i<n else '#2B303A',None,0,6)
    if G_()<cue(0,'In almost'): label(960,560,'each square: one matrix of the model',.4,INK,44)
    else: label(960,560,'more even with Muon: over 90%',cue(0,'In almost')+1,MB,48)
    if G_()<b[1]-.05:
        for k,(x,s,c,V) in enumerate(((180,'AdamW',AD,[.95,.7,.5,.36,.27,.2,.16,.13,.11,.1]),(1010,'Muon',MB,[.95,.82,.72,.65,.59,.54,.5,.46,.43,.4]))):
            for i,v in enumerate(V): h=240*v*ez(m+.3+k*.8+i*.06,.6); box(x+i*50,890-h,40,h,P[c][1],None,0,4)
            label(x+530,860,s,m+.2+k*.8,c,44,'l')
        glow(1010+140,755,365,145,f,MB,2)
    else:
        label(300,790,'a word',b[1]+.1,'yellow',44); arrow((390,776),(560,776),b[1]+.3); d=b[1]+.3
        bx(580,700,340,150,'router','pink',50,None,d); awake(24,8,1080,680,560,200,b[1]+.6,cue(1,'the part that')+.8,3,'yellow',2,1.4); arrow((935,776),(1090,776),d+.4)
        label(750,640,'largest difference here',cue(1,'was largest'),'pink',42); glow(570,690,360,170,cue(1,'the part that')+1,'pink',1)
    note('A drawing of “over 90%”, not the paper’s own chart. The bars are an illustration.')
def s23(b):
    if G_()<b[1]-.05:
        q=cue(0,'finished public'); pulse([(500,275),(1420,275)],q,q+2,TX['yellow'],14); pulse([(520,340),(1520,340)],2.2,4,TX['yellow'],14)
        a,m=cue(0,'trained it a'),cue(0,'There, Muon')
        with al(ez(.3)*(1-ez(a-.1,.3))): tiles(620,400,12,6,52,'purple',1.9,6)
        label(960,250,'a finished model, trained a little more',.4,INK,46)
        for i,(n,u,v) in enumerate((('knowledge (MMLU)',71.4,70.8),('code (HumanEval)',79.3,77.4),('math (GSM8K)',89.8,85.8))):
            y=300+i*170; label(480,y+82,n,a+.2+i*.3,INK,42,'r',400)
            for j,(w,c,t) in enumerate(((u,AD,m-.6+i*.5),(v,MB,m+.3+i*.7))): box(520,y+j*68,1000*w/100*ez(t,.8),60,P[c][1],None,0,6); label(520+1000*w/100+16,y+44+j*68,f'{w}',t+.5,c,40,'l')
        for k,(s,c,t) in enumerate((('Adam',AD,m-.6),('Muon',MB,m))): label(1660,460+k*70,s,t,c,46,'l')
        label(960,870,'use it from the start',cue(0,'So they advise'),'yellow',50); glow(630,810,660,86,cue(0,'from the start')+.4,'yellow',2)
    else:
        o=cue(1,'The embedding'); gridp(200,290,12,7,50,b[1]+.1,'in'); label(530,770,'matrices of the layers',b[1]+.3,INK,46); label(530,850,'Muon',b[1]+.8,MB,60)
        for i in range(3): gridp(1130,330+i*130,10,1,50,o+i*.25,'green')
        label(1408,770,'embedding, output, norms',o+.3,INK,46); label(1408,850,'AdamW',cue(1,'still need'),AD,60); glow(180,270,710,440,b[1]+1.4,MB,1); glow(1110,300,600,370,cue(1,'still need')+.6,AD,1)
    if G_()>b[1]: glow(180,270,1530,440,cue(1,'The authors leave')+.2,'yellow',1)
    note('Qwen2.5 with 7 billion weights, trained further on example answers.' if G_()<b[1]-.05 else 'The embedding is the first part of the model, the output layer the last one.')
def s24(b):
    f=cue(1,'This paper'); h=cue(1,'It needs'); wi=cue(1,'With weight'); glow(1070,250,720,150,wi+.2,'orange',1,1.2); glow(1070,420,720,150,wi+1.3,'orange',1,1.2); pulse([(130,585),(894,585)],wi+2.6,h-.2,TX[MB],15); m=cue(0,'and makes'); q=ez(m,1.4)
    for i,v in enumerate(SV0): z=lerp(v,.86+.1*math.sin(i*1.9),q); box(130+i*78,560-300*z*ez(.1+i*.05),62,300*z*ez(.1+i*.05),mix(P['orange'][1],P[MB][1],q),None,0,6)
    label(520,630,'the weak directions get learned, too',cue(0,'So the weak'),MB,42,w=860)
    pulse([(130,585),(894,585)],m+1.6,m+4,TX[MB],15); pulse([(130,585),(894,585)],cue(0,'So the weak')+.6,cue(0,'So the weak')+2.6,TX[MB],15)
    bx(1080,260,700,130,'weight decay','orange',46,None,f+.1); bx(1080,430,700,130,'a step that fits','orange',46,None,f+.8)
    for y,s,v,c,t in ((700,'AdamW',100,AD,h),(790,'Muon',52,MB,h+.7)): label(330,y+52,s,t,c,44,'r'); box(360,y,1200*v/100*ez(t,.8),72,P[c][1],None,0,8)
    label(1010,842,'about half the computing',h+1.5,MB,44,'l')
MOVE={}
moves(globals(),MOVE)
