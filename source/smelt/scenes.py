import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
P['red']=('#43231F','#F06C5B'); TX['red']='#FF9A8C'; P['blue']=('#172B4D','#4F8DF0'); TX['blue']='#8DB8FF'
R_,B_='#F06C5B','#4F8DF0'
CH=['1 Introduction','3 The recipe','4 Scaling up','5 What it helps','6 The second visit','7 Limits']
kit.SEC={0:'#DDE1E8',1:TX['red'],2:TX['yellow'],3:TX['green'],4:TX['purple'],5:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','More steps, same weights'),'s02':(0,'Section 1','But looping isn’t free'),'s03':(0,'Section 1','Three budgets'),'s04':(0,'Section 1','Why a mixture of experts'),
's05':(1,'Section 3','The SMELT recipe'),'s06':(1,'Section 3.1','Inside one looped layer'),'s07':(1,'Section 3.1','Why the half?'),'s08':(1,'Section 3.2','Paying for the extra layers'),'s09':(1,'Section 3.2','Getting the weights back'),
's10':(1,'Section 3.3','Test 1: which layers?'),'s11':(1,'Section 3.4','Test 2: how deep?'),'s12':(1,'Section 3.5','Test 3: how many times?'),
's13':(2,'Section 4.1','Training 32 models'),'s14':(2,'Section 4.2','What makes the error shrink'),'s15':(2,'Section 4.3','Less computing for the same error'),
's16':(3,'Section 5.1','Better answers too'),'s17':(3,'Section 5.2','Which texts gain most'),'s18':(3,'Section 5.3','Long texts and examples'),
's19':(4,'Section 6.1','The same experts?'),'s20':(4,'Section 6.2','What does it add?'),'s21':(4,'Section 6.3','Where does it look?'),'s22':(4,'Section 6.4','Closing brackets'),'s23':(4,'Section 6.4','On ordinary text'),
's24':(5,'Section 7','What stays open'),'s25':(5,'Section 7','In short')}
kit.FIGPRE=''
FIG={'s03':'Table 1','s05':'Drawn from Figure 1a','s06':'Drawn from Figure 1a','s08':'Section 3.2','s09':'Table 2','s10':'Table 3','s11':'Table 4','s12':'Table 5','s13':'Drawn from Figure 2','s14':'Equation 2','s15':'Drawn from Equation 4','s16':'Figures 5, 6 and 8','s17':'Figure 10a','s18':'Figure 11','s19':'Drawn from Figure 12','s20':'Figures 14 and 15','s21':'Figure 16','s22':'Figure 18','s23':'Drawn from Figure 19'}
G_=lambda:kit.G.T
def upto(t): return al(1-ez(t-.3,.3))
def run(P_,t,n=2,d=2.2,gap=.5,c=INK,r_=14):
    for k in range(n): pulse(P_,t+k*(d+gap),t+k*(d+gap)+d,c,r_)
def loop_(x,Y,t,d=60,s='×2'):
    path([(x-10,Y[8]),(x-d-10,Y[8]),(x-d-10,Y[3]),(x-14,Y[3])],t,R_,9)
    if s: label(x-d-24,(Y[8]+Y[3])/2+18,s,t+.3,'red',54,'r',150)
def lp(x,Y,cx,d=60): return [(cx,Y[0]+20),(cx,Y[8]),(x-d-10,Y[8]),(x-d-10,Y[3]),(cx,Y[3]),(cx,Y[11]-20)]
def lin(t0,d):
    x=max(0,min(1,(kit.G.T-t0)/d)); kit.G.log.append(round(x,3)); return x
def stack(x,y,w,n,t,h=36,g=10,red=(),dash=0,every=.06,c='blue'):
    "n layers, layer 1 at the bottom. y is the bottom edge. Returns the y center of each layer"
    C_=[]
    for i in range(n):
        Y=y-(i+1)*(h+g); C_.append(Y+h/2); k=P['red' if i in red else c]
        with al(ez(t+i*every,.3)):
            if dash: box(x+w-dash,Y,dash,h,None,R_,2,5,[7,6])
            box(x,Y,w-dash,h,k[0],k[1],3,5)
    return C_
def tri(x,y,w,s,c,t):
    with al(ez(t)): text(x,y,s,w,c,1,an='c')
def s00(b):
    title_slide(b[0],['SMELT'],['Scaling Laws for Compute-Matched','MoE Looped Transformers'],'Shaowen Wang, Ge Zhang, and others','Tsinghua, ByteDance Seed, M-A-P, TokenWave.AI  ·  August 2026',[('Paper','arxiv.org/abs/2609.01343')])
    for i in range(12):
        k=P['red' if 3<=i<9 else 'blue']; box(1450,800-i*50,330,40,k[0],k[1],3,6)
    line([(1440,370),(1385,370),(1385,620),(1436,620)],R_,8,1,True); text(1370,480,'×2',52,TX['red'],1,an='r')
def s01(b):
    with until(b[1]):
        k=cue(0,'Each one')
        for i in range(4):
            person(330+i*420,420,52,.1+i*.3,'blue'); label(330+i*420,570,'editor',.1+i*.3,'gray',40)
            if i: arrow((400+(i-1)*420,420),(680+(i-1)*420,420),k+i*.5)
        x=lerp(330,1590,ez(k+.2,4)) if G_()>k else 330
        page(x-45,650,90,120,.4,'yellow',2+int((x-330)/420),3)
        z=cue(0,'A language')
        for i in range(4): bx(200+i*420,810,260,90,f'layer {i+1}','blue',46,None,z+.6+i*.4)
    if G_()>b[1]-.1:
        t=b[1]; label(430,245,'more layers',t,'blue',46); stack(220,870,420,12,t,40,10,every=.08); s=cue(1,'must be stored'); label(720,560,'more to store',s,'yellow',46,'l')
        v=cue(1,'So why'); label(1500,245,'the same layers, again',v,'red',46); Z=stack(1300,790,400,6,v+.2,64,20,range(6)); path([(1290,Z[5]),(1200,Z[5]),(1200,Z[0]),(1286,Z[0])],cue(1,'through the same'),R_,9); 
        run([(1500,Z[0]+30),(1500,Z[5]),(1200,Z[5]),(1200,Z[0]),(1500,Z[0]),(1500,Z[5]-20)],cue(1,"That's called")-1.2,1,3.2)
def s02(b):
    label(430,250,'12 layers, looped',.1,'red',46); Z=stack(270,800,320,12,.1,34,9,range(12)); t=cue(0,'run twice'); path([(260,Z[11]),(190,Z[11]),(190,Z[0]),(256,Z[0])],t,R_,9); label(176,570,'×2',t+.2,'red',54,'r',120)
    u=cue(0,'So twenty'); label(1060,250,'24 layers',u,'blue',46); stack(900,800,320,24,u,16,5.5,every=.04)
    v=cue(0,'each word'); label(430,875,'24 runs',v,'yellow',46); label(1060,875,'24 runs',v+.3,'yellow',46)
    run([(430,790),(430,300),(190,300),(190,785),(430,785),(430,300)],v+.6,1,2.8)
    w=b[1]; label(1590,350,'the winner, but why?',w,sz=44,w=480); bx(1370,430,440,130,'better design','green',44,None,cue(1,'the better')); label(1590,622,'or',cue(1,'or did'),sz=44); bx(1370,665,440,130,'more computing','yellow',44,None,cue(1,'more computing'))
    z=cue(1,'How can'); run([(1390,850),(1790,850)],z-.4,1,1.8)
def scale(x,y,name,t,c,ic):
    with al(ez(t)):
        box(x,y,540,270,NEU,P[c][1],3,16); text(x+270,y+62,name,44,TX[c],1,an='c')
        for k,cc in enumerate(('blue','red')): box(x+60,y+95+k*80,420*ez(t+.4+k*.7,.9),58,P[cc][1],None,0,6)
def s03(b):
    for i,(n,w,l,c) in enumerate((('computing','the same computing',0,'yellow'),('weights','the same number',0,'green'),('KV cache','the same memory',1,'purple'))): scale(90+i*600,205,n,cue(l,w)-(1.2 if i==0 else 0),c,i)
    label(90,540,'blue: normal',.1,'blue',42,'l'); label(420,540,'red: looped',.4,'red',42,'l')
    label(1560,540,'memory for the text',cue(1,'called')-.8,'purple',42)
    t=b[2]; M=[0b010,0b010,0b000,0b101,0b010,0b101,0b110,0b000,0b111]
    for i,m in enumerate(M):
        u=t+.2+i*.22 if i<8 else cue(2,'only theirs'); x=90+i*194
        with al(ez(u)):
            box(x,600,180,230,P['red'][0] if i==8 else NEU,R_ if i==8 else LINE,5 if i==8 else 2,12)
            for j,cc in enumerate(('yellow','green','purple')):
                on=m>>(2-j)&1; box(x+30,622+j*66,120,48,P[cc][1] if on else None,P[cc][1] if on else LINE,3,8)
    label(90,890,'nine studies: filled = matched',t+.6,sz=44,an='l'); label(1732,890,'SMELT',cue(2,'only theirs')+.2,'red',46); z=cue(2,'But how'); run([(700,890),(1580,890)],z+.4,1,2.4)
    run([(110,505),(1810,505)] if False else [(90,580),(1830,580)],cue(0,'which are')-.4,1,2.6)
    note('Two of the studies match the computing in part. They are drawn as not matched.',935)
def s04(b):
    lit=[{1,4,6,9,13,16,19,22},{0,3,7,10,12,17,20,23},{2,5,8,11,14,15,18,21}]; t=cue(0,'many small'); u=cue(0,'picks only'); v=cue(1,'Now add'); w=cue(1,'The weights'); c=cue(1,'But still')
    label(90,255,'one layer',.1,sz=46,an='l'); bx(90,760,300,110,'router','gray',48,None,u-.8); label(430,832,'8 experts for this word',u,sz=46,an='l')
    ph=0 if G_()<u+2.4 else (1 if G_()<u+4 else 2); kit.G.log.append(ph if G_()>u else -1); L=lit[ph] if G_()<c else {1,9,16,22,27,34,40,45}
    for i in range(48):
        r_,cx=i//12,i%12; X,Y=90+cx*88,290+r_*108; new=i>=24; tt=v+.3+(i-24)*.05 if new else .3+i*.05
        with al(ez(tt,.3)): box(X,Y,76,90,P['red' if new else 'blue'][0],P['red' if new else 'blue'][1],3,8)
        if i in L:
            with al(ez(u)): box(X,Y,76,90,INK,None,0,8)
    label(1250,360,'weights',w-.2,'green',46,'l'); label(1250,600,'computing',c,'yellow',46,'l')
    with al(ez(w)): box(1250,390,270+270*ez(w+.4,1.4),84,P['green'][1],None,0,8)
    with al(ez(c+.2)): box(1250,630,278*ez(c+.2,.8),84,P['yellow'][1],None,0,8)
    z=cue(1,'What can'); run([(1250,790),(1790,790)],z-.3,1,1.8); note('The number of experts is only an example. Adding experts also changes the computing a tiny bit.')
def s05(b):
    label(330,245,'baseline',cue(0,'the baseline'),'blue',48); stack(130,850,400,12,.1,38,10)
    u=cue(0,'SMELT runs'); label(1000,245,'SMELT',u,'red',48); dq=130*ez(cue(1,'narrower')-.2,1.0); Y=stack(800,850,400,12,u,38,10,range(3,9),dq)
    v=cue(0,'middle half'); loop_(800,Y,v); run(lp(800,Y,960),v+1,1,3.6)
    n=cue(1,'narrower'); label(1530,330,'narrower',n,'yellow',48); label(1530,395,'saves computing',n+.4,sz=44,w=460); f=cue(1,'It describes'); run([(1200,900),(1072,900)],f,3,1.1)
    z=cue(2,'So SMELT adds'); label(1530,540,'more experts',z,'green',48); label(1530,605,'weights are back',cue(2,'until'),sz=44,w=460)
    for i in range(9):
        k='red' if i>5 else 'blue'
        with al(ez(z+.2+i*.12)): box(1290+i*54,650,44,74,P[k][0],P[k][1],3,6)
    q=cue(2,'What happens')
    with al(ez(q)): box(786,Y[5]-26,430,52,None,TX['yellow'],6,10)
    run([(1300,800),(1770,800)],q+.3,1,1.6)
def s06(b):
    with al(ez(.1)): box(400,200,900,700,NEU,LINE,3,20)
    line([(850,890),(850,215)],MUT,5,ez(.2,1),True)
    bx(640,740,420,90,'attention','blue',46,None,cue(0,'attention')); label(1330,800,'gathers information',cue(0,'gathers'),'blue',44,'l',490)
    t=cue(0,'Then the router')
    with al(ez(t)): box(500,330,700,240,'#0F1218',LINE,2,12)
    bx(730,498,240,64,'router','gray',40,None,t)
    for i in range(9):
        k='red' if i>5 else 'blue'; x=528+i*73; on=i in(1,4,7)
        if on: line([(850,496),(x+30,440)],P[k][1],4,ez(t+.7,.4)); line([(x+30,358),(850,332)],P[k][1],4,ez(t+1,.4))
        with al(ez(t+.3)): box(x,360,60,78,P[k][1] if on and ez(t+.8)>.5 else P[k][0],P[k][1],3,8)
    label(1330,465,'picks the experts',t+.3,sz=44,an='l',w=490)
    a=cue(0,'Each part'); run([(850,888),(850,220)],a,2,2.2); u=cue(1,'Each result')
    for y in (675,265):
        with al(ez(u)): dot(850,y,30,R_); dot(850,y,25,'#12151A'); text(850,y+15,'×',42,R_,1,an='c'); text(900,y+18,'½',56,TX['red'],1)
    label(1330,690,'cut in half',u,'red',48,'l'); label(1330,280,'cut in half',u+.4,'red',48,'l')
    label(225,570,'looped layer',.1,'red',46,w=320); run([(850,888),(850,220)],cue(1,'Why in')-.8,1,2.4)
    note('Simplified: the small normalizing steps before each part are left out.')
def s07(b):
    def blocks_(x,items,t0,lab,c,tot,tt):
        y=780; line([(x-190,y),(x+190,y)],LINE,5)
        for h,t in items:
            y-=h*50; 
            with al(ez(t)): box(x-150,y,300,h*50-8,P[c][0],P[c][1],4,10); text(x,y+h*25+10,f'+{h}',46,INK,1,an='c')
        label(x,850,lab,t0,sz=46,w=560); label(x,y-30,tot,tt,TX[c],52)
    blocks_(370,[(4,cue(0,'adds four'))],.1,'one visit','blue','4',cue(0,'adds four')+.3)
    t=cue(0,'If the same'); blocks_(960,[(4,t+.6),(4,t+1.6)],t,'two visits','yellow','about 8',cue(0,'about eight'))
    u=b[1]; blocks_(1550,[(2,cue(1,'it adds')),(2,cue(1,'two more'))],u,'two visits, halved','red','4 again',cue(1,'four again'))
    g=cue(0,'So the numbers'); run([(770,880),(770,440)],g-.2,2,1.4); run([(180,885),(1740,885)],cue(1,"Both models")-1.2,1,2.8)
    note('The numbers are only an example.')
def s08(b):
    label(370,245,'baseline',.1,'blue',48); stack(170,840,400,12,.2,38,9); t=cue(0,'SMELT loops'); label(950,245,'SMELT',t,'red',48); g=cue(2,'narrow'); dq=70*ez(g-.3,1.0); Y=stack(750,840,400,12,t,38,9,range(3,9),dq); loop_(750,Y,cue(0,'six of'))
    label(370,900,'12 runs',cue(0,'twelve layers'),'blue',46); label(950,900,'18 runs',cue(0,'so eighteen'),'red',46); run(lp(750,Y,920),cue(0,'so eighteen'),1,3)
    u=cue(1,'The computing'); label(1530,300,'computing grows with',u,sz=44,w=600); label(1530,375,'layers × width²',cue(1,'the number'),'yellow',54,w=600)
    run([(1300,900),(1800,900)] if False else lp(750,Y,920),b[2]+.8,1,2.6); s_=cue(1,'So a narrower'); run([(1300,410),(1760,410)],s_,1,2.4)
    q=cue(2,'and the computing')
    for i,(s,n,v,c,tt) in enumerate((('12 × 1280²','19.7',19.7,'blue',b[2]),('18 × 1056²','20.1',20.1,'red',q))):
        label(1240,520+i*170,s,tt,c,44,'l',560)
        with al(ez(tt+.3)): box(1240,540+i*170,22*v*ez(tt+.3,.9),70,P[c][1],None,0,8)
    label(1240,890,'almost the same',cue(2,'almost'),'green',50,'l',560)
def s09(b):
    label(90,260,'experts in each layer',.1,sz=46,an='l'); u=cue(0,'half as many')
    for i in range(288):
        new=i>=192; tt=.3+i*.012 if not new else u-.3+(i-192)*.014
        with al(ez(tt,.25)): box(90+(i%36)*48,290+(i//36)*30,42,24,P['red' if new else 'blue'][1],None,0,4)
    label(90,590,'baseline: 192',.8,'blue',46,'l'); label(1818,590,'SMELT: 288',u+.4,'red',46,'r')
    a=cue(1,'all three')
    for i,(n,v,c) in enumerate((('computing','+2.9%','yellow'),('weights','+0.4%','green'),('KV cache','within 4%','purple'))):
        with al(ez(a-.3+i*.6)): x=90+i*600; box(x,650,540,190,NEU,P[c][1],3,16); text(x+270,718,n,44,TX[c],1,an='c'); text(x+270,802,v,62,INK,1,an='c')
    z=cue(1,'But why'); run([(90,885),(1810,885)],z-.2,1,2.8)
SP=[(0,1.8735),(2,1.8562),(4,1.8524),(6,1.8517),(8,1.8544),(10,1.8572),(12,1.8601)]
def s10(b):
    x0,x1,y0,y1=170,1060,790,290; X=lambda k:x0+60+k/12*(x1-x0-120); Y=lambda v:y0-40-(v-1.850)/.025*(y0-y1-60)
    t=cue(1,'They tried'); u=cue(1,'middle half')
    with al(ez(.1)): line([(x0,y1-30),(x0,y0),(x1,y0)],LINE,4); text(x0,y1-50,'error (lower is better)',40,MUT,2); text((x0+x1)/2,y0+100,'looped layers, out of 12',40,MUT,2,an='c')
    for i,(k,v) in enumerate(SP):
        tt=t+.3+i*.55
        with al(ez(tt)): text(X(k),y0+44,str(k),34,INK if k!=6 else TX['red'],1,an='c')
        if i: line([(X(SP[i-1][0]),Y(SP[i-1][1])),(X(k),Y(v))],B_,6,ez(tt,.35))
        with al(ez(tt)): dot(X(k),Y(v),12,B_)
    with al(ez(u)): dot(X(6),Y(1.8517),22,R_); text(X(6),Y(1.8517)-44,'lowest',46,TX['red'],1,an='c')
    n=0 if G_()<t else min(6,int((G_()-t-.3)/.55)+1) if G_()<u else 3
    kit.G.log.append(n); Z=stack(1230,850,300,12,.4,38,10,range(6-n,6+n) if n else (),every=.12)
    if n==3 and G_()>u: path([(1220,Z[8]),(1170,Z[8]),(1170,Z[3]),(1216,Z[3])],u+.2,R_,8)
    v=cue(2,'special jobs'); label(1555,Z[10]+14,'special job',v,'blue',46,'l',290); label(1555,Z[1]+14,'special job',v+.4,'blue',46,'l',290)
    run([(1380,Z[0]),(1380,Z[11])],2.4,1,3); run([(1380,Z[3]),(1380,Z[8])],b[2]-1.6,2,1.8); w=cue(2,'Next'); run([(1380,Z[0]),(1380,Z[11])],w-1.2,1,2.8); note('200M scale, 95% sparsity. At 85% sparsity, six looped layers are also best.',935)
DB=[(9,1.9638),(12,1.9445),(15,1.9457),(18,1.9542)]; DS=[(12,1.9591),(15,1.9389),(18,1.9257),(21,1.9433)]
def s11(b):
    x0,x1,y0,y1=170,1080,790,290; X=lambda k:x0+60+(k-9)/12*(x1-x0-120); Y=lambda v:y0-70-(v-1.922)/.045*(y0-y1-80); tb,ts=.6,cue(0,'SMELT does')-.6
    with al(ez(.1)):
        line([(x0,y1-30),(x0,y0),(x1,y0)],LINE,4); text(x0,y1-50,'error (lower is better)',40,MUT,2); text((x0+x1)/2,y0+100,'layers that run',40,MUT,2,an='c')
        for k in(9,12,15,18,21): text(X(k),y0+44,str(k),34,INK,1,an='c')
    for D,c,t,best,n in((DB,'blue',tb,12,'baseline'),(DS,'red',ts,18,'SMELT')):
        for i,(k,v) in enumerate(D):
            if i: line([(X(D[i-1][0]),Y(D[i-1][1])),(X(k),Y(v))],P[c][1],7,ez(t+i*.4,.4))
            with al(ez(t+i*.4)): dot(X(k),Y(v),20 if k==best else 11,P[c][1])
    label(X(9)+40,Y(1.9638)-14,'normal',tb+.4,'blue',46,'l'); label(X(21)+25,Y(1.9433)-28,'SMELT',ts+1.2,'red',46,'c')
    t=cue(1,'Both store'); stack(1230,780,240,12,t,34,9); Z=stack(1570,780,240,12,t+.4,34,9,range(3,9),44); path([(1562,Z[8]),(1522,Z[8]),(1522,Z[3]),(1558,Z[3])],t+.8,R_,7)
    label(1350,845,'12 stored',t+.3,'blue',44,w=300); label(1690,845,'12 stored',t+.7,'red',44,w=300); label(1670,235,'deeper, thinner',cue(1,'deeper'),'red',44,w=380)
    run([(1668,Z[0]),(1668,Z[8]),(1522,Z[8]),(1522,Z[3]),(1668,Z[3]),(1668,Z[11])],cue(1,"You might")-.8,1,3)
def s12(b):
    D=[('once',1.9445,'blue',12,250),('twice',1.9257,'red',18,205),('3 times',1.9385,'gray',24,177),('4 times',1.9360,'gray',30,158)]; e_=cue(0,'Every extra'); T=[.1,.8,e_,e_+.9]; u=cue(0,'Two passes')
    for i,(n,v,c,d,w) in enumerate(D):
        x=300+i*440; t=T[i]; g=430/d
        for k in range(d):
            with al(ez(t+k*.02,.3)): box(x-w/2,640-(k+1)*g,w,g*.74,P[c][0],P[c][1],2,3)
        label(x,705,n,t+.2,c,48)
        with al(ez(t+.6)): box(x-130,735,260,84,P['green'][0] if i==1 and G_()>u else NEU,P['green'][1] if i==1 and G_()>u else LINE,4,12); text(x,795,f'{v:.4f}',46,TX['green'] if i==1 and G_()>u else INK,1,an='c')
    s=cue(1,'a sparse'); label(960,890,'Sparse MoE Transformer, middle layers Loop Twice',s,'red',46,w=1500); 
    with al(ez(s)): box(560,190,360,640,None,TX['red'],5,16)
    run([(200,858),(1720,858)] if False else [(740,650),(740,200)],cue(1,'But these')-.4,2,1.6); run([(200,718),(1720,718)] if False else [(300,860),(1620,860)],e_-1.6,2,2.4)
    note('Height: layers that run. Width: how wide each layer can be, sketched. Boxes: error, lower is better. Sparse: only a few experts work.',935)
def s13(b):
    S_=[('3.7',60,150),('6.8',80,185),('22',110,245),('54',150,330)]; f=cue(0,'four sizes'); p=cue(0,'They always')
    with until(b[1]):
        for i,(n,w,h) in enumerate(S_):
            X=270+i*440
            for k,c in enumerate(('blue','red')):
                with al(ez((.1+i*.3) if k==0 else p+i*.3)): box(X-w-10+k*(w+20),690-h,w,h,P[c][0],P[c][1],4,10)
            label(X,755,n+' billion',f+i*.35,sz=46)
        label(270,270,'normal',cue(0,'one normal'),'blue',50); label(560,270,'SMELT',cue(0,'one SMELT'),'red',50); run([(200,850),(1700,850)],cue(0,'one normal'),1,2.8)
        note('Weights of the sparsest version of each size. Smaller versions of each size were trained too.')
    if G_()>b[1]-.1:
        u=b[1]
        with al(ez(u-.05)): line([(150,760),(1720,760)],LINE,4); text(925,825,'text read',42,MUT,2,an='c'); text(150,255,'learning speed',42,MUT,2)
        XP=[150+1450*s/196075 for s in(10000,20000,50000,100000,150000,196075)]; line([(150,755),(178,360),(1600,360)],R_,9,ez(u+.3,2.4)); v=cue(1,'At six'); s_=cue(1,'slows')
        for i,xp in enumerate(XP):
            pts=[(xp+k*9.5,360+(752-360)*(1-math.cos(math.pi*k/12))/2) for k in range(13)]
            with al(ez(v+i*.25)): dot(xp,360,13,INK)
            curve(pts,YL,s_+i*.3,1.0,6)
            with al(ez(cue(2,'six finished')+i*.15)): dot(pts[-1][0],752,17,GN)
        label(925,325,'one long run',u+.6,'red',46); label(925,900,'six finished models',cue(2,'six finished'),'green',50); run([(178,360),(1600,360)],cue(2,'What decides')-1,2,1.8)
def s14(b):
    T=[cue(0,'The first'),cue(0,'The second'),cue(0,'The third')]
    with al(ez(.1)): text(90,335,'error  =',52,INK,1)
    with al(ez(cue(0,'three parts'))): [box(340+i*510,240,440,150,None,LINE,2,14) for i in range(3)]
    for i,(n,c) in enumerate((('floor','gray'),('model part','blue'),('text part','yellow'))):
        x=340+i*510; bx(x,240,440,150,n,c,50,None,T[i])
        if i: label(x-35,335,'+',T[i],sz=54,w=60)
        if i:
            h=ez(T[i]+1.0,2.4)
            with al(ez(T[i]+.3)): box(x,420,440*(1-.55*h),46,P[c][1],None,0,6)
        else:
            with al(ez(T[0]+.6)): box(x,420,440,46,P[c][1],None,0,6)
    t=b[1]; label(90,560,'above the floor, after 10 times more training',t,sz=46,an='l'); s=cue(1,'The part')
    for i,(n,d,c,ss,tt) in enumerate((('normal','÷ 1.73','blue',1.7258,s),('SMELT','÷ 1.78','red',1.7783,s+.4))):
        Y=600+i*130
        with al(ez(t+.4+i*.3)): text(310,Y+66,n,48,TX[c],1,an='r'); box(340,Y+10,1000,85,P[c][0],P[c][1],3,8); box(340,Y+10,lerp(1000,1000/ss,ez(tt+.2,1.6)),85,P[c][1],None,0,8)
        label(1390,Y+70,d,tt+1.6,INK,54,'l')
    z=cue(1,'For SMELT'); 
    with al(ez(z)): box(1375,740,250,90,None,TX['green'],5,12)
    run([(340,870),(1340,870)],cue(1,"It looks")-.4,1,2.2); note('From the fitted exponents: 10 to the power 0.237 is about 1.73, and 10 to the power 0.250 about 1.78.',935)
BM=dict(E=1.4439,A=1.366e3,K=1.975e6,a=.3703,b=.1530,c=.6594); SMm=dict(E=1.4493,A=1.963e3,K=5.264e6,a=.3892,b=.1460,c=.7011)
def LS(m,C,s=.97):
    A=m['A']*(1-s)**m['b'];a,c,K=m['a'],m['c'],m['K'];F=(a*A*C**c/(c*K))**(1/(a+c));return m['E']+A/F**a+K/(C/F)**c
def s15(b):
    x0,x1,y0,y1=130,760,780,290; X=lambda e:x0+(e-19)/3*(x1-x0); Y=lambda v:y0-(v-1.57)/(2.27-1.57)*(y0-y1); z=cue(0,"so let's"); Q=lambda m,e:LS(m,10**e)
    with al(ez(.1)): line([(x0,y1-20),(x0,y0),(x1,y0)],LINE,4); text(x0,y1-45,'error',42,MUT,2); text((x0+x1)/2,y0+60,'computing for training',42,MUT,2,an='c')
    for m,c,t in((BM,B_,.3),(SMm,R_,1.0)): curve([(X(19+3*i/40),Y(Q(m,19+3*i/40))) for i in range(41)],c,t,1.8,7,[14,10] if c==B_ else None)
    label(330,330,'normal',.8,'blue',46,'l'); label(330,390,'SMELT',1.6,'red',46,'l')
    a,b_=20.80,21.20; vt=Q(BM,a); vb=Q(SMm,b_); U=lambda e:930+(e-a)/(b_-a)*860; V=lambda v:300+(vt-v)/(vt-vb)*430
    with al(ez(z)): box(X(21)-26,Y(1.71)-28,52,56,None,INK,4,6); box(900,205,920,590,NEU,INK,3,14)
    for m,c,t,d in((BM,B_,z+.4,[16,11]),(SMm,R_,z+.8,None)): line([(U(a+(b_-a)*i/20),V(Q(m,a+(b_-a)*i/20))) for i in range(21)],c,10,ez(t,1.2),False,d)
    v=Q(SMm,21); e=21.0
    while Q(BM,e)>v: e+=.0005
    s=cue(1,'Follow'); g=cue(1,'one seventh'); line([(U(e),V(v)),(U(21)+6,V(v))],INK,9,ez(s+.2,1.2),True); run([(U(e),V(v)),(U(21)+6,V(v))],s+1.8,2,1.4,.4,TX['yellow'],15)
    label(1360,865,'same error, 14.7% less computing',g-.4,'green',50,w=920); w=cue(2,'the saving'); label(1360,270,'bigger budget, bigger saving',w,'yellow',46,w=800); run([(930,760),(1790,760)],w+.5,2,2.2)
    note('Curves drawn from the paper’s fitted formula at 97% sparsity. The zoom is around 10^21 operations. In the range they measured, the saving is 6.8 to 18%.',935)
def s16(b):
    for i,(n,k,w) in enumerate((('free answers',96,'every single'),('22 mixed tasks',83,'most of'))):
        x=90+i*900; t=.1 if i==0 else cue(0,'On a broad'); tw=cue(0,'SMELT wins' if i==0 else 'it wins')
        with al(ez(t)): box(x,205,840,390,NEU,LINE,3,16); text(x+40,268,n,48,INK,1)
        for j in range(96):
            with al(ez(t+.2)): box(x+40+(j%16)*48,295+(j//16)*36,42,30,P['gray'][0],None,0,4)
            if j<k:
                with al(ez(tw+j*.018,.25)): box(x+40+(j%16)*48,295+(j//16)*36,42,30,R_,None,0,4)
        label(x+420,572,f'{k} of {96}',cue(0,w),'red',50)
    t=b[1]; u=cue(1,'more than'); g=cue(1,'that extra'); label(500,695,'expected',t+.3,'gray',46,'r'); label(500,805,'measured',u,'red',46,'r')
    with al(ez(t+.4)): box(530,645,520*ez(t+.5,.9),76,GRB,None,0,8)
    with al(ez(u)): box(530,755,520*ez(u,.7)+(140+140*ez(g+.6,1.6))*ez(u+.6,.6),76,R_,None,0,8)
    with al(ez(u+.8)): box(1050,755,140+140*ez(g+.6,1.6),76,None,TX['green'],6,8)
    label(1370,808,'the extra',u+1,'green',48,'l'); run([(530,875),(1330,875)],cue(1,'So where')-.4,1,2.0)
    note('Colored squares: pairs won by SMELT. Tests: DCLM Completion and DCLM Core. The two bars below only sketch the idea.',935)
def s17(b):
    D=[('Code',20.4,.4),('Finance',16.8,cue(0,'Finance')),('Math and science',16.6,cue(0,'math')),('Knowledge',14.9,cue(0,'Web pages')-.5),('Web pages',14.8,cue(0,'Web pages'))]
    label(90,250,'computing saved',.1,'gray',46,'l')
    for i,(n,v,t) in enumerate(D):
        y=275+i*118
        with al(ez(t)): text(470,y+62,n,46,INK,1,an='r'); box(500,y+8,v*36*ez(t,1),84,R_ if i==0 else P['red'][0],R_,3,8)
        label(500+v*36+24,y+66,f'{v}%',t+.6,sz=48,an='l')
    a,c=cue(1,'Code has'),cue(1,'web text'); codecard(1500,250,300,230,a,'red'); label(1650,540,'strict rules',a+.3,'red',46,w=380); page(1500,600,300,210,c,'gray',5); label(1650,870,'looser',c+.3,'gray',46,w=380)
    run([(500,890),(1400,890)],cue(0,'but they'),1,1.8); run([(500,890),(1400,890)],cue(1,"One more"),1,2.2); note('At a training budget of 10^21 operations and 95% sparsity.',935)
def s18(b):
    L_=cue(0,'Long texts'); 
    for i,(h,n,t) in enumerate(((1,'short',.1),(1.52,'long',L_))):
        x=260+i*300; hh=270*h
        with al(ez(t)): box(x-100,770-hh*ez(t,1.2),200,hh*ez(t,1.2),P['yellow'][0] if i==0 else P['yellow'][1],P['yellow'][1],3,8)
        label(x,835,n,t,sz=48); label(x,770-hh-26,('1×','1.5×')[i],(t+.8) if i==0 else cue(0,'one and a'),'yellow',52)
    line([(130,772),(690,772)],LINE,4,ez(.1)); label(410,250,'gain by text length',.2,'gray',44)
    if G_()<b[1]: run([(180,880),(640,880)],cue(0,'as much'),1,2.0)
    pts=[(0,30.3,31.2,'0'),(1,37.1,39.0,'1'),(2,39.3,40.8,'2'),(3,40.4,42.2,'4'),(4,41.1,43.0,'8')]; x0,y0=950,770; X=lambda k:x0+70+k*185; Y=lambda v:y0-(v-28)/16*460; t=b[1]
    with al(ez(t)):
        line([(x0,330),(x0,y0),(1810,y0)],LINE,4); text(1380,890,'solved examples',42,MUT,2,an='c'); text(x0,290,'right answers',42,MUT,2)
        for k,p in enumerate(pts): text(X(k),y0+46,p[3],36,INK,1,an='c')
    for j,c,q in((1,B_,.4),(2,R_,1.2)): curve([(X(p[0]),Y(p[j])) for p in pts],c,t+q,2.2,8,[14,10] if j==1 else None)
    label(X(4)+20,Y(43)-28,'SMELT',t+2.6,'red',46,'r'); label(X(4)+20,Y(41.1)+62,'normal',t+2.2,'blue',46,'r')
    w=cue(1,'With just'); 
    for k,s,q in((0,'+0.9',w+.2),(1,'+1.9',cue(1,'about doubles'))):
        line([(X(k),Y(pts[k][1])),(X(k),Y(pts[k][2]))],TX['green'],10,ez(q,.4)); label(X(k)+(30 if k==0 else 34),Y(pts[k][1])+(24 if k==0 else 48),s,q,'green',50,'l')
    run([(X(0),Y(30.7)),(X(1),Y(38)),(X(2),Y(40)),(X(4),Y(42))],cue(1,'Why would'),1,2.4); note('Left: average gain of the four longest and four shortest length groups. Right: values read off Figure 11b.',935)
def s19(b):
    A={3,17,25,38,46,59,71,88}; B2={17,46,71,8,30,52,64,93}; q=cue(0,'does the router'); k=cue(1,'two or three'); o=cue(1,'The others')
    for v,(S_,t,n,c,x) in enumerate(((A,.1,'first visit','blue',90),(B2,q,'second visit','red',1000))):
        label(x+415,255,n,t,c,50)
        for i in range(96):
            X,Y=x+(i%16)*52,290+(i//16)*72
            with al(ez(t)): box(X,Y,44,60,P['gray'][0],LINE,2,6)
            if i in S_:
                with al(ez(t+.5+(i%16)*.08)): box(X,Y,44,60,P[c][1],None,0,6)
            if i in(17,46,71):
                with al(ez(k)): box(X-5,Y-5,54,70,None,TX['green'],7,8)
    label(505,790,'8 experts',.8,'blue',46); label(1415,790,'8 experts',q+.8,'red',46)
    label(960,870,'2 or 3 stay the same',k,'green',50); run([(1000,745),(1830,745)],q+1.8,1,2.6); run([(1000,745),(1830,745)],o,1,1.8); run([(90,745),(1830,745)],cue(1,"You might")+.2,1,2.2)
    note('The positions are only an example. With few experts to choose from, nearly all eight stay the same.',935)
def s20(b):
    O=(260,790); line([(200,790),(1000,790)],LINE,3,ez(.1)); line([(260,850),(260,250)],LINE,3,ez(.1))
    a=(620,590); line([O,a],B_,16,ez(.2,1),True); label(650,680,'first visit',.8,'blue',48,'l'); u=cue(0,'the layer adds'); e_=(870,330); line([O,e_],R_,16,ez(u,1.2),True); label(840,300,'second visit',u+.5,'red',48,'r')
    v=cue(0,'And it pushes'); run([O,a],v-.2,1,1.4,.3,TX['blue'],16); run([O,e_],v+1.3,1,1.4,.3,TX['red'],16)
    label(1110,290,'same direction?',v,sz=48,an='l',w=700)
    for i,(n,x,c,tt) in enumerate((('same layer, two visits',.56,'red',cue(0,'similar')),('different layers',.16,'gray',cue(0,'similar')+1.4))):
        Y=330+i*170
        with al(ez(tt)): text(1110,Y+44,n,44,TX[c],1); box(1110,Y+62,900*ez(tt,1)*x,76,P[c][1],None,0,8)
        label(1110+900*x+24,Y+118,str(x),tt+.6,sz=50,an='l')
    s=cue(1,'It makes'); label(1110,790,'makes it stronger',s,'green',54,'l',700); run([O,a,e_] if False else [O,e_],cue(1,"doesn't erase"),1,1.8); run([(1110,850),(1800,850)],cue(1,"The authors"),1,1.8)
    note('1 means exactly the same direction, 0 means unrelated. Averages in the largest model. The arrows are a sketch.',935)
def s21(b):
    W_=['the','old','bridge','was','closed','because','it']; m=cue(0,'Where it looks'); u=cue(1,'What it takes'); a=cue(0,'Attention'); X=lambda i:465+i*205
    for i,w in enumerate(W_):
        with al(ez(.1+i*.12)): box(370+i*205,390,190,100,P['gray'][0],LINE,3,10); text(X(i),454,w,40,INK,1,an='c')
    label(90,330,'first visit',a-.2,'blue',46,'l',270); label(90,570,'second visit',m,'red',46,'l',270)
    for k,i in enumerate((2,4)):
        path([(1695,384),(1695,315-k*0),(X(i),315),(X(i),382)],a+k*.5,P['blue'][1],8); path([(1695,496),(1695,565),(X(i),565),(X(i),498)],m+k*.5,P['red'][1],8)
    for i,(n,q,c,t) in enumerate((('where to look',.91,'green',m+1.4),('what to take',.7,'yellow',u))):
        x=370+i*730
        with al(ez(t)): text(x,725,n,48,TX[c],1); box(x,750,640,90,P[c][0],P[c][1],3,8); box(x,750,640*q*ez(t+.2,1),90,P[c][1],None,0,8)
    label(90,812,'how alike',m+1.4,MUT,46,'l',270); p=cue(1,'And one')
    with al(ez(p)): box(360,380,210,120,None,TX['orange'],7,14)
    run([(1695,245),(465,245),(465,370)],p+.4,1,2.6,.4,TX['orange']); note('The sentence is an example. Measured in all models: where to look 0.89 to 0.93, what to take 0.65 to 0.74. 1 = the same.',935)
def s22(b):
    ex=['( [ ] )','{ ( ) }','[ ( ) ]','< { } >']; t=cue(0,'four solved')
    with al(ez(.1)): box(90,225,170,130,P['gray'][0],GRB,4,10); text(175,306,'first',46,INK,1,an='c')
    with al(ez(.3)): [box(290+i*286,225,266,130,None,LINE,2,10) for i in range(4)]; box(1450,225,370,130,None,LINE,2,10)
    run([(100,380),(1810,380)],1.2,2,2.6) if G_()<t else None
    with al(ez(cue(0,'close brackets'))): box(1450,225,370,130,NEU,INK,3,10); text(1635,308,'( [ < … ?',50,INK,1,an='c')
    for i,s in enumerate(ex):
        with al(ez(t+i*.3)): box(290+i*286,225,266,130,P['orange'][0],P['orange'][1],3,10); text(423+i*286,308,s,50,INK,1,an='c')
    label(852,415,'solved examples',t+1,'orange',46)
    for r,(n,c,f,e_,tf,te) in enumerate((('first visit','blue',.60,.24,cue(1,'looks mostly'),cue(1,'It says')),('second visit','red',.02,.85,cue(2,'the sink'),cue(2,'Now it')))):
        Y=460+r*215; tt=b[r+1]; label(90,Y+100,n,tt,c,48,'l')
        for k,(fr,cc,q,s) in enumerate(((f,GRB,tf,'first'),(e_,P['orange'][1],te,'examples'))):
            with al(ez(q)): text(640,Y+44+k*84,s,42,MUT if k==0 else TX['orange'],2,an='r'); box(670,Y+k*84,900*fr*ez(q,.9),66,cc,None,0,6)
            label(670+900*fr+20,Y+50+k*84,f'{round(fr*100)}%',q+.6,sz=48,an='l')
    label(1390,510,'attention sink',cue(1,'attention sink'),'yellow',52,'l',440)
    if G_()<b[2]-.2: run([(175,440),(175,375)],cue(1,'It says')+.8,3,1.0)
    run([(300,440),(1420,440)],cue(2,'where the')-.2,2,2.0) if G_()>b[2] else None
    note('Largest model size, average over three brackets to fill in. The brackets above are examples.',935)
def s23(b):
    R=random.Random(4); A=[[min(1,max(.1,R.gauss(.62,.2))) for _ in range(18)] for _ in range(10)]
    for v,(n,t,k,x) in enumerate((('first visit',.1,1,90),('second visit',cue(0,'the second visit'),.3,640))):
        label(x+243,250,n,t,'blue' if v==0 else 'red',48)
        for i in range(10):
            for j in range(18):
                with al(ez(t+j*.09)): box(x+j*27,280+i*44,24,40,mix('#1B1F27','#F2D16B',A[i][j]*k),None,0,3)
    label(610,790,'bright: looks at the first piece',.6,'yellow',46,w=1000); label(610,860,'each square: one part of the attention',cue(0,'in nearly'),'gray',44,w=1000)
    t=b[1]; x0,y0=1260,640; s=cue(1,'stronger')-.6; v=cue(1,'The second visit')
    with al(ez(t-.1)): line([(x0,310),(x0,y0),(1810,y0)],LINE,4); text(1535,y0+56,'later layers',42,MUT,2,an='c'); text(x0+10,280,'strength of the sink',42,MUT,2)
    curve([(x0+20+i*27,y0-30-7*i-i*i*.35) for i in range(20)],B_,s,1.8,9); label(1300,420,'normal',s+1,'blue',48,'l')
    curve([(x0+20+i*27,y0-22-5*math.sin(i*.7)) for i in range(5,15)],R_,v,1.6,9); label(1535,770,'second visit: low',v+.6,'red',48,w=600)
    run([(1270,840),(1800,840)],cue(1,'The authors')-1,2,2.0)
    if G_()<b[1]: run([(90,745),(1126,745)],cue(0,'in nearly')+1,1,1.6)
    note('Both pictures are sketches of the paper’s heat maps and curves.',935)
def s24(b):
    limits([('Found on small models','Larger ones might prefer another loop.',.1,'yellow'),('Computing is matched, time is not','Running layers one after another may be slower on real hardware.',cue(1,'not the time')-1,'orange'),('Why it helps is still open','The measurements describe what changes.',cue(1,'exactly why'),'purple')])
    run([(140,440),(1790,440)] if False else [(136,425),(1700,425)],cue(0,'Larger ones')+.4,1,2.2)
def s25(b):
    n=cue(0,'narrower'); dq=100*ez(n,.8); Y=stack(330,860,420,12,.1,40,10,range(3,9),dq); m=cue(0,'middle half'); loop_(330,Y,m)
    for i,(s,c,t) in enumerate((('middle half, twice','red',m),('narrower layers','yellow',n),('more experts','green',cue(0,'adds experts')))): bx(860,235+i*150,500,120,s,c,48,None,t)
    t=b[1]; label(1610,390,'similar cost',t,sz=50,w=460); label(1610,470,'fewer errors',cue(1,'fewer'),'green',54,w=460)
    run(lp(330,Y,500),cue(1,"It's as if"),1,4); label(1330,800,'arxiv.org/abs/2609.01343',cue(1,"It's as if")+1,TEAL,46)
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s04': [(90, 510, 1044, 0, 0, 2.0)], 's05': [(130, 862, 1070, 0, 1, 0.4)], 's23': [(90, 890, 1642, 0, 1, 10.5)], 's24': [(90, 723, 1740, 0, 1, 6.6)]}
moves(globals(),MOVE)
