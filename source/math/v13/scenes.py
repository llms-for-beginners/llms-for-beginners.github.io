import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one chat all the way through: seven words of question, then the answer word by word. Notes = the cache.
# blue = question and our chat, yellow = new word, purple = key, green = value and saved work, red = wasted, gray = empty or already there
META={'s00':(-1,'','Title'),'s01':(0,'The idea','One word at a time'),'s02':(0,'The idea','Take notes'),'s03':(1,'The cache','Work it out once, then keep it'),'s04':(1,'The cache','How much work is saved?'),'s05':(2,'The price','Notes take memory'),'s06':(2,'The price','A whole notebook for each chat'),'s07':(3,'Section 4.3','Paged attention in vLLM'),'s08':(4,'In short','What to remember')}
FIG={'s07':'Drawn from Figures 6 and 7'}
CH=['The idea','The rule','A closer look','In the paper','In short']
QW=('why','does','my','cat','sleep','all','day'); AW=('cats','rest','to','save')
qx=lambda i:95+i*217; wc=lambda i:qx(i)+102
def question(y,t,every=.14,h=100,c='in'):
    for i,w in enumerate(QW): bx(qx(i),y,204,h,w,c,50,None,t+i*every)
def s00(b):
    T(b,['KV cache:','don’t read it all again'],13,'Attention and memory','2309.06180','cs336.stanford.edu')
    page(1130,400,220,290,-9,'in',5,3); arrow((1375,545),(1475,545),-9,TX['yellow'],8); notebook(1510,400,240,290,-9,'p')
def s01(b):
    q,a,n=cue(0,'why does'),cue(0,'It answers'),cue(0,'And for each'); w,g,z=cue(1,'it would have'),cue(1,'And again'),cue(1,"People wouldn't")
    label(95,265,'you ask',.1,'in',42,'l'); question(300,q,.2)
    label(95,555,'it answers',a,'yellow',42,'l')
    T_=(a+.5,n+.3,w+2.0,g+2.2)
    for k,s in enumerate(AW):
        if k<2 or G_()>b[1]-.1: bx(qx(k),590,204,100,s,'yellow',50,None,T_[k])
    if G_()<b[1]-.05:
        path([(wc(1),580),(wc(1),470),(wc(6),470),(wc(6),412)],n+1,TX['yellow'],7); path([(wc(1),470),(wc(0),470),(wc(0),412)],n+1.3,TX['yellow'],7)
        for i in range(1,6): arrow((wc(i),470),(wc(i),412),n+1.5+i*.1,TX['yellow'],7)
        with al(ez(n+2)): box(qx(0)-6,584,216,112,None,TX['yellow'],7,14)
    else:
        for k,(t0,m) in enumerate(((w,9),(g,10))):
            u=(G_()-t0)/1.9*m
            if 0<u:
                fade=1-ez(t0+2.6,.3) if k==0 else 1
                for i in range(min(m,int(u)+1)):
                    x,y=(qx(i),300) if i<7 else (qx(i-7),590)
                    with al(fade): box(x-6,y-6,216,112,None,TX['err'],7,14)
        ez(w,1.9); ez(g,1.9)
        label(960,480,'all of them again, for every new word',w+.3,'err',50)
        pulse([(89,294),(1607,294),(1607,406),(89,406),(89,294)],z,z+2.2,INK,14)
def s02(b):
    r,n,l=cue(0,'you read it once'),cue(0,'and take notes'),cue(0,'you only look'); a,m,z=cue(1,'And whatever'),cue(1,'A model can'),cue(1,'But what does')
    person(960,480,75,.1,'gray','you'); page(150,300,380,480,.3,'in',8,3); label(340,855,'the long letter',.6,'in',46)
    arrow((560,500),(790,500),r,TX['in'],8); label(675,465,'read once',r+.2,'in',42,w=260)
    for i in range(8): pulse([(210,350+i*52),(470,350+i*52)],r+.1+i*.18,r+.3+i*.18,TX['yellow'],10)
    notebook(1390,300,380,480,n,'p'); label(1580,855,'your notes',n+.3,'p',46); arrow((1130,440),(1350,440),n,TX['p'],8)
    arrow((1350,570),(1130,570),l,TX['yellow'],8); label(1240,630,'look here',l+.2,'yellow',42,w=260)
    if G_()>l:
        with al(.6*ez(l+.3)): box(140,290,400,500,BG,None,0,8)
    label(1240,395,'add',a+.2,'p',42,w=200); pulse([(1130,440),(1350,440)],a+.3,a+1.3,TX['p'],16); pulse([(1130,440),(1350,440)],a+1.4,a+2.4,TX['p'],16)
    with al(ez(z)): box(1360,280,430,520,None,TX['yellow'],6,20); text(1575,590,'?',150,TX['yellow'],1,an='c')
def s03(b):
    k,v=cue(0,'One is called'),cue(0,'The other is'); kl,vl=cue(0,"It's a label"),cue(0,"That's the content"); ev,nw,lk=cue(1,'Every word of'),cue(1,'Then a new'),cue(1,'It looks back'); od,bk,kp,kv,kk,vv=cue(2,'And the old'),cue(2,'because a word'),cue(2,'and keeps'),cue(2,"That's the KV"),cue(2,'K for key'),cue(2,'V for value'); z=cue(3,'So how')
    question(215,-1,h=90)
    if G_()<b[1]-.05:
        with al(ez(.4)): box(qx(3)-6,209,216,102,None,TX['yellow'],7,14)
        for X,c,s,e,sub,t,tl in ((330,'p','key','an animal','a label: what the word offers',k,kl),(1010,'out','value','small, furry, sleeps a lot','the content it hands over',v,vl)):
            path([(wc(3),315),(wc(3),375),(X+290,375),(X+290,425)],t-.2,TX[c],7)
            with al(ez(t)): box(X,435,580,200,P[c][0],P[c][1],4,14); text(X+290,510,s,56,TX[c],1,an='c'); 
            label(X+290,590,e,tl,INK,42,w=540); label(X+290,710,sub,tl+.4,c,40,w=640)
    else:
        for i in range(8):
            t=ev+.1+i*.36 if i<7 else b[2]+9e9
            if i<7: bx(qx(i),390,204,90,'key','p',42,None,t); bx(qx(i),495,204,90,'value','out',42,None,t+.1)
        bx(qx(7),215,204,90,'cats','yellow',50,None,nw)
        path([(wc(7),310),(wc(7),660),(wc(0),660),(wc(0),614)],lk,TX['yellow'],7)
        for i in range(1,7): arrow((wc(i),660),(wc(i),614),lk+.9-i*.1,TX['yellow'],7)
        if G_()<b[2]-.05: label(960,735,'the new word looks back',lk+.3,'yellow',48)
        else:
            if G_()<kp-.05: label(960,735,'the old ones don’t change',od,INK,50); pulse([(wc(7),660),(wc(0),660)],bk+.2,bk+2,TX['yellow'],16)
            with al(ez(kp)): box(82,378,1530,218,None,TX['yellow'],8,18)
            if G_()>kp-.05: label(960,735,'worked out once, then kept',kp,'yellow',50)
            label(850,850,'KV cache',kv,INK,76); label(1240,825,'K: key',kk,'p',44,'l'); label(1240,885,'V: value',vv,'out',44,'l')
            pulse([(82,378),(1612,378),(1612,596),(82,596),(82,378)],z,z+2.2,INK,14)
def s04(b):
    st,al_,lg=cue(0,'every row'),cue(0,'Without the'),cue(0,'And each row'); w,af,rs=cue(1,'With the cache'),cue(1,'After that'),cue(1,'The rest is'); z=cue(2,'But notes'); wh=cue(2,"And this")
    Y=lambda r:330+r*115
    for r in range(4): label(192,Y(r)+50,f'step {r+1}',.1+r*.3,'gray',38,'r')
    label(605,275,'without the cache',al_,'err',48); label(1440,275,'with the cache',b[1] if G_()>b[1]-.3 else 1e9,'out',48) if G_()>b[1]-.3 else None
    s=78; X0,X1=205,1050
    for r in range(4):
        n=7+r; t=al_+.4+r*.8
        for i in range(n):
            with al(ez(t+(i/n)*.6,.25) if i==0 or G_()<t+1.2 else 1): box(X0+i*s,Y(r),s-8,72,P['err'][1],None,0,8)
        if G_()>b[1]-.3:
            t=w+.4 if r==0 else af+.2+(r-1)*.7
            for i in range(n):
                new=r==0 or i==n-1; q=ez(t+((i/n)*.8 if r==0 else (.3 if new else 0)),.25)
                with al(q): box(X1+i*s,Y(r),s-8,72,P['out'][1] if new else P['gray'][0],None if new else P['gray'][1],2,8)
    label(605,850,'more work each time',lg,'err',46); label(1240,850,'only the new word',af+.4,'out',46,w=420); label(1640,850,'in the notes',rs,'gray',46,w=360)
    for r in (1,2,3):
        with al(ez(z+(r-1)*.3)): box(X1-7,Y(r)-7,(6+r)*s+6,86,None,TX['p'],6,12)
    x,y,w_=X1-7,Y(3)-7,9*s+6; pulse([(x,y),(x+w_,y),(x+w_,y+86),(x,y+86),(x,y)],wh,wh+2,INK,14)
SX=lambda i:330+i*92
ROW=lambda r:300+r*165
CN=('in','out','w'); USED=(7,4,3)   # 14 of 48 slots, inside the 20 to 38% that the paper measured
def mem(t):
    with al(ez(t)): box(300,265,1530,520,'#171A20',P['gray'][1],4,18)
    label(1065,250,'memory of the chip',t+.2,'gray',42)
def slot(r,i,c,a=1):
    with al(a): box(SX(i),ROW(r),82,100,P[c][1],None,0,8)
def s05(b):
    m,e,ly,lo=cue(0,'sits in'),cue(0,'Every new'),cue(0,'in every layer'),cue(0,'So the longer'); mn,ea,z=cue(1,'many chats'),cue(1,'Each of them'),cue(1,'So how do')
    mem(.1); label(275,ROW(0)+64,'our chat',e-.3,'in',44,'r',190)
    N=USED[0]
    for i in range(N):
        t=e+.3+i*(lo+1.6-e)/N; q=ez(t,.3)
        with al(q): box(SX(i),ROW(0),82,46,P['p'][1],None,0,8); box(SX(i),ROW(0)+52,82,46,P['out'][1],None,0,8)
    if G_()<b[1]-.05: label(620,ROW(1)+25,'key',e+.7,'p',44); label(800,ROW(1)+25,'value',e+1.1,'out',44); label(1240,ROW(1)+25,'for every word, in every layer',ly,INK,44,w=700); label(1065,860,'longer chat, more memory',lo+.3,'yellow',50)
    else:
        for r in (1,2):
            label(275,ROW(r)+64,f'chat {r+1}',mn+(r-1)*.5,CN[r],44,'r',190)
            for i in range(USED[r]):
                with al(ez(ea+(r-1)*.4+i*.12,.3)): box(SX(i),ROW(r),82,46,P['p'][1],None,0,8); box(SX(i),ROW(r)+52,82,46,P['out'][1],None,0,8)
        label(1065,860,'one memory for all of them: how?',z,'yellow',50); pulse([(300,265),(1830,265),(1830,785),(300,785),(300,265)],z,z+2.4,TX['yellow'],16)
def s06(b):
    nb,rs,on,nt=cue(0,'Nobody'),cue(0,'reserved'),cue(0,'all in one'),cue(0,"It's like"); em,no,wt,z=cue(1,'so many pages'),cue(1,'And no other'),cue(1,'So a new'),cue(1,'What if')
    mem(-1); q=ez(nt+.2)
    for r in range(3):
        with al(1-q): label(275,ROW(r)+64,('our chat','chat 2','chat 3')[r],-1,CN[r],44,'r',190)
        notebook(130,ROW(r)-8,100,116,nt+r*.3,CN[r],0,3)
        for i in range(USED[r]): slot(r,i,CN[r])
        u=ez(rs+r*.35,1.0)
        for i in range(USED[r],16):
            with al(max(0,min(1,u*8-(i-USED[r])*.6))*(1-ez(em+r*.25-.1))): box(SX(i),ROW(r),82,100,'#1D2129',P['gray'][1],2,8)
        with al(ez(on+r*.2)): box(SX(0)-8,ROW(r)-8,16*92+6,116,None,TX[CN[r]],5,14)
    if G_()<b[1]-.05: label(900,860,'how long?',nb+.3,'yellow',50) if G_()<rs-.05 else label(1065,860,'reserved for the longest answer',rs,'yellow',50)
    else:
        for r in range(3):
            with al(ez(em+r*.25)*(1-.4*abs(math.sin(3*math.pi*lin(z,2.4))))): box(SX(USED[r]),ROW(r),(16-USED[r])*92-10,100,None,TX['err'],5,8); text(SX(USED[r])+((16-USED[r])*92-10)/2,ROW(r)+66,'empty',44,TX['err'],1,an='c')
        bx(90,825,220,90,'chat 4','yellow',46,None,no); label(345,888,'no room',wt,'err',48,'l')
        label(1230,888,'the paper measured: only 20 to 38% in use',em+.8,INK,42,w=1100)
MX=lambda i:1262+i*142
MY=lambda r:240+r*74
LX=lambda i:92+i*166
LY=lambda r:320+r*165
PH=(7,1,3)
def s07(b):
    note('The words are our example.')
    bl,q1,q2=cue(0,'The cache is cut'),cue(0,'Our question'),cue(0,'and most of'); me,tb=cue(1,'In memory'),cue(1,'So a table'); f,nx,nw=cue(2,'The first word'),cue(2,'The next word'),cue(2,'Only now'); la,ot=cue(3,'So the only'),cue(3,'And the free')
    label(425,265,'the notes of our chat',.3,'in',42,w=680)
    def cell(x,y,w,h,s,c,t,sz=36):
        with al(ez(t,.4)): box(x,y,w,h,P[c][0],P[c][1],3,8); text(x+w/2,y+h/2+sz*.36,s,fit(s,w-14,sz,1),INK,1,an='c')
    for r in range(3):
        t=bl+.3+r*.4 if r<2 else nw
        for i in range(4):
            with al(ez(t)): box(LX(i),LY(r),158,105,'#1D2129',P['gray'][1],2,8)
        with al(ez(t)): box(LX(0)-10,LY(r)-10,4*166+12,125,None,TX['in'],4,12)
    W=[(0,i,QW[i],'in',q1+.2+i*.2) for i in range(4)]+[(1,i,QW[4+i],'in',q2+.1+i*.25) for i in range(3)]+[(1,3,'cats','yellow',f+.5),(2,0,'rest','yellow',nw+.7)]
    for r,i,s,c,t in W: cell(LX(i),LY(r),158,105,s,c,t,42)
    if G_()<b[1]-.05:
        label(1360,265,'before: a whole notebook',.2,'gray',42,w=800); notebook(1190,330,340,430,.1,'gray'); strike(1170,320,380,450,bl)
        arrow((1130,545),(800,545),bl+.3,TX['in'],8)
    if G_()>b[1]-.1:
        label(1545,222,'memory',me,'gray',36)
        for p in range(9):
            label(1240,MY(p)+48,str(p),me+p*.18,'gray',36,'r')
            with al(ez(me+p*.18)): [box(MX(i),MY(p),135,66,'#1D2129',P['gray'][1],2,6) for i in range(4)]
        for r,i,s,c,t in W: cell(MX(i),MY(PH[r]),135,66,s,c,(cue(1,('The first one','and the second')[r])+.2 if t<b[1] else t+.5),36)
        label(950,265,'table',tb,'p',44)
        for r in range(3):
            t=tb+.3+r*.5 if r<2 else nw+.5
            with al(ez(t)): box(880,LY(r)+5,140,95,P['p'][0],P['p'][1],4,10); text(950,LY(r)+68,str(PH[r]),50,INK,1,an='c')
            arrow((772,LY(r)+52),(870,LY(r)+52),t,TX['p'],6); arrow((1028,LY(r)+52),(1190,MY(PH[r])+33),t+.3,TX['p'],6)
            pulse([(772,LY(r)+52),(1028,LY(r)+52),(1190,MY(PH[r])+33)],tb+1.8+r*.8,tb+2.8+r*.8,TX['yellow'],13) if r<2 else None
    if G_()>nx-.1:
        a=ez(nx)*(1-ez(nw,.3))
        with al(a): text(425,LY(2)+60,'“rest”: no room left',44,TX['err'],1,an='c')
    if G_()>b[3]-.1:
        with al(ez(la)): box(LX(1)-4,LY(2)-4,3*166+0,113,'#1D2129',TX['err'],5,10); text(LX(1)+245,LY(2)+66,'empty',44,TX['err'],1,an='c')
        for k,p in enumerate((0,4,5)):
            with al(ez(ot+.3+k*.5)): box(MX(0)-4,MY(p)-3,4*142+1,72,P['w'][0],P['w'][1],4,8); text(MX(0)+282,MY(p)+46,'chat 2',38,TX['w'],1,an='c')
        for k,p in enumerate((2,6,8)):
            with al(ez(ot+2.0+k*.35)): box(MX(0)-4,MY(p)-3,4*142+1,72,'#1D2129',TX['out'],4,8); text(MX(0)+282,MY(p)+46,'free',38,TX['out'],1,an='c')
def s08(b): short([('old keys and values don’t change','in',.2),('so keep them: the KV cache','p',cue(0,'so the model')),('less work, but more memory','yellow',cue(0,'It saves')),('small blocks, only when needed: little waste','out',cue(0,'handed out'))])
