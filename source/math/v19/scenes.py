import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one picture all the way through: a ruler, and three boards that become three weights. orange = exact board or weight, purple = rounded, yellow = ruler and step, red = error
META={'s00':(-1,'','Title'),'s01':(0,'The idea','A ruler with few marks'),'s02':(0,'Bits','What it saves'),'s03':(1,'The rule','Mark times step'),'s04':(1,'One large weight','The marks move apart'),'s05':(2,'Groups','Each group gets its own ruler'),'s06':(2,'The error','Small errors add up'),'s07':(2,'The error','Pass the error on'),'s08':(3,'Section 4','GPTQ, column by column'),'s09':(4,'In short','What to remember')}
FIG={'s08':'Drawn from Figure 2'}
CH=['The idea','The rule','A closer look','In the paper','In short']
CM=(36,26,47); RC=(40,30,50); WT=('0.36','0.26','0.47'); RW=('0.4','0.3','0.5'); WO=-9
def s00(b):
    T(b,['Quantization:','fewer bits for each number'],19,'Making it big','2210.17323','cs336.stanford.edu')
    box(1200,560,600,100,P['yellow'][0],P['yellow'][1],4,8)
    for i in range(7): line([(1230+i*90,562),(1230+i*90,604)],TX['yellow'],5)
    box(1230,440,324,80,P['w'][0],P['w'][1],4,6); line([(1554,425),(1590,425)],MUT,4,1,True); line([(1590,440),(1590,556)],TX['p'],6,1,False,[12,10])
def s01(b):
    one=G_()<b[1]-.05; x0,u=330,235; X=lambda c:x0+c/10*u; r=cue(0,'But your ruler'); n=cue(0,'So you round'); t3=cue(0,'three boards'); w=cue(1,"They're called"); m=cue(1,'Quantization moves')
    tr=r if one else WO
    with al(1 if one else 1-ez(w,.4)): person(165,400,48,.1,'in')
    with al(ez(tr)): box(x0-40,640,6*u+80,120,P['yellow'][0],P['yellow'][1],4,8)
    for i in range(7):
        line([(X(i*10),643),(X(i*10),690)],TX['yellow'],6,ez(tr+.2+i*.08))
        if i%2==0: label(X(i*10),740,str(i*10) if one or G_()<w else f'{i/10:.1f}' if i else '0',tr+.3+i*.15 if one else WO if G_()<w or i==0 else w+i*.1,INK,40)
    if one: None
    for i in range(3):
        y=235+i*130; t=.4+i*.6 if one else WO; q=ez(n+.3+i*.6,.6) if one else 1; L=X(lerp(CM[i],RC[i],q))-x0
        if not one: q2=ez(m+.3+i*.6,.6); q0=ez(b[1]+.1,.5); L=X(lerp(lerp(RC[i],CM[i],q0),RC[i],q2)); L-=x0
        k='p' if (one and q>.5) or (not one and q2>.5) else 'w'
        with al(ez(t)):
            box(x0,y,L,100,P[k][0],P[k][1],4,6)
            if True: line([(X(CM[i]),y+4),(X(CM[i]),y+96)],TX['w'],4,1,False,[10,9])
        nm=(f'{CM[i]} cm' if k=='w' else f'{RC[i]} cm') if one or G_()<w else (WT[i] if k=='w' else RW[i])
        label(x0+150,y+66,nm,t if one or G_()<w else w+i*.25,INK,48,w=260)
        z=n+.3+i*.6 if one else m+.3+i*.6
        with al(ez(z)): line([(X(RC[i]),y+104),(X(RC[i]),636)],TX['p'],3,1,False,[8,10])
    if one:
        le=cue(0,"That's less")
        for i in range(3):
            for v in (0,1): pulse([(X(CM[i]),285+i*130),(X(RC[i]),285+i*130)],le+i*.5+v*1.8,le+1.1+i*.5+v*1.8,TX['err'],16)
    else: label(165,430,'weights',w,'w',44,w=230)
    if not one:
        wh=cue(1,'What does')
        for i in range(3): pulse([(x0,285+i*130),(X(RC[i]),285+i*130)],wh+i*.7-.4,wh+1.9+i*.7,TX['yellow'],15)
    if not one: label(X(30),885,'every weight moves to the nearest mark',m+.4,'p',46)
BITS='0011010111000011'
def bits(x,y,s,c,t,w=70,every=.06):
    for i,v in enumerate(s): 
        with al(ez(t+i*every,.3)): box(x+i*(w+8),y,w,84,P[c][0],P[c][1],3,8); text(x+i*(w+8)+w/2,y+58,v,44,INK,1,an='c')
def s02(b):
    n,s,l=cue(0,'a row of bits'),cue(0,'sixteen'),cue(0,'with billions'); m,f,q,g=cue(1,'you only store'),cue(1,'four bits'),cue(1,'So the weights'),cue(1,'But how')
    label(90,250,'one weight',.1,'w',44,'l'); bx(90,280,240,110,'0.36','w',58,None,.1); arrow((345,335),(415,335),n-.2,MUT,5); 
    bits(440,293,BITS,'w',n,every=max(.05,(s+.6-n)/16)); label(440,250,'16 bits',s,'w',44,'l')
    with al(1-ez(l-.5,.4)):
        x0,u=440,190; y=700; box(x0,540,3.6*u,100,P['w'][0],P['w'][1],4,6); text(x0+90,606,'0.36',48,INK,1,an='c'); box(x0-40,y,6*u+80,120,P['yellow'][0],P['yellow'][1],4,8)
        for i in range(7): line([(x0+i*u,y+3),(x0+i*u,y+50)],TX['yellow'],6); (text(x0+i*u,y+100,f'{i/10:.1f}' if i else '0',40,INK,1,an='c') if i%2==0 else None)
        line([(x0+3.6*u,644),(x0+3.6*u,y)],TX['w'],4,1,False,[9,9])
    al_=cue(0,'it takes a lot'); pulse([(440,692),(1680,692)],al_+.6,al_+2.8,TX['yellow'],16); pulse([(440,692),(1680,692)],al_+2.4,al_+4.4,TX['yellow'],16)
    label(90,700,'all weights',l-.3,'w',44,'l')
    with al(ez(l)): box(440,650,1240,84,LINE,None,0,8)
    box(440,650,1240*ez(l,1.4),84,P['w'][1],None,0,8)
    if G_()>b[1]-.05:
        label(90,444,'its mark',m,'p',44,'l'); bx(90,470,240,110,'4','p',58,None,m+.2); arrow((345,525),(415,525),f-.2,MUT,5); bits(440,483,'0100','p',f+.1,every=.2); label(790,540,'4 bits',f+.5,'p',44,'l')
        with al(ez(q+.2)): box(440,770,1240,84,None,LINE,3,8); box(440,770,1240*lerp(1,.25,ez(q+.5,1.3)),84,P['p'][1],None,0,8)
        label(790,828,'a quarter of the memory',cue(1,'a quarter'),'p',46,'l')
        with al(ez(g)): box(80,460,260,130,None,INK,5,14,[14,11])
        for v in (0,1.6,3.2): pulse([(210,465),(210,396)],g+.4+v,g+1.6+v,TX['yellow'],16)
D=1660/15; X0=130
def mx(i): return X0+(i+8)*D
def ruler(y,t,lab,c='yellow',tl=None):
    "the ruler with all its 16 marks. lab: a function that names mark i"
    with al(ez(t)): box(80,y,1760,120,P[c][0],P[c][1],4,8)
    for k,i in enumerate(range(-8,8)):
        line([(mx(i),y+3),(mx(i),y+46)],TX[c],6,ez(t+k*.03)); label(mx(i)+(16 if i==-8 else -10 if i==7 else 0),y+98,lab(i),(tl if tl is not None else t)+k*.03,INK,38,w=100) if i in NAMED else None
NAMED=(-8,0,7)
mn=lambda s:s.replace('-','−')
fine=lambda i:mn(f'{i/10:.1f}') if i else '0'
coarse=lambda i:mn(str(i))
def pin(x,y,s,c,t,h=70,up=0,sz=44):
    "a weight above the ruler: its name and an arrow down to the ruler"
    label(x,y-h-26-up,s,t,c,sz,w=200); arrow((x,y-h-12-up),(x,y-8),t,TX[c],7)
def s03(b):
    k,s,g=cue(0,'the number of the mark'),cue(0,'multiply'),cue(0,'That gives'); d=cue(0,'The step is'); e,c,z=cue(1,'The gap'),cue(1,'The closer'),cue(1,'So what')
    Y=470; q=ez(c+.2,.9)*(1-ez(z,.8))
    if q<.02 : ruler(Y,.1,coarse)
    else:
        with al(1): box(80,Y,1760,120,P['yellow'][0],P['yellow'][1],4,8)
        for i in range(-8,8):
            line([(mx(i),Y+3),(mx(i),Y+46)],TX['yellow'],6)
            if i<7:
                with al(q): line([(mx(i+.5),Y+3),(mx(i+.5),Y+34)],TX['yellow'],4)
            if i in NAMED: label(mx(i)+(16 if i==-8 else -10 if i==7 else 0),Y+98,coarse(i),WO,INK,38,w=100)
    pin(mx(3.6),Y,'0.36','w',.5,up=70)
    label(mx(4),Y+98,'4',k,'p',44)
    with al(ez(k)): box(mx(4)-42,Y+56,84,56,None,TX['p'],5,10)
    label(mx(4)+20,Y-40,'0.4',g+.2,'p',44,'l') 
    arrow((mx(4),Y-60),(mx(4),Y-8),g+.2,TX['p'],7)
    with al(ez(d)): line([(mx(0),Y-20),(mx(1),Y-20)],TX['yellow'],6); line([(mx(0),Y-32),(mx(0),Y-8)],TX['yellow'],6); line([(mx(1),Y-32),(mx(1),Y-8)],TX['yellow'],6)
    label(mx(.5),Y-45,'step',d,'yellow',42)
    row(680,[('4','p','mark',k+.3),('×',s),('0.1','yellow','step',s+.2),('=',g),('0.4','p','used now',g+.2)],150,300,90,74)
    if G_()>b[1]-.05:
        with al(ez(e)): box(mx(3.6) if q<.5 else mx(3.5),Y-7,mx(4)-mx(3.6) if q<.5 else mx(3.6)-mx(3.5),14,TX['err'],None,0,2)
        label(1330,Y-125,'rounding error: 0.04' if q<.5 else 'smaller gap',e,'err',44,'r',640)
        for v in (0,1): pulse([(mx(3.6),Y),(mx(4),Y)],e+.6+v*1.1,e+1.6+v*1.1,TX['err'],15)
SM=(.36,.26,.47); UP={.36:75,.26:0,.47:0}
def s04(b):
    Y=560; l,r,a=.3,cue(0,'The ruler has'),cue(0,'So the marks'); n,d,h=cue(1,'Now the small'),cue(1,'Their diff'),cue(1,'How can'); q=ez(r+.4,max(1.5,a+1.2-r)); st=lerp(.1,1,q); P_=lambda v:mx(v/st)
    ruler(Y,WO,fine if q<.5 else coarse,tl=WO); f=1-min(1,4*q*(1-q)*1.0)
    label(90,760,'step 0.1' if q<.5 else 'step 1',WO,'yellow',50,'l')
    for v,s in zip(SM,WT):
        x=P_(v); k=1-ez(r+.6,.6)
        with al(k): label(x,Y-96-UP[v],s,WO,'w',44,w=200)
        drop=ez(n+.4,.6); x=lerp(x,mx(0),drop); arrow((x,Y-80-(UP[v]*(1-q))),(x,Y-8),WO,TX['w' if drop<.5 else 'p'],7)
    if q>.5: label(mx(0)+0,Y-110,'0.26   0.36   0.47',r+2,'w',44,w=600)
    x7=min(mx(7),P_(7)); far=x7>=mx(7)-1 and q<.98
    label(1790 if far else x7,Y-190,'7',l+.2,'err',64) if not far else label(1800,Y-190,'7',l+.2,'err',64)
    if far and q<.05: arrow((1700,Y-150),(1830,Y-150),l+.4,TX['err'],8); label(1745,Y-190,'far away',l+.5,'err',42,'r')
    elif q>.95: arrow((mx(7),Y-165),(mx(7),Y-8),r+1.5,TX['err'],8)
    with al(ez(n+.8)): box(mx(0)-40,Y+56,80,56,None,TX['p'],5,10)
    label(960,790,'all three become 0',n+1,'err',50); label(960,870,'no difference left',d,'err',46)
    pulse([(mx(-2),Y),(mx(2),Y)],h,h+1.6,TX['yellow'],15)
def s05(b):
    g,o,l,t=.1,cue(0,'and give'),cue(0,'The large'),cue(0,'The others'); s,m,e,z=cue(1,'Each group has'),cue(1,'so this costs'),cue(1,'a small error'),cue(1,"And even")
    for k,(y,c,n) in enumerate(((205,'out','group 1'),(570,'err','group 2'))):
        with al(ez(g+k*.4)): box(60,y,1800,345,None,P[c][1],4,18)
        label(95,y+58,n,g+k*.4+.1,c,44,'l')
    q=ez(t,1.2); st=lerp(1,.1,q)
    ruler(405,o,coarse if q<.5 else fine,tl=o); ruler(770,o+.4,coarse,tl=o+.4)
    for v,w in zip(SM,WT):
        x=mx(v/st); label(x,300 if v!=.36 else 255,w,t+.6,'w',42,w=200); arrow((x,312-(44*q if v==.36 else 0)),(x,397),g+.6,TX['w'],7)
    if G_()<t+.3 and G_()>g+.6: label(mx(0),290,'0.26   0.36   0.47',g+.6,'w',42)
    label(mx(7),670,'7',g+1,'err',56); arrow((mx(7),685),(mx(7),762),g+1,TX['err'],8)
    pulse([(mx(-8),770),(mx(7),770)],l,l+1.8,TX['err'],16)
    for k,(y,v) in enumerate(((263,'step 0.1'),(628,'step 1'))): 
        with al(ez(s+k*.4)): box(330,y-44,230,60,P['yellow'][0],P['yellow'][1],3,10); text(445,y,v,40,INK,1,an='c')
    label(600,628,'a little extra memory',m,'yellow',42,'l')
    for v,r in zip((3.6,2.6,4.7),(4,3,5)):
        with al(ez(e+.2)): box(mx(v),398,mx(r)-mx(v),14,TX['err'],None,0,2)
    label(1835,262,'small errors',e+.3,'err',42,'r',280)
    for v,r in zip((3.6,2.6,4.7),(4,3,5)): pulse([(mx(v),405),(mx(r),405)],z,z+1.5,TX['err'],14)
U=11.5; BX=330; WALL=BX+109*U
def boards(y,L,names,c,t,H=105):
    "three boards end to end"
    x=BX
    for i in range(3):
        with al(ez(t[i])): box(x,y,L[i]*U-4,H,P[c[i]][0],P[c[i]][1],4,6); text(x+L[i]*U/2,y+H/2+16,names[i],44,INK,1,an='c')
        x+=L[i]*U
    return x
def wall(t,y1=870): line([(WALL,242),(WALL,y1)],TX['yellow'],7,ez(t,.6),False,[16,12])
def s06(b):
    r,p,l,a,s,e,z=cue(0,'All three'),cue(0,'Now put'),cue(0,'Together'),cue(1,'A layer'),cue(1,'and takes'),cue(1,'So small'),cue(1,"But the error"); w=G_()>a+.2
    label(305,358,'exact',.1,'w',44,'r'); label(305,568,'rounded',r,'p',44,'r'); wall(l if G_()<b[1]-.1 else WO,612)
    label(WALL,225,'the wall' if not w else 'exact sum',l if not w else a+.2,'yellow',42)
    boards(290,CM,[f'{v} cm' for v in CM] if not w else WT,['w']*3,(.2,.4,.6))
    x=BX; k=ez(p+.2,.8)
    for i in range(3):
        gx=(1-k)*i*36
        with al(ez(r+i*.3)): box(x+gx,500,RC[i]*U-4,105,P['p'][0],P['p'][1],4,6); text(x+gx+RC[i]*U/2,569,f'{RC[i]} cm' if not w else RW[i],44,INK,1,an='c')
        x+=RC[i]*U
    with al(ez(l+.4)): box(WALL+4,500,x-WALL-8,105,None,TX['err'],8,6)
    label((x+WALL)/2,665,'too long' if not w else 'too much',l+.5 if not w else WO,'err',44,w=240)
    if G_()>b[1]-.1:
        bx(BX,740,WALL-BX,96,'a layer adds up: input × weight','out',46,None,cue(1,'It multiplies'))
        label((BX+WALL)/2,895,'here, every input is 1',s,'gray',40)
        pulse([(BX,552),(x,552)],e,e+2,TX['err'],16); pulse([(WALL,552),(x,552)],z,z+1.4,TX['err'],16)
def s07(b):
    f,pl,bf=cue(0,'The first board'),cue(0,'So plan'),cue(0,'before you'); lo,sh,la,to,z=cue(1,'Now that'),cue(1,"It's a little"),cue(1,'so the last'),cue(1,'Together'),cue(1,"It also works"); H=105
    label(305,338,'exact',WO,'w',44,'r'); label(305,508,'rounded',WO,'p',44,'r'); wall(WO,806); label(WALL,225,'the wall',WO,'yellow',42)
    boards(270,CM,[f'{v} cm' for v in CM],['w']*3,(WO,)*3); x=boards(440,RC,[f'{v} cm' for v in RC],['p']*3,(WO,)*3); 
    with al(1): box(WALL+4,440,x-WALL-8,H,None,TX['err'],8,6)
    Y=690; label(305,758,'passed on',.4,'out',44,'r',240)
    bx1=BX; e1=bx1+40*U
    with al(ez(f)): box(bx1,Y,40*U-4,H,P['p'][0],P['p'][1],4,6); text(bx1+20*U,Y+68,'40 cm',44,INK,1,an='c')
    with al(ez(f+.7)): box(bx1+36*U,Y,4*U-4,H,P['err'][1],None,0,4)
    label(bx1+31*U,Y+155,'4 too long',f+.8,'err',42,w=300)
    c2=lerp(lerp(26,22,ez(cue(0,'by the same'),.7)),20,ez(lo+.5,.6)); k2='p' if G_()>lo+.8 else 'w'; n2='20 cm' if k2=='p' else ('22 cm' if G_()>cue(0,'by the same')+.4 else '26 cm')
    with al(ez(pl)): box(e1,Y,c2*U-4,H,P[k2][0],P[k2][1],4,6); text(e1+c2*U/2,Y+68,n2,44,INK,1,an='c')
    path([(bx1+38*U,Y-8),(bx1+38*U,Y-50),(e1+13*U,Y-50),(e1+13*U,Y-8)],pl+.3,TX['err'],6)
    e2=e1+20*U; Q=[(bx1+38*U,Y-8),(bx1+38*U,Y-50),(e1+13*U,Y-50),(e1+13*U,Y-8)]
    for v in (0,1): pulse(Q,pl+1+v*.8,pl+2.4+v*.8,TX['err'],15)
    with al(ez(bf)*(1-ez(lo+.3,.3))): box(e1-7,Y-7,22*U+10,H+14,None,INK,5,10,[14,10])
    if G_()>b[1]-.05:
        label(e1+16*U,Y+155,'2 too short',sh,'err',42,w=300)
        c3=lerp(lerp(47,49,ez(la+.5,.6)),50,ez(la+1.5,.6)); k3='p' if G_()>la+1.8 else 'w'; n3='50 cm' if k3=='p' else ('49 cm' if G_()>la+.8 else '47 cm')
        with al(ez(la-.3)): box(e2,Y,c3*U-4,H,P[k3][0],P[k3][1],4,6); text(e2+c3*U/2,Y+68,n3,44,INK,1,an='c')
        path([(e1+17*U,Y-8),(e1+17*U,Y-50),(e2+20*U,Y-50),(e2+20*U,Y-8)],la,TX['err'],6)
        label(WALL+40,Y+155,'almost fits',to,'out',46,w=320)
        with al(ez(to)): box(BX-10,Y-10,110*U+16,H+20,None,TX['out'],6,12)
        pulse([(BX,Y+52),(e2+50*U,Y+52)],z,z+2.2,TX['yellow'],16)
def s08(b):
    import random
    NR,NC=6,10; x0,y0,cw,ch=560,275,92,84; m,tr,tb_,go=.1,cue(0,"and doesn't"),cue(0,"Here's one"),cue(0,'GPTQ goes'); ro,ex,ch_,nx=cue(1,'One column'),cue(1,'The weights to'),cue(1,'So they change'),cue(1,'Then the next'); q_,tx,fr=cue(2,'How much'),cue(2,'A few'),cue(2,'From the'); sh,bt,ls=cue(3,'Three or four')-.4,cue(3,'Three or four'),cue(3,'with little')
    g=G_(); R=random.Random(4); V=[[R.random() for _ in range(NC)] for _ in range(NR)]; Dl=[[[R.uniform(-.28,.28) for _ in range(NC)] for _ in range(NR)] for _ in range(NC)]
    base=3; T_=[WO]*base+[ro+.2]+[nx+.4+k*.0 for k in range(1)]
    done=[ez(t,.5) for t in T_]
    tr2=b[3]+.2; done+= [ez(tr2+k*.45,.4) for k in range(NC-len(done))]
    upd=[1]*base+[ez(ch_+.2,1),ez(nx+1.1,.8)]; upd+=[ez(tr2+.2+k*.45,.4) for k in range(NC-len(upd))]
    for j in range(NC):
        for i in range(NR):
            v=V[i][j]
            for k in range(min(j,NC)): v+=Dl[k][i][j]*upd[k]*(1 if k>=base else 0)
            v=max(0,min(1,v)); X=x0+j*cw; Y=y0+i*ch; d=done[j] if j>=base else ez(go+.3+j*.7,.5); vr=round(v*3)/3
            with al(ez(.4+j*.08)): 
                box(X+4,Y+4,cw-8,ch-8,mix(P['in'][0],P['in'][1],v),None,0,6)
                with al(d): box(X+4,Y+4,cw-8,ch-8,mix(P['p'][0],P['p'][1],vr),None,0,6)
    cur=None
    if g<b[1]: 
        for j in range(base): 
            with al(ez(go+.1+j*.7,.3)*(1-ez(go+.8+j*.7,.3))): box(x0+j*cw-2,y0-6,cw+4,NR*ch+12,None,TX['yellow'],7,10)
    else:
        for j,a,z in ((3,b[1],nx),(4,nx+.2,b[3])):
            with al(ez(a,.3)*(1-ez(z,.3))): box(x0+j*cw-2,y0-6,cw+4,NR*ch+12,None,TX['yellow'],7,10)
        with al(ez(ex)*(1-ez(ch_+1.6))): box(x0+4*cw,y0-6,6*cw+4,NR*ch+12,None,TX['in'],5,10,[14,10])
        for r_ in range(3): 
            for a in (ch_,nx+1): pulse([(x0+(4 if a==ch_ else 5)*cw,y0+(r_*2+1)*ch),(x0+NC*cw,y0+(r_*2+1)*ch)],a+r_*.15,a+1.6+r_*.15,TX['err'],14)
        label(x0+1.5*cw+0,y0+NR*ch+60,'rounded',ro+.6,'p',42); label(x0+7.4*cw,y0+NR*ch+60,'not rounded yet',ex,'in',42) if g<b[3] else None
        label(x0+7.4*cw,y0-28,'make up for the error',ch_+.3,'err',42,w=560) if g<b[3] else None
    label(x0+1.5*cw,y0-28,'a table of weights',tb_+.2,'w',42,w=420) if g<b[1]-.05 else None
    with al(ez(m)*(1-ez(tx-.3,.4))): box(130,400,290,230,P['gray'][0],P['gray'][1],4,16); text(275,505,'finished',44,INK,1,an='c'); text(275,560,'model',44,INK,1,an='c')
    label(275,690,'not trained again',tr,'yellow',42,w=380) if g<tx-.2 else None
    arrow((430,515),(545,515),.5,MUT,6)
    if g<tx-.2: label(275,365,'GPTQ',cue(0,'GPTQ'),'p',52)
    pulse([(430,515),(1480,515)],cue(0,'It takes'),cue(0,'It takes')+2,TX['yellow'],15)
    if g>tx-.3:
        for k in range(3): page(120+k*55,340+k*70,190,190,tx+k*.35,'gray',4,k+2)
        label(275,750,'example texts',tx+.3,INK,42,w=380)
        for k in range(5): pulse([(420,515),(x0+NC*cw,515)],fr+k*.5,fr+2+k*.5,TX['out'],14)
    if g>b[3]-.05:
        k=ez(sh,1.4); h=504*lerp(1,.25,k); 
        with al(ez(b[3]+.1)): box(1590,y0,200,504,None,LINE,3,10,[12,10]); box(1590,y0+504-h,200,h,P['p'][1] if k>.5 else P['w'][1],None,0,10)
        label(1690,y0+564,'3 or 4 bits' if g>bt-.1 else '16 bits',bt if g>bt-.1 else b[3]+.2,'p' if g>bt-.1 else 'w',44,w=300); label(1690,y0-28,'memory',b[3]+.1,INK,42,w=300)
        label(960,905,'little loss in accuracy',ls,'out',46)
    note('Simplified: the paper works in blocks of 128 columns.',y=940)
def s09(b): short([('round every weight to a mark on a ruler','p',.2),('small groups, each with its own ruler','yellow',cue(0,'Small groups')),('pass the error on to the next weights','err',cue(0,'And the error'))])
