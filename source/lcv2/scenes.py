import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('conv','#16364E','#5B9AC8','#9CCDF0'); color('vit','#2B3038','#989EA7','#CBD0D8'); color('red','#431D20','#C9565B','#F79A9A')   # Figure 1: blue looped ConvNeXt, gray transformer
CH=['1 Idea','3 Design','4.1 Naming images','4.2 No labels','4.3 Making images','4.4 Add loops later','5 A closer look','6 Conclusion']
kit.SEC={0:'#DDE1E8',1:TX['conv'],2:TX['green'],3:TX['yellow'],4:TX['purple'],5:TX['orange'],6:TX['pink'],7:TX['conv']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Neighbors, or everything?'),'s02':(0,'Section 1','Every pass sees further'),'s03':(1,'Section 3.1','The design'),'s04':(1,'Section 3.2','Why loop the last stages?'),'s05':(1,'Section 3.2','Inside one block'),'s06':(2,'Section 4.1','The main test'),'s07':(2,'Section 4.1','Pass by pass'),'s08':(2,'Section 4.1','The same computation'),'s09':(2,'Section 4.1','Against a normal ConvNet'),'s10':(2,'Section 4.1','More blocks, or more passes?'),'s11':(3,'Section 4.2','Learning without labels'),'s12':(4,'Section 4.3','From noise to an image'),'s13':(4,'Section 4.3','Which images are better?'),'s14':(5,'Section 4.4','Loops in a trained model'),'s15':(6,'Section 5.1','What a point really uses'),'s16':(6,'Section 5.3','More passes, or fewer'),'s17':(6,'Appendix D','Texture or shape?'),'s18':(7,'Section 6','In short')}
FIG={'s02':'Figure 9a, Section 5.1','s03':'Figure 1a','s04':'Table 1','s07':'Figure 3a','s08':'Figure 3b','s05':'Drawn from Equation 3','s09':'Table 3','s10':'Table 4','s11':'Figure 4a','s13':'Table 6','s14':'Table 7','s15':'Figure 9b','s16':'Figure 4b','s17':'Table 12'}
G_=lambda:kit.G.T
def glow(x,y,w,h,t,c='yellow'):
    with al(ez(t)): box(x,y,w,h,None,TX[c],5,14)
CN=[79.62,81.01,81.26,81.53,81.46,81.55]; VM=[75.35,77.41,78.90,79.25,79.47,79.50]
def s00(b):
    title_slide(b[0],['ConvNets Beat Transformers in','Parameter-Matched Looped Vision Models'],[],'Chaohao Yang, Jin Hong Moon, Anand Bhattad','Johns Hopkins University  ·  December 2026',[('Paper','arxiv.org/abs/2612.37755'),('Code','github.com/LouisCroix/looped-convnext')])
def field(x,y,s,n,lit,c,q,g=4):
    m=n//2
    for i in range(n):
        for j in range(n):
            on=lit(i-m,j-m); k=P[c][1] if on else '#232A33'
            with al(1): box(x+j*(s+g),y+i*(s+g),s,s,mix('#232A33',P[c][1],.75*q) if on else '#232A33',None,0,5)
    box(x+m*(s+g),y+m*(s+g),s,s,TX['yellow'],None,0,5)
def s01(b):
    if G_()<b[1]-.05:
        N,M=13,5; e=cue(0,'After one round'); m=cue(0,'After many'); sp=ez(m+.2,2.4)*7
        for i in range(N):
            for j in range(M):
                x,y=230+i*122,290+j*118; d=max(abs(i-6),abs(j-2)); on=1 if d==0 else ez(e+.2) if d<=1 else max(0,min(1,sp-d+1)) if G_()>m else 0; c=mix('#59626F',TX['yellow'] if d==0 else P['conv'][1],on)
                with al(ez(.1+(i+j)*.03,.3)): dot(x,y-14,20,c); box(x-32,y+12,64,30,c,None,0,14)
        label(960,905,'everyone only talks to their neighbors',cue(0,'where everyone'),INK,42) if G_()<e else label(960,905,'after one round',e,'conv',46) if G_()<m else label(960,905,'after many rounds',m,'conv',46)
    elif G_()<b[3]-.05:
        with al(ez(b[1])): field(240,300,42,11,lambda i,j:True,'vit',ez(cue(1,'any two'),1.2))
        label(490,265,'attention',cue(1,'With att'),'vit',48); label(490,865,'sees everything at once',cue(1,'any two')+.5,'vit',40)
        with al(ez(b[2])): field(1170,300,42,11,lambda i,j:max(abs(i),abs(j))<=2,'conv',ez(cue(2,'only sees'),1))
        label(1420,265,'convolution',b[2],'conv',48); label(1420,865,'sees its neighbors',cue(2,'only sees'),'conv',40)
        t=cue(2,'To connect'); pulse([(1420,550),(1620,350)],t+.4,t+3.4,TX['yellow'],14)
    else:
        A=b[3]; label(480,280,'more layers',A+.1,'red',48); label(480,870,'more parameters',cue(3,'needs more'),'red',42)
        for i in range(5): bx(270,730-i*100,420,82,f'layer {i+1}','red',38,None,A+.2+i*.35)
        L=[(1420,655),(1420,760),(1110,760),(1110,565),(1200,565)]; t=cue(3,'So the authors'); label(1420,280,'the same layers again',t,'conv',48); bx(1210,480,420,170,'layers','conv',54,None,t+.1); path(L,t+.7,TX['conv'],8); label(1420,870,'no new parameters',t+1.5,'conv',42); u=cue(3,'How far'); pulse(L,u,u+2.6,TX['yellow'],15)
def s02(b):
    for k,(p,n,s,t) in enumerate((('1 pass',13,'13 × 13',cue(0,'only a')),('3 passes',37,'37 × 37',cue(1,'it sees')),('6 passes',56,'56 × 56',cue(2,'it can see')))):
        x=130+k*580; w=500; u=w*n/56*ez(t,1.2); t0=(.1,b[1],b[2])[k]
        pulse([(130,315),(610,765)],.9,2.6,TX['yellow'],12) if k==0 else None
        with al(ez(.1+k*.2)): box(x,290,w,w,'#1B2027','#4A5361',3,8)
        box(x+w/2-u/2,290+w/2-u/2,u,u,P['conv'][1],None,0,6); dot(x+w/2,290+w/2,10,TX['yellow'])
        label(x+w/2,262,p,t0,'conv',44); label(x+w/2,850,s,t+.6,INK,42)
        pulse([(x+w/2,540),(x+w/2+w*n/112,540)],t+1.6,t+3.4,TX['yellow'],12)
    z=cue(2,'So how'); glow(1278,278,524,524,cue(2,'And nothing')); pulse([(380,540),(1540,540)],z,z+3,TX['yellow'],14)
def s03(b):
    st=[3,3,9,3]; s,g=66,12
    def row(y,loop):
        x=250; k=0; X=[]
        for si,n in enumerate(st):
            x0=x
            for i in range(n):
                t=((.3+k*.3)) if not loop else (b[1]+.2+k*.1 if si<2 else (cue(1,'In stage three') if si==2 else cue(1,'In stage four'))+(.1*i if i<(3 if si==2 else 1) else 2.2+.12*i)); m=3 if si==2 else 1
                with al(ez(t,.3)):
                    if loop and si>1 and i>=m: box(x,y,s,s,'#111A22',P['conv'][1],3,10,[8,7]); text(x+s/2,y+s/2+11,str(1+i//m),30,TX['conv'],1,an='c')
                    elif loop and si>1: box(x,y,s,s,P['conv'][1],P['conv'][1],3,10)
                    else: box(x,y,s,s,P['vit'][0],P['vit'][1],3,10)
                x+=s+g; k+=1
            X.append((x0,x-g)); x+=34
        return X
    z=cue(0,'Each block has'); pulse([(260,398),(1700,398)],z,z+2.6,TX['yellow'],14)
    label(90,412,'normal',.1,'vit',42,'l'); X=row(365,False)
    for i,(p,q) in enumerate(X): label((p+q)/2,335,f'stage {i+1}',.3+(0,3,6,15)[i]*.3,'gray',36)
    if G_()>b[1]-.05:
        label(90,592,'looped',b[1]+.1,'conv',42,'l'); row(545,True)
        for si,m,w in ((2,3,'In stage three'),(3,1,'In stage four')): p=X[si][0]; q=p+m*78-12; t=cue(1,w)+1.8; path([(q+4 if m==1 else q-8,620),(q+4 if m==1 else q-8,672),(p-6 if m==1 else p+8,672),(p-6 if m==1 else p+8,622)],t,TX['conv'],5); label((p+q)/2,722,'3 times',t,'conv',36)
        label(965,815,'dashed: the same blocks again',cue(1,'In stage three')+2.6,'gray',42) if G_()<b[2]-.05 else None
    if G_()>b[2]-.05: label(960,815,'runs 18 blocks, stores 10',cue(2,'So it still'),INK,50); label(960,890,'59% fewer parameters',cue(2,'less than half'),'conv',50); z=cue(2,"They loop"); pulse([(X[2][0],578),(X[2][1],578)],z,z+2.6,TX['yellow'],16); pulse([(X[3][0],578),(X[3][1],578)],z,z+2.6,TX['yellow'],16)
    pulse([(300,905),(1620,905)],b[2]+1.6,b[2]+3.6,TX['yellow'],12)
def s04(b):
    label(470,270,'computation per block',.1,'vit',40,'l'); label(1100,270,'weights per block',b[1]+.1,'conv',40,'l')
    for i,(f,p) in enumerate(((.25,.08),(.24,.31),(.23,1.20),(.23,4.77))):
        y=310+i*145; label(400,y+70,f'stage {i+1}',.1+i*.1,INK,44,'r'); box(470,y,480*f/.25*ez(.6+i*.6,.8),100,P['vit'][1],None,0,8); t=b[1]+.4+i*.35; box(1100,y,max(8,520*p/4.77)*ez(t,.8),100,P['conv'][1],None,0,8); label(1100+max(8,520*p/4.77)+22,y+65,f'{p}M',t+.4,'conv',42,'l')
    glow(1080,727,745,134,cue(1,'So looping')); z=cue(1,"What's inside"); pulse([(470,795),(1700,795)],z,z+2.6,TX['yellow'],15)
    note('M: million weights. For the model with 18 blocks.')
def s05(b):
    t,u,v=cue(0,'a small filter'),cue(1,'Then two'),cue(2,'Nearly all')
    with al(ez(.1)): box(90,235,1740,390,NEU,LINE,3,18)
    label(130,290,'one block',.1,'conv',46,'l')
    for i in range(5):
        for j in range(5):
            on=ez(t+.6) if max(abs(i-2),abs(j-2))<2 else ez(t+1.1); 
            with al(ez(.2)): box(170+i*52,330+j*52,46,46,TX['yellow'] if i==j==2 else mix('#2B3038',P['conv'][1],on),None,0,6)
    for i in range(4): a=i*math.pi/2+.78; pulse([(298+100*math.cos(a),458+100*math.sin(a)),(298,458)],t+1.2,t+3,INK,11)
    label(460,440,'filter',t,'conv',48,'l'); label(460,500,'mixes neighbors',t+.8,INK,38,'l')
    arrow((790,465),(870,465),u-.2)
    for k,(x,w_) in enumerate(((900,0),(1080,1),(1260,0))):
        for i in range(7 if w_ else 4):
            with al(ez(u+.3+k*.5)): dot(x+20,(465-(i-(3 if w_ else 1.5))*(44 if w_ else 62)),16,TX['yellow'] if k==0 else P['vit'][1])
    for k,(x0,x1,n0,n1) in enumerate(((920,1100,4,7),(1100,1280,7,4))):
        for i in range(n0):
            for j in range(n1):
                g=lambda n,i:465-(i-(3 if n==7 else 1.5))*(44 if n==7 else 62); line([(x0+18,g(n0,i)),(x1-18,g(n1,j))],'#59626F',2,ez(u+.7+k*.5))
    label(1370,440,'two layers',u+.2,'vit',48,'l'); label(1370,500,'combine its values',cue(1,'and these'),INK,38,'l'); label(925,610,'one point',cue(1,'A point has'),'yellow',34)
    label(90,700,'where the weights are',v,'gray',42,'l'); box(90,725,1740*ez(v+.3,.9),90,P['vit'][1],None,0,8); box(90,725,24*ez(v+.3),90,P['conv'][1],None,0,4); label(90,875,'filter',v+1.6,'conv',40,'l'); label(1830,875,'the two layers: about 99%',v+.9,'vit',40,'r')
    z=cue(2,'The loop uses'); w=cue(2,"Such a small"); glow(108,718,1730,104,z); pulse([(110,770),(1810,770)],w-.4,w+2.4,INK,15)
def s06(b):
    for k,(n,s,c,N,t,q) in enumerate((('looped ConvNet','11.9 million parameters','conv',10,cue(1,'The ConvNet'),cue(0,'A looped')),('looped transformer','11.4 million parameters','vit',6,cue(1,'the transformer'),cue(0,'with a looped')))):
        y=290+k*220; label(90,y+50,n,q,c,46,'l',540); label(90,y+105,s,cue(0,'Both have')+k*.6,'gray',38,'l',540)
        for i in range(N):
            with al(ez(t+i*.1,.3)): box(660+i*115,y+10,96,96,P[c][1],None,0,12)
    with al(ez(.1)): box(760,215,150,56,None,None); label(90,250,'naming what is in a photo',.1,INK,44,'l')
    t=cue(1,'with one to'); label(90,795,'passes',t,'yellow',46,'l')
    for i in range(6): bx(660+i*115,735,96,96,str(i+1),'yellow',46,None,t+i*.25)
    if G_()<b[1]-.05:
        with al(ez(.4)): box(1130,300,460,380,'#8FC7E8','#E8E4DA',14,6); box(1137,560,446,113,'#4E8A50',None,0,0); box(1335,470,50,130,'#7A5636',None,0,6); [dot(x,y,d,'#3F7A45') for x,y,d in((1360,430,75),(1300,470,52),(1420,470,52))]; dot(1500,370,32,'#F2C14E')
        arrow((1360,695),(1360,745),cue(0,"what's in"),MUT,6); bx(1240,755,240,90,'tree','yellow',46,None,cue(0,"what's in")+.3)
    u=cue(0,'which uses'); glow(76,496,560,140,u,'vit') if G_()<b[1] else None; z=cue(1,'Which one'); pulse([(660,785),(1330,785)],z+.4,z+2.6,INK,15)
def plot(F,D,X,c,t): series(F,[(x,(v-74)/9) for x,v in zip(X,D)],c,t,1.6)
def s07(b):
    F=chart(210,790,1330,300,'number of passes','photos named right, %',.1,[(str(i+1),.04+i*.184) for i in range(6)],[(str(v),(v-74)/9) for v in(75,77,79,81,83)]); X=[.04+i*.184 for i in range(6)]
    t=cue(0,'It gets'); plot(F,CN,X,'conv',cue(0,'at every')); label(1360,F(1,(81.55-74)/9)[1]+14,'ConvNet 81.5',t+.6,'conv',44,'l',470)
    u=b[1]+.3; plot(F,VM,X,'vit',u); label(1360,F(1,(79.5-74)/9)[1]+14,'transformer 79.5',cue(1,'but it never'),'vit',44,'l',470); z=cue(1,'but it never'); a=[F(x,(v-74)/9) for x,v in zip(X,VM)]; pulse(a,z+.3,z+2.5,INK,13)
    if G_()>b[2]-.05: p,q=F(.04,(79.4-74)/9),F(.04,(75.6-74)/9); line([p,q],TX['yellow'],7,ez(cue(2,'one pass'))); label(F(.3,0)[0],F(0,.1)[1],'ahead from the start',cue(2,'before any'),'yellow',42,'l',500); z=cue(2,'But a pass'); label(1360,690,'same work',z,'yellow',46,'l',470); label(1360,750,'in each pass?',z+.8,'yellow',46,'l',470); w=cue(2,"To be fair"); glow(1340,630,350,150,w)
    note('The transformer repeats only its middle blocks here, which worked best.')
def s08(b):
    F=chart(210,790,1330,300,'computation per image','photos named right, %',.1,[('5',5/16),('10',10/16),('15',15/16)],[(str(v),(v-74)/9) for v in(75,77,79,81,83)]); CG=[2.58,4.97,7.36,9.75,12.15,14.54]; MG=[2.38,3.93,5.47,7.02,8.57,10.11]
    plot(F,CN,[g/16 for g in CG],'conv',.8); plot(F,VM,[g/16 for g in MG],'vit',2); label(1360,F(1,(81.55-74)/9)[1]+14,'ConvNet',2.2,'conv',44,'l',470); label(F(10.3/16,0)[0],F(0,(79.0-74)/9)[1]+14,'transformer',3.4,'vit',42,'l',470)
    t=cue(1,'the same comp'); p,q=F(9.93/16,(81.3-74)/9),F(9.93/16,(79.7-74)/9); line([p,q],TX['yellow'],7,ez(t)); label(1360,520,'81.5 against 79.5',t+1,'yellow',46,'l',470)
    u=cue(1,'Even with two'); a=F(4.97/16,(81.01-74)/9); 
    with al(ez(u)): ctx_ring(a)
    label(a[0]+10,a[1]-32,'2 passes',u,'conv',38); label(1360,650,'half the work,',cue(1,'with half'),'conv',44,'l',470); label(1360,705,'still ahead',cue(1,'with half')+.8,'conv',44,'l',470)
    pulse([F(g/16,(v-74)/9) for g,v in zip(CG,CN)][:4],b[1]+.1,t+.3,INK,13); z=cue(1,"Next, it"); pulse([F(g/16,(v-74)/9) for g,v in zip(CG,CN)],z,z+2.8,INK,14)
    note('Computation in GFLOPs: billions of calculations per image.')
def ctx_ring(a): box(a[0]-20,a[1]-20,40,40,None,TX['yellow'],5,20)
def s09(b):
    label(90,262,'photos named right, %',.1,'gray',38,'l'); label(1330,262,'extra computation',cue(1,'it does several'),'red',38,'l'); g0=cue(0,'Gray is'); u0=cue(0,'The looped')
    for i,(a,c,x,g) in enumerate(((76.2,76.37,8.0,'+0.2'),(78.0,79.14,5.6,'+1.1'),(79.7,79.89,3.3,'+0.2'),(81.2,82.17,3.8,'+1.0'))):
        y=300+i*150; label(90,y+75,('smallest','small','medium','largest')[i],.3+i*.35,INK,42,'l'); t=g0+i*.35; u=u0+i*.45; k=640/9
        box(350,y,k*(a-74)*ez(t,.8),52,P['vit'][1],None,0,6); box(350,y+60,k*(c-74)*ez(u,.8),52,P['conv'][1],None,0,6); label(350+k*(c-74)+24,y+76,g,u+.5,'conv',46,'l')
        w=cue(1,'it does several')+.4+i*.5; box(1330,y+20,40*x*ez(w,.8),72,P['red'][1],None,0,6); label(1330+40*x+22,y+72,f'{x:g}×',w+.4,'red',44,'l')
    z=cue(1,'So the passes'); glow(1312,300,520,556,z,'red'); w=cue(1,"What's the best"); pulse([(1330,900),(1810,900)],w,w+2.4,TX['yellow'],14)
    note('Gray: the normal ConvNet. Blue: looped, with about as many parameters. The bars start at 74.')
def thing(i,x,y):
    if i==0:   # cat
        for d in(-1,1): line([(x+d*62,y-90),(x+d*58,y-30)],'#C08A5A',26); line([(x+d*62,y-90),(x+d*20,y-48)],'#C08A5A',26)
        dot(x,y+10,80,'#C08A5A'); [dot(x+d*30,y-8,10,'#14191F') for d in(-1,1)]; dot(x,y+22,9,'#F79A9A'); [line([(x+d*22,y+26+k*8),(x+d*96,y+16+k*20)],'#E8E4DA',3) for d in(-1,1) for k in(0,1)]
    if i==1:   # car
        box(x-70,y-60,140,80,'#C9565B',None,0,26); box(x-125,y-8,250,70,'#C9565B',None,0,20); box(x-52,y-44,46,40,'#CDE6F5',None,0,8); box(x+6,y-44,46,40,'#CDE6F5',None,0,8)
        for d in(-70,70): dot(x+d,y+62,30,'#0B0E12'); dot(x+d,y+62,14,'#989EA7')
    if i==2:   # bird
        line([(x-60,y+20),(x-125,y+50)],'#5B9AC8',30); box(x-85,y-25,150,90,'#5B9AC8',None,0,45); dot(x+58,y-30,42,'#5B9AC8'); dot(x+70,y-38,7,'#14191F'); line([(x+98,y-28),(x+126,y-20)],'#F2C14E',14); box(x-55,y-5,80,40,'#3F78A5',None,0,20); [line([(x+d,y+64),(x+d,y+98)],'#F2C14E',6) for d in(-20,10)]
    if i==3:   # tree
        box(x-16,y+20,32,100,'#7A5636',None,0,6); [dot(x+a,y+c,d,'#4E9A5B') for a,c,d in((0,-50,62),(-48,-5,46),(48,-5,46))]
def s10(b):
    if G_()<b[1]-.05:
        for k,(c,s,t,m) in enumerate((('vit','one block, 9 times',cue(0,'learn one'),1),('conv','three blocks, 3 times',cue(0,'Or learn'),3))):
            y=330+k*270; label(90,y-30,s,t,c,46,'l')
            for i in range(9):
                with al(ez(t+.3+i*.22,.3)):
                    if i<m: box(90+i*150,y,120,120,P[c][1],P[c][1],4,14)
                    else: box(90+i*150,y,120,120,'#14191F',P[c][1],4,14,[10,8]); text(150+i*150,y+76,str(1+i//m),46,TX[c],1,an='c')
        z=cue(0,'The computation'); pulse([(90,390),(1410,390)],z,z+2.4,TX['yellow'],15); pulse([(90,660),(1410,660)],z,z+2.4,TX['yellow'],15); label(960,850,'the same computation',z,'yellow',46)
        note('Filled: a block with its own weights. Dashed: the same weights again.')
    elif G_()<b[2]-.05:
        label(90,262,'photos named right, %',b[1],'gray',38,'l'); hbars([('one block, 9 times',79.89-74,'vit',b[1]+.2,'79.9'),('three blocks, 3 times',80.95-74,'conv',cue(1,'more blocks'),'81.0')],y=290,x=640,W=980,h=110,gap=140,mx=8); t=cue(1,'four are'); hbars([('4 passes',81.53-74,'conv',t,'81.53'),('6 passes',81.55-74,'conv',cue(1,'as six'),'81.55')],y=600,x=640,W=980,h=110,gap=140,mx=8); glow(625,590,1165,130,t+2.4); note('The bars start at 74. The two pairs are different models.')
    else:
        for i,(n,c) in enumerate((('cat','#C08A5A'),('car','#C9565B'),('bird','#5B9AC8'),('tree','#4E9A5B'))):
            x=150+i*425; t=b[2]+.1+i*.2; q=cue(2,"The authors")+.4
            with al(ez(t)): box(x,300,340,300,'#1B2027','#4A5361',3,12); thing(i,x+170,450)
            with until(q+.6): bx(x+50,640,240,90,n,'yellow',46,None,cue(2,'label')+i*.3)
        label(960,840,'without labels?',cue(2,"The authors")+.7,'yellow',54); z=cue(2,"The authors")+1.5; pulse([(320,690),(1595,690)],z,z+2.6,TX['yellow'],15)
DC=[47.92,57.48,61.32,63.12,64.0,64.82,65.33,65.93,66.34,66.83,67.33,67.65,67.75,67.75,67.72]
DV=[(20,42.14),(40,54.75),(60,59.57),(80,61.36),(100,62.2),(120,63.0),(140,63.48),(160,63.9),(180,64.47),(200,64.92),(220,65.57),(260,66.59),(280,66.64),(300,66.66)]
def s11(b):
    F=chart(210,790,1330,300,'training','photos named right, %',.1,None,[(str(v),(v-40)/32) for v in(40,50,60,70)]); f=lambda v:(v-40)/32; t=cue(0,'The ConvNet'); p=[((i+1)*20/300,f(v)) for i,v in enumerate(DC)]
    a=cue(0,'both models'); pulse([F(*q) for q in p],t+1.6,t+4.2,INK,13); series(F,p,'conv',a,4.5,False); series(F,[(e/300,f(v)) for e,v in DV],'vit',a+.4,4.5,False); label(1360,F(1,f(67.7))[1]-8,'ConvNet 67.7',t+1.2,'conv',44,'l',470); label(1360,F(1,f(66.7))[1]+56,'transformer 66.7',t+1.8,'vit',44,'l',470)
    c=cue(1,'but the ConvNet'); label(1360,600,'38% less',c+.2,'yellow',46,'l',470); label(1360,660,'computation',c+.9,'yellow',46,'l',470); z=cue(1,'So it'); pulse([F(*q) for q in p],z,z+2.8,INK,14); w=cue(1,"It can also"); glow(1340,540,340,150,w)
    note('To test it, each photo is compared with the 20 most similar training photos.')
def noise(x,y,s,n,q,seed=3):
    r=random.Random(seed)
    for i in range(n):
        for j in range(n):
            v=r.random(); d=math.hypot(i-n*.47,j-n*.45)/n; tgt='#5B9AC8' if d<.27 else '#E4C27A' if d<.38 else '#2F4A3A'; box(x+j*s,y+i*s,s-1,s-1,mix(mix('#15191F','#C9CFD8',v),tgt,q),None,0,2)
def s12(b):
    for k in range(5):
        x=120+k*365
        with al(ez(.3+k*.9 if k else .1,.4)): noise(x,235,22,10,k/4)
        if k: arrow((x-130,345),(x-20,345),.1+k*.9,MUT,6)
    label(230,510,'noise',.2,'gray',38); label(1690,510,'image',4,'gray',38)
    if G_()>b[1]-.05:
        for i,(x,h,t) in enumerate(((180,290,b[1]+.1),(520,200,cue(1,'The image')),(860,120,cue(1,'the loop')),(1200,200,cue(1,'and then')),(1540,290,cue(1,'grows')))):
            c='conv' if i==2 else 'vit'; bx(x,740-h/2,200,h,('large','','loop','','large')[i],c,42,None,t); i and arrow((x-130,740),(x-12,740),t-.1)
        t=cue(1,'four times'); path([(1040,672),(1040,625),(880,625),(880,672)],t,TX['conv'],7); label(960,605,'4 times',t+.2,'conv',42); z=cue(1,'Whose'); pulse([(280,740),(860,740),(1640,740)],z,z+3,TX['yellow'],15)
    note('The pictures are a drawing, not real output.')
def s13(b):
    label(90,262,'distance from real images (lower is better)',.1,'gray',42,'l'); h=cue(0,'In the hour'); hbars([('ConvNet',3.80,'conv',cue(0,'the ConvNet'),'3.8'),('transformer',4.67,'vit',cue(0,'the ConvNet')+.8,'4.7')],y=370,x=560,W=1000,h=95,gap=115,mx=5.2); label(90,350,'hourglass',h,'purple',42,'l'); q=cue(0,'So a shorter'); 
    arrow((1500,320),(620,320),q-.4,TX['yellow'],7)
    if G_()>b[1]-.05: label(90,648,'one size all the way',b[1]+.1,'purple',42,'l'); hbars([('ConvNet',4.71,'conv',b[1]+.8,'4.7'),('transformer',4.52,'vit',b[1]+1.4,'4.5')],y=665,x=560,W=1000,h=95,gap=115,mx=5.2)
    if G_()<b[1]-.05:
        with al(ez(.3)): noise(560,650,18,10,.8,5)
        with al(ez(.3)): noise(1380,650,18,10,1,3)
        label(650,875,'made',.4,'gray',36); label(1470,875,'real',.4,'gray',36); u=cue(0,'how far'); arrow((960,740),(760,740),u,TX['yellow'],7); arrow((1160,740),(1360,740),u,TX['yellow'],7); label(1060,752,'how far?',u,'yellow',38)
    z=cue(1,'So the shape'); glow(545,355,1160,245,z); w=cue(1,"And you don't"); glow(545,650,1160,245,z+1); pulse([(560,417),(1290,417)],w+.3,w+3,INK,14)
    note('The score is FID, with guidance. The best looped model of each kind and shape.')
def s14(b):
    for i in range(4): x=250+i*365; bx(x,270,280,120,f'stage {i+1}','orange',46,None,.1+i*.1); i and arrow((x-78,330),(x-10,330),.1+i*.1); t=cue(0,'run some')+.2+i*.45; path([(x+230,395),(x+230,440),(x+50,440),(x+50,402)],t,TX['orange'],6); label(x+140,490,'2 times',t+.2,'orange',36)
    if G_()>b[1]-.05:
        for i,(n,a,g) in enumerate((('small',76.7,'+0.6'),('medium',81.9,'+0.2'),('large',83.0,'+0.3'))): t=cue(1,'a looped')+i*.6; X=250+i*500; bx(X,590,420,200,g,'conv',88,None,t); label(X+210,855,f'{n}: {a:g}% before',t+.3,INK,36,w=440)
        z=cue(1,'So passes'); w=cue(1,'What do'); pulse([(250,330),(1625,330)],z,z+2.4,TX['yellow'],15); pulse([(250,330),(1625,330)],w,w+2.4,TX['yellow'],15)
        note('The medium model (Nano) loops only its last two stages. The change is in percent of photos named right.')
def s15(b):
    for r,(n,V,c,t) in enumerate((('ConvNet',(5.8,13.1,15.7),'conv',cue(0,'In the ConvNet')),('transformer',(3.6,15.7,24.5),'vit',cue(1,'it grows')))):
        y=265+r*330; label(90,y+160,n,.1 if r==0 else b[1]-.3,c,48,'l',380)
        for k,v in enumerate(V):
            x=520+k*430; w=290; tt=t+.3+k*.7; u=w*math.sqrt(v/100)*ez(tt,.7)
            with al(ez(.2+k*.3+r*.2)): box(x,y,w,w,'#1B2027','#4A5361',3,8); dot(x+w/2,y+w/2,8,TX['yellow'])
            box(x+w/2-u/2,y+w/2-u/2,u,u,P[c][1],None,0,6); dot(x+w/2,y+w/2,8,TX['yellow']) if u>1 else None; label(x+w+16,y+w-14,f'{int(v+.5)}%',tt+.4,c,40,'l')
    for k,s in enumerate(('pass 1','pass 3','pass 5')): label(665+k*430,248,s,.2+k*.3,'gray',36)
    a=cue(0,'which part'); [pulse([(520+20,265+20+i*250),(665,410)],a+i*.2,a+2+i*.2,TX['yellow'],11) for i in(0,1)]; z=cue(1,'So what'); pulse([(520,740),(1800,740)],z,z+2.8,TX['yellow'],14); pulse([(520,410),(1800,410)],z,z+2.8,TX['yellow'],14)
    note('Colored square: the area with half of the influence on the middle point. A drawing, to scale.')
TC=[5.54,16.28,42.3,60.95,66.15,67.72,67.95,67.54,66.83,65.43,63.25,59.61]; TV=[5.82,15.42,34.26,55.96,64.85,66.66,64.9,48.31,32.97,21.66,13.55,8.13]
def s16(b):
    if G_()<b[2]-.05:
        F=chart(210,790,1330,300,'passes used','photos named right, %',.1,[(str(i),(i-1)/11) for i in(1,3,6,8,10,12)],[(str(v),v/75) for v in(0,20,40,60)]); e=F(5/11,1); line([(e[0],300),(e[0],790)],TX['yellow'],4,ez(cue(0,'with six')),False,[12,10]); label(e[0]+16,285,'trained with 6',cue(0,'with six'),'yellow',38,'l')
        f=lambda D,a:[((i+a)/11,v/75) for i,v in enumerate(D)]; u=cue(0,'Up to'); g=cue(1,'But the trans')
        series(F,f(TC[:6],0),'conv',u-.4,1.6); series(F,f(TV[:6],0),'vit',u+.2,1.6); series(F,f(TC[5:],5),'conv',b[1]+.1,1.6); series(F,f(TV[5:],5),'vit',g-.3,1.8); label(1360,F(1,TC[11]/75)[1]+14,'ConvNet',b[1]+1,'conv',44,'l',470); label(1360,F(1,TV[11]/75)[1]+14,'transformer',g+.8,'vit',44,'l',470); note('Models that learned without labels.')
        q=F(7/11,TC[7]/75); glow(q[0]-24,q[1]-24,48,48,cue(1,'ConvNet is')); q=F(7/11,TV[7]/75); glow(q[0]-24,q[1]-24,48,48,g+1.6)
    else:
        for i in range(6): 
            x=200+i*265; bx(x,330,200,140,f'pass {i+1}','conv',44,None,b[2]+.05+i*.25); i and arrow((x-60,400),(x-8,400),b[2]+.05+i*.25)
        strike(1525,330,200,140,cue(2,'stopped')); t=cue(2,'That saved'); panel(200,570,740,220,'11% less work','',"green",t); panel(985,570,740,220,'0.04 points lost','in photos named right',"yellow",cue(2,'it lost')); z=cue(2,"Still, the"); pulse([(200,400),(1460,400)],z,z+3,TX['yellow'],15); note('For the smallest model. The skipped pass is in stage 3.')
def s17(b):
    if G_()<b[1]-.05:
        t=cue(0,'both mostly'); label(90,265,'follows the shape, %',.1,'gray',42,'l'); q=cue(0,'the transformer follows'); u=cue(0,'More passes')
        for k,(n,v,c,a) in enumerate((('ConvNet',30,'conv',t),('transformer',43,'vit',t+.8))):
            y=340+k*200; label(440,y+92,n,.3+k*.3,c,46,'r',380)
            with al(ez(a)): box(480,y,1240,150,'#2A2F37',None,0,8); text(1700,y+90,'texture',44,MUT,1,an='r')
            box(480,y,1240*v/100*ez(q+k*.3,.9),150,P[c][1],None,0,8); label(500,y+92,f'shape {v}%',q+.7+k*.3,BG,46,'l')
        glow(466,326,1268,178,u,'conv'); label(1100,800,'hardly changes with more passes',u+.5,'conv',44)
        note('ConvNet with 4 passes, transformer with 6: about the same computation.')
    else:
        label(90,262,'how much accuracy is left, %',b[1]+.1,'gray',40,'l')
        for i,(n,u,v,t) in enumerate((('blur',41,55,cue(1,'blur')),('noise',77,81,cue(1,'noise')),('half the image missing',88,83,cue(1,'The ConvNet')))):
            y=295+i*200; label(560,y+88,n,b[1]+.2+i*.9,INK,42,'r',470); box(600,y,1050*u/100*ez(t+.2,.8),66,P['conv'][1],None,0,6); box(600,y+74,1050*v/100*ez(t+.6,.8),66,P['vit'][1],None,0,6); label(620+1050*u/100,y+48,str(u),t+.6,'conv',40,'l'); label(620+1050*v/100,y+122,str(v),t+1,'vit',40,'l')
        z=cue(1,'The ConvNet'); glow(585,684,1050,156,z+1.4,'conv')
        note('Blue: ConvNet. Gray: transformer.')
def s18(b):
    N=9; q=ez(cue(0,'and they can'),2.6)*5.5; L=[(500,470),(500,520),(150,520),(150,360),(200,360)]
    bx(215,280,420,160,'same layers','conv',50,None,.1); path([(425,445),(425,520),(140,520),(140,360),(205,360)],cue(0,'several times')-.6,TX['conv'],8); pulse([(425,445),(425,520),(140,520),(140,360),(205,360)],cue(0,'several times')+.4,cue(0,'several times')+2.8,TX['yellow'],14)
    for i in range(N):
        for j in range(N):
            d=max(abs(i-4),abs(j-4))
            with al(ez(.3)): box(820+i*36,215+j*36,32,32,TX['yellow'] if d==0 else mix('#232A33',P['conv'][1],max(0,min(1,q-d+1))),None,0,5)
    label(1200,360,'sees the whole image',cue(0,'the whole'),'conv',48,'l',620); label(1200,430,'no new weights',cue(0,'with no'),INK,44,'l',620)
    for i,(s,w) in enumerate((('naming images','at naming'),('no labels','at learning'),('making images','and at making'))): bx(130+i*565,620,530,150,s,'conv',50,None,cue(1,w))
    z=cue(1,'about the same'); L2=[(425,445),(425,520),(140,520),(140,360),(205,360)]; pulse(L2,z-1.2,z+1.4,TX['yellow'],14); pulse([(964,359),(1130,220)],cue(0,'the whole'),cue(0,'the whole')+2.4,TX['yellow'],12); glow(205,270,440,180,z+.6)
    label(960,870,'arxiv.org/abs/2612.37755',cue(1,'and at making')+.8,TEAL,40)
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s03': [(90, 845, 1654, 0, 1, 11.0)], 's07': [(158, 905, 1492, 0, 0, 4.9)], 's09': [(90, 884, 1240, 0, 0, 8.7)], 's14': [(250, 412, 1375, 0, 0, 1.1)], 's17': [(90, 830, 1644, 0, 0, 10.3)]}
moves(globals(),MOVE)
