import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('red','#43231F','#F06C5B','#FF9A8C'); color('blue','#22264F','#7B86E8','#AEB6FF')   # blue = the paper's indigo: twins and LoopTitan-Base. red = the loop. gray = normal model
CH=['1 Introduction','2 The twin','3 Equal cost','4 The halving','5 More computing','6–7 LoopTitan','9 Discussion']
kit.SEC={0:'#DDE1E8',1:TX['blue'],2:TX['red'],3:TX['yellow'],4:TX['green'],5:TX['blue'],6:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Four changes at once'),'s02':(0,'Section 1','Which change did it?'),'s03':(1,'Section 2.1','The recipe, step by step'),'s04':(1,'Section 2.2','A twin without the loop'),'s05':(0,'Section 1','A model with experts'),
's06':(2,'Section 3','What each step brings'),'s07':(2,'Section 3','Is that just noise?'),'s08':(4,'Section 5','Experts can be traded for layers'),'s09':(3,'Section 4','Halving is a slower learning rate'),'s10':(3,'Section 4','Uneven and even steps'),'s11':(3,'Section 4','With Muon'),'s12':(2,'Section 3','Longer and larger'),
's13':(4,'Section 5','What if it may cost more?'),'s14':(4,'Section 5','The deeper twin'),'s15':(4,'Section 5','Or just read more'),'s16':(5,'Section 6','The biggest change'),'s17':(5,'Section 6','LoopTitan-Base'),'s19':(6,'Section 9','Three tips'),'s20':(6,'Section 9','What stays open'),'s21':(6,'Section 10','In short')}
FIG={'s05':'Figure 2a','s03':'Figure 1','s04':'Figure 2a','s06':'Figure 1','s09':'Proposition 1','s10':'Table C3','s07':'Section 2.4','s11':'Figure 1, Section 3','s12':'Table 1','s13':'Figure 4','s14':'Figures 2b, 4','s15':'Figure 4','s16':'Figure 5a','s17':'Figure 5b'}
G_=lambda:kit.G.T
def glow(x,y,w,h,t,c='yellow'):
    with al(ez(t)): box(x,y,w,h,None,TX[c],5,14)
PT='In thousandths of a bit per byte. One of them is about 0.1% of the error.'
def vbars(x,y,n,h,w,g,c,t,dots=0,every=.04):
    "layers as standing bars, left to right, as in the paper's figures"
    for i in range(n):
        with al(ez(t+i*every,.25)):
            box(x+i*(w+g),y-h,w,h,P[c][0],P[c][1],3,4)
            for k in range(dots): dot(x+i*(w+g)+w/2,y-h+(k+.5)*h/dots,min(4.5,w*.18),TX[c])
    return x+n*(w+g)-g
def arc(x0,x1,y,t,c='red',s='×2'):
    path([(x1,y),(x1,y-42),(x0,y-42),(x0,y-4)],t,P[c][1],6); label((x0+x1)/2,y-58,s,t+.2,c,40)
def s00(b):
    title_slide(b[0],['LoopTitan'],['What Does Parameter Revisit Buy','a Mixture-of-Experts?'],'Tian, Lu, Wu, Zou, Hu, Wang, Sun','Phase 1 technical report  ·  November 2026',[('Paper','arxiv.org/abs/2611.34821'),('Code','github.com/datamllab/LoopTitan')])
    for i in range(12):
        k=P['red' if 3<=i<9 else 'gray']; box(1450,800-i*50,330,40,k[0],k[1],3,6)
    line([(1440,370),(1385,370),(1385,620),(1436,620)],P['red'][1],8,1,True); text(1370,520,'?',90,TX['red'],1,an='r')
def s01(b):
    stack(180,800,360,12,.1,36,10,c='gray',every=.12); label(360,870,'normal model',.5,'gray',40); t=cue(0,'run the middle')
    Y=stack(740,800,300,12,cue(0,'Some newer'),36,10,range(3,9),c='gray'); loopback(740,Y[8],Y[3],t); label(890,870,'looped: lower error',cue(0,'this helps'),'red',40); label(620,222,'about the same cost',cue(0,'the cost'),'green',40); L=[(730,Y[8]),(680,Y[8]),(680,Y[3]),(730,Y[3])]; pulse(L,t+1.2,t+3.4,TX['yellow'],13); h=cue(0,'Several'); pulse(L,h+.2,h+2.6,TX['yellow'],13); h=cue(0,'even when'); pulse([(360,790),(360,240)],h,h+2.4,TX['green'],13); pulse([(890,790),(890,240)],h,h+2.4,TX['green'],13)
    for i,(s,c,w) in enumerate((('deeper and thinner','blue','deeper'),('parts spread differently','blue','Its parts'),('some results halved','yellow','Some results'),('layers used twice','red','And layers'))): bx(1180,215+i*155,640,130,s,c,46,None,cue(1,w))
    u=cue(1,"We don't"); label(1500,890,'which one helps?',u,'yellow',46); [glow(1172,207+i*155,656,146,u+.4+i*.35) for i in range(4)]
    pulse(L,b[1]-2.3,b[1]+.3,TX['yellow'],13)
def cake(x,y,t,c4):
    "a cake; c4: the four changes as colours, None = left out"
    with al(ez(t)):
        box(x-190,y+170,380,16,'#8A919C',None,0,8)
        for k in range(3): box(x-150,y+110-k*62,300,58,'#B98556' if k!=1 else '#D3A06C',None,0,10)
        box(x-160,y-48,320,50,'#F3E3D0',None,0,18); [box(x-130+k*66,y-20,30,34+14*(k%2),'#F3E3D0',None,0,14) for k in range(5)]
        for k,c in enumerate(c4):
            if c: dot(x-105+k*70,y-66,24,P[c][1])
def card4(x,y,t,names,cs,out=None,every=.35):
    with al(ez(t)): box(x,y,400,400,NEU,LINE,3,16)
    for k,(n,c) in enumerate(zip(names,cs)):
        with al(ez(t+.3+k*every)): dot(x+50,y+62+k*92,18,P[c][1]); text(x+90,y+76+k*92,n,42,TX[c],1)
    if out is not None: line([(x+30,y+62+3*92),(x+370,y+62+3*92)],INK,6,ez(out,.5))
def s02(b):
    C4=['blue','blue','yellow','red']; e=cue(1,'except'); h=cue(2,'The authors do')+.9; N=['change 1','change 2','change 3','change 4' if G_()<h else 'the loop']
    card4(110,250,.1,N,C4,None,.5); cake(710,440,cue(0,'it tastes'),C4); label(710,700,'better',cue(0,'better'),'green',50)
    if G_()>b[1]-.05: card4(1000,250,b[1],N,C4,e,.3); cake(1610,440,e+.9,C4[:3]+[None]); label(1610,700,'just as good?',cue(1,'If it'),'yellow',50)
    z=cue(0,'Which change'); 
    if G_()<b[1]-.05: [glow(130,250+22+k*92,360,80,z+k*.4) for k in range(4)]
    glow(130,250+22+3*92,360,80,h,'red'); label(960,850,'what does the loop bring?',cue(2,'What does it'),'yellow',52); z=cue(2,'But first'); pulse([(300,790),(1620,790)],z,z+2.6,TX['yellow'],14)
    q=cue(1,'If it'); pulse([(710,760),(1610,760)],q+.5,q+3,TX['yellow'],14)
def s03(b):
    R=[('normal model',.1,12,34,'gray',0),('1  new shape',b[1],18,28,'blue',1),('2  layout, halving',b[2],18,28,'blue',2),('3  the loop',cue(3,'the loop'),12,28,'red',3)]
    for i,(n,t,k,w,c,m) in enumerate(R):
        y=320+i*182; label(90,y-20,n,t,c,42,'l',480)
        if m<2: vbars(620,y,k,84 if m==0 else 70,w,8,c,t+.4,every=.2 if m==0 else .08)
        else:
            mid=12 if m==2 else 6; o=6; h=cue(2,'And what') if m==2 else t+.5; a=vbars(620,y,3,70,w,o,'blue',t+.3); z=vbars(a+24,y,mid,70,w,o,'red' if m==3 else 'blue' if G_()<h else 'yellow',t+.5); vbars(z+24,y,3,70,w,o,'blue',t+.7)
            if m==2: label((a+24+z)/2,y-86,'× ½',h,'yellow',42)
            else:
                path([(z-14,y-74),(z-14,y-100),(a+40,y-100),(a+40,y-76)],t+.9,P['red'][1],6); label(z+100,y-86,'× 2',t+1.2,'red',42)
    label(1480,295,'12 layers',.6,'gray',40,'l',360); label(1480,477,'18 thinner layers',cue(1,'18 layers'),'blue',40,'l',360); label(1480,841,'stores 12, runs 18',cue(3,'the loop')+1.6,'red',40,'l',360)
    z=cue(3,"To judge"); glow(600,548,860,150,z); q=cue(0,'Then they'); pulse([(620,278),(1120,278)],3,q+.2,TX['yellow'],13); u=cue(0,'the best known')
    if G_()<b[1]-.05: label(620,560,'the recipe',u,'yellow',54,'l'); [bx(620+i*250,610,220,130,f'step {i+1}',('blue','yellow','red')[i],44,None,cue(0,'one step')-.6+i*.5) for i in range(3)]
    q=cue(1,'but they'); pulse([(620,467),(1260,467)],q,q+2.8,INK,12); q=b[2]+1.6; h2=cue(2,'And what'); pulse([(620,650),(1260,650)],q,q+2.2,INK,12); pulse([(740,650),(1150,650)],h2+1.2,h2+3.6,INK,12); pulse([(740,650),(1150,650)],b[3]-1.2,b[3]+.6,INK,12)
def s04(b):
    def row(y,n,mid,dots,c,t,loop):
        label(90,y-80,n,t,c,46,'l',330); a=vbars(440,y,3,170,40,8,'gray',t,11); z=vbars(a+36,y,mid,170,40,8,c,t+.2,dots,.1); vbars(z+36,y,3,170,40,8,'gray',t+.4,11)
        if loop: arc(a+56,z-20,y-176,cue(1,'and runs'))
        return a+36,z
    if G_()>b[1]-.05: A=row(480,'looped',6,11,'red',b[1]+.1,True); label(1440,400,'6 × 88 experts',cue(1,'six middle')+.6,'red',44,'l',400)
    B=row(780,'the twin',12,5,'blue',.2,False)
    label(1440,690,'12 × 44 experts',cue(1,'only half'),'blue',44,'l',400); g=cue(1,'twelve middle'); glow(B[0]-14,600,B[1]-B[0]+28,190,g,'blue') if G_()<b[2]-.05 else None
    label(1440,465,'= 528',cue(2,'the same number'),'red',52,'l'); label(1440,755,'= 528',cue(2,'the same number')+.6,'blue',52,'l')
    label(960,870,'only the loop is different',cue(2,'Only the'),'green',48)
    z=cue(2,'Who does'); pulse([(440,395),(1400,395)],z,z+2.4,TX['yellow'],14); pulse([(440,695),(1400,695)],z,z+2.4,TX['yellow'],14)
    note('Each dot stands for about eight experts. Only the middle layers differ.')
def s05(b):
    label(90,265,'one layer, 64 experts',.1,'blue',46,'l'); t=cue(0,'many small'); u=cue(0,'And every'); LIT={5,12,22,27,38,41,51,58}
    for k in range(64):
        i,j=k//16,k%16
        with al(ez(t+k*.02,.3)): x,y=520+j*80,320+i*80; on=ez(u+.8+(sorted(LIT).index(k)*.12 if k in LIT else 0)) if k in LIT else 0; box(x,y,66,66,mix(P['blue'][0],TX['yellow'],on),mix(P['blue'][1],TX['yellow'],on),3,8)
    bx(110,430,230,100,'word','yellow',50,None,u); arrow((355,480),(500,480),u+.4,TX['yellow'],7); label(1150,700,'8 experts per word',u+1.4,'yellow',44)
    v=cue(1,'store a lot'); w=cue(1,'and still'); label(500,790,'stored',v,'blue',42,'r'); box(520,752,1270*ez(v+.2,.8),52,P['blue'][1],None,0,8); label(500,870,'computed with',w,'yellow',42,'r'); box(520,832,195*ez(w+.2,.8),52,TX['yellow'],None,0,8); z=cue(1,'How do'); pulse([(520,665),(1790,665)],z,z+2.4,INK,14)
    note('In the normal model. The model stores 1.3 billion weights, and uses 0.2 billion of them for each word.')
def fall(items,mx,y0=300,x0=1500,W=1000,gap=140):
    "waterfall to the left: (name, change, color, t)"
    s=0; k=W/mx
    with al(ez(.1)): line([(x0,y0-50),(x0,y0+gap*len(items)-20)],LINE,4); text(x0,y0-70,'normal model',30,MUT,2,an='c'); text(x0-W/2-40,y0-70,'← lower error',30,MUT,2,an='c')
    for i,(n,v,c,t) in enumerate(items):
        y=y0+i*gap; a=x0+s*k; s+=v; z=x0+s*k; q=ez(t,.9)
        with al(ez(t)): text(90,y+55,n,40,TX[c],1)
        if q>0: box(min(a,lerp(a,z,q)),y+8,max(4,abs(lerp(a,z,q)-a)),70,P[c][1],None,0,6)
        with al(ez(t+.5)): text((min(a,z)-18) if v<0 else max(a,z)+18,y+60,f'{v:+.1f}'.replace('-','−'),46,TX[c],1,an='r' if v<0 else 'l')
        if i<len(items)-1: line([(z,y+78),(z,y+gap+8)],LINE,3,ez(t+.8))
    return x0+s*k
def s06(b):
    if G_()<b[1]-.05:
        with al(1):
            for i,(q,w) in enumerate((('The','gray'),('boat','gray'),('is','gray'),('on','gray'),('the','gray'),('?','yellow'))): bx(130+i*280,300,250,120,q,w,54,None,.1+i*.15)
            t=cue(0,'So lower'); a=cue(0,'how badly'); label(130,590,'river: 60%',a,'green',50,'l'); label(130,730,'table: 5%',a+.8,'gray',50,'l'); box(480,545,1200*.6*ez(a+.2),62,P['green'][1],None,0,8); box(480,685,1200*.05*ez(a+1),62,P['gray'][1],None,0,8); label(960,860,'good guess = low error',t,'yellow',48)
        t=cue(0,'So lower'); pulse([(480,576),(1200,576)],t+1,t+3.4,INK,13)
        note('A made-up example.'); return
    z=fall([('new shape',-4.5,'blue',b[1]+.2),('layout, halving',-2.6,'yellow',cue(2,'The expert')),('the loop',.7,'red',cue(2,'Then comes'))],8,300)
    t=cue(3,'already'); label(960,790,'the twin already has the whole gain',t,'blue',50); [glow(80,298+i*140,1500,88,cue(3,'without any')+i*.5,'blue') for i in(0,1)]; u=cue(3,"But a small"); pulse([(1500,623),(550,623)],b[3]-1,b[3]+1.4,INK,13); glow(80,578,1500,88,u,'yellow')
    pulse([(1500,343),(960,343),(960,483),(630,483)],b[3]-.2,b[3]+2.2,INK,13) if G_()>b[1] else None; u=cue(3,"But a small"); [pulse([(1300,623),(640,623)],x,x+2.2,INK,13) for x in(u-2.6,u+.9)] if G_()>b[2] else None
    note(PT+' Trained with AdamW.')
def s07(b):
    xs=[-1.9,-1.2,-.6,-.2,.3,.8,1.3,1.8]; X=lambda v:960+v*300
    with al(ez(.1)): line([(200,560),(1720,560)],LINE,4); text(200,680,'lower error',38,MUT,2); text(1720,680,'higher error',38,MUT,2,an='r')
    a=cue(0,'Train the')
    for i,v in enumerate(xs):
        with al(ez(a+i*.55)): dot(X(v),560-88-(i*37%3)*56,26,P['gray'][1])
    label(960,270,'the same model, other random starts',a,'gray',46)
    t=cue(0,"That's noise"); 
    with al(ez(t)): box(X(-2.1),515,X(2.1)-X(-2.1),90,None,YL,6,12)
    label(960,680,'noise',t,'yellow',50); u=cue(1,'The change')
    with al(ez(u)): dot(X(.7),560,34,P['red'][1])
    label(X(.7),760,'the loop',u,'red',50); v=cue(1,'So the loop'); label(960,860,'no measurable difference',v,INK,50); pulse([(X(-2),560),(X(2),560)],v+.6,v+3,INK,12); z=cue(1,"The authors"); glow(X(.7)-125,708,250,74,v,'red')
    label(1640,270,'more training?',z,'yellow',50,w=360); pulse([(1500,310),(1780,310)],z+.8,z+3.2,TX['yellow'],13)
    note('The gray dots are a sketch. The box is 2.1 wide on each side, the loop is at +0.7. AdamW, three random starts each.')
def s08(b):
    two(('model without experts','gray',.1),('mixture of experts','blue',b[1] if G_()>b[1]-.05 else 99)); t=cue(0,'More layers')
    for i in range(10):
        with al(ez(.4+i*.1 if i<6 else t+(i-6)*.25)): box(180,750-i*42,400,32,P['gray'][1] if i<6 else P['yellow'][1],None,0,5)
    label(765,470,'more layers',t,INK,40,w=310); label(765,530,'= more weights',t+.7,'yellow',40,w=310); label(765,660,'a loop',cue(0,'A loop'),'red',40,w=310); label(765,715,'avoids that',cue(0,'A loop')+.4,'red',40,w=310); w=cue(0,'every word'); pulse([(380,770),(380,520)],w-.4,w+2,TX['yellow'],13)
    s=cue(1,'and spreads'); q=ez(s,1.6); z=cue(1,"Still, the")
    for k in range(48):
        r0,c0=k//12,k%12; r1,c1=k//6,k%6; x=lerp(1080+c0*56,1160+c1*82,q); y=lerp(400+r0*82,330+r1*52,q)
        with al(ez(b[1]+.4+k*.03)): box(x,y,lerp(46,68,q),lerp(66,40,q),P['blue'][0],P['blue'][1],3,6)
    label(1405,800,'4 layers of 12 experts',cue(1,'the experts it has')-.6,'blue',44) if G_()<s+.3 else label(1405,800,'8 layers of 6 experts',s+.6,'blue',44); pulse([(1405,750),(1405,330)],z,z+2.6,TX['yellow'],14)
    note('A simplified picture. The numbers of layers and experts are only an example.')
def s09(b):
    k=cue(0,'learning more'); 
    label(960,262,'halving  =  half the learning rate',k,'yellow',50); label(960,560,'why does halving help?',.1,INK,64) if G_()<k-.3 else None
    for r,(n,c,t,u,a1,a2) in enumerate((('halve the result','yellow',b[1],cue(1,'Now a training'),'4','4.2'),('halve the step','blue',b[2],cue(2,'and take'),'2','2.1'))):
        y=330+r*270
        if G_()<t-.05: continue
        label(90,y+80,n,t,c,44,'l',330); bx(450,y,280,130,'weight '+a1,c,42,None,t+.3)
        arrow((745,y+65),(875,y+65),u,TX[c]); label(810,y+35,'+0.2' if r==0 else '+0.1',u+.2,c,40,w=140); bx(890,y,280,130,'weight '+a2,c,42,None,u+.6)
        v=cue(1,'only half') if r==0 else cue(2,'The result is'); arrow((1185,y+65),(1335,y+65),v-.3); label(1260,y+35,'× ½' if r==0 else 'as it is',v-.3,c,38,w=170); bx(1350,y,400,130,'result 2.1','green',50,None,v)
    label(960,870,'no loop needed',cue(2,'with no loop'),'green',50); z=cue(2,'So why'); pulse([(450,395),(1750,395)],z,z+2.8,INK,14); pulse([(450,665),(1750,665)],z,z+2.8,INK,14)
    if G_()<b[1]-.05: pulse([(560,320),(1360,320)],k+.3,k+2.4,INK,13)
    note('The numbers are only an example. The proof also halves the starting value and adjusts the weight decay.')
def s10(b):
    two(('AdamW','yellow',.1),('Muon','green',b[1])) if G_()>b[1]-.05 else two(('AdamW','yellow',.1),('Muon','green',99))
    A=[1,.55,.9,.5,.75,1.0]; h=cue(0,'halving helps'); f=cue(0,'Some layers')
    for i,v in enumerate(A):
        x=170+i*122; t=cue(0,'takes uneven')+i*.15; s=ez(h+.1*i,.9) if i in(0,2,5) else 0
        with al(ez(t)): box(x,700-340*v*(1-.45*s),90,340*v*(1-.45*s),mix(P['yellow'][1],P['red'][1],ez(f)*(1-s) if i in(0,2,5) else 0),None,0,6)
        with al(ez(cue(1,'keeps the')+i*.1)): box(x+890,500,90,200,P['green'][1],None,0,6)
    label(515,755,'step size of each layer',.4,'gray',38); label(1405,755,'step size of each layer',cue(1,'keeps the'),'gray',38); label(515,815,'too fast?',f,'red',44) if G_()<h else label(515,815,'halving slows them down',h,'yellow',44,w=780); z=cue(1,'Then halving'); label(1405,815,'halving should bring nothing',z,'green',44,w=780); u=cue(1,"They tested"); glow(1040,768,730,66,u)
    note('Sketched bars. Measured: AdamW’s steps differ by up to 2 times, Muon’s by at most 1.06 times. Why this helps is the authors’ hypothesis.')
def s11(b):
    fall([('new shape',-3.0,'blue',.4),('layout, halving',-.8,'yellow',cue(0,'the halving')),('the loop',.6,'red',cue(0,'the halving')+1.6)],8,300)
    t=cue(0,'And the whole'); label(90,790,'whole recipe',t,INK,44,'l'); label(700,790,'AdamW',t+.2,'gray',40,'r'); box(720,750,6.3*120*ez(t+.3,.8),52,P['gray'][1],None,0,6); label(740+6.3*120,792,'6.3',t+.8,'gray',44,'l'); label(700,865,'Muon',t+1,'green',40,'r'); box(720,825,3.2*120*ez(t+1.1,.8),52,P['green'][1],None,0,6); label(740+3.2*120,867,'3.2',t+1.6,'green',44,'l')
    q=cue(0,'nothing beyond'); pulse([(1500,483),(1030,483)],q+.4,q+2.8,INK,13)
    glow(80,298,1500,88,cue(1,'the new shape'),'blue'); glow(80,578,1500,88,cue(1,'The loop again'),'red'); z=cue(1,'So why'); pulse([(730,851),(1100,851)],z,z+2.6,INK,14)
    q=cue(0,'And the whole'); pulse([(1470,776),(1100,851)],q+2.1,q+4.3,INK,13)
    note(PT+' Trained with Muon. Changes below about 1.0 could be noise.')
def s12(b):
    D=[('normal',4.5,3.0,.7,.6),('twice as long',6.9,5.1,.1,-.4),('4 times as long',6.2,5.2,1.0,-.4),('larger model',6.0,3.8,.3,-1.3)]; u=cue(1,'And the loop')
    label(480,250,'gain from the shape',.1,'blue',42,'l'); label(1530,250,'change from the loop',u-.2,'red',42,w=560)
    with al(ez(u-.2)): line([(1530,275),(1530,790)],LINE,3)
    for i,(n,a,m,l,k) in enumerate(D):
        y=285+i*128; t=(.4,cue(0,'With longer'),cue(0,'With longer')+1,b[1]+.4)[i]; v=u+.2+i*.4
        label(450,y+62,n,t,INK,42,'r',360); box(480,y,a*110*ez(t+.2,.7),46,P['yellow'][1],None,0,6); box(480,y+50,m*110*ez(t+.5,.7),46,P['green'][1],None,0,6)
        for d,q in((0,l),(50,k)): w=abs(q)*110*ez(v,.5); box(1530+(-w if q<0 else 0),y+d,w,46,P['red'][1],None,0,4)
    z=cue(1,'But in the'); label(480,850,'3.0 to 6.9 lower error',cue(0,'brings the most'),'blue',46,'l') if G_()<z else label(480,850,'why does halving help?',z,'yellow',46,'l'); label(1530,850,'all within noise',cue(1,'within the noise'),'red',46,w=560)
    label(1190,820,'AdamW',.6,'yellow',36,w=160); label(1190,866,'Muon',.9,'green',36); m=cue(0,'called AdamW'); [pulse([(480,y0+dy),(1230,y0+dy)],m+.2+d,m+2.6+d,INK,12) for y0,dy,d in((413,23,0),(413,73,1.1))]; pulse([(1530,280),(1530,790)],u+2,u+4.4,TX['yellow'],14); pulse([(480,880),(1000,880)],z+1,z+3.6,TX['yellow'],14)
    q=cue(0,'the new shape'); pulse([(480,331),(1230,331)],q-.4,q+2,INK,12); pulse([(480,770),(480,300)],b[1]-1.4,b[1]+.6,INK,12)
    note('Loop: right means higher error, between −1.3 and +1.0. The larger model has 3.0 instead of 1.3 billion weights.',926)
def s13(b):
    t=.1; u=cue(1,'one more time'); a=vbars(130,470,3,160,42,10,'gray',t); z=vbars(a+30,470,6,160,42,10,'gray' if G_()<u else 'red',t+.3,0,.12); vbars(z+30,470,3,160,42,10,'gray',t+.9)
    arc(a+50,z-20,300,u); w=cue(0,'may compute'); label(980,370,'more computing',w,'yellow',50,'l') if G_()<u else label(980,370,'+31% computing',u,'yellow',50,'l'); label(980,440,'same weights',cue(0,'with the same'),'green',50,'l')
    if G_()<b[1]: q=cue(0,'may compute'); pulse([(130,390),(850,390)],q,q+2.6,TX['yellow'],14)
    d=cue(1,'The error'); hbars([('one more visit',11.5,'red',d,'11.5'),('twice the experts',9.3,'gray',cue(1,'doubling'),'9.3')],y=600,x=500,W=950,gap=120)
    label(500,565,'how far the error drops',d-.2,'gray',38,'l'); z=cue(2,'It sounds'); glow(485,588,1170,98,z,'red'); v=cue(2,"But the twin"); label(960,868,'could a twin do the same?',v,'blue',48); pulse([(500,637),(1450,637)],v+.6,v+3,INK,14)
    note(PT+' Trained with Muon.')
def s14(b):
    t=cue(0,'18 layers'); label(90,400,'the twin',.3,'blue',46,'l'); vbars(420,470,18,160,42,8,'blue',t-.2,5,.08); label(1400,350,'18 own layers',t+.8,'blue',42,'l',420); label(1400,410,'42 experts each',cue(0,'with fewer'),'blue',42,'l',420); label(1400,470,'instead of 64',cue(0,'with fewer')+.6,'gray',42,'l',420)
    label(90,260,'same weights, same computing',cue(0,'It stores'),'green',42,'l')
    if G_()>b[1]-.05: hbars([('with the loop',11.5,'red',b[1],'11.5'),('the twin',10.4,'blue',cue(1,'nine tenths'),'10.4')],y=560,x=500,W=950,gap=125,h=90)
    u=cue(1,'the rest'); x=500+950*10.4/11.5
    with al(ez(u)): box(x,560,950*1.1/11.5,90,TX['yellow'],None,0,6)
    label(x+42,545,'the rest',u,'yellow',42); z=cue(1,"And there's"); label(960,870,'a simpler way?',z,'green',48); pulse([(500,730),(1350,730)],z+.6,z+3,INK,14)
    note('How far the error drops. '+PT+' Trained with Muon, averages of three random starts.')
def s15(b):
    pile(150,420,200,240,4,.1,.3); q=cue(0,'on more text'); page(430,440,200,240,q,'green'); label(350,750,'31% more text',q+.4,'green',46); e=cue(0,'at least')
    hbars([('more text',13.4,'green',e,'about 13.4'),('one more visit',11.5,'red',.6,'11.5'),('the twin',10.4,'blue',1.2,'10.4')],y=330,x=1040,W=520,gap=150,mx=13.4)
    label(1040,290,'how far the error drops',.4,'gray',38,'l'); z=cue(0,'So what'); label(960,870,'what brings the most of all?',z,'yellow',50); pulse([(1040,367),(1560,367)],z+.7,z+3.2,INK,14)
    note(PT+' 13.4 is interpolated from other runs, one random start. All three use 31% more computing.')
def s16(b):
    label(90,290,'how far the error drops',.1,'gray',40,'l'); bx(110,360,360,110,'normal model','gray',44,None,.3); t=cue(0,'from AdamW'); label(290,540,'AdamW',t,'gray',46); arrow((290,560),(290,630),t+.5,TX['green'],7); label(290,690,'Muon',t+.8,'green',50)
    f=cue(0,'That brings'); k=1000/23.6; r=cue(0,'the whole looped')
    label(620,350,'switch to Muon',f,'green',44,'l'); box(620,370,1000*ez(f+.2,1.2),110,P['green'][1],None,0,8); label(1645,445,'23.6',f+1.2,'green',60,'l',180)
    label(620,570,'whole looped recipe',r,'red',44,'l'); box(620,590,6.3*k*ez(r+.2,.8),110,P['red'][1],None,0,8); label(645+6.3*k,665,'6.3',r+.8,'red',60,'l')
    for i in range(1,4): line([(620+6.3*k*i,370),(620+6.3*k*i,480)],BG,5,ez(cue(0,'almost four')+i*.25))
    u=cue(1,'the lead'); label(620,785,'trained 4 times as long:  12.8  against  8.2',u,INK,46,'l'); z=cue(1,'So what'); label(960,880,'compare a new loop with what?',z,'yellow',48); pulse([(630,425),(1600,425)],z+.4,z+2.8,INK,14)
    note(PT+' The recipe is measured with AdamW.')
NINE=[('middle half twice (SMELT)',-.2),('double experts, twice',2.6),('short loop, four visits',7.3),('all layers twice',7.4),('experts shared',11.5),('random depth',14.1),('one block, 8 times',19.8),('loop with memory',20.9),('learned exit',42.7)]
def s17(b):
    if G_()<b[1]-.05:
        vbars(330,540,18,240,56,12,'blue',cue(0,'the shape')-.2,every=.08); label(960,250,'a strong normal model',.1,INK,50); label(960,650,'18 thinner layers  +  Muon',cue(0,'with Muon'),'green',54); label(960,740,'no loop, no halving',cue(0,'no loop'),'gray',50); label(960,860,'LoopTitan-Base',cue(0,'LoopTitan-Base'),'blue',64); return
    x0=700; a=cue(1,'nine published'); label(x0+16,250,'LoopTitan-Base',b[1]+.1,'blue',46,'l'); g=cue(1,'the best one'); o=cue(1,'The others')
    with al(ez(b[1]+.1)): line([(x0,262),(x0,890)],P['blue'][1],7)
    label(640,315,'the best design',g,INK,46,'r',500); label(640,600,'eight others',o,INK,46,'r',500)
    for i,(n,v) in enumerate(NINE):
        y=300+i*66; x=x0+min(v,24)*40; t=g+.3 if i==0 else o+.2+(i-1)*.2
        with al(ez(a+i*.1)): dot(x0,y,15,P['gray'][1])
        line([(x0,y),(x,y)],P['red'][1],5,ez(t)); 
        with al(ez(t+.2)): dot(x,y,17,P['red'][1])
    label(x0+36,316,'no real difference',g+.8,'green',46,'l',500); label(1560,390,'2.6 to 42.7 worse',o+1.6,'red',46,w=520)
    z=cue(2,"But these"); label(1560,500,'rebuilt by the authors',z,'yellow',46,w=520); u=cue(2,"There's also some"); pulse([(x0,890),(x0,260)],u,u+2.8,INK,14)
    note('Error above LoopTitan-Base, all trained with Muon. The best design is at −0.2. One random start for most. The last dot lies outside the chart.',926)
def s19(b):
    T=cue(0,'Build a'),cue(0,'Test with'),cue(0,'And compare')
    label(90,255,'for the next loop',.1,'gray',44,'l')
    for i,(s,c) in enumerate((('a twin without the loop','blue'),('more than one training method','yellow'),('a strong normal model','green'))):
        t=T[i]; y=285+i*205
        with al(ez(t)): box(90,y,1740,185,NEU,P[c][1],3,14); dot(170,y+92,46,P[c][1]); text(170,y+111,str(i+1),54,BG,1,an='c')
        label(250,y+112,s,t+.2,c,54,'l',900)
        if i==0: vbars(1300,y+155,3,120,34,8,'red',t+.5); path([(1400,y+28),(1400,y+16),(1318,y+16),(1318,y+30)],t+.7,P['red'][1],5); vbars(1490,y+155,6,120,34,8,'blue',t+.8)
        if i==1: [box(1300+k*46,y+155-v,36,v,P['yellow'][1],None,0,4) for k,v in enumerate((120*ez(t+.5),60*ez(t+.6),100*ez(t+.7),50*ez(t+.8)))]; [box(1540+k*46,y+155-80*ez(t+.9),36,80*ez(t+.9),P['green'][1],None,0,4) for k in range(4)]
        if i==2: vbars(1290,y+155,8,120,34,8,'blue',t+.5); label(1740,y+112,'+ Muon',t+1,'green',38,w=170)
    z=cue(0,'But how'); pulse([(170,340),(170,860)],z,z+2.6,INK,14)
def s20(b):
    t=cue(0,'The models are'); u=cue(0,'and most'); v=cue(1,'At a larger'); w=cue(1,'or with fewer')
    label(90,265,'what was tested',.1,'gray',46,'l'); box(130,330,200*ez(t,.5),200,P['blue'][0],P['blue'][1],4,12); label(230,590,'small models',t+.3,'blue',42)
    for i in range(5):
        with al(ez(u+i*.12)): dot(640+i*90,430,32,P['gray'][1] if i else TX['yellow']); i and line([(620+i*90,455),(660+i*90,405)],BG,7)
    label(820,590,'one random start',u+.3,'yellow',42)
    with al(ez(v-.2)): line([(1090,240),(1090,760)],LINE,4)
    label(1180,265,'what is open',v-.2,'gray',46,'l')
    with al(ez(v)): box(1190,320,330,330,None,P['purple'][1],5,14,[14,10]); box(1190,560,90,90,P['blue'][0],P['blue'][1],4,8)
    label(1355,710,'larger models',v+.3,'purple',42)
    for i in range(16):
        with al(ez(w+.02*i)): box(1610+(i%4)*52,360+(i//4)*52,42,42,P['purple'][1] if i in(5,10) else None,P['purple'][1],3,6)
    label(1710,630,'fewer experts',w+.3,'purple',42,w=230); z=cue(1,"That's open"); label(960,860,'does the loop matter there?',z,'red',52); pulse([(1100,790),(1820,790)],z+.5,z+3.2,TX['yellow'],14); pulse([(230,430),(1000,430)],u+1.2,u+3.4,TX['yellow'],13)
    note('Up to 3 billion weights, one dataset. Only nine models were trained three times.')
def s21(b):
    label(90,265,'where the gains come from',.1,'gray',44,'l')
    for i,(s,c,w) in enumerate((('shape','blue','from the shape'),('training method','green','the training method'),('extra computing','yellow','and extra'))): bx(110+i*580,300,540,170,s,c,54,None,cue(0,w)+.1)
    t=cue(0,'A normal'); label(960,550,'a normal mixture of experts can have all three',t,INK,50); pulse([(380,385),(1540,385)],t+.4,t+3,INK,14)
    if G_()>b[1]-.05: u=cue(1,'Without the'); cake(560,680,b[1]+.1,['blue','blue','yellow','red']); cake(1360,680,u-.4,['blue','blue','yellow',None]); label(960,730,'almost as good',cue(1,'almost'),'green',50,w=390); pulse([(780,790),(1140,790)],u+.4,u+2.2,TX['yellow'],14)
    note('Code, 17 models and the record of 482 runs are public:  arxiv.org/abs/2611.34821')
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s04': [(90, 802, 1262, 0, 0, 2.2)], 's06': [(90, 680, 1509, 0, 2, 4.9)], 's09': [(1350, 330, 400, 130, 1, 7.9)], 's14': [(90, 500, 1640, 0, 0, 7.1)], 's16': [(110, 360, 360, 110, 0, 1.5)]}
moves(globals(),MOVE)
