from kit import *
def tile(k,x,y,w,h,lab,col,dark,al):
    k.box(x,y,w,h,col[2] if dark else col[0],col[2] if dark else col[1],al,8)
    if lab: k.text(x+w/2,y+h/2+9,lab,25,'#FFFFFF' if dark else col[2],al,1,'c',w-14)
def title(k):
    k.text(960,235,'Three ways to remember',84,INK,1,2,'c'); k.text(960,300,'Nemotron, Qwen4 and Muse Glimmer compared',38,MUT,1,0,'c')
    for i,(c,n,a,b,u,u2) in enumerate([(N,'Nemotron 3 Nano','23 Mamba-2','6 global attention','“Nemotron 3 Nano” technical report','arxiv.org/abs/2512.20848'),
        (Q,'Qwen4-35B-A3B','30 Gated DeltaNet','10 sparse attention','Qwen4-35B-A3B model card','huggingface.co/Qwen/Qwen4-35B-A3B'),
        (M,'Muse Glimmer 30B','39 sliding-window','13 global attention','“Muse Glimmer 30B” technical report','arxiv.org/abs/2610.24628')]):
        x=100+i*585; al=k.a(0,.4+i*.5); k.box(x,380,550,460,c[0],c[1],al,20,3)
        k.text(x+275,455,n,44,c[2],al,2,'c'); 
        k.box(x+40,495,470,75,'#FFFFFF',c[1],al); k.text(x+275,544,a,32,c[2],al,1,'c')
        k.box(x+40,590,470,75,c[2],None,al); k.text(x+275,639,b,32,'#FFFFFF',al,1,'c')
        k.text(x+275,745,u,24,INK,al,0,'c',500); k.text(x+275,785,u2,23,c[2],al,1,'c',500)
def problem(k):
    k.head('The problem: looking back gets expensive')
    n=12; s=k.a(1,.3,5) if k.t>k.L[1] else 0; al=k.a(0,.2)
    for i in range(n):
        x=120+i*100; k.box(x,235,84,64,NEU,LINE,al,8); k.text(x+42,277,f't{i+1}',26,MUT,al,1,'c')
    for i in range(n-1):
        p=k.a(0,1+i*.12)
        c=k.c
        if p>0:
            x0=120+(n-1)*100+42;x1=120+i*100+42; k.src('#C77B30',p*.8); c.set_line_width(3); c.move_to(x0,235); c.curve_to(x0,235-60*p,x1,235-60*p,x1,235) if 0 else None; c.new_path()
            c.move_to(x0,299); c.curve_to(x0,299+30+(n-i)*8,x1,299+30+(n-i)*8,x1,302); c.stroke()
    k.text(1340,262,'newest token',28,'#A35E17',al,1); k.text(1340,298,'reads all the others',28,'#A35E17',al)
    al=k.a(1)
    k.text(120,505,'KV cache: one note per token, per layer',32,INK,al,1)
    for i in range(n):
        b=min(1,max(0,s*n-i))
        for j in range(4): k.box(120+i*100,535+j*36,84,30,'#FFE1BF','#D99A45',b*al,5,1.5)
    k.text(1340,590,'keeps growing',28,'#A35E17',al*s,1); k.text(1340,628,'as the text gets longer',28,'#A35E17',al*s)
    al=k.a(2,1.5)
    k.box(120,745,1100,150,NEU,None,al); 
    for i in range(16):
        d=i%4==3; k.box(150+i*42,785,34,70,'#5B5762' if d else '#FFFFFF','#5B5762',al,5)
    k.text(850,812,'light: cheap, fixed-size memory',27,INK,al,0,'l',350); k.text(850,850,'dark: looks back over the text',27,INK,al,0,'l',350)
def nemo(k):
    k.head('Nemotron 3 Nano: running summaries','Source: arXiv 2512.20848',N[2])
    al=k.a(0,.3); k.text(100,190,'NVIDIA  ·  52 layers  ·  text in, text out',30,MUT,al)
    seq=[]; att={5,10,15,19,23,27}
    a=[k.a(1,.2),k.a(2,.2),k.a(3,.2)]
    # 29 mixing columns, 23 followed by moe
    for i in range(29):
        x=100+i*59.5; d=i in att
        k.box(x,235,52,110,N[2] if d else N[0],N[2] if d else N[1],a[1] if d else a[0],7)
        k.text(x+26,300,'A' if d else 'M',26,'#FFFFFF' if d else N[2],a[1] if d else a[0],1,'c')
        if not d: k.box(x,360,52,60,'#FFF1D6','#D99A45',a[2],7); k.text(x+26,399,'E',24,'#8A5A10',a[2],1,'c')
    k.text(1820,465,'Layer counts are exact; the order is simplified',22,MUT,a[2],0,'r')
    for i,(h,t1,t2,f,s,tc,ai) in enumerate([('23 × Mamba-2','Keeps one running summary','of fixed size',N[0],N[1],N[2],a[0]),('6 × attention','Looks back at the exact','earlier tokens',N[2],N[2],'#FFFFFF',a[1]),('23 × experts','128 experts per layer,','6 used per token','#FFF1D6','#D99A45','#8A5A10',a[2])]):
        x=100+i*585; k.box(x,500,550,190,f,s,ai); k.text(x+275,560,h,38,tc,ai,2,'c'); k.text(x+275,612,t1,28,tc,ai,0,'c'); k.text(x+275,650,t2,28,tc,ai,0,'c')
    al=k.a(4); k.text(100,765,'Parameters used per token',28,INK,al,1); k.box(100,790,1720,60,NEU,LINE,al,8); k.box(100,790,1720*.101*max(k.a(4,.4,1),.01),60,N[2],None,al,8)
    k.text(290+20,831,'3.2B of 31.6B',28,N[2],al,1)
def qwen(k):
    k.head('Qwen4-35B-A3B: rewrite, then look things up','Source: Qwen model card',Q[2])
    al=k.a(0,.3); k.text(100,190,'Alibaba  ·  40 layers  ·  text, images and video in',30,MUT,al)
    k.box(100,225,1720,225,None,Q[1],al,16); k.text(1795,430,'× 10',44,Q[2],al,2,'r')
    for i in range(4):
        d=i==3; ai=k.a(2,.2) if d else k.a(1,.2+i*.2); e=k.a(3,.2); x=130+i*395
        k.box(x,265,215,140,Q[2] if d else Q[0],Q[2] if d else Q[1],ai); c='#FFFFFF' if d else Q[2]
        k.text(x+107,328,'Sparse' if d else 'Gated',30,c,ai,1,'c'); k.text(x+107,366,'attention' if d else 'DeltaNet',30,c,ai,1,'c')
        k.box(x+235,290,125,90,'#FFF1D6','#D99A45',e); k.text(x+297,344,'experts',26,'#8A5A10',e,1,'c')
    al=k.a(1,.8); k.box(100,490,550,250,Q[0],Q[1],al); k.text(130,540,'Fixed-size memory, with rewriting',30,Q[2],al,1,'l',490)
    p=k.a(1,3.8,.8); k.text(130,605,'cup is on: table',30,MUT if p>.1 else INK,al); 
    if p>0: k.line(130,595,365,595,BAD,1,4,p=p); k.text(130,665,'cup is on: shelf',30,Q[2],p,1)
    al=k.a(2,.8); k.box(685,490,550,250,Q[2],None,al); k.text(715,540,'Indexer picks up to 2,048 tokens',30,'#FFFFFF',al,1,'l',490)
    pick={3,4,11,17,18,25}
    for i in range(30):
        x=715+(i%10)*49;y=570+(i//10)*50; hit=i in pick; h=k.a(2,2.4) if hit else 0
        k.box(x,y,40,40,'#FFD58A' if h>.5 else '#7E63AE',None,al,5)
    al=k.a(3,.8); k.box(1270,490,550,250,'#FFF1D6','#D99A45',al); k.text(1300,540,'256 experts, 8 per token',30,'#8A5A10',al,1)
    for i in range(48): k.box(1300+(i%16)*31,575+(i//16)*46,25,34,'#D99A45' if i in(5,20) else '#FFFFFF','#D99A45',al,4,1.5)
    al=k.a(3,4); k.text(100,800,'Parameters used per token',28,INK,al,1); k.box(100,820,1720,60,NEU,LINE,al,8); k.box(100,820,1720*.086,60,Q[2],None,al,8); k.text(270,861,'about 3B of 35B, plus a 20B word-pair table that can stay in normal memory or on disk',28,Q[2],al,1)
def muse(k):
    k.head('Muse Glimmer: short window, wide checks','Source: arXiv 2610.24628',M[2])
    al=k.a(0,.3); k.text(100,190,'Meta  ·  52 layers  ·  text and images in (1.5 adds video)',30,MUT,al)
    for i in range(52):
        d=i%4==3; ai=k.a(2,.2+i*.02) if d else k.a(1,.2+i*.02); x=100+i*33.1
        k.box(x,230,27,100,M[2] if d else M[0],M[2] if d else M[1],ai,5,2)
    k.text(100,372,'39 sliding-window layers',28,M[1],k.a(1),1); k.text(1820,372,'13 global layers',28,M[2],k.a(2),1,'r')
    al=k.a(1,.8); k.text(100,455,'Window layer',30,INK,al,1); 
    for i in range(40):
        s=i>=34; k.box(360+i*36.5,425,31,46,M[1] if s else NEU,M[1] if s else LINE,al,4,1.5)
    k.text(1820,510,'sees the last 2,048 tokens',26,M[2],al,0,'r')
    al=k.a(2,.8); k.text(100,590,'Global layer',30,INK,al,1); p=k.a(2,1,1.5)
    for i in range(40): s=(39-i)/40<p; k.box(360+i*36.5,560,31,46,M[2] if s else NEU,M[2] if s else LINE,al,4,1.5)
    k.text(1820,645,'sees everything',26,M[2],al,0,'r')
    al=k.a(3); k.text(100,730,'Parameters used per token',28,INK,al,1); k.box(100,755,1720,64,NEU,LINE,al,8); k.box(100,755,max(20,1720*k.a(3,.6,2)),64,M[2],None,al,8); k.text(130,797,'all of them: about 30B',30,'#FFFFFF',k.a(3,1.5),1)
    k.text(100,880,'Dense: slower per token, but the full model works on each one',30,INK,k.a(3,5),0)
def lookback(k):
    k.head('Finding something from long ago')
    al=k.a(0,.2); k.text(100,195,'“What was the fault two hours ago?”',36,INK,k.a(0,1.5),1)
    rows=[('Nemotron',N,1),('Qwen4',Q,2),('Muse Glimmer',M,3)]
    k.text(330,262,'2 hours ago',24,MUT,al,0); k.text(1500,262,'now',24,MUT,al,0,'r')
    for r,(n,c,li) in enumerate(rows):
        y=290+r*215; ai=k.a(li); base=al
        k.text(100,y+62,n,32,c[2],max(.35*al,ai),2,'l',215)
        for i in range(30):
            f=i==2; x=330+i*39
            hit=False
            if r==1: hit=i in(2,3,12,20,21) and k.a(li,1.5)>.5
            fill='#F3B4AF' if f else NEU
            if r==0 and i<30: 
                pass
            if r==2 and i>=26 and ai>.5: fill=c[1]
            if hit and not f: fill=c[1]
            k.box(x,y+20,33,64,fill,BAD if f else LINE,base,5,2.5 if f else 1.5)
        if r==0:
            k.box(1540,y+15,280,75,c[0],c[1],ai); k.text(1680,y+63,'running summary',28,c[2],ai,1,'c')
            p=k.a(li,2.5,.9); k.line(1500,y+135,424,y+135,c[2],ai,4,False,p); 
            if p>.98: k.line(424,y+137,424,y+92,c[2],1,4,True)
            k.text(930,y+125,'6 attention layers can look up the exact line',26,c[2],k.a(li,3),1,'c')
        if r==1:
            k.box(1540,y+15,280,75,c[2],None,ai); k.text(1680,y+63,'indexer',28,'#FFFFFF',ai,1,'c')
            for j,i in enumerate((2,12,20)):
                x=330+i*39+16; k.line(x,y+128,x,y+92,c[2],k.a(li,1.5+j*.2),4,True)
            k.line(422,y+128,1682,y+128,c[2],k.a(li,1.2),4); k.line(1680,y+92,1680,y+128,c[2],k.a(li,1.2),4)
            k.text(1230,y+165,'reads only the chosen pages',26,c[2],k.a(li,1.5),1,'c')
        if r==2:
            k.text(1540,y+45,'39 layers: last',25,c[1],ai,1); k.text(1540,y+78,'2,048 tokens only',25,c[1],ai,1)
            p=k.a(li,2.8,.9); k.line(1500,y+128,424,y+128,c[2],ai,4,False,p)
            if p>.98: k.line(424,y+130,424,y+92,c[2],1,4,True)
            k.text(930,y+118,'13 global layers read all of it',26,c[2],k.a(li,3.2),1,'c')
def hbar(k,x,y,w,h,v,mx,col,al,p,lab,sz=32):
    k.box(x,y,max(6,w*v/mx*p),h,col,None,al,6); k.text(x+max(6,w*v/mx*p)+16,y+h/2+sz*.36,lab,sz,INK,al,1)
def cache(k):
    k.head('How fast the store grows','Calculated from layer counts, 16-bit values')
    k.text(100,200,'KV cache added per token of text',32,MUT,k.a(0,.3))
    for i,(n,c,v,f) in enumerate([('Nemotron 3 Nano',N,4,'6 attention layers'),('Muse Glimmer',M,13,'13 global layers'),('Qwen4',Q,20,'10 sparse-attention layers')]):
        y=250+i*140; al=k.a(0,.8); k.text(100,y+42,n,34,c[2],al,1); k.text(100,y+80,f,24,MUT,al)
        hbar(k,480,y+10,1150,70,v,52,c[1],k.a(1,.6+i*1.1),k.a(1,.6+i*1.1,.8),f'{v} KB')
    y=700; al=k.a(2); k.text(100,y+42,'Glimmer without',34,MUT,al,1); k.text(100,y+80,'the sliding window',34,MUT,al,1); hbar(k,480,y+18,1150,70,52,52,'#C9C5CE',al,k.a(2,.3,1),'52 KB')
    k.text(100,890,'Nemotron’s figure is my estimate from its published layer sizes.',25,MUT,k.a(1,2))
def history(k):
    k.head('Where they came from')
    x0,x1=420,1780; mon=lambda m:x0+(x1-x0)*m/12.6   # months since Dec 2025
    al=k.a(0,.2)
    for m,l in [(0,'Dec 2025'),(4,'Apr 2026'),(8,'Aug 2026'),(12,'Dec 2026')]:
        k.line(mon(m),240,mon(m),850,LINE,al,2); k.text(mon(m),220,l,26,MUT,al,0,'c')
    def ev(r,m,h,s,c,ai,an='c',dy=0):
        y=330+r*200; k.box(mon(m)-13,y-13,26,26,c[2],None,ai,13); k.text(mon(m)+(22 if an=='l' else -22 if an=='r' else 0),y-34,h,30,c[2],ai,1,an); k.text(mon(m)+(22 if an=='l' else -22 if an=='r' else 0),y+52,s,25,INK,ai,0,an)
    for r,(n,c) in enumerate([('Nemotron',N),('Qwen',Q),('Muse Glimmer',M)]): k.text(100,340+r*200,n,34,c[2],al,2)
    k.line(mon(.5),330,mon(8.35),330,N[1],k.a(0,.5),6,False,k.a(0,.5,2)); ev(0,0.5,'3 Nano','23 Mamba-2 + 6 attention',N,k.a(0,.6),'l'); ev(0,8.35,'3.5 Lightning','same hybrid design',N,k.a(0,4.5),'l')
    a1=k.a(1,.3); k.line(mon(5),530,mon(12.1),530,Q[1],a1,6,False,k.a(1,.5,2)); ev(1,5,'Qwen 3.6 (earlier in 2026)','3 linear : 1 full attention',Q,a1,'l'); ev(1,12.1,'Qwen4','3 linear : 1 sparse',Q,k.a(1,3.5),'r')
    a2=k.a(2,.3); k.line(mon(8.4),730,mon(12.55),730,M[1],a2,6,False,k.a(2,.5,2)); ev(2,8.4,'1.0','39 window + 13 global',M,a2,'r'); ev(2,12.55,'1.5','same layers, new training',M,k.a(2,3.5),'r')
def training(k):
    k.head('How they were trained','Sources: technical reports, model card')
    def row(y,n,c,st,li):
        ai=k.a(li,.1); k.text(100,y+68,n,34,c[2],max(ai,.3*k.a(0)),2,'l',300)
        for j,(h,s) in enumerate(st):
            aj=k.a(li,.6+j*1.6); x=430+j*475; k.box(x,y,430,120,c[0],c[1],aj); k.text(x+215,y+52,h,30,c[2],aj,1,'c',400); k.text(x+215,y+92,s,25,INK,aj,0,'c',400)
            if j: k.line(x-43,y+60,x-5,y+60,c[2],aj,4,True)
    row(230,'Nemotron 3 Nano',N,[('Read text','25 trillion tokens'),('Worked examples','18 million samples'),('Reinforcement learning','many tasks at once')],0)
    row(460,'Glimmer 1.0',M,[('Copy a bigger model','Muse Spark’s predictions'),('Longer, tool-use text','32K to 128K tokens'),('Examples and rewards','teacher scores each token')],1)
    ai=k.a(2,.1); k.text(100,758,'Qwen4',34,Q[2],max(ai,.3*k.a(0)),2); k.box(430,690,1380,120,'#FFFFFF',Q[1],ai); k.text(1120,762,'Recipe not described on the model card I read',30,Q[2],ai,1,'c')
def bench(k):
    k.head('Results: the newest Glimmer leads','Source: Artificial Analysis')
    for p,(ti,sub,mx,vals,li,un) in enumerate([('Intelligence Index v5.0.2','overall score, higher is better',40,[('Glimmer 1.5',M,34),('Qwen4',Q,25),('Nemotron 3.5',N,6)],1,''),('Terminal-Bench 4.1','command-line tasks solved',40,[('Glimmer 1.5',M,34.8),('Qwen4',Q,21.2),('Nemotron 3.5',N,.5)],2,'%')]):
        x=100+p*890; al=k.a(0,.4+p*.3); k.text(x,215,ti,36,INK,al,1); k.text(x,255,sub,26,MUT,al)
        for i,(n,c,v) in enumerate(vals):
            y=290+i*115; k.text(x,y+48,n,29,c[2],al,1); hbar(k,x+215,y+8,480,64,v,mx,c[1],k.a(li,.6+i*1),k.a(li,.6+i*1,.7),f'{v}{un}')
    al=k.a(3); k.box(100,665,1720,235,M[0],M[1],al); k.text(135,718,'Same layers, different training',32,M[2],al,2)
    for i,(n,v) in enumerate([('Glimmer 1.0',6),('Glimmer 1.5',34)]): k.text(135,775+i*68,n,30,M[2],al,1); hbar(k,350,745+i*68,900,48,v,34,M[1] if i else '#A9C6EA',k.a(3,.8+i*.9),k.a(3,.8+i*.9,.8),str(v))
    k.wrap(1400,775,'Benchmark scores don’t prove one layer design is better.',28,390,INK,k.a(3,5))
def speed(k):
    k.head('Speed: experts are quicker','Source: S. Raschka, DGX Spark, 4-bit, 512-token prompt')
    al=k.a(0,.2)
    for p,(ti,a,b,li) in enumerate([('Normal',54.6,11.8,0),('With a draft model guessing ahead',106.7,43.4,1)]):
        y=215+p*245; aa=k.a(li,.3); k.text(100,y,ti,32,INK,aa,1)
        for i,(n,c,v) in enumerate([('Qwen4',Q,a),('Glimmer 1.5',M,b)]): k.text(100,y+68+i*82,n,30,c[2],aa,1); hbar(k,340,y+28+i*82,1100,62,v,110,c[1],k.a(li,.7+i),k.a(li,.7+i,.8),f'{v:.0f} tokens/s')
    al=k.a(2); k.text(100,725,'Tokens written per benchmark task',32,INK,al,1)
    for i,(n,c,v) in enumerate([('Qwen4',Q,205),('Glimmer 1.5',M,66)]): k.text(100,780+i*72,n,30,c[2],al,1); hbar(k,340,747+i*72,1100,52,v,220,c[0] if 0 else c[1],k.a(2,.5+i*.5),k.a(2,.5+i*.5,.8),f'{v}K tokens')
    k.text(1820,905,'Token counts: Artificial Analysis',22,MUT,al,0,'r')
def hardware(k):
    k.head('What you can run them on','4-bit versions')
    X=[595,1015,1435]; al=k.a(0,.2)
    for x,(n,c) in zip(X,[('Nemotron',N),('Qwen4',Q),('Muse Glimmer',M)]): k.box(x,180,385,70,c[2],None,al); k.text(x+192,227,n,32,'#FFFFFF',al,1,'c')
    rows=[('Memory for the model',['about 19 GB','about 22 GB','about 19 GB'],0,1.5,'nnn'),
     ('Jetson Thor, 128 GB',['about 70 tokens/s*','about 75 tokens/s','fits, slower'],1,.4,'ggy'),
     ('24 GB graphics card',['fits','tight, some in RAM','fits fully'],2,.3,'gyg'),
     ('8 GB graphics card',['experts in RAM','experts in RAM','not practical'],3,.3,'ygr')]
    cl={'n':(NEU,INK),'g':('#DDF0E3',OK),'y':('#FFF1D6','#8A5A10'),'r':('#F9DEDC',BAD)}
    for r,(h,v,li,off,cs) in enumerate(rows):
        y=275+r*145; ai=k.a(li,off); k.text(100,y+72,h,34,INK,ai,1)
        for x,t,q in zip(X,v,cs): k.box(x,y,385,120,cl[q][0],None,ai); k.text(x+192,y+71,t,29,cl[q][1],ai,1,'c',360)
    k.text(100,895,'* Nemotron 3 Nano, 14 ms per token. Qwen4 at 8 GB: one report of about 40 tokens/s on an RTX 2070 Super. Thor figures are user reports.',24,MUT,k.a(1,3))
def robot(k):
    k.head('Robotics: the thinking layer','My suggestions, not benchmark results')
    al=k.a(0,.3)
    for i,(h,s,f,st,tc) in enumerate([('Language model','plans, uses tools, checks results · a few decisions per minute','#FFF1D6','#D99A45','#8A5A10'),('Motion planner or learned policy','turns a goal into movement','#FFFFFF',LINE,INK),('Joint control','hundreds of updates per second','#FFFFFF',LINE,INK)]):
        ai=k.a(0,.3+i*.8); y=180+i*105; k.box(360,y,1200,82,f,st,ai); k.text(390,y+52,h,32,tc,ai,1); k.text(1530,y+51,s,25,tc,ai,0,'r',640)
        if i: k.line(960,y-23,960,y-2,MUT,ai,4,True)
    for i,(c,h,w,ls) in enumerate([(Q,'Qwen4','On the robot',['Fast on Thor','Sees images and video','Runs offline','Good for tool calls']),(M,'Glimmer 1.5','At your desk',['MuJoCo scenes and cameras','Debugging training code','Multi-step coding','Sees images and video']),(N,'Nemotron','Behind the scenes',['Long robot logs','Many requests at once','Text only: no camera input'])]):
        x=100+i*585; ai=k.a(i+1,.2); k.box(x,515,550,390,c[0],c[1],ai,18,3); k.text(x+35,575,h,38,c[2],ai,2); k.text(x+515,573,w,27,c[2],ai,0,'r')
        for j,l in enumerate(ls): aj=k.a(i+1,.7+j*.6); k.box(x+38,641+j*62,12,12,c[2],None,aj,6); k.text(x+68,657+j*62,l,29,INK,aj)
def cad(k):
    k.head('CAD: the model writes code that builds the part','Source: text2cad project')
    al=k.a(0,.3); k.box(100,190,760,330,'#25202D',None,al,14)
    for i,l in enumerate(['import cadquery as cq','plate = (cq.Workplane("XY")','  .box(80, 50, 6)','  .faces(">Z").workplane()','  .rect(60, 30, forConstruction=True)','  .vertices().hole(5))']):
        k.font(26,0,1); aa=k.a(0,.6+i*.35)
        if aa>0: k.src('#EDE9F2',aa); k.c.move_to(135,245+i*48); k.c.show_text(l)
    p=k.a(0,3); k.line(880,355,960,355,MUT,p,5,True)
    c=k.c
    def P(x,y,z): return 1365+(x-y)*4.6*.87, 335+(x+y)*4.6*.36-z*4.6
    def poly(pts,f):
        k.src(f,p); c.move_to(*pts[0]); [c.line_to(*q) for q in pts[1:]]; c.close_path(); c.fill_preserve(); k.src('#5B5762',p); c.set_line_width(2.5); c.stroke()
    a,b=40,25
    poly([P(-a,b,6),P(a,b,6),P(a,b,0),P(-a,b,0)],'#B9B4C1'); poly([P(a,b,6),P(a,-b,6),P(a,-b,0),P(a,b,0)],'#A7A1B1'); poly([P(-a,-b,6),P(a,-b,6),P(a,b,6),P(-a,b,6)],'#DAD6DF')
    for x in(-30,30):
        for y in(-15,15):
            pts=[P(x+2.5*math.cos(t*.3),y+2.5*math.sin(t*.3),6) for t in range(21)]; k.src('#3B3741',p); c.move_to(*pts[0]); [c.line_to(*q) for q in pts]; c.close_path(); c.fill()
    al=k.a(1); k.text(100,585,'CadQueryEval: 25 parts solved from a text description',30,INK,al,1)
    k.text(100,645,'Qwen4',30,Q[2],al,1); hbar(k,360,612,1150,50,44,100,Q[1],k.a(1,4),k.a(1,4,.8),'44%')
    k.text(100,712,'Best closed models',28,MUT,al,1,'l',245); hbar(k,360,679,1150,50,98,100,'#C9C5CE',k.a(1,8),k.a(1,8,.8),'96–100%')
    al=k.a(2); k.box(100,765,840,140,'#DDF0E3',None,al); k.text(130,818,'Good for: brackets, mounts, simple fixtures',29,OK,al,1); k.text(130,868,'Render it and measure it, every time',29,INK,k.a(2,3),0)
    al=k.a(3); k.box(980,765,840,140,NEU,None,al); k.text(1010,818,'Glimmer and Nemotron',29,INK,al,1); k.text(1010,868,'No proper CAD score found yet',29,INK,al)
def pick(k):
    k.head('Which one should you use?')
    for i,(c,h,a,b,li) in enumerate([(M,'Muse Glimmer 1.5','Coding and hard, multi-step work','Needs a 24 GB card, Thor or similar',0),(Q,'Qwen4-35B-A3B','A fast worker on the robot or a small graphics card','Also the only one here with CAD scores',1),(N,'Nemotron','Long text, many requests at once, open training details','Weakest at agent work; text only',2)]):
        y=185+i*175; ai=k.a(li,.3); k.box(100,y,1720,150,c[0],c[1],ai,18,3); k.text(145,y+90,h,42,c[2],ai,2,'l',430); k.text(640,y+66,a,34,INK,ai,1); k.text(640,y+112,b,28,MUT,ai)
    al=k.a(3); k.box(100,725,1720,175,'#25202D',None,al,18); k.text(960,797,'Then test all three on your own MuJoCo tasks',42,'#FFFFFF',al,2,'c'); k.text(960,852,'chest camera  ·  depth view  ·  lighting  ·  recolored fingers  ·  drone camera path',29,'#D9D4E0',k.a(3,1.2),0,'c')
