from more import *
import kit
# one word's visit: word (gray) -> notes (green) -> experts (blue) -> next word (orange). the way between cards = yellow, guess = purple, short numbers = pink
CH=['1 Three limits','2.1 Memory','2.2 Experts','2.3 Speed','3 Small numbers','4 The cards','5 The network','6 Wish list']
kit.SEC={0:'#DDE1E8',1:TX['green'],2:BL,3:TX['purple'],4:TX['pink'],5:TX['yellow'],6:TX['orange'],7:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','What makes a visit slow'),'s02':(1,'Section 2.1','Short notes'),'s03':(2,'Section 2.2','Only a few experts'),'s04':(2,'Section 2.2','Less work for each word'),'s05':(3,'Section 2.3.3','Guess the word after'),'s06':(4,'Section 3.1','Shorter numbers'),'s07':(5,'Section 4.3','Fast and slow roads'),'s08':(5,'Section 4.3','At most four servers'),'s09':(6,'Section 5.1','Eight separate networks'),'s10':(6,'Section 5.2','How much the road matters'),'s11':(7,'Section 6','A wish for every stop'),'s12':(7,'In short','What to remember')}
FIG={'s02':'Table 1','s04':'Table 2','s09':'Drawn from Figure 3','s10':'Speeds from Section 2.3.2'}
kit.FIGPRE=''
G_=lambda:kit.G.T
ST=[('word','gray'),('notes','green'),('experts','blue'),('next word','orange')]; SX=[90,560,1030,1500]
def strip(hi,t=-9):
    "the visit, small, at the top. hi: station that is lit, or 'way'"
    for i,(n,c) in enumerate(ST):
        with al(1 if i==hi else .38): box(SX[i],196,330,60,P[c][0],P[c][1],4 if i==hi else 2,10); text(SX[i]+165,238,n,34,INK,1,an='c')
        if i<3:
            w=hi=='way' and i==1
            with al(1 if w else .38): line([(SX[i]+342,226),(SX[i]+458,226)],YL if w else INK,9 if w else 4,1,True)
def go(i,t,d=1.3,j=None):
    "a dot travels in the strip from station i to station j: this is where the word goes next"
    j=i+1 if j is None else j; pulse([(SX[i]+165,226),(SX[j]+165,226)],t,t+d,INK,15)
def s00(b): title_slide(b[0],'Insights into DeepSeek-V3',['Scaling Challenges and Reflections','on Hardware for AI Architectures'],'Chenggang Zhao, Chengqi Deng, Chong Ruan, Damai Dai, Huazuo Gao, et al.','DeepSeek-AI · May 2025',[('Paper','arxiv.org/abs/2505.09343'),('Code','github.com/deepseek-ai/DeepSeek-V3')])
X4=[255,725,1195,1665]
def row(y,t,h=120,w=330):
    for i,(n,c) in enumerate(ST):
        bx(X4[i]-w/2,y,w,h,n,c,46,None,t[i])
        if i<3: arrow((X4[i]+w/2+12,y+h/2),(X4[i+1]-w/2-12,y+h/2),t[i+1]-.1)
def s01(b):
    v,f,e,a=.1,cue(0,'a file'),cue(0,'some experts'),cue(0,'an answer')
    th,fa,al_=cue(1,'the file is thick'),cue(1,'the experts sit'),cue(1,'everyone')
    q=lerp(180,0,ez(b[2]-.6,.6)) if len(b)>2 else 0; Y=360+q
    person(255,Y,48,.1,'gray'); arrow((360,Y),(610,Y),f-.1)
    for i in range(7): page(655+i*9,Y-50-i*9,120,130,f if i==0 else th+i*.12,'green',seed=i)
    arrow((835,Y),(1035,Y),e-.1)
    for i in range(3): person(1100+i*95,Y-40,24,e+i*.15,'blue')
    for i in range(3): person(1100+i*95,Y+65,24,al_+i*.15,'blue')
    arrow((1370,Y),(1500,Y),a-.1); bx(1520,Y-55,290,110,'answer','orange',44,None,a)
    label(725,Y+170,'thick file',th+.3,'red',40); label(935,Y-60,'far apart',fa,'red',38,w=200); label(1195,Y+170,'everyone helps',al_+.3,'red',40)
    if G_()>b[2]-.1: row(590,[cue(2,'each word'),cue(2,'its notes'),cue(2,'its experts'),cue(2,'the next word')])
    if G_()>b[3]-.1:
        label(725,800,'memory',cue(3,'memory'),'green',46); w=cue(3,'the way'); path([(900,735),(900,825),(1020,825),(1020,735)],w,TX['yellow'],6,False); label(960,880,'the way between cards',w+.2,'yellow',42); label(1195,800,'calculations',cue(3,'calculations'),'blue',46)
        for i in (0,): 
            with al(ez(cue(3,'The notes come'))): box(X4[1]-180,575,360,150,None,INK,5,16,[16,12])
WD=['the','cat','drank','milk']
def s02(b):
    strip(1)
    if G_()<b[3]-.05:
        t,n=cue(0,'word by word'),cue(0,'notes on every'); sq=ez(cue(2,'squeezes'),1.2)
        for i,w in enumerate(WD):
            x=90+i*235; bx(x,310,215,80,w,'gray',42,None,t+i*.3)
            for k in range(6):
                h=lerp(38,60,sq) if k==0 else 38; y=lerp(415+k*50,415,sq); a=ez(n+i*.3+k*.05)*(1 if k==0 else 1-sq)
                with al(a): box(x+12,y,191,h,P['green'][1],None,0,8)
        if G_()<b[1]-.05: label(560,790,'notes on every word: the KV cache',cue(0,"They're called")-.2,'green',44,w=950)
        elif G_()<b[2]-.05:
            f=cue(1,'fetching'); c=cue(1,'the calculation'); arrow((1050,560),(1330,560),f,TX['yellow'],8)
            with al(ez(f-.2)): box(1350,420,460,280,P['gray'][0],P['gray'][1],4,16); text(1580,580,'card',56,INK,1,an='c')
            for k in range(4): pulse([(1050,560),(1330,560)],f+.4+k*1.1,f+1.9+k*1.1,TX['green'],16)
            label(90,800,'fetching',f+.2,INK,40,'l'); box(400,765,1100*ez(f+.2,2.4),48,YL,None,0,8); label(90,870,'calculating',c,INK,40,'l'); box(400,835,300*ez(c,.6),48,P['gray'][1],None,0,8)
        else:
            label(1455,430,'one short summary for each word',cue(2,'one short'),'green',44,w=740); label(1455,500,'only this is stored',cue(2,'stores only'),INK,42,w=740); label(560,790,'gone',cue(2,'stores only')+.4,'green',44)
            for i in range(4):
                for k in range(1,6):
                    with al(sq*.7): box(102+i*235,415+k*50,191,38,None,P['green'][1],2,8,[8,8])
            with al(ez(cue(2,'It learns'))): box(1080,560,750,170,NEU,TX['green'],3,16); text(1455,632,'multi-head latent attention',44,TX['green'],1,an='c'); text(1455,692,'learned in training',38,INK,an='c')
        note('The model works with pieces of words, called tokens.' if G_()<b[1]-.05 else 'The bars for fetching and calculating are only an illustration.' if G_()<b[2]-.05 else '')
    else:
        q=cue(3,'next to two'); label(90,345,'notes for one word (KB)',b[3]+.1,INK,42,'l')
        hbars([('DeepSeek-V3',70,'green',b[3]+.6,'70'),('Qwen2.5 72B',328,'gray',q,'328'),('Llama 3.1 405B',516,'gray',q+.8,'516')],y=390,gap=150,h=100,x=520,W=1080,size=44,vsize=52)
        label(800,455,'several times smaller',cue(3,'several'),'green',46,'l'); go(1,cue(3,'The file is'),1.6); go(1,cue(3,'Who does'),2)
        note('Rounded from Table 1. The number after a name is its size in billions of learned numbers.')
PK_={13,46,77,115,142,170,203,250}
def s03(b):
    strip(2); a=cue(0,'every part'); m=cue(1,'many small'); p=cue(1,'it picks'); q=ez(m-.3,.6); r=ez(p,.6)
    bx(90,480,230,100,'drank','gray',44,None,b[0]+.2); arrow((335,530),(440,530),a-.1)
    for k in range(3): pulse([(330,530),(450,530)],cue(2,'So the')+k*2.2,cue(2,'So the')+1.3+k*2.2,TX['blue'],15)
    pulse([(330,530),(450,530)],cue(0,'like asking'),cue(0,'like asking')+1.6,TX['orange'],15)
    for i in range(256):
        c=mix(mix(OR,'#4A5160',q),BL if i in PK_ else '#2B303A',r)
        with al(ez(a+(i%32)*.03)): box(470+(i%32)*42,330+(i//32)*50,35,42,c,None,0,6)
    if G_()<b[1]-.05: label(1140,800,'every part works',a+.5,'orange',48)
    elif G_()<b[2]-.05: label(1140,800,'256 experts in a layer',m,INK,46) if G_()<p else label(1140,800,'8 of them work on this word',p+.2,'blue',46); label(1140,875,'mixture of experts',cue(1,"That's a mix"),'blue',50)
    else:
        v,s=cue(2,'very large'),cue(2,'only a small')
        with al(ez(v)): box(470,770,1337,44,P['gray'][1],None,0,8); text(440,806,'whole model',38,INK,1,an='r'); text(1790,802,'671 billion',32,BG,1,an='r')
        with al(ez(s)): box(470,840,74,44,BL,None,0,8); text(440,876,'works on it',38,TX['blue'],1,an='r'); text(570,876,'37 billion',40,TX['blue'],1)
    note('Which experts light up here is only an example. The sizes count the numbers a model has learned.')
def s04(b):
    strip(2); o=cue(0,'The two other'); d=cue(1,'DeepSeek'); label(90,345,'calculations for one word in training, in billions',b[0]+.1,INK,42,'l')
    for i,(n,s,v,c,t) in enumerate((('Qwen 72B','72 billion',394,'gray',o),('Llama 405B','405 billion',2448,'gray',o+.9),('DeepSeek-V3','671 billion',250,'blue',d))):
        y=390+i*165
        with al(ez(t)): text(90,y+48,n,46,TX[c] if c=='blue' else INK,1); text(90,y+100,s,34,MUT,2); box(480,y,1130*v/2448*ez(t,.8),108,P[c][1],None,0,8); text(480+1130*v/2448+24,y+72,f'{v:,}',52,TX[c],1)
    label(800,790,'the largest, with the least work',cue(1,'the least'),'blue',46,'l')
    go(0,cue(1,'So a visit'),1.8,1); go(1,cue(1,'So a visit')+1.8,1.6,2); go(2,cue(1,'only one'),2.2,3); go(2,cue(1,"It would be"),1.6,3)
    note('From Table 2. The small numbers are the sizes of the models.')
def s05(b):
    strip(3); rx=[470,930,1390]; W_=420
    n=cue(0,'one round'); m,g=cue(1,'the full model'),cue(1,'this part')
    if G_()<b[3]-.05:
        for i in range(3): label(rx[i]+W_/2,325,f'round {i+1}',n+i*.7,'gray',40)
        label(90,430,'normally',n,INK,44,'l')
        for i in range(3): bx(rx[i],365,200,105,WD[i],'orange',44,None,n+.3+i*.7)
        if G_()>b[1]-.1:
            label(90,600,'with guesses',cue(1,'a small extra'),'purple',44,'l',w=340)
            bx(rx[0],535,200,105,'the','orange',44,None,m); bx(rx[0]+215,535,200,105,'cat ?','purple',44,None,g)
            label(rx[0]+100,690,'full model',m+.2,'orange',36,w=210); label(rx[0]+315,690,'small part',g+.2,'purple',36,w=210)
        if G_()>b[2]-.1:
            c,r=cue(2,'checks'),cue(2,"If it's"); path([(rx[0]+315,715),(rx[0]+315,760),(rx[1]-20,760),(rx[1]-20,590),(rx[1]-4,590)],c-.4,TX['purple'],6)
            bx(rx[1],535,200,105,'cat ✓','green',44,None,c+.2); bx(rx[1]+215,535,200,105,'drank','orange',44,None,r); a=cue(2,'one word ahead')
            with al(ez(a)): box(rx[1]+203,523,224,129,None,INK,5,16,[14,10])
            label(rx[1]+315,710,'one word ahead',a,INK,42,w=460); arrow((rx[2]+100,485),(rx[1]+440,575),a+.3,MUT,5)
        note('The sentence is a made-up example.')
    else:
        r,f=cue(3,'Most guesses'),cue(3,'twice as fast')
        label(90,345,'guesses that are right',r,INK,42,'l')
        for i in range(10):
            with al(ez(r+.2+i*.08)): box(90+i*174,375,158,110,(P['purple'][1] if i<8 else mix(BG,P['purple'][1],.5) if i==8 else P['gray'][0]),P['purple'][1] if i<9 else P['gray'][1],3,10)
        label(90,555,'80 to 90%',r+1,'purple',46,'l')
        go(0,cue(3,'That saves'),2.2,3); go(3,cue(3,"The calculations"),2.2,2)
        label(90,690,'writing speed',f-.4,INK,42,'l')
        for i,(s,v,c) in enumerate((('without guesses',1,'gray'),('with guesses',1.8,'purple'))):
            with al(ez(f-.3+i*.6)): text(90,765+i*95,s,38,TX[c],1); box(480,725+i*95,620*v*ez(f-.3+i*.6,.7),66,P[c][1],None,0,8); text(480+620*v+22,772+i*95,('1×','1.8×')[i],46,TX[c],1)
def bits(y,n,c,t,every=.09):
    "each bit is a small switch: up or down"
    for i in range(n):
        with al(ez(t+i*every)): box(400+i*84,y,66,84,P[c][0],P[c][1],3,12); dot(433+i*84,y+(24 if (i*5)%3 else 60),17,P[c][1])
def ruler(y,n,c,t):
    with al(ez(t)):
        box(400,y,1332,90,P[c][0],P[c][1],3,8)
        for i in range(1,n): line([(400+1332*i/n,y),(400+1332*i/n,y+(56 if i%(n//8)==0 else 34))],P[c][1],4)
def s06(b):
    strip(2)
    if G_()<b[3]-.05:
        x,e=cue(0,'like small'),cue(0,'much of its'); label(90,365,'16 bits',cue(0,'use 16'),INK,46,'l'); bits(306,16,'gray',b[0]+.1,.2); label(90,485,'8 bits',e,'pink',46,'l'); bits(426,8,'pink',e); pulse([(SX[2]+30,276),(SX[2]+300,276)],b[0]+.2,b[0]+2.4,TX['pink'],13)
        if G_()>b[1]-.1:
            l,r=cue(1,'less exact'),cue(1,'a ruler'); label(1100,485,'half the memory',cue(1,'half the memory'),'pink',46,'l')
            ruler(590,64,'gray',r-.2); ruler(710,16,'pink',r+.4); label(90,650,'many marks',r,INK,40,'l',w=290); label(90,770,'fewer marks',r+.6,'pink',40,'l',w=290)
        if G_()>b[2]-.1: label(400,880,'some steps: longer numbers',cue(2,'some steps'),INK,42,'l',w=700); label(1732,880,'accuracy lost: under 0.25%',cue(2,'the loss'),'green',42,'r',w=700)
        note('The accuracy was tested on models with 16 and 230 billion learned numbers.' if G_()>b[2]-.1 else 'The rulers are only an illustration.' if G_()>b[1] else '')
    else:
        c=cue(3,'each card'); s=cue(3,'spread')
        for k in range(8):
            t=c if k==0 else s+k*.3; x=90+(k%4)*443; y=320+(k//4)*280
            with al(ez(t)):
                box(x,y,412,240,P['gray'][0],P['gray'][1],4,16); k==0 and text(x+206,y+58,'card',38,INK,1,an='c')
                for i in range(4): box(x+38+i*88,y+100,72,100,BL,None,0,8)
        label(960,905,'four experts on each card, and many cards',s+1.4,'blue',42); pulse([(SX[1]+342,226),(SX[1]+458,226)],cue(3,'So the word'),cue(3,'So the word')+1.6,TX['yellow'],15)
def srv(k,t,lit=(),dim=1,edge='yellow'):
    "server k as a tall box: 8 cards (rows) with 4 experts each"
    x=90+k*219
    with al(ez(t)*dim):
        box(x,526,207,330,P['gray'][0],P[edge][1] if lit or edge=='blue' else P['gray'][1],5 if edge=='blue' else 3,12); text(x+103,894,f'server {k+1}',32,INK if dim==1 else MUT,1,an='c')
        for i in range(32): box(x+20+(i%4)*43,542+(i//4)*38,37,30,BL if i in lit else '#4A5160',None,0,5)
ALL=[(5,),(14,),(22,),(9,),(27,),(2,),(17,),(30,)]
FOUR={1:(6,21),3:(9,26),4:(3,),6:(12,17,29)}
def s07(b):
    strip('way')
    if G_()<b[1]-.05:
        s,f,l=cue(0,'Eight cards'),cue(0,'Inside'),cue(0,'From one')
        for k in range(2):
            x=90+k*1010
            with al(ez(s if k==0 else l-.2)): box(x,340,730,420,P['gray'][0],P['gray'][1],4,18); text(x+365,400,'server',40,INK,1,an='c')
            for i in range(8):
                with al(ez((s if k==0 else l-.2)+i*.22)): box(x+45+(i%4)*165,440+(i//4)*150,145,120,P['blue'][0],BL,3,10); k==0 and i<4 and text(x+117+(i%4)*165,512+(i//4)*150,'card',32,INK,1,an='c')
        for j in range(3):
            pulse([(207,500),(702,500),(702,650),(207,650)],f+j*.8,f+j*.8+.8,TX['green'],18)
        label(455,830,'inside: fast',f,'green',46); arrow((832,550),(1088,550),l,YL,10); pulse([(832,550),(1088,550)],l+.4,l+3.6,TX['yellow'],20); label(960,830,'slow',l+.3,'yellow',46); label(1465,830,'about four times slower',cue(0,'four times'),'yellow',42)
    else:
        e=cue(1,'eight servers'); r=cue(1,'slow road'); bx(845,300,230,86,'drank','gray',44,None,b[1]+.1)
        for k in range(8): srv(k,e-.6+k*.17,ALL[k] if G_()>cue(1,'eight experts') else ())
        for k in range(8): arrow((960+(k-3.5)*26,390),(193+k*219,518),r+k*.15,YL,6)
        label(90,350,'8 slow trips',r+1.2,'yellow',50,'l')
    pulse([(300,905),(1620,905)],b[1]+8.3,b[1]+10.3,TX['yellow'],12)
def s08(b):
    strip('way'); g,m=cue(0,'form a group'),cue(0,'at most four'); o,i_=cue(1,'only once'),cue(1,'Inside')
    q=ez(m,.7); bx(845,300,230,86,'drank','gray',44)
    for k in range(8):
        on=k in FOUR; after=G_()>m; srv(k,-9,(FOUR.get(k,()) if after else ALL[k]),1 if on else lerp(1,.4,q),'blue' if G_()>g+.3 else 'yellow')
        if on: line([(960+(k-3.5)*26,390),(193+k*219,518)],YL,6,1,True)
        else:
            with al(1-q): line([(960+(k-3.5)*26,390),(193+k*219,518)],YL,6,1,True)
        if on and G_()>o: pulse([(960+(k-3.5)*26,390),(193+k*219,518)],o-.4,o+1.2,INK,16)
        if on:
            C_=[(90+k*219+20+(e%4)*43+18,542+(e//4)*38+15) for e in FOUR[k]]
            if len(C_)>1: line(C_,TX['green'],7,ez(i_+.3,.8),True)
    for k in range(8): pulse([(960+(k-3.5)*26,390),(193+k*219,518)],1.6+k*.2,3.2+k*.2,INK,14)
    w=cue(2,"That's four"); z=cue(2,'many cards')
    for n in range(3):
        for k in FOUR:
            pulse([(960+(k-3.5)*26,390),(193+k*219,518)],w+n*1.3+k*.05,w+1.2+n*1.3+k*.05,INK,14)
            for h in range(2): pulse([(960+(k-3.5)*26,390),(193+k*219,518)],z+n*1.4+h*.35+k*.08,z+1.2+n*1.4+h*.35+k*.08,TX[('gray','green','orange')[(n+h)%3]],14)
            Q=[(90+k*219+38+(e%4)*43,557+(e//4)*38) for e in FOUR[k]]
            if len(Q)>1: pulse(Q,i_+.9+n*1.2,i_+1.9+n*1.2,INK,10)
    label(1830,350,'one group on each server',g,'blue',42,'r',w=620) if G_()<b[1]-.05 else label(1830,350,'inside: passed on, fast',i_,'green',42,'r',w=620)
    if G_()<m: label(90,350,'8 slow trips',-9,'yellow',50,'l')
    elif G_()<b[2]-.05: label(90,350,'4 slow trips',m+.4,'yellow',50,'l')
    else: label(90,350,'4 slow trips, not 8',-9,'yellow',50,'l')
    note('Which experts are picked here is only an example.')
CC=['blue','green','purple','orange','pink','yellow','red','gray']
def s09(b):
    strip('way')
    if G_()<b[1]-.05:
        s,l=cue(0,'switches pass'),cue(0,'A larger'); Y=[790,650,510,370]
        for i in range(16):
            with al(ez(b[0]+.1+i*.02)): box(110+i*70,Y[0],54,70,P['blue'][1],None,0,8)
        label(1290,Y[0]+50,'cards',b[0]+.3,'blue',44,'l')
        for r,(n,t) in enumerate(((8,s),(4,l),(2,l+.8))):
            w=1104/n
            for i in range(n):
                cx=110+w*(i+.5)
                for j in (-.25,.25): line([(cx,Y[r+1]+64),(cx+w*j,Y[r]-4)],MUT,4,ez(t))
                with al(ez(t+.1)): box(cx-min(w*.4,90),Y[r+1],min(w*.8,180),64,P['orange'][0],OR,4,10)
            label(1290,Y[r+1]+46,'switches' if r==0 else 'more switches',t+.2,'orange',44,'l')
        label(1290,320,'more money, more time',cue(0,'costs money'),'red',42,'l',w=540)
    else:
        f,s2=cue(1,'The first card'),cue(1,'the second'); X=lambda k:250+k*112
        for r in range(3):
            y=580+r*112
            with al(ez(b[1]+.2+r*.2)): box(225,y,920,94,P['gray'][0],P['gray'][1],3,12); text(210,y+58,f'server {r+1}',32,INK,1,an='r')
        for k in range(8):
            t=f if k==0 else s2+(k-1)*.32; c=P[CC[k]][1]
            line([(X(k)+43,890),(X(k)+43,452)],c,6,ez(t+.1,.6))
            for r in range(3):
                with al(ez(t)): box(X(k),594+r*112,86,66,c,None,0,8)
            with al(ez(t+.3)): box(X(k)-4,360,94,92,P[CC[k]][0],c,4,10); text(X(k)+43,420,str(k+1),42,INK,1,an='c')
            for n in range(4):
                if G_()>b[3]-.1: u=cue(3,'compared')+n*1.05+(k*3%8)*.1; pulse([(X(k)+43,590),(X(k)+43,455)],u,u+.9,INK,12)
        label(685,330,'eight networks',cue(1,'eight smaller'),INK,42)
        if G_()>b[2]-.1 and G_()<b[3]-.05:
            w,h=cue(2,'two layers'),cue(2,'instead of'); c=cue(2,'cheaper'); j=cue(2,'a jam')
            for i in range(2): bx(1220,440-i*76,280,64,'switches','green',34,None,w+i*.2)
            for i in range(3): bx(1540,440-i*76 if i<2 else 288,280,64,'switches','gray',34,None,h+i*.15)
            label(1360,570,'$4,390',c,'green',50,w=280); label(1680,570,'$7,500',c+.4,'gray',50,w=280); label(1520,635,'for each connected card',c+.6,INK,38,w=600)
            with al(ez(j)): box(X(2)-14,350,114,550,None,RD,6,14,[16,12])
            label(1520,790,'a jam here',j,'red',44); label(1520,850,'the other roads stay free',j+.6,'green',42,w=600)
            note('The costs are estimates from Table 3.')
        elif G_()>=b[3]-.05:
            t=cue(3,'just as fast'); label(1520,420,'training speed',b[3]+.2,INK,44,w=600)
            for i,(n,v,c) in enumerate((('eight networks','272.8','green'),('one network','272.5','gray'))):
                with al(ez(t+i*.5)): text(1220,510+i*160,n,40,TX[c],1); box(1220,530+i*160,600*ez(t+i*.5,.7),72,P[c][1],None,0,8); text(1240,580+i*160,v,42,BG,1)
            note('In billions of tokens a day, on 2,048 cards. From Table 4.')
        else: note('Simplified: 3 servers, and one box for all switches of a network.')
def s10(b):
    strip('way'); t,l=cue(0,'how fast'),cue(1,'far higher'); label(90,350,'the highest possible speed, in words a second',b[0]+.2,INK,42,'l')
    for i,(n,s,v,c,q) in enumerate((('their links','50 GB a second',67,'yellow',t+1),('much faster links','900 GB a second',1200,'green',cue(1,'much faster')))):
        y=400+i*170
        with al(ez(q)): text(90,y+50,n,42,TX[c],1); text(90,y+98,s,32,MUT,2); box(500,y,960*v/1200*ez(q+.2,1),115,P[c][1],None,0,8); text(500+960*v/1200+24,y+76,('about 67','about 1,200')[i],46,TX[c],1)
    for k in range(7): u=cue(1,'Real systems')+k*1.2; pulse([(510,627),(1450,627)],u,u+1,BG,16)
    for k in range(3): u=(b[0]+.4,t+2,t+4.2)[k]; pulse([(SX[1]+342,226),(SX[1]+458,226)],u,u+2,INK,15)
    label(960,840,'calculated: real systems are slower',cue(1,'Real systems'),'red',50)
    note('A word here is a token, a word or a piece of one.')
def s11(b):
    y=440; row(y,[-9]*4,130)
    n,r,c=cue(0,'For the notes'),cue(0,'For the road'),cue(0,'For the calc')
    label(725,400,'faster memory',n+.5,'green',44); arrow((725,640),(725,585),n+.3,TX['green'],6); 
    for i in range(4): page(665+i*9,690-i*9,110,120,n+i*.1,'green',seed=i)
    path([(900,505),(1020,505)],r,TX['yellow'],12); label(960,330,'less delay',r+.5,'yellow',44); line([(960,350),(960,480)],TX['yellow'],4,ez(r+.6))
    label(1195,400,'short numbers',c+.6,'pink',44); arrow((1195,640),(1195,585),c+.3,TX['pink'],6)
    for i in range(8):
        with al(ez(c+.2+i*.05)): box(1053+i*36,665,30,60,P['pink'][1],None,0,5)
    u=c+1.6; pulse([(X4[0],y+65),(X4[3],y+65)],u,u+3.4,INK,16)
    w=cue(1,'hardware'); s=cue(1,'they can spread')
    with al(ez(w)): box(75,280,1770,560,None,TX['red'],5,22,[18,14])
    label(1560,800,'notice silent mistakes',w+.5,'red',46,w=500)
    for i in range(4):
        with al(ez(s+i*.4)): dot(X4[i]+130,y+20,17,RD)
def short(items):
    n=len(items); h=min(150,620/n-22)
    for i,(s,c,t) in enumerate(items): bx(230,240+i*(h+22),1460,h,s,c,50,None,t)
def s12(b): short([('short notes','green',.2),('only a few experts for each word','blue',cue(0,'asks only')),('shorter numbers','pink',cue(0,'uses shorter')),('fewer long trips','yellow',cue(0,'saves long'))])
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s09': [(90, 905, 1730, 0, 2, 7.1)], 's12': [(230, 860, 1460, 0, 0, 7.5)]}
moves(globals(),MOVE)
