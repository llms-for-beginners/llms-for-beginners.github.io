import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one thread: a cook learns from a chef. blue = the one who learns (cook, model, student), green = the good answers and their writer (chef, teacher), yellow = look here, red = wrong or missing, purple = chances
META={'s00':(-1,'','Title'),'s01':(0,'The idea','A cook and a chef'),'s02':(1,'Reading','It knows a lot, but doesn’t answer'),'s03':(1,'Fine-tuning','Copy good answers'),'s04':(2,'The writers','Who writes the answers?'),'s05':(2,'Distillation','A big model as the chef'),'s06':(3,'Appendix B.3.3','Only the good answers stay'),'s07':(3,'Appendix F.1','Does copying work?'),'s08':(4,'In short','What to remember')}
FIG={'s06':'Drawn from Appendix B.3.3 and F','s07':'Drawn from Appendix F.1 and Table 16'}
CH=['The idea','The rule','A closer look','In the paper','In short']
HAT='#E8EBF0'
def mark(x,y,ok,t,k=1.0):
    c=TX['out' if ok else 'err']
    if ok: line([(x-22*k,y),(x-5*k,y+18*k),(x+24*k,y-22*k)],c,9*k,ez(t,.3))
    else: line([(x-20*k,y-20*k),(x+20*k,y+20*k)],c,9*k,ez(t,.3)); line([(x+20*k,y-20*k),(x-20*k,y+20*k)],c,9*k,ez(t+.1,.3))
def chef(cx,cy,r,t,name=None,c='out'):
    person(cx,cy,r,t,c)
    with al(ez(t,.3)):
        y=cy-r*1.55; box(cx-r*.72,y-r*.5,r*1.44,r*.62,HAT,None,0,r*.1)
        for dx,q in ((-.55,.42),(0,.52),(.55,.42)): dot(cx+dx*r,y-r*.62,q*r,HAT)
        line([(cx-r*.7,y-r*.02),(cx+r*.7,y-r*.02)],'#A4ABB6',max(3,r*.07))
    if name: label(cx,cy+r*2+50,name,t+.2,c,44)
def cook(cx,cy,r,t,name=None):
    person(cx,cy,r,t,'in')
    if name: label(cx,cy+r*2+50,name,t+.2,'in',44)
BOOK=('#6DB6E3','#E0953A','#63AF55','#9079E0','#D9595E','#D9BE4C')
def shelf(x,y,w,t,every=.03,rows=3,gap=165):
    "a shelf full of books"
    n=int(w/40)
    for r in range(rows):
        Y=y+(r+1)*gap
        with al(ez(t+r*.3)):
            for i in range(n): h=(118,100,128,92,112)[(i*3+r)%5]; box(x+i*40+4,Y-h-6,33,h,BOOK[(i*5+r*2)%6],None,0,4); box(x+i*40+4,Y-h+12,33,8,BG,None,0,0)
            box(x-10,Y-6,w+20,14,'#5B4A35',None,0,4)
FOOD=(('#F2F2EC','#D9BE4C'),('#E0953A','#F3C98B'),('#63AF55','#A5DE98'),('#D9595E','#F3C98B'))
def dish(x,y,k,t,q=1.0,r=95):
    "a plate. q: how well it worked, 0 burnt, 1 like the chef's"
    with al(ez(t,.4)):
        dot(x,y,r,'#DDE1E8'); dot(x,y,r*.8,'#B9C0CB'); a,b_=FOOD[k]; s=lambda c:mix('#2B2523',c,q)
        dot(x-6,y+4,r*.58,s(a)); dot(x+(1-q)*r*.3+4,y-4,r*.26,s(b_)); dot(x-r*.3,y+r*.2,r*.1,s(b_)); dot(x+r*.25,y+r*.3,r*.1,s(b_))
def s00(b):
    T(b,['Fine-tuning and distillation:','learn from a better one'],23,'Learning from feedback','2501.12948','cs336.stanford.edu')
    chef(1370,560,72,-9); person(1640,610,50,-9,'in'); line([(1500,640),(1550,640)],TX['out'],8,1,True)
def s01(b):
    if G_()<b[1]-.05:
        k,l=cue(0,'But in a real'),cue(0,"they're lost"); shelf(120,235,640,.1); label(440,830,'read a thousand cookbooks',cue(0,'a thousand'),'in',46,w=760); cook(980,640,68,.1,'cook')
        n=cue(0,'but never')
        with al(ez(n)): box(1350,560,400,210,'#3A414D',MUT,4,12); box(1330,540,440,24,MUT,None,0,6); dot(1450,665,34,BG); dot(1650,665,34,BG); box(1470,430,170,108,'#77808E',None,0,12); line([(1640,460),(1745,460)],'#77808E',16)
        label(1550,830,'never cooked',n+.3,'err',46); label(1140,470,'?',k,'yellow',150); label(1550,370,'where to begin?',l,'yellow',46)
        return
    if G_()>b[2]-.05:
        s,u,w=cue(2,'first reading'),cue(2,'then copying'),cue(2,"The reading comes"); cook(980,640,68,b[2],'model'); shelf(120,235,640,s-.2); label(440,830,'1. reading',s,'in',54); chef(1550,590,90,u-.2); label(1550,830,'2. copying',u,'out',54); arrow((790,640),(850,640),s+.3,TX['yellow'],9); arrow((1380,640),(1110,640),u+.3,TX['yellow'],9)
        with al(ez(w)): box(95,225,690,520,None,TX['yellow'],5,16,[16,12])
        return
    t=cue(1,'So they'); c=cue(1,'and copy'); f=cue(1,'The first'); a=cue(1,'But after'); st=max(.5,(b[2]-1.6-a)/3); z=b[2]
    chef(260,390,60,t,'chef'); cook(260,732,60,b[1],'cook')
    for i in range(4):
        x=620+i*330; q=c+i*.45; r=f if i==0 else a+(i-1)*st
        dish(x,390,i,q); arrow((x,500),(x,615),r-.3,TX['yellow'],7); dish(x,730,i,r,(.12,.5,.8,1)[i])
    mark(620,880,0,f+.5); mark(1610,880,1,a+2*st+.5)
def s02(b):
    q=cue(1,'Now ask'); r=cue(1,'It may'); e=cue(1,'It knows about'); h=cue(2,'So how')
    if G_()<b[1]-.05:
        shelf(120,235,640,-9); cook(980,640,68,-9,'model'); g=cue(0,'Again'); label(440,830,'a huge amount of text',cue(0,'a huge'),'in',46,w=760)
        for i,w in enumerate(('add','the','salt')):
            x=1205+i*208; k=g+(-.3 if i==0 else .3+i*1.1)
            if i:
                with al(ez(k-.6)*(1-ez(k,.15))): box(x,480,194,130,P['yellow'][0],P['yellow'][1],3,12); text(x+97,570,'?',70,TX['yellow'],1,an='c')
            bx(x,480,194,130,w,'in',56,None,k+.15)
        label(1510,420,'guess the next word',g,'yellow',46); label(1510,720,'a lot of knowledge',cue(0,'a lot of know'),'out',52)
    else:
        cook(250,560,68,-9,'model'); bx(520,270,1250,110,'How do I boil an egg?','gray',52,None,q); L=('How do I fry an egg?','How do I peel an egg?','How long do eggs keep?')
        for i,s in enumerate(L): bx(620,410+i*122,1150,104,s,'in',48,None,(cue(1,'How do I fry'),cue(1,'How do I peel'),cue(1,'How do I peel')+1.5)[i])
        label(1195,860,'only more questions, no answer',e,'err',52)
        label(420,470,'?',h,'yellow',150)
ANS=('Put','it','in','boiling','water')
def example(y,t,ta,every=.5,upto=5,miss=False):
    bx(520,y,1250,110,'How do I boil an egg?','gray',52,None,t); x=520
    for i,s in enumerate(ANS):
        w=(180,130,130,280,250)[i]; k=ta+i*every
        if i==4 and miss: bx(x,y+135,w,110,'?','yellow',56,None,k)
        else: bx(x,y+135,w,110,s,'out',50,None,k)
        x+=w+20
def s03(b):
    ex,a,w=cue(0,'the question'),cue(0,'together'),cue(0,'It goes')
    cook(250,560,68,-9,'model')
    if G_()<b[1]-.05:
        example(270,-9,a); label(1000,600,'a good answer to copy',a+1,'out',48)
        x=520
        for i in range(5):
            ww=(180,130,130,280,250)[i]; k=w+.3+i*.6
            with al(ez(k,.25)*(1-ez(k+.5,.2) if i<4 else 1)): box(x-7,398,ww+14,124,None,TX['yellow'],7,14)
            x+=ww+20
        pulse([(330,560),(520,460)],w,w+1.5,TX['in'],16); label(1000,700,'guess word by word',w,'yellow',48)
    elif G_()<b[2]-.05:
        r,s,n,u=cue(1,'the right word'),cue(1,'But the model'),cue(1,'So the numbers'),cue(1,'Now water'); example(270,-9,-9)
        with al(ez(r)): box(1313,398,264,124,None,TX['yellow'],7,14)
        q=ez(u,1.4); V=[lerp(.18,.46,q),lerp(.52,.34,q),lerp(.30,.20,q)]; base=850
        line([(860,base),(1560,base)],MUT,4,ez(s-.3))
        for i,(m,v) in enumerate(zip(('water','oil','milk'),V)):
            x=900+i*230; h=v*460*ez(s+(0 if i==0 else .5+i*.25),.6); g=TX['out'] if i==0 else P['p'][1]
            box(x,base-h,150,h,g,None,0,8); label(x+75,base+52,m,s+(0 if i==0 else .5+i*.25),'out' if i==0 else 'p',44)
        label(690,700,'chances',s+.4,'p',46)
        with al(ez(u+.6)): line([(1640,base-60),(1640,base-200)],TX['out'],12,1,True)
        with al(ez(n)): 
            for i in range(9): dot(250+(i%3-1)*50+8*math.sin(G_()*5+i)*(1-ez(n+2.5)),390+(i//3-1)*50-40,13,P['w'][1])
        label(250,235,'numbers inside',n+.2,'w',40)
    else:
        k,nw,c=cue(2,'thousands'),cue(2,'it can answer'),cue(2,'This is'); wq=cue(2,'But who')
        for i in range(8): page(520+i*24,330-i*8,250,320,b[2]+.1+i*.12,'out',5,i)
        label(700,740,'thousands of examples',k,'out',46); arrow((985,470),(1105,470),nw)
        bx(1130,330,640,110,'How do I cook rice?','gray',48,None,nw+.2); bx(1130,465,640,110,'Rinse it, then add water.','in',46,None,nw+1); mark(1720,620,1,nw+1.5,1.1); label(1440,640,'a new question',nw+.6,'in',44)
        label(960,860,'supervised fine-tuning',c,'yellow',70)
        with al(ez(wq)): box(500,255,455,430,None,TX['yellow'],5,16,[16,12])
        label(1040,300,'?',wq,'yellow',130)
STEP=('The egg is cold.','So it needs longer.','Six minutes is too short.')
def card(x,y,w,t,steps=None,fill='out',every=.7,ta=None):
    "one answer on a card: question, thinking steps (None: left out), answer"
    bx(x,y,w,100,'How do I boil an egg?','gray',46,None,t)
    for i,s in enumerate(STEP):
        Y=y+120+i*105
        if steps is None: continue
        bx(x+50,Y,w-50,88,s,fill,44,None,steps[i])
    bx(x,y+440,w,100,'Boil it for 8 minutes.',fill,46,None,t if ta is None else ta)
def s04(b):
    p,w=cue(0,'People can'),cue(0,"that's a lot"); a,n,c=cue(1,'They write'),cue(1,'but not how'),cue(1,'Did they')
    q=ez(b[1],.8); person(250,560,68,.1,'gray','a person writes')
    if G_()<b[1]-.05:
        for i in range(12): page(560+(i%6)*205,260+(i//6)*290,180,250,p+.3+i*.22,'out',5,i)
        label(1160,900,'a lot of work',w,'err',52)
    else:
        card(720,260,900,b[1]+.1,ta=a)
        for i in range(3):
            with al(ez(n+i*.25)): box(770,380+i*105,850,88,None,TX['err'],4,12,[14,12]); text(1195,438+i*105,'?',50,TX['err'],1,an='c')
        label(1170,875,'the steps are missing',n+.6,'err',50) if G_()<b[2]-.05 else label(1170,875,'could a strong model fill them in?',b[2]+.1,'yellow',50)
        with al(ez(c)*(1-ez(c+1.6))): box(760,582,870,104,None,TX['yellow'],7,14)
def chip_(x,y,s,t,c): 
    with al(ez(t,.3)):
        for i in range(3): box(x-9,y+s*(.2+i*.25),s+18,s*.09,P[c][1],None,0,2)
        box(x,y,s,s,P[c][0],P[c][1],4,8); box(x+s*.28,y+s*.28,s*.44,s*.44,P[c][1],None,0,4)
def s05(b):
    d,t=cue(0,"That's called"),cue(0,'a big model'); k=[cue(0,'the egg'),cue(0,'so it needs'),cue(0,'Six min')]; w=cue(0,'Then comes')
    if G_()<b[2]-.05:
        s,c,o=cue(1,'A small model'),cue(1,'It copies'),cue(1,'Only the writer'); m=ez(b[1]-.3,.8); X=lerp(720,520,m)
        chef(lerp(280,250,m),560,100,.1); label(lerp(280,250,m),825,'teacher: big',t+.2,'out',46,w=460)
        card(X,260,900,-9,k,ta=w)
        label(X+450,880,'distillation',d+.2,'yellow',62) if G_()<o else label(X+450,880,'same fine-tuning, new writer',o,'yellow',54)
        cook(1680,600,54,s); label(1680,760,'student:',s+.2,'in',44); label(1680,815,'small',s+.2,'in',44); arrow((1435,560),(1570,560),c,TX['yellow'],9); pulse([(1435,560),(1570,560)],c+.8,c+2,TX['out'],18)
    else:
        g,l,z=cue(2,'Because the big'),cue(2,'A small one'),cue(3,'And what if')
        chef(250,530,100,-9); label(250,795,'teacher: big',-9,'out',46,w=460); cook(1430,600,54,-9); label(1430,765,'student: small',-9,'in',44)
        for i in range(24): chip_(520+(i%6)*105,330+(i//6)*105,78,g+.2+i*.05,'out')
        label(1430,440,'why?',b[2]+.2,'yellow',60); chip_(1650,550,78,l+.2,'in'); label(825,840,'many computers, much power',g+.6,'out',46,w=760); label(1689,690,'far less',l+.3,'in',46)
        with al(ez(z)): box(70,240,360,585,None,TX['err'],5,16,[16,12])
        label(250,890,'mistakes?',z,'err',54)
def s06(b):
    V=(1,0,1,2,1,0)   # 1 good, 0 wrong, 2 hard to read
    if G_()<b[1]-.05:
        a,w,h,o=cue(0,'the teacher'),cue(0,'Wrong'),cue(0,'Answers that'),cue(0,'Only the good'); chef(250,500,86,.1,'teacher'); bx(520,235,1250,100,'one question','gray',48,None,.6)
        for i,v in enumerate(V):
            x=520+i*212; gone=ez(w+.8,.6) if v==0 else ez(h+1.2,.6) if v==2 else 0
            with al(1-.82*gone):
                if v==2:
                    with al(ez(a+1+i*.3,.3)): box(x,390,190,270,P['gray'][0],P['gray'][1],3,8); [line([(x+20,425+j*17),(x+60,418+j*17+(j%3)*9),(x+110,430+j*17-(j%2)*12),(x+170,421+j*17)],P['gray'][1],5) for j in range(13)]
                else: page(x,390,190,270,a+1+i*.3,'out',6,i)
            if v==0: mark(x+95,725,0,w+(i>1)*.3,1.2)
            if v==2: label(x+95,735,'messy',h+.3,'err',42,w=210)
            if v==1: mark(x+95,725,1,o+i*.15,1.2)
        label(1145,860,'only the good answers stay',o,'out',52)
    else:
        s,n,l,q=cue(1,'Other'),cue(1,'That makes'),cue(1,'Smaller models'),cue(1,"The next")
        for i in range(12): page(150+i*17,440-i*10,230,290,b[1]+.1+i*.05,'out',5,i)
        label(360,800,'with thinking steps',b[1]+.4,'out',42); label(360,855,'about 600,000',n+.6,'out',42)
        label(680,560,'+',s,INK,80)
        for i in range(5): page(760+i*17,460-i*10,230,270,s+.1+i*.1,'gray',4,i+20)
        label(910,800,'other tasks',s+.4,'gray',42); label(910,855,'about 200,000',n+.9,'gray',42)
        label(640,280,'800,000 examples',n,'yellow',64); arrow((1120,560),(1270,560),l,TX['yellow'],9)
        for i in range(3): person((1350,1515,1710)[i],560,40+i*8,l+.3+i*.25,'in')
        label(1550,740,'smaller models',l+.5,'in',46); label(1550,855,'does it work?',q,'yellow',50)
TE=(('math contest',47.0,72.6),('math problems',91.6,94.3),('science',55.0,62.1),('coding',40.2,57.2))
def s07(b):
    a,t,c=cue(0,'for the same'),cue(0,'It can learn'),cue(0,'Or it can')
    if G_()<b[1]-.05:
        line([(960,240),(960,880)],LINE,4,ez(.1)); person(420,590,60,.1,'gray'); person(1630,590,60,.5,'in'); label(480,280,'learn alone',t,'gray',54); label(1400,280,'copy the big model',c,'in',54)
        r=cue(0,'by trying'); g=cue(0,'and getting')
        path([(550,540),(760,540),(760,690),(550,690)],r,P['gray'][1],8); label(655,505,'try',r,'gray',46); label(655,755,'reward',g,'out',46); dot(760,615,24*ez(g),P['out'][1])
        chef(1130,590,76,c+.2); page(1300,500,130,170,c+.7,'out',5,2); arrow((1445,600),(1505,600),c+.9,TX['yellow'],8)
        label(420,820,'smaller model',a,'gray',44); label(1630,820,'smaller model',a+.3,'in',44); label(1130,820,'teacher',c+.4,'out',44)
    elif G_()<b[2]-.05:
        e=cue(1,'And learning'); Q=[cue(1,x) for x in ('a math contest','math problems','science','and coding')]; z=cue(1,'The copy')
        for i,(n,u,v) in enumerate(TE):
            x=170+i*430; q=Q[i]; base=770; H=4.2
            line([(x-20,base),(x+340,base)],MUT,4,ez(q)); 
            for j,(val,cc) in enumerate(((u,'gray'),(v,'in'))): h=val*H*ez(q+j*.5,.6); box(x+j*165,base-h,150,h,P[cc][1],None,0,8); label(x+j*165+75,base-val*H-16,f'{val:.1f}%',q+j*.5+.3,cc,42)
            label(x+160,base+52,n,q,INK,42,w=400); mark(x+240,base-40,1,z+i*.2)
        label(640,258,'learned alone',b[1]+.1,'gray',48); label(1280,258,'copied',b[1]+.1,'in',48); label(150,893,'learning alone: enormous computing',e,'yellow',46,'l',900); progress(1000,860,760,e+.3,b[2]-.6,'yellow')
    else:
        g,n,r=cue(2,'To go'),cue(2,'stronger models'),cue(2,'more learning'); chef(330,560,96,-9 if 0 else b[2]+.05,'teacher'); person(760,610,60,b[2]+.3,'in','copy'); arrow((510,600),(640,600),b[2]+.5,TX['yellow'],9)
        with al(ez(g)): line([(1000,250),(1000,860)],TX['err'],6,1,False,[16,14])
        label(1430,300,'beyond humans',g+.3,'yellow',54); bx(1090,400,680,150,'stronger models','out',52,None,n); bx(1090,590,680,150,'more learning from rewards','w',48,None,r); label(1430,830,'may still be needed',r+.9,'yellow',48)
def s08(b): short([('reading: the model knows a lot','in',.1),('fine-tuning: copy good answers','out',cue(0,'Fine-tuning')),('distillation: a big model writes them','yellow',cue(0,'In distillation')),('and a small model learns from them','in',cue(0,'and a small'))])
