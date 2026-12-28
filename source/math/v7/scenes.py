import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
# one picture all the way through: bars of a sound wave. loudness = size of the numbers. orange = first song, blue = second song, purple = usual size / normalization, green = steady volume
META={'s00':(-1,'','Title'),'s01':(0,'The idea','The same volume for every song'),'s02':(0,'Why it matters','Loud and quiet lists'),'s03':(1,'RMSNorm','How loud is a list?'),'s04':(1,'RMSNorm','A louder song, the same result'),'s05':(2,'Learned weights','A volume knob for each number'),'s06':(2,'Where to put it','After or before the layer'),'s07':(3,'Section 2.2','RMSNorm in LLaMA'),'s08':(4,'In short','What to remember')}
FIG={}
CH=['The idea','The rule','A closer look','In the paper','In short']
SA=[.5,.9,.4,1,.6,.3,.8,1,.45,.7,.95,.35]; SB=SA[::-1]
def wave(x,y,W,V,K,c,t,H=420,every=.04):
    "a sound wave: bars around the line y. K = volume"
    p=W/len(V)
    for i,v in enumerate(V):
        k=ez(t+i*every,.4); h=max(6,H*v*K*k)
        with al(min(1,k*3)): box(x+i*p+p*.15,y-h/2,p*.7,h,P[c][1],None,0,8)
def play(x,y,W,H,t0,t1):
    "a playhead that runs over a wave from t0 to t1, like in a music player"
    q=lin(t0,t1-t0)
    if 0<q<1: line([(x+W*q,y-H/2),(x+W*q,y+H/2)],INK,6)
def meter(x,y,W,K,c,t):
    "a volume bar"
    with al(ez(t)): box(x,y,W,26,LINE,None,0,13); box(x,y,max(26,W*K),26,P[c][1],None,0,13)
def s00(b):
    T(b,['Normalization:','keep the numbers in range'],7,'Keeping deep networks stable','2302.13971','cs231n.github.io/neural-networks-2')
    wave(1230,540,250,SA[:6],1,'w',-9,H=360); wave(1540,540,250,SB[:6],.2,'in',-9,H=360)
def s01(b):
    t1,t2=.1,cue(0,'The next one'); d,u=cue(1,'It turns the loud'),cue(1,'and the quiet'); Ka=lerp(1,.55,ez(d,1.4)); Kb=lerp(.12,.55,ez(u,1.4)); g=G_(); p=cue(1,'Their loud'); q=cue(1,'their quiet')
    wave(130,530,740,SA,Ka,'w',t1); wave(1050,530,740,SB,Kb,'in',t2)
    play(130,530,740,450,.8,t2); play(1050,530,740,450,t2+.5,b[1]+.2)
    label(500,265,'song 1',t1+.2,'w',50); label(1420,265,'song 2',t2,'in',50)
    meter(250,800,500,Ka,'w',t1+.3); meter(1170,800,500,Kb,'in',t2+.3)
    if g<d: label(500,885,'very loud',cue(0,'very loud'),'w',46); label(1420,885,'very quiet',cue(0,'so quiet'),'in',46)
    else: label(500,885,'same volume',d+1.2,'out',46); label(1420,885,'same volume',u+1.2,'out',46)
    if g>p-.1:
        for x,V in ((130,SA),(1050,SB)):
            for v0,c,z in ((1,'yellow',p),(min(V),'yellow',q)):
                i=V.index(v0); w=740/12; h=420*v0*.55+22
                with al(ez(z)): box(x+i*w+2,530-h/2,w-4,h,None,TX[c],5,12)
    label(960,545,'?',cue(2,'But what'),'yellow',110)
def s02(b):
    g=G_(); L_=cue(0,'Each layer'); n=cue(0,'to the next'); pc=cue(0,'You can'); lo,qu,ex=cue(1,'Some lists'),cue(1,'Others'),cue(1,'The next layer'); m=cue(2,'So every')
    bx(110,300,280,530,'layer','w',50,None,.1); bx(1530,300,280,530,'next layer','w',50,None,n)
    A=lerp(lerp(.45,1,ez(lo+.2,.8)),.5,ez(m+.2,1.2)); B=lerp(.12,.5,ez(m+.2,1.2))
    arrow((405,430),(585,430),L_,MUT,6); wave(610,430,700,SA,A,'w',L_+.4,H=240); arrow((1335,430),(1515,430),n+.1,MUT,6)
    play(610,430,700,200,pc,b[1])
    label(960,265,'a list of numbers',L_+.8,'w',46)
    if g>b[1]-.05:
        arrow((405,700),(585,700),qu,MUT,6); wave(610,700,700,SB,B,'in',qu+.2,H=240); arrow((1335,700),(1515,700),qu+.7,MUT,6)
        if g<b[2]-.05: label(960,600,'large numbers',cue(1,'with large'),'w',42); label(960,800,'tiny numbers',cue(1,'with tiny'),'in',42); label(1670,775,'?',ex,'err',100); label(960,900,'training can get unstable',cue(1,'and that can'),'err',48)
        else: label(960,570,'the same volume',m+1,'out',46); label(960,900,'how loud is a list?',cue(2,"For that, we"),'yellow',50)
    pulse([(300,905),(1620,905)],b[2]+4.6,b[2]+6.6,TX['yellow'],12)
def pairb(x,base,V,F,unit,c,t,size=None,lab=None,ts=None,w=110,gap=40,cap='usual size'):
    "a list of two numbers as bars, its usual size as a dashed line"
    line([(x-30,base),(x+2*w+gap+30,base)],MUT,4,ez(t))
    for i,v in enumerate(V):
        k=ez(t+.15+i*.15,.6); h=max(4,v*unit*k)
        with al(min(1,k*3)): box(x+i*(w+gap),base-h,w,h,P[c][1],None,0,8)
        label(x+i*(w+gap)+w/2,base+56,F[i],t+.3+i*.15,c,48)
    if size is not None: line([(x-30,base-size*unit),(x+2*w+gap+30,base-size*unit)],TX['p'],5,ez(ts),False,[14,10]); label(x+2*w+gap+48,base-size*unit+15,lab,ts+.2,'p',48,'l')
def s03(b):
    li,sq,av,ro,us=cue(0,"Here's a very"),cue(0,'First, you'),cue(0,'Then you take'),cue(0,'and then the'),cue(0,"That's the usual"); dv,nm=cue(1,'Now you divide'),cue(1,'This is called'); y=235
    label(255,265,'how loud?',.1,'yellow',50) if G_()<li-.05 else nums(125,y,(1,7),'in',li,120,110,60,20)
    if G_()<li: wave(960-370,560,740,SA,.5,'in',.1)
    else:
        for x,V,c,s,q in ((525,(1,49),'gray','square',sq),(930,(25,),'gray','average',av),(1235,(5,),'p','square root',ro)):
            arrow((x-125,y+55),(x-20,y+55),q-.1,MUT,6); nums(x,y,V,c,q+.2,120 if len(V)>1 else 150,110,60,20); label(x+(130 if len(V)>1 else 75),y+165,s,q+.1,'p' if c=='p' else 'gray',42)
        label(1420,y+78,'= usual size',us,'p',50,'l',400)
        pairb(260,840,(1,7),('1','7'),42,'in',li+.3,5,'5',us)
        if G_()>b[1]-.05:
            arrow((740,700),(1180,700),dv+.2,TX['p'],8); label(960,665,'÷ usual size',dv+.2,'p',46); pairb(1260,840,(.2,1.4),('0.2','1.4'),150,'out',dv+1,1,'1',dv+1.8)
            label(960,790,'RMSNorm',nm,'yellow',64); label(960,850,'root mean square',cue(1,'root mean'),'yellow',42)
            for q,X,W in ((cue(1,'the root of'),1235,150),(cue(1,'average of'),930,150),(cue(1,'the squares'),525,260)):
                with al(ez(q,.3)): box(X-10,y-10,W+20,130,None,TX['yellow'],6,16)
            label(960,560,'a louder song?',cue(2,"Now take"),INK,48)
def s04(b):
    lo,us,dv,sm=cue(0,'three times as loud'),cue(0,'Its usual'),cue(0,'So after'),cue(0,'both lists'); n,pt=cue(1,'The next layer'),cue(1,'And the pattern')
    label(480,265,'the list',.1,'in',48); label(1400,265,'three times as loud',lo,'w',48)
    U=17
    for k,(x,V,F,z,c,t,ts) in enumerate(((130,(1,7),('1','7'),5,'in',.1,.5),(1040,(3,21),('3','21'),15,'w',lo,us+.4))):
        pairb(x,790,V,F,U,c,t,z,str(z),ts,w=90,gap=30); arrow((x+355,740),(x+460,740),dv+k*.4,TX['p'],7); label(x+407,705,f'÷ {z}',dv+k*.4,'p',44); pairb(x+500,790,(.2,1.4),('0.2','1.4'),150,'out',dv+.6+k*.4,w=90,gap=30)
        with al(ez(sm)): box(x+475,540,260,330,None,TX['out'],5,16,[14,10])
        label(x+605,515,'same',sm+.3,'out',46)
    if G_()>b[1]-.05: label(960,345,'the same volume for the next layer',n,'out',46) if G_()<pt else label(960,345,'small stays small, large stays large',pt,'yellow',46) if G_()<b[2]-.05 else label(960,345,'a different volume?',cue(2,'But what'),INK,48)
    if G_()>pt:
        for x in (630,1540):
            with al(ez(cue(1,'one number is'))): box(x-10,745,110,55,None,TX['yellow'],5,10)
            with al(ez(cue(1,'the other one'))): box(x+110,568,110,232,None,TX['yellow'],5,10)
def knob(x,y,r,a,t,c='w'):
    "a round volume knob. a = 0 (off) to 1 (full)"
    with al(ez(t)):
        n=11
        for i in range(n):
            f=math.radians(135+270*i/(n-1)); on=i/(n-1)<=a+.01; line([(x+math.cos(f)*(r+16),y+math.sin(f)*(r+16)),(x+math.cos(f)*(r+32),y+math.sin(f)*(r+32))],TX[c] if on else LINE,7)
        dot(x,y,r,P[c][1]); dot(x,y,r-7,P[c][0]); f=math.radians(135+270*a); line([(x+math.cos(f)*r*.25,y+math.sin(f)*r*.25),(x+math.cos(f)*r*.78,y+math.sin(f)*r*.78)],TX[c],9)
def s05(b):
    m,w,k,v=cue(0,'each number is'),cue(0,'a weight'),cue(0,'It works like'),cue(1,'The network sets'); q1,q2=ez(k+.4,1.6),ez(cue(0,'one for each')+.3,1.8); r1,r2=ez(v,1.2),ez(v+.4,1.2)
    g1=lerp(lerp(1,2.6,q1),1.9,r1); g2=lerp(lerp(1,.55,q2),.85,r2)
    wg=lin(w+.6,max(.5,k-w-.4)); z=math.sin(wg*12.566)*.45; g1+=z; g2-=z*.7
    label(330,265,'after dividing',.2,'out',46); pairb(200,820,(.2,1.4),('0.2','1.4'),270,'out',.1)
    label(890,265,'learned weights',w,'w',46)
    for y,g,z in ((420,g1,m),(700,g2,m+.4)): label(620,y+20,'×',z,INK,72); knob(890,y,82,g/3.2,z+.1); arrow((1040,y),(1240,y),z+.6,MUT,6)
    label(1150,300 if 0 else 385,'number 1',k,'gray',38); label(1150,665,'number 2',cue(0,'one for each'),'gray',38)
    x=1330; line([(x-30,820),(x+290,820)],MUT,4,ez(m+.8))
    for i,(a,g) in enumerate(((.2,g1),(1.4,g2))): h=a*g*270*ez(m+1+i*.2,.6); box(x+i*150,820-h,110,h,P['yellow'][1],None,0,8)
    label(1460,265,'its own volume',k+1.6,'yellow',46); label(960,910,'where does this go?',cue(1,'But where'),'yellow',50)
def branch(x0,x1,y,yb,t,n,t2):
    "side path: leaves the main path at x0, runs along yb and comes back at x1"
    line([(x0,y),(x0,yb),(n[0],yb)],MUT,6,ez(t,.6),True); line([(n[1],yb),(x1,yb),(x1,y+36)],MUT,6,ez(t2,.6),True)
def plus(x,y,t):
    with al(ez(t)): dot(x,y,32,P['yellow'][1]); text(x,y+17,'+',52,BG,1,an='c')
def s06(b):
    mp,rd,ad,nr,ch=cue(0,'along a main'),cue(0,'Each layer reads'),cue(0,'and adds'),cue(0,'You can normalize'),cue(0,'But then'); be,st,un,nm=cue(1,'Or you'),cue(1,'Now the layer'),cue(1,'and the main path'),cue(1,'This is called')
    y=320; yb=470
    label(110,265,'main path',.3,'in',44,'l'); line([(110,y),(1800,y)],TX['in'],10,ez(-.7 if G_()<b[1] else -3,1.4),True)
    branch(420,1060,y,yb,rd,(590,840),ad)
    if G_()<b[1]: pulse([(110,y),(420,y),(420,yb),(1060,yb),(1060,y),(1790,y)],nr+.6,nr+4.2,TX['yellow'],16)
    bx(600,yb-55,230,110,'layer','w',46,None,rd+.3); plus(1060,y,ad+.3)
    bx(1200,y-50,300,100,'normalize','p',46,None,nr); label(1350,y+115,'changed at every layer',ch,'err',44)
    if G_()>b[1]-.05:
        y=640; yb=800; line([(110,y),(1800,y)],TX['in'],10,ez(b[1]+.1,1),True); branch(420,1240,y,yb,be+.1,(510,1030),be+.6); pulse([(110,y),(420,y),(420,yb),(1240,yb),(1240,y)],st,st+2.2,TX['yellow'],16); pulse([(110,y),(1790,y)],un,un+2.2,TX['in'],18); bx(520,yb-50,280,100,'normalize','p',46,None,be+.4); arrow((808,yb),(865,yb),be+.6,MUT,6); bx(875,yb-55,145,110,'layer','w',42,None,be+.6); plus(1240,y,be+.9)
        label(1520,y-40,'untouched',un,'out',48); label(1540,815,'pre-normalization',nm,'yellow',50); label(870,905,'steady volume for the layer',st,'p',42); label(1540,905,'which one?',b[2]+.2,INK,50)
def s07(b):
    y=370; yb=570; p=(cue(0,'attention'),cue(0,'and a small')); r=cue(0,'The input of'); s=cue(1,'training becomes'); v=cue(1,'Before every'); o=705
    with al(ez(.2)): box(262,245,1400,440,None,P['gray'][1],3,20,[14,10])
    label(980,300,'one layer of LLaMA',.3,'gray',42); bx(90,y-55,150,110,'input','in',40,None,.1); arrow((250,y),(1678,y),.5,TX['in'],9); bx(1690,y-55,140,110,'output','out',38,None,.6)
    pulse([(250,y),(1670,y)],1.2,p[0],TX['yellow'],15)
    for i,name in enumerate(('attention','network')):
        x=320+i*o; n=r+.3+i*.7
        branch(x,x+590,y,yb,p[i],(x+30,x+545),p[i]+.3); line([(x+30,yb),(x+300,yb)],MUT,6,ez(p[i]))
        for u in (s+.2,r+2): pulse([(x-60,y),(x,y),(x,yb),(x+590,yb),(x+590,y)],u+i*.9,u+1.8+i*.9,TX['yellow'],15)
        bx(x+310,yb-50,235,100,name,'w',42,None,p[i]); plus(x+590,y,p[i]+.5); bx(x+38,yb-50,225,100,'RMSNorm','p',42,None,n); arrow((x+266,yb),(x+305,yb),n+.2,MUT,6)
        K=lerp((1,.14)[i],.5,ez(v+.2+i*.5,1.2)); wave(x+20,800,260,(SA,SB)[i][:8],K,('w','in')[i],n+.5,H=170)
        label(x+430,815,'same volume',v+1.2+i*.5,'out',42)
    label(960,912,'more stable training',s,'yellow',46)
def s08(b): short([('find the usual size, divide by it','p',.2),('steady volume, same pattern','out',cue(0,'The volume')),('LLaMA: before each part of a layer','w',cue(0,'LLaMA does')),('the main path stays untouched','in',cue(0,'and leaves'))])
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s05': [(180, 905, 1449, 0, 1, -0.7)], 's06': [(600, 415, 230, 110, 0, 11.8), (520, 750, 280, 100, 1, 9.5)], 's08': [(230, 395, 1460, 0, 0, 0.9)]}
moves(globals(),MOVE)
