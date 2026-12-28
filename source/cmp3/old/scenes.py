import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/skill3/paper-to-video/scripts')
from more import *
color('green','#24380F','#76A92B','#B5DD74'); color('purple','#33284F','#8A6BD1','#C8B5F5'); color('blue','#17304F','#3F86C9','#93C6F5')   # green Nemotron, purple Qwen4, blue Muse Glimmer
CH=['The problem','Nemotron','Qwen4','Muse Glimmer','Side by side','Training','Results']
kit.SEC={0:'#DDE1E8',1:TX['green'],2:TX['purple'],3:TX['blue'],4:TX['yellow'],5:TX['orange'],6:TX['pink']}; kit.FIGPRE='Source: '
META={'s00':(-1,'','Title'),'s01':(0,'The problem','Looking back gets expensive'),'s02':(1,'Nemotron 3 Nano','A running summary'),'s03':(2,'Qwen4-35B-A3B','Rewrite, then look things up'),'s04':(3,'Muse Glimmer 30B','A short window'),'s05':(4,'Side by side','Finding something from long ago'),'s06':(4,'Side by side','How much of the model works'),'s07':(5,'Training','How they learned'),'s08':(6,'Results','The same tests for all three'),'s09':(6,'Results','Speed'),'s10':(6,'Summary','In short')}
FIG={'s02':'arXiv 2512.20848','s03':'Qwen model card','s04':'arXiv 2610.24628','s07':'the reports and the model card','s08':'Artificial Analysis','s09':'S. Raschka'}
G_=lambda:kit.G.T
N3=(('Nemotron','green'),('Qwen4','purple'),('Muse Glimmer','blue'))
def s00(b):
    title_slide(b[0],['Three ways to','remember a long','conversation'],['Nemotron, Qwen4 and Muse Glimmer compared'],'NVIDIA, Alibaba, Meta','December 2025 to December 2026',[('Paper','arxiv.org/abs/2512.20848   ·   arxiv.org/abs/2610.24628'),('Model','huggingface.co/Qwen/Qwen4-35B-A3B')])
    for i,((s,c),d) in enumerate(zip(N3,('a summary','a memory it can rewrite','a short window'))): bx(1370,240+i*150,430,130,s,c,42,d,-9)
def s01(b):
    if G_()<b[1]-.05:
        t,u=cue(0,'every new'),cue(0,'each layer'); X=words(120,360,[f'w{i+1}' for i in range(10)],.1,w=154,h=90)
        for i in range(9): path([(X[9],350),(X[9]-10,300-i*8),(X[i]+10,300-i*8),(X[i],350)],t+.2+i*.08,TX['yellow'],3)
        for i in range(10):
            for k in range(4):
                with al(ez(u+i*.12+k*.03)): box(X[i]-60,560+k*62,120,50,P['orange'][0],P['orange'][1],3,6)
        label(960,540,'notes, in every layer',u,'orange',42); label(960,870,'the store grows with the text',cue(0,'So the store'),'orange',46)
    else:
        t,u=cue(1,'Most layers'),cue(1,'and only')
        for i in range(12): a=i%4==3; bx(130+i*140,360,125,220,'','yellow' if a else 'gray',30,None,(u if a else t)+i*.05)
        label(620,680,'most layers: something cheap',t+.4,'gray',46,w=900); label(1390,680,'a few: look back over everything',u+.4,'yellow',46,w=760); label(960,280,'the same basic idea',b[1]+.1,'gray',44)
def stack3(n,m,c,lit,t,u):
    "n layers in a row, those in lit are attention layers"
    w=1700/n
    for i in range(n):
        a=i in lit
        with al(ez((u if a else t)+i*.03)): box(110+i*w,280,w-6,150,P['yellow' if a else c][1 if a else 0],P['yellow' if a else c][1],3,5)
def s02(b):
    u=b[1]+.1 if G_()>b[1]-.05 else 99; t=cue(0,'23 layers'); stack3(29,0,'green',(4,9,14,18,22,27),.2,u); label(110,480,'23 layers with a running summary',t,'green',42,'l'); 
    for i in range(5): bx(130+i*345,560,280,140,'summary','green',44,'the same size',cue(0,'a memory of')+i*.35); i and arrow((130+(i-1)*345+288,630),(122+i*345,630),cue(0,'a memory of')+i*.35,TX['green'],7)
    label(960,810,'6 layers with attention: exact words from far back',u+.4,'yellow',48); note('The order of the layers is a sketch. The model also has 23 layers with experts, which are not shown.')
def s03(b):
    t,u,v=cue(0,'Three of them'),cue(0,'but it can'),b[1]+.1 if G_()>b[1]-.05 else 99
    for i in range(4): bx(130+i*400,270,370,140,'Gated DeltaNet' if i<3 else 'sparse attention','purple' if i<3 else 'yellow',42,None,(t+i*.2) if i<3 else v)
    label(1785,357,'× 10',cue(0,'It repeats'),'gray',48)
    if v>98: bx(330,560,500,140,'cup: on the table','gray',46,None,cue(0,"That's also")); arrow((845,630),(1035,630),u,TX['purple'],8); strike(330,560,500,140,u+.4); bx(1050,560,500,140,'cup: on the shelf','purple',46,None,u+.4); label(960,800,'replace old facts with new ones',u+.6,'purple',46); note('An example.')
    else:
        w=cue(1,'A small helper')
        for i in range(48): recolor(130+(i%24)*70,520+(i//24)*100,60,84,'','gray','yellow',b[1]+.2+i*.01,w+.5 if i in(5,6,17,30,31,44) else 999,24)
        label(960,800,'the helper picks at most 2,048 tokens',w+.6,'yellow',48)
def s04(b):
    u=b[1]+.1 if G_()>b[1]-.05 else 99; t=cue(0,'39 of'); stack3(52,0,'blue',tuple(range(3,52,4)),.2,u); label(110,490,'39 layers with a short window',t,'blue',42,'l')
    for i in range(24):
        last=i>=20
        with al(ez(.4+i*.02)): box(130+i*70,590,60,90,P['blue'][1] if last and G_()>t+.8 else '#262D36','#7C8696',2,6)
    label(1670,740,'last 2,048 tokens',t+1,'blue',40,w=360)
    with al(ez(u+.3)): box(120,575,1685,120,None,TX['yellow'],6,10)
    label(820,810,'13 layers look at the whole text',u+.5,'yellow',48,w=1200)
def s05(b):
    T=[b[1]+.1,cue(1,'Qwen 4 has'),cue(1,'In Glimmer')]
    label(330,265,'two hours ago',.3,'red',38); label(1500,265,'now',.5,'gray',38)
    for r,(s,c) in enumerate(N3):
        y=300+r*195; label(74,y+64,s,.2+r*.1,c,38,'l',250)
        for i in range(17):
            hot=i==1; lit=(r==1 and i in(1,6,12)) or (r==2 and i>=14); q=T[r]+.3 if G_()>b[1]-.05 else 999
            recolor(330+i*72,y,62,90,'','red' if hot else 'gray',('yellow' if r==1 else 'blue') if lit and not hot else 'red' if hot else 'gray',.2+i*.02,q if lit else 999,24)
        if G_()>b[1]-.05:
            if r==0: bx(1580,y,250,90,'summary','green',38,None,T[0]); 
            if r==1: bx(1580,y,250,90,'helper','purple',38,None,T[1])
            if r==2: bx(1580,y,250,90,'window','blue',38,None,T[2])
            line([(1540,y+120),(360,y+120),(360,y+97)],TX['yellow'],6,ez(T[r]+.7,.9),True); label(960,y+162,('6 layers can look it up','fetches the parts that look relevant','13 layers can still read everything')[r],T[r]+.9,'yellow',34)
def s06(b):
    t,u,v=cue(0,'Nemotron and'),cue(0,'So only'),b[1]+.2 if G_()>b[1]-.05 else 99
    for r,(s,c) in enumerate(N3):
        y=270+r*205; label(90,y+90,s,.1+r*.1,c,46,'l',400); R=random.Random(r)
        n=60; lit=set(R.sample(range(n),6)) if r<2 else set(range(n)); q=t+r*.4 if r<2 else v
        for i in range(n):
            with al(ez(.2+i*.005)): box(500+(i%20)*48,y+(i//20)*52,42,46,P[c][0],P[c][1],2,5)
            if i in lit:
                with al(ez(q+(i%20)*.03)): box(500+(i%20)*48,y+(i//20)*52,42,46,P[c][1],None,0,5)
        label(1500,y+95,('about 3 billion','about 3 billion','about 30 billion')[r],u if r<2 else v+.6,c,44,'l',330)
    label(1660,250,'active',u,'gray',38); note('Each square stands for a part of the model.')
def s07(b):
    R=[(('read text','25 trillion tokens'),('worked examples','18 million'),('rewards','')),None,(('copy a larger model','Muse Spark'),('practice with tools',''))]
    T=[[cue(0,'Nemotron read'),cue(0,'Then it learned'),cue(0,'and then from')],None,[cue(1,'Glimmer first'),cue(1,'After that')]]
    for r,(s,c) in enumerate((N3[0],N3[2],N3[1])):
        y=270+r*210; label(90,y+90,s,.1+r*.1,c,44,'l',320); k=(0,2,1)[r]
        if k==1: bx(430,y,1370,150,'the model card doesn’t describe it','gray',44,None,cue(1,'For Qwen')); continue
        for i,(a,d) in enumerate(R[k]): w=430; bx(430+i*470,y,w,150,a,c,42,d or None,T[k][i]); i and arrow((430+(i-1)*470+w+6,y+75),(424+i*470,y+75),T[k][i],INK,6)
def s08(b):
    label(90,265,'overall score',.1,'gray',44,'l'); hbars([('Glimmer 1.5',34,'blue',cue(0,'The newest Glimmer'),'34'),('Qwen4',25,'purple',cue(0,'Qwen 4 gets'),'25'),('Nemotron 3.5 Lightning',6,'green',cue(0,'and the newest'),'6'),('Glimmer 1.0',6,'gray',b[1]+.3 if G_()>b[1]-.05 else 99,'6')],y=310,x=620,W=950,h=112,gap=145,mx=36)
    if G_()>b[1]-.05: label(1330,820,'same layers, new training',cue(1,'So most'),'yellow',44,w=900)
    note('Intelligence Index, version 5.0.2.')
def s09(b): label(90,265,'tokens a second',.1,'gray',44,'l'); hbars([('Qwen4',55,'purple',cue(0,'Qwen 4 writes'),'55'),('Glimmer 1.5',12,'blue',cue(0,'and Glimmer'),'12')],y=340,x=430,W=1150,h=170,gap=240,size=48,vsize=60); label(960,870,'fewer parameters for each word',cue(0,'That fits'),'yellow',46); note('On a DGX Spark, with both models shrunk to 4 bits.')
def s10(b):
    for i,((s,c),d,w) in enumerate(zip(N3,('keeps a summary','rewrites its memory, looks up what matters','uses a short window'),('Nemotron keeps','Qwen 4 can','And Glimmer'))): bx(260,240+i*180,1400,155,s,c,54,d,cue(0,w))
    label(960,860,'all keep a few layers that can look far back',cue(1,'All of them'),'yellow',48) if G_()>b[1]-.05 else label(960,860,'three models, one problem',.1,'gray',44)
