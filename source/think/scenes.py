import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math'); sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from mcom import *
# blue (in) = loops and steps, green (out) = the guess gets surer, orange (w) = written words and kept notes, yellow = look here, red (err) = worse (as in Figures 1, 2 and 9)
CH=['1 Introduction','3 Steps or guesses','4 Inner state','5 Late loops','6 Loops or words','8 Conclusion']
kit.SEC={0:'#DDE1E8',1:TX['in'],2:TX['err'],3:TX['p'],4:TX['w'],5:TX['yellow']}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','What a loop is'),'s02':(0,'Section 1','Idea 1: one step per loop'),'s03':(0,'Section 1','Idea 2: a second look'),'s04':(1,'Section 3','Stop after every loop'),'s05':(1,'Section 3','The guess mostly gets surer'),'s06':(1,'Section 3','Few results in between'),'s07':(1,'Section 3','But loops can use them'),'s08':(1,'Section 3','More loops soon stop helping'),'s09':(2,'Section 4','Rest, drift or circle'),'s10':(3,'Section 5','Late loops help later words'),
's11':(4,'Section 6','What a loop costs'),'s12':(4,'Section 6','Writing helps more'),'s13':(4,'Section 6','Where loops help'),'s14':(4,'Section 6','Start the next word early'),'s15':(4,'Section 6','Keep fewer notes'),'s16':(5,'Section 8','Limits'),'s17':(5,'Section 8','In short')}
FIG={'s01':'Defined in Section 2','s02':'Drawn from Figure 1a','s03':'Drawn from Figure 1b','s05':'Figure 2a','s06':'Figure 2b','s07':'Figure 3f','s08':'Figure 3b, d','s09':'Drawn from Figure 4','s10':'Drawn from Figure 7c','s11':'Table 1','s12':'Figure 10','s13':'Figure 10','s14':'Drawn from Figure 9','s15':'Drawn from Figure 9'}
def upto(t): return al(1-ez(t-.3,.3))
def glow(x,y,w,h,t,c='yellow'):
    with al(ez(t)): box(x,y,w,h,None,TX[c],5,14)
def check(x,y,t,c='out',r=44):
    k=r/44
    with al(ez(t)): dot(x,y,r,P[c][1]); line([(x-20*k,y+2*k),(x-5*k,y+18*k),(x+22*k,y-16*k)],BG,9*k)
def cross(x,y,t,r=44):
    k=r/44
    with al(ez(t)): dot(x,y,r,P['err'][1]); line([(x-16*k,y-16*k),(x+16*k,y+16*k)],BG,9*k); line([(x-16*k,y+16*k),(x+16*k,y-16*k)],BG,9*k)
def layers(x,y,w,h,t,n=3,c='in'):
    "a group of layers: n flat bars in a frame"
    with al(ez(t)):
        box(x,y,w,h,NEU,P[c][1],4,14); g=(h-24)/n
        for i in range(n): box(x+16,y+14+i*g,w-32,g-8,P[c][0],P[c][1],2,6)
def someone(x,y,k,t,c='out'):
    "a person far away: k = 0 (very blurry) to 1 (sharp)"
    r=78
    with al(ez(t,.4)):
        if k<1:
            for i in range(5):
                q=(1-k)*34; dx,dy=[(0,0),(q,q*.4),(-q,q*.5),(q*.5,-q),(-q*.5,-q*.7)][i]
                with al(.22+.12*k): dot(x+dx,y+dy-r*.8,r,P['gray'][1]); box(x+dx-r*1.4,y+dy+r*.4,r*2.8,r*1.5,P['gray'][1],None,0,r*.6)
        else: dot(x,y-r*.8,r,P[c][1]); box(x-r*1.4,y+r*.4,r*2.8,r*1.5,P[c][1],None,0,r*.6); dot(x-26,y-r*.9,8,BG); dot(x+26,y-r*.9,8,BG); line([(x-26,y-r*.5),(x,y-r*.38),(x+26,y-r*.5)],BG,7)
def s00(b):
    title_slide(b[0],['Do Loops Count as','Reasoning Steps?'],['On the Nature of Recurrence in Pretrained','Looped Language Models'],'Siqi Zhu, Zhanyang Jin, Suozhi Huang, Jiaxuan You','University of Illinois, Princeton University  ·  December 2026',[('Paper','arxiv.org/abs/2612.25599')])
    layers(1400,300,250,300,-1); line([(1660,340),(1760,340),(1760,560),(1668,560)],TX['out'],9,1,True); text(1550,710,'a thought?',50,TX['yellow'],1,an='c')
LP=[(1130,590),(1230,590),(1230,740),(690,740),(690,560),(762,560)]
def s01(b):
    t,u,r,s=.1,cue(0,'Then a group'),cue(0,'The result goes'),cue(0,'the same layers'); v,q,z=cue(1,'the model picks'),cue(1,'But what'),cue(1,'There are two')
    for i,w in enumerate(('The','cat','sat')): bx(100+i*165,430,150,120,w,'gray',46,None,t+i*.15)
    label(340,620,'words',.5,'gray',44); arrow((600,490),(755,490),u,INK,7); layers(775,330,350,320,u+.2); label(950,300,'layers',u+.4,'in',50)
    pulse([(110,415),(560,415)],t+1,u,INK,14); pulse([(950,640),(950,340)],u+1,u+3,INK,15); path(LP,r,TX['yellow'],9); label(960,810,'the same layers again',s,'yellow',50); pulse(LP,s+.2,s+2,INK,16); pulse(LP,s+2.1,s+3.8,INK,16)
    arrow((1260,490) if 0 else (1140,490),(1440,490),v-.3,INK,7); bx(1455,430,300,120,'down','out',52,None,v); label(1605,620,'next word',v+.3,'out',44); pulse(LP,q,q+1.6,INK,16)
    label(1605,300,'step?',z,'in',50); label(1605,365 if 0 else 240,'',z)
    label(1605,370,'second look?',z+.7,'out',50,w=460)
N=['Alice','green','silver','Tokyo']
def chain(y,t,c='gray',lit=None,k=4,w=280,x0=200,dx=420,h=130):
    for i in range(k):
        x=x0+i*dx; bx(x,y,w,h,N[i],c if not lit or lit[i] is None or G_()<lit[i] else 'in',50,None,t[i]); 
        if i: arrow((x-dx+w+10,y+h/2),(x-12,y+h/2),t[i],INK,6)
def s02(b):
    a,g,s,k,q=cue(0,'Alice leads'),cue(0,'to green'),cue(0,'to silver'),cue(0,'to Tokyo'),cue(0,'Where does'); T_=[cue(1,'loop one'),cue(1,'loop two'),cue(1,'loop three')]
    label(960,280,'loop = step?',cue(0,'each loop'),'in',56); chain(400,[a,g,s,k],lit=[None]+T_)
    glow(188,388,304,154,q); pulse([(300,355),(1700,355)],q+.4,q+2.4,TX['yellow'],15)
    for i in range(3):
        x=200+(i+1)*420+140; layers(x-110,640,220,130,T_[i]); label(x,830,f'loop {i+1}',T_[i]+.1,'in',46); arrow((x,632),(x,545),T_[i]+.3,TX['in'],7)
    z=cue(1,'Each loop takes'); pulse([(200,600),(1740,600)],z,z+2.6,INK,14)
    note('A puzzle from the paper (Figure 12).')
def s03(b):
    if G_()<b[1]-.05:
        A=(cue(0,'You see someone'),cue(0,'You look again'),cue(0,"It's still")); W=(cue(0,"it's Anna"),cue(0,"you're surer"),cue(0,'but now'))
        label(960,270,'loop = second look?',cue(0,'a loop is'),'out',56)
        for i in range(3):
            x=370+i*590
            with al(ez(.1+i*.1)): box(x-250,310,500,560,None,LINE,3,16)
            someone(x,530,(0,.6,1)[i],A[i]); label(x,810,('Anna?','Anna','Anna!')[i],W[i],('gray','yellow','out')[i],56)
            if i: arrow((x-325,590),(x-265,590),A[i]-.2,INK,6)
        return
    V=[.42,.64,.86]; O=(.23,.15,.06); T_=[cue(1,'the best guess'),cue(1,'Each further'),cue(1,'makes it surer')]; q=cue(1,'So which')
    for r in range(3):
        x=370+r*590; someone(x+165,520 if 0 else 380,(0,.6,1)[r],-1) if 0 else None
        with al(ez(b[1]-.1+r*.1)): line([(x-200,755),(x+200,755)],MUT,4)
        for i,(v,c) in enumerate(((V[r],'out'),(O[r],'gray'))):
            h=520*v*ez(T_[r]+i*.1,.8)
            with al(ez(T_[r])): box(x-170+i*180,755-h,150,h,P[c][1],None,0,8)
        label(x-95,737-520*V[r],f'{V[r]*100:.0f}%',T_[r]+.4,'out',50); label(x-95,807,'Anna',T_[r],'out',42); label(x+85,807,'others',T_[r]+.2,'gray',42,w=190); label(x,872,f'loop {r+1}',b[1]+.1+r*.1,'in',44)
    pulse([(170,220),(1750,220)],q,q+2.2,INK,14); note('Best guess: values of Figure 1b. The gray bars are a sketch.')
RX=lambda i:260+i*560
def s04(b):
    e,t,u=cue(0,'eight open'),cue(0,'They stop'),cue(0,'which word'); a,c_=cue(1,'the results in between'),cue(1,'the guess should stay'); z=cue(1,'What do')
    label(90,262,'8 open models',e,'in',46,'l')
    for i in range(8):
        with al(ez(e+.1+i*.08)): box(480+i*85,222,68,56,P['in'][0],P['in'][1],3,8)
    for i in range(3):
        x=RX(i); q=t+.1+i*.6; layers(x-120,340,300,170,q); label(x+30,322 if 0 else 565,f'loop {i+1}',q,'in',42)
        if i<2: arrow((x+190,425),(x+430,425),q+.3,INK,6)
        if i==2: line([(x+190,425),(x+240,425)],INK,6,ez(u+.3))
        path([(x+240,425),(x+240,590)],u+i*.25,TX['yellow'],6)
        if G_()<b[1]-.05: bx(x+165,600,150,110,'?','yellow',64,None,u+.2+i*.25)
    if G_()>b[1]-.05:
        label(90,672 if 0 else 668,'step',a-.6,'in',46,'l'); label(90,828,'second look',c_-1.0,'out',42,'l')
        for i in range(3):
            x=RX(i)+110; bx(x,610,260,96,N[i+1],'in',46,None,a+i*.4)
            bx(x,770,260,96,'Anna','out',46,None,c_+i*.35)
            with al(ez(c_+i*.35)): box(x,876,260,16,LINE,None,0,8); box(x,876,260*(.42,.64,.86)[i],16,P['out'][1],None,0,8)
        pulse([(200,740),(1700,740)],z,z+1.8,TX['yellow'],15)
    note('Ouro 1.4B and 2.6B, Huginn, Parcae, Dory, and three Inkling 2 Mini models. The small bars are a sketch.')
def s05(b):
    s,c=cue(0,'surer far'),cue(0,'than it changes'); f=cue(0,'That fits'); q=b[1]; X=560
    label(90,280,'what one loop does to 100 guesses',.1,'gray',44,'l')
    for n,y,a,z,co,t,tx in (('same guess, surer',350,42,68,'out',s,'42 to 68'),('other guess',590,3,22,'err',c,'3 to 22')):
        label(520,y+90,n,t-.3,co,44,'r',430)
        for i in range(100):
            k=0 if i>=z else 2 if i<a else 1
            with al(ez(.2+(i%50)*.01)): box(X+(i%50)*22,y+(i//50)*78,18,68,P['gray'][0],P['gray'][1],1,3)
            if k:
                with al(ez(t+i*.012,.25)*(1 if k==2 else .45)): box(X+(i%50)*22,y+(i//50)*78,18,68,P[co][1],None,0,3)
        label(1822,y-14,tx,t+.7,co,46,'r')
    label(960,860,'a second look fits better',f,'out',52); pulse([(560,535),(1660,535)],q,q+2,TX['yellow'],15); pulse([(560,775),(1660,775)],q+2.2,q+4.4,TX['yellow'],15)
    z=cue(0,'That fits'); pulse([(560,890),(1660,890)],z+.6,z+3,INK,14); pulse([(560,555),(1660,555)] if 0 else [(560,335),(1500,335)],s+2.2,c,INK,14)
    note('Full color: the model with the fewest. Pale: up to the model with the most. The rest does neither.')
def s06(b):
    bxs,p,h_,e=cue(0,'five boxes'),cue(0,'plus 20'),cue(0,"you'd first"),cue(0,'and then 270'); f=cue(1,'In only a few'); w=cue(1,'that start wrong'); r=cue(1,'end up right'); q=cue(1,"The next")
    for i in range(5):
        x=110+i*150
        with al(ez(bxs+i*.12)):
            box(x,270,130,120,P['w'][0],P['w'][1],3,8)
            for j in range(10): dot(x+22+(j%5)*21,305+(j//5)*36,8,P['in'][1])
    label(475,450,'5 × 50 marbles',bxs+.5,INK,42)
    label(900,350,'+',p,INK,70)
    for j in range(10):
        with al(ez(p+j*.03)): dot(980+(j%5)*30,315+(j//5)*36,10,P['in'][1])
    label(1040,450,'+ 20 more',p+.2,INK,42)
    for i,(s,c,t,x) in enumerate((('250','yellow',h_+.4,1290),('270','out',e+.2,1600))): bx(x,280,220,120,s,c,60,None,t)
    arrow((1518,340),(1592,340),e,INK,6); label(1400,450,'halfway',h_+.6,'yellow',42)
    if G_()>b[1]-.05:
        label(90,560,'100 answers:',w-.4,INK,44,'l'); label(420,560,'first wrong,',w,'err',44,'l'); label(700,560,'then right',r,'out',44,'l')
        for i in range(100):
            with al(ez(w+(i%50)*.012)): box(90+(i%50)*35,600+(i//50)*92,29,80,P['gray'][0],P['gray'][1],2,5)
            if i<16:
                with al(ez(f+.4+i*.05,.25)*(1 if i<2 else .5)): box(90+(i%50)*35,600,29,80,P['yellow'][1],None,0,5)
        label(90,850,'halfway result came first: 2 to 16',f+.8,'yellow',48,'l'); pulse([(1300,246),(1820,246)],q,q+1.8,INK,14)
    note('A question from the paper (Figure 12). Full color: the model with the fewest. Pale: up to the most.') if G_()>b[1] else note('A question from the paper (Figure 12). Not all marbles are drawn.')
def s07(b):
    w,c_,p=cue(0,'who wrote'),cue(0,'which country'),cue(0,'secretly push'); f,g,q=cue(1,'the final answer'),cue(1,'So later loops'),cue(1,"You might want")
    label(805,275,'loop 1',.5,'in',44); label(1555,275,'later loops',.8,'in',44)
    bx(90,410 if 0 else 330,430,140,'Sin City','gray',52,None,.1)
    def writer(y,c,t,n):
        with al(ez(t)): box(640,y,330,200,P[c][0],P[c][1],4,14); dot(720,y+75,32,P[c][1]); box(672,y+118,96,54,P[c][1],None,0,22); 
        label(872,y+115,n,t,INK,40,w=180)
    writer(300,'gray',w,'writer'); arrow((530,400),(630,400),w-.1,INK,7); arrow((980,400),(1330,400),c_,INK,7); bx(1345,330,430,140,'the US','gray',48,None,c_+.3)
    writer(620,'w',p,'another'); path([(805,508),(805,610)],p-.2,TX['yellow'],12); label(840,575,'push',p,'yellow',48,'l')
    arrow((980,720),(1330,720),f-.2,TX['w'],7); bx(1345,650,430,140,'France','w',48,None,f); glow(1333,638,454,164,f+.6); label(1560,860,'89 of 176 questions',f+.9,'w',46,w=560)
    pulse([(530,400),(1340,400)],c_+1,p-.3,INK,16); pulse([(805,508),(805,610)],p+.5,p+2.4,INK,16); pulse([(980,720),(1335,720)],g,g+1.8,INK,16); pulse([(530,400),(1340,400)],q,q+2,TX['yellow'],15)
    note('Model: Inkling-V. The new writer is an example. After a random push, 18 of 176 answers fit.')
def s08(b):
    if G_()<b[1]-.05:
        T_=(.2,cue(0,'usual number'),cue(0,'double')); g,n_=cue(0,'get better'),cue(0,"there's no clear")
        for i,(k,n) in enumerate(((1,'1 loop'),(3,'usual number'),(6,'twice as many'))):
            x=330+i*630
            for j in range(k): layers(x-130,720-j*78,260,68,T_[i]+j*.1,1)
            label(x,860,n,T_[i],'in',46,w=460)
            if i: arrow((x-460,560),(x-170,560),T_[i]+.6 if i==1 else n_,TX['out' if i==1 else 'gray'],8)
        label(645,500,'better',g+.3,'out',50); label(1275,500,'no clear gain',n_+.2,'yellow',46,w=400); note('Fact chains in eight models. Doubling changed the share of right answers by −9 to +11 points.'); return
    t,l=cue(1,'puzzles like'),cue(1,'longer chains'); z=cue(2,'So for'); q=cue(2,"And the inside")
    chain(240,[t,t+.2,t+.4,t+.6],h=110)
    hbars([('1 loop',32,'gray',l-.6,'32% right'),('3 loops',82,'in',l,'82% right')],y=460,x=420,W=1000,h=110,gap=150,mx=100)
    label(960,830,'longer chains need more loops',l+.6,'in',50); pulse([(420,745),(1420,745)],z,z+2,INK,14); pulse([(420,745),(1420,745)],q,q+2,TX['yellow'],14); note('Model: Inkling-V, chains with three steps.')
def s09(b):
    s0=cue(0,'a long list'); T_=[cue(0,'comes to rest'),cue(0,'drifting'),cue(0,'goes around')]; u,q=cue(1,'the best guess settles'),cue(1,'what are')
    with upto(T_[0]-.1):
        for j,v in enumerate(('0.4','−1.2','0.7','2.1')): bx(640+j*165,430,150,100,v,'p',42,None,s0+j*.12)
        label(960,380,'inner state',.2,'p',50)
    for i,(n,c) in enumerate((('comes to rest','p'),('drifts','in'),('goes in a circle','err'))):
        x=110+i*590; t=T_[i]
        with al(ez(T_[0]-.1+i*.1)): box(x,220,520,410,P['gray'][0],LINE,2,14)
        if i==0: pts=[(x+60,560),(x+130,330),(x+300,370),(x+390,430),(x+410,455),(x+414,462)]
        elif i==1: pts=[(x+60,580),(x+110,420),(x+190,350),(x+290,320),(x+390,325),(x+470,345)]
        else: pts=[(x+90,540),(x+260,300),(x+430,540),(x+110,530),(x+265,325),(x+410,525),(x+130,520),(x+268,350),(x+395,512)]
        k=ez(t,1.8)*(len(pts)-1)
        if G_()>t:
            curve(pts,P[c][1],t,1.8,7)
            for p in pts[:int(k)+1]: dot(*p,9,TX[c])
        pulse(pts,q+i*.1,q+2.4,INK,14); pulse([(380,875),(1540,875)],u+.7,u+3,INK,14) if i==0 else None; label(x+260,695,n,t+.2,c,46)
    bx(360,745,1200,110,'the best guess settles in 6 of 8 models','out',48,None,u); note('Sketches of Figure 4. Each dot is the inner state after one loop.')
def s10(b):
    s,o,w=cue(0,'skip the last'),cue(0,'only where'),cue(0,'the words that come'); p,q=cue(1,'also prepare'),cue(1,"Loops could"); label(470,262,'first part of a text',.2,'gray',46); label(1450,262,'later words',.6,'gray',46)
    for i in range(2):
        X=110+i*980
        for k in range(3):
            y=590-k*110; sk=i==0 and k==2
            layers(X,y,720,92,.1+i*.4+k*.15,1,'p')
            label(X+360,y+60,f'loop {k+1}',.1+i*.4+k*.15,INK,42)
        for k in range(5):
            bad=i==1 and G_()>w
            with al(ez(.3+i*.4)): box(X+k*147,720,130,80,P['err' if bad else 'gray'][0],P['err' if bad else 'gray'][1],3,8); box(X+k*147+20,752,90,16,P['err' if bad else 'gray'][1],None,0,6)
    if G_()>s:
        with al(ez(s)*.75): box(106,366,728,100,BG,None,0,14)
        line([(130,456),(810,376)],TX['err'],9,ez(s,.4)); 
    label(470,860,'guess already settled',o+.3,'out',44); 
    for k in range(5): check(110+k*147+65,760,o+.3+k*.08,r=24)
    pulse([(470,650),(470,360)],.9,s-.2,INK,15); pulse([(110,700),(830,700)],o+1,o+3.2,INK,14); pulse([(1090,700),(1810,700)],w+1,w+3.4,INK,14); label(1450,860,'worse',w+.3,'err',50); arrow((845,760),(1075,760),w-.3,TX['p'],8); pulse([(470,416),(960,416),(960,760),(1080,760)],p,p+1.8,TX['p'],17); pulse([(120,700),(1800,700)],q,q+2,TX['yellow'],14)
def s11(b):
    if G_()<b[1]-.05:
        a,o,m=cue(0,'Many models'),cue(0,'some layers'),cue(0,'the ones in'); c_=cue(0,'Both ways')
        with upto(o):
            label(480,300,'loops',c_,'in',52); layers(350,360,260,280,c_); path([(615,400),(690,400),(690,600),(622,600)],c_+.3,TX['yellow'],8)
            label(1400,300,'written thoughts',a+.2,'w',52)
            for i in range(4): page(1070+i*170,390,150,210,a+.3+i*.25,'w',5,i)
        for x,w,s,c,t,n in ((170,360,'6 layers','gray',o,'before'),(680,560,'12 layers','in',m,'the loop'),(1390,360,'6 layers','gray',o+.3,'after')): bx(x,430,w,190,s,c,56,n,t)
        arrow((540,525),(670,525),m); arrow((1250,525),(1380,525),m); path([(1150,630),(1150,730),(770,730),(770,634)],m+.4,TX['yellow'],8); note('Model: Inkling-V.')
    else:
        u,v,q=cue(1,'With three'),cue(1,'twice as much'),cue(1,'For the same'); z=cue(1,"So what's"); U=52
        for y,n,R,t,s in ((250,'1 loop',1,b[1]-.1,'24 layers for a word'),(410,'3 loops',3,u,'48 layers for a word')):
            label(90,y+72,n,t,'in',48,'l'); L=6+12*R+6
            for i in range(L):
                c='gray' if i<6 or i>=L-6 else 'in'; 
                with al(ez(t+.1+i*.02,.25)): box(320+i*22,y,18,110,P[c][1],None,0,3)
            label(320+L*22+20,y+72,'24' if R==1 else '48',t+.7 if R==1 else v,'yellow',54,'l')
        label(90,700,'same work',q,INK,48,'l'); 
        bx(420,630,300,110,'one word','in',44,'3 loops',q+.3); label(790,705,'or',q+1,sz=44)
        for i in range(2): bx(860+i*320,630,300,110,'a word','w',44,'1 loop',q+1.2+i*.4)
        pulse([(420,790),(1480,790)],z,z+2.2,TX['yellow'],15); label(950,322,'layers',b[1]+.8,'yellow',44,'l',300)
def s12(b):
    A,B,C_=cue(0,'On these math'),cue(0,'three loops help'),cue(0,'even one loop'); w,q=cue(1,'longer written'),cue(1,'So when')
    label(90,255,'right answers, out of 128',.1,'gray',42,'l')
    hbars([('1 loop',44,'gray',A+.5,'44'),('3 loops',64,'in',B,'64'),('1 loop + writing',120,'w',C_,'120')],y=300,x=560,W=1080,h=120,gap=165,mx=128)
    pulse([(560,440),(1100,440)],B+1,C_,INK,14); pulse([(560,770),(1600,770)],C_+1.2,C_+3.6,INK,14)
    label(960,850,'same work: writing is almost always better',w,'w',50); glow(545,617,1190,146,w+.4,'out'); pulse([(560,790),(1700,790)],q,q+1.8,INK,14)
def s13(b):
    if G_()<b[1]-.05:
        r,u,v,a=cue(0,'little room'),cue(0,'And with three'),cue(0,'a third'),cue(0,'The answers')
        label(470,275,'little room to write',r-.2,'w',46)
        with al(ez(.1)): box(150,320,640,180,NEU,P['w'][1],4,12)
        for i in range(3):
            with al(ez(r+i*.12)): box(185+i*200,375,170,70,P['w'][1],None,0,8)
        label(470,590,'three loops help here',r+.6,'in',46); check(470,680,r+.7)
        label(1390,275,'written thoughts',u,'w',46)
        for y,n,s,t,k in ((320,260,'1 loop',u+.2,9),(540,173,'3 loops',u+.9,6)):
            label(1010,y+95,s,t,'in',44,'r',200)
            for i in range(k): page(1040+i*86,y,76,120,t+i*.08,'w',5,i)
            label(1040,y+175,f'{n} tokens',t+.6,'gray',42,'l')
        with al(ez(v)): box(1040+6*86,540,3*86-10,120,None,TX['out'],4,10,[14,10])
        label(1390,825,'right answers: 120 and 119 of 128',a,'out',42,w=860); note('One sheet stands for about 29 tokens. A token is a word or a piece of a word.')
    else:
        g,e,q=cue(1,'The guess'),cue(1,'long before'),cue(1,"That can")
        for i in range(4):
            x=150+i*430; layers(x,440,330,190,b[1]-.1+i*.15); label(x+165,700,f'loop {i+1}',b[1]+i*.15,'in',46)
            if i<3: arrow((x+340,535),(x+420,535),b[1]+.2+i*.15,INK,6)
        label(745,300,'guess ready',g+.2,'out',50); arrow((745,430),(745,325),g,TX['out'],8); label(1605,300,'last loop',e+.3,'gray',46); arrow((1605,430),(1605,325),e+.2,TX['gray'],7)
        path([(930,290),(1450,290)],q,TX['yellow'],8); label(1190,262,'time to save?',q+.3,'yellow',46,w=480); note('Drawn with a model that has four loops.'); pulse([(150,760),(1770,760)],q,q+2,INK,14)
def s14(b):
    s0,g,n_,c_,al_=.1,cue(0,'takes its early'),cue(0,'starts on'),cue(0,'the later loops check'),cue(0,"It's almost"); f,m,q=cue(1,'each word then'),cue(1,'But with many'),cue(1,"Early loops")
    H=100; Y=lambda r:750-r*H
    def cel(x,r,s,c,t): bx(x,Y(r),240,H-14,s,c,40,None,t)
    if True:
        label(330,890,'one after the other',s0+.2,'gray',42); label(1070,890,'with an early start',g-.3,'out',42)
        for i in range(4): cel(90,i,f'loop {i+1}','in',s0+i*.2)
        for i in range(2): cel(350,4+i,f'loop {i+1}','w',s0+1+i*.2)
        for i in range(4): cel(830,i,f'loop {i+1}','in',(g-.6,g-.3,c_,c_+.4)[i])
        for i in range(4): cel(1090,2+i,f'loop {i+1}','w',(n_+.3,n_+.6,c_+1.2,c_+1.4)[i])
        label(210,Y(3)-22,'word 1',s0+.8,'in',40); label(470,485,'word 2',s0+1.4,'w',40)
        path([(1074,693),(1210,693),(1210,642)],g,TX['out'],6); label(1225,745,'early guess',g+.2,'out',40,w=280)
        check(790,Y(3)+43,c_+.9,r=34); label(1370,Y(5)+55,'right: 92 to 98%',al_+.2,'out',42,'l',450)
        label(1370,Y(3)+20,'one user:',f-.5,INK,42,'l',450); label(1370,Y(3)+75,'8 to 37% less time',f+.2,'out',42,'l',450); label(1370,Y(1)+0,'many users:',m,INK,42,'l',450); label(1370,Y(1)+55,'some get slower',m+.8,'err',42,'l',450)
        pulse([(100,225),(1350,225)],q,q+1.8,TX['yellow'],14); pulse([(615,825),(615,250)],n_+1.2,c_,INK,14); pulse([(615,825),(615,250)],al_+.6,al_+3.4,INK,14)
    note('Time runs upward. Drawn with a model that has four loops.')
def s15(b):
    k,e,m=cue(0,'keeps notes'),cue(0,'every loop keeps'),cue(0,'a lot of'); o,r_,a=cue(1,'the notes of one'),cue(1,'All the loops'),cue(1,'the answers stay'); w,n_=cue(2,'the answers get'),cue(2,'but the notes')
    for wd,s in enumerate(('The','cat','sat')):
        x=300+wd*330; bx(x,790,280,90,s,'gray',46,None,.1+wd*.2)
        for i in range(4):
            on=True; y=670-i*110; t=e-.6+(i-1)*.8+wd*.2 if i else k+wd*.25
            keep=i==1
            bx(x,y,280,94,'notes','w',42,None,t)
            if not keep and G_()>o:
                with al(ez(o+.2)*.86): box(x-4,y-4,288,102,BG,None,0,10)
                with al(ez(o+.2)): box(x,y,280,94,None,LINE,3,10,[12,10])
    for i in range(4): label(270,730-i*110,f'loop {i+1}',k if i==0 else e-.6+(i-1)*.8,'in',42,'r',190)
    pulse([(285,780),(1250,780)],k+1,e-.7,INK,14); pulse([(1255,770),(1255,330)],m,m+2,TX['err'],15)
    if G_()<o: label(1610,540,'a lot of memory',m,'err',48,w=430)
    if G_()>r_-.1 and G_()<b[2]-.05:
        for i in range(4): bx(1530,670-i*110,280,94,f'loop {i+1}','in',42,None,r_+i*.1); arrow((1290,607),(1518,717-i*110),r_+.3+i*.15,TX['w'],6)
        label(1670,305,'new word',r_,'in',44,w=330)
        label(1670,840,'almost as good',a+.2,'out',46,w=340)
    if G_()>b[2]-.05:
        for wd in range(3): 
            x=300+wd*330; q=.3+.0
            bx(x,670,280,94,'notes','err',42,None,b[2]+.2); 
        cross(1390,717,w); label(1620,640 if 0 else 733,'worse answers',w+.2,'err',46,w=380); label(1620,622,'good notes',n_+.6 if 0 else b[2]+.1,'out',46,w=380); check(1390,607,b[2]+.1); pulse([(300,780),(1240,780)],n_,n_+2.4,TX['yellow'],14)
def s16(b):
    o,f,m,z=cue(0,'only study open'),cue(0,'chains of facts'),cue(0,'math problems'),cue(0,'Other kinds')
    label(90,275,'8 open models',o,'in',48,'l')
    for i in range(8):
        with al(ez(.1+i*.1)): box(560+i*150,225,125,80,P['in'][0],P['in'][1],3,8)
    pulse([(560,330),(1740,330)],.8,f,INK,14); pulse([(110,875),(1810,875)],z+.8,z+3.2,TX['yellow'],14); pulse([(700,470),(1220,470)],m+.8,z,INK,14)
    for i,(s,t,c) in enumerate((('chains of facts',f,'out'),('math problems',m,'out'),('other tasks',z,'gray'))):
        x=370+i*590
        with al(ez(.4+i*.15)): box(x-260,380,520,470,None,LINE,3,16)
        label(x,790,s,t,c,50,w=480)
        if i==0:
            for j in range(3):
                with al(ez(t+j*.15)): dot(x-150+j*150,560,46,P['in'][1])
                if j: arrow((x-150+(j-1)*150+52,560),(x-150+j*150-52,560),t+j*.15,INK,7)
        elif i==1: label(x,590,'5 × 50 + 20',t,INK,58)
        else: label(x,620,'?',t,'yellow',170)
        if i<2: check(x+200,440,t+.5,r=34)
def s17(b):
    n,s,g=cue(0,'usually not'),cue(0,'a second look'),cue(0,'surer of'); r,w=cue(1,'little room'),cue(1,'if the model can')
    for i in range(3):
        bx(130+i*280,280,220,110,N[i+1],'gray',44,None,.1+i*.15); i and arrow((130+i*280-55,335),(130+i*280-8,335),.1+i*.15,INK,6)
    label(460,460,'a step?',.6,'in',48); cross(890,240 if 0 else 445,n,38)
    for i in range(3): someone(1160+i*250,378,(0,.6,1)[i],s+i*.3)
    label(1410,590,'a second look',s+.3,'out',48); check(1660,575,g,r=34)
    bx(130,640,790,140,'little room: loops help','in',48,None,r); bx(1000,640,790,140,'written thoughts help more','w',48,None,w); label(960,880,'arxiv.org/abs/2612.25599',cue(1,'that helps'),TEAL,40)
