import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
import random
# cooks and pizzas, then the same three ways with cards. blue = input and text, orange = weights and layers, green = result, red = gradient, yellow = look here and what the cards exchange
META={'s00':(-1,'','Title'),'s01':(0,'The idea','Too much for one'),'s02':(1,'First way: copy','Everyone does everything'),'s03':(1,'Second way: line up','Everyone does one step'),'s04':(1,'Third way: cut','Everyone does a part of one step'),'s05':(2,'The first cut','Between the columns'),'s06':(2,'The second cut','Between the rows'),'s07':(3,'Section 3','The two cuts in Megatron-LM'),'s08':(4,'In short','What to remember')}
FIG={'s07':'Drawn from Figure 3'}
CH=['The idea','The rule','A closer look','In the paper','In short']
DOUGH,CRUST,SAUCE='#E3BE85','#B98645','#C4402F'
X3=(360,960,1560)
def cook(cx,cy,r,t,c='gray'):
    person(cx,cy,r,t,c)
    with al(ez(t,.3)):
        for d in (-.55,0,.55): dot(cx+d*r,cy-r*2.05,r*.42,INK)
        box(cx-r*.8,cy-r*2,r*1.6,r*.62,INK,None,0,5)
def pizza(cx,cy,r,t,sauce=1e9,top=1e9,side=None,a=1):
    "dough at t, sauce and toppings later. side: only the left (l) or the right (r) half gets sauce and toppings"
    with al(ez(t,.4)*a):
        dot(cx,cy,r,CRUST); dot(cx,cy,r*.93,DOUGH)
        for s in (side or 'a'):
            q=(sauce,top) if not isinstance(sauce,dict) else (sauce[s],top[s])
            if not kit.G.probe:
                kit.ctx.save(); kit.ctx.new_path(); kit.ctx.rectangle(*((cx-r,cy-r,2*r,2*r) if s=='a' else (cx-r,cy-r,r,2*r) if s=='l' else (cx,cy-r,r,2*r))); kit.ctx.clip()
            with al(ez(q[0],.6)): dot(cx,cy,r*.8,SAUCE)
            with al(ez(q[1],.6)):
                for k,(u,v) in enumerate(((-.42,-.38),(.4,-.42),(-.5,.2),(.5,.16),(-.2,.5),(.24,.52),(-.13,-.03),(.13,-.12),(-.12,-.6),(.62,-.12))): dot(cx+u*r,cy+v*r,r*(.12 if k%2 else .15),('#F6E3A0','#5E9A4B')[k%2])
            if not kit.G.probe: kit.ctx.restore()
def card(x,y,w,h,name,t,c='gray'):
    "a graphics card: a chip with pins"
    with al(ez(t,.4)):
        n=max(4,int(w/70))
        for i in range(n):
            for Y in (y-13,y+h+1): box(x+w*(i+.5)/n-11,Y,22,12,P[c][1],None,0,3)
        box(x,y,w,h,NEU,P[c][1],4,14); text(x+w/2,y+50,name,40,INK,1,an='c')
def s00(b):
    T(b,['Splitting over cards:','many cards, one model'],20,'Making it big','1909.08053','cs336.stanford.edu')
    for i in range(3):
        x=1240+i*200
        for k in range(4):
            for Y in (437,634): box(x+16+k*36,Y,20,12,P['gray'][1],None,0,3)
        box(x,450,160,183,NEU,P['gray'][1],4,12)
        for k in range(3): box(x+20,472+k*50,120,38,P['w'][0],P['w'][1],3,6)
def s01(b):
    if G_()<b[1]-.05:
        d,s,p,o,m=cue(0,'dough'),cue(0,'sauce'),cue(0,'toppings'),cue(0,'But the orders'),cue(0,'So more')
        cook(700,790,62,.1); cook(960,790,62,m); cook(1220,790,62,m+.3)
        Q=(d,s,p)
        with al(ez(cue(0,'three steps')-.4)*(1-ez(d-.1,.3))): [box(215+i*400,285,230,230,None,LINE,4,115,[12,10]) for i in range(3)]
        page(1490,430,170,200,.9,'in',4,0)
        for i in range(3):
            x=330+i*400; pizza(x,400,115,Q[i],-9 if i>0 else 1e9,-9 if i>1 else 1e9); label(x,570,('dough','sauce','toppings')[i],Q[i],INK,44)
            if i: arrow((x-265,400),(x-135,400),Q[i]-.2,MUT,6)
        pile(1490,430,170,200,8,o,.22,'in'); label(1625,690,'orders',o+.2,'in',44)
        pulse([(700,640),(1220,640)],m+.8,m+2.1,TX['yellow'],15)
    else:
        l,t,f,z=cue(1,'The card holds'),cue(1,'Text passes'),cue(2,'far too much'),cue(2,'So how can')
        card(710,250,500,560,'card',b[1]-.1)
        h=cue(1,'It runs on')
        with al(1-ez(l-.1,.4)):
            for k in range(30): bright=ez(h+(k*7%30)*.09,.3); (box(775+(k%6)*63,335+(k//6)*92,54,80,mix(P['gray'][0],P['gray'][1],.25+.75*random.Random(k).random()),None,0,8) if bright>.4 else None)
        for i in range(3): bx(770,330+i*155,380,120,f'layer {i+1}','w',50,None,l+.8+i*.3)
        label(1250,570,'the model',l,'w',46,'l')
        n=1 if G_()<f-.3 else 9
        if n==1: page(230,410,190,230,t-.4,'in',5,2)
        else:
            page(230,410,190,230,-9,'in',5,2)
            for i in range(1,9): page(230+(i%3)*22+(i//3)*30,410-i*17,190,230,f+i*.15,'in',5,i+2)
        label(330,700,'text',t-.2,'in',46); arrow((560,390),(745,390),t,TX['in'],8)
        pulse([(560,390),(960,390),(960,850)],t+.4,t+3.2,TX['in'],18); arrow((960,830),(960,905),t+2.4,TX['in'],8)
        for i in (0,1): card(1510,250+i*320,300,240,'card ?',z+i*.3,'yellow')
GRAD=((58,-20,30),(18,-50,60),(44,10,0)); AVG=(40,-20,30)
def minimodel(i,t,lay=(0,1,2),y=300,h=300,tl=None):
    x=X3[i]-190; g=(h-82)/3; card(x,y,380,h,f'card {i+1}',t)
    with al(ez(t+.15)):
        for k in lay: box(x+40,y+66+k*g,300,g-14,P['w'][0],P['w'][1],3,12)
def s02(b):
    if G_()<b[1]-.05:
        w=cue(0,'makes whole'); d=cue(0,'each for')
        for i in range(3): cook(X3[i],470,70,.05+i*.1); pizza(X3[i],730,100,w+i*.3,w+.3+i*.3,w+.6+i*.3); label(X3[i],905,f'table {i+1}',d+i*.3,'in',44)
        label(960,238,'copy',cue(0,'to copy'),'yellow',58)
    else:
        c,r,n=b[1]-.1,cue(1,'but reads'),cue(1,'This is called'); g=cue(2,'the weights'); gg=cue(2,"That's the gradient"); s=cue(3,'So the cards'); v=cue(3,'and all of them'); a=cue(3,'This exchange'); f=cue(4,'the whole model'); z=cue(4,"What if it's")
        for i in range(3):
            bx(X3[i]-120,195,240,66,f'text {"ABC"[i]}','in',40,None,r+i*.25); minimodel(i,c+i*.2)
            with al(ez(cue(2,'each card works')+.3+i*.2)): box(X3[i]-190,640,380,150,P['err'][0],P['err'][1],3,12); line([(X3[i]-150,715),(X3[i]+150,715)],MUT,3)
            with al(ez(g+i*.25)):
                for k in range(3): q=lerp(GRAD[i][k],AVG[k],ez(v,1)); box(X3[i]-130+k*100,715-max(q,0),60,max(4,abs(q)),P['err'][1],None,0,4)
            pulse([(X3[i],262),(X3[i],630)],b[2]+.1+i*.15,b[2]+2.4+i*.15,TX['in'],16)
            arrow((X3[i]-60,795),(X3[i]-60,850),s+i*.1,TX['yellow'],7); arrow((X3[i]+60,850),(X3[i]+60,797),v-.4+i*.1,TX['yellow'],7)
        for j in (0,1): label((660,1260)[j],728,'gradient',gg,'err',36,w=205)
        with al(ez(s+.2)): box(170,856,1580,66,P['yellow'][0],P['yellow'][1],3,12)
        label(960,904,'add up, share the average',s+.3,INK,42) if G_()<a else label(960,904,'all-reduce',a,'yellow',50)
        label(660,480,'data',n,'yellow',46,w=200); label(1260,480,'parallel',n+.2,'yellow',46,w=200)
        for i in range(3):
            with al(ez(f+i*.2)): box(X3[i]-200,284,400,332,None,TX['yellow'],7,18)
        for i in range(3):
            for q in (cue(2,'different on')+i*.45,cue(3,'stay the')+i*.3):
                with al(ez(q,.3)*(1-ez(q+1.2,.3))): box(X3[i]-198,632,396,166,None,TX['yellow'],6,16)
        for i in range(3): [pulse(Q,a+.6+k*1.1,a+1.8+k*1.1,TX['yellow'],14) for k,Q in enumerate(([(X3[i]-60,795),(X3[i]-60,850)],[(X3[i]+60,850),(X3[i]+60,797)]))]
        pulse([(170,630),(1750,630)],z,z+1.4,TX['yellow'],15)
def s03(b):
    if G_()<b[1]-.05:
        l=cue(0,'stand in'); q=(cue(0,'makes the dough'),cue(0,'adds the sauce'),cue(0,'and the last'))
        for i in range(3):
            cook(X3[i],470,70,.05); pizza(X3[i],730,100,q[i],-9 if i else 1e9,-9 if i>1 else 1e9); label(X3[i],905,('dough','sauce','toppings')[i],q[i],INK,44)
            if i: arrow((X3[i]-460,730),(X3[i]-130,730),q[i]-.4,TX['yellow'],8)
        label(960,238,'line up',l,'yellow',64); return
    if G_()<b[2]-.05:
        c,h,n=cue(1,'Each card holds'),cue(1,'and hands'),cue(1,'This is called')
        for i in range(3):
            card(X3[i]-190,330,380,250,f'card {i+1}',b[1]+.1); bx(X3[i]-150,420,300,120,f'layer {i+1}','w',46,None,c+i*.35)
            if i: arrow((X3[i]-400,480),(X3[i]-200,480),h+i*.4-.4,TX['in'],8)
        pulse([(X3[0],480),(X3[2],480)],h+.8,h+3.6,TX['in'],18); label(960,720,'pipeline parallel',n,'yellow',64); return
    # who works when: one row for each card
    w,f,s,e,z=cue(2,'the others'),cue(2,'So the next'),cue(2,'Soon, all'),cue(3,'Only at'),cue(3,"It would"); X0,cw,Y0,rh=430,228,300,170; k=ez(f-.2,.4)
    label(X0,255,'time',b[2]+.2,'gray',42,'l'); arrow((X0+110,242),(1800,242),b[2]+.3,TX['gray'],5)
    def cell(r,c,k):
        x,y=X0+c*cw,Y0+r*rh
        if k: bx(x,y,cw-14,140,f'text {k}','in',42)
        else:
            box(x,y,cw-14,140,None,P['err'][1],3,12,[10,9])
            if c==0: text(x+cw/2-7,y+84,'wait',40,TX['err'],1,an='c')
    with al(ez(b[2]-.2)):
        for r in range(3): y=Y0+r*rh; box(110,y,290,140,NEU,P['gray'][1],4,12); text(255,y+60,f'card {r+1}',42,INK,1,an='c'); box(150,y+84,210,34,P['w'][0],P['w'][1],3,8)
    for r in range(3):
        with al(ez(b[2]+.3+r*.45)): cell(r,r,1)
    with al(ez(w)): cell(1,0,0); cell(2,0,0); cell(2,1,0)
    for c in range(1,6):
        with al(ez(f+.4+(c-1)*.55)): [cell(r,c,c-r+1) for r in range(3) if 1<=c-r<4]
    with al(ez(cue(3,'at the end'))): cell(0,4,0); cell(0,5,0); cell(1,5,0)
    with al(ez(e,.3)*(1-ez(e+1,.4))): [box(X0+c*cw-7,Y0+r*rh-7,cw,154,None,TX['err'],6,14) for r,c in ((1,0),(2,0),(2,1))]
    with al(ez(s)): box(X0+2*cw-9,Y0-12,2*cw+4,2*rh+164,None,TX['out'],7,16)
    label(X0+3*cw-7,875,'all busy',s+.2,'out',50); pulse([(X0,820),(1790,820)],z,z+2,TX['yellow'],15)
def shade(i,j,s=5): return .25+.75*random.Random(s*1000+i*31+j).random()
def grid(x,y,nr,nc,u,c='w',V=None,s=5,cols=None,g=6,sz=None):
    "a table of numbers, drawn at once. V: rows of numbers"
    for i in range(nr):
        for j in range(nc):
            box(x+j*u,y+i*u,u-g,u-g,mix(P[c][0],P[c][1],.15 if V else shade(i,j,s)*.8),P[c][1],2 if V else 0,8)
            if V: text(x+j*u+(u-g)/2,y+i*u+(u-g)/2+(sz or u*.5)*.36,str(V[i][j]),sz or u*.5,INK,1,an='c')
def s04(b):
    if G_()<b[1]-.05:
        l,r=cue(0,'One covers'),cue(0,'the other the')
        cook(330,560,85,.1); cook(1590,560,85,.25); pizza(960,570,280,cue(0,'one large'),{'l':l+.2,'r':r+.2},{'l':l+.9,'r':r+.9},'lr'); line([(960,285),(960,855)],INK,5,ez(l-.2),False,[16,12]); pulse([(500,590),(650,590)],l+1.4,l+2.4,TX['yellow'],15); pulse([(1420,590),(1270,590)],r+1.4,r+2.4,TX['yellow'],15)
        arrow((500,590),(650,590),l,TX['yellow'],8); arrow((1420,590),(1270,590),r,TX['yellow'],8); label(960,240,'cut',b[0]+.3,'yellow',64); return
    i_,m,o,c,g,n,z=cue(1,'a list of'),cue(1,'by a large'),cue(1,'Out comes'),cue(2,'So cut'),cue(2,'and give'),cue(2,'This is called'),cue(2,"And the two")
    u=66; q=ez(c+.2,.9); d=64*q; y=465
    with al(ez(b[1]-.15)): box(92,275,1746,600,None,P['w'][1],3,22,[16,12])
    label(860,240,'inside one layer',b[1]+.2,'w',50) if G_()<n else label(860,240,'tensor parallel',n,'yellow',60)
    for k in (0,1): card(560+k*4*u-34+(d if k else -d),y-85,4*u+62,4*u+125,f'card {k+1}',g+k*.4) if G_()>g-.1 else None
    with al(ez(i_)): grid(110,y+1.5*u,1,4,u,'in',s=7)
    label(240,y+3.5*u,'a list',i_,'in',42); label(450,y+2.2*u,'×',m,INK,64) if G_()<g-.1 else label(415,y+2.2*u,'×',-9,INK,64)
    with al(ez(m)): grid(560-d,y,4,4,u,s=5); grid(560+4*u+d,y,4,4,u,s=6)
    label(821,y+4*u+104,'a table of weights',m+.2,'w',42)
    label(1212+30*q,y+2.2*u,'=',o,INK,64)
    with al(ez(o)): grid(1280+20*q-0,y+1.5*u,1,4,u,'out',s=8); grid(1280+20*q+4*u,y+1.5*u,1,4,u,'out',s=9)
    label(1560,y+3.5*u,'a new list',o,'out',42)
    line([(821,y-70),(821,y+4*u+40)],INK,5,ez(c-.2)*(1-ez(g,.2)),False,[16,12])
    label(1560,y+.9*u,'still right?',z,'yellow',50)
# the small example. X times A = Y, then Y times B = Z
A=((1,2,0,1),(1,0,2,2)); XV=((1,2),); YV=((3,2,4,5),); B=((1,0),(0,2),(1,1),(0,1)); PV=(((3,4),),((4,9),)); ZV=((7,13),)
U=84; CY=(395,765); XI,XA,XY,XB,XP=170,440,760,1050,1330
cut=lambda M,k:tuple(r[2*k:2*k+2] for r in M)
def twocards(t,x1,x0=130):
    for k in (0,1):
        with al(ez(t[k])): box(x0,CY[k]-165,x1-x0,330,NEU,P['gray'][1],4,14); text(x0+28,CY[k]-112,f'card {k+1}',42,INK,1)
def row1(k,t=(-9,)*3):
    "input, half table and half result in card k"
    y=CY[k]+20
    with al(ez(t[0])): grid(XI,y-U/2,1,2,U,'in',XV)
    with al(ez(t[1])): grid(XA,y-U,2,2,U,'w',cut(A,k))
    with al(ez(t[2])): grid(XY,y-U/2,1,2,U,'out',cut(YV,k))
    label(XA-52,y+18,'×',max(t[0],t[1]),INK,56); label(XY-76,y+18,'=',t[2],INK,56)
def s05(b):
    c,d,w,cd,bo,n,z=1e9,cue(1,'So you can'),cue(1,'Card 1 gets'),cue(1,'and card 2'),cue(1,'Both get'),cue(2,'works out'),cue(2,"And it doesn't")
    if G_()<w-.02:
        f,p,s,nx=cue(0,'you only need'),cue(0,'Multiply it'),cue(0,'and add up'),cue(0,'The next column'); u=120; x0,xa,xy=190,570,1220; y=520
        with al(ez(.1)): grid(x0,y-u/2,1,2,u,'in',XV)
        label(x0+u,y-120,'input',.2,'in',46); label(xa-70,y+22,'×',1.2,INK,70)
        for i in (0,1):
            with al(ez(1.2+i*1.1)): grid(xa,y-u+i*u,1,4,u,'w',A[i:i+1])
        label(xa+2*u,y-u-30,'table',1.3,'w',46); label(xy-75,y+22,'=',s,INK,70); label(xy+2*u,y-120,'result',cue(0,'the first number'),'out',46)
        for j in range(4):
            t=(s+.4,nx+.8,nx+1.4,nx+2)[j]
            with al(ez(t)): grid(xy+j*u,y-u/2,1,1,u,'out',((YV[0][j],),))
        with al(ez(cue(0,'the first number')+.1)): [box(xy+j*u,y-u/2,u-6,u-6,None,P['out'][1],3,10,[10,9]) for j in range(4)]
        tj=(f,nx,nx+.8,nx+1.4)
        for j in range(4):
            e=tj[j+1] if j<3 else nx+2.4
            with al(ez(tj[j],.2)*(1-ez(e,.2))): box(xa+j*u-6,y-u-6,u+6,2*u+6,None,TX['yellow'],7,14)
        label(960,790,'1 × 1  +  2 × 1  =  3',p,INK,56) if G_()<nx-.05 else None
        line([(xa+2*u-3,y-u-10),(xa+2*u-3,y+u+90)],INK,8,ez(d+.3),False,[18,14]); label(xa+2*u,y+u+140,'cut here',d+.6,INK,50)
        return
    twocards((w-.2,cd-.2),980); u0,xa0,y0=120,570,520
    for k,t in ((0,w),(1,cd)):   # the halves shrink and move into the cards
        q=ez(t,.8); u=lerp(u0,U,q); grid(lerp(xa0+k*2*u0,XA,q),lerp(y0-u0,CY[k]+20-U,q),2,2,u,'w',cut(A,k)); y=CY[k]+20
        with al(ez(bo+k*.3)): grid(XI,y-U/2,1,2,U,'in',XV)
        label(XA-52,y+18,'×',bo+k*.3,INK,56); label(XY-76,y+18,'=',n+k*.4,INK,56)
        with al(ez(n+.2+k*.4)): grid(XY,y-U/2,1,2,U,'out',cut(YV,k))
        label(1030,CY[k]+36,('left half of the result','right half of the result')[k],n+.5+k*.4,'out',46,'l',700)
    label(XI+U-3,CY[0]-50,'whole input',bo+.2,'in',36,w=250) ; label(XI+U-3,CY[1]-50,'whole input',bo+.5,'in',36,w=250)
    for k in (0,1): pulse([(XI,CY[k]+100),(XY+2*U,CY[k]+100)],cue(2,'without'),cue(2,'without')+2.2,TX['out'],15)
    for k in (0,1):
        with al(ez(z+k*.3)): box(XY-14,CY[k]+20-U/2-14,2*U+22,U+22,None,TX['yellow'],7,14)
def tail(k,t,num=True):
    y=CY[k]+20; label(XB-56,y+18,'×',t[0],INK,56); label(XP-66,y+18,'=',t[1],INK,56)
    with al(ez(t[1])): grid(XP,y-U/2,1,2,U,'p',PV[k])
def s06(b):
    n,r,h,p,a,v,l,z=cue(0,'the next table'),cue(0,'Each row'),cue(0,'So each card'),cue(1,'each card gets'),cue(1,'So the parts'),cue(1,'and both'),cue(1,"That's all"),cue(2,'So the cards'); w=ez(.1,.7); q=ez(cue(0,'between its'),.9)
    twocards((-9,-9),lerp(980,1530,w))
    for k in (0,1):
        row1(k); label(XI+U-3,CY[k]-50,'whole input',-9,'in',36,w=250)
        for i in (0,1):
            with al(ez(r+.3*(2*k+i),.3)*(1-ez(h,.3))):
                box(XY+i*U-6,CY[k]+20-U/2-6,U+6,U+6,None,TX['yellow'],5,12); box(XB-6,CY[k]+20-U+i*U-6,2*U+6,U+6,None,TX['yellow'],5,12)
        with al(ez(h+k*.2)*(1-ez(b[1]-.3,.3))): box(XY-14,CY[k]+20-U/2-14,2*U+22,U+22,None,TX['yellow'],7,14)
        with al(ez(n+k*1.05)): grid(XB,lerp(585+(k-1)*2*U,CY[k]+20-U,q),2,2,U,'w',B[2*k:2*k+2])
        tail(k,(cue(0,'between its')+1,p+k*1.0)); arrow((1510,CY[k]+20),(1640,585+(-46 if k==0 else 46)),a+k*.2,TX['yellow'],7)
    label(XB+U-3,CY[0]-86,'next table',n+.2,'w',36,w=250); label(XP+U-3,CY[0]-50,'a part',p+.2,'p',38,w=190); label(XP+U-3,CY[1]-50,'a part',p+1.1,'p',38,w=190)
    with al(ez(a+.2)): dot(1690,585,48,P['yellow'][1]); text(1690,608,'+',70,BG,1,an='c')
    arrow((1690,642),(1690,700),v-.2,TX['out'],7)
    with al(ez(v)): grid(1610,712,1,2,U,'out',ZV)
    label(1690,845,'total',v+.2,'out',42); label(1690,400,'all-reduce',l,'yellow',44,w=270)
    [pulse([(1510,CY[k]+20),(1690,585),(1690,740)],l,l+2.2,TX['yellow'],15) for k in (0,1)]
    pulse([(1500,CY[0]+20),(1690,585)],z,z+1.1,TX['yellow'],16); pulse([(1500,CY[1]+20),(1690,585)],z,z+1.1,TX['yellow'],16)
def s07(b):
    c1,g,c2,e,t,h,w=cue(0,'The first table'),cue(1,"there's a simple"),cue(1,'The second table'),cue(1,'the parts are'),cue(2,'attention'),cue(2,'several heads'),cue(2,'In the whole')
    if G_()<b[2]-.05:
        n=cue(0,'a small network')
        for k in (0,1):
            y=(415,705)[k]
            with al(ez(.05+k*.1)): box(300,y-130,1200,260,NEU,P['gray'][1],4,14); text(328,y-82,f'card {k+1}',40,INK,1)
            with al(ez(n+.6)*(1-ez(c1+.2 if G_()<c2-.3 else -9,.4))): box(550,y-50,230,120,None,P['w'][1],3,12,[12,10])
            with al(ez(n+.9)*(1-ez(c2+.2,.4))): box(1070,y-50,230,120,None,P['w'][1],3,12,[12,10])
            arrow((245,560+(-30 if k==0 else 30)),(345,y+10),1.1,TX['in'],6); pulse([(230,560),(345,y+10)],2.3,4.3,TX['in'],15)
            bx(355,y-50,130,120,'X','in',56,None,1.4+k*.3); arrow((490,y+10),(540,y+10),c1,MUT,5)
            bx(550,y-50,230,120,f'A{"₁₂"[k]}','w',60,None,c1+k*.3); arrow((785,y+10),(835,y+10),g-.2,MUT,5)
            with al(ez(g+k*.3)): box(845,y-50,160,120,P['gray'][0],P['gray'][1],3,12); curve([(862+i*6.3,y+44-11*__import__('math').log(1+2.718**((i-11)/1.7))*1.15) for i in range(21)],INK,-9,.1,6)
            arrow((1010,y+10),(1060,y+10),c2-.2,MUT,5); bx(1070,y-50,230,120,f'B{"₁₂"[k]}','w',60,None,c2+k*.3); arrow((1305,y+10),(1345,y+10),c2+.6,MUT,5)
            bx(1355,y-50,125,120,'part','p',40,None,c2+.7+k*.2); arrow((1490,y+10),(1590,560+(-34 if k==0 else 34)),e-.2,TX['yellow'],7)
        bx(100,500,140,120,'X','in',56,None,.15); label(170,680,'input',.2,'in',40)
        label(665,255,'cut by columns',c1+.4,'w',44); label(1185,255,'cut by rows',c2+.4,'w',44); label(925,255,'curve',g+.2,INK,44,w=200)
        with al(ez(e)): dot(1640,560,48,P['yellow'][1]); text(1640,583,'+',70,BG,1,an='c')
        arrow((1692,560),(1722,560),e+.3,TX['out'],6); bx(1730,500,100,120,'Z','out',56,None,e+.4); label(1722,680,'all-reduce',e+.2,'yellow',42,w=215)
        return
    # the whole layer on two cards: attention, then the small network
    with al(ez(b[2]-.2)): box(300,230,1230,640,None,P['gray'][1],3,20,[14,10]); text(915,285,'the whole layer',42,TX['gray'],1,an='c')
    for k in (0,1):
        y=(410,680)[k]
        with al(ez(b[2]-.1)): text(110,y+14,f'card {k+1}',44,INK,1)
        with al(ez(t)): box(350,y-95,430,190,P['p'][0],P['p'][1],3,14)
        with al(ez(h+k*.5)): [bx(375+i*195,y-55,185,110,f'{2*k+i+1}','gray',50) for i in (0,1)]
        with al(ez(b[2]-.1)): box(970,y-95,430,190,P['w'][0],P['w'][1],3,14); grid(1010,y-64,4,3,32,'w',s=5+k,g=4); curve([(1140+j*4.5,y+30-11*__import__('math').log(1+2.718**((j-11)/1.7))) for j in range(21)],INK,-9,.1,5); grid(1248,y-48,3,4,32,'w',s=8+k,g=4)
    D=lambda p,q,e: (line([(p[0],545+p[1]),(q[0],545+q[1])],TX['yellow'],6,e,True),line([(p[0],545-p[1]),(q[0],545-q[1])],TX['yellow'],6,e,True))
    D((785,135),(835,34),ez(w)); D((915,34),(962,135),ez(w+.7)); D((1405,135),(1440,40),ez(w+1.3))
    label(565,835,'attention heads',t,'p',44); label(1185,835,'small network',b[2],'w',44)
    for j,x in enumerate((875,1465)):
        with al(ez(w+.3+j*1.3)): dot(x,545,44,P['yellow'][1]); text(x,567,'+',66,BG,1,an='c')
    e=cue(2,'only twice')
    for y in (410,680): pulse([(350,y+76),(785,y+76),(875,545),(970,y+76),(1405,y+76),(1465,545)],e+.6,e+4,TX['yellow'],15)
    label(1690,563,'only twice',cue(2,'only twice'),'yellow',48,w=270)
def s08(b): short([('copy the model, split the text','in',.2),('line up the cards, split the layers','w',cue(0,'You can line')),('cut the tables, add up the parts','yellow',cue(0,'Or you can'))])
