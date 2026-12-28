import sys; sys.path.insert(0,'/home/stickbot/Downloads/research-videos/source/math')
from mcom import *
from extra import poly
# data = green, inside a layer = blue, pipeline = purple, long text = orange; the model itself = light gray-blue 'in'
kit.FIGPRE='Paper: '
CH=['1 Problem','2 The design','2.1 Four ways','2.1 Start-up','2.2 Speed','2.3 Long runs','3.2 Results','3.3 Which?','Notes']
kit.SEC={0:'#DDE1E8',1:TX['yellow'],2:TX['blue'],3:TX['purple'],4:TX['blue'],5:TX['pink'],6:TX['green'],7:TX['orange'],8:'#DDE1E8'}
META={'s00':(-1,'','Title'),'s01':(0,'Section 1','One recipe, many cooks'),'s02':(1,'Section 2','Three separate parts'),'s03':(2,'Section 2','Four ways to share'),'s04':(2,'Section 2','A row of switches'),'s05':(3,'Section 2.1.1','Start with an outline'),'s06':(3,'Appendix A','The start-up in code'),'s07':(6,'Section 3.2','A small model'),'s08':(4,'Section 2.2.3','Send while you calculate'),'s09':(6,'Section 3.2','The largest model'),'s10':(6,'Section 3.2','Very long texts'),'s11':(7,'Section 3.3','Which ones to use'),'s12':(5,'Section 2.3','When things break'),'s13':(8,'Notes','How far the results reach'),'s14':(8,'In short','What to remember')}
FIG={'s03':'From Section 2.1','s04':'Figure 1','s06':'Appendix A','s07':'Table 2','s08':'Table 3','s09':'Table 4','s10':'Table 5','s11':'Figure 2'}
cx=lambda i:235+i*290
def cook(x,y,r,t,c='orange'):
    person(x,y,r,t,c)
    with al(ez(t,.3)): box(x-r*.75,y-r*2.2,r*1.5,r*.9,'#E8EAEE',None,0,6); [dot(x+k*r*.55,y-r*2.3,r*.5,'#E8EAEE') for k in(-1,0,1)]
def card(x,y,w,h,s,t,c='gray',sz=38):
    "a graphics card: a box with pins at the bottom"
    with al(ez(t,.3)):
        for i in range(6): box(x+w*(.12+i*.14),y+h,w*.07,14,P[c][1],None,0,2)
        box(x,y,w,h,P[c][0],P[c][1],3,10)
        if s: text(x+w/2,y+(h/2+13 if h<150 else 48),s,sz,INK,1,an='c')
def layers(x,y,w,h,t,c='in',n=4,every=.08,s=None):
    g=h/n
    for i in range(n):
        with al(ez(t+i*every,.3)): box(x,y+i*g,w,g-10,P[c][0],P[c][1],3,6)
def toggle(x,y,t,on=None,c='green',w=110):
    "a switch that goes on at second on"
    q=ez(on,.35) if on is not None else 0; h=w*.5
    with al(ez(t,.3)): box(x,y,w,h,mix(P['gray'][0],P[c][1],q*.75),mix(P['gray'][1],P[c][1],q),3,h/2); dot(x+h/2+q*(w-h),y+h/2,h*.36,INK)
def glow(x,y,w,h,t,c='yellow',n=2,d=1.2):
    "a frame that lights up n times and goes away: look here"
    q=lin(t,n*d); a=math.sin(q*n*math.pi)**2 if 0<q<1 else 0
    if a>0:
        with al(a): box(x,y,w,h,None,TX[c],6,14)
def s00(b):
    title_slide(b[0],'TorchTitan',['One-stop PyTorch native solution for','production ready LLM pretraining'],'Wanchao Liang, Tianyu Liu, Less Wright, Will Constable, Andrew Gu, et al.','Meta · October 2024',[('Paper','arxiv.org/abs/2410.06511'),('Code','github.com/pytorch/torchtitan')])
def recipe(t,h=230):
    with al(ez(t,.4)):
        box(800,205,320,h,P['in'][0],P['in'][1],4,10); text(960,258,'recipe',42,TX['in'],1,an='c')
        for i,q in enumerate((.9,.7,.85,.55)): box(840,285+i*34,240*q,14,P['in'][1],None,0,5)
def model(t,c='in',s='the model'):
    with al(ez(t,.4)): text(960,238,s,42,TX[c],1,an='c'); layers(800,258,320,185,-9,c)
def s01(b):
    m,g=cue(1,'The model is'),cue(1,'and graphics'); q=cue(0,'many cooks')
    with until(m+.2): recipe(.1)
    if G_()<g+.4:
        with until(g+.2): cook(cx(2)+145,700,60,cue(0,'one cook')) if G_()<q-.1 else [cook(cx(i),700,56,q+abs(i-2.5)*.12) for i in range(6)]
    if G_()>=q and G_()<b[2]:
        for i in range(6): arrow((960+(i-2.5)*46,455),(cx(i),555),q+.6 if G_()<g else -9,MUT,4)
    glow(785,195,350,250,cue(0,'But the recipe'),'in',2)
    for i in range(6): pulse([(960+(i-2.5)*46,455),(cx(i),590)],cue(1,'they have to')+i*.15,cue(1,'they have to')+1.2+i*.15,TX['yellow'],13)
    glow(785,245,350,205,cue(2,'How can'),'in',2)
    if G_()>m: 
        r=cue(2,'And some'); model(m+.2)
        with al(ez(r+.4)): box(790,250,340,195,None,P['err'][1],6,10,[16,12])
        label(1330,360,'changed inside',r+.6,'err',42,w=400)
    if G_()>g: [card(cx(i)-110,610,220,150,f'card {i+1}',g+.2+i*.1) for i in range(6)]
    if G_()>b[2]:
        w=cue(2,'several good'); z=cue(2,'they are hard'); D=[-14,10,-8,14]
        for i,(s,c) in enumerate((('by data','green'),('inside a layer','blue'),('pipeline','purple'),('long texts','orange'))):
            d=D[i]*ez(z,.6); bx(120+i*430,490+d,390,80,s,c,40,None,w+i*.35)
        label(960,870,'hard to combine',z,'err',48)
def part(i,x,t,s,c): 
    with al(ez(t)): box(x,220,560,500,NEU,P[c][1],3,16); text(x+280,288,s,46,TX[c],1,an='c')
def s02(b):
    a,h,l=cue(0,'The model only'),cue(0,'The helpers'),cue(0,'And the training')
    part(0,90,.1,'The model','in'); layers(200,340,340,300,.4); glow(84,214,572,512,a,'in',1)
    with al(ez(h)): box(680,220,560,500,NEU,P['yellow'][1],3,16); text(960,288,'The helpers',46,TX['yellow'],1,an='c')
    for i,(s,c) in enumerate((('by data','green'),('in a layer','blue'),('pipeline','purple'))): toggle(740,350+i*110,h+.5+i*.4,h+1.2+i*.5,c); label(880,392+i*110,s,h+.5+i*.4,c,40,'l')
    with al(ez(l)): box(1270,220,560,500,NEU,P['green'][1],3,16); text(1550,288,'The training loop',46,TX['green'],1,an='c')
    path([(1400,370),(1700,370),(1700,630),(1400,630),(1400,382)],l+.5,TX['green'],9); label(1550,515,'learn',l+.8,INK,46)
    k=l+1.4
    for j in range(4): pulse([(1400,370),(1700,370),(1700,630),(1400,630),(1400,370)],k+j*2.4,k+j*2.4+2.2,TX['yellow'],15)
    n,s=cue(1,"says nothing"),cue(1,'swap in'); label(370,800,'nothing about cards',n,'in',44,w=560)
    with al(ez(s)): 
        for i in range(4): box(200,340+i*75,340,65,P['p'][0],P['p'][1],3,6)
    label(370,865,'another model fits, too',s+.2,'p',40,w=560); z=cue(1,'But how can many')
    for i in range(4): card(760+i*265,780,220,90,f'card {i+1}',z+i*.15)
def s03(b):
    L=[('By data','green',cue(0,'First'),'FSDP',cue(0,'The paper calls')),('Inside a layer','blue',cue(1,'Second'),'tensor parallel',cue(1,'This is called')),('By layers','purple',cue(2,'Third'),'pipeline',cue(2,"That's a pipe")),('Long text','orange',cue(3,'fourth'),'context parallel',cue(3,'This is called'))]
    if G_()<L[0][2]+.3: 
        with until(L[0][2]+.3): [card(150+i*430,420,330,200,f'card {i+1}',.1+i*.08) for i in range(4)]
    for i,(n,c,t,s,u) in enumerate(L):
        x=90+i*443; X=lambda k:x+30+k*90
        with al(ez(t)): box(x,206,412,690,NEU,P[c][1],3,16); text(x+206,268,n,42,TX[c],1,an='c')
        label(x+206,870,s,u,INK,42,w=390)
        for k in range(4):
            with al(ez(t+.3)): box(X(k),440,80,310,None,GY,3,8); 
        label(x+206,800,'4 cards',t+.4,'gray',32)
        if i==0:
            d,e,o=cue(0,'each card reads'),cue(0,'And each one'),cue(0,'It borrows')
            for k in range(4):
                page(X(k)+8,310,64,80,d+k*.2,'yellow',3,k); arrow((X(k)+40,396),(X(k)+40,432),d+.3+k*.2,INK,4)
                with al(ez(e+.4+k*.2)): box(X(k)+6,446+k*76,68,68,P[c][1],None,0,5)
            for k in range(4):
                if k!=0:
                    pulse([(X(k)+40,480+k*76),(X(0)+40,480+k*76)],o+k*.35,o+k*.35+1.1,TX[c],14)
                    with al(ez(o+k*.35+1)*(1-ez(b[1]-.6))): box(X(0)+6,446+k*76,68,68,None,P[c][1],3,5,[8,6])
        elif i==1:
            y=cue(1,'Each card calc')
            for l in range(4):
                with al(ez(t+.7+l*.15)): box(x+24,452+l*74,364,58,P[c][0],P[c][1],2,6)
                for k in range(4):
                    with al(ez(y+k*.35)): box(X(k)+6,452+l*74,68,58,P[c][1],None,0,5)
        elif i==2:
            for k in range(4):
                with al(ez(t+.7+k*.3)): box(X(k)+6,446+k*76,68,68,P[c][1],None,0,5)
            m=cue(2,'The work moves'); Q=[]
            for k in range(4): Q+=[(X(k)+40,480+k*76)]+([(X(k)+130,480+k*76)] if k<3 else [])
            pulse(Q,m,m+2.6,INK,14); pulse(Q,m+2.8,m+5.2,INK,14)
        else:
            y=cue(3,'and each card'); 
            for i_ in range(4): glow(84+i_*443,200,424,702,cue(3,"You can also")-.3+i_*.45,('green','blue','purple','orange')[i_],1)
            for k in range(4): 
                sx=x+34+k*86; q=ez(y+k*.2,.6)
                with al(ez(t+.5)): box(lerp(sx,X(k)+6,q),lerp(330,560,q),lerp(84,68,q),70,P[c][1],None,0,5)
N_=[('8-bit','pink'),('pipeline','purple'),('in a layer','blue'),('save memory','yellow'),('compiler','pink'),('by data','green')]
def s04(b):
    r=cue(0,'passes a row'); u=[cue(2,'8-bit'),cue(1,'the pipe'),cue(1,'the shared'),cue(2,'one saves'),cue(2,'a compiler'),cue(1,'and the data')]; Y=560
    layers(90,Y-90,180,180,.1); label(180,Y+140,'model',.2,'in',42); f=cue(0,'Each switch can')
    pulse([(280,Y),(1790,Y)],r+1.6,r+4.6,TX['in'],18); pulse([(280,Y),(1790,Y)],b[3]+4,b[3]+6.4,TX['in'],18)
    for i,(n,c) in enumerate(N_):
        x=325+i*254; t=r-.6+i*.25; q=ez(u[i]-.1,.4)
        with al(ez(t)): 
            line([(x-44,Y),(x-6,Y)],INK,4,1,True); poly([(x+106,Y-86),(x+208,Y),(x+106,Y+86),(x+4,Y)],mix(NEU,P[c][0],q),mix(GRB,P[c][1],q),4)
        if i<2 and G_()<b[1]: label(x+106,Y+14,'on' if i==0 else 'off',f+i*.8,INK,38)
        with al(q): text(x+106,Y+14,'on',38,INK,1,an='c')
        arrow((x+106,Y-94),(x+106,Y-142),u[i],INK,4); bx(x-10,Y-262,236,112,n,c,38,None,u[i])
    label(1010,250,'share the work',b[1]+.2,'green',44) if G_()<b[2]-.05 else label(1010,250,'help inside each card',b[2]+.2,'pink',44) if G_()<b[3]-.05 else None
    g=cue(2,'it throws'); glow(325+3*254-22,Y-272,260,372,g,'yellow',3); z=cue(3,'To split'); glow(78,Y-104,204,190,z,'in',2)
    l=cue(3,'The long'); bx(325,745,480,112,'long text','orange',42,None,l); label(840,815,'on in each training step',cue(3,"It's used"),'orange',42,'l')
def s05(b):
    "eight parts of the model. first they are too much for one card, then an outline, then split over four cards"
    s,e,n=cue(0,'Just creating'),cue(0,'So TorchTitan'),cue(0,'but holds'); p,f=cue(1,'and each card'),cue(1,'Only now'); q=ez(e+.4,.7)
    X=lambda i:98+i*217
    with until(e+.5):
        with al(ez(.1)): box(82,250,878,270,NEU,GY,4,14)
        label(520,575,'memory of one card',.2,'gray',42); label(1400,575,'no room left',s+2.4,'err',46)
    for i in range(8):
        m=ez(p+(i//2)*.45,.7); k=i//2; x=lerp(X(i),90+k*443+24+(i%2)*188,m); y=lerp(300,410,m); w=lerp(200,176,m); H=lerp(170,270,m); a=ez(s+.5+i*.22)
        with al(a*(1-q)): box(x,y,w,H,P['in' if i<4 else 'err'][0],P['in' if i<4 else 'err'][1],3,8); text(x+w/2,y+H/2+13,f'part {i+1}',36,INK,1,an='c')
        with al(q): box(x,y,w,H,None,TX['in'],3,8,[12,9])
        with al(ez(f+.6+(i//2)*.3)): box(x,y,w,H,P['green'][0],P['green'][1],4,8)
        with al(q): text(x+w/2,y+H/2+13,f'part {i+1}',36,INK,1,an='c')
    with al(1-ez(p-.3,.3)): label(960,265,'an empty outline',e+.8,'in',50); label(960,560,'shapes, but no numbers',n-.6,INK,44)
    for k in range(4):
        with al(ez(p+.5+k*.45)): text(90+k*443+206,370,f'card {k+1}',42,INK,1,an='c'); box(90+k*443,310,412,400,None,GY,4,14)
    glow(82,285,1756,200,n+1,'in',1); label(960,810,'each card holds only its own part',cue(1,'So no card'),'green',50); [glow(84+k*443,304,424,412,cue(1,"The code shows")-.2+k*.4,'green',1) for k in range(4)]
CODE_=[('with torch.device("meta"):',0),('    model = model_cls.from_model_args(model_config)',0),('',0),('pp_schedule, model_parts = models_pipelining_fns[model_name](',1),('    model, pp_mesh, parallel_dims, job_config,',1),('    device, model_config, loss_fn)',1),('',0),('for m in model_parts:',2),('    models_parallelize_fns[model_name](',2),('        m, world_mesh, parallel_dims, job_config)',2),('    m.to_empty(device="cuda")',3),('    m.init_weights()',4)]
def s06(b):
    T_=[cue(0,'First'),cue(1,'Next'),cue(1,'Then each'),cue(2,'each card makes'),cue(2,'and fills')]; now=max([i for i,t in enumerate(T_) if G_()>=t],default=0); done=G_()>cue(2,"The model's own")
    with al(ez(.1)): box(90,205,1130,690,CODE,GRB,2,14)
    for i,(s,k) in enumerate(CODE_):
        if not s: continue
        a=ez(T_[k]+[j for j,(z,q) in enumerate(CODE_) if q==k and z].index(i)*.45)
        with al(a*(1 if k==now or done else .55)): text(120,262+i*54,s,28,'#F3EFF6' if s else INK,False,True)
        if k==now and not done:
            with al(ez(T_[k])): box(98,262+i*54-34,8,46,TX['yellow'],None,0,3)
    X=1300; st=ez(T_[1]+.8,.7)
    label(X+240,250,'an empty outline',T_[0]+1,'in',42) if now==0 else label(X+240,250,'stages of the pipeline',T_[1]+.6,'purple',42) if now==1 else label(X+240,250,'the other switches',T_[2]+.4,'blue',42) if now==2 else label(X+240,250,'filled in',T_[4],'green',42)
    for i in range(6):
        y=300+i*88+(i//2-1)*24*st+12
        with al(ez(T_[0]+1.4+i*.12)): box(X,y,480,74,None,mix(TX['in'],TX['purple'],st),4,8,[12,9])
        for k in range(4):
            with al(ez(T_[2]+.9+(i//2)*.3)): box(X+8+k*117,y+8,112,58,None,TX['blue'],3,5)
            with al(ez(T_[4]+.3+(i//2)*.3)): box(X+8+k*117,y+8,112,58,P['green'][1],None,0,5)
    z=cue(2,'But now'); [glow(X-10,312+i*200,500,176,z-.6+i*.8,'green',1) for i in range(3)]; glow(100,226,1110,650,cue(2,"The model's own"),'yellow',1)
    note('From Appendix A of the paper. Comments are left out, and some lines are broken in two.')
def s07(b):
    c,e=cue(0,'Then they turn'),cue(1,'8-bit'); label(960,265,'words read per second, by each card',.3,INK,42)
    hbars([('by data only',5645,'green',cue(0,'shared by'),'5,645'),('+ compiler',6482,'yellow',c+1,'6,482'),('+ 8-bit numbers',9319,'pink',e+1,'9,319')],y=330,x=520,W=940,h=120,gap=170,size=44)
    label(1420,575,'+15%',cue(0,'That helps'),'yellow',52,'l'); z=cue(1,'about two')
    with al(ez(z)): line([(520+940*5645/9319,300),(520+940*5645/9319,810)],INK,4,1,False,[12,10])
    label(1665,745,'+65%',z+.2,'pink',56,'l',300); glow(1650,685,180,86,z+1.4,'pink',3)
    note('Counted in tokens: words or parts of words. Llama 3.1 with 8 billion parameters, on 128 cards.')
def s08(b):
    x0=390; W=560; s,w,c,n,l=cue(0,'after each'),cue(0,'they wait'),cue(1,'cut into'),cue(1,'While one'),cue(1,'Less waiting')
    dy=170*(1-ez(b[1]-.5,.6))
    for k in (0,1): label(330,(300,415)[k]+dy,('calculate','send')[k],.2 if k==0 else s,('blue','orange')[k],42,'r')
    bx(x0,250+dy,W,80,'the whole piece','blue',38,None,cue(0,'share every')); bx(x0+W,365+dy,W,80,'the results','orange',38,None,s+.6)
    with al(ez(w-.3)): box(x0+W,250+dy,W,80,None,P['err'][1],3,10,[12,10]); text(x0+W*1.5,304+dy,'waiting',40,TX['err'],1,an='c')
    if G_()>b[1]-.05:
        for k in (0,1): label(330,(640,755)[k],('calculate','send')[k],c-.4,('blue','orange')[k],42,'r')
        w4=W/4
        for i in range(4): bx(x0+i*w4,590,w4-8,80,str(i+1),'blue',40,None,(c+i*.15) if i else c); 
        for i in range(4): bx(x0+(i+1)*w4,705,w4-8,80,str(i+1),'orange',40,None,n+.4+i*.6)
        with al(ez(l)): line([(x0+5*w4,560),(x0+5*w4,815)],TX['green'],5,1,False,[12,10]); line([(x0+2*W,470),(x0+2*W,815)],MUT,4,1,False,[12,10]); line([(x0+2*W-12,735),(x0+5*w4+18,735)],TX['green'],6,1,True); text(x0+W*1.63,690,'faster',46,TX['green'],1,an='c')
        label(960,875,'words per second:  897 → 1,010  (+12.6%)',l+.5,'green',42)
    glow(x0+W-8,242+dy,W+16,96,w+.8,'err',2); glow(x0+W*1.63-110,640,220,80,cue(1,'gets faster'),'green',3)
    note('The lengths are an illustration. Llama 3.1 with 70 billion parameters, on 256 cards. Words here are tokens: words or parts of words.')
def s09(b):
    label(290,238,'layers, from first to last',.2,'gray',36,w=560)
    e,v=cue(0,'each card holds'),cue(0,'The work visits'); i_,k_,m=cue(1,'each card holds'),cue(1,'So the work'),cue(2,'In their test')
    def rowp(y,own,t,tt,p0,name,tn):
        label(960,y-34,name,tn,'purple',44)
        for i in range(8):
            o=own(i); x=98+i*218; c='yellow' if o==1 else 'purple'
            with al(ez(tt+i*.12)): box(x,y,200,96,P[c][0],P[c][1],4 if o==1 else 3,8); None
            label(x+100,y+63,f'card {o}',t+.3+i*.22,INK,40)
        for j in range(2 if G_()<b[1] or y>400 else 1): pulse([(98,y+122),(1830,y+122)],p0+j*3.4,p0+j*3.4+3,INK,14)
    rowp(272,lambda i:i//2+1,e,.1,v,'simple order',cue(0,'In the simple'))
    if G_()>b[1]-.05: rowp(510,lambda i:i%4+1,i_,b[1],k_,'interleaved order',b[1]+.2)
    if G_()>m-.1:
        for k,(n,V,c,s) in enumerate((('simple',100,'gray','100'),('interleaved',130,'purple','130  (+30%)'))):
            y=705+k*88; t=m+.3+k*1; label(420,y+52,n,t,c,42,'r'); box(450,y,900*V/130*ez(t,.8),70,P[c][1],None,0,8); label(470+900*V/130,y+52,s,t+.5,c,44,'l')
    z=cue(2,'clearly'); glow(440,785,1290,86,z+1,'purple',2); glow(440,785,1290,86,z+4,'purple',2)
    note('Shown with 4 cards. In the test: words per second for each card, 405 billion parameters, 512 cards, 16 pipeline stages.')
def s10(b):
    D=[(1,32768,3890,83.9),(2,65536,2540,84.2),(4,131072,1071,84.0),(8,262144,548,84.5)]; T_=[cue(0,'A longer'),cue(0,'But split'),cue(0,'Split it over more'),cue(0,'longer still')]; m,p=cue(0,'The memory on'),cue(1,'the fewer')
    label(620,250,'length of the text',T_[0],'orange',42); label(1200,250,'memory',m,'green',42); label(1590,250,'words per second',cue(1,'But there')+.2,'err',42); glow(1110,205,180,690,cue(0,'stays about'),'green',2)
    for i,(k,n,v,g) in enumerate(D):
        y=285+i*150; L=640*n/262144
        label(330,y+66,f'{k} card'+('s' if k>1 else ''),T_[i],INK,42,'r')
        for j in range(k):
            with al(ez(T_[i]+.3+j*.05)): box(380+j*L/k+1,y+10,L/k-(4 if k>1 else 0),84,P['orange'][1],None,0,5)
        with al(ez(m+i*.25)): box(1130,y+10,140,84,P['green'][0],P['green'][1],3,8); box(1135,y+15,130*g/95,74,P['green'][1],None,0,5)
        with al(ez(p+i*.35)): box(1440,y+10,max(6,260*v/3890*ez(p+i*.35,.7)),84,P['err'][1],None,0,5); text(1440+260*v/3890+16,y+68,f'{v:,}',40,INK,1)
    z=cue(1,'So which'); [glow(1428,285+i*150,416,104,z+i*.5,'err',1) for i in range(4)]
    note('From 32,768 to 262,144 tokens (words or parts of words). About 84 of 95 GiB are used on each card. 8 cards in total, 8 billion parameters. Speed is for each card.')
def s11(b):
    d,h,l,pp,t=cue(0,'Start with'),cue(0,'up to a few'),cue(1,'also share'),cue(1,'add the'),cue(2,'If the')
    with al(ez(.1)): line([(90,330),(1820,330)],GRB,6,ez(.1,1),True); text(1820,295,'more cards',38,MUT,2,an='r')
    for s,x,q in (('512',650,h),('4,192',1230,cue(1,'And with'))): label(x,295,s,q,INK,44); line([(x,312),(x,348)],INK,6,ez(q))
    for i,(n,c,q,x,w) in enumerate((('by data','green',d,90,1730),('+ inside a layer','blue',l,650,1170),('+ pipeline','purple',pp,1230,590),('+ long text','orange',t,90,1730))):
        with al(ez(q)): box(x,380+i*130,w*ez(q,.9),108,P[c][0],P[c][1],4,12)
        label(x+w/2,450+i*130,n,q+.4,c,46)
    glow(650,510,1170,108,cue(1,'inside one'),'blue',1); glow(90,770,1730,108,cue(2,'That works'),'orange',2); z=cue(2,"One question"); pulse([(100,330),(1810,330)],z,z+3,TX['yellow'],18)
def s12(b):
    s,c,g=cue(0,'So TorchTitan'),cue(0,'After a crash'),cue(1,'It saves'); X=lambda i:330+i*188
    label(300,300,'training',.1,'blue',44,'r')
    for i in range(8):
        if not(i==5 and c+.3<G_()<b[1]-.05): bx(X(i),248,176,80,f'step {i+1}','blue',38,None,.1+i*.25)
    label(300,415,'saving',s+.3,'green',44,'r')
    for i,q in ((2,s+.6),(6,g+1)):
        arrow((X(i)-6,336),(X(i)+10,368),q,INK,5); L=lerp(80,360,ez(g+.2 if i==2 else q+.3,1.2))
        with al(ez(q+.2)): box(X(i),375,L,70,P['green'][0],P['green'][1],4,10)
    label(X(2)+180,424,'in the background',g+1,'green',36,w=345)
    if G_()<b[1]-.05:
        with al(ez(c)): box(X(5),248,176,80,P['err'][0],P['err'][1],5,12); text(X(5)+88,302,'crash',40,TX['err'],1,an='c')
        path([(X(5)+88,340),(X(5)+88,570),(X(2)+40,570),(X(2)+40,456)],c+.7,TX['yellow'],9); label(X(3)+130,640,'go on from the last save',c+1,'yellow',50)
    elif G_()<b[2]-.05:
        label(960,600,'5 to 15 times less delay',cue(1,'so training'),'green',56); z=cue(1,'so training'); [pulse([(330,230),(1830,230)],z+k*2.6,z+k*2.6+2.3,TX['blue'],15) for k in (0,1)]
    else:
        f,l,w=cue(2,'flight rec'),cue(2,'It logs'),cue(2,'So you can'); 
        with al(ez(b[2]+.1)): box(90,490,1740,400,CODE,P['pink'][1],4,16)
        label(1780,550,'flight recorder',f,'pink',42,'r')
        for i,(a,c_) in enumerate((('card 1','card 2'),('card 2','card 3'),('card 3','card 4'))):
            y=525+i*122; t=l+i*.7; bx(150,y,210,86,a,'gray',40,None,t); bx(820,y,210,86,c_,'gray',40,None,t); ok=i<2
            with al(ez(t+.2)): line([(375,y+43),(805 if ok else 590,y+43)],TX['green'] if ok else TX['err'],7,1,ok,None if ok else [16,12])
            label(1080,y+58,'arrived' if ok else 'never arrived',t+.5 if ok else w,'green' if ok else 'err',42,'l')
        glow(140,755,1260,114,w+1.6,'err',3)
    note('The saving test used the model with 8 billion parameters. The log is a made-up example.')
def s13(b):
    c,o=cue(0,'the same training'),cue(0,'It doesn')
    for i,(x,s) in enumerate(((160,'before'),(960,'one more switch'))):
        t=.1 if i==0 else c; layers(x,260,240,220,t); label(x+120,545,s,t+.2,'in',42)
        for k in range(3): toggle(x+290,270+k*72,t+.2,(t+.4+k*.3) if k<1+i else None,'green',104)
        h=170 if i==0 else 220; e=ez(t+1.2,.7); box(x+460,480-h*e,110,h*e,P['green'][1],None,0,6); label(x+515,545,'speed',t+1.3,'green',42)
    label(810,390,'vs',c+.2,INK,46); label(1700,340,'not measured:',o,'err',38,w=240); label(1700,390,'other systems',o+.2,'err',38,w=260)
    if G_()>b[1]-.05:
        a=cue(1,'The advice'); [pulse([(180,740),(1790,740)],a+1.2+k*2.4,a+3.4+k*2.4,INK,15) for k in (0,)]; line([(180,740),(1000,740)],TX['green'],14,ez(b[1]+.3,1)); line([(1010,740),(1800,740)],TX['orange'],8,ez(a,1),True,[22,16])
        label(190,690,'8',b[1]+.4,INK,44); label(1000,690,'512 cards',cue(1,'512'),INK,46); label(1560,690,'thousands',a+.4,INK,44); label(590,820,'tested',b[1]+.7,'green',48); label(1420,820,'advice',a+.3,'orange',48)
def s14(b):
    r,s,c=.1,cue(0,'Switches'),cue(0,'And you can'); 
    with al(ez(r)): box(130,330,320,300,P['in'][0],P['in'][1],4,10); text(290,390,'the model',42,TX['in'],1,an='c')
    layers(165,415,250,190,r+.2); label(290,700,'stays the same',cue(0,'the model stays'),'in',44)
    arrow((475,480),(610,480),s)
    for i,(n,k) in enumerate((('by data','green'),('in a layer','blue'),('pipeline','purple'),('long text','orange'))): toggle(650,290+i*105,s+.2+i*.15,s+.8+i*.3,k,120); label(795,335+i*105,n,s+.3+i*.15,k,44,'l')
    arrow((1050,480),(1180,480),c-.6)
    for i in range(12): card(1230+(i%4)*150,300+(i//4)*140,126,100,'',c-.4+i*.1)
    glow(1215,280,620,440,c+2,'yellow',2)
    label(1520,790,'many cards share the work',c+1,INK,44,w=620)
# small movements where the picture would stand still for more than 4 seconds: (x, y, w, h, line, seconds after it starts)
MOVE={'s07': [(230, 642, 1109, 0, 0, 7.0), (145, 812, 1462, 0, 1, 3.3)]}
moves(globals(),MOVE)
