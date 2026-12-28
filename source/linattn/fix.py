s=open('script.py').read(); c=open('scenes.py').read()
def r(t,a,b):
    assert t.count(a)==1,(t.count(a),a); return t.replace(a,b)
s=r(s,"{'RNN':'R N N','RNNs':'R N Ns'}","{}")
i=c.index("        t,u=cue(1,'multiply the keys'),cue(1,'a small table');"); j=c.index("    note('Q, K and V hold")
c=c[:i]+"""        t,u=cue(1,'multiply the keys'),cue(1,'a small table'); label(90,250,'new order',n+.1,'blue',46,'l'); mat(150,505,380,110,'K','orange',t); label(600,580,'×',t+.3,sz=60); mat(670,370,110,380,'V','green',t+.3); label(870,580,'=',u-.2,sz=60); mat(950,495,130,130,'S','purple',u,60); label(1015,690,'small',u+.3,'purple',46); w=cue(1,"doesn't"); label(1015,745,'always the same size',w,'purple',42,w=600); label(1200,580,'×',w+.3,sz=60); mat(1300,370,110,380,'Q','blue',w+.3); label(1355,810,'only at the end',w+.5,'blue',42,w=500)
"""+c[j:]
c=r(c,"label(F(.14,0)[0]+20,F(0,.2)[1],'never below zero'","label(F(.2,0)[0]+20,F(0,.46)[1],'never below zero'")
c=r(c,"label(90,500,'word 3'","label(90,560,'word 3'"); c=r(c,"formula(480,[('[1, 1]'","formula(500,[('[1, 1]'")
c=r(c,"label(960,870,'other curves","label(960,885,'other curves")
open('script.py','w').write(s); open('scenes.py','w').write(c)
