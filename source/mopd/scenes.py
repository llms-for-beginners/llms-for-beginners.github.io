from blocks import *
CH=['Problem','Experts','Copying','Marking','Result','Bad habit','In short']
kit.SEC={0:'#DDE1E8',1:'#DDE1E8',2:TX['gray'],3:TX['purple'],4:TX['purple'],5:TX['yellow'],6:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'The problem','Three subjects, one model'),'s02':(1,'Step 1','One copy per subject'),'s03':(2,'The simple way','Studying someone else’s answers'),'s04':(3,'Step 2','The student writes, the experts mark'),'s05':(4,'It works','One student, three skills'),'s06':(5,'The catch','Bad habits get copied too'),'s07':(6,'In short','Three experts, one student')}
FIG={}
SUB=(('blue','math'),('yellow','instructions'),('green','puzzles'))
def lin(t,d): return max(0,min(1,(kit.G.T-t)/d))
def ico(k,cx,cy,s,t):
    "small picture of a subject: a sum, a checklist, number tiles"
    c=SUB[k][0]
    with al(ez(t,.3)):
        box(cx-s,cy-s,2*s,2*s,P[c][0],P[c][1],4,16)
        if k==0: text(cx,cy+s*.3,'a + b',s*.62,TX[c],1,an='c')
        elif k==1:
            for i in range(3): box(cx-s*.68,cy-s*.62+i*s*.46,s*.26,s*.26,P[c][1],None,0,4); box(cx-s*.24,cy-s*.56+i*s*.46,s*(.9-.2*(i==1)),s*.14,P[c][1],None,0,3)
        else:
            for i in range(4): X=cx-s*.62+(i%2)*s*.68; Y=cy-s*.62+(i//2)*s*.68; box(X,Y,s*.56,s*.56,P[c][1],None,0,6); text(X+s*.28,Y+s*.42,'8362'[i],s*.42,BG,1,an='c')
def s00(b):
    title_slide(b[0],['Can three AI experts','become one model?'],['Distilling Qwen3.8-27B','into Qwen3.8-27B'],'Together AI','December 2026',[('Article','x.com/togethercompute/status/2136182121563623635'),('Code','github.com/togethercomputer/post-training-cookbook')])
    for i,(c,_) in enumerate(SUB):
        x=1290+i*210; person(x,270,42,-9,c); line([(x,375),(1500+(i-1)*56,468 if i!=1 else 450)],P[c][1],8,1,True)
    person(1500,565,58,-9,'purple')
def s01(b):
    G=[(420,370),(960,270),(1500,370)]; W=('math','following','number'); u=cue(1,'pull')
    T=kit.G.T; a=ez(u,.4); ph=(T-u)*2.6
    dx=a*70*math.sin(ph)*(1-.0); dy=a*18*math.cos(ph*1.7)
    ez(u,b[1]+kit.CUR[3].get('s01_1',5.5)+1.2-u); X,Y=960+dx,690+dy
    person(X,Y,74,.1,'gray')
    label(960,900,'one AI model',.2,'gray',40)
    for i,(p,w) in enumerate(zip(G,W)):
        t=cue(0,w)
        with al(ez(.1)): box(p[0]-88,p[1]-88,176,176,NEU,LINE,4,16)
        ico(i,p[0],p[1],88,t); label(p[0],p[1]-112 if i!=1 else p[1]+0,'' if i==1 else SUB[i][1],t,SUB[i][0],40)
        if i==1: label(p[0]+120,p[1]+14,SUB[1][1],t,'yellow',40,'l')
        q=[(X-130,Y-90),(X,Y-150),(X+130,Y-90)][i]; e=[(p[0]+110,p[1]+80),(p[0],p[1]+110),(p[0]-110,p[1]+80)][i]
        s=(math.sin(ph+(2.1*i))+1)/2 if T>u else 0
        line([q,e],P[SUB[i][0]][1],8+10*a*s,ez(cue(1,'Taught')+i*.15,.5),True)
def s02(b):
    t0=.1; u=cue(0,'three'); w=cue(0,'practices'); z=cue(0,'expert')
    person(870,330,58,t0,'gray'); label(1000,345,'same model',.3,'gray',38,'l')
    for i,(c,n) in enumerate(SUB):
        x=400+i*560; line([(870+(i-1)*90,460),(x-90+(1-i)*34,556)],MUT,6,ez(u+i*.2,.5),True)
        person(x-90,665,56,u+.3+i*.2,'gray'); person(x-90,665,56,z-.5+i*.2,c)
        ico(i,x+110,668,70,w+i*.25)
        label(x,860,n,w+i*.25,c,42)
        # practice: rounds of little answers filling a row of dots
        for k in range(7):
            with al(ez(w+.5+k*.28+i*.06,.2)): dot(x-105+k*35,800,9,P[c][1])
def s03(b):
    v=cue(0,'study')
    with until(b[1]):
        for i,(c,n) in enumerate(SUB):
            y=290+i*225; person(230,y,46,.1+i*.15,c)
            arrow((340,y+10),(480,y+10),v+i*.25,P[c][1],7)
            for k in range(3): page(510+k*150,y-72,128,165,v+.2+i*.25+k*.3,c,5,i*7+k)
            arrow((985,y+10),(1290,515+(i-1)*50),v+1.2+i*.2,P[c][1],7)
        person(1450,490,84,cue(0,'student'),'purple'); label(1450,740,'student',cue(0,'student'),'purple',42)
        label(735,905,'answers the experts wrote',v+.6,sz=38)
    # its own answer: a road, and a step off it
    t=b[1]-.1
    with al(ez(t)):
        box(110,560,1700,160,NEU,None,0,20); label(150,540,'the experts’ answers stay here',t,'gray',38,'l')
        for i in range(12): box(170+i*138,633,70,12,LINE,None,0,4)
    ez(t+.2,2.6); q=lin(t+.2,2.5); P0=[(170,640),(520,640),(800,632),(1010,600),(1180,520),(1340,410),(1480,330)]
    line(P0,PU,12,q,False); 
    if q>0:
        D=[math.dist(a,c) for a,c in zip(P0,P0[1:])]; z=q*sum(D); k=0
        while k<5 and z>D[k]: z-=D[k]; k+=1
        f=min(1,z/D[k]); dot(lerp(P0[k][0],P0[k+1][0],f),lerp(P0[k][1],P0[k+1][1],f),20,PU)
    label(1790,770,'a sketch',t+.8,sz=32,an='r')
    m=cue(1,'mistakes'); label(1480,270,'its own mistake',m-.5,'red',44); label(1620,400,'?',m-.2,'red',96)
def words(x,y,w,rows,t,d,marks=None,c='purple',seed=1):
    "an answer being written word by word; marks=(t,d) then marks each word: kept, or crossed in red"
    R=random.Random(seed); n=0; W=[]
    for r in range(rows):
        X=x
        while True:
            l=R.choice([60,84,110,70,130]); 
            if X+l>x+w: break
            W.append((X,y+r*62,l,R.random()<.2)); X+=l+18
    for i,(X,Y,l,bad) in enumerate(W):
        s=t+d*i/len(W)
        with al(ez(s,.15)): box(X,Y,l,34,P[c][1],None,0,8)
        if marks:
            m=marks[0]+marks[1]*i/len(W)
            with al(ez(m,.2)):
                if bad: box(X,Y,l,34,P['red'][0],RD,3,8); line([(X+6,Y+17),(X+l-6,Y+17)],RD,5,1,False)
                else: box(X-3,Y-3,l+6,40,TX[c],None,0,9)
def s04(b):
    m=cue(0,'marks'); w=cue(0,'writes')
    with until(b[1]):
        person(250,460,78,.1,'purple'); label(250,690,'student',.2,'purple',42)
        with al(ez(.2)): box(480,230,900,560,NEU,PU,4,18)
        arrow((395,480),(465,480),w,PU,7)
        words(530,280,800,8,w,2.0,(m+.1,2.1))
        person(1630,460,78,cue(0,'expert'),'blue'); label(1630,690,'math expert',cue(0,'expert'),'blue',42)
        arrow((1480,480),(1395,480),m,BL,7)
        with al(ez(m+1.2)): box(560,835,60,30,TX['purple'],None,0,8); box(970,835,60,30,P['red'][0],RD,3,8); line([(976,850),(1024,850)],RD,5,1,False)
        label(640,862,'more of this',m+1.2,sz=34,an='l'); label(1050,862,'less of this',m+1.6,sz=34,an='l'); label(1630,862,'an example',m+1.6,sz=32)
    t=b[1]; g=cue(1,'each')
    person(270,480,78,t,'purple'); label(270,710,'student',t,'purple',42)
    for i in range(3): line([(430,480),(1330,290+i*225)],LINE,5,ez(t+.3+i*.3,.5),False)
    for i,(c,n) in enumerate(SUB):
        y=290+i*225; k=ez(g+i*.35,1.0); s=t+.3+i*.3
        X=lerp(620,1130,k); Y=lerp(480+(i-1)*150,lerp(480,y,.778),k)
        ico(i,X,Y,60,s)
        person(1480,y,46,s,c); label(1590,y+22,n,s,c,40,'l')
    pulse([(300,905),(1620,905)],b[1]+5.6,b[1]+7.6,TX['yellow'],12)
def s05(b):
    u=cue(0,'one student'); D=((79.0,77.8),(94.4,92.9),(90.3,89.5)); k=cue(0,'When Together')
    line([(150,800),(1770,800)],LINE,5,1,False)
    for i,((c,n),(e,z)) in enumerate(zip(SUB,D)):
        x=400+i*560; t=.8+i*.8; h=4.0*e*ez(t,.8); box(x-150,800-h,130,h,P[c][1],None,0,10)
        t2=u+i*.7; h2=4.0*z*ez(t2,.8); box(x+20,800-h2,130,h2,PU,None,0,10)
        label(x,856,n,t,c,42); label(x-85,800-4.0*e-16,f'{e:.1f}',t+.5,c,36); label(x+85,800-4.0*z-16,f'{z:.1f}',t2+.5,'purple',36)
    for i in range(3):                                        # what the expert has goes over to the student
        x=400+i*560; v=b[1]-1.2+i*.8; pulse([(x-85,760),(x-85,700),(x+85,700),(x+85,760)],v,v+1.3,INK,13)
    with al(ez(.4)):
        for i in range(3): box(400+i*36,292,30,30,P[SUB[i][0]][1],None,0,6)
    label(520,319,'the expert in that subject',.4,sz=36,an='l')
    with al(ez(u-.3)): box(1200,292,30,30,PU,None,0,6)
    label(1245,319,'the one student',u-.3,'purple',36,'l')
    label(960,912,'test scores, out of 100',k,sz=32)
def ecard(x,y,w,c,t,d,t0):
    with al(ez(t0,.3)): box(x,y,w,230,P[c][0],P[c][1],4,18)
    for i in range(2): label(x+w/2,y+98+i*78,'e   '*8+'e',t+i*d,c,58,w=w-60)
def s06(b):
    o=cue(0,'one expert'); z=cue(1,'student did')
    with al(ez(.1)): box(90,330,500,330,NEU,MUT,3,18)
    label(340,300,'the request',.2,sz=38)
    label(340,440,'a database query',cue(0,'Asked'),sz=44); label(340,505,'with many e’s',cue(0,'with many'),YL,44)
    codecard(200,535,280,100,cue(0,'Asked')+.2,'gray')
    path([(605,440),(700,440),(700,335),(765,335)],o-.5,YL,7); path([(605,560),(700,560),(700,665),(765,665)],z-.5,PU,7)
    person(860,320,44,.4,'yellow'); ecard(980,215,850,'yellow',o+.3,.9,.5)
    person(860,650,44,.8,'purple'); ecard(980,545,850,'purple',z+.2,.8,.9)
    label(1405,500,'the instructions expert',o-.2,'yellow',36); label(1405,830,'the student',z-.2,'purple',36)
def s07(b):
    q=cue(0,'student copies'); e=cue(1,'To sum'); f=cue(1,'right expert'); g=cue(1,'become one')
    with until(b[1]):
        label(520,260,'read this first',cue(0,'Read')+.4,'yellow',46)
        person(230,500,60,.1,'yellow'); label(230,690,'expert',.2,'yellow',40); page(370,300,300,420,.3,'yellow',7,2)
        arrow((700,510),(1160,510),q-.2,PU,7)
        page(1190,300,300,420,q,'purple',7,2); person(1660,500,60,q,'purple'); label(1660,690,'student',q+.2,'purple',40)
    person(960,585,62,e,'purple'); label(1100,615,'one model',g,'purple',46,'l')
    for i,(c,n) in enumerate(SUB):
        x=460+i*500; person(x,265,42,f+i*.3,c); label(x+(90 if i==1 else 0),300 if i==1 else 395,n,f+i*.3,c,38,'l' if i==1 else 'c')
        line([[(570,330),(850,510)],[(960,365),(960,455)],[(1350,330),(1070,510)]][i],P[c][1],7,ez(f+.3+i*.3,.5),True)
    label(960,790,'Read the article',g+.4,TEAL,42); label(960,850,'x.com/togethercompute/status/2136182121563623635',g+.4,sz=34)
