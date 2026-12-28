import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math'); sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from mcom import *
# as in the paper: orange (w) = shared weights, purple (p) = a separate copy, gray = the normal model. blue (in) = the document, green (out) = good, red (err) = mistakes, yellow = look here
CH=['1 Introduction','2 Setup','3 What to share','4 Learning by heart','5 Fewer tokens','7 Conclusion']
kit.SEC={0:'#DDE1E8',1:TX['in'],2:TX['w'],3:TX['yellow'],4:TX['out'],5:TX['p']}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','A second look'),'s02':(1,'Section 2','A second pass for a finished model'),'s04':(1,'Section 2','Two orders'),'s05':(1,'Section 2','Share only the experts'),'s06':(2,'Section 3','The price of a full copy'),'s07':(2,'Section 3','Which loop works best?'),
's08':(3,'Section 4','Learning by heart'),'s09':(3,'Section 4.1','Better on new examples'),'s11':(3,'Section 4.2','The hard test'),'s12':(3,'Section 4.2','Drifting apart'),'s13':(4,'Section 5','More tasks solved'),'s14':(4,'Section 5','Fewer words'),'s15':(5,'Limits','What to keep in mind'),'s16':(5,'Section 7','In short')}
FIG={'s02':'Drawn from Figure 2','s04':'Drawn from Figure 2, also Section 3','s05':'Drawn from Figure A.1','s06':'Figure 1a','s07':'Figures 3 and 5','s08':'Table E.1','s09':'Figure 6','s11':'Table E.2','s12':'Figure 7c','s13':'Figure 5c','s14':'Figure 9a','s15':'Sections 2 and 3'}
def upto(t): return al(1-ez(t-.3,.3))
def glow(x,y,w,h,t,c='yellow'):
    with al(ez(t)): box(x,y,w,h,None,TX[c],5,14)
def guy(x,y,r,c,t):
    "a small person, y = middle"
    with al(ez(t,.3)): dot(x,y-r*.9,r*.8,P[c][1]); box(x-r*1.25,y+r*.1,r*2.5,r*1.5,P[c][1],None,0,r*.6)
def doc(x,y,k,w=60,h=74,n=6):
    "the document, x y = middle, k of its n lines already improved (green)"
    box(x-w/2,y-h/2,w,h,P['in'][0],P['in'][1],3,6); g=(h-h*.16)/n
    for i in range(n): box(x-w*.38,y-h/2+h*.11+i*g,w*.76*[1,.8,.95,.7,.9,.6][i],g*.5,P['out'][1] if i<k else P['gray'][1],None,0,3)
def floor_(x,y,w,c,t,n=5,h=96):
    with al(ez(t)): box(x,y,w,h,P[c][0],P[c][1],3,6)
    for j in range(n): guy(x+w*.3+j*(w*.6/(n-1 or 1)),y+h/2,19 if w>390 else 17,c,t+.1)
def at(pts,q):
    D=[math.dist(a,b) for a,b in zip(pts,pts[1:])]; rem=sum(D)*q
    for a,b,d in zip(pts,pts[1:],D):
        if rem<=d and d: return lerp(a[0],b[0],rem/d),lerp(a[1],b[1],rem/d)
        rem-=d
    return pts[-1]
FY=lambda i:816-i*108
def s00(b):
    title_slide(b[0],['Scaling Looped','Language Models'],['Regularization and Efficiency in Depth'],'Boyi Zeng, Jianyu Wei, Bo Yang, and others','Xiaomi, Shanghai Jiao Tong University  ·  December 2026',[('Paper','arxiv.org/abs/2612.13385')])
    for i in range(4): floor_(1330,620-i*108,400,'w' if i in(1,2) else 'gray',-1)
    line([(1740,452),(1800,452),(1800,600),(1746,600)][::-1] if 0 else [(1744,440),(1805,440),(1805,570),(1750,570)],TX['w'],9,1,True)
def s01(b):
    if G_()<b[2]-.05:
        g,z=cue(0,'floor by floor'),cue(0,'at the top'); m,o=cue(1,'build more'),cue(1,'Or you send'); n=cue(1,'with new'); s=cue(1,'some of the same')
        for i in range(4): floor_(150,FY(i),620,'gray',.1+i*.15)
        if G_()<b[1]-.05:
            q=lin(g,z-g); k=min(6,int(q*6.01)); doc(225,lerp(FY(0),FY(3),q)+48,k)
            with al(ez(.8)): doc(1310,520,k,300,390)
            label(1310,790,'the document',.9,'in',46); label(1310,850,'better on every floor',cue(0,'improve'),'out',44)
        else:
            for i in (4,5): floor_(150,FY(i),620,'p',m+(i-4)*.4)
            label(790,FY(4)+8,'new people',n,'p',44,'l',300)
            for i in range(4): floor_(1130,FY(i),620,'w' if i in(1,2) and G_()>s else 'gray',o+i*.1)
            path([(1755,FY(2)+48),(1815,FY(2)+48),(1815,FY(1)+70),(1758,FY(1)+70)],s,TX['w'],8); label(1440,FY(4)+60,'the same people again',s+.4,'w',46,w=640)
            q=lin(s+.6,2.8); L=[FY(1),FY(2),FY(1),FY(2),FY(3)]; 
            if q>0: u=min(3.999,q*4); i=int(u); doc(1205,lerp(L[i],L[i+1],u-i)+48,min(6,2+int(u)))
            else:
                with al(ez(o)): doc(1205,FY(0)+48,1)
            with upto(o+99): doc(225,lerp(FY(3),FY(5),lin(n,1.4))+48,min(6,4+int(2*lin(n,1.4))))
    else:
        t=cue(2,'But careful'); u=cue(2,"This paper"); y=560
        label(960,270,'looping: the same layers again',cue(2,"It's called"),'w',52)
        with al(ez(t)): dot(470,y,34,P['gray'][1])
        label(470,700,'earlier tests',t,'gray',46); label(470,760,'tens of billions of weights, at most',t+.8,'gray',36)
        with al(ez(u)): dot(1330,y,200*ez(u,.9),P['w'][1])
        label(1330,840,'this paper: about 700 billion',u+.5,'w',46)
        note('A sketch: the circles are not exact.')
X0=106; DX=36.5
def bars47(y,t,h=120,lit=None,every=.02):
    for i in range(47):
        on=lit is not None and 2<=i<=23 and G_()>lit
        with al(ez(t+i*every,.25)): box(X0+i*DX,y,30,h,P['w' if on else 'gray'][0],P['w' if on else 'gray'][1],3 if on else 2,5)
def s02(b):
    if G_()<b[1]-.05:
        A=(.1,cue(0,'The document'),cue(0,'the people')); W_=((cue(0,'are layers'),'layers','gray'),(cue(0,'notes on'),'notes on the text','in'),(cue(0,'the weights'),'weights','w'))
        for i in range(3):
            x=370+i*590; t=A[i]
            with al(ez(t)): box(x-250,230,500,600,None,LINE,3,16)
            if i==0:
                for j in range(3): floor_(x-190,270+j*108,380,'gray',t+j*.1,4)
            elif i==1:
                with al(ez(t)): doc(x,425,4,220,290)
            else:
                guy(x,365,62,'w',t); 
            arrow((x,620),(x,690),W_[i][0]-.2,TX[W_[i][2]],7); label(x,770,W_[i][1],W_[i][0],W_[i][2],50,w=480)
        for j,n in enumerate(('0.4','−1.2','0.7')): label(1390+j*160,550,n,cue(0,'the numbers')+j*.25,'w',38)
        return
    s,z=cue(1,'almost half'),cue(1,'This is'); f,h_,w,q=cue(2,'So each'),cue(2,'about half'),cue(2,'on long work'),cue(2,'But in which')
    bars47(290,b[1]-.2,lit=s); label(90,265,'47 layers',cue(1,'47 layers'),INK,44,'l')
    for i in range(22):
        with al(ez(s+.8+i*.05,.25)): box(X0+(i+2)*DX,520,30,120,P['w'][0],P['w'][1],3,5)
    path([(X0+24*DX,430),(X0+24*DX,465),(X0+2*DX+15,465),(X0+2*DX+15,512)],s+.5,TX['w'],7); label(X0+24.6*DX,594,'second pass: 22 layers',z,'w',44,'l',700)
    e=cue(2,'So each'); pulse([(X0,350),(X0+24*DX,350),(X0+24*DX,465),(X0+2*DX,465),(X0+2*DX,580),(X0+24*DX,580)],s+2,s+5,INK,14)
    row(715,[('47','gray',None,f,170),('+',f+.5),('22','w',None,f+.5,170),('=',h_),('69 layers for each word','in',None,h_,640)],130,x=90,sz=50)
    for j in range(5): page(1470+j*66,715,56,80,w+j*.2,'out',seed=j)
    label(1640,850,'long work sessions',w+.5,'out',38,w=380); pulse([(X0,350),(1800,350)],q,q+2.4,TX['yellow'],15)
def cell(x,y,w,h,s,c,t,sz=54):
    with al(ez(t,.35)): box(x,y,w,h,P[c][0],P[c][1],3,9); text(x+w/2,y+h/2+sz*.36,s,sz,INK,1,an='c')
def s04(b):
    t=cue(0,'Layer two'); u=cue(0,'then layer'); v=cue(0,'and so on'); 
    label(90,280,'each layer twice',.1,'gray',46,'l')
    for i,(s,k,q) in enumerate((('2',0,t),('2',1,t+.5),('3',0,u),('3',1,u+.5),('…',0,v),('23',0,v+.4),('23',1,v+.8))):
        x=90+i*200
        if s=='…': label(x+85,400,'…',q,sz=64)
        else: cell(x,315,176,125,s,'w' if k else 'gray',q)
    pulse([(90,470),(1470,470)],t+.4,v+1.4,TX['in'],14)
    if G_()>b[1]-.05:
        A,B=cue(1,'the whole block'),cue(1,'and then'); r=cue(1,'So the second'); g=cue(2,'worked better'); z=cue(2,"But maybe")
        label(90,590,'the whole block twice',b[1],'w',46,'l')
        for k in range(2):
            for i,s in enumerate(('2','3','…','23')):
                x=90+i*165+k*820; q=(A,B)[k]+i*.25
                if s=='…': label(x+70,725,'…',q,sz=64)
                else: cell(x,640,145,125,s,'w' if k else 'gray',q)
        arrow((745,702),(895,702),r,TX['in'],8); label(412,842,'first pass',A+.8,'gray',42); label(1232,842,'second pass',B+.8,'w',42)
        pulse([(90,784),(1550,784)],r+.4,r+3.6,TX['in'],14)
        with al(ez(g)): dot(1690,702,52,P['out'][1]); line([(1666,704),(1684,724),(1716,682)],BG,10)
        label(1690,842,'better',g+.2,'out',46,w=260); pulse([(90,618),(1550,618)],z+.2,z+2.4,TX['yellow'],12)
SP=[(i%8,i//8) for i in range(32)]; PICK={5,12,18,27}
def desk(x,c,t,name,h=330):
    with al(ez(t)): box(x,350,360,h,P[c][0],P[c][1],4,14)
def s05(b):
    d,s,p=cue(0,'a front desk'),cue(0,'many specialists'),cue(0,'The desk picks'); r,e,w=cue(1,'the router'),cue(1,'picks a few experts'),cue(1,'nearly all'); sh,o,a=cue(2,'shares only'),cue(2,'its own router'),cue(2,'its own attention'); n,m,q=cue(3,'a new front'),cue(3,'the same spec'),cue(3,'What does')
    x0=560
    with al(ez(s)): box(x0,270,800,470,P['w'][0],P['w'][1],5,16)
    for i,(cx_,cy) in enumerate(SP):
        lit=i in PICK and G_()>p+.4
        guy(x0+64+cx_*96,335+cy*115,25,'yellow' if lit else 'w',s+.02*i)
    with al(ez(d)): box(90,350,340,330,P['gray'][0],P['gray'][1],4,14)
    with al(ez(.1)):
        doc(260,560 if G_()<p else 560,2,70,86) if G_()<b[1]-.1 else None
    if G_()<b[1]-.05:
        guy(260,440,38,'gray',d); label(260,740,'front desk',d+.2,'gray',44,w=400); label(960,850,'specialists',s+.3,'w',48)
        for i,k in enumerate(sorted(PICK)): arrow((436,515),(x0+64+SP[k][0]*96-40,335+SP[k][1]*115),p+.5+i*.2,TX['yellow'],4)
    else:
        bx(110,535,300,100,'router','gray',46,None,r); label(960,850,'experts: 98% of the weights in these layers',w,'w',48)
        with al(ez(a-.6 if G_()<b[2]-.05 else a-.6)): pass
        if G_()<b[2]-.05:
            for i,k in enumerate(sorted(PICK)): arrow((436,585),(x0+64+SP[k][0]*96-40,335+SP[k][1]*115),e+i*.2,TX['yellow'],4)
        else:
            label(260,320,'first pass',b[2]+.2,'gray',44,w=400); label(1660,320,'second pass',o-.4,'p',44,w=400); pulse([(430,515),(560,515)],b[2]+.3,sh+1.6,INK,14); pulse([(1490,515),(1360,515)],a+1.6,a+3.6,INK,14); pulse([(430,515),(560,515)],a+1.6,a+3.6,INK,14)
            with al(ez(o-.4)): box(1490,350,340,330,P['p'][0],P['p'][1],4,14)
            bx(1510,535,300,100,'own router','p',44,None,o); bx(110,395,300,100,'attention','gray',44,None,a); bx(1510,395,300,100,'own attention','p',40,None,a+.4)
            arrow((436,515),(552,515),sh+.3,TX['w'],8); arrow((1484,515),(1368,515),o+.4,TX['w'],8)
            glow(1478,338,364,354,n); glow(548,258,824,494,m,'w'); pulse([(260,720),(1660,720)],q,q+1.8,TX['yellow'],15)
def s06(b):
    e,g=cue(0,'with experts'),cue(0,'Then the model'); s,w,k=cue(1,'With shared'),cue(1,'Both do'),cue(1,"Now the small"); W=1150; ex=W*.382
    f=cue(0,'a full copy')
    label(90,265,'size of the model',.1,'gray',40,'l')
    for y,c,t,v,n,p_,tt in ((310,'p',f,.382,'everything copied','+38%',g+.4),(620,'w',s,.0074,'experts shared','+0.74%',cue(1,'less than one'))):
        with al(ez(.1 if y<400 else s)): box(90,y,W,150,P['gray'][0],P['gray'][1],3,8); 
        for i in range(9): guy(170+i*125,y+75,26,'gray',.2 if y<400 else s)
        with al(ez(t)): box(90+W+6,y,max(8,W*v*ez(t,.9)),150,P[c][0] if v>.1 else P['p'][1],P['p'][1],3,8 if v>.1 else 2)
        if v>.1:
            for i in range(4): guy(90+W+70+i*105,y+75,26,'p',e+i*.1)
        label(90,y+205,n,t,'p' if v>.1 else 'w',46,'l'); label(1700 if v>.1 else 1290,y+215 if v>.1 else y+98,p_,tt,'p' if v>.1 else 'w',64,'r' if v>.1 else 'l')
    label(960,905,'both: 69 layers for each word',w,'in',42); pulse([(90,600),(1240,600)],k,k+1.8,TX['yellow'],15)
    note('Extra weights: 271 billion with the full copy, 5.3 billion with shared experts.',888 if 0 else 960) if 0 else None
def s07(b):
    I=(('normal model',23.0,'gray',cue(0,'The normal'),'23%'),('share everything',37.2,'w',cue(0,'Sharing all'),'37%'),('share only the experts',44.0,'w',cue(1,'Sharing only'),'44%'),('full copy',45.1,'p',cue(1,'The full copy'),'45%'))
    label(90,245,'software tasks solved',.1,INK,42,'l')
    hbars(I,y=285,x=600,W=960,h=92,gap=135)
    f=cue(1,'fifty times'); z=cue(1,'So why'); label(1560,882,'50 × as many extra weights',f,'p',44,'r'); glow(586,543,1120,116,z,'out')
    note('DeepSWE, after the full training. Repeating each layer right away was stopped early, at 23%, when the whole block twice was at 39%.')
def s08(b):
    if G_()<b[1]-.05:
        t=cue(0,'Good training'); u=cue(0,'So a model'); st=.5
        label(330,265,'good examples',t,'yellow',46); 
        for i in range(3): page(170+i*110,320,96,130,t+i*.15,'yellow',5,i)
        bx(1330,420,400,220,'model','gray',54,None,.1)
        for i in range(4):
            y=520+i*85; path([(330,470),(330,y),(1315,min(y,630) if i<2 else 630)] if 0 else [(560,390+i*70),(1310,470+i*40)],u+i*st,TX['yellow'],6); label(640,370+i*70 if 0 else 378+i*70,f'{i+1}×',u+.1+i*st,'yellow',42,w=100)
        label(960,830,'the same ones, several times',cue(0,'the same ones'),'yellow',48)
    elif G_()<b[2]-.05:
        t,h_,n=b[1],cue(1,'After a while'),cue(1,'But that'); guy(400,480,110,'in',t); label(400,760,'a student',t+.2,'in',48)
        for i in range(3): page(700+i*30,260+i*16,150,190,t+.4+i*.25,'yellow',5,1)
        label(1000,350,'the same exercises',cue(1,'the same exercises'),'yellow',46,'l'); label(1000,415,'known by heart',h_,'out',46,'l')
        page(730,590,150,190,n,'gray',5,7); label(1000,670,'new exercises',n+.5,INK,46,'l'); label(1000,735,'no help here',n+.9,'err',46,'l')
    else:
        F=chart(330,800,1300,290,'training goes on','size of the mistakes',b[2]-.1); X=(27,40,54,67,87); f=lambda V:[((x-24)/66,(v-.3)/.38) for x,v in zip(X,V)]
        t,u,q=cue(2,'Its mistakes'),cue(2,'But on new'),cue(2,"The question"); label(200 if 0 else 1330,330 if 0 else 260,'normal model',b[2]+.2,'gray',46,'l')
        series(F,f((.494,.444,.407,.368,.333)),'yellow',t,2); label(1330,F(0,.087)[1]+6,'training examples',t+1.4,'yellow',44,'l',500)
        series(F,f((.562,.574,.586,.614,.643)),'err',u,1.8); label(1330,F(0,.9)[1]+12,'new examples',u+1.2,'err',44,'l',500); pulse([F(.04,.69),F(.95,.9)],q,q+2,INK,14)
def s09(b):
    if G_()<b[1]-.05:
        t,u=cue(0,'On examples'),cue(0,'But on new'); k=7600; C=1080
        with al(ez(.1)): line([(C,290),(C,790)],MUT,5)
        label(C,265,'normal model',.1,'gray',42,w=600)
        label(90,425,'read often',t,'yellow',48,'l'); label(90,665,'new',u,INK,48,'l')
        with al(ez(t+.4)): box(C+3,350,.029*k*ez(t+.4,.8),120,P['err'][1],None,0,8)
        label(C+.029*k+25,428,'slightly bigger',cue(0,'slightly'),'err',46,'l',460)
        with al(ez(u+.4)): v=.089*k*ez(u+.4,.9); box(C-3-v,590,v,120,P['out'][1],None,0,8)
        label(C+25,668,'smaller mistakes',cue(0,'are smaller'),'out',46,'l',600)
        label(C,850,'the loop, compared with the normal model',.6,'w',42); note('Examples from sources that were read eight times: +0.029 on known ones, −0.089 on new ones (loss).')
    else:
        t,g,q=b[1]+.2,cue(1,'the bigger'),cue(1,"It could"); label(90,265,'gain on new examples',b[1]-.1,'out',46,'l'); line([(300,770),(1300,770)],MUT,4,ez(b[1]-.1))
        for i,(n,v,tt) in enumerate((('read once',.030,t),('read 8 times',.105,g))):
            x=360+i*520; h=v*3700
            with al(ez(tt)): box(x,768-h*ez(tt,.9),340,h*ez(tt,.9),P['out'][1],None,0,8)
            label(x+170,750-h,f'{v:.3f}',tt+.5,'out',50); label(x+170,840,n,tt,'yellow',46)
        label(1590,470,'extra work',cue(1,"It could"),'in',52,w=440); label(1590,630,'sharing?',cue(1,"It could"),'w',52,w=440)
        note('Difference in loss after the full training. On all new examples together, the loop is 11% lower.')
    pulse([(300,905),(1620,905)],b[1]+6.0,b[1]+8.0,TX['yellow'],12)
R7=(1.1,2.3,3.4,4.6,5.7,6.9); VAN=(1.187,1.198,1.231,1.278,1.328,1.417); UPC=(1.154,1.152,1.184,1.261,1.349,1.437); LOO=(1.159,1.154,1.184,1.214,1.277,1.357)
def s11(b):
    if G_()<b[1]-.05:
        t=cue(0,'It reads'); m=cue(0,'a smaller'); 
        with al(ez(.1)): box(130,300,330,400,P['gray'][0],P['gray'][1],4,14)
        label(295,760,'large model',.2,'gray',44,w=400); bx(560,440,230,260,'','gray',40,None,m); label(675,760,'smaller model',m+.2,'in',44,w=400)
        for i in range(7): page(930+i*126,460,108,150,t+i*.25,'yellow',4,3); label(984+i*126,665,str(i+1),t+.1+i*.25,'yellow',42,w=110)
        label(1365,760,'the same good texts',cue(0,'the same good'),'yellow',44,w=900); return
    F=chart(260,800,1290,290,'readings of the same texts','mistakes on new text, compared with the normal model',b[1]-.2,[('1',1/7.2),('3',3/7.2),('5',5/7.2),('7',7/7.2)]); f=lambda V:[(r/7.2,.68+(v-n)*7) for r,v,n in zip(R7,V,VAN)]
    with al(ez(b[1]+.2)): line([F(0,.68),F(1,.68)],P['gray'][1],7)
    label(1320,F(0,.68)[1]+14,'normal model',b[1]+.4,'gray',46,'l',480)
    t=cue(1,'On new text'); g=cue(1,'Then its'); D=f(UPC); series(F,D[:3],'p',t,1.4); series(F,D[2:],'p',g,1.8); label(1320,F(0,D[-1][1])[1]-24,'full copy',cue(1,'The full copy'),'p',46,'l',480)
    u,z=cue(2,'And it stays'),cue(2,'So the sharing'); series(F,f(LOO),'w',u-1.2,2.4); label(1320,F(0,f(LOO)[-1][1])[1]+14,'loop',cue(2,'The loop'),'w',46,'l',480)
    with al(ez(z)): line([F(6.9/7.2,D[-1][1]-.03),F(6.9/7.2,f(LOO)[-1][1]+.03)],TX['yellow'],7)
    label(1320,F(0,.47)[1]+14,'sharing',z+.2,'yellow',46,'l',480); pulse([F(r,v) for r,v in f(LOO)],z+1,z+3,INK,14)
def team(x,y,c,t,a=1):
    with al(ez(t)*a): box(x,y,330,250,P[c][0],P[c][1],4,14)
    for i in range(6): guy(x+65+(i%3)*100,y+75+(i//3)*110,27,c,t)
def s12(b):
    if G_()<b[1]-.05:
        A=(.2,cue(0,'After the light'),cue(0,'After the heavy')); T2=(cue(0,'two identical'),A[1]+.7,cue(0,"they're far"))
        for i,(n,v,s) in enumerate((('at the start',0,'identical'),('light training',5.2,'5% apart'),('heavy training',79,'79% apart'))):
            x=110+i*600; t=A[i]; d=v*1.9*ez(T2[i],.9); label(x+250,270,n,t,INK,46,w=520); team(x+85,320,'gray',t); 
            with al(.85): team(x+85+d*.55+14,335+d*1.15,'p',t+.3)
            label(x+250,860,s,T2[i]+.3,'p',50,w=520)
        note('Gray: the first set. Purple: its copy. The shift is a sketch of the distance.')
    else:
        o=cue(1,'only one set'); n=cue(1,'so nothing'); k=cue(1,'this tie'); w=cue(1,'And what'); 
        with al(ez(b[1]-.1)): box(620,430,680,290,P['w'][0],P['w'][1],5,16)
        for i in range(12): guy(690+(i%6)*108,505+(i//6)*130,29,'w',o-.2+i*.04)
        bx(120,300,400,130,'first pass','gray',48,None,b[1]); bx(1400,300,400,130,'second pass','p',48,None,b[1]+.3); arrow((525,400),(640,455),o,TX['w'],8) if 0 else path([(320,438),(320,575),(610,575)],o,TX['w'],9); path([(1600,438),(1600,575),(1310,575)],o+.3,TX['w'],9)
        label(960,400,'one set of experts',o,'w',52,w=800); label(960,800,'nothing can drift apart',n,'out',50); glow(604,414,712,322,k); pulse([(320,438),(320,575),(1600,575),(1600,438)],w,w+2,INK,15)
def s13(b):
    T_=(cue(0,'On the software'),cue(0,'In all three')+1.0,cue(0,'In all three')+2.0); o=cue(0,'the model with'); label(1830,255,'tasks solved',.1,MUT,38,'r')
    with al(ez(.3)): box(90,225,40,40,P['gray'][1],None,0,6)
    label(145,258,'normal',.3,'gray',42,'l')
    with al(ez(o)): box(360,225,40,40,P['w'][1],None,0,6)
    label(415,258,'with the loop',o,'w',42,'l'); D=cue(0,"And it doesn't"); T_=(.5,1.2,1.9)
    for i,(n,a,z) in enumerate((('software',23.0,44.0),('office work',35.8,44.3),('own tests',40.5,49.7))):
        x=150+i*590
        for k,(v,c) in enumerate(((a,'gray'),(z,'w'))):
            tt=T_[i] if k==0 else o+.4+i*.7; h=v*8.6
            with al(ez(tt)): box(x+k*220,800-h*ez(tt,.7),200,h*ez(tt,.7),P[c][1],None,0,8)
            label(x+100+k*220,782-h,f'{v:.1f}%',tt+.4,c,46,w=215)
        label(x+210,862,n,T_[i],INK,46)
    e=cue(0,'almost twice'); glow(132,330,456,550,e); note('DeepSWE, AutomationBench, and an internal test of the team.'); pulse([(150,815),(1750,815)],D,D+2,TX['in'],14)
def s14(b):
    if G_()<b[1]-.05:
        t,u,a=cue(0,'as sheets'),cue(0,'With the loop'),cue(0,'about a third'); label(90,410,'normal',.1,'gray',48,'l'); label(90,680,'with the loop',.4 if 0 else u,'w',46,'l')
        for i in range(12): page(420+i*117,315,102,140,t-1.6+i*.13,'gray',5,i)
        for i in range(8): page(420+i*117,585,102,140,u+i*.13,'w',5,i)
        label(1822,505,'122,000 tokens',t+.6,'gray',42,'r'); label(1350,775,'83,000 tokens',u+1.2,'w',42,'r')
        with al(ez(a)): box(420+8*117,585,4*117-15,140,None,TX['out'],4,10,[14,10])
        label(420+10*117-8,668,'a third less',a+.2,'out',46,w=430); note('One sheet stands for about 10,000 tokens. A token is a word or a piece of a word.')
    else:
        l,w,q=cue(1,'in the layers'),cue(1,'instead of'),cue(1,'So is')
        for i in range(4): floor_(170,330+i*108,560,'w' if i in(1,2) else 'gray',b[1]-.1+i*.1)
        path([(735,486),(800,486),(800,620),(740,620)],l,TX['w'],9); label(450,290,'thinking in the layers',l,'w',46,w=720)
        for i in range(8): page(1110+(i%4)*150,340+(i//4)*200,125,170,b[1]+.3+i*.08,'gray',5,i)
        for i in (6,7): 
            with al(ez(w+.5+i*.1)): box(1110+(i%4)*150-6,534,137,182,BG,None,0,4); box(1110+(i%4)*150,540,125,170,None,MUT,3,8,[12,10])
        label(1400,290,'thinking in written words',w-.3,'gray',46,w=800); label(1400,800,'some of it is no longer needed',w+.8,'out',42,w=820); pulse([(735,486),(800,486),(800,620),(740,620)],q,q+1.8,INK,15); note('A sketch.')
def s15(b):
    e=cue(0,'every word'); w=cue(0,'about half more'); label(90,270,'normal',.1,'gray',42,'l'); label(90,400,'with the loop',.5,'w',42,'l')
    for y,n,m,t in ((225,47,0,.2),(355,47,22,.6)):
        for i in range(n+m):
            c='w' if i>=n else 'gray'
            with al(ez(t+i*.015 if i<n else e+.3+(i-n)*.05,.2)): box(420+i*17.6,y,14,70,P[c][1],None,0,3)
    label(420+47*17.6+20,274,'47 layers',.8,'gray',42,'l'); label(1660,404,'69',w,'w',46,'l'); note('A training step took about 1.7 times as long when everything was shared (Appendix A).')
    d,z,s=cue(1,'And the best'),cue(1,'When a small'),cue(1,'sharing everything'); glow(968,488,874,394,s+1.6,'out'); pulse([(100,885),(1820,885)],s+2.6,s+5.2,INK,13); pulse([(100,885),(930,885)],d+1.6,d+3.4,INK,13)
    for i,(h,a,t,t2,c) in enumerate((('finished model','share only the experts',d,d+1.0,'in'),('small model, from zero','share everything',z,s,'yellow'))):
        x=90+i*890
        with al(ez(t)): box(x,500,850,370,NEU,P[c][1],4,16)
        label(x+425,570,h,t,c,48,w=800); label(x+425,820,a,t2,'w',48,w=800)
        for k in range(2):
            X=x+140+k*320; cc=('gray' if k==0 else 'p') if i==0 else 'w'
            with al(ez(t2)): box(X,620,250,56,P[cc][0],P[cc][1],3,8)
            if i: 
                with al(ez(t2)): box(X,686,250,70,P['w'][1],None,0,8)
        if i==0:
            with al(ez(t2)): box(x+140,686,570,70,P['w'][1],None,0,8)
        elif 1:
            with al(ez(t2)): line([(x+396,690),(x+454,690)],TX['w'],8)
def s16(b):
    a,d,k=cue(0,'some of the floors'),cue(0,'a new front'),cue(0,'the specialists')
    for i in range(4): floor_(130,FY(i)-20,620,'w' if i in (1,2) and G_()>a else 'gray',.1+i*.1)
    path([(755,FY(2)+28),(815,FY(2)+28),(815,FY(1)+50),(758,FY(1)+50)],a,TX['w'],9); q=lin(a,2.4); doc(205,at([(0,FY(0)),(0,FY(2)),(0,FY(1)),(0,FY(3))],q)[1]+28,min(6,1+int(q*5)))
    label(440,FY(3)-60,'the same floors, twice',a+.3,'w',46,w=640); label(440,395 if 0 else FY(3)-125,'new front desk, same specialists',d,'p',42,w=700)
    for i,(s,c,t) in enumerate((('hardly grows','w',cue(1,'hardly grows')),('learns less by heart','out',cue(1,'it learns')),('more tasks, fewer words','out',cue(1,'it solves')),('more work for each word','yellow',cue(1,'The price')))): bx(980,235+i*145,810,120,s,c,48,None,t)
    label(1385,880,'arxiv.org/abs/2612.13385',cue(1,'for each word'),TEAL,40)
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s04': [(90, 872, 1460, 0, 1, 9.3)], 's07': [(90, 534, 1428, 0, 0, 9.1), (90, 905, 1616, 0, 1, 9.6)], 's16': [(104, 905, 672, 0, 0, 6.1)]}
moves(globals(),MOVE)
