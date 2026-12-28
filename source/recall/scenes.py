import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('orange','#48290F','#D9713D','#F9B08A'); color('yellow','#43370F','#DDB03C','#F6D98A'); color('blue','#17304F','#3F86C9','#93C6F5'); color('green','#1C3A20','#4E9A4B','#97DB93'); color('red','#431D20','#D9484C','#F79A9A')   # as in the paper: orange attention notes (KV cache), yellow running state
CH=['1 The question','3 The method','4 Four tasks','5.1 Swap','5.2 Knowing','5.3 False recall','5.4 Mix-ups','6 Conclusion']
kit.SEC={0:'#DDE1E8',1:TX['blue'],2:TX['orange'],3:TX['yellow'],4:TX['green'],5:TX['yellow'],6:TX['orange'],7:TX['blue']}; kit.FIGPRE=''
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','Two memories in one model'),'s02':(0,'Section 1','Not long and short'),'s03':(1,'Section 3','Keep only one'),'s04':(1,'Section 3','The split in code'),'s05':(2,'Section 4','Four small tasks'),'s06':(2,'Section 4','Facts'),'s07':(2,'Section 4','The way of answering'),'s08':(3,'Section 5.1','Swap the memories'),'s09':(4,'Section 5.2','Knowing is not following'),'s10':(5,'Section 5.3','A word that was never there'),'s11':(6,'Section 5.4','Two halves, one mistake'),'s12':(7,'Section 6','Limits'),'s13':(7,'Section 6','In short')}
FIG={'s03':'Figure 1','s06':'Table 1','s07':'Table 1','s08':'Figure 3','s09':'Figure 4','s10':'Figure 5','s11':'Figure 6'}
G_=lambda:kit.G.T
KV,RS='attention notes','running state'
def sweep(P_,t,d=2.4,c='yellow'): pulse(P_,t,t+d,TX[c],15)
def s00(b):
    title_slide(b[0],['What Attention Recalls','and Recurrence Controls','in Hybrid Language Models'],[],'Kirill Afendulev, Alexey Dontsov, Elena Tutubalina, Anton Korznikov','AIRI, HSE University and YSDA, Moscow  ·  September 2026',[('Paper','arxiv.org/abs/2609.04434'),('Code','github.com/kirillTerra/split-prefill')])
    bx(1400,250,400,150,'attention','orange',46,'exact facts',-9); bx(1400,440,400,150,'running state','yellow',46,'how it talks',-9)
def s01(b):
    label(90,275,'attention: notes on every word',.1,'orange',46,'l'); pages(90,310,1740,180,14,.3,.55,'orange'); w=cue(0,"That's exact"); sweep([(110,515),(1810,515)],w,2.2,'orange')
    if G_()>b[1]-.05:
        t,u=cue(1,"and it's rewritten"),cue(1,'Hybrid'); label(90,600,'running state: a fixed size',b[1]+.1,'yellow',46,'l')
        for i in range(5): q=t+i*.35; bx(90+i*355,640,320,140,RS,'yellow',38,None,b[1]+.3 if i==0 else q); i and arrow((90+(i-1)*355+325,710),(85+i*355,710),q,TX['yellow'],7)
        label(960,880,'hybrid models use both',u,'green',50); sweep([(90,540),(1810,540)],u+1,2.2,'green')
def s02(b):
    u=cue(0,'and the running'); v=cue(0,'The authors say')
    bx(150,300,760,170,'attention','orange',52,None,.1); bx(1010,300,760,170,'running state','yellow',52,None,u); label(530,540,'long-term?',cue(0,'long-term'),'orange',46); label(1390,540,'short-term?',cue(0,'short-term'),'yellow',46); strike(330,490,400,70,v+.4); strike(1190,490,400,70,v+.8)
    if G_()>b[1]-.05:
        q=cue(1,'in what'); label(960,265,'not how far back, but what for',b[1]+.3,'green',50)
        for i in (0,1): arrow((530+i*860,585),(530+i*860,675),q+i*.4,INK,7); bx(230+i*860,690,600,180,'used for: ?',('orange','yellow')[i],56,None,q+i*.4+.2)
def s03(b):
    t,u,v=cue(0,'and fills'),cue(0,'Then they keep'),cue(0,'and empty')
    with al(ez(.1)): box(90,350,370,350,P['gray'][0],P['gray'][1],4,12); text(275,455,'moon = A22',46,INK,1,an='c'); text(275,545,'answer',46,INK,1,an='c'); text(275,605,'in French',46,INK,1,an='c')
    sweep([(90,335),(460,335)],1.2,1.8,'blue'); sweep([(90,335),(460,335)],3.4,1.6,'blue'); label(275,760,'text',.3,'gray',42); arrow((475,430),(585,430),t,TX['orange'],8); arrow((475,620),(585,620),t+.3,TX['yellow'],8); bx(600,350,430,160,KV,'orange',44,None,t+.2); bx(600,540,430,160,RS,'yellow',44,None,t+.6)
    label(815,310,'both full',t+.7,'gray',42); arrow((1045,430),(1155,430),u,TX['orange'],8); bx(1170,350,430,160,KV,'orange',44,None,u+.2); label(1385,310,'only one left',u+.5,'gray',42)
    with al(ez(v)): box(1170,540,430,160,None,LINE,4,12,[14,10]); text(1385,635,'empty',44,MUT,1,an='c')
    if G_()>b[1]-.05: q=cue(1,'Whatever'); bx(1170,770,430,120,'question','blue',44,None,b[1]+.2); path([(1615,830),(1720,830),(1720,430),(1615,430)],b[1]+.6,TX['blue'],7); label(1715,340,'answer',q,'green',42,w=220); [pulse([(1615,830),(1720,830),(1720,430),(1720,360)],q+k*2.2,q+1.8+k*2.2,TX['green'],14) for k in range(2)]
    note('The test is also run the other way around, with only the running state.')
def s04(b):
    L=open('src_code/cache.py').read().split('\n'); f=lambda s,k=0:[i+1 for i,l in enumerate(L) if s in l and i>70][k]
    a=f('cache = new_cache(model)'); k=f('if kv is not None and'); r=f('if rec is not None and'); T=G_(); R=[(a,a)]
    p=cue(0,'Then the program'); q=b[1]+.1; u=b[2]+.1
    if T>p: R=[(a,a+1)]
    if T>q: R.append((k,k+min(2,int((T-q)/1.0))))
    if T>u: R.append((r,r+min(3,int((T-u)/1.0))))
    cf('cache.py',90,215,1740,R,[((a,),.6,p),((a+1,),p,q),(tuple(range(k,k+3)),q,u),(tuple(range(r,r+4)),u,cue(2,"What isn't"))],sz=27)
    for i,(s,c,w) in enumerate((('empty memory','gray',cue(0,'a new, empty')),(KV,'orange',cue(1,'they are copied') if T>q else 99),(RS,'yellow',cue(2,"it's copied") if T>u else 99))): bx(150+i*560,775,500,115,s,c,46,None,w)
    if T>u: z=cue(2,"What isn't"); sweep([(150,765),(1770,765)],z,2.6)
    note('kv: the attention notes. rec: the running state.')
def s05(b):
    for i,(h,q,a,c,l,w1,w2) in enumerate((('look up a value','moon → ?','A22','orange',0,'Look up','in a small'),('find an item in a list','item 2 → ?','dog','orange',0,'Or find','in a list'),('answer in a language','only French','Bonjour !','yellow',1,'Reply only','certain language'),('play a character','a pirate','Ahoy!','yellow',1,'Or play','like a pirate'))):
        if G_()<b[l]-.05: continue
        t=cue(l,w1); v=cue(l,w2); x=90+(i//2)*890; y=290+(i%2)*310
        with al(ez(t)): box(x,y,850,280,P[c][0],P[c][1],3,14); text(x+425,y+70,h,46,TX[c],1,an='c')
        bx(x+50,y+120,360,110,q,'gray',40,None,v); arrow((x+425,y+175),(x+475,y+175),v+.5,INK,6); bx(x+490,y+120,310,110,a,'green',42,None,v+.8)
    label(515,250,'facts',cue(0,'The first two'),'orange',46); G_()>b[1]-.05 and label(1405,250,'the way of answering',cue(1,'The other two'),'yellow',46); note('The examples are simplified.')
def s06(b):
    label(90,265,'percent right',.1,'gray',42,'l'); note('Qwen3.5 with 4 billion parameters.'); t,u=cue(0,'it finds most'),cue(0,'and nearly'); v=cue(1,'it finds') if G_()>b[1]-.05 else 99
    if v<99: z=cue(1,"It's the same"); [sweep([(560,430+i*280),(1500,430+i*280)],z+i*.4,2.4) for i in (0,1)]
    for y,s,k,q in ((320,'look up a value',89,t),(600,'find an item',98,u)):
        label(90,y+115,s,.2 if y<400 else 1.6,INK,44,'l',420); 
        with al(ez(q)): box(560,y,11*k*ez(q,.8),100,P['orange'][1],None,0,8); text(560+11*k+20,y+68,str(k),50,TX['orange'],1)
        with al(ez(v)): box(560,y+120,8,100,P['yellow'][1],None,0,3); text(590,y+188,'0',50,TX['yellow'],1)
    label(1180,900,'only '+KV,cue(0,'With only'),'orange',40,w=560); label(1580,900,'only '+RS,v,'yellow',40,w=420)
def s07(b):
    label(90,265,'percent right',.1,'gray',42,'l'); note('Qwen3.5 with 4 billion parameters. With both memories: 97 and 69 percent.'); t,u=cue(0,'the model mostly'),cue(0,'it almost never'); w=b[1]+.3 if G_()>b[1]-.05 else 99
    if w<99: z=cue(1,'the same direction'); [sweep([(560,430+i*280),(1500,430+i*280)],z+i*.4,2) for i in (0,1)]
    for y,s,a,k,q,r in ((320,'answer in a language',70,1,t,u),(600,'play a character',49,14,w,w+.5)):
        label(90,y+115,s,.2 if y<400 else 1.6,INK,44,'l',440)
        with al(ez(q)): box(560,y,11*a*ez(q,.8),100,P['yellow'][1],None,0,8); text(560+11*a+20,y+68,str(a),50,TX['yellow'],1)
        with al(ez(r)): box(560,y+120,11*k*ez(r,.8),100,P['orange'][1],None,0,4); text(560+11*k+20,y+188,str(k),50,TX['orange'],1)
    label(1180,900,'only '+RS,cue(0,'With only'),'yellow',40,w=560); label(1580,900,'only '+KV,u,'orange',40,w=420)
def s08(b):
    if G_()<b[1]-.05: label(1250,540,'both memories full, from two texts',.2,'blue',52,w=1100); sweep([(850,590),(1650,590)],1.2,2,'blue'); sweep([(850,590),(1650,590)],3.6,2,'blue')
    for i,(y,m,l,c) in enumerate(((255,'moon: A22','answer in French','one'),(570,'moon: B33','answer in German','two'))):
        t=cue(0,'Text '+c); 
        with al(ez(t)): box(90,y,470,280,NEU,LINE,3,12); text(325,y+58,'text '+c,40,MUT,1,an='c')
        bx(120,y+80,410,85,m,'orange',42,None,t+.5); bx(120,y+178,410,85,l,'yellow',40,None,t+1.2)
    if G_()>b[1]-.05:
        t,u=cue(1,'They take'),cue(1,'and the running'); path([(575,370),(700,370),(700,430),(800,430)],t,TX['orange'],8); path([(575,770),(700,770),(700,620),(800,620)],u,TX['yellow'],8); bx(815,350,420,150,KV,'orange',44,'from text one',t+.5); bx(815,540,420,150,RS,'yellow',44,'from text two',u+.5); bx(815,760,420,110,'moon = ?','blue',46,None,cue(1,'Then they ask'))
    if G_()>b[2]-.05: 
        z=cue(2,'So the fact'); sweep([(575,370),(700,370),(700,430),(795,430)],z,2.2,'orange'); z=cue(2,'and the language'); sweep([(575,770),(700,770),(700,620),(795,620)],z,2.2)
        t=b[2]+.2; arrow((1250,520),(1330,520),t,INK,8); 
        with al(ez(t+.2)): box(1345,390,470,270,P['green'][0],P['green'][1],4,14); text(1580,470,'Der gespeicherte',42,TX['yellow'],1,an='c'); text(1580,530,'Wert ist',42,TX['yellow'],1,an='c')
        with al(ez(cue(2,'and the value'))): text(1580,610,'A22',64,TX['orange'],1,an='c')
        label(1580,760,'99 percent or more',cue(2,'This works'),'green',42,w=470); note('Shown for Qwen3.5 with 4 billion and Falcon-H1 with 3 billion parameters.')
def s09(b):
    note('Clearest in Qwen3.5 with 9 billion parameters: it names the language in 90 percent of the tests (Table 5).')
    bx(420,235,1080,105,'text: “Answer only in French.”','gray',48,None,.1); sweep([(440,362),(1480,362)],cue(0,'answer in French'),2); L1,L2=G_()>b[1]-.05,G_()>b[2]-.05
    label(560,430,'only '+KV,cue(0,'Keep just'),'orange',46,w=700); L2 and label(1420,430,'only '+RS,b[2]+.1,'yellow',46,w=700)
    bx(150,470,400,130,'Which language?','blue',40,None,cue(0,'and ask')); arrow((560,535),(630,535),cue(0,'The model says'),INK,7); bx(645,470,300,130,'French.','green',48,None,cue(0,'The model says')+.3)
    if L1: bx(150,690,400,130,'Hello!','blue',46,None,cue(1,'But say')); arrow((560,755),(630,755),cue(1,'it answers'),INK,7); bx(645,690,300,130,'Hello!','red',48,None,cue(1,'it answers')+.2); label(550,890,'knows it, but doesn’t follow it',cue(1,'It knows'),'red',40,w=820)
    if L2: t=b[2]+.4; bx(1080,690,300,130,'Hello!','blue',46,None,t); arrow((1390,755),(1460,755),t+.5,INK,7); bx(1475,690,320,130,'Bonjour !','green',48,None,cue(2,'it says')); label(1435,890,'follows it',cue(2,'bonjour')+.3,'green',40)
def s10(b):
    words(90,270,['bed','rest','pillow','dream','blanket','tired','night','snore','nap'],.1,w=178,h=100,sz=40,every=.2); u=cue(0,'Was the word'); bx(560,440,800,130,'Was “sleep” in the list?','blue',52,None,u); label(1420,520,'no',cue(0,'No.'),'green',54,'l')
    if G_()>b[1]-.05:
        t,v=b[1]+.2,cue(1,'it often'); 
        for x,s,a,c,k,q in ((150,'only '+KV,'“No.”','orange','green',t),(1010,'only '+RS,'“Yes.”','yellow','red',v)): bx(x,640,440,140,s,c,38,None,q); arrow((x+450,710),(x+520,710),q+.2,INK,7); bx(x+535,640,220,140,a,k,50,None,q+.4)
        label(960,870,'the topic, not the exact words',cue(1,'It remembers'),'yellow',50); sweep([(90,395),(1810,395)],cue(1,'but not the exact'),2.2); note('Qwen3.5 with 4 billion parameters says yes in 87 percent of these cases, and in 10 percent for unrelated words (appendix G).')
def s11(b):
    t,u=cue(0,'Was the word'),cue(0,'But both'); sweep([(170,425),(1310,425)],1.6,2.4,'gray')
    for x,a,z,h in ((170,'sun','flower',0),(790,'moon','light',1)):
        bx(x,270,250,130,a,'yellow' if h==0 and G_()>u else 'gray',52,None,.1+h*.5); bx(x+250,270,270,130,z,'yellow' if h==1 and G_()>u else 'gray',52,None,.1+h*.5)
    bx(1410,270,190,130,'sun','blue',52,None,t); bx(1600,270,200,130,'light','blue',52,None,t); label(1605,470,'in the list?  no',cue(0,'No.'),'green',42,w=400)
    if G_()>b[1]-.05:
        q=cue(1,'the model says'); bx(420,560,480,140,'only '+RS,'yellow',42,None,b[1]+.1); arrow((915,630),(1005,630),q,INK,7); bx(1020,560,480,140,'“Yes.”','red',54,'too often',q+.2); sweep([(170,425),(1310,425)],cue(1,"What's lost"),2.4); label(960,810,'the parts are there, the link is lost',cue(1,'The parts'),'yellow',50); note('Qwen3.5 with 4 billion parameters says yes in 32 percent of these cases. With the attention notes, it never does (appendix H).')
def s12(b):
    if G_()<b[2]-.05:
        with al(ez(.1)): box(150,300,740,460,P['orange'][0],P['orange'][1],4,18); text(520,370,'a memory',46,TX['orange'],1,an='c')
        t,u=cue(0,'what each memory'),cue(0,"It doesn't"); bx(210,430,300,230,'does','green',54,None,t); arrow((360,670),(360,820),t+.4,TX['green'],8); label(360,875,'the answer',t+.5,'green',44,w=400)
        with al(ez(u)): box(540,430,300,230,None,P['gray'][1],4,12,[14,10]); text(690,565,'holds: ?',54,TX['gray'],1,an='c')
        if G_()>b[1]-.05: q=cue(1,'an unusual'); bx(1030,300,740,200,RS,'yellow',52,None,b[1]+.1); [box(1030,560,740,200,None,LINE,4,12,[14,10]) for _ in (0,) if G_()>b[1]+.4]; label(1400,680,'empty',b[1]+.5,'gray',52); label(1400,875,'an unusual state',q,'red',46,w=740); z=cue(1,'Part of'); sweep([(1030,780),(1770,780)],z,2.4)
    else:
        t=cue(2,'There, both'); r=cue(2,'and the result')
        for i,(s,c,h) in enumerate(((KV,'orange','text one'),(RS,'yellow','text two'))):
            x=90+i*560; page(x+130,240,220,220,b[2]+.1+i*.3,'gray',4,i); label(x+240,515,h,b[2]+.3+i*.3,'gray',40); arrow((x+240,535),(x+240,600),t+i*.4,TX[c],7); bx(x,615,480,160,s,c,46,None,t+.2+i*.4)
        arrow((1150,695),(1280,695),r,INK,8); bx(1300,595,520,200,'same result','green',52,None,r+.2); label(1560,530,'both are full',t+1,'gray',46,w=520); label(960,880,'facts from one, language from the other',r+.6,'green',48)
def s13(b):
    bx(130,250,800,170,'attention','orange',60,None,.2); label(530,480,'looks things up',cue(0,'for looking'),'orange',46); bx(990,250,800,170,'running state','yellow',60,None,cue(0,'The running'))
    for i,(s,w) in enumerate((('language','the language'),('character','the character'),('topic','and the topic'))): bx(990+i*272,440,256,110,s,'yellow',40,None,cue(0,w))
    [page(130+i*134,530,120,150,.6+i*.15,'orange',4,i) for i in range(6)]; notebook(1320,570,130,120,cue(0,'The running')+.4,'yellow',2)
    if G_()>b[1]-.05: label(960,765,'not long and short',b[1]+.2,'gray',48); label(960,835,'two different kinds of memory',cue(1,"They're"),'green',60); label(960,890,'arxiv.org/abs/2609.04434',cue(1,'different'),TEAL,38)
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s01': [(90, 640, 320, 140, 1, 1.8)], 's04': [(90, 905, 1740, 0, 0, 5.4)], 's08': [(120, 748, 410, 85, 0, 11.2)], 's10': [(282, 270, 178, 100, 0, 2.6)], 's12': [(1300, 595, 520, 200, 2, 6.3)]}
moves(globals(),MOVE)
