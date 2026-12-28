import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('blue','#17304F','#3F86C9','#93C6F5'); color('red','#431D20','#D9484C','#F79A9A'); color('purple','#33284F','#8A6BD1','#C8B5F5'); color('orange','#45300F','#DB8B2E','#F7BE7A'); color('green','#1C3A20','#4E9A4B','#97DB93')   # Figure 4: blue state space models, red attention, purple both. Figure 5: orange chunks, green write, yellow link, blue read
CH=['1 Introduction','3 Running memory','4 Attention','5 The same thing','6 New method','7 The layer','8 Many cards','9 Results','11 Conclusion']
kit.SEC={0:'#DDE1E8',1:TX['blue'],2:TX['red'],3:TX['purple'],4:TX['orange'],5:TX['green'],6:TX['yellow'],7:TX['blue'],8:TX['purple']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Two camps'),'s02':(1,'Section 3','Step by step'),'s03':(1,'Section 3','The same as a table'),'s04':(2,'Section 4','Attention is a table too'),'s05':(3,'Section 5.3','The parts match'),'s06':(3,'Section 5.3','Where the camps overlap'),'s07':(4,'Section 6','Two ways to compute it'),'s08':(4,'Section 6','The new method: chunks'),'s09':(4,'Section 6','The method in code'),'s10':(7,'Section 9.3','How fast it is'),'s11':(7,'Section 9.1','A larger memory'),'s12':(5,'Section 7.1','The layer, before and after'),'s13':(6,'Section 8.1','Fewer exchanges'),'s14':(7,'Section 9.2','Language'),'s15':(7,'Section 9.2.3','A little attention helps'),'s16':(7,'Limits','What is still open'),'s17':(8,'Section 11','In short')}
FIG={'s16':'From Section 9','s01':'Drawn from Figure 1','s02':'Drawn from Equation 7','s03':'Drawn from Equation 6','s04':'Drawn from Figure 3','s05':'Drawn from Figure 4','s06':'Drawn from Figure 4','s08':'Drawn from Figure 5','s09':'Paper: Listing 1','s10':'Paper: Figure 10','s11':'Paper: Figure 8','s12':'Drawn from Figure 6','s13':'Drawn from Figure 7','s14':'Paper: Tables 1 and 3','s15':'Paper: Table 2'}
G_=lambda:kit.G.T
W3=['Anna','went','home']; HALF=[['1'],['½','1'],['¼','½','1']]
def tab(x,y,s,n,t,v,c,txt=None,sz=None,every=.03):
    "n x n table. v(i,j): how bright 0..1, txt(i,j): text"
    for i in range(n):
        for j in range(n):
            with al(ez(t+(i+j)*every,.3)): box(x+j*s,y+i*s,s-6,s-6,mix('#1B2027',P[c][1],v(i,j)),'#4A5361',2,6); txt and text(x+j*s+s/2-3,y+i*s+s*.6,txt(i,j),sz or int(s*.36),INK,1,an='c')
def q_(z,a,b,c='yellow',d=1.8): pulse([a,b],z,z+d,TX[c],15)
fade=lambda i,j:0 if j>i else .5**(i-j)*.85+.05
ht=lambda i,j:HALF[i][j] if j<=i else ''
def s00(b):
    title_slide(b[0],['Transformers are SSMs:','Generalized Models and','Efficient Algorithms'],['Through Structured State Space Duality'],'Tri Dao, Albert Gu','Princeton and Carnegie Mellon  ·  May 2024',[('Paper','arxiv.org/abs/2405.21060'),('Code','github.com/state-spaces/mamba')])
    bx(1360,250,400,110,'attention','red',46,None,-9); bx(1360,560,400,110,'state space model','blue',42,None,-9); label(1560,480,'=',-9,'purple',90)
W4=['then','Anna','went','home']
def s01(b):
    t,u=cue(0,'each word looks'),cue(0,'State space')
    if G_()<b[1]-.05:
        label(490,270,'attention',.1,'red',52); label(1430,270,'running memory',u,'blue',52); X=words(100,600,W4,.3,w=180,h=95,every=.2,sz=42)
        for k in range(3,0,-1):
            for i in range(k): path([(X[k]-10*i,590),(X[k]-10*i,540-(k-i)*45),(X[i]+20+k*8,540-(k-i)*45),(X[i]+20+k*8,590)],t+(3-k)*.6+i*.15,TX['red'],5)
        for i in range(4):
            x=1010+i*215; bx(x,600,180,95,W4[i],'gray',42,None,u+.2+i*.3); arrow((x+90,590),(x+90,500),u+.4+i*.4,TX['green'],6); box(x+5,400,170,95*ez(u+.6+i*.4),P['blue'][1],None,0,10)
            if i: arrow((x-36,447),(x-2,447),u+.5+i*.4,TX['blue'],6)
        k=cue(0,'one fixed set'); pulse([(1000,385),(1840,385),(1840,510),(1000,510),(1000,385)],k,k+2.2,TX['yellow'],14)
        label(490,790,'looks back at every word',t+1.4,'red',44); label(1430,790,'every word updates it',cue(0,'updated with'),'blue',44)
    else:
        t=cue(1,'The authors'); z=cue(1,"And the two"); bx(110,420,460,190,'attention','red',54,None,-9); bx(1350,420,460,190,'state space model','blue',46,None,-9)
        with al(ez(t)): box(690,400,540,230,P['purple'][0],P['purple'][1],4,16); text(960,545,'bridge',70,TX['purple'],1,an='c')
        line([(580,515),(680,515)],TX['purple'],12,ez(t+.3,.6)); line([(1340,515),(1240,515)],TX['purple'],12,ez(t+.3,.6))
        k=cue(1,'can use'); q_(k,(580,680),(1340,680),'red'); q_(k+.5,(1340,720),(580,720),'blue'); label(960,800,'share the tricks',k,'yellow',54)
        with al(ez(z)): text(960,350,'?',90,TX['yellow'],1,an='c')
X3=(330,960,1590); MEM=('8','12','14')
def s02(b):
    n,f,a,m,h=cue(0,'give each'),cue(0,'the memory fades'),cue(0,'Then the new'),cue(1,'a mix'),cue(1,'But how much')
    for i,x in enumerate(X3):
        t=a+.1+i*1.0; bx(x-110,700,220,120,'','green',64,None,.3+i*.2); label(x,877,W3[i],.3+i*.2,'green',46); label(x,782,'8',n+i*.2,INK,68)
        arrow((x,690),(x,585),t,TX['green'],8); label(x+22,652,'+ 8',t+.1,'green',44,'l'); bx(x-125,440,250,130,MEM[i],'blue',70,None,t+.3); label(x,410,f'memory {i+1}',t+.3,'blue',42)
        if i: q=f if i==1 else a+1.7; arrow((x-505+18,505),(x-135,505),q,TX['blue'],8); label(x-315,475,('½ → 4','½ → 6')[i-1],q+.2,'yellow',44)
    label(960,290,'at each new word: half of the memory, plus the new number',a+.5,'yellow',46)
    with al(ez(m)): box(X3[2]-140,425,280,160,None,TX['yellow'],6,16)
    for i in range(3): q_(h+i*.3,(X3[i],690),(X3[2],580),'green',1.4)
    note('The numbers are an example.')
def s03(b):
    r,c,e=cue(0,'Each row'),cue(0,'Each column'),cue(0,'And each entry'); L=cue(1,'Look at'); u=[cue(1,'The first word'),cue(1,'the second'),cue(1,'and the third')]; A=cue(2,'Add it'); s=cue(2,'So a running'); z=cue(2,'And what')
    tab(370,320,150,3,.1,lambda i,j:0,'purple'); 
    if G_()>e-.1: tab(370,320,150,3,e,fade,'purple',ht,56,.2)
    for i in range(3): label(350,408+i*150,f'memory {i+1}',r+i*.25,'blue',42,'r',260); label(442+i*150,300,W3[i],c+i*.25,'green',42,w=145)
    label(592,825,'how much a word still counts',e+.8,'yellow',42)
    q_(e+1,(370,860),(820,860),'purple',L-e-1.2)
    with al(ez(L)): box(360,610,464,160,None,TX['yellow'],6,12)
    for i,(a,d) in enumerate((('¼ × 8','2'),('½ × 8','4'),('1 × 8','8'))): formula(300+i*125,[(a,'green'),'=',(d,'purple')],u[i]+.2,105,54,x=930,W=800)
    label(1330,760,'2 + 4 + 8 = 14',A,'yellow',64); label(1330,835,'the same as before',cue(2,'the same memory'),'blue',46)
    q_(s,(370,860),(1700,860),'purple'); q_(z,(370,860),(1700,860),'red',1.5); note('The same numbers as before.')
def s04(b):
    q,k,f=cue(0,'its query'),cue(0,'its key'),cue(0,'The table says'); m,h=cue(1,'the mask'),cue(1,'and hides'); kp=cue(1,'It keeps'); x_,d,z=cue(2,'softmax'),cue(2,'And they let'),cue(2,"Now look"); y=350; s=135
    tab(290,y,s,3,.1,lambda i,j:0,'red')
    if G_()>f-.1: tab(290,y,s,3,f,lambda i,j:.2+.75*abs(math.sin(i*2.1+j*1.3+.6)),'red',None,None,.15)
    for i in range(3): label(272,y+82+i*s,W3[i],q+i*.15,INK,40,'r',140); label(354+i*s,y-18,W3[i],k+i*.15,INK,40,w=130)
    q_(.6,(300,y+440),(690,y+440),'red',q-.4); q_(q+.3,(300,y+440),(690,y+440),'red',k-q); q_(k+.4,(300,y+440),(690,y+440),'red',f-k); q_(f+1.2,(300,y+500),(690,y+500),'red',m-f-1.4); label(170,y-40,'query',q,'red',46); label(490,y-75,'key',k,'red',46); label(490,y+470,'how well they fit',f+.5,'red',44)
    label(752,y+225,'×',m,INK,80); fa=ez(d+.2,1); v=lambda i,j:0 if j>i else lerp(.7,fade(i,j),fa); c='purple' if G_()>d+.5 else 'gray'
    if G_()>m-.1:
        tab(820,y,s,3,m,lambda i,j:0,'gray'); tab(820,y,s,3,kp,v,c,lambda i,j:'0' if j>i and G_()>h else '' if j>i else '1' if fa<.5 else HALF[i][j],52,.1)
    label(1020,y-40,'mask',m,'gray' if G_()<d+.5 else 'purple',46)
    label(1020,y+470,'hides later words',h+.2,'gray',44,w=420) if G_()<d else label(1020,y+470,'now it fades',d+.3,'purple',44)
    if G_()>b[2]-.1:
        with al(ez(x_)): box(1330,400,420,110,P['gray'][0],P['gray'][1],3,12); text(1540,472,'softmax',50,INK,1,an='c')
        strike(1330,400,420,110,x_+.6); bx(1330,560,420,110,'fading mask','purple',50,None,d+.8)
        with al(ez(z)): box(806,y-14,s*3+22,s*3+22,None,TX['yellow'],6,14)
    note('Attention without softmax is known as linear or kernel attention.') if G_()>x_ else None
def s05(b):
    label(490,270,'running memory',.1,'blue',50); label(1440,270,'attention',.3,'red',50)
    if G_()<b[1]-.1:
        for x,t in ((285,.5),(1235,1.1)): tab(x,330,137,3,t,fade,'purple',ht,52,.05)
        label(960,560,'=',1.8,'yellow',110); q_(2.6,(300,830),(1640,830),'purple',b[1]-3.4); return
    for i,(l,r,w,v) in enumerate((('how it is written in','key','How a word','a key'),('what is read out','query','What is read','a query'),('the input','value','The input','the value'),('the fading','mask','And the fading','the mask'))):
        y=310+i*145; bx(130,y,720,115,l,'blue',50,None,cue(1,w)); line([(865,y+57),(1135,y+57)],TX['purple'],9,ez(cue(1,v)-.3,.5),True); bx(1150,y,580,115,r,'red',54,None,cue(1,v))
    z=cue(2,"But not every"); q_(z,(490,900),(1440,900))
def s06(b):
    n,t,u=cue(0,"The two camps"),cue(0,"a large middle"),cue(0,'fades at the same'); f,d=cue(1,'both views'),cue(1,'state space duality'); w=cue(1,'two ways'); z=cue(1,'What is that')
    with al(ez(.1)): box(110,230,1050,560,P['blue'][0],P['blue'][1],5,20); text(150,300,'state space models',46,TX['blue'],1)
    with al(ez(.6)): box(720,340,1090,560,P['red'][0],P['red'][1],5,20); text(1770,870,'attention with a mask',46,TX['red'],1,an='r')
    with al(ez(t)): box(720,340,440,450,P['purple'][0],P['purple'][1],7,16); text(940,420,'both',60,TX['purple'],1,an='c')
    label(940,510,'fades at one rate',u,INK,40,w=400); label(940,600,'same result',f+.5,'yellow',44,w=400); label(940,700,'duality',d,'purple',62,w=400)
    q_(w,(130,740),(700,740),'blue',1.3); q_(w+.6,(1790,400),(1180,400),'red',1.3); q_(1.4,(740,880),(1790,880),'red',2.4); q_(z,(740,760),(1140,760),'yellow',1.5)
def chain(y,t,n=8,every=.25,c='blue',h=90):
    for i in range(n):
        with al(ez(t+i*every)): box(90+i*215,y,165,h,P[c][1],None,0,10)
        if i: arrow((90+i*215-46,y+h/2),(90+i*215-4,y+h/2),t+i*every,INK,5)
def s07(b):
    w,l=cue(0,"That's little"),cue(0,"but it's one"); label(90,275,'1. step by step',.1,'blue',50,'l'); chain(315,cue(0,'The first way')); label(1000,275,'little work',w,'green',46,'l'); label(1810,275,'but one by one',l,'yellow',46,'r'); q_(l,(100,435),(1770,435),'yellow',2)
    if G_()>b[1]-.05:
        t=b[1]; m,g,z=cue(1,"that's more"),cue(1,'graphics cards'),cue(1,"It would"); label(90,550,'2. the table',t+.1,'red',50,'l')
        tab(520,480,46,9,t+.4,lambda i,j:0 if j>i else .9*.72**(i-j)+.08,'purple',every=.05); label(1000,590,'more work',m,'yellow',46,'l')
        chip(1080,650,220,190,g,g+1.8,'green',7); label(1350,765,'very good at tables',g+.3,'green',46,'l',470); q_(z,(110,900),(1800,900))
CX=(960,1290,1620); MX=(1125,1455,1760)
def chunks(t,o,w,l,r,lab=True,dx=0):
    "Figure 5: inputs below, outputs above, small tables straight up, the memories between the chunks"
    MX=[v+dx for v in (1125,1455,1760)]; CX=[v+dx for v in (960,1290,1620)]
    for k,x in enumerate(CX):
        for i in range(3):
            with al(ez(t+k*.3)): box(x-96+i*66,760,60,60,P['gray'][0],P['gray'][1],3,6)
            with al(ez(o+k*.25)): box(x-96+i*66,265,60,60,P['gray'][0],P['gray'][1],3,6)
        lab and label(x,872,f'chunk {k+1}',t+k*.3,'gray',40,w=280)
        arrow((x,748),(x,630),o+k*.25,TX['orange'],7); arrow((x,470),(x,340),o+.4+k*.25,TX['orange'],7)
        for i in range(3):
            for j in range(3):
                with al(ez(o+.2+k*.25)): box(x-66+j*45,482+i*45,40,40,mix('#1B2027',P['orange'][1],fade(i,j)*1.1),'#5A4A33',2,4)
        m=MX[k]
        if k<2 or w<900: 
            arrow((x+80,748),(m-4,612),w+k*.25,TX['green'],7)
            with al(ez(w+.25+k*.25)): box(m-34,480,68,125,P['blue'][1],None,0,10)
        if k<2:
            path([(m+20,612),(m+20,690),(MX[k+1]+18,690),(MX[k+1]+18,614)],l+k*.5,TX['yellow'],7); arrow((m+4,470),(CX[k+1]-70,336),r+k*.4,TX['blue'],7)
def s08(b):
    c,o=cue(0,'It cuts'),cue(0,'Inside a'); w,l=cue(1,'First, each'),cue(1,'Then these'); r,z=cue(2,'And then'),cue(2,'How does'); s,n=cue(2,'So the tables'),cue(1,'only the memory')
    tab(110,260,64,9,.1,lambda i,j:0,'gray',every=.01)
    for i in range(9):
        for j in range(i+1):
            d=i//3==j//3
            with al(ez(o+(i//3)*.3 if d else n)): box(110+j*64,260+i*64,58,58,P['orange' if d else 'blue'][1],None,0,6)
    for k in range(1,3): line([(107,257+k*192),(683,257+k*192)],INK,4,ez(c)); line([(107+k*192,257),(107+k*192,833)],INK,4,ez(c))
    label(395,890,'small tables',o+.5,'orange',42) if G_()<n else label(395,890,'the rest: through the memory',n+.2,'blue',42)
    chunks(c,o,w,l,r); label(800,790,'in',c,'gray',42,'r'); label(800,310,'out',o,'gray',42,'r')
    q_(s,(870,915),(1780,915),'purple',1.8); q_(o+1.6,(960,748),(960,345),'orange',2.4)
    label(1085,740,'write',w+.4,'green',38,'l'); label(1468,740,'link',l+.8,'yellow',38,'l'); label(1150,400,'read',r+.4,'blue',38,'r')
    q_(z,(870,915),(1780,915))
def s09(b):
    K=['Y_diag  = ','states = torch.einsum(','new_states = torch.einsum(','Y_off = ','Y = rearrange('] ; L=open('src_code/ssd_minimal.py').read().split('\n')
    T=[cue(0,'The first one'),cue(0,'Then each'),cue(1,'The next'),cue(1,'Then each'),cue(1,'And the last')]; N=(('small tables','orange'),('write','green'),('link','yellow'),('read','blue'),('add both','purple'))
    z=cue(1,"The layer")
    for i,(k,(s,c)) in enumerate(zip(K,N)):
        n=[j for j,l in enumerate(L) if l.strip().startswith(k)][0]; y=215+i*138; on=T[i]<=G_()<(T[i+1] if i<4 else z)
        with al(ez(.1+i*.1)): box(420,y,1410,116,'#0B0D11',P[c][1] if on else LINE,4,10)
        bx(90,y,300,116,s,c,46,None,T[i])
        with al(ez(T[i]+.3)): text(445,y+70,f'{n+1}  '+L[n].strip(),28,'#F3EFF6',False,True)
    q_(.8,(430,915),(1820,915),'orange',T[0]-.8); q_(z,(430,915),(1820,915))
def blk(x0,t,new,m,nt,every=.12):
    "one block, bottom to top"
    L,R=x0+270,x0+585; e=every; tt=[t+i*e for i in range(12)]; c='purple' if new else 'blue'
    with al(ez(t)): box(x0,215,790,655,'#12181F',P[c][1],4,16)
    x=x0+425; line([(x,918),(x,862)],INK,6,ez(tt[0])); line([(L,850),(L,862),(R,862),(R,850)],INK,5,ez(tt[0])); bx(L-130,785,260,62,'linear layer','green',34,None,tt[1]); bx(R-130,785,260,62,'linear layer','green',34,None,tt[2])
    arrow((L,782),(L,748),tt[3],INK,5); bx(L-130,680,260,62,'mix neighbors','blue',34,None,tt[3]); arrow((L,677),(L,522),tt[4],INK,5); bx(L-120,450,240,68,'memory','orange',40,None,tt[5]); arrow((L,447),(L,424),tt[6],INK,5)
    with al(ez(tt[7])): dot(L,394,26,P['yellow'][1]); text(L,409,'×',42,BG,2,an='c')
    path([(R,782),(R,394),(L+32,394)],tt[6],INK,5); y=366
    arrow((L,366),(L,292),tt[8],INK,5); bx(L-130,226,260,62,'linear layer','green',34,None,tt[8]); arrow((L,223),(L,190),tt[9],INK,5)
    if not new: path([(L-3,640),(L-175,640),(L-175,620)],m-.2,TX['red'],6); bx(L-255,552,170,62,'settings','red',34,None,m); path([(L-175,548),(L-175,484),(L-126,484)],m+.4,TX['red'],6)
    else:
        path([(L-4,862),(L-190,862),(L-190,620)],m-.2,TX['red'],6); bx(L-262,552,170,62,'settings','red',34,None,m); path([(L-190,548),(L-190,484),(L-126,484)],m+.4,TX['red'],6)
        with al(ez(nt)): box(L-120,306,240,48,P['purple'][0],P['purple'][1],3,10); text(L,342,'normalize',34,INK,1,an='c')
def s12(b):
    s=cue(0,'The settings'); n2=b[1]-.1; blk(90,cue(0,'This is the')-.9,False,s,0,.3); label(780,275,'Mamba',.3,'blue',46,w=200,an='c') if 0 else label(860,275,'Mamba',.5,'blue',44,'r')
    if G_()>n2-.1: blk(1040,n2,True,cue(1,'at the very start'),cue(2,'one more'),.04); label(1810,275,'Mamba 2',b[1],'purple',44,'r',200)
    label(640,640,'late',s+.6,'red',46) if 0 else None
    z=cue(2,'But why'); pulse([(1120,862),(1120,484),(1184,484)],z,z+1.8,TX['yellow'],15); k=cue(2,'It brings'); pulse([(1310,394),(1310,200)],k,k+1.5,TX['purple'],15)
    k=cue(1,'side by side'); q_(k,(1310,862),(1310,530),'green',2)
    k=cue(0,'just before'); pulse([(357,640),(185,640),(185,484),(236,484)],k,k+1.6,TX['yellow'],15)
def s13(b):
    m,u,v,z=cue(0,'many graphics'),cue(0,'twice'),cue(1,'once is'),cue(1,'So what does')
    for k,(y,s,c,n,q) in enumerate(((235,'Mamba','blue',2,u),(585,'Mamba 2','purple',1,v))):
        q0=.1 if k==0 else b[1]-.1; label(90,y+130,s,q0,c,52,'l',270)
        for g in range(2): 
            with al(ez(q0+.2+g*.15)): box(400,y+g*125,1420,105,P[c][0],P[c][1],3,12)
            chip(440,y+22+g*125,60,60,(m if k==0 else q0+.4)+g*.2,None,'green',3)
        X=(930,1640) if n==2 else (1640,)
        t0=q+.9 if n==2 else q+1; pulse([(520,y+52),(1800,y+52)],t0,t0+2.2,TX[c],14); pulse([(520,y+177),(1800,y+177)],t0,t0+2.2,TX[c],14)
        for i,x in enumerate(X):
            with al(ez(q+i*.5)): box(x-16,y-14,32,258,P['yellow'][1],None,0,8)
        label(1110,y+298,('two exchanges in each layer','one exchange in each layer')[k],q+.8,'yellow',46)
    q_(m+.8,(520,287),(520,412),'blue',2); q_(z,(410,900),(1810,900),'green')
LEN=[('512',0),('2,000',.2),('16,000',.5),('512,000',1)]
def s10(b):
    F=chart(360,800,1450,270,'length of the text','time',.1,LEN); V=lambda L:[(i/10,(math.log10(v)+1.9)/5.6) for i,v in enumerate(L)]
    NEW=(.035,.05,.08,.16,.3,.56,1.1,2.3,4.8,10,20); MA=(.13,.22,.42,.8,2,3.8,8,16,31,62,125); AT=(.025,.042,.09,.27,.9,3.4,13,50,210,900,3500)
    m,n=cue(0,'the one in'),cue(0,"It's two"); a,s,w,z=cue(1,'And attention'),cue(1,'On short'),cue(1,'the new step'),cue(1,"Some things are")
    series(F,V(MA),'blue',.6,1.4,False); label(1475,F(1,V(MA)[-1][1])[1]+14,'Mamba’s step',1.6,'blue',44,'l',350); series(F,V(NEW),'purple',n,1.4,False); label(1475,F(1,V(NEW)[-1][1])[1]+24,'new step',n+1.2,'purple',44,'l')
    x,y1=F(.6,V(MA)[6][1]); _,y0=F(.6,V(NEW)[6][1]); line([(x,y1+6),(x,y0-6)],TX['yellow'],7,ez(m)); label(x+22,y0+46,'2 to 8 times faster',m+.2,'yellow',44,'l')
    series(F,V(AT),'red',a+.2,1.6,False); label(1475,F(1,V(AT)[-1][1])[1]+10,'attention',a+1.5,'red',44,'l')
    x,y=F(.2,V(NEW)[2][1])
    with al(ez(w)): kit.G.alpha and dot(x,y,14,TX['yellow'])
    q_(s,F(0,V(AT)[0][1]),F(.2,V(AT)[2][1]),'red',1.3); q_(w+.5,F(.2,V(NEW)[2][1]),F(1,V(NEW)[-1][1]),'purple',2.4); q_(z,(370,232),(1450,232))
    note('Read off the chart. Both axes grow in large steps. Only the core step is timed, not the whole model.',y=932)
def s11(b):
    if G_()<b[1]-.05:
        t=cue(0,'eight times'); bx(210,470,170,170,'','blue',40,None,.1); label(295,705,'Mamba',.2,'blue',48); arrow((440,555),(640,555),t-.2,TX['yellow'],9); tiles(8,4,720,370,900,370,'purple',t,every=.12); label(1170,815,'Mamba 2',t+.8,'purple',48); return
    n,z,f=cue(1,'names and numbers'),cue(1,'has to find'),cue(1,'phone book')
    if G_()<b[2]-.05:
        for i,(m,p) in enumerate((('Ada','12'),('Ben','47'),('Cleo','85'),('Dan','31'))):
            with al(ez(b[1]-.1+i*.4)): box(170,235+i*160,730,135,P['gray'][0],P['gray'][1],3,10)
            bx(195,253+i*160,360,99,m,'orange',50,None,n+i*.25); bx(590,253+i*160,280,99,p,'green',50,None,n+.1+i*.25)
        q_(n+1.2,(930,260),(930,860),'orange',z-n-1.6); q_(z+1.2,(1390,455),(1390,590),'green',2)
        with al(ez(z)): box(180,240+2*160,710,125,None,TX['yellow'],6,12)
        bx(1150,300,480,140,'Cleo?','orange',60,None,z-.6); arrow((1390,455),(1390,590),z+.4,INK,8); bx(1150,605,480,140,'85','green',64,None,z+.7); note('The names and numbers are an example.'); return
    m,d,l,q=cue(2,'The first Mamba'),cue(2,'Mamba 2 does'),cue(2,'and a larger'),cue(2,"Then comes"); y=790; label(200,265,'right answers',b[2],'gray',46,'l'); line([(180,y),(1740,y)],MUT,4,ez(b[2]))
    for i,(v,s,c,t,n_) in enumerate(((0,'0%','blue',m,'Mamba'),(.55,'55%','purple',d,'Mamba 2'),(.97,'97%','purple',l,'4× memory'),(.99,'99%','purple',l+.6,'16× memory'))):
        x=230+i*390; h=max(6,430*v*ez(t,.8))
        with al(ez(t)): box(x,y-h,300,h,P[c][1],None,0,8)
        label(x+150,y-h-18,s,t+.2,c,54); label(x+150,y+56,n_,t,INK,44)
    k=cue(2,'A memory of'); q_(k,(230,870),(530,870),'blue'); q_(q,(200,885),(1720,885)); note('Read off the chart: longest texts, model width 128. Mamba and the first Mamba 2 have the same memory size.')
def s14(b):
    label(640,265,'average of seven tests',.1,'gray',46,'l'); z=cue(1,"The authors also mix")
    for i in range(7): page(1180+i*85,205,64,80,.3+i*.12,'gray',4,i)
    hbars([('Mamba 2',60.2,'purple',cue(0,'Mamba 2 is'),'60.2'),('Mamba',59.9,'blue',cue(0,'ahead of Mamba'),'59.9'),('open transformer',55.7,'gray',cue(0,'an open'),'55.7'),('stronger transformer',60.2,'red',cue(1,'a stronger'),'60.2')],y=320,x=640,W=1000,h=112,gap=145,mx=66,size=46,vsize=54)
    q_(cue(0,'and clearly')-.6,(640,755),(1560,755),'gray',2.4); q_(b[1]-1.6,(640,755),(1560,755),'gray',cue(1,'a stronger')-b[1]+1.5); k=cue(1,"it's a tie"); q_(k,(640,300),(640+1000*60.2/66,300),'yellow',1.6); q_(z,(650,895),(1550,895),'red'); note('Percent right. Models with 2.7 or 2.8 billion parameters. Open transformer: Pythia. Stronger one: “Transformer++”.')
def s15(b):
    D=[('0',8.60),('1',8.38),('3',8.29),('6',8.26),('11',8.30),('15',8.34),('24',8.50),('all',8.68)]; lo,n,a,f=cue(0,'The bars show'),cue(0,'No attention'),cue(0,'Only attention'),cue(1,'A few'); g,m,z=cue(1,'Their guess'),cue(1,'So the memory'),cue(1,'And how fast')
    label(110,262,'how unsure the model is',lo-.2,'gray',44,'l'); label(1000,262,'lower is better',cue(0,'lower is'),'yellow',44,'l')
    line([(100,780),(1810,780)],MUT,4,ez(.1)); label(960,898,'attention layers, out of 48',cue(0,'with 48'),'gray',44)
    for i,(s,v) in enumerate(D):
        q=n if s=='0' else a if s=='all' else f+.1*abs(i-3); c='red' if s in('0','all') else 'green' if s=='6' else 'gray'; x=130+i*212; h=(v-8.15)*820*ez(q,.7)
        with al(ez(q)): box(x,780-h,165,h,P[c][1],None,0,8)
        label(x+82,836,s,.3+i*.1,INK,46); label(x+82,765-h,f'{v:.2f}',q+.2 if s in('0','6','all') else 1e9,c,44)
    for k,(s,c,t) in enumerate((('attention: exact details','red',cue(1,'attention looks')),('memory: the rest','blue',m))): label(870,370+k*70,s,t,c,46)
    q_(z,(130,212),(1780,212),'yellow',1.5); note('A 350M model. The bars start at 8.15.',y=934)
def s16(b):
    note('The two bars are a sketch.' if G_()<b[1]-.05 else 'The two bars are a sketch. The question marks stand for the parts of the new design.')
    s,t=cue(0,'the whole model'),cue(0,'slower than')
    with al(ez(.1)): box(90,215,850,680,NEU,LINE,3,16)
    q_(t+1,(150,825),(880,825),'purple',b[1]-t-1.2); page(440,265,150,180,.2,'gray',4,2); label(515,500,'a short text',.3,'gray',44)
    progress(150,600,730,.8,s+1.2,'red'); label(150,585,'transformer',.6,'red',42,'l'); box(150,760,730*.7*ez(.8,s+1.2-.8),34,P['purple'][1],None,0,17); label(150,745,'Mamba 2',.7,'purple',42,'l'); label(515,860,'may train slower',t+.4,'yellow',46)
    if G_()>b[1]-.15:
        r,q,w=cue(1,'with a memory'),cue(1,'which part'),cue(1,"aren't sure")
        with al(ez(b[1]-.1)): box(980,215,850,680,NEU,LINE,3,16)
        label(1405,285,'recall test',b[1],'gray',46); label(1215,350,'Mamba',b[1]+.4,'blue',44); label(1600,350,'Mamba 2',b[1]+.4,'purple',44)
        for x,c in ((1115,'blue'),(1500,'purple')):
            with al(ez(r)): box(x,380,200,90,P['orange'][0],P['orange'][1],4,10); text(x+100,438,'memory',40,INK,1,an='c')
        label(1407,440,'=',r+.4,'yellow',64)
        for i in range(4):
            with al(ez(w+i*.15)): box(1090+i*165,560,140,140,P['purple'][0],P['purple'][1],4,12); text(1160+i*165,652,'?',72,TX['yellow'],1,an='c')
        q_(r+1,(1120,500),(1690,500),'yellow',max(1,(w-r-1)*.6)); q_(w+.6,(1090,730),(1720,730),'purple',2.5); q_(b[1]+.5,(1115,500),(1690,500),'gray',r-b[1]-.5)
        label(1405,800,'which part helps most?',q,'yellow',46)
def s17(b):
    f,m,l,w=cue(1,'tables inside'),cue(1,'and a memory'),cue(1,'That makes'),cue(1,'with room')
    if G_()<b[1]-.1:
        label(490,270,'running memory',cue(0,'a running'),'blue',50); label(1440,270,'a form of attention',cue(0,'a form of'),'red',50); label(960,560,'=',cue(0,'two ways'),'yellow',110)
        for i in range(5):
            with al(ez(.2+i*.2)): box(130+i*150,470,110,130,P['blue'][1],None,0,10)
            if i: arrow((130+i*150-36,535),(130+i*150-4,535),.3+i*.2,INK,5)
        tab(1235,330,137,3,cue(0,'a form of')-.2,fade,'purple',ht,52,.05); return
    chunks(b[1]-.05,f,m,m+.4,m+.8,False,-520)
    label(1560,380,'tables inside',f+.2,'orange',48); label(1560,470,'memory between',m+.2,'blue',48); label(1560,600,'less time',l,'green',56); label(1560,690,'larger memory',w,'green',56); label(960,890,'arxiv.org/abs/2405.21060',w+.8,TEAL,42)
