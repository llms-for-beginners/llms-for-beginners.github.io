import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('blue','#143346','#4FB0DC','#8FD3F2'); color('red','#43201F','#E4574C','#FF938A')   # blue = layers, orange = the memory and its notes, green = the gate, purple = experts, gray = without memory, yellow = look here
CH=['1 Introduction','2 The memory','3 How much?','4 Results','5 Long texts','6 Why it helps','8 In short']
kit.SEC={0:'#DDE1E8',1:TX['orange'],2:TX['purple'],3:TX['blue'],4:TX['green'],5:TX['red'],6:TX['yellow']}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Work it out, or look it up'),'s02':(0,'Section 1','Six layers for one name'),'s03':(0,'Section 1','A memory beside the layers'),'s04':(1,'Section 2.2','The last words are the key'),'s05':(1,'Section 2.2','From phrase to row'),'s06':(1,'Section 2.3','A gate checks the note'),'s07':(1,'Section 2.5','Where the book is stored'),
's08':(2,'Section 3','Experts or memory?'),'s09':(2,'Section 3.1','The best mix'),'s10':(3,'Section 4','Same size, better scores'),'s11':(3,'Section 4.2','Even more memory'),'s12':(4,'Section 5','Facts far apart'),'s13':(5,'Section 6.1','Like extra layers'),'s14':(5,'Section 6.2','Where the note goes in'),'s15':(5,'Section 6.3','Switching the memory off'),'s16':(5,'Section 6.5','The gate at work'),'s17':(6,'Section 8','In short')}
kit.FIGPRE=''
FIG={'s02':'Table 3','s03':'Drawn from Figure 1','s04':'Drawn from Section 2.2','s05':'Drawn from Equation 1','s06':'Drawn from Equation 4','s07':'Figure 2, also Section 6.4','s08':'Drawn from Equation 7','s09':'Figure 3','s10':'Table 1','s11':'Table 1, also Section 3.2','s12':'Table 2','s13':'Drawn from Figure 4','s14':'Figure 5','s15':'Figure 6','s16':'Figure 7'}
G_=lambda:kit.G.T
def upto(t): return al(1-ez(t-.3,.3))
def run(P_,t,n=2,d=2.2,gap=.5,c=INK,r_=14):
    for k in range(n): pulse(P_,t+k*(d+gap),t+k*(d+gap)+d,c,r_)
def look(x,y,w,h,t,c='yellow',t1=None):
    with al(ez(t,.3)*(1-(ez(t1,.3) if t1 else 0))): box(x,y,w,h,None,TX[c],6,14)
def cells(x,y,seed,t,c='orange',n=6,s=34,g=5):
    "a note: a short list of numbers, drawn as shades"
    R=random.Random(seed)
    with al(ez(t,.3)):
        for i in range(n): box(x+i*(s+g),y,s,s,mix(P[c][0],P[c][1],R.uniform(.1,1)),None,0,5)
def book(x,y,w,rows,t,h=54,gap=8,hit={},c='orange',names=None,every=.07,s=30,n=6,seed=0):
    "the phrase book: numbered rows, each holding a note. hit={row: second}. Returns the center y of each row"
    Y=[]
    with al(ez(t)): box(x-16,y-16,w+32,rows*(h+gap)-gap+32,NEU,P[c][1],4,16)
    for i in range(rows):
        yy=y+i*(h+gap); Y.append(yy+h/2)
        with al(ez(t+.15+i*every,.3)):
            box(x,yy,w,h,P[c][0],None,0,8)
            if names: text(x+18,yy+h/2+12,names[i],fit(names[i],w-n*(s+5)-50,34,2),INK,2)
        cells(x+w-n*(s+5)-10,yy+(h-s)/2,seed*50+i,t+.15+i*every,c,n,s)
        if i in hit: look(x-4,yy-4,w+8,h+8,hit[i])
    return Y
TOK=['impact','of','Diana',',','Princess','of','Wales']; TWD=[190,110,170,60,230,110,180]
def sent(y,t,lit={},x=None,h=84,every=.08,sz=46,dim=None):
    "the example sentence. lit={word index: (color, second)}. Returns (left, right) of every word"
    X=x if x is not None else (1920-sum(TWD)-14*6-60)/2+60; R=[]
    label(X-14,y+h/2+15,'…',t,'gray',sz,'r')
    for i,(s,w) in enumerate(zip(TOK,TWD)):
        with al(ez(t+i*every,.3)): box(X,y,w,h,P['gray'][0],P['gray'][1],3,10)
        if i in lit:
            c,u=lit[i]
            with al(ez(u,.3)): box(X,y,w,h,P[c][0],P[c][1],5,10)
        with al(ez(t+i*every,.3)): text(X+w/2,y+h/2+15,s,sz,INK,1,an='c')
        R.append((X,X+w)); X+=w+14
    return R
def rowstack(x,y,w,n,t,h,g,lit={},every=.08,c='blue'):
    "layers with room for text beside them. lit={index:(color,second)}. Returns center y"
    C_=[]
    for i in range(n):
        Y=y-(i+1)*(h+g); C_.append(Y+h/2)
        with al(ez(t+i*every,.3)): box(x,Y,w,h,P[c][0],P[c][1],3,8)
        if i in lit:
            with al(ez(lit[i][1],.3)): box(x,Y,w,h,mix(P[lit[i][0]][0],P[lit[i][0]][1],.55),P[lit[i][0]][1],4,8)
    return C_
def s00(b):
    title_slide(b[0],['Conditional Memory','via Scalable Lookup'],['A New Axis of Sparsity for','Large Language Models'],'Xin Cheng, Rui Tian, Wangding Zeng, and others','Peking University, DeepSeek-AI  ·  January 2026',[('Paper','arxiv.org/abs/2601.07372'),('Code','github.com/deepseek-ai/Engram')])
    x,y=1400,250; box(x-16,y-16,412,452,NEU,P['orange'][1],4,16)
    for i in range(6):
        box(x,y+i*72,380,60,P['orange'][0],None,0,8); R=random.Random(i)
        for k in range(6): box(x+126+k*41,y+i*72+13,34,34,mix(P['orange'][0],P['orange'][1],R.uniform(.1,1)),None,0,5)
        text(x+18,y+i*72+43,str(i+1),36,TX['orange'],1)
    box(x-4,y+212,388,68,None,TX['yellow'],6,12)
def s01(b):
    p,w,l=cue(0,'a phrase'),cue(1,'You could'),cue(1,'Or you look'); q,h=cue(2,'Looking'),cue(2,'your head')
    person(230,420,74,.1,'blue')
    with al(ez(.2)): box(430,230,560,600,NEU,P['gray'][1],4,14)
    for i,v in enumerate((.9,.75,.62,.85,.7,.8)): 
        with al(ez(.3+i*.08)*(1-ez(p) if i==2 else 1)): box(480,275+i*90,460*v,36,P['gray'][0],None,0,8)
    look(468,443,320,60,p); label(710,890,'a foreign text',cue(0,'a foreign'),'gray',44)
    with al(ez(p)): text(628,487,'? ? ?',40,TX['yellow'],1,an='c')
    label(1420,250,'work it out',w,'gray',52)
    for i in range(3): 
        bx(1080+i*240,280,200,90,f'word {i+1}','gray',40,None,w+.4+i*.4)
        if i: arrow((1080+i*240-36,325),(1080+i*240-6,325),w+.3+i*.4,MUT)
    label(1420,470,'look it up',l,'orange',52); book(1130,520,580,5,l+.3,54,8,{2:cue(1,'phrase book')+.4})
    pulse([(800,473),(1100,473),(1100,671),(1700,671)],q-.2,q+1.6,TX['yellow'],16)
    label(230,640,'free',h+.2,'green',54); label(230,700,'for the story',h+.5,'green',44); z=cue(2,'So what does'); run([(480,800),(940,800)],z-.4,1,2.4)
LAY=lambda i:738-(i+1)*88      # top of layer i in the six-layer picture
def six(t,every=.12,x=90,w=430):
    for i in range(6): bx(x,LAY(i)+8,w,76,f'layer {i+1}','blue',40,None,t+i*every)
def s02(b):
    R=sent(790,.1,{6:('yellow',cue(1,'at the word'))},every=.22); s=cue(0,'The model is'); six(s,.2)
    f,t,d=cue(1,'In the first'),cue(2,'Then'),cue(2,'Only at')
    run([(502,780),(502,215)],cue(0,'each layer'),2,2.0)
    for i0,n,s_,c,tt in ((0,3,'a country','gray',f),(3,2,'a title: Princess of Wales','yellow',t),(5,1,'Diana, Princess of Wales','green',d)):
        y1=LAY(i0+n-1)+8; h=n*88-12
        with al(ez(tt)): line([(536,y1+4),(556,y1+4),(556,y1+h-4),(536,y1+h-4)],P[c][1],6)
        bx(590,y1,1240,h,s_,c,54,None,tt+.2)
    run([(502,780),(502,215)],d+2.2,1,2.4); z=b[3]; pulse([(545,730),(545,220)],z,z+2.6,INK,16); c=cue(3,"It would"); look(R[4][0]-8,782,R[6][1]-R[4][0]+16,100,c,'orange')
    note('Table 3 repeats an example from Ghandeharioun et al. (2024). The words on the right are shortened.')
def s03(b):
    sent(790,-1); six(-1); m=cue(0,'Beside'); p=cue(0,'a phrase book')
    N=['by the way','the Milky Way','Princess of Wales','the Great','Four Great Inventions','…']; label(1390,250,'Engram, a phrase book',cue(0,'called'),'orange',50)
    n=cue(1,'it holds'); f=cue(2,'fetches')
    Y=book(1010,300,780,6,m,62,10,{2:f-.4},names=N,s=36,n=6)
    w0=cue(0,"It doesn't"); run([(360,880),(1560,880)],w0+.1,1,2.2,.5,'#F2DC7A')
    run([(970,330),(970,700)],cue(0,'It works')+.8,1,2.6,.5,TX['orange']); run([(1522,760),(1786,760)],cue(1,'learned'),1,2.2,.5,TX['orange'])
    look(1522,290,264,442,cue(1,'The note is'),'yellow',b[2]-.2); (label(757,560,'a note =',cue(1,'The note is'),'orange',46),label(757,625,'a list of numbers',cue(1,'a list'),'orange',46)) if G_()<b[2]-.1 else None
    w=f+.2; path([(990,Y[2]),(760,Y[2]),(760,LAY(1)+46),(534,LAY(1)+46)],w,P['orange'][1],8)
    if G_()>w: q=ez(w+.7,1.4); cells(lerp(1000,560,q),lerp(Y[2],LAY(1)+46,ez(w+.9,.9))-90 if q<1 else LAY(1)-44+20,2,w+.6,s=30)
    a=cue(2,'adds it'); look(82,LAY(1)+2,446,88,a,'orange'); label(690,LAY(0)+66,'+ note',a,'orange',44)
    z=cue(2,'But how'); run([(500,900),(1420,900)],z,1,2.4) if False else look(1004,Y[2]-37,792,74,z+.6)
    note('The memory sits at layers 2 and 15 of the large models.' if G_()>b[2] else 'The phrases are examples from the paper.')
def s04(b):
    a,c=cue(0,'the last two'),cue(0,'the last three'); w=b[1]
    y=230; R=sent(y,.1,{6:('yellow',cue(0,'At each'))}); 
    def br(i,j,yy,t,col,s):
        with al(ez(t)): line([(R[i][0],yy-22),(R[i][0],yy),(R[j][1],yy),(R[j][1],yy-22)],P[col][1],7)
        label((R[i][0]+R[j][1])/2 if False else R[i][0]-20,yy+10,s,t+.2,col,42,'r')
    
    e=cue(0,'At each')+.4
    with al(1-ez(b[2]-.5,.4)):
        label(110,520,'at the words before:',e,'gray',40,'l')
        for i,w in enumerate(('impact of','of Diana','Princess of')): bx(110,550+i*100,400,80,w,'gray',42,None,e+.5+i*.7)
    run([(R[0][0],y-18),(R[6][1],y-18)],e,1,2.6,.5,TX['yellow']); br(5,6,366,a,'orange','last two'); br(4,6,430,c,'orange','last three')
    k1,k2=cue(1,'of Wales'),cue(1,'Princess'); l=cue(1,'capital'); run([(1190,615),(1710,615)],cue(1,'Small')-.9,1,1.8,.5,TX['yellow']); run([(1190,485),(1190,745)],l+.7,1,2.0,.5,TX['yellow'])
    for i,(s,s2,t) in enumerate((('of Wales','of wales',k1),('Princess of Wales','princess of wales',k2))):
        X=1010 if i==0 else 1010; yy=500+i*130
        with al(1-ez(l,.4)): bx(1190,yy,520,100,s,'orange',48,None,t)
        with al(ez(l,.4)): bx(1190,yy,520,100,s2,'orange',48)
    label(1160,565,'key 1',k1+.2,'orange',44,'r'); label(1160,695,'key 2',k2+.2,'orange',44,'r')
    run([(R[4][0],445),(R[6][1],445)],k2+1.0,1,2.0,.5,TX['yellow']); t=b[2]; m=cue(2,'far more'); r=cue(2,'than rows'); Q=random.Random(5)
    n=int(150*ez(m-.3,1.6))
    for i in range(n): dot(110+(i%25)*33,485+(i//25)*46,11,P['orange'][1])
    label(510,820,'possible phrases',m,'orange',44)
    for i in range(6): 
        with al(ez(r+i*.06)): box(1190,790+i*17-20,520,12,P['gray'][1],None,0,4)
    label(1160,825,'rows',r,'gray',44,'r'); z=cue(2,"So the rows"); run([(1450,735),(1450,880)],z,1,1.8,.5,TX['yellow'])
    note('In the paper, the pieces are tokens: words or parts of words. The dots are a sketch.',938)
def s05(b):
    f,h,sm=cue(0,'A fixed'),cue(0,'hashing'),cue(0,'the same row')
    one=1-ez(b[1]-.1,.4)
    bx(90,240,440,110,'princess of wales','orange',44,None,.1)
    if one>0:
        with al(one):
            arrow((540,295),(650,295),f+.2); bx(660,230,360,130,'recipe','blue',52,None,f+.3); label(840,420,'hashing',h,'blue',44)
            arrow((1030,295),(1140,295),cue(0,'a row number')); bx(1150,240,200,110,'5','orange',64,None,cue(0,'a row number')+.2)
            Y=book(1450,240,360,6,cue(0,'a row number')-.6,84,14,{4:cue(0,'a row number')+.7},names=[str(i+1) for i in range(6)],every=.2,s=32,seed=1)
            run([(300,360),(300,500),(1250,500),(1430,Y[4])],sm-.6,1,2.2,.5,TX['yellow'])
            label(700,600,'same phrase, same row',sm,'orange',52)
    g=b[1]
    if G_()>g-.1:
        bx(90,390,440,110,'my old bicycle','gray',44,None,cue(1,'two different'))
        s=cue(1,'several'); A=[(4,4),(1,5),(5,2),(3,0)]; sl=cue(1,'on the same')
        for k in range(4):
            t=[g,s,s+.5,s+1.0][k]; x=640+k*305; i,j=A[k]
            Y=book(x,300,240,6,t,72,9,{},names=None,every=.02,s=24,n=6,seed=k+1); label(x+120,262,f'recipe {k+1}',t+.1 if k else cue(1,'its own'),'blue',38)
            u=[cue(1,'two different')+.6,s+.6,s+1.1,s+1.6][k]; look(x-4,Y[i]-38,248,76,u,'orange')
            look(x-4 if i!=j else x-12,Y[j]-38-(8 if i==j else 0),248+(16 if i==j else 0),76+(16 if i==j else 0),[sl,u+.3,u+.3,u+.3][k],'gray' if i!=j else 'red')
        n=cue(2,'The rows from'); un=cue(2,"It's unlikely"); run([(760,255+0),(1675,255+0)] if False else [(760,860),(1675,860)],un+.3,1,2.4) if G_()<n-.2 else None
        label(620,880,'one note:',n+.3,'orange',44,'r')
        for k in range(4): cells(700+k*262,845,(k+1)*50+A[k][0],n+.5+k*.35,n=6,s=36)
        look(690,833,1040,60,b[3]+.2)
        label(310,600,'same row in table 1',sl+.3,'red',38,w=440); label(310,690,'different rows here →',cue(2,'the same two')+.2,'green',38,w=440)
    note('The rows are an example. The large models use eight tables for each phrase length.' if G_()>g else 'The row numbers are an example.',938)
def door(x,y,w,h,q,t,c='green'):
    "a gate with two wings. q=1 open, 0 closed"
    with al(ez(t)): 
        box(x-14,y-14,w+28,h+28,None,P[c][1],7,10); k=(h/2-4)*(1-.86*q)
        box(x,y,w,k,P[c][1],None,0,4); box(x,y+h-k,w,k,P[c][1],None,0,4)
def s06(b):
    m,s=cue(0,'several'),cue(0,'another phrase'); g,c1,c2=b[1],cue(1,'the note'),cue(1,'what the model'); fi,no=cue(2,'the gate opens'),cue(2,"If they don't")
    label(330,240,'the note',.1,'orange',46); label(330+0,585,'the note',s,'orange',46) if False else None
    for r,(y,s_,t,sd,cc) in enumerate(((330,'princess of wales',.2,104,'orange'),(640,'my old bicycle',s,77,'red'))):
        bx(90,y-60,480,84,s_,cc,44,None,t); cells(150,y+44,sd,t+.3,cc,8,38)
    with upto(b[1]+.2): label(1180,340,'which meaning?',m,'yellow',52); label(1180,650,'the wrong phrase',s+.4,'red',52)
    qa=ez(fi,.9)*.95+.0; qb=.35*(1-ez(no+.3,.9)) if G_()>no else .35
    qa=max(qa,.35*(1-ez(fi,.9)))
    run([(995,564),(995,460)],c2+.7,1,1.4,.4,TX['blue']); run([(585,375),(925,375)],c2+1.6,1,1.4,.4)
    door(960,300,70,150,qa,g); door(960,610,70,150,qb,g+.3); label(995,250,'gate',g+.2,'green',48)
    with al(ez(c2)): line([(995,520),(995,488)],P['blue'][1],6); line([(995,540),(995,572)],P['blue'][1],6)
    if G_()>c2-.1: 
        with al(ez(c2)): box(640,500,710,64,P['blue'][0],P['blue'][1],3,10); text(995,544,'what the model understands so far',40,INK,1,an='c')
    for y,t in ((375,g+.4),(685,g+.7)): line([(585,y),(925,y)],P['orange' if y<500 else 'red'][1],8,ez(t,.6),True)
    line([(1055,375),(1390,375)],P['orange'][1],8,ez(fi+.6,.6),True); line([(1055,685),(1200,685)],P['red'][1],2,ez(no+.9,.6),True)
    bx(1410,300,420,150,'goes in','orange',54,None,cue(2,'the note goes in')); 
    with al(ez(no+1.0)): text(1230,702,'almost nothing',48,TX['gray'],1)
    run([(585,375),(1390,375)],fi+1.2,2,1.8,.4); run([(585,685),(940,685)],no+1.4,2,1.5,.4,TX['red']); z=cue(3,'But such')
    for i in range(9): 
        with al(ez(z+i*.14,.3)): box(110+i*192,850,176,34,P['orange'][0],P['orange'][1],3,6)
    note('The phrase “my old bicycle” is our example of a wrong match.',938)
def s07(b):
    f,r,k=.2,cue(0,'the row numbers'),cue(0,'So they are')
    with al(ez(f)): box(90,230,640,600,NEU,P['blue'][1],5,18); text(410,290,'graphics card',46,TX['blue'],1,an='c')
    label(410,880,'fast, but limited',cue(0,'limited'),'blue',46)
    L=[]
    for i in range(6):
        y=720-i*76; L.append(y+31); bx(190,y,440,62,f'layer {i+1}','blue',36,None,.4+i*.08)
    nm=cue(1,'normal memory'); 
    with al(ez(nm-.4)): box(1010,230,820,600,NEU,P['orange'][1],5,18); text(1420,290,'normal memory' if G_()<b[2] else 'speed, without and with the book',44,TX['orange'] if G_()<b[2] else INK,1,an='c')
    label(1420,880,'much more room',nm+.4,'orange',46) if G_()<b[2] else None
    with upto(nm-.2): label(1280,470,'the text',r,'yellow',56); label(1280,550,'gives the row numbers',r+.6,'yellow',50); 
    if G_()<nm: arrow((1280,570),(1280,625),k); label(1280,690,'known before layer 1',k+.4,'orange',50)
    v=b[2]; fade=1-ez(v-.4,.35); Y=[368+i*66 for i in range(7)]
    with al(fade): book(1060,340,720,7,nm,56,10,{2:cue(1,'the notes are')-.3},names=['by the way','the Milky Way','Princess of Wales','the Great','…','…','…'])
    run([(612,800),(612,320)],2.2,3,2.2); run([(1100,492),(1480,492)],r+1.6,1,2.0,.5,TX['yellow'])
    w=cue(1,'While'); look(184,714,452,74,w,'blue',b[2]); u=cue(1,'the notes are')
    if G_()>u-.2: 
        path([(1000,Y[2]),(870,Y[2]),(870,L[1]),(640,L[1])],u,P['orange'][1],8)
        cells(lerp(880,745,ez(u+.6,1.4))-60,L[1]-60,2,u+.5,n=5,s=30)
    if G_()>v:
        for i,(n,a,z) in enumerate((('small',9032,8858),('larger',6316,6140))):
            y=360+i*220; q=v+.6+i*1.0
            for j,(x,c) in enumerate(((a,'gray'),(z,'orange'))):
                tt=q+j*.4
                with al(ez(tt)): box(1070,y+j*70,x*.055*ez(tt,.7),60,P[c][1],None,0,6); text(1070+x*.055+16,y+j*70+44,f'{x:,}',42,TX[c],1)
        run([(1070,840),(1790,840)],v+4.2,1,2.4,.5,TX['orange'])
    z=cue(3,'how big'); look(1002,222,836,616,z)
    note('Table 4: words (tokens) per second, for two models with 4 and 8 billion weights, and a book with 100 billion numbers.' if G_()>v else 'Drawn for one graphics card.',938)
EX=[(i,j) for i in range(5) for j in range(8)]
def s08(b):
    e,w,rs=cue(0,'experts'),cue(0,'only a few'),cue(0,'The others'); m,rr=cue(1,'The memory'),cue(1,'only a few rows'); f,mr,ex=cue(2,'fixed'),cue(2,'more memory'),cue(2,'fewer')
    A={3,12,21,30}; B={5,17}; mv=ez(mr,1.6); n=40; k=int(round(10*mv))
    label(500,250,'experts',e,'purple',54)
    gone=[39,38,37,36,35,34,33,32,31,29][:k]
    for i in range(n):
        x=90+(i%8)*104; y=290+(i//8)*104
        with al(ez(.1+(i%8+i//8)*.05,.3)*(1 if i not in gone else .12)):
            on=ez(w+list(sorted(A)).index(i)*.2) if i in A else 0
            box(x,y,90,90,mix(P['purple'][0],TX['purple'],on),P['purple'][1],3,12)
    label(500,870,'a few work, the others rest',w+.4,'purple',44)
    label(1430,250,'memory',m,'orange',54)
    rows=6+k
    for i in range(16):
        t=m+i*.06 if i<6 else -1
        if i<6 or i<rows:
            with al(ez(t,.3) if i<6 else 1): box(1080,290+i*32,700,26,mix(P['orange'][0],TX['orange'],ez(rr+.2*(i==4)) if i in (1,4) else 0),P['orange'][1],2,5)
    label(1430,870,'a few rows are read',rr+.3,'orange',44)
    with al(ez(f)): line([(90,912),(1830,912)],TX['yellow'],6)
    label(960,896,'same total size',f+.2,'yellow',40,w=300) if False else None
    z=cue(2,"What's"); pulse([(1100,912),(1500,912),(800,912),(1300,912)],z-.5,z+1.2,TX['yellow'],16)
    label(960,215,'same total size',f+.2,'yellow',44)
    run([(1090,900),(1770,900)],rr+1.2,1,2.4,.5,TX['orange']); note('A sketch. In the paper, most numbers rest in both parts for each word.',948)
U=[(0,1.7248),(5,1.713),(10,1.7125),(15,1.7095),(20,1.7109),(25,1.7126),(30,1.7122),(40,1.7136),(50,1.7196),(60,1.7247)]
def s09(b):
    F=chart(330,770,1640,250,'share of the space for the memory','prediction error',.1,[('0%',.04),('20%',.04+.92/3),('60%',.96)],[('1.725',.9),('1.710',.15)])
    p=lambda v:F(.04+v[0]/60*.92,.9-(1.725-v[1])*50); Q=[p(v) for v in U]
    o,s,w,z=cue(0,'only experts'),cue(1,'With some'),cue(1,'The best mix'),cue(2,'With much')
    with al(ez(o)): dot(*Q[0],16,P['purple'][1]); text(Q[0][0]+34,Q[0][1]+6,'only experts',46,TX['purple'],1)
    lo=cue(0,'A lower'); arrow((1720,330),(1720,640),lo); label(1720,300,'worse',lo,'gray',42); label(1720,700,'better',lo+.6,'green',42)
    for i in range(1,10):
        t=s+.2+(i-1)*.3 if i<=5 else z+(i-6)*.4
        line([Q[i-1],Q[i]],mix(P['gray'][1],P['orange'][1],.4),4,ez(t,.3))
        with al(ez(t+.1,.3)): dot(*Q[i],13,P['orange'][1])
    x0,x1=p((18,0))[0],p((27,0))[0]
    with al(ez(w+.4)): box(x0,304,x1-x0,462,None,TX['yellow'],6,14)
    label((x0+x1)/2,288,'best mix',w+.6,'yellow',44,w=190); label(Q[9][0]-54,312,'too much memory',z+.8,'orange',44,'r'); 
    run(Q[:6],w+1.4,1,2.6); c=cue(2,"can't"); look(Q[9][0]-34,Q[9][1]-34,68,68,c); v=b[3]; run(Q[:6],v,1,2.0)
    note('Read off Figure 3, about 10 billion weights. The paper names 20 to 25% as best, although the point at 15% is a little lower.',930)
def s10(b):
    y=230; o,m=cue(1,'One has'),cue(1,'In the other'); r=ez(m+.8,1)
    A=[0,cue(0,'the same size')]
    up=1-ez(b[2]-.2,.6); g=110+70*up
    for k in range(2):
        yy=230+190*up+k*g; t=[.1,.5][k]
        with al(ez(t)): box(560,yy,1100,84,P['gray'][0],P['gray'][1],3,10)
        with al(ez([o,m][k])): box(560,yy,1100-(236*r if k else 0),84,P['purple'][0],P['purple'][1],3,10); text(600,yy+56,['72 experts','55 experts'][k],42,TX['purple'],1)
        if k:
            with al(r): box(560+1100-226,yy,226,84,P['orange'][0],P['orange'][1],3,10); text(1660-113,yy+56,'memory',42,TX['orange'],1,an='c')
        label(530,yy+56,['without memory','with memory'][k],[.3,.7][k],['gray','orange'][k],44,'r')
    s=A[1]; label(1690,320+225*up,'same size',s,'yellow',34,'l',160); w=cue(0,'equal work'); run([(560,555),(1660,555)],w,1,2.0)
    D=[('knowledge',57.4,60.4,cue(2,'every test')),('reasoning',50.9,55.9,cue(2,'reasoning')),('code',37.8,40.8,cue(2,'code')),('math',28.3,30.7,cue(2,'math.'))]
    e=cue(2,'every test'); label(90,520,'score',b[2],'gray',42,'l'); run([(290,855),(1780,855)],b[2]+.7,2,2.0,.3)
    for i,(n,a,z,t) in enumerate(D):
        x=300+i*400
        with al(ez(b[2]+.2+i*.15)): text(x+135,895,n,42,INK,1,an='c'); line([(x-10,840),(x+280,840)],LINE,4)
        for j,(v,c) in enumerate(((a,'gray'),(z,'orange'))):
            q=(t if i else t)+j*.25
            with al(ez(q)): h=v*4.6*ez(q,.7); box(x+j*140,840-h,124,h,P[c][1],None,0,8); text(x+62+j*140,840-v*4.6-16,f'{v:.1f}',42,TX[c],1,an='c')
    z=b[3]; run([(1500,480),(1660,480)],z,1,2) if False else look(1424,332,246,100,z+.4)
    note('Tests: MMLU, BBH, HumanEval, MATH. Both models have about 27 billion weights.',938)
V=[(.02,1.7882),(.25,1.776),(.42,1.7678),(.52,1.7653),(.59,1.7602),(.69,1.7528),(.82,1.7481),(.94,1.7431)]
def s11(b):
    F=chart(250,770,900,290,'size of the memory','prediction error',.1,[('small',.05),('large',.93)],[('1.79',.92),('1.77',.56),('1.75',.2)])
    Q=[F(x,.92-(1.79-v)*18) for x,v in V]; g=cue(0,'the book grows'); q=lin(g,4.4)
    for i in range(8):
        t=g+i*.55
        if i: line([Q[i-1],Q[i]],P['orange'][1],5,ez(t-.3,.4))
        with al(ez(t,.3)): dot(*Q[i],13,P['orange'][1])
    label(900,420,'better and better',cue(0,'better and'),'green',44,'r')
    k=b[1]
    with al(ez(b[0]+1)*(1-ez(k,.3))): text(1400,290,'the book',46,TX['orange'],1,an='c')
    if G_()<k+.3:
        n=2+int(q*13)
        with al(1-ez(k,.3)):
            for i in range(n): box(1100,760-i*32,600,26,P['orange'][0],P['orange'][1],2,5)
    a,m,no=cue(1,'about three'),cue(1,"It's better on"),cue(1,'but not on'); 
    if G_()>k:
        label(1050,280,'memory',k+.3,'orange',46,'l')
        with al(ez(k+.4)): box(1050,310,190,56,P['orange'][1],None,0,6)
        with al(ez(a)): box(1050,382,190+426*ez(a,1),56,TX['orange'],None,0,6)
        label(1700,424,'× 3',a+.5,'orange',52,'l')
        for i,(n_,x,y_,t,c) in enumerate((('reasoning',55.9,57.5,m,'green'),('word problems',60.6,62.6,m+.7,'green'),('code',40.8,38.4,no,'red'))):
            yy=520+i*110; label(1050,yy+48,n_,t,INK,42,'l',400); label(1560,yy+48,f'{x} → {y_}',t+.2,c,46,w=260)
            s=t+.4
            if c=='green': line([(1745,yy+34),(1762,yy+52),(1791,yy+12)],TX[c],9,ez(s,.3))
            else: line([(1745,yy+14),(1787,yy+52)],TX[c],9,ez(s,.2)); line([(1787,yy+14),(1745,yy+52)],TX[c],9,ez(s+.1,.2))
    z=b[2]; run([(1050,828),(1790,828)],z,1,1.8)
    t=cue(1,'more training'); label(1420,890,'needed more training?',t,'yellow',44)
    note('Left: read off Figure 3. Right: 5.7 against 18.5 billion numbers. Tests: BBH, GSM8K, HumanEval.' if G_()>k else 'Read off Figure 3, for a model with 3 billion weights.',945)
def arc(x0,x1,y,h,t,c,lw=6,d=.9):
    P_=[(lerp(x0,x1,i/30),y-h*math.sin(math.pi*i/30)) for i in range(31)]; line(P_,c,lw,ez(t,d))
def s12(b):
    n=24; X=lambda i:110+i*73; y=600
    f,a=cue(0,'facts'),cue(0,'Attention'); nb,nm,m,l=cue(1,'close'),cue(1,'the words of a name'),cue(1,'The memory'),cue(1,'So more')
    with upto(b[2]+.1):
        for i in range(n):
            with al(ez(.1+i*.03,.3)): box(X(i),y,60,70,P['gray'][0],P['gray'][1],3,8)
        for i,t in ((2,f),(13,f+.4)): 
            with al(ez(t)): box(X(i),y,60,70,P['green'][0],P['green'][1],6,8)
        label(X(2)+30,y+125,'a fact',f,'green',42); label(X(13)+30,y+125,'a fact',f+.4,'green',42)
        with al(ez(a-.2)): box(X(22),y,60,70,P['blue'][0],P['blue'][1],6,8)
        label(X(22)+30,y+125,'now',a-.2,'blue',42)
        arc(X(22)+30,X(13)+30,y-8,180,cue(0,'look back'),P['blue'][1],6+5*ez(l)); arc(X(22)+30,X(2)+30,y-8,330,cue(0,'look back')+.5,P['blue'][1],6+5*ez(l))
        for k in range(1,4):
            with al(1-.95*ez(m+.3)): arc(X(22-k+1)+30,X(22-k)+30,y-8,46,nb+k*.25,P['yellow'][1],6,.4)
        with al(ez(nm)): box(X(19)-8,y-8,60+3*73+16,86,None,TX['yellow'],5,12)
        with al(ez(m)): box(X(19)-8,y-8,60+3*73+16,86,None,TX['orange'],7,12)
        label(1290,830,'close neighbors:',nb,'yellow',44,'r'); label(1310,830,'the memory helps',m+.3,'orange',44,'l',520)
        label(110,830,'more attention for far facts',l+.2,'blue',44,'l',760)
        run([(X(22)+30,y-8)]+[(lerp(X(22)+30,X(2)+30,i/20),y-8-330*math.sin(math.pi*i/20)) for i in range(1,21)],l+.6,1,2.0)
    t=b[2]
    if G_()>t:
        for i in range(9): page(110+i*78,215,68,110,t+.2+i*.08,'gray',4,i)
        for i,k in enumerate((1,4,6,7)):
            with al(ez(t+1.0+i*.3)): dot(144+k*78,270,17,P['green'][1])
        label(460,390,'hidden facts',cue(2,'hidden'),'green',46); label(560,535,'facts found',cue(2,'finds'),INK,44,'l')
        for j,(n_,v,c,q) in enumerate((('without memory',84.2,'gray',cue(2,'The model with')),('with memory',97.0,'orange',cue(2,'finds')))):
            yy=560+j*140; label(530,yy+66,n_,q,c,46,'r')
            with al(ez(q+.1)): box(560,yy,v*10.8*ez(q+.1,.8),96,P[c][1],None,0,8); text(560+v*10.8+20,yy+66,f'{v:.0f}%',54,TX[c],1)
        z=cue(3,'Why'); w=b[3]; run([(560,680),(1610,680)],w+.6,1,2.4)
        note('RULER test, several questions to one text of about 32,000 tokens. Two other test groups show little difference.')
    else: note('A sketch.')
def dual(t1,t2,n=14,h=30,g=9,y=850,x1=200,x2=1190,w=520):
    a=rowstack(x1,y,w,n,t1,h,g,every=.03,c='gray'); b_=rowstack(x2,y,w,n,t2,h,g,every=.03); return a,b_
def s13(b):
    wo,wi=cue(0,'Without'),cue(0,'With memory'); nm=cue(0,'the first layers'); pw=cue(0,'Princess')
    A,B=dual(.1,.4); label(460,255,'without memory',wo,'gray',48); label(1450,255,'with memory',wi,'orange',48)
    for i in range(6):
        with al(ez(nm+i*.2,.3)): box(200,A[i]-15,520,30,mix(P['yellow'][0],P['yellow'][1],.75),None,0,8)
    label(160,A[2]-10,'busy',nm+.4,'yellow',44,'r') if False else None
    with upto(b[1]+.2): label(745,A[3]+6,'busy with',nm+.5,'yellow',42,'l'); label(745,A[2]+20,'the name',nm+.7,'yellow',42,'l')
    with al(ez(pw,.3)): box(1190,B[1]-15,520,30,P['orange'][1],None,0,8)
    path([(1000,B[1]),(1184,B[1])],pw-.2,P['orange'][1],8); cells(1000,B[1]+22,2,pw-.1,s=26,n=5)
    f,tw_=cue(1,'Layer five'),cue(1,'layer twelve')
    look(1182,B[4]-23,536,46,f); label(1735,B[4]+14,'5',f,'yellow',50,'l')
    look(192,A[11]-23,536,46,tw_); label(180,A[11]+14,'12',tw_,'yellow',50,'r')
    path([(1176,B[4]),(960,B[4]),(960,A[11]),(738,A[11])],tw_-.5,TX['yellow'],7); label(980,(A[11]+B[4])/2,'similar',tw_+.5,'yellow',44,'l',190)
    z=cue(2,'extra layers')
    for i in range(3):
        with al(ez(z+i*.2)*.9): box(1190,B[13]-15-0+0,0,0) 
    run([(1450,B[4]),(1450,B[13])],z-.6,1,2.0); d=cue(2,"It also matters"); run([(1150,B[2]),(1150,B[10])],d,1,2.2,.5,TX['orange'])
    note('A sketch with 14 of the 30 layers. The comparison looks at the last word of names.',930)
LV=[1.773,1.7705,1.7748,1.7761,1.7786,1.7774,1.7793,1.7802,1.7808,1.781,1.7824,1.7821]
def s14(b):
    F=chart(330,760,1700,260,'layer where the note goes in','prediction error',.1,[('',0)],[('1.780',.8),('1.775',.5),('1.770',.2)])
    Q=[F(.04+i*.084,.2+(v-1.77)*60) for i,v in enumerate(LV)]; t=cue(0,'every layer')
    for i in range(12):
        if i: line([Q[i-1],Q[i]],P['orange'][1],5,ez(t+i*.2-.1,.2))
        with al(ez(t+i*.2,.2)): dot(*Q[i],13,P['orange'][1]); text(Q[i][0],802,str(i+1),30,INK,1,an='c')
    l=cue(0,'Layer two'); look(Q[1][0]-32,Q[1][1]-32,64,64,l,'green'); label(Q[1][0]+50,Q[1][1]+22,'best',l+.2,'green',48,'l')
    a,u=cue(1,'At layer one'),cue(1,'Further'); label(Q[0][0]-20,430,'too early',a,'yellow',44,'l'); arrow((Q[0][0]+4,450),(Q[0][0]+2,Q[0][1]-28),a+.2,TX['yellow']); label(1330,300,'too late',u,'yellow',44); run([(Q[4][0],Q[4][1]),(Q[11][0],Q[11][1])],u+.4,1,2.4)
    w=b[2]; y=F(0,.2-.002*60)[1]
    line([(330,y),(1700,y)],TX['green'],6,ez(w,.9),False,[16,12]); label(1680,y-18,'two places: layers 2 and 6',w+.6,'green',44,'r'); z=cue(2,'But what'); run([(330,y),(1700,y)],z-.2,1,2.4)
    note('A model with 12 layers. Read off Figure 5. Without memory, the error is 1.808, far above this chart.',930)
def s15(b):
    o=cue(0,'switch it off')
    q=ez(o+.3,.5); label(330,250,'memory',.1,'orange',48)
    with al(1-.72*q): book(150,300,360,6,.15,50,8,{},names=['by the way','the Great','…','of Wales','…','…'],s=20,n=6)
    line([(150,650),(510,290)],P['red'][1],12,ez(o+.2,.4)); label(330,720,'off',o+.5,'red',56)
    label(330,800,'the layers stay',o+1.1,'blue',44)
    D=[('trivia questions',29,'red',cue(1,'questions')),('more fact questions',44,'red',cue(1,'less than half')),('reading test 1',93,'green',cue(2,'reading')),('reading test 2',81,'green',cue(2,'most of'))]
    label(1100,250,'score that is left',b[1]-.6,INK,44,'l')
    for i,(n,v,c,t) in enumerate(D):
        y=290+i*145+(20 if i>1 else 0)
        with al(ez(t)): text(660,y+34,n,38,INK,1); box(660,y+50,1000,60,P['gray'][0],None,0,8); box(660,y+50,1000*lerp(1,v/100,ez(t+.3,1)),60,P[c][1],None,0,8); text(1680,y+96,f'{v}%',50,TX[c],1)
    m,r=cue(3,'many facts'),cue(3,'reading happens'); look(645,286,1180,285,m,'orange'); look(645,596,1180,285,r,'blue'); 
    z=cue(3,"Now back"); run([(660,585),(1820,585)],z,1,1.6)
    note('Tests: TriviaQA, PopQA, C3, DROP. Most other tests lie between. One math test keeps only 36%, but the authors call mixed tests noisy.',938)
T1=[('This',1),('study',.95),('analyzes',.22),('the',.38),('media',.3),('impact',.85),('of',.22),('Diana',.12),(',',1),('Princess',1),('of',1),('Wales',.95),('.',.06)]
T2=[('Only',.95),('Alexander',.17),('the',1),('Great',.85),('could',.17),('tame',.12),('…',0)]
T3=[('…',0),('a',.05),('fan',.05),('of',.75),('the',.1),('Milky',.06),('Way',.83),('.',.06)]
def heat(y,W_,t,every,sz=40,h=96):
    ws=[tw(s,sz,1)+34 for s,_ in W_]; k=1740/ (sum(ws)+8*(len(ws)-1)); k=min(1,k); X=90; R=[]
    for i,((s,v),w) in enumerate(zip(W_,ws)):
        w*=k
        with al(ez(t+i*every,.3)): box(X,y,w,h,mix('#1D2129','#D8362C',v),P['red'][1] if v>.6 else P['gray'][1],2,10); text(X+w/2,y+h/2+14,s,sz*min(1,k*1.0) if k<1 else sz,INK,1,an='c')
        R.append((X,X+w)); X+=w+8*k
    return R
def s16(b):
    R=heat(270,T1,.1,.24); k=cue(0,'Strong'); label(90,440,'gate closed',k,'gray',42,'l')
    for i in range(20):
        with al(ez(k+.2+i*.05,.2)): box(350+i*30,408,31,40,mix('#1D2129','#D8362C',i/19),None,0,2)
    label(980,440,'wide open',k+1.0,'red',42,'l')
    p,a,m=cue(1,'At Princess'),cue(1,'Alexander'),cue(1,'the Milky'); look(R[9][0]-6,260,R[11][1]-R[9][0]+12,116,p)
    A=heat(520,T2,a-.7,.18); B=heat(710,T3,a+.8,.18); look(A[1][0]-6,510,A[3][1]-A[1][0]+12,116,a); look(B[4][0]-6,700,B[6][1]-B[4][0]+12,116,m+.4)
    run([(B[4][0],840),(B[6][1],840)],m+1.4,1,2.0); o=cue(2,'some other'); [look(x0-6,yy-10,x1-x0+12,116,o+i*.3,'blue') for i,(x0,x1,yy) in enumerate(((R[0][0],R[1][1],270),(A[0][0],A[0][1],520),(B[3][0],B[3][1],710)))]
    z=cue(2,"You can also"); run([(90,880),(1700,880)],z-.8,1,1.9)
    note('Shades read off Figure 7. The sentences are from the paper; two are shortened.',938)
def s17(b):
    A,B=dual(.1,.3); label(460,255,'without memory',.2,'gray',48); label(1450,255,'with memory',b[1]-.2,'orange',48)
    n=cue(0,'layer by')
    for i in range(6):
        with al(ez(cue(0,'works out')+i*.35,.3)): box(200,A[i]-15,520,30,mix(P['yellow'][0],P['yellow'][1],.75),None,0,8)
    label(745,A[2]+4,'the name',cue(0,'the name'),'yellow',42,'l',230)
    l,g,f=cue(1,'it looks up'),cue(1,'the gate'),cue(1,'So the layers')
    cells(870,B[1]-16,2,l,s=30,n=4); path([(1020,B[1]),(1184,B[1])],l+.3,P['orange'][1],8)
    with al(ez(l+.8,.3)): box(1190,B[1]-15,520,30,P['orange'][1],None,0,8)
    if G_()>g-.1: door(1070,B[1]-36,40,72,ez(g+.3,.8),g)
    for i in range(2,14):
        with al(ez(f+(i-2)*.12,.3)): box(1190,B[i]-15,520,30,mix(P['blue'][0],P['blue'][1],.7),None,0,8)
    label(1165,B[8]+14,'more room',f+.4,'blue',46,'r'); label(1165,B[7]+24,'for the rest',f+.8,'blue',42,'r')
    s,o=cue(2,'some things'),cue(2,'others'); w=cue(2,'This model')
    look(1180,B[13]-25,540,B[2]-B[13]+50,s,'blue'); look(1180,B[1]-25,540,50,o,'orange'); label(1735,B[7]+14,'think',s,'blue',42,'l',120); label(1732,B[1]+13,'look up',o,'orange',34,'l',116)
    pulse([(1450,B[0]),(1450,B[13])],w-.2,w+2.4,INK,16)
    note('A sketch with 14 of the 30 layers.',938)
    label(960,905,'arxiv.org/abs/2601.07372',w+.6,TEAL,40)
