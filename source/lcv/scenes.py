from extra import *
B=(TL,TM); V=(GR,GRB); BL='#0072B2'; DG='#6B727C'
CH=['1 Idea','3 Design','4.1 Classify','4.2 No labels','4.3 Generate','4.4 Fine-tune','5 Why','Limits']
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Local or global?'),'s02':(0,'Sections 1, 5.1','Loop it, and it sees further'),'s03':(1,'Section 3.1','The architecture'),'s04':(1,'Section 3.2','Which stages to loop'),'s05':(1,'Section 3.1','The loop in code'),
's06':(2,'Section 4.1','The setup'),'s07':(2,'Section 4.1.1','ConvNet against transformer'),'s08':(2,'Section 4.1.1','Same computation'),'s09':(2,'Section 4.1.2','Against a normal ConvNet'),'s10':(2,'Section 4.1.3','More blocks or more passes?'),
's11':(3,'Section 4.2','Learning without labels'),'s12':(4,'Section 4.3','How it makes images'),'s13':(4,'Section 4.3','Image quality'),'s14':(5,'Section 4.4','Adding loops later'),'s15':(6,'Section 5.1','What it really looks at'),'s16':(6,'Section 5.3','More passes after training'),'s17':(6,'Section 5.3','Stopping early'),'s18':(6,'Appendix D','Texture or shape?'),'s19':(7,'Notes','What to keep in mind'),'s20':(7,'Summary','The short version')}
FIG={'s02':'Figure 9a','s03':'Figure 1a','s04':'Table 1','s06':'Tables 2 and 9','s07':'Figure 3a','s08':'Figure 3b','s09':'Table 3','s10':'Tables 4 and 8','s11':'Table 5, Figure 4a','s12':'Section 4.3','s13':'Table 6','s14':'Table 7','s15':'Figure 9b','s16':'Figure 4b','s17':'Section 5.3, Table 17','s18':'Tables 11 and 12'}
def s00(b): title_slide(b[0]-.6,['ConvNets Beat Transformers in','Parameter-Matched Looped Vision Models'],None,'Chaohao Yang, Jin Hong Moon, Anand Bhattad','Johns Hopkins University, December 2026',[('Paper','arxiv.org/abs/2612.37755'),('Code','github.com/LouisCroix/looped-convnext')])
def cells(x,y,n,s,f,g=3):
    for i in range(n):
        for j in range(n): box(x+j*(s+g),y+i*(s+g),s,s,f(i,j),LINE,1,4)
def s01(b):
    for k,(x,t,h) in enumerate(((150,b[0]+.3,'Attention'),(1050,b[1]+.2,'Convolution'))):
        with al(ez(t)):
            text(x+241,232,h,36,DG if k==0 else TEAL,1,an='c'); q=ez(t+.9,1.4)
            def f(i,j,k=k,q=q):
                if (i,j)==(5,5): return INK
                if k==0: return mix('#FFFFFF',GRB,.65*q)
                return mix('#FFFFFF',TM,.8*q) if max(abs(i-5),abs(j-5))<=2 else '#FFFFFF'
            cells(x,256,11,41,f)
            text(x+241,786,('sees everything at once','sees only its neighbors')[k],30,INK,2,an='c')
    with al(ez(b[2]+.3)): box(90,825,1740,90,TL,TM,3); text(960,882,'New idea: don’t add layers. Run the same ones again.',35,TEAL,1,an='c')
def s02(b):
    for k,(p,w,pc,t) in enumerate(((1,13,'5%',b[0]+2),(3,37,'44%',b[1]+2.2),(5,56,'100%',b[2]+.4))):
        x=110+k*590; q=ez(t,.9)
        with al(ez(b[0]+.4)): box(x,250,500,500,'#FFFFFF',GRB,2,4); [line([(x+500*i/14,250),(x+500*i/14,750)],LINE,1) for i in range(1,14)]; [line([(x,250+500*i/14),(x+500,250+500*i/14)],LINE,1) for i in range(1,14)]
        w0=500*w/56*q; 
        if q>0: 
            with al(.85): box(x+250-w0/2,500-w0/2,w0,w0,TM,TEAL,3,3)
        dot(x+250,500,8,INK)
        with al(max(ez(t),.0)): text(x+250,232,f'{p} pass'+('es' if p>1 else ''),32,TEAL,1,an='c'); text(x+250,800,('sees 13×13','sees 37×37','sees all of 56×56')[k],32,INK,2,an='c'); text(x+250,842,pc+' of the grid',27,MUT,an='c')
    with al(ez(b[2]+3.4)): text(960,900,'Same two layers every time: no new weights',33,TEAL,1,an='c')
def s03(b):
    st=[3,3,9,3]; s=62; g=12
    def row(y,looped,t):
        x=250; k=0
        for si,n in enumerate(st):
            if si:
                with al(ez(t+si*.35)): poly([(x+2,y+6),(x+22,y+16),(x+22,y+s-16),(x+2,y+s-6)],'#FFFFFF',GRB,2) if G.alpha>.01 and not G.probe else None
                x+=36
            x0=x
            for i in range(n):
                d=looped and si>=2 and i>=(3 if si==2 else 1); own=looped and si>=2 and not d
                tt=(b[2]+.3+(3.5 if si==3 else 0)+(1.2 if d else 0)+i*.1) if looped and si>=2 else t+si*.35
                with al(ez(tt)):
                    if d: box(x,y,s,s,'#EDF5FB',TM,2.5,12,[7,6]); text(x+s/2,y+s/2+9,str(1+i//(3 if si==2 else 1)),26,TM,1,an='c')
                    else: box(x,y,s,s,TM if own else '#FFFFFF',TEAL if own else '#8A8F98',2.5,12)
                x+=s+g
            if looped and si>=2:
                m=3 if si==2 else 1; xe=x0+m*(s+g)-g
                with al(ez(b[2]+.8+(3.5 if si==3 else 0))): line([(x0+6,y-8),(x0+6,y-30),(xe-6,y-30),(xe-6,y-8)],INK,3); text((x0+xe)/2,y-42,'×3',30,INK,1,an='c')
            if not looped:
                with al(ez(t+si*.35)): text((x0+x-g)/2,y-26,f'stage {si+1}',26,MUT,2,an='c')
    with al(ez(b[0]+.2)): text(90,320,'Normal',30,INK,1)
    row(280,False,b[0]+.5)
    with al(ez(b[1]+.2)): text(90,540,'Looped',30,TEAL,1)
    row(500,True,b[1]+.4)
    with al(ez(b[1]+.6)): text(500,620,'unchanged',27,MUT,2,an='c')
    with al(ez(b[2]+2)): text(960,620,'dashed: same weights, 2nd and 3rd pass',27,TM,2,an='c')
    with al(ez(b[3]+.2)):
        for i,(n,v,c,t) in enumerate((('Normal',28.64,GRB,.3),('Looped',11.87,TM,2.6))):
            y=690+i*82; text(90,y+42,n,30,INK,2); box(250,y,1050*v/28.64*ez(b[3]+t,.8)+2,58,c,r=5); 
            with al(ez(b[3]+t+.4)): text(270+1050*v/28.64,y+41,f'{v:.1f}M parameters',30,INK,1)
        text(1830,890,'Both: 18 block runs, 4.46 GFLOPs',30,TEAL,1,an='r')
def s04(b):
    H=[('Stage 1','56×56',.08,.25),('Stage 2','28×28',.31,.24),('Stage 3','14×14',1.20,.23),('Stage 4','7×7',4.77,.23)]
    with al(ez(b[0]+.2)): text(420,232,'Computation per block',30,INK,1); text(1050,232,'Weights per block',30,INK,1)
    for i,(n,g,p,f) in enumerate(H):
        y=260+i*106
        with al(ez(b[0]+.2)): text(90,y+40,n,32,INK,1); text(90,y+74,g+' grid',24,MUT)
        box(420,y+12,430*f/.25*ez(b[0]+.8,.8),58,GRB,None,2,5)
        with al(ez(b[0]+1.4)): text(436,y+51,f'{f} GFLOPs',27,'#FFFFFF',1)
        q=ez(b[1]+.6+i*.4,.8); box(1050,y+12,max(4,590*p/4.77)*q,58,TM,None,2,5)
        with al(q): text(1050+590*p/4.77+16,y+51,f'{p}M',29,INK,1)
    for i,(h,v,c,t) in enumerate((('Loop the first stage','saves 0.16M',V,2.6),('Loop the last stage','saves 9.54M',B,.4))):
        with al(ez(b[2]+t)): x=1000-i*910; box(x,720,830,150,c[0],c[1],3); text(x+415,780,h,32,INK,2,an='c'); text(x+415,835,v+' parameters',38,TEAL if i else INK,1,an='c')
    note('Savings when three blocks become one block run three times.')
def s05(b):
    with al(ez(b[0]+.2)): cf('recurrent_cnn.py',90,200,1010,[(204,217)],[((208,217),b[1]+.3,b[2]),],20)
    with al(ez(b[1]+.6)):
        box(1240,250,230,110,TM,TEAL,3); text(1355,316,'stage',34,'#FFFFFF',1,an='c'); ar((1130,305),(1232,305),lw=4); ar((1478,305),(1800,305),lw=4); line([(1590,305),(1590,430),(1180,430),(1180,318)],TEAL,5,ez(b[1]+1.4,1.2),True); text(1385,474,'output goes back in, same weights',28,TEAL,1,an='c')
    with al(ez(b[2]+.2)):
        text(1130,560,'Inside one block',30,INK,1)
        for i,(n,sb,c) in enumerate((('7×7 filter','mixes neighbors',B),('Linear up','C to 4C channels',V),('Linear down','4C back to C',V))):
            with al(ez(b[2]+.5+i*1.1)): x=1130+i*240; bx(x,590,215,110,n,c,27,sb); (ar((x-23,645),(x-3,645),lw=3) if i else None)
        q=ez(b[2]+4.6,.9); text(1130,765,'Where the weights are (stage 4 width)',26,INK,2); box(1130,785,700*q,54,GRB,r=4); box(1130,785,14*q,54,TM,r=2)
        with al(ez(b[2]+5.2)): text(1160,821,'channel mixing: about 99%',26,'#FFFFFF',1); text(1130,875,'filter: under 1%',26,TEAL,1)
    note('Real lines from the authors’ recurrent_cnn.py. “midloop” is an option that runs the first and last block only once.')
def s06(b):
    for k,(n,t,c,N,sub) in enumerate((('Looped ConvNeXt',b[1]+.1,B,10,'11.87M parameters'),('Looped ViT-5',b[1]+1.7,V,6,'11.40M parameters'))):
        y=220+k*230
        with al(ez(b[0]+.5)): text(90,y+60,n,38,TEAL if k==0 else DG,1); text(90,y+106,sub,28,INK)
        for i in range(N):
            with al(ez(t+i*.09)): box(620+i*98,y+20,82,82,TM if k==0 else GRB,TEAL if k==0 else DG,2.5,12)
        with al(ez(t+.9)): text(620,y+148,('10 distinct blocks at four image sizes','6 distinct blocks at one image size')[k],28,INK,2)
    with al(ez(b[2]+.2)):
        text(90,730,'Passes',32,INK,1)
        for i in range(6): 
            with al(ez(b[2]+.8+i*.2)): bx(620+i*98,690,82,62,str(i+1),('#FFFFFF',INK),30)
        text(1240,730,'a separate model for each',28,MUT)
    with al(ez(b[2]+3.2)): box(90,790,1740,96,NEU,None); text(960,848,'300 epochs from scratch  ·  each uses the training recipe suited to it',31,INK,2,an='c')
    note('Tables 2 and 9. Batch size, learning rate and validation crop differ between the two recipes.')
CN=[79.62,81.01,81.26,81.53,81.46,81.55]; VF=[75.35,77.79,78.86,78.44,74.86,73.19]; VM=[75.35,77.41,78.90,79.25,79.47,79.50]
def s07(b):
    x0,x1,y0,y1=190,1190,850,230; X=lambda r:lerp(x0+40,x1-40,(r-1)/5); Y=lambda v:lerp(y0,y1,(v-72)/11)
    with al(ez(b[0]+.1)): axes(x0,x1,y0,y1,[(v,(v-72)/11) for v in(73,75,77,79,81,83)],[(r,(X(r)-x0)/(x1-x0)) for r in range(1,7)],24); text(x0,206,'ImageNet accuracy, %',26,INK,2); text(690,918,'number of passes',26,INK,2,an='c')
    def ser(D,c,t,n,dy,dash=None):
        P=[(X(i+1),Y(v)) for i,v in enumerate(D)]; curve(P,c,t,2,7,dash)
        for i,p in enumerate(P):
            with al(ez(t+i*.4,.3)): dot(*p,9,c)
        with al(ez(t+2)): text(1200,P[-1][1]+dy,n,28,c,1)
    ser(CN,BL,b[0]+.6,'ConvNeXt 81.55',10); ser(VF,'#A9AEB6',b[1]+1.6,'ViT, all six blocks 73.19',10); ser(VM,DG,b[2]+.2,'ViT, middle four 79.50',10)
    with al(ez(b[3]+.4)): line([(X(1)-24,Y(79.4)),(X(1)-24,Y(75.6))],COR,5); text(X(1)+22,Y(79.4),'4.3 points apart before looping',27,COR,1)
    with al(ez(b[3]+4.4)): box(1290,560,540,150,'#FFFFFF',LINE,2); text(1316,606,'Gain from looping',28,INK,1); text(1316,650,'ConvNeXt  +1.93',29,BL,1); text(1316,690,'ViT  +4.15',29,DG,1)
def s08(b):
    x0,x1,y0,y1=190,1290,850,230; X=lambda g:lerp(x0,x1,g/16); Y=lambda v:lerp(y0,y1,(v-74)/9)
    CG=[2.58,4.97,7.36,9.75,12.15,14.54]; MG=[2.38,3.93,5.47,7.02,8.57,10.11]
    with al(ez(b[0]+.1)): axes(x0,x1,y0,y1,[(v,(v-74)/9) for v in(75,77,79,81,83)],[(g,g/16) for g in(0,4,8,12,16)],24); text(x0,206,'ImageNet accuracy, %',26,INK,2); text(740,918,'computation per image, GFLOPs',26,INK,2,an='c')
    for D,GG,c,t,n in((CN,CG,BL,b[0]+1.5,'ConvNeXt'),(VM,MG,DG,b[0]+2.8,'ViT, middle four')):
        P=[(X(g),Y(v)) for g,v in zip(GG,D)]; curve(P,c,t,1.4,7)
        for i,p in enumerate(P):
            with al(ez(t+i*.25,.3)): dot(*p,9,c); 
        with al(ez(t+1.4)): text(P[-1][0]+18,P[-1][1]+10,n,28,c,1)
    with al(ez(b[1]+.6)):
        line([(X(9.93),Y(81.35)),(X(9.93),Y(79.68))],COR,5); text(X(10.15),Y(80.4),'2.0 points',27,COR,1)
        box(1400,250,430,220,'#FFFFFF',LINE,2); text(1426,300,'At about 10 GFLOPs',28,INK,1); text(1426,360,'ConvNeXt, 4 passes: 81.53',26,BL,2); text(1426,410,'ViT, 6 passes: 79.50',26,DG,2)
    with al(ez(b[2]+.3)):
        box(1400,500,430,250,TL,TM,2); text(1426,550,'Half the computation',28,TEAL,1); text(1426,610,'ConvNeXt, 2 passes:',26,INK,2); text(1426,645,'81.01 at 4.97 GFLOPs',26,INK,2); text(1426,700,'still ahead',26,TEAL,1)
def s09(b):
    R=[('Atto',76.2,76.37,8.0,'+0.17'),('Femto',78.0,79.14,5.6,'+1.14'),('Pico',79.7,79.89,3.3,'+0.19'),('Nano',81.2,82.17,3.8,'+0.97')]
    with al(ez(b[0]+.1)): text(90,226,'Size',27,MUT,2); text(330,226,'Accuracy: normal, then looped',27,MUT,2); text(1130,226,'Gain',27,MUT,2); text(1370,226,'Extra computation',27,MUT,2)
    for i,(n,a,c,x,g) in enumerate(R):
        y=250+i*150; t=b[0]+.4+i*.5; hi=(ez(b[1],.4)*(1-ez(b[2],.4)) if i==0 else ez(b[2],.4) if i==3 else 0)
        with al(hi): box(74,y-4,1772,140,'#EDF5FB',TM,3)
        with al(ez(t)):
            text(90,y+80,n,36,INK,1); q=ez(t+.2,.8)
            box(330,y+14,560*(a-74)/9*q,46,GRB,r=4); box(330,y+68,560*(c-74)/9*q,46,TM,r=4); text(330+560*(a-74)/9+14,y+48,f'{a:.1f}',27,MUT,2); text(330+560*(c-74)/9+14,y+102,f'{c:.2f}',27,TEAL,1)
            text(1130,y+82,g,40,TEAL,1)
        with al(ez(t+.8)): box(1370,y+34,46*x*ez(t+.8,.8),62,'#E3A08F',r=4); text(1370+46*x+14,y+76,f'{x}×',32,COR,1)
    note('Bars start at 74%. Normal ConvNeXt V2 scores are published results; the looped models were trained by the authors. Parameter counts are within 6%.')
def s10(b):
    R=[('one block, nine times','three blocks, three times',79.89,80.95),('mostly one or two blocks','three per stage',76.37,79.14),('three blocks, ten times','ten blocks, three times',79.45,81.64)]
    with al(ez(b[0]+.1)): text(90,226,'Same computation in each pair',30,INK,1)
    for i,(p,q,u,v) in enumerate(R):
        y=250+i*165; t=(b[0]+.5 if i==0 else b[1]+.3+i*.6)
        with al(ez(t)):
            g=ez(t+.2,.8); box(90,y+4,560*(u-74)/9*g,54,GRB,r=4); box(90,y+68,560*(v-74)/9*g,54,TM,r=4)
            text(104+560*(u-74)/9,y+42,f'{u:.2f}   {p}',27,INK,2); text(104+560*(v-74)/9,y+106,f'{v:.2f}   {q}',27,TEAL,1)
    x0,x1,y0,y1=1180,1790,650,270; X=lambda r:lerp(x0+20,x1-20,(r-1)/5); Y=lambda v:lerp(y0,y1,(v-79)/3)
    with al(ez(b[2]+.1)): text(1120,226,'Ten blocks, more passes',30,INK,1); axes(x0,x1,y0,y1,[(v,(v-79)/3) for v in(79,80,81,82)],[(r,(X(r)-x0)/(x1-x0)) for r in range(1,7)],23); text(1485,720,'passes',25,INK,2,an='c')
    P=[(X(i+1),Y(v)) for i,v in enumerate(CN)]; curve(P,BL,b[2]+.5,1.6,7); 
    with al(ez(b[2]+2)): dot(*P[3],13,COR); text(P[3][0],P[3][1]-26,'81.53',28,COR,1,an='c')
    with al(ez(b[2]+2.6)): box(1120,765,710,120,TL,TM,3); text(1475,816,'Four passes: 0.02 points behind six,',28,TEAL,1,an='c'); text(1475,856,'with 33% less computation',28,INK,2,an='c')
    note('Bars start at 74%.')
DC=[47.92,57.48,61.32,63.12,64.0,64.82,65.33,65.93,66.34,66.83,67.33,67.65,67.75,67.75,67.72]
DV=[(20,42.14),(40,54.75),(60,59.57),(80,61.36),(100,62.2),(120,63.0),(140,63.48),(160,63.9),(180,64.47),(200,64.92),(220,65.57),(260,66.59),(280,66.64),(300,66.66)]
def s11(b):
    x0,x1,y0,y1=170,900,820,260; X=lambda e:lerp(x0,x1,e/300); Y=lambda v:lerp(y0,y1,(v-40)/32)
    with al(ez(b[0]+.2)): axes(x0,x1,y0,y1,[(v,(v-40)/32) for v in(40,50,60,70)],[(e,e/300) for e in(0,100,200,300)],24); text(x0,232,'Nearest-neighbor accuracy, %',26,INK,2); text(535,890,'training epochs',26,INK,2,an='c')
    curve([(X(20*(i+1)),Y(v)) for i,v in enumerate(DC)],BL,b[1]+.2,2.6,7); curve([(X(e),Y(v)) for e,v in DV],GRB,b[1]+.6,2.6,7)
    with al(ez(b[1]+3)): text(890,Y(67.72)-22,'67.72',28,BL,1,an='r'); text(890,Y(66.66)+42,'66.66',28,DG,1,an='r')
    with al(ez(b[2]+.1)): text(1020,240,'With a simple classifier on top',28,INK,1)
    bars(1020,262,[('Looped ConvNeXt',70.59,TM),('Looped ViT',66.81,GRB)],b[2]+.4,100,430,270,50,64,'{:.1f}')
    with al(ez(b[3]+.1)): text(1020,470,'Nearest neighbor, with larger models',28,INK,1)
    bars(1020,492,[('Looped ConvNeXt',67.7,TM),('Looped ViT',66.7,GRB),('ResNet-50',65.6,'#C9CDD3'),('Normal ViT-S',72.8,'#C9CDD3')],b[3]+.3,100,430,270,50,64,'{:.1f}',.3)
    with al(ez(b[3]+2)): 
        for i,s in enumerate(('3.4M','3.7M','23.5M','21.7M')): text(1830,528+i*64,s,26,MUT,2,an='r')
        text(1830,470,'parameters',22,MUT,an='r'); box(1020,775,810,100,'#FBEDEA',COR,2); text(1425,836,'Bigger, unlooped transformers still win',30,COR,1,an='c')
    note('Curves read from the authors’ vector figure. ResNet-50 and ViT-S scores are from the original DINO paper.')
def s12(b):
    with al(ez(b[0]+.2)):
        import random; r=random.Random(3)
        for k in range(5):
            x=130+k*350
            for i in range(9):
                for j in range(9):
                    n=r.random(); d=math.hypot(i-4.4,j-4); tgt='#5B9AC8' if d<2.6 else '#F3D9A4' if d<3.6 else '#DDE8D8'
                    if ez(b[0]+.5+k*.7,.4)>.02:
                        with al(ez(b[0]+.5+k*.7,.4)): box(x+j*19,210+i*19,18,18,mix(tgt,mix('#FFFFFF','#444B55',n),1-k/4),None,0,2)
            if k: 
                with al(ez(b[0]+.5+k*.7)): ar((x-155,296),(x-22,296),c=MUT,lw=4)
        text(215,420,'noise',28,MUT,2,an='c'); text(1615,420,'image',28,MUT,2,an='c')
    with al(ez(b[1]+.1)): text(90,490,'One cleaning step',32,INK,1)
    W=[(170,250,'32×32'),(470,180,'16×16'),(840,120,'8×8'),(1210,180,'16×16'),(1510,250,'32×32')]
    for i,(x,h,s) in enumerate(W):
        with al(ez(b[1]+.6+i*.7)):
            w=200; y=660-h/2; box(x,y,w,h,TM if i==2 else '#FFFFFF',TEAL if i==2 else '#8A8F98',3,14); text(x+w/2,672,s,32,'#FFFFFF' if i==2 else INK,1,an='c')
            if i: px=W[i-1][0]+w; ar((px+10,660),(x-10,660),c=INK,lw=4)
    with al(ez(b[2]+.2)): line([(1040,625),(1090,625),(1090,560),(790,560),(790,625),(834,625)],TEAL,5,ez(b[2]+.3,1.1),True); text(940,545,'× 4',34,TEAL,1,an='c')
    with al(ez(b[2]+1.4)): text(940,790,'looped',30,TEAL,1,an='c'); text(420,850,'normal blocks, run once',27,MUT,2,an='c'); text(1460,850,'normal blocks, run once',27,MUT,2,an='c')
    note('Drawn from the paper’s description; the picture strip is an illustration. The hourglass ConvNeXt also passes each block’s state to its next pass.')
def s13(b):
    def pan(x,ti,rows,t,mx):
        with al(ez(t)): text(x,232,ti,32,INK,1)
        for i,(n,v,c) in enumerate(rows):
            y=262+i*76+(i//2)*44; q=ez(t+.4+i*.3,.8)
            with al(ez(t+.2)): text(x,y+42,n,28,INK,2)
            box(x+200,y,480*v/mx*q+1,58,c,r=4)
            with al(q): text(x+216+480*v/mx,y+41,f'{v:.2f}',29,INK,1)
    with al(ez(b[0])): text(1830,196,'',10)
    pan(90,'Hourglass',[('ConvNeXt',3.80,TM),('SiT',4.67,GRB),('ConvNeXt',18.93,TL),('SiT',24.97,'#D3D6DB')],b[0]+.3,26)
    pan(1000,'Flat grid',[('ConvNeXt',4.71,TM),('SiT',4.52,GRB),('ConvNeXt',18.65,TL),('SiT',18.49,'#D3D6DB')],b[1]+.2,26)
    with al(ez(b[0]+1.5)):
        for x in(90,1000): text(x,632,'Dark: with guidance. Light: without. Lower is better.',25,MUT)
    with al(ez(b[2]+.1)):
        box(90,690,1740,170,NEU,None); text(130,750,'Moving the loop to a small grid cuts computation by about three quarters.',31,INK,2); text(130,810,'The ConvNet kept its quality there. The transformer’s got worse without guidance.',31,TEAL,1)
    note('FID, 50,000 images, 800K training steps, about 104M parameters. Hourglass ConvNeXt loops 3 blocks; the other three models loop 6.')
def s14(b):
    with al(ez(b[0]+.3)):
        text(90,236,'During fine-tuning',30,INK,1)
        for i in range(4):
            x=90+i*330; bx(x,262,190,84,f'stage {i+1}',B,30); (ar((x-130,304),(x-8,304),lw=4) if i else None)
            line([(x+160,350),(x+160,400),(x+30,400),(x+30,352)],TEAL,4,ez(b[0]+3+i*.4,.7),True); text(x+95,436,'× 2',28,TEAL,1,an='c')
    R=[('Atto, all four stages',76.7,77.34,'+0.64'),('Nano, all four stages',81.9,81.89,'−0.01'),('Nano, last two stages',81.9,82.12,'+0.22'),('Tiny, all four stages',83.0,83.31,'+0.31')]
    with al(ez(b[1])): text(500,500,'Published',25,MUT,2,an='l'); text(720,500,'Looped',25,MUT,2); text(960,500,'Change',25,MUT,2)
    for i,(n,a,c,d) in enumerate(R):
        y=516+i*92; hi=ez(b[2]+.2) if i==2 else 0
        with al(hi): box(74,y,1772,84,TL,TM,3)
        with al(ez(b[1]+.2+i*.4)):
            text(90,y+54,n,29,INK,2); text(500,y+54,f'{a:.1f}',32,MUT,2); text(720,y+54,f'{c:.2f}',32,TEAL,1); v=float(d.replace('−','-')); text(960,y+54,d,34,TEAL if v>0 else COR,1); box(1140,y+20,640*max(v,.008)/.7*ez(b[1]+.6+i*.4,.8),46,TM if v>0 else COR,r=4)
    note('Compared with the published score of the same model. Looping doubles the computation of the repeated stages.')
def s15(b):
    D=[('ConvNeXt, stage 3',[5.8,13.1,15.7],TM,TEAL,b[1]+1.2),('ViT',[3.6,15.7,24.5],GRB,DG,b[2]+.2)]
    with al(ez(b[0]+.2)):
        for k,p in enumerate(('pass 1','pass 3','pass 5')): text(620+k*370,226,p,30,INK,1,an='c')
    for r,(n,P,c,e,t) in enumerate(D):
        y=246+r*330
        with al(ez(b[0]+.3)): text(90,y+150,n,33,e,1); text(90,y+190,'14×14 grid',25,MUT)
        for k,v in enumerate(P):
            cx=620+k*370; q=ez(t+k*.7,.7)
            with al(ez(b[0]+.4)): box(cx-145,y,290,290,'#FFFFFF',GRB,2,4)
            if not G.probe and q>.01:
                w=290*math.sqrt(v/100)
                for m in range(9,0,-1):
                    ww=min(286,w*m/3.2)
                    with al(.16*q): box(cx-ww/2,y+145-ww/2,ww,ww,c,None,0,ww*.3)
                with al(q): box(cx-w/2,y+145-w/2,w,w,None,INK,3.5,2)
            with al(q): text(cx+138,y+278,f'{v}%',29,INK,1,an='r')
    with al(ez(b[1]+.2)): text(1530,330,'The square holds',28,INK,2); text(1530,368,'half of the influence',28,INK,2); text(1530,406,'on the middle point',28,INK,2)
    note('Square sizes are to scale; the shading is an illustration. Measured on 100 images with one model of each kind.')
TC=[5.54,16.28,42.3,60.95,66.15,67.72,67.95,67.54,66.83,65.43,63.25,59.61]; TV=[5.82,15.42,34.26,55.96,64.85,66.66,64.9,48.31,32.97,21.66,13.55,8.13]
def s16(b):
    x0,x1,y0,y1=190,1240,850,240; X=lambda p:lerp(x0+30,x1-30,(p-1)/11); Y=lambda v:lerp(y0,y1,v/75)
    with al(ez(b[0]+.1)): axes(x0,x1,y0,y1,[(v,v/75) for v in(0,20,40,60)],[(p,(X(p)-x0)/(x1-x0)) for p in range(1,13)],24); text(x0,212,'Nearest-neighbor accuracy, %',26,INK,2); text(715,918,'passes used at test time',26,INK,2,an='c'); line([(X(6),y0),(X(6),y1)],MUT,2.5,1,False,[9,8]); text(X(6),232,'trained with 6',25,MUT,2,an='c')
    curve([(X(i+1),Y(v)) for i,v in enumerate(TC[:6])],BL,b[0]+1,1.5,7); curve([(X(i+1),Y(v)) for i,v in enumerate(TV[:6])],GRB,b[0]+1.3,1.5,7)
    curve([(X(i+6),Y(v)) for i,v in enumerate(TC[5:])],BL,b[1]+.4,2,7); curve([(X(i+6),Y(v)) for i,v in enumerate(TV[5:])],GRB,b[2]+.2,2,7)
    with al(ez(b[1]+.8)): dot(X(7),Y(67.95),12,BL); box(1310,250,520,190,TL,TM,2); text(1340,306,'ConvNeXt',30,BL,1); text(1340,356,'6 passes 67.72',28,INK,2); text(1340,402,'7 passes 67.95   8 passes 67.5',28,INK,2)
    with al(ez(b[2]+1)): box(1310,480,520,190,GR,GRB,2); text(1340,536,'ViT',30,DG,1); text(1340,586,'6 passes 66.66',28,INK,2); text(1340,632,'8 passes 48.3   12 passes 8.1',28,INK,2)
    note('Self-supervised (DINO) models. Values read from the authors’ vector figure; 67.72, 67.95 and 66.66 are printed in the paper.',958 if 0 else 926,1310) if 0 else None
    with al(ez(b[0]+.5)): text(1310,740,'DINO models. Values read from',23,MUT); text(1310,772,'the authors’ vector figure 4b.',23,MUT)
def s17(b):
    with al(ez(b[0]+.1)): text(90,236,'Classifier (LC-A)',32,TEAL,1)
    for i,(n,a,g,t) in enumerate((('All 6 passes','76.31%','4.40 GFLOPs',.4),('Stop after 5','76.28%','3.93 GFLOPs',2))):
        with al(ez(b[0]+t)):
            y=262+i*150; box(90,y,760,130,TL if i else '#FFFFFF',TM,3); text(120,y+54,n,30,INK,1); text(120,y+100,g,27,MUT,2); text(820,y+82,a,42,TEAL,1,an='r')
    with al(ez(b[0]+5)): text(90,610,'11% less computation, 0.04 points lost',30,TEAL,1)
    with al(ez(b[1]+.1)): text(960,236,'Image generator, FID with guidance',32,TEAL,1); text(960,274,'lower is better',25,MUT)
    R=[('4 passes',6.97,6.98),('Stop after 3',49.68,7.22)]
    for i,(n,u,v) in enumerate(R):
        y=300+i*190
        with al(ez(b[1]+.4+i)): text(960,y+30,n,29,INK,1); box(960,y+44,620*u/50*ez(b[1]+.6+i,.8),50,GRB,r=4); text(976+620*u/50,y+80,f'{u:.2f}',29,DG if not i else COR,1)
        with al(ez(b[2]+.4+i*.5)): box(960,y+102,620*v/50*ez(b[2]+.5+i*.5,.8),50,TM,r=4); text(976+620*v/50,y+138,f'{v:.2f}',29,TEAL,1)
    with al(ez(b[2]+.2)): box(960,712,40,34,GRB,r=4); text(1014,740,'normal training',27,INK); box(1300,712,40,34,TM,r=4); text(1354,740,'plus a goal at an earlier pass',27,INK)
    with al(ez(b[2]+2)): box(90,790,1740,100,NEU,None); text(960,852,'If you want to stop early, train for it',34,INK,1,an='c')
    note('Generator scores are FID on 10,000 images after 450K training steps.')
def s18(b):
    with al(ez(b[1]+.1)): text(90,236,'Follows shape, not texture (%)',31,INK,1)
    bars(90,262,[('ConvNeXt, 4 passes',30,TM),('ViT, 6 passes',43,GRB)],b[1]+1.5,100,420,330,60,80,'{:.0f}%',2)
    with al(ez(b[0]+1)):
        text(90,500,'The test: an outline of one thing, the skin of another',28,INK,2)
        box(90,525,720,250,'#FFFFFF',LINE,2)
        if not G.probe:
            for i in range(12):
                for j in range(3): line([(130+i*20,570+j*60),(140+i*20,585+j*60),(130+i*20,600+j*60)],GRB,3)
        text(255,755,'elephant skin',25,MUT,2,an='c'); text(450,660,'+',44,INK,1,an='c')
        if not G.probe and G.alpha>.01: poly([(520,715),(520,600),(545,560),(570,592),(630,592),(655,560),(680,600),(680,715)],'#FFFFFF',INK,4)
        text(600,755,'cat outline',25,MUT,2,an='c')
    with al(ez(b[2]+.1)): text(980,236,'Accuracy kept after damage (%)',31,INK,1); box(980,258,34,28,TM,r=4); text(1026,282,'ConvNeXt',25,INK); box(1170,258,34,28,GRB,r=4); text(1216,282,'ViT',25,INK)
    for i,(n,u,v) in enumerate((('Blur',41,55),('Noise',77,81),('Pixelate',59,70),('Half the patches gone',88,83),('Half gone, off the ViT grid',89,61))):
        y=310+i*112
        with al(ez(b[2]+.4+i*.55)): text(980,y+22,n,27,INK,2); q=ez(b[2]+.5+i*.55,.7); box(980,y+32,720*u/100*q,30,TM,r=3); box(980,y+66,720*v/100*q,30,GRB,r=3); text(992+720*u/100,y+57,str(u),25,TEAL,1); text(992+720*v/100,y+91,str(v),25,DG,1)
    note('ConvNeXt with four passes and ViT with six, which cost about the same. The best ConvNeXt shape score at any pass count was 32%.')
def s19(b):
    cards([('One training run each','No repeats, so small gaps such as 0.17 points could be chance. This is a preprint.',b[0]+.1,TM),
     ('Speed wasn’t measured','The paper counts operations. Real speed depends on the chip and the software.',b[1]+.1,COR),
     ('Not purely local','GRN measures each channel’s strength over the whole image, so some global information is shared.',b[2]+.1,'#D99A45'),
     ('Abstract and Table 6 disagree','24.97 and 4.67 are the six-block SiT. The three-block one scores 24.85 and 4.91.',b[3]+.1,GRB)])
    note('For this video the code was read but not run. Parameter, computation and reach numbers were recalculated from the paper’s formulas and match.')
def s20(b):
    cards([('Small and looped: convolutions won','Classification 81.5 vs 79.5 · No labels 67.7 vs 66.7 · Images 3.80 vs 4.67 (lower is better)',b[0]+.2,TM),
     ('Looping adds accuracy without adding memory','It costs extra computation, and four passes were about enough',b[1]+.2,TEAL),
     ('Promising for small devices','Not proof that ConvNets beat transformers in general: larger, unlooped ones weren’t beaten',b[2]+.2,'#D99A45')],230,200,170)
